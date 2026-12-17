#!/usr/bin/env python3
"""iterplan.py: the one driver of the iteration planning skill (design section 8, REQ 7.1 to 7.3).

Always run from the installed skill, from any working directory:

    uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> [...]

Every verb prints exactly one `ITERPLAN <verb> <status> key=value ...` line (a wait, exit 5, adds one `DECISION NEEDED:` line
after it), logs one line to record.md, and writes a hashed receipt that state.json is rebuilt from (every call of a verb that
holds the run lock; a call refused for the lock writes nothing into the run). Verbs after `intake` hold the run lock; a verb that
declares output files refuses to overwrite one a worker started unless `--rebuild` backs it up first. Exit codes: 0 done; 1 a check failed or a write did not read back; 2 usage, config or run-folder error;
3 a GitHub read failed after three tries; 4 refused by a guard; 5 needs a person. Standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Callable

# The library is found from this file, never from the working directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from lib import apply as applymod  # noqa: E402
from lib import (  # noqa: E402
    assignment,
    brief,
    cards,
    closeout,
    config,
    intake,
    links,
    live,
    mapcheck,
    planrecord,
    qa,
    readycheck,  # noqa: E402
    render,
    review,
    rulings,
    selection,
    snapshot,
    state,
    tables,
    themes,
    workers,
    workmap,
    writeplan,
)
from lib import gh as ghmod  # noqa: E402
from lib.branches import BranchError  # noqa: E402
from lib.gh import GhError  # noqa: E402
from lib.keys import KeysError  # noqa: E402
from lib.tables import TablesError  # noqa: E402

KNOWN_ERRORS = (
    intake.IntakeError,
    snapshot.SnapshotError,
    state.StateError,
    rulings.RulingError,
    config.ConfigError,
    GhError,
    TablesError,
    KeysError,
    BranchError,
)

# Every verb of REQ 7.5. A verb in this list that no module has registered is "not built in this version".
ALL_VERBS = [
    "intake",
    "pull",
    "carryover",
    "ongoing",
    "prepare",
    "prepare merge",
    "prepare place",
    "prepare qa",
    "check qa",
    "check cards",
    "check buckets",
    "pairs",
    "check links",
    "apply links",
    "select",
    "assign",
    "build map",
    "check map",
    "build handoffs",
    "check handoffs",
    "ruling add",
    "ruling list",
    "live",
    "plan-writes",
    "brief",
    "ruling approve",
    "apply",
    "ready-check",
    "publish-prep",
    "status",
    "prs",
    "worker",
    "quiet",
]
# Verbs of waves this version leaves unbuilt: the wave whose "not built" line the run record gets (state.UNBUILT_WAVES).
NOT_BUILT_WAVE = {
    "build handoffs": 8,
    "check handoffs": 8,
    "publish-prep": 12,
    "prepare place": None,
    "prs": None,
}


# ---------------------------------------------------------------- results and registry
@dataclass
class Result:
    status: str = "ok"
    exit_code: int = 0
    kv: dict = field(default_factory=dict)
    inputs: list = field(
        default_factory=list
    )  # run-relative paths hashed into the receipt
    outputs: list = field(
        default_factory=list
    )  # run-relative paths hashed into the receipt
    errors: list = field(default_factory=list)
    extra: dict = field(default_factory=dict)
    wait: str = ""  # exit 5: the one DECISION NEEDED line
    block: str = (
        ""  # the result block (`status`): printed last, after the ITERPLAN line
    )
    run: object = (
        None  # a verb that makes or reopens the run (intake) hands it to the driver
    )


@dataclass
class Verb:
    name: str
    run: Callable
    wave: int | None = None
    add_args: Callable | None = None
    needs_run: bool = True  # False only for verbs that make the run (intake)
    writes: tuple = ()  # run-relative files this verb writes: a file a worker started is refused unless --rebuild
    lock_skip: str = ""  # the name of a flag that lets the verb run without holding the lock (`worker --take-over`)


VERBS: dict[str, Verb] = {}


def register(
    name: str,
    run: Callable,
    wave: int | None = None,
    add_args: Callable | None = None,
    needs_run: bool = True,
    writes: tuple = (),
    lock_skip: str = "",
) -> None:
    if name not in ALL_VERBS:
        raise ValueError(f"{name!r} is not a verb of the driver")
    VERBS[name] = Verb(name, run, wave, add_args, needs_run, tuple(writes), lock_skip)


class UsageError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class _Parser(argparse.ArgumentParser):
    def error(
        self, message
    ):  # argparse would print usage and exit 2 without an ITERPLAN line
        raise UsageError(message)


@dataclass
class Ctx:
    args: argparse.Namespace
    run: state.Run | None
    session: str
    now: object = None

    def config(self) -> dict:
        """The validated team file the run was made with (run/config.lock.json, written by intake)."""
        p = self.run.p("config.lock.json")
        if not p.is_file():
            raise state.StateError(
                "E-ITER-RUN-NOT-FOUND",
                "the run has no config.lock.json (intake has not run)",
                2,
            )
        try:
            return config.validate(json.loads(p.read_text(encoding="utf-8")))
        except ValueError as exc:
            raise state.StateError(
                "E-ITER-RUN-NOT-FOUND", f"config.lock.json is not readable: {exc}", 2
            ) from None


# ---------------------------------------------------------------- output
def fmt_value(value) -> str:
    text = str(value)
    if text == "" or any(c.isspace() or c in '"=' for c in text):
        return json.dumps(text.replace("\n", " "))
    return text


def line(verb: str, status: str, kv: dict) -> str:
    return " ".join(
        ["ITERPLAN", verb, status] + [f"{k}={fmt_value(v)}" for k, v in kv.items()]
    )


def emit(verb: str, status: str, kv: dict, wait: str = "", block: str = "") -> None:
    sys.stdout.write(line(verb, status, kv) + "\n")
    if wait:
        sys.stdout.write(wait.rstrip("\n") + "\n")
    if block:  # the result block is the last output, and printed once
        sys.stdout.write(block.rstrip("\n") + "\n")
    sys.stdout.flush()


# ---------------------------------------------------------------- parsing
def split_verb(argv: list[str]) -> tuple[str | None, list[str]]:
    """The verb is the first word, or the first two when they name a two-word verb (`check cards`, `ruling add`)."""
    if not argv or argv[0].startswith("-"):
        return None, argv
    if len(argv) > 1 and f"{argv[0]} {argv[1]}" in ALL_VERBS:
        return f"{argv[0]} {argv[1]}", argv[2:]
    return argv[0], argv[1:]


def session_id(explicit: str | None) -> str:
    """The person's session: `--session`, else ITERPLAN_SESSION, else the plain word `session`."""
    return explicit or os.environ.get("ITERPLAN_SESSION") or "session"


def build_parser(verb: Verb | None, name: str) -> argparse.ArgumentParser:
    p = _Parser(prog=f"iterplan.py {name}", add_help=True)
    p.add_argument(
        "--run",
        help="the run folder"
        + ("" if verb is None or verb.needs_run else " (made by this verb)"),
    )
    p.add_argument("--session", help="this session's id (else ITERPLAN_SESSION)")
    if verb is not None and verb.writes:
        p.add_argument(
            "--rebuild",
            action="store_true",
            help="overwrite a file a worker started, after backing it up",
        )
    if verb is not None and verb.add_args:
        verb.add_args(p)
    return p


# ---------------------------------------------------------------- the run of one verb
def _hash_paths(run: state.Run, rels: list) -> dict:
    return {rel: state.sha256_file(run.p(rel)) for rel in rels}


def _record(run: state.Run, verb: str, result: Result) -> None:
    kv = " ".join(f"{k}={fmt_value(v)}" for k, v in result.kv.items())
    state.append_record(
        run,
        f"{state.iso(state.utc_now())} {verb} {result.status} exit={result.exit_code}"
        + (f" {kv}" if kv else ""),
    )


RECEIPT_STATUS = {0: "ok", 1: "failed", 2: "error", 3: "error", 4: "refused", 5: "wait"}


def _finish(run: state.Run | None, verb: Verb, result: Result, held: bool) -> None:
    """One record line and one hashed receipt for every call of a verb that held the run lock.

    Only a done verb (exit 0) or a failed check (exit 1) carries its wave: a refusal or a wait must never move a wave's
    status, so its receipt has no wave and names the verb's wave in `extra`. A call refused for the lock writes nothing
    into the run, which another session may hold.
    """
    if run is None or not held or not run.p("state.json").exists():
        return
    _record(run, verb.name, result)
    wave = verb.wave if result.exit_code in (0, 1) else None
    extra = (
        dict(result.extra)
        if wave is not None or verb.wave is None
        else {**result.extra, "verb_wave": verb.wave}
    )
    state.write_receipt(
        run,
        verb.name,
        wave,
        RECEIPT_STATUS[result.exit_code],
        _hash_paths(run, result.inputs),
        _hash_paths(run, result.outputs),
        result.errors,
        extra,
    )


def _error_result(exc: Exception) -> Result:
    code = getattr(exc, "code", None) or "E-ITER-USAGE"
    message = getattr(exc, "message", None) or str(exc)
    return Result(
        "error",
        getattr(exc, "exit_code", 2),
        {"code": code, "message": message},
        errors=[f"{code}: {message}"],
    )


def not_built(name: str, argv: list[str]) -> int:
    """A verb of a later increment: exit 2 saying so; with a held run it also writes the wave's not-built line (wave 13 reads it)."""
    wave = NOT_BUILT_WAVE.get(name)
    message = (
        state.UNBUILT_LINE.format(n=wave)
        if wave is not None
        else f"verb {name} is not built in this version"
    )
    try:
        known = _loose(argv)
        if known.get("run") and wave is not None:
            run = state.open_run(known["run"])
            state.hold(run, session_id(known.get("session")))
            if not state.has_unbuilt_line(run, wave):
                state.append_record(run, message)
    except KNOWN_ERRORS:
        pass  # the verb is not built either way; a run problem is reported by the verbs that are
    emit(name, "not-built", {"message": message})
    return 2


def _loose(argv: list[str]) -> dict:
    """--run and --session from the arguments of a verb that is not built (its own flags are not parsed)."""
    known: dict = {}
    for i, tok in enumerate(argv):
        if tok in ("--run", "--session") and i + 1 < len(argv):
            known[tok[2:]] = argv[i + 1]
        elif tok.startswith(("--run=", "--session=")):
            k, _, v = tok[2:].partition("=")
            known[k] = v
    return known


def main(argv: list[str] | None = None) -> int:
    """Every file this driver writes can hold private issue text, so nothing it creates is readable by another local user (files 0600, folders 0700)."""
    previous = os.umask(0o077)
    try:
        return _main(argv)
    finally:
        os.umask(previous)


def _main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    name, rest = split_verb(argv)
    if name is None:
        emit(
            "-",
            "error",
            {
                "code": "E-ITER-USAGE",
                "message": "usage: iterplan.py <verb> --run <run dir> [...]",
            },
        )
        return 2
    if name not in ALL_VERBS:
        emit(
            name,
            "error",
            {"code": "E-ITER-USAGE", "message": f"{name!r} is not a verb"},
        )
        return 2
    verb = VERBS.get(name)
    if verb is None:
        return not_built(name, rest)
    run = None
    held = False
    try:
        args = build_parser(verb, name).parse_args(rest)
        session = session_id(args.session)
        if verb.needs_run:
            if not args.run:
                raise UsageError("--run <run dir> is required")
            run = state.open_run(args.run)
            if verb.lock_skip and getattr(args, verb.lock_skip, False):
                state.refuse_if_stopped(
                    run
                )  # the verb moves the lock itself and hands the run back in its result
            else:
                state.hold(run, session)
                held = True
            for rel in verb.writes:
                state.check_overwrite(run, name, rel, args.rebuild)
        result = verb.run(Ctx(args, run, session, state.utc_now()))
    except UsageError as exc:
        result = Result("error", 2, {"code": "E-ITER-USAGE", "message": exc.message})
    except KNOWN_ERRORS as exc:
        result = _error_result(exc)
    if result.run is not None:
        run, held = result.run, True
    kv = dict(result.kv)
    if run:
        kv.setdefault("run", run.id)
        kv.setdefault(
            "dir", str(run.path)
        )  # the absolute run folder, for a worker prompt
    emit(name, result.status, kv, result.wait, result.block)
    try:
        _finish(run, verb, result, held)
    except KNOWN_ERRORS + (OSError,) as exc:
        sys.stderr.write(f"iterplan: could not log the verb: {exc}\n")
        return result.exit_code or 1
    return result.exit_code


# ---------------------------------------------------------------- shared verbs: ruling add, ruling list, quiet
def ruling_context(
    run: state.Run, cfg: dict | None = None, facts: dict | None = None
) -> dict:
    """What a ruling's value is checked against, read from files the run already holds (absent files give empty facts). With the team
    file and the facts it also holds, for each story of the cards, the people who can write it (`candidates`) and why each other
    person cannot (`candidate_why`); without them, or before the cards exist, nothing is judged about a person ruling."""
    ctx: dict = {
        "assignees": {},
        "proposed_merges": {},
        "candidates": {},
        "candidate_why": {},
    }
    if cfg is not None and facts is not None:
        ctx["candidates"], ctx["candidate_why"] = selection.writer_candidates(
            run, cfg, facts
        )
    on = run.p("ongoing.tsv")
    if on.is_file():
        for row in tables.read(on):
            ctx["assignees"][row["key"]] = [
                a for a in row["assignees"].replace(",", " ").split() if a
            ]
    mp = run.p("plan", "map.json")
    if mp.is_file():
        try:
            ctx["proposed_merges"] = json.loads(mp.read_text(encoding="utf-8")).get(
                "task_merge_proposals", {}
            )
        except ValueError:
            pass
    return ctx


def _ruling_add_args(p: argparse.ArgumentParser) -> None:
    p.add_argument("--kind", required=True)
    p.add_argument("--key", required=True)
    p.add_argument("--value", default="")
    p.add_argument("--reason", required=True)
    p.add_argument("--source", required=True)
    p.add_argument("--by")
    p.add_argument("--supersedes", default="")


def _ruling_add(ctx: Ctx) -> Result:
    a = ctx.args
    cfg = ctx.config()
    facts = _facts(ctx) if ctx.run.p("facts.json").is_file() else {}
    rctx = ruling_context(ctx.run, cfg, facts)
    prior = rulings.latest(ctx.run, a.kind, a.key)
    if prior:
        rctx["before"] = prior["value"]
    row = rulings.add(
        ctx.run,
        cfg,
        a.kind,
        a.key,
        a.value,
        a.reason,
        a.source,
        by=a.by,
        ctx=rctx,
        supersedes=a.supersedes,
        now=ctx.now,
    )
    return Result(
        "ok",
        0,
        {
            "id": row["id"],
            "kind": row["kind"],
            "key": row["key"],
            "by": row["by"],
            "plan_hash": state.plan_code(ctx.run),
        },
        outputs=["rulings.tsv"],
    )


def _ruling_list_args(p: argparse.ArgumentParser) -> None:
    p.add_argument("--kind")


def _ruling_list(ctx: Ctx) -> Result:
    rows = rulings.list_rulings(ctx.run, ctx.args.kind)
    for r in rows:
        sys.stdout.write(
            "\t".join(
                r[c] for c in ("id", "time", "kind", "key", "value", "by", "supersedes")
            )
            + "\n"
        )
    return Result("ok", 0, {"count": len(rows)})


def _quiet_args(p: argparse.ArgumentParser) -> None:
    p.add_argument("file", help="a file in the run folder")
    p.add_argument(
        "--started-at",
        type=float,
        help="epoch seconds when the worker started (for the deadline)",
    )


def _quiet(ctx: Ctx) -> Result:
    target = ctx.run.p(ctx.args.file)
    if not target.is_file():
        raise state.StateError(
            "E-ITER-RUN-NOT-FOUND",
            f"{ctx.args.file} is not a file in the run folder",
            2,
        )
    code, label = state.quiet_status(target, started_at=ctx.args.started_at)
    return Result("ok" if code == 0 else label, code, {"label": label})


register("ruling add", _ruling_add, None, _ruling_add_args)
register("ruling list", _ruling_list, None, _ruling_list_args)
register("quiet", _quiet, None, _quiet_args)


# ---------------------------------------------------------------- intake (wave 0)
def _intake_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--config",
        help="the team file (else the one recorded in the run, else the install default)",
    )
    p.add_argument(
        "--iteration",
        help="the board title of the target iteration (else the next one by start date)",
    )
    p.add_argument(
        "--amend", action="store_true", help="take in an edited team file (needs --run)"
    )
    p.add_argument(
        "--session-model",
        dest="session_model",
        help="the session's model, for record.md",
    )


def _intake(ctx: Ctx) -> Result:
    """Wave 0. A new run when `--run` is absent; with `--run` it continues the same run (after a branch-role ruling) or, with
    `--amend`, takes in an edited team file. Nothing is written until every live read that can stop the run has passed."""
    a = ctx.args
    run = None
    try:
        if a.amend and not a.run:
            raise UsageError("--amend needs --run <run dir>")
        existing = None
        if a.run:
            existing = state.open_run(a.run)
            state.hold(existing, ctx.session)
        recorded = None
        if existing is not None and existing.p("facts.json").is_file():
            recorded = json.loads(existing.p("facts.json").read_text(encoding="utf-8"))
        path = (
            a.config
            or (
                recorded
                and (recorded["config"]["pointer"] or recorded["config"]["path"])
            )
            or None
        )
        loaded = config.load(path)
        if (
            existing is not None
            and not a.amend
            and state.sha256_file(existing.p("config.lock.json")) != loaded["sha256"]
        ):
            raise intake.IntakeError(
                "E-ITER-CONFIG-INVALID",
                "the team file changed since the run was made: use intake --amend",
                2,
            )
        if a.amend:
            intake.config_diff(
                json.loads(existing.p("config.lock.json").read_text(encoding="utf-8")),
                json.loads(Path(loaded["path"]).read_bytes()),
            )
        wanted = a.iteration or (recorded["iteration"]["title"] if recorded else None)
        rows = intake.load_rulings(existing) if existing is not None else []
        facts, waits = intake.gather(
            ghmod.Gh(loaded["config"]), loaded, rows, wanted, ctx.now, recorded
        )
        changed: list = []
        if existing is None:
            model = (
                a.session_model or os.environ.get("ANTHROPIC_MODEL") or "not reported"
            )
            run = intake.write_new_run(
                loaded["config"], loaded, facts, ctx.session, model, ctx.now
            )
        else:
            run = existing
            if a.amend:
                changed = intake.amend(run, loaded, ctx.now)
            intake.write_facts(run, facts)
            intake.ensure_unbuilt_lines(run)
    except KNOWN_ERRORS as exc:
        res = _error_result(exc)
        res.run = run
        return res
    watched = [k for k, r in facts["repositories"].items() if r["watcher_ready"]]
    kv = {
        "iteration": render.untrusted_title(facts["iteration"]["title"]),
        "repositories": len(facts["repositories"]),
        "watcher_ready": ",".join(watched) or "none",
        "approver_rule": ",".join(
            f"{k}:{r['approver_rule']}"
            for k, r in facts["repositories"].items()
            if r["watched"]
        )
        or "none",
        "project_write": facts["project_write"],
        "review_engine": "ok",
    }
    if a.amend:
        kv["config_changes"] = ",".join(changed) or "none"
    outputs = ["facts.json", "config.lock.json", "record.md"]
    if waits:
        return Result(
            "wait",
            5,
            {**kv, "unresolved_roles": len(waits)},
            outputs=outputs,
            wait=intake.wait_text(waits),
            run=run,
        )
    return Result("ok", 0, kv, outputs=outputs, run=run)


register("intake", _intake, 0, _intake_args, needs_run=False)


# ---------------------------------------------------------------- snapshot verbs (wave 1)
def _facts(ctx: Ctx) -> dict:
    p = ctx.run.p("facts.json")
    if not p.is_file():
        raise state.StateError(
            "E-ITER-RUN-NOT-FOUND", "the run has no facts.json (intake has not run)", 2
        )
    return json.loads(p.read_text(encoding="utf-8"))


def _no_snapshot() -> Result:
    return Result(
        "failed",
        1,
        {
            "code": "E-ITER-SNAPSHOT-COUNT",
            "message": "no complete snapshot: run pull first",
        },
        errors=["E-ITER-SNAPSHOT-COUNT: no complete snapshot"],
    )


def _pull_args(p: argparse.ArgumentParser) -> None:
    p.add_argument("--refresh", action="store_true", help="not built in this version")


def _pull(ctx: Ctx) -> Result:
    if ctx.args.refresh:
        return Result(
            "not-built", 2, {"message": "pull --refresh is not built in this version"}
        )
    cfg, facts = ctx.config(), _facts(ctx)
    stamp = ctx.now.strftime("%Y%m%dT%H%M%SZ")
    n = 1
    while ctx.run.p("snapshot", stamp).exists():
        n += 1
        stamp = f"{ctx.now.strftime('%Y%m%dT%H%M%SZ')}-{n}"
    try:
        out = snapshot.pull(ghmod.Gh(cfg), cfg, facts, stamp)
    except (
        snapshot.SnapshotError
    ) as exc:  # the previous snapshot stays current; nothing was written
        return Result(
            "failed",
            1,
            {"code": exc.code, "message": exc.message},
            errors=[f"{exc.code}: {exc.message}"],
            extra={"count_agrees": False},
        )
    files = snapshot.write_pull(ctx.run, out)
    return Result(
        "ok",
        0,
        {
            "stamp": stamp,
            "issues": len(out["keys"]),
            "pull_requests": sum(
                1 for k in out["known"] if k["kind"] == "pull-request"
            ),
            "board_items": len(out["board"]),
            "count_agrees": "yes",
        },
        outputs=files,
        extra={"count_agrees": True, "stamp": stamp},
    )


def _carryover(ctx: Ctx) -> Result:
    cfg, facts = ctx.config(), _facts(ctx)
    snap = snapshot.load_current(ctx.run)
    if snap is None or not ctx.run.p("board.tsv").is_file():
        return _no_snapshot()
    if len(snap["board.json"]["items"]) != snap["board.json"]["total"]:
        return Result(
            "failed",
            1,
            {
                "code": "E-ITER-SNAPSHOT-COUNT",
                "message": "the board read is incomplete",
            },
            errors=["E-ITER-SNAPSHOT-COUNT: the board read is incomplete"],
        )
    rows = snapshot.carryover_rows(
        ghmod.Gh(cfg), cfg, facts, snap, tables.read(ctx.run.p("board.tsv"))
    )
    tables.write(ctx.run.p("carryover.tsv"), rows)
    return Result(
        "ok",
        0,
        {
            "count": len(rows),
            "from_closeout_note": sum(r["source"] == "closeout-note" for r in rows),
            "needs_status_note": sum(r["needs_status_note"] == "yes" for r in rows),
        },
        outputs=["carryover.tsv"],
    )


def _ongoing(ctx: Ctx) -> Result:
    cfg, facts = ctx.config(), _facts(ctx)
    snap = snapshot.load_current(ctx.run)
    if snap is None:
        return _no_snapshot()
    rows = snapshot.ongoing_rows(ghmod.Gh(cfg), cfg, facts, snap)
    open_in_scope = sum(
        1
        for k in snap["issues.json"]
        if any(
            r["in_scope"] and r["key"] == keymod_prefix(k) for r in cfg["repositories"]
        )
    )
    tables.write(ctx.run.p("ongoing.tsv"), rows)
    if len(rows) != open_in_scope:
        return Result(
            "failed",
            1,
            {
                "code": "E-ITER-SNAPSHOT-COUNT",
                "message": "ongoing rows differ from the open in-scope issues",
            },
            errors=["ongoing rows differ from the open in-scope issues"],
            outputs=["ongoing.tsv"],
        )
    return Result(
        "ok",
        0,
        {
            "count": len(rows),
            "picked_up": sum(r["picked_up"] == "picked-up" for r in rows),
        },
        outputs=["ongoing.tsv"],
    )


def keymod_prefix(key: str) -> str:
    return key.rsplit("-", 1)[0]


register("pull", _pull, 1, _pull_args)
register("carryover", _carryover, 1)
register("ongoing", _ongoing, 1)


# ---------------------------------------------------------------- worker waves (2, 3, 4 and 9)
def _worker_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--id",
        dest="worker_id",
        help="the worker id (letters, digits, dot, underscore, hyphen)",
    )
    p.add_argument("--wave", type=int, help="the worker wave: 2, 3, 4 or 9")
    p.add_argument(
        "--prompt",
        help="the run-relative prompt file the worker reads first (a new file name for a replacement)",
    )
    p.add_argument(
        "--stub",
        action="append",
        default=[],
        help="a stub file the worker fills; one per output file",
    )
    p.add_argument(
        "--input",
        action="append",
        default=[],
        dest="inputs",
        help="a file the job reads; repeatable",
    )
    p.add_argument(
        "--root",
        default=".",
        help="the checkout the session runs in (for the agent copy it would use)",
    )
    p.add_argument(
        "--end-check",
        action="store_true",
        dest="end_check",
        help="close the wave: check every stub, remove the pointers",
    )
    p.add_argument(
        "--take-over",
        action="store_true",
        dest="take_over",
        help="restub the unfinished jobs and move the lock to this session",
    )


def _config_path(ctx: Ctx) -> str:
    return _facts(ctx)["config"]["path"]


def _worker(ctx: Ctx) -> Result:
    a = ctx.args
    if a.take_over:
        state.take_over(ctx.run, ctx.session)
        restored = workers.abandon_started(ctx.run)
        return Result(
            "ok",
            0,
            {"abandoned": len(restored), "lock": "moved"},
            outputs=["workers.tsv"],
            run=ctx.run,
        )
    if a.wave is None:
        raise UsageError("--wave is required")
    if a.end_check:
        res = workers.end_check(ctx.run, a.wave, _config_path(ctx))
        if res["failed"]:
            workers.failed_jobs_stall(ctx.run, res["failed"])
            first = res["failed"][0]
            return Result(
                "failed",
                1,
                {
                    "wave": a.wave,
                    "filled": len(res["filled"]),
                    "failed": len(res["failed"]),
                    "worker": first["worker_id"],
                    "why": first["why"],
                },
                errors=[f"{f['worker_id']}: {f['why']}" for f in res["failed"]],
                outputs=["workers.tsv"],
            )
        return Result(
            "ok",
            0,
            {"wave": a.wave, "filled": len(res["filled"])},
            outputs=["workers.tsv"],
        )
    if not a.worker_id or not a.prompt:
        raise UsageError("--id and --prompt are required to start a worker")
    pre = workers.start_wave(ctx.run, a.wave, a.root, _config_path(ctx))
    ptr = workers.register_worker(
        ctx.run,
        a.wave,
        a.worker_id,
        a.prompt,
        a.stub,
        a.inputs,
        ctx.session,
        state.iso(ctx.now),
    )
    return Result(
        "ok",
        0,
        {
            "worker": a.worker_id,
            "wave": a.wave,
            "agent_copy": pre["copy"],
            "stubs": len(a.stub),
            "pointer": ptr.name,
        },
        outputs=["workers.tsv"],
    )


register("worker", _worker, None, _worker_args, lock_skip="take_over")


# ---------------------------------------------------------------- the card wave (2)
TEMPLATES = state.SKILL_BASE / "templates"


def _prepare_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--root",
        default=".",
        help="the checkout the session runs in (for the agent copy the workers would use)",
    )


def _list_text(pairs: list[tuple[str, str]]) -> str:
    return (
        "\n".join(f"- `{k}`: {v}" for k, v in pairs) or "- none defined in the config"
    )


def _prepare(ctx: Ctx) -> Result:
    """Wave 2: the issue inputs, the batches, the card stubs, the prompts and one worker per batch."""
    cfg = ctx.config()
    snap = snapshot.load_current(ctx.run)
    if snap is None or not ctx.run.p("keys.tsv").is_file():
        return _no_snapshot()
    in_scope = {r["key"] for r in cfg["repositories"] if r["in_scope"]}
    rows = [
        r
        for r in tables.read(ctx.run.p("keys.tsv"))
        if r["state"] == "open" and r["key"].rsplit("-", 1)[0] in in_scope
    ]
    if not rows:
        return Result("ok", 0, {"batches": 0, "issues": 0})
    plan = cards.batches(rows)
    pre = workers.preflight(ctx.args.root)
    if not pre["run"]:
        raise workers.stalled(pre["cause"])
    stub_rels = [f"cards/batch-{i:02d}.md" for i in range(1, len(plan) + 1)]
    for rel in stub_rels:
        state.check_overwrite(ctx.run, "prepare", rel, ctx.args.rebuild)
    if any(r["wave"] == "2" for r in workers._workers(ctx.run)):
        workers.reset_wave(ctx.run, 2)
    carry = (
        {r["key"]: r for r in tables.read(ctx.run.p("carryover.tsv"))}
        if ctx.run.p("carryover.tsv").is_file()
        else {}
    )
    ongoing = (
        {r["key"]: r for r in tables.read(ctx.run.p("ongoing.tsv"))}
        if ctx.run.p("ongoing.tsv").is_file()
        else {}
    )
    g = ghmod.Gh(cfg)
    card_tpl = (TEMPLATES / "card-file.md").read_text(encoding="utf-8")
    prompt_tpl = (TEMPLATES / "prompts" / "prompt-card.md").read_text(encoding="utf-8")
    manifest, stubs_written, outputs = [], {}, ["manifest.tsv"]
    jobs = []
    for i, batch in enumerate(plan, 1):
        nn = f"{i:02d}"
        items = []
        for r in batch:
            rel = f"inputs/{r['key']}.md"
            repo = next(
                c["repo"]
                for c in cfg["repositories"]
                if c["key"] == r["key"].rsplit("-", 1)[0]
            )
            ctx.run.p(rel).parent.mkdir(parents=True, exist_ok=True)
            ctx.run.p(rel).write_text(
                cards.input_file_text(
                    r,
                    snap["issues.json"][r["key"]],
                    cards.read_comments(g, repo, int(r["number"])),
                    carry.get(r["key"]),
                    ongoing.get(r["key"]),
                ),
                encoding="utf-8",
            )
            outputs.append(rel)
            manifest.append({"key": r["key"], "input_file": rel, "batch": nn})
            items.append(
                {
                    "key": r["key"],
                    "title": r["title"],
                    "repo": repo,
                    "input": rel,
                    "hash": state.sha256_file(ctx.run.p(rel)),
                }
            )
        stub_rel = f"cards/batch-{nn}.md"
        ctx.run.p("cards").mkdir(exist_ok=True)
        text = cards.stub_text(card_tpl, i, ctx.run.id, items)
        ctx.run.p(stub_rel).write_text(text, encoding="utf-8")
        stubs_written[stub_rel] = state.sha256_file(ctx.run.p(stub_rel))
        earlier = workers.worker_ids_for(ctx.run, stub_rel)
        wid = f"card-{nn}" + (f"-r{len(earlier)}" if earlier else "")
        prompt_rel = f"prompts/{wid}.md"
        try:
            prompt = cards.fill_prompt(
                prompt_tpl,
                {
                    "BATCH": nn,
                    "RUN": ctx.run.id,
                    "STUB": stub_rel,
                    "COUNT": str(len(items)),
                    "INPUTS": "\n".join(f"  - `{it['input']}`" for it in items),
                    "VOCABULARY": cards.vocabulary_text(),
                    "CAPABILITY_TAGS": _list_text(
                        [(t["tag"], t["meaning"]) for t in cfg["capability_tags"]]
                    ),
                    "AREAS": _list_text(
                        [(a["id"], a["meaning"]) for a in cfg["areas"]]
                    ),
                },
            )
        except ValueError as exc:
            return Result("failed", 1, {"message": str(exc)}, errors=[str(exc)])
        ctx.run.p("prompts").mkdir(exist_ok=True)
        ctx.run.p(prompt_rel).write_text(prompt, encoding="utf-8")
        outputs += [stub_rel, prompt_rel]
        jobs.append((wid, prompt_rel, stub_rel, [it["input"] for it in items]))
    tables.write(ctx.run.p("manifest.tsv"), manifest)
    st = state.load_state(ctx.run)
    st.setdefault("stubs", {}).update(stubs_written)
    state.save_state(ctx.run, st)
    workers.start_wave(ctx.run, 2, ctx.args.root, _config_path(ctx))
    for wid, prompt_rel, stub_rel, inputs in jobs:
        workers.register_worker(
            ctx.run,
            2,
            wid,
            prompt_rel,
            [stub_rel],
            inputs,
            ctx.session,
            state.iso(ctx.now),
        )
    return Result(
        "ok",
        0,
        {
            "batches": len(plan),
            "issues": len(manifest),
            "workers": len(jobs),
            "agent_copy": pre["copy"],
        },
        outputs=outputs + ["workers.tsv"],
    )


def _started_epoch(ctx: Ctx, stub_rel: str) -> float | None:
    from datetime import datetime, timezone

    times = [
        r["started_at"]
        for r in workers._workers(ctx.run)
        if r["stub"] == stub_rel and r["state"] in ("started", "filled")
    ]
    if not times:
        return None
    return (
        datetime.strptime(times[-1], "%Y-%m-%dT%H:%M:%SZ")
        .replace(tzinfo=timezone.utc)
        .timestamp()
    )


def _check_cards(ctx: Ctx) -> Result:
    """Judge every batch file; only when all pass and each file is quiet does the first line flip to `Status: complete`."""
    cfg, facts = ctx.config(), _facts(ctx)
    problems, files = cards.check_batches(ctx.run, cfg, facts)
    if problems:
        return Result(
            "failed",
            1,
            {"problems": len(problems), "first": problems[0]},
            errors=problems,
            inputs=files,
        )
    waiting = []
    for rel in files:
        done, label = cards.flip_when_quiet(ctx.run, rel, _started_epoch(ctx, rel))
        if not done:
            waiting.append((rel, label))
    if waiting:
        why = (
            "a worker flipped the status itself"
            if waiting[0][1] == "reset"
            else waiting[0][1]
        )
        return Result(
            "failed",
            1,
            {"waiting": len(waiting), "why": why, "file": waiting[0][0]},
            errors=[f"{r}: {w}" for r, w in waiting],
            inputs=files,
        )
    n = sum(
        len(cards.parse_cards(ctx.run.p(rel).read_text(encoding="utf-8")))
        for rel in files
    )
    return Result(
        "ok", 0, {"batches": len(files), "cards": n}, inputs=files, outputs=files
    )


register("prepare", _prepare, 2, _prepare_args, writes=("manifest.tsv",))
register("check cards", _check_cards, 2)


# ---------------------------------------------------------------- the theme wave (3)
def _prepare_merge(ctx: Ctx) -> Result:
    """Wave 3: the `buckets.md` stub with the config's features pasted in, the merge prompt and the merge worker."""
    cfg = ctx.config()
    if not state.ends_2(ctx.run):
        return Result(
            "failed",
            1,
            {"message": "the cards are not complete: run check cards first"},
            errors=["wave 2 has not ended"],
        )
    manifest = tables.read(ctx.run.p("manifest.tsv"))
    pre = workers.preflight(ctx.args.root)
    if not pre["run"]:
        raise workers.stalled(pre["cause"])
    stub_rel = "plan/buckets.md"
    if any(r["wave"] == "3" for r in workers._workers(ctx.run)):
        workers.reset_wave(ctx.run, 3)
    ctx.run.p("plan").mkdir(exist_ok=True)
    text = themes.stub_text(
        (TEMPLATES / "buckets.md").read_text(encoding="utf-8"),
        ctx.run.id,
        len(manifest),
        cfg,
    )
    ctx.run.p(stub_rel).write_text(text, encoding="utf-8")
    inputs = sorted({m["batch"] for m in manifest})
    input_rels = [f"cards/batch-{b}.md" for b in inputs] + ["manifest.tsv"]
    earlier = workers.worker_ids_for(ctx.run, stub_rel)
    wid = "merge-01" + (f"-r{len(earlier)}" if earlier else "")
    prompt_rel = f"prompts/{wid}.md"
    try:
        prompt = cards.fill_prompt(
            (TEMPLATES / "prompts" / "prompt-merge.md").read_text(encoding="utf-8"),
            {
                "MODE": "merge",
                "RUN": ctx.run.id,
                "STUB": stub_rel,
                "COUNT": str(len(manifest)),
                "LIMIT": str(themes.THEME_SIZE_LIMIT),
                "INPUTS": "\n".join(f"  - `{r}`" for r in input_rels),
                "FEATURES": themes.features_text(cfg),
                "VOCABULARY": themes.vocabulary_text(),
            },
        )
    except ValueError as exc:
        return Result("failed", 1, {"message": str(exc)}, errors=[str(exc)])
    ctx.run.p("prompts").mkdir(exist_ok=True)
    ctx.run.p(prompt_rel).write_text(prompt, encoding="utf-8")
    st = state.load_state(ctx.run)
    st.setdefault("stubs", {})[stub_rel] = state.sha256_file(ctx.run.p(stub_rel))
    state.save_state(ctx.run, st)
    workers.start_wave(ctx.run, 3, ctx.args.root, _config_path(ctx))
    workers.register_worker(
        ctx.run,
        3,
        wid,
        prompt_rel,
        [stub_rel],
        input_rels,
        ctx.session,
        state.iso(ctx.now),
    )
    return Result(
        "ok",
        0,
        {
            "worker": wid,
            "issues": len(manifest),
            "features": len(cfg["features"]),
            "agent_copy": pre["copy"],
        },
        outputs=[stub_rel, prompt_rel, "workers.tsv"],
    )


def _check_buckets(ctx: Ctx) -> Result:
    """Judge buckets.md; only when it passes and the file is quiet does its first line flip to `Status: complete`."""
    cfg = ctx.config()
    problems, rel = themes.check_file(ctx.run, cfg)
    if problems:
        codes = [p.split(":", 1)[0] for p in problems if p.startswith("E-ITER-")]
        kv = {"problems": len(problems), "first": problems[0]}
        if codes:
            kv["code"] = codes[0]
        return Result("failed", 1, kv, errors=problems, inputs=[rel])
    done, label = cards.flip_when_quiet(ctx.run, rel, _started_epoch(ctx, rel))
    if not done:
        why = "a worker flipped the status itself" if label == "reset" else label
        return Result(
            "failed",
            1,
            {"waiting": 1, "why": why, "file": rel},
            errors=[f"{rel}: {why}"],
            inputs=[rel],
        )
    f = ctx.run.p(rel)
    n = len(
        themes.parse_themes(
            themes.split_sections(f.read_text(encoding="utf-8")).get("Themes", "")
        )
    )
    return Result("ok", 0, {"themes": n}, inputs=[rel], outputs=[rel])


register("prepare merge", _prepare_merge, 3, _prepare_args, writes=("plan/buckets.md",))
register("check buckets", _check_buckets, 3)


# ---------------------------------------------------------------- the cross-issue analysis wave (4)
def _pairs_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--root",
        default=".",
        help="the checkout the session runs in (for the agent copy the workers would use)",
    )
    p.add_argument(
        "--new", action="store_true", help="wave R only: not built in this version"
    )


def _pairs(ctx: Ctx) -> Result:
    """Wave 4: the candidate pairs, the slices of whole themes, the link report stubs, their prompts and one worker per slice."""
    if ctx.args.new:
        return Result(
            "not-built",
            2,
            {
                "message": "pairs --new belongs to wave R, which is not built in this version"
            },
        )
    ctx.config()
    if not state.ends_3(ctx.run):
        return Result(
            "failed",
            1,
            {"message": "the themes are not complete: run check buckets first"},
            errors=["wave 3 has not ended"],
        )
    manifest = tables.read(ctx.run.p("manifest.tsv"))
    keys = sorted((m["key"] for m in manifest), key=links.order_key)
    titles = {r["key"]: r["title"] for r in tables.read(ctx.run.p("keys.tsv"))}
    texts, cards_by_key = {}, {}
    for k in keys:
        raw = ctx.run.p("inputs", f"{k}.md").read_text(encoding="utf-8")
        texts[k] = (
            links.data_block(raw, "body") + "\n" + links.data_block(raw, "comments")
        )
    for f in sorted(ctx.run.p("cards").glob("batch-*.md")):
        cards_by_key.update(cards.parse_cards(f.read_text(encoding="utf-8")))
    found = links.candidate_pairs(keys, titles, texts, cards_by_key)
    if not found:
        tables.write(ctx.run.p("plan", "pairs.tsv"), [])
        if "no-pairs" not in state.record_text(ctx.run).split("\n"):
            state.append_record(ctx.run, "no-pairs")
        return Result(
            "ok",
            0,
            {"pairs": 0, "slices": 0, "no_pairs": "yes"},
            outputs=["plan/pairs.tsv"],
        )
    pre = workers.preflight(ctx.args.root)
    if not pre["run"]:
        raise workers.stalled(pre["cause"])
    slices = links.make_slices(links.theme_units(ctx.run), found)
    stub_rels = [f"plan/links/links-{s['slice']}.md" for s in slices]
    for rel in stub_rels:
        state.check_overwrite(ctx.run, "pairs", rel, ctx.args.rebuild)
    if any(r["wave"] == "4" for r in workers._workers(ctx.run)):
        workers.reset_wave(ctx.run, 4)
    ordered = sorted(
        found, key=lambda p: (links.order_key(p[0]), links.order_key(p[1]))
    )
    pair_ids = {p: f"P{i}" for i, p in enumerate(ordered, 1)}
    ctx.run.p("plan", "links").mkdir(parents=True, exist_ok=True)
    tables.write(
        ctx.run.p("plan", "pairs.tsv"),
        [
            {
                "pair_id": pair_ids[p],
                "key_a": p[0],
                "key_b": p[1],
                "why": ",".join(sorted(found[p])),
            }
            for p in ordered
        ],
    )
    tables.write(
        ctx.run.p("plan", "links", "slices.tsv"),
        [
            {
                "slice": s["slice"],
                "themes": " ; ".join(s["themes"]),
                "keys": ",".join(s["keys"]),
                "pairs": ",".join(pair_ids[p] for p in s["pairs"]),
            }
            for s in slices
        ],
    )
    tpl = (TEMPLATES / "links-report.md").read_text(encoding="utf-8")
    prompt_tpl = (TEMPLATES / "prompts" / "prompt-links.md").read_text(encoding="utf-8")
    card_files = [f"cards/batch-{b}.md" for b in sorted({m["batch"] for m in manifest})]
    outputs, jobs, stubs_written = ["plan/pairs.tsv", "plan/links/slices.tsv"], [], {}
    ctx.run.p("prompts").mkdir(exist_ok=True)
    for s, stub_rel in zip(slices, stub_rels):
        ctx.run.p(stub_rel).write_text(
            links.report_text(tpl, ctx.run.id, s, titles, pair_ids, found),
            encoding="utf-8",
        )
        stubs_written[stub_rel] = state.sha256_file(ctx.run.p(stub_rel))
        earlier = workers.worker_ids_for(ctx.run, stub_rel)
        wid = f"links-{s['slice']}" + (f"-r{len(earlier)}" if earlier else "")
        needed = sorted(
            {k for p in s["pairs"] for k in p} | set(s["keys"]), key=links.order_key
        )
        input_rels = card_files + [f"inputs/{k}.md" for k in needed]
        try:
            prompt = cards.fill_prompt(
                prompt_tpl,
                {
                    "SLICE": s["slice"],
                    "RUN": ctx.run.id,
                    "STUB": stub_rel,
                    "COUNT": str(len(s["keys"])),
                    "PAIRS": str(len(s["pairs"])),
                    "INPUTS": "\n".join(f"  - `{r}`" for r in input_rels),
                    "LINK_TYPES": links.link_types_text(),
                    "ADJUSTMENTS": links.adjustments_text(),
                },
            )
        except ValueError as exc:
            return Result("failed", 1, {"message": str(exc)}, errors=[str(exc)])
        prompt_rel = f"prompts/{wid}.md"
        ctx.run.p(prompt_rel).write_text(prompt, encoding="utf-8")
        outputs += [stub_rel, prompt_rel]
        jobs.append((wid, prompt_rel, stub_rel, input_rels))
    st = state.load_state(ctx.run)
    st.setdefault("stubs", {}).update(stubs_written)
    state.save_state(ctx.run, st)
    workers.start_wave(ctx.run, 4, ctx.args.root, _config_path(ctx))
    for wid, prompt_rel, stub_rel, input_rels in jobs:
        workers.register_worker(
            ctx.run,
            4,
            wid,
            prompt_rel,
            [stub_rel],
            input_rels,
            ctx.session,
            state.iso(ctx.now),
        )
    return Result(
        "ok",
        0,
        {
            "pairs": len(found),
            "slices": len(slices),
            "workers": len(jobs),
            "agent_copy": pre["copy"],
        },
        outputs=outputs + ["workers.tsv"],
    )


def _no_pairs(ctx: Ctx) -> bool:
    return (
        "no-pairs" in state.record_text(ctx.run).split("\n")
        and not ctx.run.p("plan", "links", "slices.tsv").is_file()
    )


def _check_links(ctx: Ctx) -> Result:
    """Judge every link report; only when all pass and each file is quiet do the first lines flip to `Status: complete`."""
    if _no_pairs(ctx):
        return Result("ok", 0, {"slices": 0, "no_pairs": "yes"})
    if not ctx.run.p("plan", "links", "slices.tsv").is_file():
        return Result(
            "failed",
            1,
            {"message": "there are no link slices: run pairs first"},
            errors=["no slices.tsv"],
        )
    problems, got = links.check_slices(ctx.run, ctx.config())
    if problems:
        return Result(
            "failed",
            1,
            {"problems": len(problems), "first": problems[0]},
            errors=problems,
            inputs=got["files"],
        )
    waiting = []
    for rel in got["files"]:
        done, label = cards.flip_when_quiet(ctx.run, rel, _started_epoch(ctx, rel))
        if not done:
            waiting.append((rel, label))
    if waiting:
        why = (
            "a worker flipped the status itself"
            if waiting[0][1] == "reset"
            else waiting[0][1]
        )
        return Result(
            "failed",
            1,
            {"waiting": len(waiting), "why": why, "file": waiting[0][0]},
            errors=[f"{r}: {w}" for r, w in waiting],
            inputs=got["files"],
        )
    return Result(
        "ok",
        0,
        {"slices": len(got["files"]), "pairs": len(got["pairs"])},
        inputs=got["files"],
        outputs=got["files"],
    )


def _apply_links_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--dry-run",
        action="store_true",
        dest="dry_run",
        help="change no file: report what would change",
    )


def _apply_links(ctx: Ctx) -> Result:
    """Write the link reports into plan files (never to GitHub). Repeat-safe: a second call changes nothing."""
    if _no_pairs(ctx):
        return Result(
            "ok",
            0,
            {"changed": 0, "no_pairs": "yes"},
            extra={"dry_run": ctx.args.dry_run, "changed": 0},
        )
    if not ctx.run.p("plan", "links", "slices.tsv").is_file():
        return Result(
            "failed",
            1,
            {"message": "there are no link slices: run pairs first"},
            errors=["no slices.tsv"],
        )
    problems, got = links.check_slices(ctx.run, ctx.config())
    if problems:
        return Result(
            "failed",
            1,
            {"problems": len(problems), "first": problems[0]},
            errors=problems,
            inputs=got["files"],
        )
    if any(
        ctx.run.p(rel).read_text(encoding="utf-8").split("\n", 1)[0]
        != "Status: complete"
        for rel in got["files"]
    ):
        return Result(
            "failed",
            1,
            {"message": "the link reports are not complete: run check links first"},
            errors=["a report is not complete"],
        )
    changed = links.apply_links(ctx.run, got["pairs"], ctx.args.dry_run)
    return Result(
        "ok",
        0,
        {"changed": len(changed), "dry_run": "yes" if ctx.args.dry_run else "no"},
        inputs=got["files"],
        outputs=[] if ctx.args.dry_run else changed,
        extra={"dry_run": ctx.args.dry_run, "changed": len(changed)},
    )


register("pairs", _pairs, 4, _pairs_args, writes=("plan/pairs.tsv",))
register("check links", _check_links, 4)
register("apply links", _apply_links, 4, _apply_links_args)


def _select(ctx: Ctx) -> Result:
    """Wave 5: every open in-scope issue goes in or out with one closed reason (REQ 5.4). Refuses unless in plus out is the whole set."""
    cfg, facts = ctx.config(), _facts(ctx)
    if not state.ends_4(ctx.run):
        return Result(
            "failed",
            1,
            {
                "message": "the cross-issue analysis is not complete: finish wave 4 first"
            },
            errors=["wave 4 has not ended"],
        )
    inp = selection.load_inputs(ctx.run, cfg, facts)
    missing = [r["key"] for r in inp.rows if r["key"] not in inp.cards]
    if missing:
        return Result(
            "failed",
            1,
            {"message": f"no card for {missing[0]}"},
            errors=[f"no card for {k}" for k in missing],
        )
    rows = selection.decide(inp)
    problems = selection.check(inp, rows)
    if problems:
        return Result(
            "failed",
            1,
            {"problems": len(problems), "first": problems[0]},
            errors=problems,
        )
    ctx.run.p("plan").mkdir(exist_ok=True)
    tables.write(ctx.run.p("plan", "selection.tsv"), rows)
    kept = sum(r["in_out"] == "in" for r in rows)
    return Result(
        "ok",
        0,
        {"total": len(rows), "in": kept, "out": len(rows) - kept},
        outputs=["plan/selection.tsv"],
    )


register("select", _select, 5)


def _assign(ctx: Ctx) -> Result:
    """Wave 6: one owner per selected story, the theme owners and the split rules (REQ 6). A story with no candidate is E-ITER-NO-OWNER."""
    cfg, facts = ctx.config(), _facts(ctx)
    if not state.ends_5(ctx.run):
        return Result(
            "failed",
            1,
            {"message": "the selection is not complete: run select first"},
            errors=["wave 5 has not ended"],
        )
    inp = assignment.load_inputs(ctx.run, cfg, facts)
    out = assignment.assign(inp)
    if out.no_owner:
        return Result(
            "failed",
            1,
            {
                "code": "E-ITER-NO-OWNER",
                "stories": len(out.no_owner),
                "first": out.no_owner[0],
                "message": "a selected story has no candidate: fix the input and rerun from wave 5",
            },
            errors=[f"E-ITER-NO-OWNER: {k}" for k in out.no_owner],
        )
    tables.write(ctx.run.p("plan", "assignment.tsv"), out.rows)
    tables.write(ctx.run.p("plan", "themes.tsv"), out.themes)
    splits = sum(1 for r in out.rows if r["split_rule"])
    return Result(
        "ok",
        0,
        {
            "stories": len(out.rows),
            "themes": len(out.themes),
            "split": splits,
            "access_not_verified": len(out.unverified),
            "start_checks": sum(r["start_check"] == "yes" for r in out.rows),
        },
        outputs=["plan/assignment.tsv", "plan/themes.tsv"],
        extra={"access_not_verified": [list(p) for p in out.unverified]},
    )


register("assign", _assign, 6)


def _build_map(ctx: Ctx) -> Result:
    """Wave 7: `plan/map.json` (lanes, start lines, tasks, write intents), `PLAN.md` and `overview/<person id>.md`. Nothing is written when any of them fails."""
    cfg, facts = ctx.config(), _facts(ctx)
    if not state.ends_6(ctx.run):
        return Result(
            "failed",
            1,
            {"message": "the assignment is not complete: run assign first"},
            errors=["wave 6 has not ended"],
        )
    inp = workmap.load_inputs(ctx.run, cfg, facts)
    old = ctx.run.p("plan", "map.json")
    data = workmap.build(
        inp, json.loads(old.read_text(encoding="utf-8")) if old.is_file() else None
    )
    if data["problems"]:
        return Result(
            "failed",
            1,
            {"problems": len(data["problems"]), "first": data["problems"][0]},
            errors=data["problems"],
        )
    try:
        plan = planrecord.plan_text(
            inp,
            data,
            (TEMPLATES / "build" / "plan-record.md").read_text(encoding="utf-8"),
            ctx.run.id,
        )
        owners = sorted({s["owner"] for s in data["stories"].values()})
        overview = {
            p: planrecord.overview_text(
                inp,
                data,
                p,
                (TEMPLATES / "build" / "overview.md").read_text(encoding="utf-8"),
                ctx.run.id,
            )
            for p in owners
        }
    except (workmap.MapError, render.RenderError) as exc:
        return Result("failed", 1, {"message": exc.message}, errors=[exc.message])
    ctx.run.p("plan").mkdir(exist_ok=True)
    blob = workmap.dumps(data)
    ctx.run.p("plan", "map.json").write_bytes(blob)
    generation = state.note_map_written(ctx.run, blob)
    ctx.run.p("PLAN.md").write_text(plan, encoding="utf-8")
    folder = ctx.run.p("overview")
    folder.mkdir(exist_ok=True)
    for stale in folder.glob("*.md"):
        if stale.stem not in overview:
            stale.unlink()  # a person who no longer owns a story has no overview
    for pid, text in overview.items():
        (folder / f"{pid}.md").write_text(text, encoding="utf-8")
    c = data["counts"]
    return Result(
        "ok",
        0,
        {
            "stories": c["stories"],
            "tasks": c["tasks"],
            "features": c["features"],
            "lanes": c["lanes"],
            "generation": generation,
            "merges": len(data["task_merges"]),
        },
        outputs=["plan/map.json", "PLAN.md", *[f"overview/{p}.md" for p in owners]],
    )


register("build map", _build_map, 7)


def _check_map(ctx: Ctx) -> Result:
    """Wave 7, the producer self-check (G8): MAP-1 to MAP-26 on the map and the two owner-facing texts, before any review."""
    cfg, facts = ctx.config(), _facts(ctx)
    mp = ctx.run.p("plan", "map.json")
    if not mp.is_file() or not ctx.run.p("PLAN.md").is_file():
        return Result(
            "failed",
            1,
            {"message": "there is no map: run build map first"},
            errors=["no plan/map.json or PLAN.md"],
        )
    inp = workmap.load_inputs(ctx.run, cfg, facts)
    data = json.loads(mp.read_text(encoding="utf-8"))
    fresh = workmap.build(inp, data)
    if workmap.dumps(fresh) != mp.read_bytes():
        return Result(
            "failed",
            1,
            {
                "message": "plan/map.json is older than the run's files: run build map again"
            },
            errors=["the map is stale"],
        )
    plan = ctx.run.p("PLAN.md").read_text(encoding="utf-8")
    overviews = (
        {
            f.stem: f.read_text(encoding="utf-8")
            for f in sorted(ctx.run.p("overview").glob("*.md"))
        }
        if ctx.run.p("overview").is_dir()
        else {}
    )
    found = mapcheck.check(inp, data, plan, overviews, ctx.run)
    inputs = ["plan/map.json", "PLAN.md", *[f"overview/{p}.md" for p in overviews]]
    if found:
        return Result(
            "failed",
            1,
            {"problems": len(found), "first": f"{found[0][0]}: {found[0][1]}"},
            errors=[f"{c}: {m}" for c, m in found],
            inputs=inputs,
        )
    return Result(
        "ok",
        0,
        {"checks": len(mapcheck.CHECKS), "stories": len(data["stories"])},
        inputs=inputs,
    )


register("check map", _check_map, 7)


def _live_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--require-fresh",
        action="store_true",
        dest="require_fresh",
        help="read nothing: refuse (exit 4, E-ITER-LIVE-STALE) when the map or the rulings changed after the last live read, or the last read found drift that nothing has answered",
    )


def _live(ctx: Ctx) -> Result:
    """Wave 10: a fresh read-only look at GitHub, the plan projection `live/plan-facts.tsv` (rewritten only on change) and the full read.
    Drift from what the plan stands on is E-ITER-LIVE-DRIFT (exit 1), and it is reported again by every later `live` until the map is
    rebuilt or a ruling is added."""
    if ctx.args.require_fresh:
        reason = live.stale_reason(ctx.run)
        if reason:
            return Result(
                "failed",
                4,
                {"code": "E-ITER-LIVE-STALE", "message": reason},
                errors=[f"E-ITER-LIVE-STALE: {reason}"],
            )
        return Result("ok", 0, {"fresh": "yes"})
    cfg, facts = ctx.config(), _facts(ctx)
    if not ctx.run.p("keys.tsv").is_file():
        return _no_snapshot()
    absent = live.missing_plan_files(ctx.run)
    if absent:
        return Result(
            "failed",
            1,
            {
                "message": f"the plan is not built: {absent[0]} is missing (run the waves up to assign first)"
            },
            errors=[f"{f} is missing" for f in absent],
        )
    stamp = ctx.now.strftime("%Y%m%dT%H%M%SZ")
    n = 1
    while ctx.run.p("live", f"{stamp}.json").exists():
        n += 1
        stamp = f"{ctx.now.strftime('%Y%m%dT%H%M%SZ')}-{n}"
    try:
        got = live.read(ctx.run, cfg, facts, ghmod.Gh(cfg), stamp)
    except snapshot.SnapshotError as exc:
        return Result(
            "failed",
            1,
            {"code": exc.code, "message": exc.message},
            errors=[f"{exc.code}: {exc.message}"],
        )
    keys = [r["key"] for r in got["rows"]]
    baseline = live.previous_projection(ctx.run)
    lines = live.drift(
        baseline if baseline is not None else live.snapshot_projection(ctx.run, keys),
        got["rows"],
        got["new_issues"],
        frozenset(selection.iteration_moves(rulings.read_effective(ctx.run), cfg)),
        skip=live.lacked_columns(
            ctx.run
        ),  # read before `live.write` gives the file its full header
    )
    # `live.write` rewrites the projection from this read, so a second read would be clean: an earlier drift that no rebuild of the map
    # and no ruling has answered is carried into this read, before it is written
    lines = live.with_unanswered(lines, live.unanswered_drift(ctx.run))
    files, changed = live.write(ctx.run, got, stamp, state.iso(ctx.now), lines)
    kv = {
        "keys": len(keys),
        "watchers": sum(d["watcher"] == "yes" for d in got["detail"]),
        "blockers_unknown": sum(r["blocker_read"] == "unknown" for r in got["rows"]),
        "changed": "yes" if changed else "no",
    }
    if lines:
        return Result(
            "failed",
            1,
            {"code": "E-ITER-LIVE-DRIFT", "drift": len(lines), "first": lines[0], **kv},
            errors=[f"E-ITER-LIVE-DRIFT: {m}" for m in lines],
            outputs=files,
        )
    return Result("ok", 0, {"drift": 0, **kv}, outputs=files)


register("live", _live, 10, _live_args)


def _plan_writes(ctx: Ctx) -> Result:
    """Wave 10: `apply-plan.tsv`, planned from the newest live read (read side only; nothing is written to GitHub). Rewritten only when its bytes change."""
    cfg, facts = ctx.config(), _facts(ctx)
    if not ctx.run.p("plan", "map.json").is_file():
        return Result(
            "failed",
            1,
            {"message": "there is no map: run build map first"},
            errors=["no plan/map.json"],
        )
    reason = live.stale_reason(ctx.run)
    if reason:
        return Result(
            "failed",
            4,
            {"code": "E-ITER-LIVE-STALE", "message": reason},
            errors=[f"E-ITER-LIVE-STALE: {reason}"],
        )
    newest = live.reads_in_order(ctx.run)[-1]
    rows = {
        r["key"]: r for r in tables.read(newest.with_suffix(".tsv"), "live-read.tsv")
    }
    counts = json.loads(newest.read_text(encoding="utf-8")).get(
        "owner_trigger_counts", {}
    )
    inp = writeplan.load_inputs(ctx.run, cfg, facts, rows, counts)
    absent = sorted(set(inp.stories) - set(rows))
    if absent:
        return Result(
            "failed",
            1,
            {"message": f"the live read does not cover {absent[0]}: run live again"},
            errors=[f"{k} is not in the live read" for k in absent],
        )
    plan = writeplan.build(inp)
    changed = tables.write(ctx.run.p("apply-plan.tsv"), plan.rows)
    kinds = [writeplan.classify(r) for r in plan.rows]
    return Result(
        "ok",
        0,
        {
            "rows": len(plan.rows),
            "writes": kinds.count("write"),
            "re_read": kinds.count("re-read"),
            "left_alone": kinds.count("left-alone"),
            "approved_rows": sum(r["kind"] == "approved" for r in plan.rows),
            "start_left": len(plan.start_left),
            "deferred": len(plan.deferred),
            "changed": "yes" if changed else "no",
        },
        inputs=[
            "plan/map.json",
            "rulings.tsv",
            f"live/{newest.name}",
        ],  # what the plan stands on: `prepare qa` compares these with the files now
        outputs=["apply-plan.tsv"],
        extra={
            "escalations": plan.escalations,
            "start_left": plan.start_left,
            "deferred": plan.deferred,
        },
    )


register("plan-writes", _plan_writes, 10)


# ---------------------------------------------------------------- the review rounds (waves 4 and 9)
def _prepare_qa_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--target",
        required=True,
        help="the subject of the review: plan or links (handoffs and refresh are not built in this version)",
    )
    p.add_argument(
        "--root",
        default=".",
        help="the checkout the session runs in (for the agent copy the reviewer would use)",
    )
    p.add_argument(
        "--rebuild",
        action="store_true",
        help="overwrite a round stub a worker started, after backing it up",
    )


def _prepare_qa(ctx: Ctx) -> Result:
    """One review round: the live reads, the joined candidate, the fix map from round 2, the stub, the prompt and the reviewer. It never
    creates the ledger: the first `superclaude review merge` does. Refuses a fourth round (E-ITER-REVIEW-CAP, exit 5)."""
    target = ctx.args.target
    if target not in qa.TARGET_WAVE:
        message = qa.unbuilt_message(target)
        if message:
            return Result("not-built", 2, {"message": message})
        raise UsageError(f"--target must be plan or links, not {target!r}")
    cfg = ctx.config()
    try:
        return _qa_round(ctx, cfg, target)
    except qa.QaRefused as exc:
        if not exc.code:
            return Result("failed", 1, {"message": exc.message}, errors=[exc.message])
        return Result(
            "wait" if exc.exit_code == 5 else "failed",
            exc.exit_code,
            {"code": exc.code, "message": exc.message},
            errors=[f"{exc.code}: {exc.message}"],
            wait=exc.wait,
        )


def _qa_round(ctx: Ctx, cfg: dict, target: str) -> Result:
    run, wave = ctx.run, qa.TARGET_WAVE[target]
    loop = qa.loop_hash(run, target)
    ledger_rel = qa.ledger_rel(target, loop)
    ledger = qa.read_ledger(run, ledger_rel)
    n = qa.check_cap(target, ledger_rel, ledger)
    if target == "plan":
        reason = qa.plan_stale(run)
        if reason:
            return Result(
                "failed",
                4,
                {"code": "E-ITER-LIVE-STALE", "message": reason},
                errors=[f"E-ITER-LIVE-STALE: {reason}"],
            )
    parts = qa.candidate_parts(run, target)
    pre = workers.preflight(ctx.args.root)
    if not pre["run"]:
        raise workers.stalled(pre["cause"])
    stub_rel, cand_rel = f"qa/{target}-r{n}.md", f"qa/candidate-{target}-r{n}.md"
    state.check_overwrite(run, "prepare qa", stub_rel, ctx.args.rebuild)
    live_files = qa.run_reads(run, cfg, ghmod.Gh(cfg), target)
    run.p("qa").mkdir(exist_ok=True)
    run.p(cand_rel).write_text(qa.candidate_text(run, parts), encoding="utf-8")
    outputs = [cand_rel, *live_files]
    if n >= 2:
        fix_rel = f"qa/{target}-fixmap-{n}.md"
        run.p(fix_rel).write_text(
            qa.fixmap_text(
                target, n, run.id, ledger_rel, qa.fix_lines(run, target, ledger)
            ),
            encoding="utf-8",
        )
        outputs.append(fix_rel)
    run.p(stub_rel).write_text(
        qa.stub_text(
            run.id,
            target,
            n,
            cand_rel,
            state.sha256_file(run.p(cand_rel)),
            state.plan_hash(run),
            ledger_rel,
        ),
        encoding="utf-8",
    )
    earlier = workers.worker_ids_for(run, stub_rel)
    wid = f"qa-{target}-r{n}" + (f"-r{len(earlier)}" if earlier else "")
    prompt_rel = f"prompts/{wid}.md"
    try:
        prompt = qa.prompt_text(
            run.id,
            target,
            n,
            stub_rel,
            cand_rel,
            live_files,
            qa.run_file_list(run, target),
            ledger,
        )
    except ValueError as exc:
        return Result("failed", 1, {"message": str(exc)}, errors=[str(exc)])
    run.p("prompts").mkdir(exist_ok=True)
    run.p(prompt_rel).write_text(prompt, encoding="utf-8")
    st = state.load_state(run)
    st.setdefault("stubs", {})[stub_rel] = state.sha256_file(run.p(stub_rel))
    state.save_state(run, st)
    if any(r["wave"] == str(wave) for r in workers._workers(run)):
        workers.reset_wave(run, wave)
    workers.start_wave(run, wave, ctx.args.root, _config_path(ctx))
    workers.register_worker(
        run,
        wave,
        wid,
        prompt_rel,
        [stub_rel],
        [*live_files, cand_rel, *qa.run_file_list(run, target)],
        ctx.session,
        state.iso(ctx.now),
    )
    st = state.load_state(run)
    st.setdefault("qa", {})[target] = {
        "ledger": ledger_rel,
        "round": n,
        "loop_hash": loop,
    }
    state.save_state(run, st)
    return Result(
        "ok",
        0,
        {
            "target": target,
            "round": n,
            "ledger": ledger_rel,
            "candidate": cand_rel,
            "worker": wid,
            "live_files": len(live_files),
            "agent_copy": pre["copy"],
        },
        outputs=[*outputs, stub_rel, prompt_rel, "workers.tsv"],
    )


register("prepare qa", _prepare_qa, None, _prepare_qa_args)


def _check_qa_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--target",
        required=True,
        help="the subject of the round to check: plan or links",
    )


def _check_qa(ctx: Ctx) -> Result:
    """Before every merge: judge the reviewer's report for the round `prepare qa` last built; only a report that passes has its first line flipped."""
    target = ctx.args.target
    if target not in qa.TARGET_WAVE:
        message = qa.unbuilt_message(target)
        if message:
            return Result("not-built", 2, {"message": message})
        raise UsageError(f"--target must be plan or links, not {target!r}")
    ctx.config()
    rec = state.load_state(ctx.run).get("qa", {}).get(target)
    if not rec:
        return Result(
            "failed",
            1,
            {"message": "no review round is prepared: run prepare qa first"},
            errors=["no round recorded in state.json"],
        )
    n = rec["round"]
    stub_rel, cand_rel = f"qa/{target}-r{n}.md", f"qa/candidate-{target}-r{n}.md"
    if not ctx.run.p(stub_rel).is_file() or not ctx.run.p(cand_rel).is_file():
        return Result(
            "failed",
            1,
            {"message": f"{stub_rel} or {cand_rel} is missing: run prepare qa again"},
            errors=[f"{stub_rel} is missing"],
        )
    if qa.ledger_rel(target, qa.loop_hash(ctx.run, target)) != rec["ledger"]:
        return Result(
            "failed",
            1,
            {
                "message": "the review loop changed after the round was prepared (an amended team file or a change on GitHub): run prepare qa again"
            },
            errors=["the loop hash changed"],
        )
    report = ctx.run.p(stub_rel).read_text(encoding="utf-8")
    problems, block = review.check_report(
        report,
        ctx.run.p(cand_rel).read_text(encoding="utf-8"),
        qa.read_ledger(ctx.run, rec["ledger"]),
    )
    problems += review.stub_hash_problems(ctx.run, target, report, cand_rel)
    if report.split("\n", 1)[0] not in ("Status: incomplete", "Status: complete"):
        problems.append("the first line of the report is not a status line")
    if problems:
        if (
            len(workers.worker_ids_for(ctx.run, stub_rel)) >= 2
        ):  # the reviewer was replaced once already
            raise workers.stalled(
                f"the replacement reviewer of {stub_rel} also failed: {problems[0]}"
            )
        return Result(
            "failed",
            1,
            {
                "target": target,
                "round": n,
                "problems": len(problems),
                "first": problems[0],
            },
            errors=problems,
            inputs=[stub_rel, cand_rel],
        )
    head, sep, rest = report.partition("\n")
    if head != "Status: complete":
        flipped = "Status: complete" + sep + rest
        ctx.run.p(stub_rel).write_text(flipped, encoding="utf-8")
        st = state.load_state(ctx.run)
        st.setdefault("flipped", {})[stub_rel] = state.sha256_bytes(
            flipped.encode("utf-8")
        )
        state.save_state(ctx.run, st)
    return Result(
        "ok",
        0,
        {
            "target": target,
            "round": n,
            "findings": len(block["findings"]),
            "blocking": sum(1 for f in block["findings"] if f["blocking"]),
            "priors": len(block["priors"]),
        },
        inputs=[cand_rel],
        outputs=[stub_rel],
    )


register("check qa", _check_qa, None, _check_qa_args)


# ---------------------------------------------------------------- the approval brief and the approval (wave 10)
def _brief_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--root",
        default=".",
        help="the checkout the session runs in (to read the worker agent's model line)",
    )


def _refusal(exc: Exception) -> Result:
    """A refusal of `brief` or `ruling approve`: exit 5 is a wait with its one DECISION NEEDED line, anything else a stop or a failed check."""
    code, message, exit_code, wait = exc.code, exc.message, exc.exit_code, exc.wait
    if not code:
        return Result("failed", exit_code, {"message": message}, errors=[message])
    return Result(
        "wait" if exit_code == 5 else "failed",
        exit_code,
        {"code": code, "message": message},
        errors=[f"{code}: {message}"],
        wait=wait,
    )


def _brief(ctx: Ctx) -> Result:
    """Wave 10: `approval-brief.md`, once the live read and the review are current. A built brief is the approval wait (exit 5)."""
    run = ctx.run
    cfg, facts = ctx.config(), _facts(ctx)
    if not run.p("plan", "map.json").is_file():
        return Result(
            "failed",
            1,
            {"message": "there is no map: run build map first"},
            errors=["no plan/map.json"],
        )
    reason = live.stale_reason(run) or qa.plan_stale(run)
    if reason:
        reason = reason if "`plan-writes`" in reason else f"{qa.PLAN_STALE} ({reason})"
        return Result(
            "failed",
            4,
            {"code": "E-ITER-LIVE-STALE", "message": reason},
            errors=[f"E-ITER-LIVE-STALE: {reason}"],
        )
    try:
        review.refuse_while_blocking(run)
    except qa.QaRefused as exc:
        return _refusal(exc)
    info = review.loop_state(run, "plan")
    if not (
        info["state"] in ("pass", "accepted-at-cap")
        or (info["state"] == "escalate" and review.open_decision_rows(run, "plan"))
    ):
        why = {
            "stale": "the plan or the candidate changed after the last review round: the hashes recorded then differ from the current ones",
            "none": "the plan review has not run",
            "revise": "the plan review has not passed",
            "escalate": "the plan review ended without a Decision row to accept",
            "blocked": "the plan review ledger is blocked",
        }.get(info["state"], "the plan review has not passed")
        return Result(
            "failed",
            4,
            {"code": "E-ITER-REVIEW-STALE", "message": why},
            errors=[f"E-ITER-REVIEW-STALE: {why}"],
        )
    try:
        r = brief.Read(run, cfg, facts, ctx.args.root)
        if tables.render("apply-plan.tsv", r.rows) != run.p("apply-plan.tsv").read_text(
            encoding="utf-8"
        ):
            return Result(
                "failed",
                4,
                {"code": "E-ITER-LIVE-STALE", "message": qa.PLAN_STALE},
                errors=[f"E-ITER-LIVE-STALE: {qa.PLAN_STALE}"],
            )
        text = brief.build(r)
    except (workmap.MapError, render.RenderError) as exc:
        return Result("failed", 1, {"message": exc.message}, errors=[exc.message])
    problems = brief.check_brief(
        text,
        state.plan_code(run),
        len(brief.watcher_keys(r)),
        any(writeplan.classify(x) == "left-alone" for x in r.rows),
    )
    if problems:
        return Result(
            "failed",
            1,
            {"problems": len(problems), "first": problems[0]},
            errors=problems,
        )
    run.p("approval-brief.md").write_text(text, encoding="utf-8")
    line = brief.approval_line(run)
    return Result(
        "wait",
        5,
        {
            "plan_code": state.plan_code(run),
            "brief": "approval-brief.md",
            "watcher_stories": len(brief.watcher_keys(r)),
            "writes": sum(brief.write_counts(r.rows).values()),
        },
        wait=f"DECISION NEEDED: the approver reads approval-brief.md and answers with exactly `{line}` (optionally followed by without, no-publish, accept-findings).",
        outputs=["approval-brief.md"],
    )


register("brief", _brief, 10, _brief_args)


def _ruling_approve_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--message",
        required=True,
        help="the approver's own words: the exact approval line",
    )
    p.add_argument("--at", required=True, help="when the approver wrote it (ISO 8601)")
    p.add_argument("--by", required=True, help="the approver's person id")
    p.add_argument(
        "--channel",
        required=True,
        choices=["chat", "relay"],
        help="chat: the person's own message; relay: a coordinator's recorded relay quoting it",
    )
    p.add_argument(
        "--relayed-by",
        dest="relayed_by",
        default="",
        help="the coordinator's name (relay only)",
    )


def _ruling_approve(ctx: Ctx) -> Result:
    """Wave 10: record the approver's exact line, bound to the plan hash. Writes `approvals.tsv`; defers nothing (the session defers accepted rows)."""
    cfg = ctx.config()
    try:
        return _approve(ctx, cfg)
    except (brief.BriefError, qa.QaRefused) as exc:
        return _refusal(exc)


def _approve(ctx: Ctx, cfg: dict) -> Result:
    a, run = ctx.args, ctx.run
    approver = rulings._approver(cfg)
    if a.by != approver["id"]:
        raise brief.BriefError(
            "E-ITER-NOT-APPROVER", f"{a.by!r} is not the approver of the team file", 4
        )
    if a.channel == "relay" and not a.relayed_by.strip():
        raise brief.BriefError(
            "E-ITER-APPROVAL-REFUSED",
            "a relayed approval needs the coordinator's name (--relayed-by)",
            4,
        )
    if a.channel == "chat" and a.relayed_by:
        raise brief.BriefError(
            "E-ITER-APPROVAL-REFUSED",
            "--relayed-by belongs to the relay channel only",
            4,
        )
    try:
        datetime.fromisoformat(a.at.replace("Z", "+00:00"))
    except ValueError:
        raise brief.BriefError(
            "E-ITER-APPROVAL-REFUSED", f"--at {a.at!r} is not an ISO 8601 time", 4
        ) from None
    parsed = brief.parse_line(a.message, a.channel)
    if parsed["run"] != run.id:
        raise brief.BriefError(
            "E-ITER-APPROVAL-REFUSED",
            f"the line names run {parsed['run']!r}, not this run",
            4,
        )
    code = state.plan_code(run)
    if parsed["code"] != code:
        raise brief.BriefError(
            "E-ITER-APPROVAL-STALE",
            f"the plan code {parsed['code']} is not the current one ({code}): the plan changed, read the brief again",
            4,
        )
    stale = (
        live.stale_reason(run) or qa.plan_stale(run)
    )  # the same check `brief` makes: an approval is for the write plan a later live read or ruling would not change
    if stale:
        stale = stale if "`plan-writes`" in stale else f"{qa.PLAN_STALE} ({stale})"
        raise brief.BriefError("E-ITER-LIVE-STALE", stale, 4)
    problems = review.acceptance_problems(run, parsed["accept"])
    if problems:
        raise brief.BriefError(
            "E-ITER-APPROVAL-REFUSED",
            "accept-findings refused: " + "; ".join(problems),
            4,
        )
    review.refuse_while_blocking(run)
    info = review.loop_state(run, "plan")
    named = set(parsed["accept"])
    open_decisions = {
        f"plan:{x['lid']}" for x in review.open_decision_rows(run, "plan")
    }
    if not (
        info["state"] in ("pass", "accepted-at-cap")
        or (info["state"] == "escalate" and open_decisions and open_decisions <= named)
    ):
        raise brief.BriefError(
            "E-ITER-REVIEW-STALE",
            "the plan review has not passed for this plan, and every open Decision row is not named in accept-findings",
            4,
        )
    shown = run.p("approval-brief.md")
    if (
        not shown.is_file()
        or f"Plan code {code}"
        not in shown.read_text(encoding="utf-8").split("\n", 1)[0]
    ):
        raise brief.BriefError(
            "E-ITER-APPROVAL-STALE",
            "approval-brief.md is missing or was built for another plan code: run brief again",
            4,
        )
    existing = (
        tables.read(run.p("approvals.tsv")) if run.p("approvals.tsv").is_file() else []
    )
    aid = f"A{len(existing) + 1}"
    tables.append(
        run.p("approvals.tsv"),
        {
            "id": aid,
            "time": a.at,
            "approver": a.by,
            "plan_code": code,
            "plan_hash": state.plan_hash(run),
            "line": parsed["line"],
            "channel": a.channel,
            "relayed_by": a.relayed_by.strip(),
            "without": ",".join(parsed["without"]),
            "no_publish": "yes" if parsed["no_publish"] else "no",
            "accept_findings": ",".join(parsed["accept"]),
        },
    )
    return Result(
        "ok",
        0,
        {
            "approval": aid,
            "plan_code": code,
            "channel": a.channel,
            "without": ",".join(parsed["without"]) or "none",
            "no_publish": "yes" if parsed["no_publish"] else "no",
            "accept_findings": ",".join(parsed["accept"]) or "none",
        },
        outputs=["approvals.tsv"],
    )


register("ruling approve", _ruling_approve, 10, _ruling_approve_args)


# ---------------------------------------------------------------- wave 11: apply
def _apply_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--approved",
        default="",
        metavar="ID",
        help="the id of the approval row to write under; without it `apply` is a dry run that reads and writes nothing to GitHub",
    )


def _apply(ctx: Ctx) -> Result:
    """Wave 11: the dry run (`apply-dry.md`), or with `--approved <id>` the checks of the approval and the rows it covers."""
    cfg = ctx.config()
    run = ctx.run
    if not run.p("apply-plan.tsv").is_file():
        return Result(
            "failed",
            1,
            {"message": "there is no apply-plan.tsv: run plan-writes first"},
            errors=["no apply-plan.tsv"],
        )
    g = ghmod.Gh(cfg)
    try:
        if not ctx.args.approved:
            counts = applymod.dry_run(run, cfg, g, ctx.now)
            return Result(
                "ok",
                0,
                {"mode": "dry-run", **counts},
                inputs=["apply-plan.tsv"],
                outputs=[applymod.DRY],
            )
        approval = applymod.check_approved(run, cfg, g, ctx.args.approved)
        got = applymod.approved_run(run, cfg, _facts(ctx), g, approval, ctx.now)
    except (brief.BriefError, qa.QaRefused) as exc:
        return _refusal(exc)
    kv = {
        "mode": "approved",
        "approval": approval["id"],
        "rows": got["rows"],
        "run": got["run"],
        "not_run": got["not_run"],
        **got["board"],
    }
    if got["exit"]:
        kv.update(code=got["code"], message=got["message"])
    return Result(
        "failed" if got["exit"] else "ok",
        got["exit"],
        kv,
        errors=[f"{got['code']}: {got['message']}"] if got["exit"] else [],
        inputs=["apply-plan.tsv", "approvals.tsv"],
        outputs=[applymod.LOG, applymod.RESTRICTED]
        + (["apply-journal.tsv"] if run.p("apply-journal.tsv").is_file() else []),
        extra={"approval": approval["id"]},
    )


def _ready_check(ctx: Ctx) -> Result:
    """Wave 11, read only: would the watcher start each story this run approved? Writes `ready-check.md`; exit 1 only when a story this run approved is skipped."""
    cfg, facts = ctx.config(), _facts(ctx)
    got = readycheck.check(
        ctx.run, cfg, facts, readycheck.ReadOnly(ghmod.Gh(cfg)), ctx.now
    )
    kv = {
        "checked": got["checked"],
        "skipped": len(got["skipped"]),
        "left_to_a_person": len(got["left"]),
    }
    extra = {
        "ready_skipped": [f"{k}: {w}" for k, w in got["skipped"]],
        "left_to_a_person": [k for k, _ in got["left"]],
    }
    if got["skipped"]:
        first = got["skipped"][0]
        message = f"{first[0]} would be skipped by the watcher ({first[1]})"
        return Result(
            "failed",
            1,
            {"code": "E-ITER-WATCH-NOT-READY", "message": message, **kv},
            errors=[f"E-ITER-WATCH-NOT-READY: {message}"],
            inputs=["apply-plan.tsv"],
            outputs=[readycheck.FILE],
            extra=extra,
        )
    return Result(
        "ok", 0, kv, inputs=["apply-plan.tsv"], outputs=[readycheck.FILE], extra=extra
    )


register("ready-check", _ready_check, 11, writes=(readycheck.FILE,))

register(
    "apply",
    _apply,
    11,
    _apply_args,
    writes=(
        "apply-dry.md",
        "apply-journal.tsv",
        "apply-log.md",
        "restricted-writes.md",
    ),
)


# ---------------------------------------------------------------- close and return (wave 13) and the status report
def _status_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--final",
        action="store_true",
        help="close the run: the ClickUp record line, result.md, the record's first line last, the lock released",
    )
    p.add_argument(
        "--stop",
        default="",
        help="an E-ITER code of a stop: print its result block (for a stop before any run, leave --run out)",
    )


def _status_inputs(ctx: Ctx, run: state.Run) -> tuple:
    """(config, facts) of a run, or (None, None) when the run has not got far enough to hold them: a report is still written."""
    sub = Ctx(ctx.args, run, ctx.session, ctx.now)
    try:
        return sub.config(), _facts(sub)
    except (state.StateError, OSError, ValueError, KeyError):
        return None, None


def _write_status(ctx: Ctx, run: state.Run, values: dict) -> str:
    cfg, facts = _status_inputs(ctx, run)
    path, stamp = closeout.new_status_path(run, ctx.now)
    path.write_text(
        closeout.status_text(
            run, cfg, facts, values, closeout.held_waves(run), stamp, state.iso(ctx.now)
        ),
        encoding="utf-8",
    )
    return f"status/{path.name}"


def _status(ctx: Ctx) -> Result:
    """`status`: every end check, where the run resumes, a new `status/<stamp>.md` from a live read, and the result block last. `--final` closes the run.
    One report per call (the design lists the verb under I-1 and per-call reports under I-3; this build writes one per call)."""
    a = ctx.args
    if (
        a.stop in closeout.WAIT_CODES
    ):  # a wait prints no block and ends in one DECISION NEEDED line
        return Result("wait", 5, {"code": a.stop}, wait=closeout.wait_line(a.stop))
    if a.stop and not closeout.prints_block(a.stop):
        return Result(
            "stopped",
            2,
            {"code": a.stop, "message": "this stop prints no result block"},
        )
    if not a.run:
        if not a.stop or a.final:
            raise UsageError(
                "--run <run dir> is required (only `--stop <code>` without --final may leave it out, for a stop before any run)"
            )
        values = closeout.values_for(None, a.stop)
        return Result(
            "ok",
            0,
            {"outcome": "stopped", "stop": a.stop},
            block=closeout.render_block(values),
        )
    run = state.open_run(a.run)
    if a.final:
        closeout.check_lock(run, ctx.session)  # a refused --final leaves no result.md
        first = closeout.values_for(run, a.stop or None)
        run.p("result.md").write_text(
            closeout.render_block(first), encoding="utf-8"
        )  # ends_13 needs it beside the record's flipped first line
        closeout.close(run, ctx.session)
    values = closeout.values_for(run, a.stop or None)
    block = closeout.render_block(values)
    if a.final:
        run.p("result.md").write_text(block, encoding="utf-8")
    report = _write_status(ctx, run, values)
    kv = {
        "run": run.id,
        "dir": str(run.path),
        "outcome": values["outcome"],
        "wave": "none" if values["wave"] is None else values["wave"],
        "plan": values["plan"] or "none",
        "report": report,
        "final": "yes" if a.final else "no",
        "next": values["next"] or "none",
    }
    return Result("ok", 0, kv, block=block)


register("status", _status, None, _status_args, needs_run=False)


if __name__ == "__main__":
    sys.exit(main())
