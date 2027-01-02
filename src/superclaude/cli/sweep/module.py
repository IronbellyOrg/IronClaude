"""The sweep as an engine module: the collect-to-publish block of ``sweep run`` (issue 1210).

The block that used to sit in ``commands.run`` lives here, in three steps (``collect_step``,
``classify_step``, ``publish_report``) that ``run`` and ``SweepModule`` both call, so there is one
copy of the pipeline. The block keeps today's stage names and stderr lines: an internal error in a
step is raised as ``commands.StageError`` carrying the stage, and ``run`` prints
``[sweep <stage>] <message>`` and exits 1. A publish failure is the ``commands._PublishError`` of
``commands.py`` and passes through unchanged.

Names that tests patch are read through their own module at call time (``probes.collect``,
``commands.classify_all``, ``commands.render``, ``commands._publish``, ``commands.to_json``,
``commands._publish_latest``, ``commands._trim_history``, ``commands.HISTORY_RETENTION_SECONDS``),
never bound to a name here. The block writes stderr lines only through the ``err`` writer it is
given: ``run`` passes a writer that prints them, ``SweepModule.output`` one that counts them.

This module never imports or calls ``record_scan``: the Run-ledger ``last_scan_at`` stays written
only by ``asks relay``.
"""

from __future__ import annotations

import dataclasses
import json
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import click

from superclaude.cli.engine.allowlist import (
    GH_PR_LIST,
    ORCA_INBOX_PEEK,
    RUN_LIST,
    Policy,
    check_gh,
)
from superclaude.cli.engine.contract import (
    Allowlist,
    ModuleContext,
    ModuleOutput,
    ModuleSpec,
)

from . import commands, contract, inbox_source, pr_source, probes
from .models import SweepContext

REASON_SCOPE = "scope_unknown"
REASON_COVERAGE = "coverage_incomplete"
REASON_LATEST = "latest_not_written"


def _wrap(stage: str, exc: Exception) -> commands.StageError:
    return commands.StageError(stage, exc)


def collect_step(
    ctx: SweepContext, budget: probes.Budget, checkout: Path
) -> tuple[Any, SweepContext]:
    """``probes.collect``, then the Runs it trusted replace ``ctx.runs`` when they came from the ledger."""
    try:
        collected = probes.collect(ctx, ctx.runs, checkout, budget)
        if ctx.run_source is not None and collected.trusted_runs is not None:
            # Only the Runs collect trusted are printed (header line and JSON scope.runs).
            ctx = dataclasses.replace(ctx, runs=collected.trusted_runs)
    except (click.UsageError, probes.BindingError, commands._PublishError):
        raise
    except Exception as exc:
        raise _wrap("collect", exc) from exc
    return collected, ctx


def classify_step(collected: Any, ctx: SweepContext) -> Any:
    try:
        return commands.classify_all(collected, ctx)
    except (click.UsageError, probes.BindingError, commands._PublishError):
        raise
    except Exception as exc:
        raise _wrap("classify", exc) from exc


def publish_report(
    ctx: SweepContext,
    budget: probes.Budget,
    output_dir: Path,
    checkout: Path,
    now: datetime,
    err: Callable[[str], None],
) -> tuple[str, bool]:
    """Collect, classify, render and publish; return ``(payload text, latest file written)``.

    ``latest file written`` is False only when ``_publish_latest`` returned a problem. The caller
    prints the payload (``run`` echoes it, or its compact form; the module keeps it for its
    status).
    """
    collected, ctx = collect_step(ctx, budget, checkout)
    result = classify_step(collected, ctx)
    return output_step(result, ctx, output_dir, checkout, now, err)


def output_step(
    result: Any,
    ctx: SweepContext,
    output_dir: Path,
    checkout: Path,
    now: datetime,
    err: Callable[[str], None],
    keep_newest: bool = False,
) -> tuple[str, bool]:
    """``render``, ``_publish``, ``to_json``, the JSON pair, ``latest.json`` and the history trim.

    ``keep_newest`` (the engine tick) makes the trim keep the newest report pair; ``run`` leaves it
    off, so its trim call is unchanged.
    """
    stage = "render"
    latest_written = True
    try:
        text = commands.render(result, ctx)
        stage = "publish"
        report = commands._publish(text, output_dir, now)
        stage = "output"
        payload = json.dumps(commands.to_json(result, ctx, str(report)))
        try:  # the JSON pair is optional: a failure here never fails a good report
            commands._publish(payload + "\n", output_dir, now, pair_with=report)
        except commands._PublishError as exc:
            reason = "; ".join(
                line.removeprefix("[sweep publish] ") for line in exc.lines
            )
            err(f"[sweep publish] json file not written: {reason}")
        if output_dir == (checkout / ".dev" / "sweeps").resolve():
            # Only the default folder gets latest.json and the trim: a folder given by --output
            # below it is a place a person may keep reports, and the observer does not read it.
            problem = commands._publish_latest(payload + "\n", output_dir)
            if problem is not None:
                latest_written = False
                err(f"[sweep publish] latest file not written: {problem}")
            else:  # the history never shrinks while the current file is stale
                for line in _trim(output_dir, now, keep_newest):
                    err(line)
    except (click.UsageError, probes.BindingError, commands._PublishError):
        raise
    except Exception as exc:
        raise _wrap(stage, exc) from exc
    return payload, latest_written


def _trim(output_dir: Path, now: datetime, keep_newest: bool) -> Any:
    if keep_newest:
        return commands._trim_history(
            output_dir, now, commands.HISTORY_RETENTION_SECONDS, keep_newest=True
        )
    return commands._trim_history(output_dir, now, commands.HISTORY_RETENTION_SECONDS)


# --- the quiet tick (issue 1347, FU-2) ---------------------------------------------------------------

PUBLISH_STATE_NAME = (
    "publish.json"  # in the module's state folder: what the last pair held
)
QUIET_MAX_AGE_S = 1800  # a quiet tick stops being quiet when the last pair is this old
_STAMP = "%Y-%m-%dT%H:%M:%SZ"


def _stamp(moment: datetime) -> str:
    return moment.astimezone(timezone.utc).strftime(_STAMP)


def _read_publish_state(state_dir: Path) -> dict[str, str] | None:
    try:
        data = json.loads((state_dir / PUBLISH_STATE_NAME).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    keys = ("fingerprint", "published_at", "report_path")
    if not isinstance(data, dict) or not all(
        isinstance(data.get(k), str) for k in keys
    ):
        return None
    return data


def _write_publish_state(state_dir: Path, fp: str, now: datetime, report: str) -> None:
    """Remember what the last pair held. A failure only means the next tick publishes again."""
    from superclaude.cli.engine.state import (
        write_atomic,
    )  # not at module level: import boundary

    try:
        write_atomic(
            state_dir / PUBLISH_STATE_NAME,
            {"fingerprint": fp, "published_at": _stamp(now), "report_path": report},
        )
    except OSError:
        pass


def _quiet_report(
    state: dict[str, str] | None, fp: str | None, now: datetime, output_dir: Path
) -> Path | None:
    """The newest pair's report to reuse, or None when this tick must publish a new pair.

    Quiet needs: the same fingerprint as the last published pair, that pair younger than
    ``QUIET_MAX_AGE_S`` (and not from the future), and its report still on disk in ``output_dir``.
    """
    if state is None or fp is None or state["fingerprint"] != fp:
        return None
    try:
        published = datetime.strptime(state["published_at"], _STAMP).replace(
            tzinfo=timezone.utc
        )
    except ValueError:
        return None
    age = (now - published).total_seconds()
    report = Path(state["report_path"])
    if not 0 <= age < QUIET_MAX_AGE_S or report.parent != output_dir:
        return None
    return report if report.is_file() else None


def quiet_step(
    data: dict[str, Any],
    report: Path,
    output_dir: Path,
    now: datetime,
    err: Callable[[str], None],
) -> tuple[str, bool]:
    """A quiet tick: no report pair, ``latest.json`` rewritten in place naming the newest pair."""
    latest_written = True
    try:
        data = {**data, "report_path": str(report)}
        payload = json.dumps(data)
        problem = commands._publish_latest(payload + "\n", output_dir)
        if problem is not None:
            latest_written = False
            err(f"[sweep publish] latest file not written: {problem}")
        else:
            for line in _trim(output_dir, now, True):
                err(line)
    except (click.UsageError, probes.BindingError, commands._PublishError):
        raise
    except Exception as exc:
        raise _wrap("output", exc) from exc
    return payload, latest_written


@dataclasses.dataclass(frozen=True)
class Gathered:
    """What ``gather`` hands on: the collected input and everything the later stages need."""

    collected: Any
    ctx: SweepContext
    output_dir: Path
    checkout: Path
    now: datetime


@dataclasses.dataclass(frozen=True)
class Processed:
    result: Any
    ctx: SweepContext
    output_dir: Path
    checkout: Path
    now: datetime


class SweepModule:
    """The sweep behind the four-stage contract. ``ingest`` is the identity in Stage 1."""

    def gather(self, ctx: ModuleContext) -> Gathered:
        """Build the sweep context for ``ctx.root`` (never the current folder) and collect.

        ``ctx.params`` may hold ``window`` (default ``commands.DEFAULT_WINDOW``) and ``runs``
        (default none, so the Run binding and its Run-ledger fallback apply).
        """
        now = ctx.now.replace(microsecond=0)
        checkout = ctx.root
        span = commands._parse_window(ctx.params.get("window", commands.DEFAULT_WINDOW))
        scope = commands.project_scope(checkout)
        runs = commands._check_run_ids(tuple(ctx.params.get("runs", ())))
        output_dir = commands._check_output(
            None, checkout, commands._input_folders(checkout)
        )
        sweep_ctx, budget = commands._build_context(now, span, checkout, scope, runs, guess_terminal=False)  # fmt: skip
        collected, sweep_ctx = collect_step(sweep_ctx, budget, checkout)
        # the open pull request source (issue 1347, stage 2); it never raises, and a failed read is an
        # unscanned source row, so it cannot fail the tick or block the first seed
        pulls, source = pr_source.read(checkout, budget)
        collected = dataclasses.replace(
            collected, sources=(*collected.sources, source), pull_requests=pulls
        )
        # the coordinator inbox source (issue 1347, stage 2, Task 12): the same rules, and a peek only
        inbox, inbox_source_row = inbox_source.read(ctx, budget)
        collected = dataclasses.replace(
            collected,
            sources=(*collected.sources, inbox_source_row),
            inbox=inbox,
        )
        return Gathered(collected, sweep_ctx, output_dir, checkout, now)

    def ingest(self, raw: Gathered, ctx: ModuleContext) -> Gathered:
        return raw

    def process(self, rows: Gathered, ctx: ModuleContext) -> Processed:
        result = classify_step(rows.collected, rows.ctx)
        return Processed(result, rows.ctx, rows.output_dir, rows.checkout, rows.now)

    def output(self, result: Processed, ctx: ModuleContext) -> ModuleOutput:
        """Publish through the same stages as ``run``; write nothing to stdout or stderr.

        ``reason`` is ``scope_unknown`` when the project of the root is not known (a scan of a
        folder that is not a checkout), else ``coverage_incomplete`` when ``ask_coverage.complete``
        is not the boolean ``True``, else ``latest_not_written`` when the latest file was not
        written, else None.
        """
        lines: list[str] = []
        # Only the default folder has a ``latest.json``, so only there can a tick be quiet.
        default = result.output_dir == (result.checkout / ".dev" / "sweeps").resolve()
        scan: dict[str, Any] | None = None
        fp: str | None = None
        quiet: Path | None = None
        if default:
            try:  # a scan that cannot be read for its fingerprint just publishes: output_step reports it
                scan = commands.to_json(result.result, result.ctx, "")
                fp = contract.fingerprint(scan)
                quiet = _quiet_report(
                    _read_publish_state(ctx.state_dir),
                    fp,
                    result.now,
                    result.output_dir,
                )
            except Exception:
                scan = fp = quiet = None
        if quiet is not None and scan is not None:
            payload, latest_written = quiet_step(
                scan, quiet, result.output_dir, result.now, lines.append
            )
        else:
            payload, latest_written = output_step(
                result.result,
                result.ctx,
                result.output_dir,
                result.checkout,
                result.now,
                lines.append,
                keep_newest=True,
            )
            if default and fp is not None:
                _write_publish_state(
                    ctx.state_dir,
                    fp,
                    result.now,
                    str(json.loads(payload).get("report_path")),
                )
        data = json.loads(payload)
        coverage = data.get("ask_coverage")
        complete = coverage.get("complete") if isinstance(coverage, dict) else None
        scope = result.ctx.scope
        reason = None
        if scope is None or not scope.known:
            reason = REASON_SCOPE
        elif complete is not True:
            reason = REASON_COVERAGE
        elif not latest_written:
            reason = REASON_LATEST
        return ModuleOutput(
            ok=True,
            payload={
                "report_path": data.get("report_path"),
                "stderr_lines": len(lines),
                # the parsed JSON of this tick's scan, for a module that needs the sweep (issue 1347)
                "sweep": data,
            },
            reason=reason,
            exit_code=0,
        )


MODULE = SweepModule()  # what the tick worker loads through ``SPEC.module``

# The Orca reads of ``sweep ledger`` (``ledger.build``), which does not go through ``probes``. Data
# only, for the call-site tests: it is not part of the sweep read policy and ``ALLOWED_ORCA`` is
# not widened by it.
RUN_LEDGER_ORCA = Policy(
    (
        *RUN_LIST.templates,  # every page of the Run list (issue 1735)
        ("worktree", "list", "--json"),
        ("orchestration", "task-list", "--run", "<run>", "--json"),
        (
            "orchestration",
            "worker-list",
            "--run",
            "<run>",
            "--json",
            "--limit",
            "<limit>",
        ),
        (
            *("orchestration", "worker-list", "--run", "<run>", "--json"),
            *("--limit", "<limit>", "--cursor", "<cursor>"),
        ),
        # at most one per Run with no Orca time and no earlier record (issue 1699)
        (
            "orchestration",
            "worker-show",
            "--dispatch",
            "<dispatch>",
            "--json",
            "--full",
        ),
    ),
    {
        "<run>": probes.RUN_ID_RE,
        "<limit>": probes.LIMIT_RE,
        "<cursor>": probes.CURSOR_RE,
        "<dispatch>": probes.DISPATCH_ID_RE,
    },
)

SPEC = ModuleSpec(
    name="sweep",
    module="superclaude.cli.sweep.module:MODULE",
    trigger="engine-tick",
    cadence_s=300.0,
    timeout_s=100.0,
    allowlist=Allowlist(
        # the sweep's own thirteen reads, then the one peek of ``inbox_source`` (never a consuming read)
        orca=(*probes.ALLOWED_ORCA, *ORCA_INBOX_PEEK.templates),
        git=probes.ALLOWED_GIT,
        gh=GH_PR_LIST.templates,  # the one open pull request read of ``pr_source``
        check_gh=check_gh,
    ),
)
