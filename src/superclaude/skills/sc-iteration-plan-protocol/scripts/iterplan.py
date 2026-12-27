#!/usr/bin/env python3
"""iterplan.py: the one driver of the iteration planning skill.

Always run from the installed skill, from any working directory:

    uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> [...]

Every verb prints exactly one `ITERPLAN <verb> <status> key=value ...` line (a wait, exit 5, adds one `DECISION NEEDED:` line
after it) and logs one line to record.md. A checker verb marks its wave ended in state.json and clears every later wave.
Exit codes: 0 done; 1 a check failed or a write did not read back; 2 usage, config, run-folder or unexpected error; 3 a GitHub
read failed after three tries or its answer is not JSON; 4 refused by a guard; 5 needs a person. Standard library only.

What the approval checks do not prove: they stop mistakes and stale previews, but they do not prove that a person
approved, because the calling agent supplies every value they compare. The protection is the skill's instructions and
the account that is allowed to write.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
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
    handoffs,
    intake,
    links,
    live,
    mapcheck,
    planrecord,
    qa,
    render,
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
from lib import keys as keymod  # noqa: E402
from lib.gh import GhError  # noqa: E402
from lib.keys import KeysError  # noqa: E402
from lib.tables import TablesError  # noqa: E402

with open(state.SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    VOCAB = json.load(_fh)

KNOWN_ERRORS = (
    intake.IntakeError,
    snapshot.SnapshotError,
    state.StateError,
    rulings.RulingError,
    config.ConfigError,
    GhError,
    TablesError,
    KeysError,
)

# Every verb the driver knows. `register` refuses a name that is not in this list.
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
    "status",
]


# ---------------------------------------------------------------- results and registry
@dataclass
class Result:
    status: str = "ok"
    exit_code: int = 0
    kv: dict = field(default_factory=dict)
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


VERBS: dict[str, Verb] = {}


def register(
    name: str,
    run: Callable,
    wave: int | None = None,
    add_args: Callable | None = None,
    needs_run: bool = True,
) -> None:
    if name not in ALL_VERBS:
        raise ValueError(f"{name!r} is not a verb of the driver")
    VERBS[name] = Verb(name, run, wave, add_args, needs_run)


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
    now: object = None

    def config(self) -> dict:
        """The validated team file the run was made with (run/config.lock.json, written by intake)."""
        p = self.run.p("config.lock.json")
        if not p.is_file():
            raise state.StateError(
                "E-ITER-USAGE",
                "the run has no config.lock.json (intake has not run)",
                2,
            )
        try:
            return config.validate(json.loads(p.read_text(encoding="utf-8")))
        except ValueError as exc:
            raise state.StateError(
                "E-ITER-USAGE", f"config.lock.json is not readable: {exc}", 2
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


def build_parser(verb: Verb | None, name: str) -> argparse.ArgumentParser:
    p = _Parser(prog=f"iterplan.py {name}", add_help=True)
    p.add_argument(
        "--run",
        help="the run folder"
        + ("" if verb is None or verb.needs_run else " (made by this verb)"),
    )
    if verb is not None and verb.add_args:
        verb.add_args(p)
    return p


# ---------------------------------------------------------------- the run of one verb
def _record(run: state.Run, verb: Verb, result: Result) -> None:
    """One line in the run's record log for every call of a verb."""
    kv = " ".join(f"{k}={fmt_value(v)}" for k, v in result.kv.items())
    state.append_record(
        run,
        f"{state.iso(state.utc_now())} {verb.name} {result.status} exit={result.exit_code}"
        + (f" {kv}" if kv else ""),
    )


def _error_result(exc: Exception) -> Result:
    code = getattr(exc, "code", None) or "E-ITER-USAGE"
    message = getattr(exc, "message", None) or str(exc)
    return Result(
        "error",
        getattr(exc, "exit_code", 2),
        {"code": code, "message": message},
    )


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
    verb = VERBS.get(name)
    if verb is None:
        emit(
            name,
            "error",
            {"code": "E-ITER-USAGE", "message": f"{name!r} is not a verb"},
        )
        return 2
    held: list = []
    try:
        return _call(name, verb, rest, held)
    finally:
        for lock in held:
            lock.close()


def _call(name: str, verb: Verb, rest: list[str], held: list) -> int:
    """One verb: run it, print its line, log it."""
    run = None
    try:
        args = build_parser(verb, name).parse_args(rest)
        if args.run and (lock := state.lock_run(args.run)):
            held.append(lock)
        if verb.needs_run:
            if not args.run:
                raise UsageError("--run <run dir> is required")
            run = state.open_run(args.run)
        result = verb.run(Ctx(args, run, state.utc_now()))
    except UsageError as exc:
        result = Result("error", 2, {"code": "E-ITER-USAGE", "message": exc.message})
    except KNOWN_ERRORS as exc:
        result = _error_result(exc)
    except (
        Exception
    ) as exc:  # the class name only: the text can quote a file or a token
        kv = {"code": "E-ITER-INTERNAL", "message": type(exc).__name__}
        result = Result("error", 2, kv)
    if result.run is not None:
        run = result.run
    kv = dict(result.kv)
    if run:
        kv.setdefault("run", run.id)
        kv.setdefault(
            "dir", str(run.path)
        )  # the absolute run folder, for a worker prompt
    emit(name, result.status, kv, result.wait, result.block)
    if run is not None and run.p("state.json").exists():
        try:
            _record(run, verb, result)
        except OSError as exc:
            sys.stderr.write(f"iterplan: could not log the verb: {exc}\n")
    return result.exit_code


# ---------------------------------------------------------------- shared verbs: ruling add, ruling list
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
    fed = [
        int(w) for w, kinds in VOCAB["ruling_kinds_by_wave"].items() if a.kind in kinds
    ]

    def unfinish():  # a ruling clears the waves it feeds, before it is recorded
        if fed:
            state.clear_from(ctx.run, min(fed))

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
        before_append=unfinish,
    )
    return Result(
        "ok",
        0,
        {
            "id": row["id"],
            "kind": row["kind"],
            "key": row["key"],
            "by": row["by"],
            "plan_code": state.plan_code(ctx.run),
        },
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


register("ruling add", _ruling_add, None, _ruling_add_args)
register("ruling list", _ruling_list, None, _ruling_list_args)


# ---------------------------------------------------------------- intake (wave 0)
def _intake_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--config",
        help="the team file (else the install default)",
    )
    p.add_argument(
        "--iteration",
        help="the board title of the target iteration (else the next one by start date)",
    )


def _intake(ctx: Ctx) -> Result:
    """Wave 0: every live read that can stop the run, then a new run folder. Nothing is written until they have all passed."""
    a = ctx.args
    try:
        loaded = config.load(a.config or None)
        facts = intake.gather(ghmod.Gh(loaded["config"]), loaded, a.iteration, ctx.now)
        model = os.environ.get("ANTHROPIC_MODEL") or "not reported"
        run = intake.write_new_run(loaded["config"], loaded, facts, model, ctx.now)
    except KNOWN_ERRORS as exc:
        return _error_result(exc)
    state.end_wave(run, 0)
    return Result(
        "ok",
        0,
        {
            "iteration": render.untrusted_title(facts["iteration"]["title"]),
            "repositories": len(facts["repositories"]),
            "project_write": facts["project_write"],
        },
        run=run,
    )


register("intake", _intake, 0, _intake_args, needs_run=False)


# ---------------------------------------------------------------- snapshot verbs (wave 1)
def _facts(ctx: Ctx) -> dict:
    p = ctx.run.p("facts.json")
    if not p.is_file():
        raise state.StateError(
            "E-ITER-USAGE", "the run has no facts.json (intake has not run)", 2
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
    )


def _pull_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--refresh",
        action="store_true",
        help="pull again over a finished snapshot, write refresh.md and clear waves 2 and later (rerun from prepare)",
    )


def _pull(ctx: Ctx) -> Result:
    cfg, facts = ctx.config(), _facts(ctx)
    old = snapshot.load_current(ctx.run) if ctx.args.refresh else None
    if ctx.args.refresh and old is None:
        return _no_snapshot()
    stamp = ctx.now.strftime("%Y%m%dT%H%M%SZ")
    n = 1
    while ctx.run.p("snapshot", stamp).exists():
        n += 1
        stamp = f"{ctx.now.strftime('%Y%m%dT%H%M%SZ')}-{n}"
    g = ghmod.Gh(cfg)
    try:
        out = snapshot.pull(g, cfg, facts, stamp)
    except (
        snapshot.SnapshotError
    ) as exc:  # the previous snapshot stays current; nothing was written
        return Result(
            "failed",
            1,
            {"code": exc.code, "message": exc.message},
        )
    if old is not None:
        return _refresh(ctx, cfg, facts, g, old, out)
    state.clear_from(ctx.run, 1)  # before the first write: a stop leaves less finished
    snapshot.write_pull(ctx.run, out)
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
    )


def _refresh(ctx: Ctx, cfg: dict, facts: dict, g, old: dict, out: dict) -> Result:
    """`pull --refresh`: the new snapshot becomes current, `refresh.md` says what changed, the carryover and ongoing tables are read again
    from it, and waves 2 and later are not ended: the session reruns from `prepare` (a card whose issue did not change is reused)."""
    known = {r["repo"].lower() for r in cfg["repositories"]}
    named = snapshot.named_pull_requests(cards.load_cards(ctx.run), known)
    text, counts = snapshot.refresh_text(g, cfg, facts, ctx.run.id, old, out, named)
    tables_read = all(ctx.run.p(n).is_file() for n in ("carryover.tsv", "ongoing.tsv"))
    state.clear_from(ctx.run, 1)  # ended again below, once both tables are rebuilt
    snapshot.write_pull(ctx.run, out)
    state.write_file(ctx.run.p("refresh.md"), text)
    snap = snapshot.load_current(ctx.run)
    if ctx.run.p("carryover.tsv").is_file():
        tables.write(
            ctx.run.p("carryover.tsv"),
            snapshot.carryover_rows(
                g, cfg, facts, snap, tables.read(ctx.run.p("board.tsv"))
            ),
        )
    if ctx.run.p("ongoing.tsv").is_file():
        tables.write(
            ctx.run.p("ongoing.tsv"), snapshot.ongoing_rows(g, cfg, facts, snap)
        )
    if tables_read:
        state.end_wave(ctx.run, 1)  # waves 2 and later stay not ended
    return Result(
        "ok",
        0,
        {
            "stamp": out["stamp"],
            "refresh": "yes",
            **counts,
            "named_pull_requests": len(named),
        },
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
        )
    rows = snapshot.carryover_rows(
        ghmod.Gh(cfg), cfg, facts, snap, tables.read(ctx.run.p("board.tsv"))
    )
    state.clear_from(ctx.run, 1)
    tables.write(ctx.run.p("carryover.tsv"), rows)
    return Result(
        "ok",
        0,
        {
            "count": len(rows),
            "from_closeout_note": sum(r["source"] == "closeout-note" for r in rows),
            "needs_status_note": sum(r["needs_status_note"] == "yes" for r in rows),
        },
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
    state.clear_from(ctx.run, 1)  # a count that differs leaves wave 1 not ended too
    tables.write(ctx.run.p("ongoing.tsv"), rows)
    if len(rows) != open_in_scope:
        return Result(
            "failed",
            1,
            {
                "code": "E-ITER-SNAPSHOT-COUNT",
                "message": "ongoing rows differ from the open in-scope issues",
            },
        )
    state.end_wave(ctx.run, 1)
    return Result(
        "ok",
        0,
        {
            "count": len(rows),
            "picked_up": sum(r["picked_up"] == "picked-up" for r in rows),
        },
    )


def keymod_prefix(key: str) -> str:
    return key.rsplit("-", 1)[0]


register("pull", _pull, 1, _pull_args)
register("carryover", _carryover, 1)
register("ongoing", _ongoing, 1)


# ---------------------------------------------------------------- the card wave (2)
TEMPLATES = state.SKILL_BASE / "templates"


def _list_text(pairs: list[tuple[str, str]]) -> str:
    return (
        "\n".join(f"- `{k}`: {v}" for k, v in pairs) or "- none defined in the config"
    )


def _prepare(ctx: Ctx) -> Result:
    """Wave 2: the issue inputs, the batches, the card stubs, the prompts and one worker per batch.

    An issue whose card key matches a finished card (this run's, or the newest other run's) gets that card whole in `cards/reused.md`
    and no worker; only the other issues go into batches."""
    cfg, facts = ctx.config(), _facts(ctx)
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
    state.clear_from(ctx.run, 2)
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
    # every issue gets its input file and its card key; a card finished by an earlier build with the same key is copied, not judged again
    info: dict[str, dict] = {}
    for r in rows:
        rel = f"inputs/{r['key']}.md"
        repo = next(
            c["repo"]
            for c in cfg["repositories"]
            if c["key"] == r["key"].rsplit("-", 1)[0]
        )
        text = cards.input_file_text(
            r,
            snap["issues.json"][r["key"]],
            cards.read_comments(g, repo, int(r["number"])),
            carry.get(r["key"]),
            ongoing.get(r["key"]),
        )
        ctx.run.p(rel).parent.mkdir(parents=True, exist_ok=True)
        state.write_file(ctx.run.p(rel), text)
        info[r["key"]] = {
            "key": r["key"],
            "title": r["title"],
            "repo": repo,
            "input": rel,
            "hash": hashlib.sha256(text.encode("utf-8")).hexdigest(),
            "card_key": cards.card_key(text, cfg),
        }
    pool: dict = {}
    older = cards.newest_other_run(ctx.run)
    for folder in ([older.joinpath("cards")] if older else []) + [ctx.run.p("cards")]:
        pool.update(cards.finished_cards(folder))  # this run's own cards win
    for old in [
        *ctx.run.p("cards").glob("*.md"),
        *ctx.run.p("stubs", "cards").glob("*.md"),
    ]:
        old.unlink()  # a leftover card file from an earlier build cannot stand in for a fresh card
    for old in ctx.run.p("prompts").glob("card-*.md"):
        old.unlink()  # nor can its prompt send a worker to a batch that no longer exists
    table, known = cards.check_context(ctx.run, cfg, facts)
    reused: dict[str, str] = {}
    for r in rows:
        hit = pool.get(info[r["key"]]["card_key"])
        if not hit or hit[0] != r["key"]:
            continue
        card = cards.parse_cards(hit[1]).get(r["key"], {})
        if card.get("Input hash") == info[r["key"]]["hash"] and not cards.check_card(
            r["key"], card, cfg, known, table
        ):  # reused only when it still passes the checks of this run
            reused[r["key"]] = hit[1]
    plan = cards.batches([r for r in rows if r["key"] not in reused])
    manifest = []
    jobs = []
    if reused:
        ctx.run.p("cards").mkdir(parents=True, exist_ok=True)
        blocks = [reused[k] for k in sorted(reused, key=keymod.parse_key)]
        state.write_file(
            ctx.run.p(cards.REUSED_FILE), cards.reused_text(ctx.run.id, blocks)
        )
        manifest += [
            {"key": k, "input_file": info[k]["input"], "batch": cards.REUSED}
            for k in sorted(reused, key=keymod.parse_key)
        ]
    for i, batch in enumerate(plan, 1):
        nn = f"{i:02d}"
        items = [info[r["key"]] for r in batch]
        manifest += [
            {"key": it["key"], "input_file": it["input"], "batch": nn} for it in items
        ]
        stub_rel = f"cards/batch-{nn}.md"
        cards.write_stub(
            ctx.run, stub_rel, cards.stub_text(card_tpl, i, ctx.run.id, items)
        )
        wid = f"card-{nn}"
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
            return Result(
                "failed",
                1,
                {"message": str(exc)},
            )
        ctx.run.p("prompts").mkdir(exist_ok=True)
        state.write_file(ctx.run.p(prompt_rel), prompt)
        jobs.append((wid, prompt_rel, stub_rel, [it["input"] for it in items]))
    tables.write(ctx.run.p("manifest.tsv"), manifest)
    return Result(
        "ok",
        0,
        {
            "batches": len(plan),
            "issues": len(manifest) - len(reused),
            "workers": len(jobs),
            "reused": len(reused),
        },
    )


def _flip_all(ctx: Ctx, files: list) -> None:
    for rel in files:
        cards.flip(ctx.run, rel)


def _check_cards(ctx: Ctx) -> Result:
    """Judge every batch file once; when all pass, each first line flips to `Status: complete` and wave 2 ends."""
    cfg, facts = ctx.config(), _facts(ctx)
    problems, files = cards.check_batches(ctx.run, cfg, facts)
    if problems:
        return Result(
            "failed",
            1,
            {"problems": len(problems), "first": problems[0]},
        )
    _flip_all(ctx, files)
    state.end_wave(ctx.run, 2)
    n = sum(
        len(cards.parse_cards(ctx.run.p(rel).read_text(encoding="utf-8")))
        for rel in files
    )
    return Result(
        "ok",
        0,
        {"batches": len(files), "cards": n},
    )


register("prepare", _prepare, 2)
register("check cards", _check_cards, 2)


# ---------------------------------------------------------------- the theme wave (3)
def _prepare_merge(ctx: Ctx) -> Result:
    """Wave 3: the `buckets.md` stub with the config's features pasted in, the merge prompt and the merge worker."""
    cfg = ctx.config()
    if not state.ended(ctx.run, 2):
        return Result(
            "failed",
            1,
            {"message": "the cards are not complete: run check cards first"},
        )
    manifest = tables.read(ctx.run.p("manifest.tsv"))
    stub_rel = "plan/buckets.md"
    state.clear_from(ctx.run, 3)
    text = themes.stub_text(
        (TEMPLATES / "buckets.md").read_text(encoding="utf-8"),
        ctx.run.id,
        len(manifest),
        cfg,
    )
    cards.write_stub(ctx.run, stub_rel, text)
    wid = "merge-01"
    err = _merge_prompt(ctx, cfg, "merge", wid, stub_rel, len(manifest))
    if err:
        return err
    return Result(
        "ok",
        0,
        {"worker": wid, "issues": len(manifest), "features": len(cfg["features"])},
    )


def _merge_prompt(
    ctx: Ctx, cfg: dict, mode: str, wid: str, stub_rel: str, count: int
) -> Result | None:
    """Write `prompts/<wid>.md` from the merge prompt (mode merge or place); a Result only when the prompt cannot be filled."""
    input_rels = cards.card_files(ctx.run) + ["manifest.tsv"]
    try:
        prompt = cards.fill_prompt(
            (TEMPLATES / "prompts" / "prompt-merge.md").read_text(encoding="utf-8"),
            {
                "MODE": mode,
                "RUN": ctx.run.id,
                "STUB": stub_rel,
                "COUNT": str(count),
                "LIMIT": str(themes.THEME_SIZE_LIMIT),
                "INPUTS": "\n".join(f"  - `{r}`" for r in input_rels),
                "FEATURES": themes.features_text(cfg),
                "VOCABULARY": themes.vocabulary_text(),
            },
        )
    except ValueError as exc:
        return Result("failed", 1, {"message": str(exc)})
    ctx.run.p("prompts").mkdir(exist_ok=True)
    state.write_file(ctx.run.p(f"prompts/{wid}.md"), prompt)
    return None


def _prepare_place(ctx: Ctx) -> Result:
    """Wave 3 after a refresh: the stub holds the earlier themes and dependency lines unchanged, with a fill marker for the new issues."""
    cfg = ctx.config()
    if not state.ended(ctx.run, 2):
        return Result(
            "failed",
            1,
            {"message": "the cards are not complete: run check cards first"},
        )
    cur, base = ctx.run.p("plan", "buckets.md"), ctx.run.p("plan", "buckets-base.md")
    if cur.is_file() and cur.read_text(encoding="utf-8").startswith(
        "Status: complete\n"
    ):
        state.write_file(base, cur.read_text(encoding="utf-8"))
    if not base.is_file():
        return Result(
            "failed",
            1,
            {"message": "there are no earlier themes to place into: run prepare merge"},
        )
    keys = {m["key"] for m in tables.read(ctx.run.p("manifest.tsv"))}
    known = set(keys)
    for name in ("keys.tsv", "known.tsv"):
        if ctx.run.p(name).is_file():
            known |= {r["key"] for r in tables.read(ctx.run.p(name))}
    text, new, dropped = themes.place_stub_text(
        (TEMPLATES / "buckets.md").read_text(encoding="utf-8"),
        base.read_text(encoding="utf-8"),
        ctx.run.id,
        cfg,
        keys,
        known,
    )
    state.clear_from(ctx.run, 3)
    cards.write_stub(ctx.run, "plan/buckets.md", text)
    wid = "place-01"
    if new:
        err = _merge_prompt(ctx, cfg, "place", wid, "plan/buckets.md", len(new))
        if err:
            return err
    return Result(
        "ok",
        0,
        {"worker": wid if new else "none", "new": len(new), "dropped": len(dropped)},
    )


def _check_buckets(ctx: Ctx) -> Result:
    """Judge buckets.md; only when it passes and the file is unchanged does its first line flip to `Status: complete`."""
    cfg = ctx.config()
    problems, rel = themes.check_file(ctx.run, cfg)
    if problems:
        codes = [p.split(":", 1)[0] for p in problems if p.startswith("E-ITER-")]
        kv = {"problems": len(problems), "first": problems[0]}
        if codes:
            kv["code"] = codes[0]
        return Result(
            "failed",
            1,
            kv,
        )
    cards.flip(ctx.run, rel)
    state.end_wave(ctx.run, 3)
    f = ctx.run.p(rel)
    n = len(
        themes.parse_themes(
            themes.split_sections(f.read_text(encoding="utf-8")).get("Themes", "")
        )
    )
    return Result(
        "ok",
        0,
        {"themes": n},
    )


register("prepare merge", _prepare_merge, 3)
register("prepare place", _prepare_place, 3)
register("check buckets", _check_buckets, 3)


# ---------------------------------------------------------------- the cross-issue analysis wave (4)
def _pairs(ctx: Ctx) -> Result:
    """Wave 4: the candidate pairs, the slices of whole themes, the link report stubs, their prompts and one worker per slice."""
    ctx.config()
    if not state.ended(ctx.run, 3):
        return Result(
            "failed",
            1,
            {"message": "the themes are not complete: run check buckets first"},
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
    cards_by_key = cards.load_cards(ctx.run)
    found = links.candidate_pairs(keys, titles, texts, cards_by_key)
    state.clear_from(ctx.run, 4)
    # A judgment of an issue or a pair whose issues did not change since the last judged build is kept: only new or changed ones
    # get a worker. The signature of a pair holds both issues' input files and cards and the signals that made it a candidate.
    isig = {
        k: hashlib.sha256(
            (
                ctx.run.p("inputs", f"{k}.md").read_text("utf-8")
                + repr(cards_by_key.get(k))
            ).encode()
        ).hexdigest()
        for k in keys
    }
    old_issue, old_pair = links.keep_judgments(ctx.run)
    shutil.rmtree(ctx.run.p("plan", "links"), ignore_errors=True)
    shutil.rmtree(ctx.run.p("stubs", "plan", "links"), ignore_errors=True)
    if not found:
        tables.write(ctx.run.p("plan", "pairs.tsv"), [])
        links.apply_links(ctx.run, {}, False)  # no judged pair: empty the old ones
        state.end_wave(ctx.run, 4)  # no pairs, no report to check
        return Result(
            "ok",
            0,
            {"pairs": 0, "slices": 0, "no_pairs": "yes"},
        )
    slices = links.make_slices(links.theme_units(ctx.run), found)
    stub_rels = [f"plan/links/links-{s['slice']}.md" for s in slices]
    ordered = sorted(
        found, key=lambda p: (links.order_key(p[0]), links.order_key(p[1]))
    )
    pair_ids = {p: f"P{i}" for i, p in enumerate(ordered, 1)}
    psig = {
        pair_ids[p]: hashlib.sha256(
            f"{isig[p[0]]}|{isig[p[1]]}|{','.join(sorted(found[p]))}".encode()
        ).hexdigest()
        for p in ordered
    }
    ctx.run.p("plan", "links").mkdir(parents=True, exist_ok=True)
    state.write_file(
        ctx.run.p("plan", "links", "sigs.json"),
        json.dumps({"issues": isig, "pairs": psig}),
    )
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
    card_files = cards.card_files(ctx.run)
    jobs = []
    ctx.run.p("prompts").mkdir(exist_ok=True)
    reused = 0
    for s, stub_rel in zip(slices, stub_rels):
        stub = links.report_text(tpl, ctx.run.id, s, titles, pair_ids, found)
        keep_issue = {k: old_issue[isig[k]] for k in s["keys"] if isig[k] in old_issue}
        keep_pair = {
            pair_ids[p]: old_pair[psig[pair_ids[p]]]
            for p in s["pairs"]
            if psig[pair_ids[p]] in old_pair
        }
        stub = links.prefill(stub, keep_issue, keep_pair)
        reused += len(keep_pair)
        cards.write_stub(ctx.run, stub_rel, stub)
        if not workers.FILL.search(stub):  # every pair of the slice was judged before
            continue
        wid = f"links-{s['slice']}"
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
            return Result(
                "failed",
                1,
                {"message": str(exc)},
            )
        prompt_rel = f"prompts/{wid}.md"
        state.write_file(ctx.run.p(prompt_rel), prompt)
        jobs.append((wid, prompt_rel, stub_rel, input_rels))
    return Result(
        "ok",
        0,
        {
            "pairs": len(found),
            "slices": len(slices),
            "workers": len(jobs),
            "reused": reused,
        },
    )


def _no_pairs(ctx: Ctx) -> bool:
    pairs = ctx.run.p("plan", "pairs.tsv")
    return pairs.is_file() and not tables.read(pairs)


def _check_links(ctx: Ctx) -> Result:
    """Judge every link report; only when all pass and each file is unchanged do the first lines flip to `Status: complete`."""
    if _no_pairs(ctx):
        return Result("ok", 0, {"slices": 0, "no_pairs": "yes"})
    if not ctx.run.p("plan", "links", "slices.tsv").is_file():
        return Result(
            "failed",
            1,
            {"message": "there are no link slices: run pairs first"},
        )
    problems, got = links.check_slices(ctx.run, ctx.config())
    if problems:
        return Result(
            "failed",
            1,
            {"problems": len(problems), "first": problems[0]},
        )
    _flip_all(ctx, got["files"])
    return Result(
        "ok",
        0,
        {"slices": len(got["files"]), "pairs": len(got["pairs"])},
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
        )
    if not ctx.run.p("plan", "links", "slices.tsv").is_file():
        return Result(
            "failed",
            1,
            {"message": "there are no link slices: run pairs first"},
        )
    problems, got = links.check_slices(ctx.run, ctx.config())
    if problems:
        return Result(
            "failed",
            1,
            {"problems": len(problems), "first": problems[0]},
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
        )
    if not ctx.args.dry_run:
        state.clear_from(ctx.run, 4)
    changed = links.apply_links(ctx.run, got["pairs"], ctx.args.dry_run)
    if not ctx.args.dry_run:
        state.end_wave(ctx.run, 4)
    return Result(
        "ok",
        0,
        {"changed": len(changed), "dry_run": "yes" if ctx.args.dry_run else "no"},
    )


register("pairs", _pairs, 4)
register("check links", _check_links, 4)
register("apply links", _apply_links, 4, _apply_links_args)


def _select(ctx: Ctx) -> Result:
    """Wave 5: every open in-scope issue goes in or out with one closed reason (REQ 5.4). Refuses unless in plus out is the whole set."""
    cfg, facts = ctx.config(), _facts(ctx)
    if not state.ended(ctx.run, 4):
        return Result(
            "failed",
            1,
            {
                "message": "the cross-issue analysis is not complete: finish wave 4 first"
            },
        )
    inp = selection.load_inputs(ctx.run, cfg, facts)
    missing = [r["key"] for r in inp.rows if r["key"] not in inp.cards]
    if missing:
        return Result(
            "failed",
            1,
            {"message": f"no card for {missing[0]}"},
        )
    rows = selection.decide(inp)
    problems = selection.check(inp, rows)
    if problems:
        return Result(
            "failed",
            1,
            {"problems": len(problems), "first": problems[0]},
        )
    ctx.run.p("plan").mkdir(exist_ok=True)
    state.clear_from(ctx.run, 5)
    tables.write(ctx.run.p("plan", "selection.tsv"), rows)
    state.end_wave(ctx.run, 5)
    kept = sum(r["in_out"] == "in" for r in rows)
    return Result(
        "ok",
        0,
        {"total": len(rows), "in": kept, "out": len(rows) - kept},
    )


register("select", _select, 5)


def _assign(ctx: Ctx) -> Result:
    """Wave 6: one owner per selected story, the theme owners and the split rules (REQ 6). A story with no candidate is E-ITER-NO-OWNER."""
    cfg, facts = ctx.config(), _facts(ctx)
    if not state.ended(ctx.run, 5):
        return Result(
            "failed",
            1,
            {"message": "the selection is not complete: run select first"},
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
        )
    state.clear_from(ctx.run, 6)
    tables.write(ctx.run.p("plan", "assignment.tsv"), out.rows)
    tables.write(ctx.run.p("plan", "themes.tsv"), out.themes)
    state.end_wave(ctx.run, 6)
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
    )


register("assign", _assign, 6)


def _build_map(ctx: Ctx) -> Result:
    """Wave 7: `plan/map.json` (lanes, start lines, tasks, write intents) and `PLAN.md`. Nothing is written when one of them fails."""
    cfg, facts = ctx.config(), _facts(ctx)
    if not state.ended(ctx.run, 6):
        return Result(
            "failed",
            1,
            {"message": "the assignment is not complete: run assign first"},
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
        )
    try:
        plan = planrecord.plan_text(
            inp,
            data,
            (TEMPLATES / "build" / "plan-record.md").read_text(encoding="utf-8"),
            ctx.run.id,
        )
    except (workmap.MapError, render.RenderError) as exc:
        return Result(
            "failed",
            1,
            {"message": exc.message},
        )
    ctx.run.p("plan").mkdir(exist_ok=True)
    blob = workmap.dumps(data)
    mp = ctx.run.p("plan", "map.json")
    state.clear_from(ctx.run, 7)
    state.write_file(mp, blob)
    state.write_file(ctx.run.p("PLAN.md"), plan)
    c = data["counts"]
    return Result(
        "ok",
        0,
        {
            "stories": c["stories"],
            "tasks": c["tasks"],
            "features": c["features"],
            "lanes": c["lanes"],
            "merges": len(data["task_merges"]),
        },
    )


register("build map", _build_map, 7)


def _check_map(ctx: Ctx) -> Result:
    """Wave 7, the producer self-check (G8): MAP-1 to MAP-6 on the map and the two owner-facing texts, before any review."""
    cfg, facts = ctx.config(), _facts(ctx)
    mp = ctx.run.p("plan", "map.json")
    if not mp.is_file() or not ctx.run.p("PLAN.md").is_file():
        return Result(
            "failed",
            1,
            {"message": "there is no map: run build map first"},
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
        )
    plan = ctx.run.p("PLAN.md").read_text(encoding="utf-8")
    found = mapcheck.check(inp, data, plan, {}, ctx.run)
    if found:
        return Result(
            "failed",
            1,
            {"problems": len(found), "first": f"{found[0][0]}: {found[0][1]}"},
        )
    state.end_wave(ctx.run, 7)
    return Result(
        "ok",
        0,
        {"checks": len(mapcheck.CHECKS), "stories": len(data["stories"])},
    )


register("check map", _check_map, 7)


def _map_data(ctx: Ctx) -> dict | Result:
    """`plan/map.json` as data, or the Result that says wave 7 has not ended."""
    mp = ctx.run.p("plan", "map.json")
    if not state.ended(ctx.run, 7) or not mp.is_file():
        return Result(
            "failed",
            1,
            {
                "message": "the work map is not checked: run build map and check map first"
            },
        )
    return json.loads(mp.read_text(encoding="utf-8"))


def _build_handoffs(ctx: Ctx) -> Result:
    """Wave 8: the owner, feature and story files and `handoff/stories.json`, built from the map. Nothing is written when one fails."""
    cfg, facts = ctx.config(), _facts(ctx)
    data = _map_data(ctx)
    if isinstance(data, Result):
        return data
    inp = workmap.load_inputs(ctx.run, cfg, facts)
    try:
        files = handoffs.build(inp, data, ctx.run.id)
    except (workmap.MapError, render.RenderError) as exc:
        return Result("failed", 1, {"message": exc.message})
    state.clear_from(ctx.run, 8)
    for folder in handoffs.FOLDERS:
        for stale in ctx.run.p("handoff", folder).glob("*.md"):
            stale.unlink()  # a person or story that left the plan has no file
    for rel, text in files.items():
        ctx.run.p(rel).parent.mkdir(parents=True, exist_ok=True)
        state.write_file(ctx.run.p(rel), text)
    return Result(
        "ok",
        0,
        {
            "owners": sum(r.startswith("handoff/owners/") for r in files),
            "features": sum(r.startswith("handoff/features/") for r in files),
            "stories": sum(r.startswith("handoff/stories/") for r in files),
        },
    )


def _check_handoffs(ctx: Ctx) -> Result:
    """Wave 8 checker: the files under `handoff/` agree with `plan/map.json` and keep the writing rules."""
    cfg, facts = ctx.config(), _facts(ctx)
    data = _map_data(ctx)
    if isinstance(data, Result):
        return data
    files = handoffs.read_files(ctx.run)
    if not files:
        return Result(
            "failed",
            1,
            {"message": "there are no handoff files: run build handoffs first"},
        )
    problems = handoffs.check(workmap.load_inputs(ctx.run, cfg, facts), data, files)
    if problems:
        return Result("failed", 1, {"problems": len(problems), "first": problems[0]})
    state.end_wave(ctx.run, 8)
    return Result("ok", 0, {"files": len(files), "stories": len(data["stories"])})


register("build handoffs", _build_handoffs, 8)
register("check handoffs", _check_handoffs, 8)


def _live_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--require-fresh",
        action="store_true",
        dest="require_fresh",
        help="read nothing: refuse (exit 4, E-ITER-LIVE-STALE) when the map or the rulings changed after the last live read, or the last read found drift",
    )


def _live(ctx: Ctx) -> Result:
    """Wave 10: a fresh read-only look at GitHub, compared with the snapshot. Drift is E-ITER-LIVE-DRIFT (exit 1), listed as text in
    `live-drift.md`: rebuild from the wave it touches, then read again."""
    if ctx.args.require_fresh:
        reason = live.stale_reason(ctx.run)
        if reason:
            return Result(
                "failed",
                4,
                {"code": "E-ITER-LIVE-STALE", "message": reason},
            )
        return Result("ok", 0, {"fresh": "yes"})
    cfg, facts = ctx.config(), _facts(ctx)
    if snapshot.load_current(ctx.run) is None or not ctx.run.p("keys.tsv").is_file():
        return _no_snapshot()
    absent = live.missing_plan_files(ctx.run)
    if absent:
        return Result(
            "failed",
            1,
            {
                "message": f"the plan is not built: {absent[0]} is missing (run the waves up to assign first)"
            },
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
        )
    keys = [r["key"] for r in got["rows"]]
    lines = live.drift(
        live.snapshot_projection(ctx.run, keys), got["rows"], got["new_issues"]
    )
    live.write(ctx.run, got, stamp, state.iso(ctx.now), lines)
    drift_file = ctx.run.p(
        "live-drift.md"
    )  # the drift as text, one line each; absent when the read is clean
    if lines:
        state.write_file(
            drift_file,
            "# Drift since the snapshot\n\n" + "".join(f"- {ln}\n" for ln in lines),
        )
    else:
        drift_file.unlink(missing_ok=True)
    kv = {
        "keys": len(keys),
        "watchers": sum(d["watcher"] == "yes" for d in got["detail"]),
        "blockers_unknown": sum(r["blocker_read"] == "unknown" for r in got["rows"]),
    }
    if lines:
        return Result(
            "failed",
            1,
            {"code": "E-ITER-LIVE-DRIFT", "drift": len(lines), "first": lines[0], **kv},
        )
    return Result(
        "ok",
        0,
        {"drift": 0, **kv},
    )


register("live", _live, 10, _live_args)


def _plan_writes(ctx: Ctx) -> Result:
    """Wave 10: `apply-plan.tsv`, planned from the newest live read (read side only; nothing is written to GitHub). Rewritten only when its bytes change."""
    cfg, facts = ctx.config(), _facts(ctx)
    if not ctx.run.p("plan", "map.json").is_file():
        return Result(
            "failed",
            1,
            {"message": "there is no map: run build map first"},
        )
    reason = live.stale_reason(ctx.run)
    if reason:
        return Result(
            "failed",
            4,
            {"code": "E-ITER-LIVE-STALE", "message": reason},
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
        )
    plan = writeplan.build(inp)
    target = ctx.run.p("apply-plan.tsv")
    new_text = tables.render("apply-plan.tsv", plan.rows)
    changed = not target.is_file() or target.read_text(encoding="utf-8") != new_text
    if changed:
        state.clear_from(ctx.run, 9)  # the review and approval stood on the old plan
    tables.write(target, plan.rows)
    state.write_file(
        ctx.run.p("start-left.txt"), "".join(f"{x}\n" for x in plan.start_left)
    )
    qa.record_inputs(ctx.run)  # last: what the plan was built from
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
        # what the plan stands on: `prepare qa` compares these with the files now
    )


register("plan-writes", _plan_writes, 10)


# ---------------------------------------------------------------- the plan review (wave 9)
def _prepare_qa_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--target",
        default="plan",
        help="the subject of the review: plan (the links keep their worker report and `check links`)",
    )
    p.add_argument(
        "--recheck",
        action="store_true",
        help="the one re-check round, after the blocking findings of the first review were answered by rulings or a rebuild",
    )


def _prepare_qa(ctx: Ctx) -> Result:
    """The review of the plan: the live reads, the candidate, the report stub and the prompt of one fresh reviewer (round 1, or the re-check)."""
    if ctx.args.target != "plan":
        raise UsageError(f"--target must be plan, not {ctx.args.target!r}")
    cfg = ctx.config()
    try:
        got = qa.prepare(ctx.run, cfg, ghmod.Gh(cfg), ctx.args.recheck)
    except qa.QaRefused as exc:
        return _refusal(exc)
    except ValueError as exc:
        return Result("failed", 1, {"message": str(exc)})
    return Result("ok", 0, {"target": "plan", **got})


register("prepare qa", _prepare_qa, None, _prepare_qa_args)


def _check_qa(ctx: Ctx) -> Result:
    """Judge the reviewer's report for the round `prepare qa` last built. A PASS ends wave 9; a FAIL lists blocking findings (exit 1)."""
    if ctx.args.target != "plan":
        raise UsageError(f"--target must be plan, not {ctx.args.target!r}")
    ctx.config()
    try:
        got = qa.check(ctx.run, qa.latest(ctx.run))
    except qa.QaRefused as exc:
        return _refusal(exc)
    if got["verdict"] == "FAIL":
        return Result("failed", 1, {"target": "plan", **got})
    return Result("ok", 0, {"target": "plan", **got})


register("check qa", _check_qa, None, _prepare_qa_args)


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
        return Result(
            "failed",
            exit_code,
            {"message": message},
        )
    return Result(
        "wait" if exit_code == 5 else "failed",
        exit_code,
        {"code": code, "message": message},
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
        )
    reason = live.stale_reason(run) or qa.plan_stale(run)
    if reason:
        reason = reason if "`plan-writes`" in reason else f"{qa.PLAN_STALE} ({reason})"
        return Result(
            "failed",
            4,
            {"code": "E-ITER-LIVE-STALE", "message": reason},
        )
    try:
        qa.gate(run)
    except qa.QaRefused as exc:
        return _refusal(exc)
    try:
        r = brief.Read(run, cfg, facts, ctx.args.root)
        if tables.render("apply-plan.tsv", r.rows) != run.p("apply-plan.tsv").read_text(
            encoding="utf-8"
        ):
            return Result(
                "failed",
                4,
                {"code": "E-ITER-LIVE-STALE", "message": qa.PLAN_STALE},
            )
        text = brief.build(r)
    except (workmap.MapError, render.RenderError) as exc:
        return Result(
            "failed",
            1,
            {"message": exc.message},
        )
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
        )
    state.write_file(run.p("approval-brief.md"), text)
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
        wait=f"DECISION NEEDED: the approver reads approval-brief.md and answers with exactly `{line}` (optionally followed by `without <kind>[,<kind>]`).",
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
    """Wave 10: record the approver's exact line, bound to the plan code. Writes `approvals.tsv`."""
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
        zone = datetime.fromisoformat(a.at.replace("Z", "+00:00")).tzinfo
    except ValueError:
        zone = None
    if zone is None:
        msg = f"--at {a.at!r} is not an ISO 8601 time with Z or an offset"
        raise brief.BriefError("E-ITER-APPROVAL-REFUSED", msg, 4)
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
    qa.gate(
        run
    )  # a blocking finding left after the re-check is a wait for the approver (QaRefused, exit 5)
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
    row = {
        "id": aid,
        "time": a.at,
        "approver": a.by,
        "plan_code": code,
        "line": parsed["line"],
        "channel": a.channel,
        "relayed_by": a.relayed_by.strip(),
        "without": ",".join(parsed["without"]),
    }
    tables.check_row("approvals.tsv", row)  # a refused row unfinishes nothing
    state.clear_from(run, 10)
    tables.append(run.p("approvals.tsv"), row)
    state.end_wave(run, 10)
    state.set_approval(run, aid)
    return Result(
        "ok",
        0,
        {
            "approval": aid,
            "plan_code": code,
            "channel": a.channel,
            "without": ",".join(parsed["without"]) or "none",
        },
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
        )
    g = ghmod.Gh(cfg)
    try:
        if not ctx.args.approved:
            counts = applymod.dry_run(run, cfg, g, ctx.now)
            return Result(
                "ok",
                0,
                {"mode": "dry-run", **counts},
            )
        approval = applymod.check_approved(run, cfg, g, ctx.args.approved)
        got = applymod.approved_run(run, cfg, _facts(ctx), g, approval, ctx.now)
    except (brief.BriefError, qa.QaRefused) as exc:
        return _refusal(exc)
    if not got["exit"]:
        state.end_wave(run, 11)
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
    )


register(
    "apply",
    _apply,
    11,
    _apply_args,
)


# ---------------------------------------------------------------- close and return (wave 13)
def _status_args(p: argparse.ArgumentParser) -> None:
    p.add_argument(
        "--final",
        action="store_true",
        help="close the run: the record's first line `Status: complete`, then result.md",
    )
    p.add_argument(
        "--stop",
        default="",
        help="an E-ITER code of a stop: print its result block (for a stop before any run, leave --run out)",
    )


def _status(ctx: Ctx) -> Result:
    """`status`: the first wave not ended (where a resume starts) and the result block last. `--final` closes the run."""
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
        return Result(
            "ok",
            0,
            {"outcome": "stopped", "stop": a.stop},
            block=closeout.render_block(closeout.values_for(None, a.stop)),
        )
    run = state.open_run(a.run)
    if a.final:
        closeout.close(run)
    values = closeout.values_for(run, a.stop or None)
    block = closeout.render_block(values)
    if a.final:
        state.write_file(run.p("result.md"), block)
    resume = state.next_wave(run)
    kv = {
        "run": run.id,
        "dir": str(run.path),
        "outcome": values["outcome"],
        "wave": "none" if values["wave"] is None else values["wave"],
        "resume": "none" if resume is None else resume,
        "plan": values["plan"] or "none",
        "final": "yes" if a.final else "no",
        "next": values["next"] or "none",
    }
    return Result("ok", 0, kv, block=block, run=run)  # the driver logs it


register("status", _status, None, _status_args, needs_run=False)


if __name__ == "__main__":
    sys.exit(main())
