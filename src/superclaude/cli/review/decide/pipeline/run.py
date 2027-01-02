"""`review decide contract`: versions, the run state and the result of a pipeline run.

`contract` prints the schema strings, the module and minimum CLI versions and the digests of the
files that steer a run. `--expect-version N` refuses another schema.

`contract --run <output folder>` opens the run, or resumes it: a run whose schemas, version or
file digests differ from the ones on disk now is refused. `--stage <name> --status <status>` marks
a stage, in the order of `STAGES`; `--context <id>` records which context ran it. A stage that may
take over `LONG_STAGE_S` seconds runs in the background, and the skill polls this state file.
`--finish` writes `result.json` from the cards.

Exit 0, or with `--finish` 20 PARTIAL and 21 EMPTY. Exit 22: schema, version or digest mismatch.
Exit 3: the run is not finished. Exit 1: refused. Exit 2: bad input.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

import superclaude
from superclaude.cli.engine.clock import TIME_FORMAT, utc_stamp
from superclaude.cli.engine.digest import sha256_hex
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import (
    cards,
    claims,
    collision,
    models,
    record,
    render,
)
from superclaude.cli.review.decide.pipeline import legend as lg
from superclaude.cli.review.decide.pipeline import preflight as pf
from superclaude.cli.review.decide.pipeline import resolve as rs
from superclaude.cli.review.decide.pipeline.quick import Refused, ref_text

STATE_FILE = models.STATE_FILE
STATE_SCHEMA = "decide-run-state/1"
MIN_CLI_VERSION = "6.5.0"  # the module version this contract was added in
# the stage order of `refs/stages.md`
STAGES = (
    "intake",
    "legend",
    "evidence",
    "classify",
    "debate",
    "judge",
    "sensitivity",
    "cards",
    "verify",
    "pack",
    "render",
    "blind-read",
    "blind-score",
    "finish",
)
STATUSES = ("running", "done", "skipped", "failed")
STATES = ("READY", "PARTIAL", "EMPTY", "AWAITING_OWNER")
MAX_PARALLEL = 3
LONG_STAGE_S = 120
CAP = "cap reached"
NO_LIMIT = "none set"  # no `stage_timeout_s` in the request: nothing is stopped
_TIME_FORMAT = TIME_FORMAT
_now = utc_stamp


class RunError(Exception):
    def __init__(self, code: int, message: str) -> None:
        super().__init__(message)
        self.code = code


def default_call_cap(decisions: int) -> int:
    """Spec section 13 proposes about 45 calls for 5 decisions and 350 for 40: a judgement."""
    return max(45, 9 * decisions)


def steering_files() -> dict[str, str]:
    """The text of every file that steers a run, by name, as the run would read it."""
    package = Path(__file__).resolve().parents[4] / "agents"
    found = {
        "rubric": ref_text("rubric.md"),
        "stage_table": ref_text("stages.md"),
        "card_template": ref_text("../templates/card.json"),
        "legend_parser": Path(lg.__file__).read_text(encoding="utf-8"),
    }
    for name in sorted(path.stem for path in package.glob("decide-*.md")):
        path = pf.find_agent(name, pf.default_agent_dirs()) or package / f"{name}.md"
        found[f"agent:{name}"] = path.read_text(encoding="utf-8")
    panels = {p.stem for d in rs.panel_dirs() for p in d.glob("decide-*.json")}
    for name in sorted(panels):
        found[f"panel:{name}"] = rs.find_panel_file(name).read_text(encoding="utf-8")
    return found


def digests() -> dict[str, str]:
    return {
        name: sha256_hex(text.encode("utf-8"))
        for name, text in steering_files().items()
    }


def versions() -> dict[str, Any]:
    return {
        "schemas": contract.SCHEMAS,
        "module_version": superclaude.__version__,
        "min_cli_version": MIN_CLI_VERSION,
        "digests": digests(),
    }


def _request(run_dir: Path) -> dict[str, Any]:
    text = (run_dir / "request.json").read_text(encoding="utf-8")
    request = contract.parse_strict(text)
    problems = contract.validate_request(request)
    if problems:
        code = contract.EXIT_MISMATCH if contract.wrong_schema(request) else 2
        raise RunError(code, "; ".join(problems))
    return request


def open_run(run_dir: Path) -> dict[str, Any]:
    """The state of the run; written on the first call, checked against the disk after that."""
    path = run_dir / STATE_FILE
    claims.refuse_symlinks(path)
    now = versions()
    if path.exists():
        state = lg.read_json(path)
        for key, name in (
            ("schemas", "E-SCHEMA-MISMATCH"),
            ("module_version", "E-VERSION-MISMATCH"),
        ):
            if state.get(key) != now[key]:
                raise RunError(
                    contract.EXIT_MISMATCH,
                    f"{name}: the run started with {state.get(key)}, now {now[key]}",
                )
        was, is_now = state.get("digests") or {}, now["digests"]
        changed = sorted(k for k in {*was, *is_now} if was.get(k) != is_now.get(k))
        if changed:
            raise RunError(
                contract.EXIT_MISMATCH,
                "E-DIGEST-MISMATCH: changed since the run started: "
                + ", ".join(changed),
            )
        return state
    request = _request(run_dir)
    config, _ = contract.resolve_config_depth(request)
    state = {
        "schema": STATE_SCHEMA,
        "run_id": request["run_id"],
        **now,
        "config": config,
        "call_cap": request.get("call_cap")
        or default_call_cap(len(request["decisions"])),
        "max_parallel": request.get("max_parallel", MAX_PARALLEL),
        "stage_limit": request.get("stage_timeout_s", NO_LIMIT),
        "stages": {},
        "started_at": _now(),
    }
    claims.write_run_file(path, state)
    return state


def mark(
    run_dir: Path,
    state: dict[str, Any],
    stage: str,
    status: str,
    context: str | None = None,
) -> None:
    if stage not in STAGES or status not in STATUSES:
        raise RunError(2, f"a stage of {STAGES} and a status of {STATUSES}")
    open_stages = [
        s
        for s in STAGES[: STAGES.index(stage)]
        if state["stages"].get(s, {}).get("status") not in ("done", "skipped")
    ]
    if open_stages:
        raise RunError(1, f"E-STAGE-ORDER: {stage} waits for {', '.join(open_stages)}")
    held = state["stages"].setdefault(stage, {})
    held["status"] = status
    if status == "running":  # marking it again restarts nothing
        held.setdefault("started_at", _now())
        held.setdefault("since", _now())
    else:
        held.update(spent_s=models.elapsed(held), finished_at=_now())
        held.pop("since", None)
    claims.write_run_file(run_dir / STATE_FILE, state)
    if context:  # the claim check needs a context for every earlier stage
        path = run_dir / "run-record.jsonl"
        claims.refuse_symlinks(path)
        with path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({"stage": stage, "context": context}) + "\n")


def over_timeout(state: dict[str, Any], now: datetime | None = None) -> list[str]:
    """The running stages past the mark for moving to the background. Nothing stops them here:
    the limit of the request is `stage_limit`, applied where a call is reserved."""
    return [
        name
        for name, held in state["stages"].items()
        if held["status"] == "running" and models.elapsed(held, now) > LONG_STAGE_S
    ]


def _card_row(
    decision: dict[str, Any], card: dict[str, Any], path: Path
) -> dict[str, Any]:
    """The `decisions[]` row of a card that passed (contract section 5)."""
    row = {"id": decision["id"], "class": card["class"], "status": "ok"}
    pick = card.get("pick")
    if not isinstance(pick, dict):  # a card that is not OPEN says why there is no pick
        said = pick[0] if isinstance(pick, list) else pick
        why = " ".join(str(said).split()[: contract.MAX_RATIONALE_WORDS])
        row.update(pick_option_id=None, pick_text="", rationale=why)
        return {**row, "card_path": str(path.resolve())}
    names = {o["id"]: o["name"] for o in card["options"]}
    words = " ".join(
        f"Over {names[r['over']]}: {r['why']}" for r in pick["beats_each_rival"]
    ).split()
    # the pipeline may add options (contract section 2); with none asked, the id is null
    row.update(
        pick_option_id=pick["option_id"] if decision.get("options") else None,
        pick_text=names[pick["option_id"]],
        confidence_level=pick["confidence_level"],
        rationale=" ".join(words[: contract.MAX_RATIONALE_WORDS]),
    )
    return {**row, "card_path": str(path.resolve())}


def finish(run_dir: Path, state: dict[str, Any]) -> int:
    """Writes `result.json` from the cards as they stand. No card changes. When the call cap is
    reached, or a stage ran past its limit, the cards that have not passed are recorded as
    BLOCKED, "cap reached" or "stage timed out"."""
    request = _request(run_dir)
    out, models_path = run_dir / "result.json", run_dir / models.MODELS
    claims.refuse_symlinks(out, models_path)
    given = len(record.answers(run_dir))
    if not models_path.exists():
        models_path.write_text("", encoding="utf-8")
    cap = state["call_cap"]
    held_calls = [r for r in models.reservations(run_dir) if r["kind"] == "call"]
    by_stage: dict[str, int] = {}
    for call in held_calls:
        by_stage[call["stage"]] = by_stage.get(call["stage"], 0) + 1
    calls = {"used": len(held_calls), "cap": cap, "by_stage": by_stage}
    loaded, checks, entries = cards.load(run_dir)
    if cut_short := record.unfinished(run_dir, checks):
        raise RunError(
            2,
            "E-ANSWER-UNFINISHED: give the newest answer again for "
            + ", ".join(cut_short),
        )
    ids = {card["id"] for _, card, _ in loaded}
    extra = {k: state[k] for k in ("module_version", "min_cli_version", "digests")}
    extra["invalid_calls"] = models.invalid_calls(models.rows(run_dir))
    stop = CAP if len(held_calls) >= cap else None
    if stop is None and models.past_limit(state):
        stop = models.TIMED_OUT
    extra["stage_limit"] = state.get("stage_limit", NO_LIMIT)
    if stop:  # spec section 13: deliver PARTIAL, the rest BLOCKED
        for _, card, digest in loaded:
            held = checks.get(card["id"], {})
            if cards.card_state(held, digest) not in ("passed", "BLOCKED"):
                checks[card["id"]] = {
                    **held,
                    "state": "blocked",
                    "defects": [stop],
                    "defects_sha256": digest,
                }
        for rid in cards.uncovered(run_dir, loaded):
            checks[rid] = {"state": "blocked", "defects": [stop]}
        claims.block_dependents(run_dir, checks)
        claims.write_run_file(run_dir / claims.CHECKS_FILE, {"cards": checks})
    if not request["decisions"]:
        extra.update(verified=False, checks_run=[])
        return contract.write_result(
            out,
            request,
            None,
            models_path,
            state["started_at"],
            _now(),
            extra=extra,
            calls=calls,
        )
    graded: list[dict[str, Any]] = []
    added: dict[str, set[str]] = {}  # the option ids the pipeline added, by decision
    unfinished: list[str] = []
    waiting = False
    answered = {a["card"] for a in record.answers(run_dir)}
    for decision in request["decisions"]:
        rid = decision["id"]
        found = next(
            (
                (path, card, digest)
                for path, card, digest in loaded
                if rid == card["id"] or rid in card.get("aliases", [])
            ),
            None,
        )
        held = checks.get(found[1]["id"] if found else rid, {})
        card_state = cards.card_state(held, found[2] if found else "")
        if card_state == "BLOCKED":
            if held.get("blocked_by"):
                cause = f"it depends on the blocked card {held['blocked_by']}"
            elif held.get("defects") in ([CAP], [models.TIMED_OUT]):
                cause = held["defects"][0]
            else:
                cause = "the card failed its checks after its repairs"
            graded.append(contract.blocked_row(rid, cause))
        elif card_state == "passed" and not (
            cards.gate(found[1], ids, entries)
            or cards.dropped(found[1], request["decisions"])
        ):
            graded.append(_card_row(decision, found[1], found[0]))
            asked = {o["id"] for o in decision.get("options") or []}
            added[rid] = {o["id"] for o in cards.card_rows(found[1], "options")} - asked
            waiting |= found[1]["class"] == "OPEN" and found[1]["id"] not in answered
        elif stop:
            graded.append(contract.blocked_row(rid, stop))
        else:
            unfinished.append(rid)
    if unfinished:
        raise RunError(
            claims.EXIT_REPAIR,
            "E-NOT-FINISHED: no card has passed for " + ", ".join(unfinished),
        )
    render.render(run_dir)
    independence = collision.report(run_dir)
    extra.update(
        verified=all(row["status"] == "ok" for row in graded),
        checks_run=["claims", "pack", "blind-score"],
        independence=independence,
    )
    origin = request.get("origin") or {}
    if out.exists() and given > state.get("answers_at_finish", 0):
        # a newer answer: the older result is kept, whatever its state, under a dated name
        stamp, n = _now().replace(":", ""), 0
        while (aside := run_dir / f"result.{stamp}-{n}.json").exists():
            n += 1
        claims.refuse_symlinks(aside)
        out.rename(aside)
    state["answers_at_finish"] = given
    claims.write_run_file(run_dir / STATE_FILE, state)
    return contract.write_result(
        out,
        request,
        None,
        models_path,
        state["started_at"],
        _now(),
        pack_path=(run_dir / "pack.md").resolve(),
        extra=extra,
        calls=calls,
        graded=graded,
        added=added,
        # someone can answer: the run waits for the owner while an open card has no answer
        awaiting=waiting
        and origin.get("reply_route") in ("dispatch-reply", "person-only"),
    )


def contract_main(args: list[str]) -> None:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide contract", allow_abbrev=False
    )
    parser.add_argument("--expect-version", type=int, help="the schema number wanted")
    parser.add_argument("--run", type=Path, help="the output folder of a run")
    parser.add_argument("--stage", help="a stage to mark")
    parser.add_argument("--status", help="its status")
    parser.add_argument("--context", help="the context id that ran the stage")
    parser.add_argument("--finish", action="store_true", help="write result.json")
    ns = parser.parse_args(args)
    try:
        if ns.expect_version not in (None, contract.SCHEMA_VERSION):
            raise RunError(
                contract.EXIT_MISMATCH,
                f"E-SCHEMA-MISMATCH: expected version {ns.expect_version}, this module "
                f"is {contract.SCHEMA_VERSION}",
            )
        if ns.run is None:
            if ns.stage or ns.finish:
                raise RunError(2, "--stage and --finish need --run")
            print(json.dumps(versions(), indent=2))
            sys.exit(0)
        if not ns.run.is_dir():
            raise lg.BadInput(f"no run folder {ns.run}")
        state = open_run(ns.run)
        if ns.stage:
            mark(ns.run, state, ns.stage, ns.status, ns.context)
        if ns.finish:
            sys.exit(finish(ns.run, state))
        shown = {k: v for k, v in state.items() if k != "digests"}
        print(json.dumps({**shown, "over_timeout": over_timeout(state)}))
    except RunError as exc:
        print(exc, file=sys.stderr)
        sys.exit(exc.code)
    except claims.ClaimsError as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)
    except (lg.BadInput, Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"bad input: {exc}", file=sys.stderr)
        sys.exit(2)
    sys.exit(0)
