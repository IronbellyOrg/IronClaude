"""`review decide answer` and `record-plan`: owner answers and the recording plan (spec 8, 9).

`answer --dir <run> --answer <file>` takes `{"answers": [{"card", "words", "reference",
"revision", "option_id", "scope", "authorizes"}]}`: the owner's exact words, where they were
said and what they allow. The answered cards, and every card that depends on one through
`edges.json`, go back through the checks; only the answered cards get one more repair. Other
cards are untouched.

`record-plan --dir <run> --edits <file>` takes `{"edits": [{"card", "answer", "target",
"change"}]}`, `answer` being the reference of the newest answer of that card, and writes
`recording-plan.md`. It is a plan only: nothing is ever written to GitHub.

Exit 0: recorded. Exit 1: refused, with a named error. Exit 2: bad input.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.pipeline import cards, claims, deps
from superclaude.cli.review.decide.pipeline import legend as lg
from superclaude.cli.review.decide.pipeline.quick import Refused

ANSWERS_FILE = "answers.json"
PLAN_FILE = "recording-plan.json"
PLAN_TEXT = "recording-plan.md"
ANSWER_TEXT = ("card", "words", "reference", "scope", "authorizes")
EDIT_TEXT = ("card", "answer", "target", "change")


class RecordError(ValueError):
    """The message starts with a named error, such as `E-ANSWER-STALE`."""


def answers(run_dir: Path) -> list[dict[str, Any]]:
    return claims.load_run_file(run_dir, ANSWERS_FILE, "answers", [])


def unfinished(run_dir: Path, checks: dict[str, Any]) -> list[str]:
    """The cards whose newest answer was recorded but whose reset was not: a stop between
    the two writes. Giving that answer again finishes it."""
    newest = {a["card"]: a["reference"] for a in answers(run_dir)}
    return sorted(
        c for c, ref in newest.items() if checks.get(c, {}).get("answer") != ref
    )


def dependents(edges: list[dict[str, str]], ids: set[str]) -> set[str]:
    """The cards that depend on one of `ids`, through any number of edges."""
    found, more = set(), set(ids)
    while more:
        more = {e["card"] for e in edges if e["depends_on"] in more} - found - ids
        found |= more
    return found


def _rows(data: Any, key: str, text: tuple[str, ...]) -> list[dict[str, Any]]:
    rows = data.get(key) if isinstance(data, dict) else None
    if not (isinstance(rows, list) and rows):
        raise lg.BadInput(f"the file needs a `{key}` list")
    for row in rows:
        if not isinstance(row, dict):
            raise lg.BadInput(f"a row of `{key}` is not an object")
        empty = [
            k for k in text if not (isinstance(row.get(k), str) and row[k].strip())
        ]
        if empty:
            raise RecordError(f"E-{key[:-1].upper()}-EMPTY: " + ", ".join(empty))
    return rows


def _option(card: dict[str, Any], option_id: Any) -> dict[str, str] | None:
    """What an option does, to tell later whether it changed."""
    for option in cards.card_rows(card, "options"):
        if option.get("id") == option_id:
            return {k: str(option.get(k)) for k in ("name", "description")}
    return None


def answer(run_dir: Path, data: Any) -> dict[str, list[str]]:
    """Records the answers and sends the affected cards back through the checks."""
    rows = _rows(data, "answers", ANSWER_TEXT)
    loaded, checks, _ = cards.load(run_dir)
    held_cards = {card["id"]: (card, digest) for _, card, digest in loaded}
    recorded = answers(run_dir)
    known = {(a["card"], a["reference"]) for a in recorded}
    newest = {a["card"]: a["reference"] for a in recorded}
    cut_short = set(unfinished(run_dir, checks))
    new: list[dict[str, Any]] = []
    redo: dict[str, str] = {}  # card to the reference whose reset never finished
    for row in rows:
        card_id = row["card"]
        if (card_id, row["reference"]) in known:  # no second record
            if card_id in cut_short and newest[card_id] == row["reference"]:
                redo[card_id] = row["reference"]
            continue
        if card_id not in held_cards:
            raise RecordError(f"E-ANSWER-CARD: no card {card_id}")
        card, digest = held_cards[card_id]
        state = cards.card_state(checks.get(card_id, {}), digest)
        if state not in ("passed", "BLOCKED"):
            raise RecordError(
                f"E-ANSWER-NOT-SHOWN: card {card_id} has not been delivered as it is now"
            )
        if row.get("revision") != card.get("revision"):
            raise RecordError(
                f"E-ANSWER-STALE: card {card_id} is at revision {card.get('revision')}"
            )
        option = _option(card, row.get("option_id"))
        if option is None:
            raise RecordError(
                f"E-ANSWER-AMBIGUOUS: card {card_id}: ask the owner which option is meant"
            )
        kept = {k: row[k] for k in (*ANSWER_TEXT, "revision", "option_id")}
        new.append({**kept, "option": option})
        known.add((card_id, row["reference"]))
    if not (new or redo):
        return {"reentered": []}
    path = run_dir / deps.EDGES_FILE
    edges = deps.read_edges(lg.read_json(path)) if path.exists() else []
    given = {**redo, **{a["card"]: a["reference"] for a in new}}
    named = set(given)
    again = sorted(named | dependents(edges, named))
    for card_id in again:
        held = checks.setdefault(card_id, {"repairs": 0})
        if card_id in named:  # the answered card alone gets one more repair
            held["owner_regenerations"] = held.get("owner_regenerations", 0) + 1
        held.update(state="repair", sha256=None)  # every check runs again
        for key in ("blind", "blocked_by", "defects", "defects_sha256"):
            held.pop(key, None)
    claims.write_run_file(run_dir / ANSWERS_FILE, {"answers": recorded + new})
    edits = claims.load_run_file(run_dir, PLAN_FILE, "edits", [])
    _write_plan(run_dir, [e for e in edits if e["card"] not in again])  # voided
    for card_id, reference in given.items():
        checks[card_id]["answer"] = reference
    # last: the stored reference says that everything above happened
    claims.write_run_file(run_dir / claims.CHECKS_FILE, {"cards": checks})
    return {"reentered": again}


def _write_plan(run_dir: Path, edits: list[dict[str, Any]]) -> None:
    said = {(a["card"], a["reference"]): a for a in answers(run_dir)}
    lines = [
        "# Recording plan",
        "",
        "A plan only. Nothing here has been written anywhere.",
    ]
    for edit in edits:
        row = said[(edit["card"], edit["answer"])]
        lines += [
            "",
            f"## Card {edit['card']}: {edit['target']}",
            "",
            f"- Change: {edit['change']}",
            f'- Authorized by the owner\'s answer at {row["reference"]}: "{row["words"]}"',
            f"- Card revision {row['revision']}, option: {row['option']['name']}",
            f"- Scope: {row['scope']}",
            f"- The answer authorizes: {row['authorizes']}",
        ]
    claims.write_run_file(run_dir / PLAN_FILE, {"edits": edits})
    claims.refuse_symlinks(run_dir / PLAN_TEXT)
    (run_dir / PLAN_TEXT).write_text("\n".join(lines) + "\n", encoding="utf-8")


def record_plan(run_dir: Path, data: Any) -> int:
    """Adds edits to the plan; every one needs an answer of the card as it still stands."""
    rows = _rows(data, "edits", EDIT_TEXT)
    loaded, checks, _ = cards.load(run_dir)
    held_cards = {card["id"]: (card, digest) for _, card, digest in loaded}
    said = {(a["card"], a["reference"]): a for a in answers(run_dir)}
    newest = {a["card"]: a["reference"] for a in answers(run_dir)}  # the last one wins
    edits = claims.load_run_file(run_dir, PLAN_FILE, "edits", [])
    for row in rows:
        card_id = row["card"]
        given = said.get((card_id, row["answer"]))
        if given is None or card_id not in held_cards:
            raise RecordError(
                f"E-PLAN-NO-ANSWER: card {card_id} has no owner answer {row['answer']}"
            )
        if row["answer"] != newest[card_id]:
            raise RecordError(
                f"E-PLAN-OLD-ANSWER: card {card_id}: the answer {row['answer']} was "
                f"replaced; cite the newest one, {newest[card_id]}"
            )
        card, digest = held_cards[card_id]
        if (
            card_id in unfinished(run_dir, checks)
            or cards.card_state(checks.get(card_id, {}), digest) != "passed"
        ):
            raise RecordError(
                f"E-PLAN-NOT-PASSED: card {card_id} has not passed again since it changed"
            )
        if _option(card, given["option_id"]) != given["option"]:
            raise RecordError(
                f"E-PLAN-STALE: card {card_id}: the answered option changed; ask again"
            )
        edit = {k: row[k] for k in EDIT_TEXT}
        if edit not in edits:
            edits.append(edit)
    _write_plan(run_dir, edits)
    return len(edits)


def _main(name: str, flag: str, run, args: list[str]) -> None:
    parser = argparse.ArgumentParser(
        prog=f"superclaude review decide {name}", allow_abbrev=False
    )
    parser.add_argument("--dir", type=Path, required=True, help="the run folder")
    parser.add_argument(f"--{flag}", type=Path, required=True, help="a JSON file")
    ns = parser.parse_args(args)
    try:
        if not ns.dir.is_dir():
            raise lg.BadInput(f"no run folder {ns.dir}")
        done = run(ns.dir, lg.read_json(getattr(ns, flag)))
    except RecordError as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)
    except (lg.BadInput, Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"bad input: {exc}", file=sys.stderr)
        sys.exit(2)
    print(json.dumps(done))
    sys.exit(0)


def answer_main(args: list[str]) -> None:
    _main("answer", "answer", answer, args)


def record_plan_main(args: list[str]) -> None:
    _main("record-plan", "edits", lambda d, data: {"edits": record_plan(d, data)}, args)
