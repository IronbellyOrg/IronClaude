"""`superclaude review handoff`: the core verbs of /sc:handoff (design section 5.3).

This file holds ``prepare``, ``scan``, ``check``, ``fallback``, ``accept``, ``assemble``,
``round open``, ``round close`` and ``publish``.
``accept --no-fallback`` and ``round open --resolution-file`` are eval-only: they are
refused without the eval-runner mark of the context object.
The ``eval`` group at the end of the file is imported only when it is used.
``prepare`` checks the environment, the roles file, the route proof, the agent files and
the briefs before it creates anything, and reuses an unchanged published run.

Every verb except ``publish`` prints one JSON object whose first key is ``schema``
and nothing else; ``publish`` and the failure path of ``prepare`` print the result
line of ``publish.result_line``.
Every printed string passes ``safety.redact_text``. ``prepare`` is the only verb that
reads log content, and only ``intake.py`` opens the log. Run state is read and
written only through ``runstate``.
"""

from __future__ import annotations

import dataclasses
import functools
import glob
import hashlib
import json
import os
import shutil
import sys
import tempfile
from collections.abc import Callable
from datetime import datetime, timedelta, timezone
from importlib import resources
from pathlib import Path
from typing import Any, NoReturn

import click

from superclaude.cli.review import findings_v2 as fv2
from superclaude.cli.review import ledger as ledger_mod
from superclaude.cli.review import manifest as mf
from superclaude.cli.review import panel
from superclaude.cli.review.findings import parse_fixmap
from superclaude.cli.review.handoff import (
    accept as accept_mod,
)
from superclaude.cli.review.handoff import (
    assemble as assemble_mod,
)
from superclaude.cli.review.handoff import (
    chunking,
    contract,
    engine,
    intake,
)
from superclaude.cli.review.handoff import facts as facts_mod
from superclaude.cli.review.handoff import publish as publish_mod
from superclaude.cli.review.handoff.engine import RETURN_SCHEMA as ENGINE_RETURN_SCHEMA
from superclaude.cli.review.handoff.engine import TEMPLATE
from superclaude.cli.review.handoff.policy import RunInputs, policy_sha256
from superclaude.cli.review.handoff.publish import (
    DEGRADED_FILE,
    REASONS,
    Result,
    Run,
    fallback_document,
    out_unchanged,
    rerun_result,
    result_line,
)
from superclaude.cli.review.handoff.publish import publish as publish_run
from superclaude.cli.review.handoff.roles import (
    ROLES_FILE,
    ROLES_SCHEMA,
    SEAT_NAMES,
    Budget,
    Roles,
    RolesError,
    agent_name,
    load_roles,
    release_minimum_ok,
    route_ok,
    write_run_tiers,
)
from superclaude.cli.review.handoff.runstate import (
    RUN_SCHEMA,
    RunState,
    RunStateError,
    TransitionError,
    atomic_write,
    load,
    read_json,
    record_attempt,
    save,
    transition,
)
from superclaude.cli.review.handoff.safety import redact_text
from superclaude.cli.review.manifest import SCHEMA as MANIFEST_SCHEMA
from superclaude.cli.review.verify_cmd import SCHEMA as PRECHECK_SCHEMA

LABEL = "handoff_cmd"
DEFAULT_OUT_DIR = Path(".dev") / "handoffs"
RUNS_DIR = ".handoff-runs"
EXIT_USAGE = 2
EXIT_SOURCE = 3
EXIT_SECRET = 4
EXIT_ROUTE = 6
MAX_ARM_SEATS = 4  # the largest arm of the eval
# the briefs ship in the refs folder of the skill, inside the installed package
SKILL_REFS = ("skills", "sc-handoff-protocol", "refs")
BRIEF_FILES = (
    "chunk-brief.md",
    "assembler-brief.md",
    "reviewer-brief.md",
    "output-contract.md",
)
# Part of the policy hash: add the id here when a run gains a schema-tagged file.
SCHEMA_IDS = (
    ROLES_SCHEMA,
    ENGINE_RETURN_SCHEMA,
    panel.TIERS_SCHEMA,
    panel.RESOLUTION_SCHEMA,
    MANIFEST_SCHEMA,
    PRECHECK_SCHEMA,
    RUN_SCHEMA,
    facts_mod.SCHEMA,
    chunking.CHUNKS_SCHEMA,
    chunking.WAVES_SCHEMA,
    accept_mod.SCHEMA_ID,
    assemble_mod.INPUT_SCHEMA,
    assemble_mod.REVISE_SCHEMA,
    ledger_mod.SCHEMA,
    fv2.INFO,
    "findings-v1",
)
STAND_IN_ITEM_CHARS = 120  # characters of one stand-in item
STAND_IN_LISTS = (  # the lists a stand-in fills, with the newest items kept
    ("state_changes", 8),
    ("errors", 4),
    ("standing_instructions", 4),
    ("open_items", 4),
    ("goal_signals", 3),
)


# ---- the test seam (Constraints: only the click context object) ---------------


@dataclasses.dataclass(frozen=True)
class HandoffSeam:
    """Test-only inputs. A test passes one through ``CliRunner.invoke(obj=...)``.

    No option, flag or environment variable names these, so a production call never
    has them: its context object is not a ``HandoffSeam``.
    """

    roles_file: Path | None = None
    agents_dir: Path | None = None
    briefs_dir: Path | None = None
    eval_runner: bool = False  # the eval-runner mark: allows the eval-only switches
    # set by the eval for one `accept`: the seconds the reply is judged by, which leave
    # out what its three proxy slots and reruns added; None: the clock of the run
    reply_seconds: float | None = None


def seam_of(ctx: click.Context) -> HandoffSeam:
    """The one place that reads the context object (F4); every verb goes through it."""
    return ctx.obj if isinstance(ctx.obj, HandoffSeam) else HandoffSeam()


def _verb(fn: Callable[..., Any]) -> Callable[..., Any]:
    """Hand the seam to a verb as its first argument."""

    @click.pass_context
    @functools.wraps(fn)
    def wrapper(ctx: click.Context, **kwargs: Any) -> Any:
        return fn(seam_of(ctx), **kwargs)

    return wrapper


def _eval_only(seam: HandoffSeam, switch: str) -> None:
    """The one guard of the eval-only switches (exit 2)."""
    if not seam.eval_runner:
        raise click.UsageError(
            f"{switch} is refused: the eval-runner mark of the context object is absent"
        )


# ---- printing ----------------------------------------------------------------


def _clean(value: Any) -> Any:
    """``redact_text`` over every string of a JSON-able value, keys included."""
    if isinstance(value, str):
        return redact_text(value, source_label=LABEL).text
    if isinstance(value, list | tuple):
        return [_clean(item) for item in value]
    if isinstance(value, dict):
        return {_clean(k): _clean(v) for k, v in value.items()}
    return value


def _emit(payload: dict[str, Any]) -> None:
    click.echo(json.dumps(_clean(payload), indent=2, ensure_ascii=False))


def _safe(value: Any, cap: int) -> str:
    """Redact all of ``value``, squeeze whitespace, redact again (joining lines can
    bring a name and its value together), then cut."""
    text = redact_text(str(value), source_label=LABEL).text
    return redact_text(" ".join(text.split()), source_label=LABEL).text[:cap]


def _fail(reason: str, code: int = EXIT_USAGE) -> NoReturn:
    """The failure line of ``publish.result_line``; OUT was not touched."""
    line = result_line(Result(code=code, reason=reason, output_unchanged=True))
    click.echo(line)
    raise click.exceptions.Exit(code)


@click.group(name="handoff")
def command() -> None:
    """Core verbs of /sc:handoff: prepare, accept, assemble, publish and helpers."""


# ---- run folder helpers ------------------------------------------------------


def _make_dirs(path: Path, created: list[Path]) -> None:
    """Create ``path`` and note every folder this call made, shallowest first."""
    missing = [p for p in (path, *path.parents) if not p.exists()]
    try:
        path.mkdir(parents=True, exist_ok=True)
    finally:
        created.extend(p for p in reversed(missing) if p.exists())


class _OutputDir(Exception):
    """The output folder cannot be made or written."""


def _ensure_out_dir(folder: Path, created: list[Path]) -> None:
    """Create the output folder and prove a file can be made in it."""
    try:
        _make_dirs(folder, created)
        with tempfile.TemporaryFile(dir=folder):
            pass
    except OSError as exc:
        raise _OutputDir from exc


def _undo(created: list[Path], run_dir: Path | None) -> None:
    """Remove what this call made: the run folder, then empty folders it made."""
    if run_dir is not None:
        shutil.rmtree(run_dir, ignore_errors=True)
    for folder in reversed(created):
        if folder != run_dir:
            try:
                folder.rmdir()
            except OSError:
                pass


def _out_at_prepare(out: Path) -> dict[str, Any]:
    try:
        raw = out.read_bytes()
    except FileNotFoundError:
        return {"exists": False, "sha256": None}
    return {"exists": True, "sha256": hashlib.sha256(raw).hexdigest()}


def _utc(moment: datetime) -> str:
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


# ---- prepare -----------------------------------------------------------------


def _sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _ladders(roles: Roles) -> dict[str, list[str]]:
    """The proven models of every seat list, in order; unproven ones are skipped."""
    return {
        seat: [m for m in roles.seats[seat] if route_ok(roles, m)]
        for seat in SEAT_NAMES
    }


def _preflight(seam: HandoffSeam) -> tuple[Roles, str, dict[str, bytes]]:
    """``(roles, roles file sha256, brief bytes)``: every check that needs no log.

    Fails with the result line, before anything is created.
    """
    if not panel.gateway_present():
        click.echo("set SUPERCLAUDE_REVIEW_ENV=gateway", err=True)
        _fail("env_not_gateway", EXIT_ROUTE)
    roles_path = seam.roles_file or Path(__file__).parent / "data" / ROLES_FILE
    try:
        roles = load_roles(roles_path)
        roles_sha = _sha256(roles_path.read_bytes())
    except (RolesError, OSError):
        _fail("internal_usage")
    if not release_minimum_ok(roles):
        _fail("route_unproven", EXIT_ROUTE)
    folders = (
        [seam.agents_dir]
        if seam.agents_dir
        else [Path.home() / ".claude" / "agents", Path(".claude") / "agents"]
    )
    for model in {m for ids in _ladders(roles).values() for m in ids}:
        if not any((f / f"{agent_name(model)}.md").is_file() for f in folders):
            _fail("route_unproven", EXIT_ROUTE)
    refs = seam.briefs_dir or Path(str(resources.files("superclaude"))).joinpath(
        *SKILL_REFS
    )
    try:
        briefs = {name: (refs / name).read_bytes() for name in BRIEF_FILES}
    except OSError:
        _fail("internal_usage")
    return roles, roles_sha, briefs


def _hashes(roles: Roles, roles_sha: str, briefs: dict[str, bytes]) -> dict[str, Any]:
    """The hashes the run state records. Nothing is written in a run folder: the run
    tiers go to a scratch folder, so a reused run needs no new folder."""
    with tempfile.TemporaryDirectory() as scratch:
        tiers_sha = write_run_tiers(roles, Path(scratch))
    template_sha = panel.sha256_json(panel.load_panel(TEMPLATE))
    brief_sha = {name: _sha256(raw) for name, raw in briefs.items()}
    policy = policy_sha256(
        RunInputs(
            tiers_sha256=tiers_sha,
            roles_sha256=roles_sha,
            template_sha256=template_sha,
            brief_sha256=brief_sha,
            schema_ids=SCHEMA_IDS,
            # the sources that build the document: a change in one stops reuse
            assembly_rules={
                m.__name__.rsplit(".", 1)[-1]: _sha256(Path(m.__file__).read_bytes())
                for m in (assemble_mod, contract, publish_mod)
            },
            budget=roles.budget,
        )
    )
    return {
        "policy_sha256": policy,
        "roles_sha256": roles_sha,
        "tiers_sha256": tiers_sha,
        "template_sha256": template_sha,
        "briefs": brief_sha,
    }


def _last_published(root: Path, out: Path) -> Path | None:
    """The run folder under ``root`` of the newest published run for ``out``."""
    found = []
    for folder in root.glob(f"{glob.escape(out.stem)}-hf-*"):
        try:
            state = load(folder)
            if state.out == str(out) and state.state == "published":
                found.append((state.started_at, folder.stat().st_mtime_ns, folder))
        except (OSError, TypeError, RunStateError):
            continue  # not a run folder that reads: it cannot be reused
    return max(found)[2] if found else None


def _write_chunk_files(
    plan: chunking.Plan, run_dir: Path, budget: Budget
) -> list[dict[str, Any]]:
    """``chunks/<id>.txt`` and its pages ``chunks/<id>.p<k>.txt``; their paths."""

    def put(name: str, lines: tuple[str, ...]) -> str:
        path = run_dir / "chunks" / name
        text = "".join(line + "\n" for line in lines)
        atomic_write(path, text.encode("utf-8", "replace"))  # as chunk.sha256 does
        return str(path)

    return [
        {
            "id": c.id,
            "ln_start": c.ln_start,
            "ln_end": c.ln_end,
            "text": put(f"{c.id}.txt", c.lines),
            "pages": [
                put(f"{c.id}.p{k}.txt", page.lines)
                for k, page in enumerate(chunking.pages(c, budget), 1)
            ],
        }
        for c in plan.chunks
    ]


@command.command(name="prepare")
@click.option("--log", "log", required=True, type=str, help="Session log to read.")
@click.option("--output", "output", type=str, help="Handoff file to write.")
@click.option("--run-root", "run_root", type=str, help="Folder of the run folders.")
@_verb
def prepare(seam: HandoffSeam, log: str, output: str | None, run_root: str | None):
    """Capture and reduce LOG, write the run folder and print its description."""
    roles, roles_sha, briefs = _preflight(seam)
    budget = roles.budget
    ladders = _ladders(roles)
    out = Path(
        os.path.abspath(output or Path.cwd() / DEFAULT_OUT_DIR / f"{Path(log).stem}.md")
    )
    root = Path(os.path.abspath(run_root)) if run_root else out.parent / RUNS_DIR
    created: list[Path] = []
    run_dir: Path | None = None
    try:
        cap = intake.capture(log)
        hashes = _hashes(roles, roles_sha, briefs)
        prior = _last_published(root, out)
        again = prior and rerun_result(
            prior, cap.covered_sha256, hashes["policy_sha256"]
        )
        if again:
            if again.code:  # OUT was edited since that run
                _finish(again)
            _emit(
                {
                    "schema": "handoff-prepare/1",
                    "run_id": again.run_id,
                    "run_dir": str(prior),
                    "out": again.out,
                    "state": "published",
                    "reused": True,
                    "status": again.status,
                    "result": result_line(again),
                }
            )
            return
        _ensure_out_dir(out.parent, created)
        out_at = _out_at_prepare(out)
        started = datetime.now(timezone.utc)
        run_id = f"hf-{started:%Y%m%dT%H%M%SZ}-{cap.covered_sha256[:8]}-{os.getpid()}"
        made = len(created)
        _make_dirs(root, created)
        for folder in created[made:]:
            folder.chmod(0o700)
        candidate = root / f"{out.stem}-{run_id}"
        os.mkdir(candidate, 0o700)  # exclusive: an existing folder raises
        os.chmod(candidate, 0o700)
        run_dir = candidate
        created.append(run_dir)
        atomic_write(run_dir / ".gitignore", "*\n")
        write_run_tiers(roles, run_dir)
        for name, raw in briefs.items():
            atomic_write(run_dir / "briefs" / name, raw)

        reduced = intake.reduce(cap, run_dir, budget=budget)
        facts = facts_mod.extract(reduced, reduced.records())
        plan = chunking.plan(reduced, budget)
        chunking.write_chunks(plan, run_dir, budget)
        chunking.write_waves(plan, run_dir)
        chunk_files = _write_chunk_files(plan, run_dir, budget)
        waves = chunking.waves(plan)
        wave_of = {cid: k for k, ids in enumerate(waves, 1) for cid in ids}
        skeleton = plan.skeleton
        state = RunState(
            run_id=run_id,
            out=str(out),
            out_at_prepare=out_at,
            source={
                **dataclasses.asdict(cap),
                "frozen_lines": reduced.frozen_lines,
                "format": reduced.format,
                "invalid_lines": reduced.invalid_lines,
                "type_histogram": reduced.type_histogram,
            },
            **hashes,
            budget=dataclasses.asdict(budget),
            n_max=plan.n_max,
            started_at=_utc(started),
            deadline_at=_utc(started + timedelta(seconds=budget.wall_s)),
            chunks=[
                {
                    "id": c.id,
                    "ln_start": c.ln_start,
                    "ln_end": c.ln_end,
                    "chars": c.chars,
                    "fidelity": c.fidelity,
                    "sha256": c.sha256,
                    "content_key": chunking.content_key(
                        c,
                        hashes["briefs"]["chunk-brief.md"],
                        ladders["summarizer"][0],
                        hashes["policy_sha256"],
                    ),
                    "wave": wave_of[c.id],
                    "state": "pending",
                    "attempts": [],
                }
                for c in plan.chunks
            ],
            skeleton=skeleton
            and {"ln_start": skeleton.ln_start, "ln_end": skeleton.ln_end},
            redactions=dict(facts.redactions),
        )
        save(run_dir, state)
    except intake.IntakeError as exc:
        _undo(created, run_dir)
        _fail(exc.reason, EXIT_SOURCE if exc.reason == intake.PREFIX_CHANGED else 2)
    except _OutputDir:
        _undo(created, run_dir)
        _fail("output_dir_not_writable")
    except (OSError, ValueError, RunStateError):
        _undo(created, run_dir)
        _fail("internal_usage")

    _emit(
        {
            "schema": "handoff-prepare/1",
            "run_id": run_id,
            "run_dir": str(run_dir),
            "out": str(out),
            "state": state.state,
            "reused": False,
            "frozen_lines": reduced.frozen_lines,
            "format": reduced.format,
            "invalid_lines": reduced.invalid_lines,
            "n_max": plan.n_max,
            "chunks": len(plan.chunks),
            "chunk_files": chunk_files,
            "skeleton": state.skeleton,
            "waves": waves,
            "agents": {
                seat: [{"model": m, "agent": agent_name(m)} for m in ids]
                for seat, ids in ladders.items()
            },
            "briefs": {name: str(run_dir / "briefs" / name) for name in briefs},
            "redactions": dict(facts.redactions),
            "budget": state.budget,
        }
    )


# ---- reading a run (never the log) -------------------------------------------


class _RunUnreadable(Exception):
    """The run folder is missing a file or holds one that does not read."""


def _load_run(run_dir: Path) -> Run:
    try:
        state = load(run_dir)
        facts_path = run_dir / facts_mod.FACTS_FILE
        data = read_json(facts_path, facts_mod.SCHEMA)
        summaries = tuple(
            json.loads(p.read_text(encoding="utf-8"))
            for p in sorted((run_dir / "summaries").glob("*.json"))
        )
    except (OSError, ValueError, TypeError, RunStateError) as exc:
        raise _RunUnreadable from exc
    facts = facts_mod.Facts(
        data=data, path=facts_path, redactions=dict(state.redactions)
    )
    return Run(state=state, facts=facts, summaries=summaries, run_dir=run_dir)


# ---- scan --------------------------------------------------------------------


@command.command(name="scan")
@click.option("--path", "path", type=str, help="File to scan.")
@click.option("--stdin", "use_stdin", is_flag=True, help="Scan standard input.")
@click.option("--redact", "redact", is_flag=True, help="Report the redacted text.")
@_verb
def scan(seam: HandoffSeam, path: str | None, use_stdin: bool, redact: bool):
    """Count secret hits by pattern name; exit 4 when a hit remains."""
    if bool(path) == use_stdin:
        raise click.UsageError("give exactly one of --path or --stdin")
    try:
        if use_stdin:
            text = sys.stdin.read()
        else:
            text = Path(str(path)).read_text(encoding="utf-8", errors="replace")
    except OSError:
        raise click.UsageError("cannot read the input") from None
    result = redact_text(text, source_label="scan")
    hits = dict(sorted(result.hits.items()))
    payload: dict[str, Any] = {
        "schema": "handoff-scan/1",
        "hits": hits,
        "total": sum(hits.values()),
        "redacted": redact,
    }
    if redact:
        payload["text"] = result.text
    _emit(payload)
    if hits and not redact:
        raise click.exceptions.Exit(EXIT_SECRET)


# ---- check -------------------------------------------------------------------


@command.command(name="check")
@click.option("--run", "run_dir", required=True, type=str, help="Run folder.")
@click.option("--draft", "draft", required=True, type=str, help="Document to check.")
@click.option("--final", "final", is_flag=True, help="Check mode final, not draft.")
@_verb
def check(seam: HandoffSeam, run_dir: str, draft: str, final: bool):
    """Run the document gates; print ``ok`` and ``failures``. Always exits 0."""
    failures: list[dict[str, str]] = []
    try:
        run = _load_run(Path(run_dir))
    except _RunUnreadable:
        failures.append({"code": "run_unreadable", "detail": ""})
        run = None
    try:
        text = Path(draft).read_text(encoding="utf-8", errors="replace")
    except OSError:
        failures.append({"code": "draft_unreadable", "detail": ""})
        text = None
    if run is not None and text is not None:
        found = contract.check(
            text,
            run.facts.data,
            int(run.state.source.get("frozen_lines") or 0),
            facts_mod.critical_facts(run.facts),
            "final" if final else "draft",
        )
        failures = [{"code": f.code, "detail": f.detail} for f in found]
    _emit({"schema": "handoff-check/1", "ok": not failures, "failures": failures})


# ---- fallback ----------------------------------------------------------------


def _stand_in(run: Run, chunk: dict[str, Any], pages: list[dict[str, Any]]) -> dict:
    """A facts-only summary of one chunk: items of ``facts.json`` inside its range."""
    first, last = chunk["ln_start"], chunk["ln_end"]
    data = run.facts.data

    def inside(ln: Any) -> bool:
        return isinstance(ln, int) and first <= ln <= last

    def item(text: Any, ln: int, **extra: Any) -> dict[str, Any]:
        return {"text": _safe(text, STAND_IN_ITEM_CHARS), "ln": ln, **extra}

    changes = [
        item(f["path"], f["last_ln"], kind="file")
        for f in data.get("files_edited") or []
        if inside(f.get("last_ln"))
    ]
    changes += [
        item(b["name"], b["first_ln"], kind="branch")
        for b in data.get("branches") or []
        if inside(b.get("first_ln"))
    ]
    commands = [c for c in data.get("commands") or [] if inside(c.get("ln"))]
    changes += [
        item(c["cmd"], c["ln"], kind="test" if c.get("test") else "command")
        for c in commands
    ]
    pending = data.get("pending_question")
    lists: dict[str, list[Any]] = {
        "goal_signals": [
            _safe(p["text"], STAND_IN_ITEM_CHARS)
            for p in data.get("human_prompts") or []
            if inside(p.get("ln"))
        ],
        "state_changes": changes,
        "open_items": (
            [item(pending["text"], pending["ln"], unresolved_at_chunk_end=True)]
            if pending and inside(pending.get("ln"))
            else []
        ),
        "standing_instructions": [
            item(f["text"], f["ln"])
            for f in data.get("critical") or []
            if f.get("kind") == "standing_instruction" and inside(f.get("ln"))
        ],
        "errors": [item(c["cmd"], c["ln"]) for c in commands if c.get("is_error")],
    }
    for name, keep in STAND_IN_LISTS:  # newest items only, in line order
        found = sorted(lists[name], key=lambda i: i["ln"] if isinstance(i, dict) else 0)
        lists[name] = found[-keep:]
    cited = {i["ln"] for v in lists.values() for i in v if isinstance(i, dict)}
    summary: dict[str, Any] = {
        "schema": "chunk-summary/1",
        "source": "facts",
        "range": [first, last],
        "goal_signals": lists["goal_signals"],
        "decisions": [],
        "ruled_out": [],
        "state_changes": lists["state_changes"],
        "open_items": lists["open_items"],
        "standing_instructions": lists["standing_instructions"],
        "errors": lists["errors"],
        # shortcut: a page with no fact in it is listed here, not cited
        "uncovered": [
            f"L{p['ln_start']}-{p['ln_end']}"
            for p in pages
            if not any(p["ln_start"] <= ln <= p["ln_end"] for ln in cited)
        ],
    }
    cap = int(run.state.budget.get("summary_chars") or Budget().summary_chars)
    names = [name for name, _ in STAND_IN_LISTS]
    while len(json.dumps(summary)) > cap:  # drop the oldest item of the longest list
        longest = max(names, key=lambda name: len(summary[name]))
        if not summary[longest]:
            break
        summary[longest] = summary[longest][1:]
    return summary


def _degrade(folder: Path, run: Run) -> Path:
    """Write the deterministic document and mark the run DEGRADED.

    Raises ``TransitionError`` when the run state forbids it.
    """
    state = run.state
    if state.state != "degraded":
        transition(state, "degraded")
    # the header must say DEGRADED, so it is built from a copy that records the
    # assembler as failed (the same as publish does)
    marked = dataclasses.replace(
        run,
        state=dataclasses.replace(
            state, assembler={**state.assembler, "fallback_used": True}
        ),
    )
    path = folder / DEGRADED_FILE
    atomic_write(path, fallback_document(marked))
    state.status = "DEGRADED"
    save(folder, state)
    return path


@command.command(name="fallback")
@click.option("--run", "run_dir", required=True, type=str, help="Run folder.")
@click.option(
    "--for",
    "target",
    required=True,
    type=click.Choice(["chunk", "document"]),
    help="A stand-in for one chunk (give its id), or the degraded document.",
)
@click.argument("chunk_id", required=False)
@_verb
def fallback(seam: HandoffSeam, run_dir: str, target: str, chunk_id: str | None):
    """Print a facts-only stand-in for a chunk, or write the degraded document."""
    if (target == "chunk") != bool(chunk_id):
        raise click.UsageError(
            "--for chunk needs a chunk id; --for document takes none"
        )
    folder = Path(run_dir)
    try:
        run = _load_run(folder)
    except _RunUnreadable:
        raise click.UsageError("cannot read the run folder") from None
    if target == "chunk":
        chunk = next((c for c in run.state.chunks if c.get("id") == chunk_id), None)
        if chunk is None:
            raise click.UsageError("no such chunk in this run")
        try:
            pages = read_json(folder / chunking.CHUNKS_FILE, chunking.CHUNKS_SCHEMA)
        except RunStateError:
            raise click.UsageError("cannot read the run folder") from None
        by_id = {c["id"]: c for c in pages["chunks"]}
        _emit(
            {
                "schema": "handoff-fallback/1",
                "for": "chunk",
                "chunk": chunk_id,
                "summary": _stand_in(run, chunk, by_id[chunk_id]["pages"]),
            }
        )
        return
    try:
        path = _degrade(folder, run)
    except TransitionError:
        raise click.UsageError("the run state forbids the degraded document") from None
    _emit(
        {
            "schema": "handoff-fallback/1",
            "for": "document",
            "path": str(path),
            "status": run.state.status,
        }
    )


# ---- accept ------------------------------------------------------------------

COMPLETION_OF = {
    "failed": "failed",
    "timed_out": "timed_out",
    "incomplete": "truncated",
}
ASSEMBLER_STATE = {"draft-1": "assembling", "draft-2": "revising"}
CHECK_CODES = ("draft_invalid", "fixmap_invalid")  # the draft or its fix map failed


@dataclasses.dataclass
class _Call:
    """One ``accept`` call: the run as loaded, the arguments and the reply."""

    folder: Path
    run: Run
    roles: Roles
    role: str
    subject: str
    attempt: int
    model: str
    sha: str  # of the reply bytes, or of the reported completion word
    text: str | None = None  # None when only a completion is reported
    completion: str | None = None
    hit: bool = False  # the reply holds a secret
    no_fallback: bool = False  # eval only: one model per seat, no ladder
    reply_seconds: float | None = None  # eval only: see ``HandoffSeam``
    now: datetime = dataclasses.field(default_factory=accept_mod.utcnow)
    dirty: bool = False

    @property
    def state(self) -> RunState:
        return self.run.state


def _late(call: _Call, opened: str | None, seconds: int) -> bool:
    if call.reply_seconds is None or not opened:
        return accept_mod.is_late(opened, seconds, call.now)
    return call.reply_seconds > seconds


def _result(call: _Call, accepted: bool, code: str, step: str, **extra: Any) -> dict:
    return {
        "schema": "handoff-accept/1",
        "accepted": accepted,
        "code": code,
        "next": step,
        "role": call.role,
        "subject": call.subject,
        "attempt": call.attempt,
        "dropped_items": 0,
        "bad_ln": 0,
        "warnings": [],
        "failures": [],
        **extra,
    }


def _commit(call: _Call) -> None:
    try:
        save(call.folder, call.state)
    except RunStateError:
        raise click.UsageError("cannot save the run state") from None
    call.dirty = False


def _record(call: _Call, completion: str, code: str | None, opened: str | None) -> dict:
    """Record the attempt in the run state and append its ``models.jsonl`` row."""
    state = call.state
    closed = accept_mod.stamp(call.now)
    attempt = record_attempt(
        state,
        role=call.role,
        subject=call.subject,
        requested_model=call.model,
        completion=completion,
        agent=agent_name(call.model),
        code=code,
        call_id=f"{call.role}-{call.subject}-{call.attempt}",
        opened_at=opened or closed,
        closed_at=closed,
    )
    attempt["reply_sha256"] = call.sha  # for the identical-replay rule
    start = accept_mod.parse_stamp(opened) if opened else None
    row = accept_mod.model_row(
        state=state,
        roles=call.roles,
        role=call.role,
        subject=call.subject,
        attempt=call.attempt,
        model=call.model,
        completion=completion,
        seconds=round((call.now - start).total_seconds(), 1) if start else None,
    )
    accept_mod.append_row(call.folder, row)
    call.dirty = True
    return attempt


def _after_failure(call: _Call, role: str) -> str:
    """``accept.after_failure``; with ``--no-fallback`` no other model is offered."""
    step = accept_mod.after_failure(call.roles, role, call.attempt, call.model)
    if call.no_fallback and step.startswith("retry_next_model"):
        return "stand_in"
    return step


def _write_json(path: Path, body: dict[str, Any]) -> None:
    atomic_write(path, json.dumps(body, indent=2, ensure_ascii=False) + "\n")


def _write_stand_in(
    call: _Call, chunk: dict[str, Any], pages: list[dict[str, Any]], reason: str
) -> None:
    """Write the facts-only summary of ``chunk`` and settle it as ``stand_in``."""
    summary = _stand_in(call.run, chunk, pages)
    _write_json(call.folder / "summaries" / f"{chunk['id']}.json", summary)
    chunk["state"] = "stand_in"
    call.state.budget_events.append(
        {
            "t": accept_mod.stamp(call.now),
            "kind": "stand_in",
            "detail": f"{chunk['id']}: {reason}",
        }
    )
    call.dirty = True


def _chunk_pages(folder: Path) -> dict[str, list[dict[str, Any]]]:
    try:
        meta = read_json(folder / chunking.CHUNKS_FILE, chunking.CHUNKS_SCHEMA)
    except RunStateError:
        raise click.UsageError("cannot read the run folder") from None
    return {c["id"]: c["pages"] for c in meta["chunks"]}


def _chunk_text(call: _Call, chunk_id: str) -> str:
    try:
        return accept_mod.chunk_text(call.folder, call.state, chunk_id)
    except (OSError, ValueError, StopIteration, RunStateError):
        raise click.UsageError("cannot read the run folder") from None


def _accept_chunk(call: _Call) -> dict:
    state = call.state
    chunk = next(c for c in state.chunks if c["id"] == call.subject)
    if chunk["state"] in accept_mod.SETTLED:
        return _result(call, False, "chunk_settled", "done")
    pages = _chunk_pages(call.folder)
    opened = accept_mod.opened_at(state, "chunk", call.subject)
    seconds = accept_mod.allowance(
        Budget(**state.budget), "chunk", call.subject, call.attempt
    )
    checked = accept_mod.Checked()
    if call.completion:
        completion, code = COMPLETION_OF[call.completion], call.completion
    elif call.hit:
        completion, code = "invalid", "scan_hit"
    elif accept_mod.wave_blocked(state, chunk):
        completion, code = "failed", "wave_order"
    elif _late(call, opened, seconds):
        completion, code = "timed_out", "timed_out"
    else:
        cap = int(state.budget.get("summary_chars") or Budget().summary_chars)
        checked = accept_mod.check_chunk_reply(
            call.text or "",
            chunk["ln_start"],
            chunk["ln_end"],
            pages[chunk["id"]],
            cap,
            lambda: _chunk_text(call, chunk["id"]),
        )
        completion, code = (
            ("invalid", checked.code) if checked.code else ("complete", None)
        )

    if state.state == "prepared":
        transition(state, "mapping")
    attempt = _record(call, completion, code, opened)
    chunk["attempts"].append(attempt)

    retry = None
    if code is None and checked.summary is not None:
        _write_json(call.folder / "summaries" / f"{chunk['id']}.json", checked.summary)
        facts_only = checked.summary["source"] == "facts"
        chunk["state"] = "stand_in" if facts_only else "accepted"
    else:
        step = _after_failure(call, "chunk")
        if step == "stand_in":
            _write_stand_in(call, chunk, pages[chunk["id"]], "attempts_exhausted")
        else:
            chunk["state"], retry = "running", step
    limit = accept_mod.limit_hit(state, call.now)
    if limit:  # no new wave opens: every chunk still open gets a stand-in
        state.budget_events.append(
            {"t": accept_mod.stamp(call.now), "kind": limit, "detail": "no new wave"}
        )
        for other in state.chunks:
            if other["state"] not in accept_mod.SETTLED:
                _write_stand_in(call, other, pages[other["id"]], limit)
        retry = None

    if limit or (
        chunk["state"] in accept_mod.SETTLED
        and accept_mod.wave_done(state, chunk["wave"])
    ):
        ids = [] if limit else accept_mod.next_wave_ids(state, chunk["wave"])
        step = " ".join(["wave_closed", *ids])
    elif retry:
        step = retry
    else:
        step = "done" if chunk["state"] == "accepted" else "stand_in"
    attempt["accepted"], attempt["next"] = code is None, step
    return _result(
        call,
        code is None,
        code or "ok",
        step,
        chunk_state=chunk["state"],
        dropped_items=checked.dropped,
        bad_ln=checked.bad_ln,
        warnings=checked.warnings,
        failures=[{"code": code, "detail": d} for d in checked.details or [""]]
        if code
        else [],
    )


def _check_draft(call: _Call, text: str) -> list[dict[str, str]]:
    run = call.run
    found = contract.check(
        text,
        run.facts.data,
        int(run.state.source.get("frozen_lines") or 0),
        facts_mod.critical_facts(run.facts),
        "draft",
    )
    return [{"code": f.code, "detail": f.detail} for f in found]


def _judge_draft(call: _Call) -> tuple[str, str | None, list[dict[str, str]]]:
    """``(draft text, fix map section or None, failures)`` of an assembler reply."""
    text, fixmap = call.text or "", None
    if call.subject == "draft-2":  # the revised draft must carry a valid fix map (F1)
        parsed = parse_fixmap(text)
        if not parsed["ok"]:
            bad = [
                {"code": "fixmap_invalid", "detail": e["msg"]} for e in parsed["errors"]
            ]
            return text, None, bad
        text, fixmap = accept_mod.split_fixmap(text)
    return text, fixmap, _check_draft(call, text)


def _accept_assembler(call: _Call) -> dict:
    state, folder, subject = call.state, call.folder, call.subject
    if (folder / f"{subject}.md").exists():
        return _result(call, False, "subject_settled", "done")
    prior = [
        a
        for a in state.attempts
        if a["role"] == "assembler" and a["subject"] == subject
    ]
    repaired = any(a.get("code") in CHECK_CODES for a in prior)
    opened = accept_mod.opened_at(state, "assembler", subject)
    seconds = accept_mod.allowance(
        Budget(**state.budget), "assembler", subject, call.attempt
    )
    draft, fixmap, failures, transport = "", None, [], True
    if call.completion:
        completion, code = COMPLETION_OF[call.completion], call.completion
    elif call.hit:
        completion, code = "invalid", "scan_hit"
    elif _late(call, opened, seconds):
        completion, code = "timed_out", "timed_out"
    else:
        transport = False
        draft, fixmap, failures = _judge_draft(call)
    trimmed = False
    if (
        failures
        and repaired
        and all(f["code"] in accept_mod.CAP_ONLY for f in failures)
    ):
        shorter = (
            contract.trim(  # a repair that fails only on the caps is trimmed once (F10)
                draft, critical=facts_mod.critical_facts(call.run.facts), mode="draft"
            )
        )
        if not _check_draft(call, shorter):
            draft, failures, trimmed = shorter, [], True
    if not transport:
        if failures:
            bad = failures[0]["code"] == "fixmap_invalid"
            completion, code = "invalid", "fixmap_invalid" if bad else "draft_invalid"
        else:
            completion, code = "complete", "trimmed" if trimmed else None

    attempt = _record(call, completion, code, opened)
    state.assembler.setdefault("attempts", []).append(attempt)
    if not transport and not failures:
        atomic_write(folder / f"{subject}.md", draft.rstrip("\n") + "\n")
        if fixmap is not None:
            atomic_write(folder / "fixmap-2.md", fixmap)
            if state.rounds:  # a reviewed round: carry the fixes into the ledger
                _revise_ledger(call)
        state.assembler["repair_used"] = repaired
        attempt["accepted"], attempt["next"] = True, "done"
        return _result(call, True, code or "ok", "done")

    if transport:
        step = _after_failure(call, "assembler")
    else:
        step = "stand_in" if repaired else "retry_same"
    if step != "stand_in" and _note_limit(state, call.now, "no assembler retry"):
        step = "stand_in"  # design 7.1
    attempt["accepted"] = False
    if step != "stand_in":
        attempt["next"] = step
        state.assembler["repair_used"] = repaired or not transport
        return _result(call, False, code or "", step, failures=failures)
    # the repair failed too, or no model is left: the deterministic document, DEGRADED
    state.assembler["fallback_used"] = True
    attempt["next"] = "done"
    _commit(call)
    try:
        _degrade(folder, _load_run(folder))
    except (_RunUnreadable, TransitionError):
        raise click.UsageError("the run state forbids the degraded document") from None
    return _result(call, False, code or "", "done", failures=failures, degraded=True)


def _revise_ledger(call: _Call) -> None:
    """Run the ledger revision once: ``draft-2.md`` now exists, so no later call gets
    here (a second run would shift the ledger's spans again).

    shortcut: a failure or crash here leaves ``ledger_revised`` unset, so round 2 is
    refused; abort the run and start again, or add a retry if that happens in practice.
    """
    try:
        engine.revise_ledger(engine.EngineRun(call.folder, call.roles))
    except (engine.EngineError, OSError, ValueError):
        raise click.UsageError("the ledger revision failed") from None
    call.state.assembler["ledger_revised"] = True


def _current_round(state: RunState, n: int) -> dict[str, Any]:
    """Round ``n`` while it is open: the run is reviewing and it has no verdict."""
    last = state.rounds[-1] if state.rounds else {}
    if state.state != "reviewing" or last.get("n") != n or last.get("verdict"):
        raise click.UsageError(f"round {n} is not open in this run")
    return last


def _next_model(roles: Roles, rows: list[dict], row: dict) -> str | None:
    """The fallback a failed seat is re-dispatched to: proven (F2) and not already
    seated or promised to a seat of this round (F7)."""
    keys = ("requested_model", "redispatched_from", "retry_model")
    taken = {r.get(key) for r in rows for key in keys}
    return next(
        (m for m in row["fallbacks"] if route_ok(roles, m) and m not in taken), None
    )


def _note_limit(state: RunState, now: datetime, detail: str) -> str | None:
    """``deadline`` or ``token_ceiling`` once reached, recorded as a budget event."""
    limit = accept_mod.limit_hit(state, now)
    if limit:
        state.budget_events.append(
            {"t": accept_mod.stamp(now), "kind": limit, "detail": detail}
        )
    return limit


def _accept_reviewer(call: _Call) -> dict:
    state = call.state
    entry = state.rounds[-1]  # checked by the precondition
    reviewer_id = call.subject.split("/", 1)[1]
    rows = entry["reviewers"]
    row = next(r for r in rows if r["reviewer_id"] == reviewer_id)
    prior = [
        a
        for a in state.attempts
        if a["role"] == "reviewer" and a["subject"] == call.subject
    ]
    opened = prior[-1]["closed_at"] if prior else entry["opened_at"]
    budget = Budget(**state.budget)
    seconds = budget.a_retry if call.attempt > 1 else budget.a_review
    text = ""
    if call.completion:
        completion, code = COMPLETION_OF[call.completion], call.completion
    elif call.hit:
        completion, code = "invalid", "scan_hit"
    elif _late(call, opened, seconds):
        completion, code = "timed_out", "timed_out"
    else:
        completion, code, text = "complete", None, call.text or ""
    # shortcut: the round manifest is saved before the run state, so a crash between
    # the two makes a completed seat refuse the replay; abort the run and start again
    try:
        recorded = engine.record_reviewer(
            engine.EngineRun(call.folder, call.roles),
            entry["n"],
            reviewer_id,
            completion,
            text,
        )
    except (engine.EngineError, mf.ManifestError, OSError, ValueError):
        raise click.UsageError("cannot record the reply in the round") from None
    if recorded != completion:
        completion, code = recorded, "reply_invalid"

    if call.attempt > 1:  # the re-dispatch ran: the seat names the model that ran
        row["redispatched_from"] = row["requested_model"]
        row["requested_model"] = row["retry_model"]
    attempt = _record(call, completion, code, opened)
    row["completion"] = completion
    step = "done"
    if (
        completion != "complete"
        and call.attempt == 1
        and not _note_limit(state, call.now, "no re-dispatch")  # design 7.1
    ):
        model = None if call.no_fallback else _next_model(call.roles, rows, row)
        if model:
            row["retry_model"] = model
            step = f"retry_next_model {agent_name(model)}"
    attempt["accepted"], attempt["next"] = code is None, step
    return _result(call, code is None, code or "ok", step)


def _dispatch(call: _Call, prior: list[dict[str, Any]]) -> dict:
    same = next((a for a in prior if a["n"] == call.attempt), None)
    if same is not None:  # idempotent per (run, subject, attempt)
        step = same.get("next") or "done"
        if same.get("reply_sha256") == call.sha:
            code = same.get("code") or "ok"
            return _result(call, bool(same.get("accepted")), code, step, replayed=True)
        return _result(call, False, "identity_conflict", step)
    accepters = {
        "chunk": _accept_chunk,
        "assembler": _accept_assembler,
        "reviewer": _accept_reviewer,
    }
    return accepters[call.role](call)


def _precondition(state: RunState, role: str, subject: str, attempt: int, done: int):
    if role == "chunk":
        if not any(c["id"] == subject for c in state.chunks):
            raise click.UsageError("no such chunk in this run")
        if state.state not in ("prepared", "mapping"):
            raise click.UsageError("the run state forbids a chunk reply")
    elif ASSEMBLER_STATE.get(subject) != state.state:
        raise click.UsageError(
            "the subject or the run state does not fit a draft reply"
        )
    if attempt > done + 1:
        raise click.UsageError("attempt out of order")


def _precondition_reviewer(
    state: RunState,
    n: int,
    reviewer_id: str,
    subject: str,
    attempt: int,
    model: str,
    done: int,
) -> None:
    entry = _current_round(state, n)
    if subject != f"draft-{n}":
        raise click.UsageError(f"the subject of round {n} is draft-{n}")
    row = next((r for r in entry["reviewers"] if r["reviewer_id"] == reviewer_id), None)
    if row is None:
        raise click.UsageError("no such reviewer in this round")
    if attempt > done + 1:
        raise click.UsageError("attempt out of order")
    # a replay is judged by its bytes; a new attempt must name the model dispatched:
    # the seat's model, then the one re-dispatch this verb offered
    expected = {1: row["requested_model"], 2: row.get("retry_model")}.get(attempt)
    if attempt > done and model != expected:
        raise click.UsageError("that attempt and model were not dispatched")


@command.command(name="accept")
@click.option("--run", "run_dir", required=True, type=str, help="Run folder.")
@click.option(
    "--role",
    "role",
    required=True,
    type=click.Choice(["chunk", "assembler", "reviewer"]),
    help="Who wrote the reply.",
)
@click.option(
    "--subject", "subject", required=True, type=str, help="Chunk id or draft-<n>."
)
@click.option("--round", "round_n", type=click.IntRange(1, 2), help="Reviewers only.")
@click.option("--reviewer-id", "reviewer_id", type=str, help="Reviewers only.")
@click.option("--attempt", "attempt", required=True, type=click.IntRange(min=1))
@click.option("--model", "model", required=True, type=str, help="Requested model id.")
@click.option("--reply-file", "reply_file", type=str, help="File in <run>/staging/.")
@click.option(
    "--completion",
    "completion",
    type=click.Choice(["failed", "timed_out", "incomplete"]),
    help="No reply came back: report how the call ended.",
)
@click.option("--no-fallback", "no_fallback", is_flag=True, help="Eval runner only.")
@_verb
def accept(
    seam: HandoffSeam,
    run_dir: str,
    role: str,
    subject: str,
    round_n: int | None,
    reviewer_id: str | None,
    attempt: int,
    model: str,
    reply_file: str | None,
    completion: str | None,
    no_fallback: bool,
):
    """Scan, judge and record one reply; print the next action of the ladder."""
    if no_fallback:
        _eval_only(seam, "--no-fallback")
    if bool(reply_file) == bool(completion):
        raise click.UsageError("give exactly one of --reply-file or --completion")
    if role == "reviewer":
        if round_n is None or not reviewer_id:
            raise click.UsageError("--role reviewer needs --round and --reviewer-id")
    elif round_n is not None or reviewer_id is not None:
        raise click.UsageError("--round and --reviewer-id are for reviewers only")
    folder = Path(run_dir)
    try:
        run = _load_run(folder)
    except _RunUnreadable:
        raise click.UsageError("cannot read the run folder") from None
    try:
        roles = load_roles(seam.roles_file)
    except RolesError:
        raise click.UsageError("cannot read the roles file") from None
    # a reviewer's attempts are counted per round and seat
    key = f"{subject}/{reviewer_id}" if role == "reviewer" else subject
    prior = [a for a in run.state.attempts if a["role"] == role and a["subject"] == key]
    if role == "reviewer":
        _precondition_reviewer(
            run.state, round_n, reviewer_id, subject, attempt, model, len(prior)
        )
    else:
        _precondition(run.state, role, subject, attempt, len(prior))

    staged: Path | None = None
    zero = False
    try:
        if reply_file:
            try:
                staged, raw = accept_mod.read_staged(folder, reply_file)
            except accept_mod.StagingError:
                raise click.UsageError(
                    "the reply file must be a plain file in the staging folder of the run"
                ) from None
            text = raw.decode("utf-8", "replace")
            zero = accept_mod.has_secret(text)
            sha, extra = hashlib.sha256(raw).hexdigest(), {"text": text, "hit": zero}
        else:
            sha = hashlib.sha256(f"completion:{completion}".encode()).hexdigest()
            extra = {"completion": completion}
        extra["no_fallback"] = no_fallback
        extra["reply_seconds"] = seam.reply_seconds
        call = _Call(folder, run, roles, role, key, attempt, model, sha, **extra)
        result = _dispatch(call, prior)
        if call.dirty:
            _commit(call)
    finally:
        if staged is not None:
            accept_mod.discard(staged, zero=zero)
    _emit(result)


# ---- assemble ----------------------------------------------------------------

DRAFT_STATES = ("mapping", "assembling")  # run states that allow --step draft


def _read_summaries(folder: Path, chunks: list[dict[str, Any]]) -> dict[str, dict]:
    """The summary or stand-in of every chunk; a chunk without one refuses the step."""
    missing = [
        c["id"]
        for c in chunks
        if not (folder / "summaries" / f"{c['id']}.json").is_file()
    ]
    if missing:
        raise click.UsageError(f"no summary or stand-in for chunk {', '.join(missing)}")
    try:
        return {
            c["id"]: json.loads(
                (folder / "summaries" / f"{c['id']}.json").read_text(encoding="utf-8")
            )
            for c in chunks
        }
    except (OSError, ValueError):
        raise click.UsageError("cannot read the run folder") from None


SUMMARIES_FILE = "summaries.json"  # what each reviewer gets beside draft and log


def reviewer_summaries(folder: Path, chunks: list[dict[str, Any]]) -> Path:
    """The readers' summaries in chunk order, as one file for the reviewers. Indented,
    so a paged read does not cut a long line."""
    summaries = _read_summaries(folder, chunks)
    path = folder / SUMMARIES_FILE
    body = [summaries[c["id"]] for c in chunks]
    atomic_write(path, json.dumps(body, indent=1, ensure_ascii=False) + "\n")
    return path


def _assemble_draft(folder: Path, run: Run, budget: Budget) -> tuple[str, str]:
    """Write ``assembler-input.json``; ``(its path, its text)``."""
    state = run.state
    if state.state not in DRAFT_STATES:
        raise click.UsageError("the run state forbids assembling a draft")
    summaries = _read_summaries(folder, state.chunks)
    try:
        frozen = chunking.load_lines(folder / intake.FROZEN_FILE)
        text = assemble_mod.build_draft_input(
            run_id=state.run_id,
            frozen_lines=int(state.source.get("frozen_lines") or 0),
            chunks=state.chunks,
            summaries=summaries,
            skeleton=state.skeleton,
            facts=run.facts.data,
            frozen=frozen,
            cap=budget.assembler_input_chars,
        )
    except OSError:
        raise click.UsageError("cannot read the run folder") from None
    except assemble_mod.TooLarge:
        raise click.UsageError("the assembler input does not fit its budget") from None
    path = folder / assemble_mod.INPUT_FILE
    atomic_write(path, text)
    if state.state == "mapping":
        transition(state, "assembling")
        _save(folder, state)
    return str(path), text


def _assemble_revise(folder: Path, run: Run) -> tuple[str, str, list[str]]:
    """Write ``revise-input.json``; ``(its path, its text, the blocking row ids)``."""
    state = run.state
    if state.state != "revising":
        raise click.UsageError("the run state forbids a revision bundle")
    try:
        book = ledger_mod.load(str(folder / "ledger.json"))
        draft = (folder / "draft-1.md").read_text(encoding="utf-8")
    except (ledger_mod.LedgerError, OSError):
        raise click.UsageError("cannot read the ledger or the first draft") from None
    rows = assemble_mod.blocking_rows(book)
    if not rows:
        raise click.UsageError("no blocking row is open or regressed")
    text = assemble_mod.build_revise_input(
        run_id=state.run_id, draft_name="draft-1.md", draft_text=draft, rows=rows
    )
    path = folder / assemble_mod.REVISE_FILE
    atomic_write(path, text)
    return str(path), text, [r["lid"] for r in rows]


def _save(folder: Path, state: RunState) -> None:
    try:
        save(folder, state)
    except RunStateError:
        raise click.UsageError("cannot save the run state") from None


@command.command(name="assemble")
@click.option("--run", "run_dir", required=True, type=str, help="Run folder.")
@click.option(
    "--step",
    "step",
    required=True,
    type=click.Choice(["draft", "revise"]),
    help="Build the first assembler input, or the bundle for the revised draft.",
)
@_verb
def assemble(seam: HandoffSeam, run_dir: str, step: str):
    """Build the assembler input of STEP; print the agent ladder and the brief path."""
    folder = Path(os.path.abspath(run_dir))
    try:
        run = _load_run(folder)
    except _RunUnreadable:
        raise click.UsageError("cannot read the run folder") from None
    try:
        roles = load_roles(seam.roles_file)
    except RolesError:
        raise click.UsageError("cannot read the roles file") from None
    state = run.state
    ids: list[str] | None = None
    if step == "draft":
        path, text = _assemble_draft(folder, run, Budget(**state.budget))
    else:
        path, text, ids = _assemble_revise(folder, run)
    # prepare copied the brief files into <run>/briefs/ and recorded their hashes
    brief = folder.joinpath(*assemble_mod.BRIEF_PATH)
    limit = _note_limit(state, accept_mod.utcnow(), "no assembler call")
    models = [] if limit else accept_mod.ladder(roles, "assembler")
    payload: dict[str, Any] = {
        "schema": "handoff-assemble/1",
        "step": step,
        "run_id": state.run_id,
        "subject": "draft-1" if step == "draft" else "draft-2",
        "input": path,
        "input_chars": len(text),
        "agents": [{"model": m, "agent": agent_name(m)} for m in models],
        "brief": str(brief),
        "brief_sha256": state.briefs.get(brief.name) or state.briefs.get(brief.stem),
    }
    if ids is not None:
        payload["ids"] = ids
    if limit:  # design 7.1: no new call is opened; the run ends DEGRADED
        _degrade(folder, run)
        payload["degraded"] = [{"slot_id": "all", "reason": limit}]
        payload["state"] = state.state
    _emit(payload)


# ---- review rounds -------------------------------------------------------------


def _run_and_roles(seam: HandoffSeam, run_dir: str) -> tuple[Path, Run, Roles]:
    folder = Path(os.path.abspath(run_dir))
    try:
        run = _load_run(folder)
    except _RunUnreadable:
        raise click.UsageError("cannot read the run folder") from None
    try:
        roles = load_roles(seam.roles_file)
    except RolesError:
        raise click.UsageError("cannot read the roles file") from None
    return folder, run, roles


def _arm_models(path: str, roles: Roles) -> list[str]:
    """The models of one arms entry: 2 to 4 ids of the roles file, repeats allowed."""
    try:
        models = json.loads(Path(path).read_text(encoding="utf-8"))["models"]
        ok = isinstance(models, list) and 2 <= len(models) <= MAX_ARM_SEATS
        ok = ok and all(m in roles.models for m in models)
    except (OSError, ValueError, KeyError, TypeError):
        ok = False
    if not ok:
        raise click.UsageError(
            "--resolution-file must hold an arms entry with 2 to 4 models of the "
            "roles file"
        )
    return models


def _open_arm(
    run: engine.EngineRun, state: RunState, n: int, models: list[str]
) -> engine.RoundInfo:
    """Eval only: open round N with exactly the arm's models as its reviewers.

    The arm is the seating under test, so the panel is not resolved and the assembler
    class rule does not remove a seat.
    """
    ids = ["ra-1", *(f"rb-{i}" for i in range(1, len(models)))]
    resolution = {
        "schema": panel.RESOLUTION_SCHEMA,
        "run_id": state.run_id,
        "review_kind": "first" if n == 1 else "re-review",
        "reviewers": [
            {"reviewer_id": rid, "model": model, "fallbacks": []}
            for rid, model in zip(ids, models)
        ],
        "excluded": {"models": []},
        "template_sha256": state.template_sha256,
        "tiers_sha256": state.tiers_sha256,
    }
    return engine.open_round(run, n, arm=resolution)


@command.group(name="round")
def round_group() -> None:
    """Open and close one review round."""


@round_group.command(name="open")
@click.option("--run", "run_dir", required=True, type=str, help="Run folder.")
@click.option("--n", "n", required=True, type=click.IntRange(1, 2), help="Round.")
@click.option("--resolution-file", "resolution_file", help="Eval runner only.")
@_verb
def round_open(seam: HandoffSeam, run_dir: str, n: int, resolution_file: str | None):
    """Resolve the reviewers of round N; print what to dispatch."""
    if resolution_file:
        _eval_only(seam, "--resolution-file")
    folder, run, roles = _run_and_roles(seam, run_dir)
    state = run.state
    arm = _arm_models(resolution_file, roles) if resolution_file else None
    if n == 1:
        ready = state.state == "assembling" and not state.rounds
    else:  # the accept of draft-2 must have revised the ledger
        ready = state.state == "revising" and state.assembler.get("ledger_revised")
    if not ready or not (folder / f"draft-{n}.md").is_file():
        raise click.UsageError(f"the run state forbids opening round {n}")
    limit = _note_limit(state, accept_mod.utcnow(), "no review round")
    if limit:  # design 7.1: no new call is opened; the run ends DEGRADED
        _degrade(folder, run)
        _emit(
            {
                "schema": "handoff-round/1",
                "run_id": state.run_id,
                "n": n,
                "subject": f"draft-{n}",
                "reviewers": [],
                "degraded": [{"slot_id": "all", "reason": limit}],
                "state": state.state,  # no round was opened, so none is closed
            }
        )
        return
    summaries = reviewer_summaries(folder, state.chunks)
    try:
        engine_run = engine.EngineRun(folder, roles)
        info = (
            _open_arm(engine_run, state, n, arm)
            if arm
            else engine.open_round(engine_run, n)
        )
    except (
        engine.EngineError,
        panel.NoModelAvailable,
        mf.ManifestError,
        OSError,
        ValueError,
    ) as exc:
        raise click.UsageError(f"cannot open the round: {_safe(exc, 300)}") from None
    rows = [
        {
            "reviewer_id": r["reviewer_id"],
            "requested_model": r["model"],
            "lens": r["lens"],
            "completion": None,
            "fallbacks": r["fallbacks"],
        }
        for r in info.reviewers
    ]
    state.rounds.append(
        {
            "n": n,
            "opened_at": accept_mod.stamp(accept_mod.utcnow()),
            "reviewers": rows,
            "verdict": None,
            **({"arm": True} if arm else {}),
        }
    )
    transition(state, "reviewing")
    _save(folder, state)
    seated = {row["requested_model"] for row in rows}
    brief = folder / "briefs" / f"{engine.BRIEF}.md"
    _emit(
        {
            "schema": "handoff-round/1",
            "run_id": state.run_id,
            "n": n,
            "subject": f"draft-{n}",
            "reviewers": [
                {
                    "reviewer_id": row["reviewer_id"],
                    "lens": row["lens"],
                    # the seat's model, then those a single re-dispatch may use
                    "agents": [
                        {"model": m, "agent": agent_name(m)}
                        for m in [
                            row["requested_model"],
                            *(
                                f
                                for f in row["fallbacks"]
                                if route_ok(roles, f) and f not in seated
                            ),
                        ]
                    ],
                }
                for row in rows
            ],
            "evidence": {
                "frozen": str(folder / intake.FROZEN_FILE),
                "draft": str(folder / f"draft-{n}.md"),
                "summaries": str(summaries),
            },
            "brief": str(brief),
            "brief_sha256": state.briefs.get(brief.name),
            "excluded": info.excluded,
            "degraded": info.degraded,
        }
    )


@round_group.command(name="close")
@click.option("--run", "run_dir", required=True, type=str, help="Run folder.")
@click.option("--n", "n", required=True, type=click.IntRange(1, 2), help="Round.")
@_verb
def round_close(seam: HandoffSeam, run_dir: str, n: int):
    """Merge the replies of round N; print the verdict and move the run on."""
    folder, run, roles = _run_and_roles(seam, run_dir)
    state = run.state
    entry = _current_round(state, n)
    rows = entry["reviewers"]
    missing = [row for row in rows if row["completion"] is None]
    if missing and not _note_limit(state, accept_mod.utcnow(), "reviewers missing"):
        raise click.UsageError("a reviewer of this round has no recorded reply")
    try:
        for row in missing:  # after a limit an unfinished seat counts as not completed
            engine.record_reviewer(
                engine.EngineRun(folder, roles), n, row["reviewer_id"], "timed_out", ""
            )
            row["completion"] = "timed_out"
        verdict = engine.close_round(engine.EngineRun(folder, roles), n)
    except (engine.EngineError, mf.ManifestError, OSError, ValueError) as exc:
        raise click.UsageError(f"cannot close the round: {_safe(exc, 300)}") from None
    # the engine knows the resolved models only; a re-dispatched seat ran another one
    ran = {row["reviewer_id"]: row["requested_model"] for row in rows}
    for reviewer in verdict["reviewers"]:
        reviewer["requested_model"] = ran[reviewer["reviewer_id"]]
    reasons = list(verdict["reasons"])
    lenses = publish_mod.required_lenses(entry)
    if rows and lenses - set(verdict["lenses_complete"]):
        reasons.append("lens_not_completed")
    if n == 2 and verdict["blocking_ids"]:
        reasons.append("blocking_open")
    entry["verdict"] = {
        "decision": verdict["decision"],
        "blocking_ids": verdict["blocking_ids"],
        "reasons": reasons,
    }
    extra: dict[str, Any] = {}
    if reasons:  # DEGRADED: only the diagnostic document is written
        try:
            extra["diagnostic"] = str(_degrade(folder, run))
        except TransitionError:
            raise click.UsageError(
                "the run state forbids the degraded document"
            ) from None
    else:
        transition(state, "revising" if verdict["blocking_ids"] else "reviewed")
        _save(folder, state)
    _emit(
        {
            "schema": "handoff-verdict/1",
            "run_id": state.run_id,
            "state": state.state,
            **verdict,
            "reasons": reasons,
            **extra,
        }
    )


# ---- publish -----------------------------------------------------------------


def _finish(result: Result) -> None:
    """Print the result line; a failure also exits with its code."""
    click.echo(result_line(result))
    if result.code:
        raise click.exceptions.Exit(result.code)


def _abort(run_dir: str | None, code: int, reason: str) -> None:
    """Print the failure line and set the run ``failed`` when its state allows it."""
    run_id, unchanged = "", None
    if run_dir:
        folder = Path(os.path.abspath(run_dir))
        try:
            state = load(folder)
            run_id = state.run_id
            unchanged = out_unchanged(state)
            # section 4.3 has no direct step from these two states to failed
            step = {"reviewed": "publishing", "revising": "reviewing"}.get(state.state)
            if step:
                transition(state, step)
            transition(state, "failed")
            save(folder, state)
        except (RunStateError, OSError):
            pass  # a run that cannot be set failed still gets its failure line
    _finish(Result(code=code, reason=reason, run_id=run_id, output_unchanged=unchanged))


@command.command(name="publish")
@click.option("--run", "run_dir", type=str, help="Run folder.")
@click.option("--abort", "abort", is_flag=True, help="Print a failure line instead.")
@click.option("--code", "code", type=click.IntRange(2, 7), help="Exit code of --abort.")
@click.option(
    "--reason",
    "reason",
    type=click.Choice(REASONS),
    help="Reason word of --abort (the closed list of the result line).",
)
@_verb
def publish_cmd(
    seam: HandoffSeam,
    run_dir: str | None,
    abort: bool,
    code: int | None,
    reason: str | None,
):
    """Put the final document on OUT and print the result line.

    Call it only when the run has finished review: the status of the run (COMPLETE,
    PARTIAL or DEGRADED) is correct only after the last review round, so the run state
    must be ``reviewed`` (or ``publishing``, after a crash). ``--abort --code <n>
    --reason <word>`` prints the failure line and sets the run ``failed``; ``--run`` is
    optional with it.
    """
    if abort:
        if code is None or reason is None:
            raise click.UsageError("--abort needs --code and --reason")
        _abort(run_dir, code, reason)
        return
    if not run_dir or code is not None or reason is not None:
        raise click.UsageError("give --run, or --abort with --code and --reason")
    folder = Path(os.path.abspath(run_dir))
    try:
        run = _load_run(folder)
    except _RunUnreadable:
        _finish(Result(code=2, reason="internal_usage"))  # OUT is unknown
        return
    state = run.state
    if (
        state.state == "degraded"
    ):  # the run already ended DEGRADED: exit 5, OUT unchanged
        path = folder / DEGRADED_FILE
        try:
            if not path.exists():
                _degrade(folder, run)
        except (OSError, RunStateError):
            _finish(Result(2, reason="internal_usage", run_id=state.run_id))
        _finish(
            Result(
                code=5,
                reason="degraded",
                run_id=state.run_id,
                output_unchanged=out_unchanged(state),
                diagnostic=path,
            )
        )
        return
    draft = next(
        (p for p in (folder / "draft-2.md", folder / "draft-1.md") if p.is_file()), None
    )
    if state.state not in ("reviewed", "publishing") or draft is None:
        _finish(
            Result(
                code=2,
                reason="internal_usage",
                run_id=state.run_id,
                output_unchanged=out_unchanged(state),
            )
        )
        return
    try:
        result = publish_run(dataclasses.replace(run, run_dir=folder, draft=draft))
    except (OSError, RunStateError, ValueError):
        result = Result(code=2, reason="internal_usage", run_id=state.run_id)
    _finish(result)


# ---- eval --------------------------------------------------------------------


class _LazyEval(click.Group):
    """``handoff eval``: the one place the core reaches ``handoff/eval``, and only
    when the group is used (PQ-6)."""

    def _group(self) -> click.Group:
        from superclaude.cli.review.handoff.eval.cli import eval_group

        return eval_group

    def list_commands(self, ctx: click.Context) -> list[str]:
        return self._group().list_commands(ctx)

    def get_command(self, ctx: click.Context, cmd_name: str) -> click.Command | None:
        return self._group().get_command(ctx, cmd_name)


command.add_command(_LazyEval(name="eval", help="The /sc:handoff eval study."))
