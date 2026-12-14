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
from datetime import datetime
from pathlib import Path
from typing import Any

import click

from superclaude.cli.engine.allowlist import Policy
from superclaude.cli.engine.contract import (
    Allowlist,
    ModuleContext,
    ModuleOutput,
    ModuleSpec,
)

from . import commands, probes
from .models import SweepContext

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
    prints the payload (``run`` echoes it; the module keeps it for its status).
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
) -> tuple[str, bool]:
    """``render``, ``_publish``, ``to_json``, the JSON pair, ``latest.json`` and the history trim."""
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
                for line in commands._trim_history(
                    output_dir, now, commands.HISTORY_RETENTION_SECONDS
                ):
                    err(line)
    except (click.UsageError, probes.BindingError, commands._PublishError):
        raise
    except Exception as exc:
        raise _wrap(stage, exc) from exc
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
        return Gathered(collected, sweep_ctx, output_dir, checkout, now)

    def ingest(self, raw: Gathered, ctx: ModuleContext) -> Gathered:
        return raw

    def process(self, rows: Gathered, ctx: ModuleContext) -> Processed:
        result = classify_step(rows.collected, rows.ctx)
        return Processed(result, rows.ctx, rows.output_dir, rows.checkout, rows.now)

    def output(self, result: Processed, ctx: ModuleContext) -> ModuleOutput:
        """Publish through the same stages as ``run``; write nothing to stdout or stderr.

        ``reason`` is ``coverage_incomplete`` when ``ask_coverage.complete`` is not the boolean
        ``True``, else ``latest_not_written`` when the latest file was not written, else None.
        """
        lines: list[str] = []
        payload, latest_written = output_step(
            result.result,
            result.ctx,
            result.output_dir,
            result.checkout,
            result.now,
            lines.append,
        )
        data = json.loads(payload)
        coverage = data.get("ask_coverage")
        complete = coverage.get("complete") if isinstance(coverage, dict) else None
        reason = None
        if complete is not True:
            reason = REASON_COVERAGE
        elif not latest_written:
            reason = REASON_LATEST
        return ModuleOutput(
            ok=True,
            payload={
                "report_path": data.get("report_path"),
                "stderr_lines": len(lines),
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
        ("orchestration", "run-list", "--json"),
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
    ),
    {
        "<run>": probes.RUN_ID_RE,
        "<limit>": probes.LIMIT_RE,
        "<cursor>": probes.CURSOR_RE,
    },
)

SPEC = ModuleSpec(
    name="sweep",
    module="superclaude.cli.sweep.module:MODULE",
    trigger="engine-tick",
    cadence_s=300.0,
    timeout_s=100.0,
    allowlist=Allowlist(orca=probes.ALLOWED_ORCA, git=probes.ALLOWED_GIT),
)
