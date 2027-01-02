"""The debate stage of the full pipeline (spec section 6).

Prepares the briefs of the three advocates and the judge and checks the text they return. The
skill makes the Agent calls. The seats are the panel slots `judge`, `advchg`, `advmin` and
`advauth`. In the first round an advocate sees no other output, and in the rebuttal only the
others' objections, unnamed; the judge never learns which stance wrote what. A pick's recorded reason names only the fixed criteria. An option that several
advocates propose is shown to the judge once, with one advocate's notes, picked by their text, and
the evidence references of all of them; the other notes are kept in the run folder. No text is
refused for its wording.

`review decide debate` (at the end of this module) writes the brief files of a round and checks
its replies.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

from superclaude.cli.engine.digest import sha256_hex
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import legend as lg
from superclaude.cli.review.decide.pipeline import resolve as rs
from superclaude.cli.review.decide.pipeline.fences import unfence
from superclaude.cli.review.decide.pipeline.quick import (
    Refused,
    ref_text,
    refuse_symlinks,
)

SEATS = ("judge", "advchg", "advmin", "advauth")
STANCES = {"advchg": "change", "advmin": "minimal", "advauth": "authority"}
CRITERIA = ("cost", "reversibility", "evidence", "owner_fit")
BATCH = 5  # questions per advocate call
REBUTTAL_WORDS = 150
NOTES = ("cost", "assumptions", "evidence_refs")  # what an advocate adds to its option
UNSHOWN = "debate-unshown-notes.json"  # in the run folder
RUN_RECORD = "run-record.jsonl"
UNSHOWN_LINE = json.dumps(
    {
        "stage": "debate",
        "note": "the judge was shown one advocate's notes for an option several "
        f"advocates proposed; the other notes are in {UNSHOWN}",
    }
)
# what an advocate is shown of a question and of an evidence entry: no verdict, no label
QUESTION_KEYS = ("id", "title", "question", "options", "context")
NEUTRAL_EVIDENCE = ("id", "source", "quotation", "location", "speaker", "questions")


class DebateError(ValueError):
    """The message starts with a named error, such as `E-SEAT-MISSING`."""


def seats(resolution: dict[str, Any]) -> dict[str, dict[str, str]]:
    """The seat agent of each debate slot of a resolved panel."""
    by_slot = {r["slot_id"]: r for r in resolution["reviewers"]}
    missing = [s for s in SEATS if s not in by_slot]
    if missing:
        raise DebateError("E-SEAT-MISSING: the panel has no slot " + ", ".join(missing))
    return {
        s: {
            "agent": rs.seat_agent(by_slot[s]["model"]),
            "model": by_slot[s]["model"],
        }
        for s in SEATS
    }


def batches(cards: list[Any]) -> list[list[Any]]:
    return [cards[i : i + BATCH] for i in range(0, len(cards), BATCH)]


def parse_reply(text: str, what: str) -> list[dict[str, Any]]:
    """The `cards` rows of a reply that is one JSON object, fenced or not."""
    body = unfence(text)
    try:
        rows = json.loads(body)["cards"]
        if not all(
            isinstance(r, dict) and isinstance(r.get("card"), str) for r in rows
        ):
            raise ValueError("a row without a card id")
    except (ValueError, KeyError, TypeError, RecursionError) as exc:
        raise DebateError(f"E-BAD-REPLY: {what}: {exc}") from None
    return rows


def rows_by_card(text: str, cards: list[str], what: str) -> dict[str, dict[str, Any]]:
    rows = parse_reply(text, what)
    by_card = {r["card"]: r for r in rows}
    if len(rows) != len(by_card) or sorted(by_card) != sorted(cards):
        raise DebateError(f"E-BAD-REPLY: {what}: one row for each of {cards} is needed")
    return by_card


def require_text(row: dict[str, Any], keys: tuple[str, ...], what: str) -> None:
    empty = [k for k in keys if not (isinstance(row.get(k), str) and row[k].strip())]
    if empty:
        raise DebateError(f"E-BAD-REPLY: {what}: no text for " + ", ".join(empty))


def brief_section(text: str, heading: str) -> str:
    """The text under `## heading` or `### heading`, up to the next heading of any level."""
    found = re.search(rf"(?ms)^##+ {re.escape(heading)}\n(.*?)(?=^##|\Z)", text)
    if not found:
        raise DebateError(f"E-BRIEF: no section {heading!r}")
    return found[1].strip()


def _block(title: str, value: Any) -> str:
    return f"## {title}\n\n```json\n{json.dumps(value, indent=2)}\n```"


def _pick_keys(rows: list[dict[str, Any]], keys: tuple[str, ...]) -> list[dict]:
    return [{k: row[k] for k in keys if k in row} for row in rows]


def _advocate_head(slot: str) -> tuple[str, str]:
    role = ref_text("roles/advocate.md")
    intro = role.split("\n## Stances", 1)[0]
    stance = brief_section(role, STANCES[slot])
    return role, f"{intro}\n\n## Your stance\n\n{stance}"


def advocate_brief(
    slot: str, questions: list[dict[str, Any]], evidence: list[dict[str, Any]]
) -> str:
    """The first-round brief: the same neutral material for every advocate."""
    role, head = _advocate_head(slot)
    return "\n\n".join(
        [head, brief_section(role, "First round"), *_material(questions, evidence)]
    )


def _material(
    questions: list[dict[str, Any]], evidence: list[dict[str, Any]]
) -> list[str]:
    """What every advocate call holds: its questions and their evidence, no verdict."""
    if len(questions) > BATCH:
        raise DebateError(f"E-BATCH: at most {BATCH} questions per advocate call")
    ids = {q["id"] for q in questions}
    shown = [e for e in evidence if ids & set(e.get("questions") or [])]
    asked = _pick_keys(questions, QUESTION_KEYS)
    return [
        _block("Questions", asked),
        _block("Evidence", _pick_keys(shown, NEUTRAL_EVIDENCE)),
    ]


def option_id(card: str, option: dict[str, Any]) -> str:
    """An id from the option's content: advocates cannot see each other's ids."""
    said = "\0".join([card, option["name"].strip(), option["description"].strip()])
    return "opt-" + sha256_hex(said.encode())[:8]


def validate_advocate(text: str, cards: list[str]) -> list[dict[str, Any]]:
    by_card = rows_by_card(text, cards, "advocate output")
    for card, row in by_card.items():
        what = f"advocate output for {card}"
        option = row.get("option")
        if not isinstance(option, dict):
            raise DebateError(f"E-BAD-REPLY: {what}: no option")
        require_text(option, ("name", "description"), what)
        require_text(row, ("cost", "objection"), what)
        for key in ("assumptions", "evidence_refs"):
            listed = row.get(key, [])
            if not (
                isinstance(listed, list) and all(isinstance(x, str) for x in listed)
            ):
                raise DebateError(f"E-BAD-REPLY: {what}: `{key}` is a list of texts")
        if {"pick", "verdict", "recommendation"} & set(row):
            raise DebateError(f"E-BAD-REPLY: {what}: an advocate gives no verdict")
        row["option"] = {k: option[k] for k in ("name", "description")}
        row["option"]["id"] = option_id(card, option)
    return [by_card[c] for c in cards]


def _shuffled(items: list[Any]) -> list[Any]:
    """An order that follows from the content alone, so it says nothing about the stance."""
    return sorted(
        items,
        key=lambda x: sha256_hex(json.dumps(x, sort_keys=True).encode()),
    )


def _distinct(items: list[Any]) -> list[Any]:
    """The same text from two advocates is shown once: a repeat would be a tally."""
    return _shuffled(list({json.dumps(x, sort_keys=True): x for x in items}.values()))


def _objections(outputs: dict[str, list[dict[str, Any]]]) -> list[dict[str, str]]:
    return _distinct(
        [
            {"card": row["card"], "objection": row["objection"]}
            for rows in outputs.values()
            for row in rows
        ]
    )


def _options(
    outputs: dict[str, list[dict[str, Any]]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """One entry per card and option: one proposer's notes, picked by their text alone, with
    the evidence references of all proposers. The second list is the notes left out."""
    same: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for rows in outputs.values():
        for row in rows:
            same.setdefault((row["card"], row["option"]["id"]), []).append(row)
    shown, unshown = [], []
    for rows in same.values():
        first, *rest = _distinct(_pick_keys(rows, ("card", "option", *NOTES)))
        refs = sorted({ref for row in rows for ref in row.get("evidence_refs", [])})
        shown.append({**first, "evidence_refs": refs})
        unshown += rest
    return _shuffled(shown), _shuffled(unshown)


def _keep_unshown(out: Path, rows: list[dict[str, Any]]) -> None:
    """The notes the judge is not shown stay in the run files, and the run record says so.
    A second batch adds its notes to the file and the record keeps its one line; the same input
    changes nothing."""
    if not rows:
        return
    path, record = out / UNSHOWN, out / RUN_RECORD
    refuse_symlinks(out, path, record)
    kept = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else []
    kept += [row for row in rows if row not in kept]
    contract.write_atomic(path, json.dumps(kept, indent=2) + "\n")
    lines = record.read_text(encoding="utf-8") if record.is_file() else ""
    if UNSHOWN_LINE not in lines.splitlines():
        with record.open("a", encoding="utf-8") as fh:  # others append here too
            fh.write(UNSHOWN_LINE + "\n")


def _within(rows_by_seat: dict[str, list[dict[str, Any]]], ids: set[str]) -> dict:
    """Each seat's rows for the questions of this brief only."""
    return {
        s: [r for r in rows if r["card"] in ids] for s, rows in rows_by_seat.items()
    }


def rebuttal_brief(
    slot: str,
    outputs: dict[str, list[dict[str, Any]]],
    questions: list[dict[str, Any]],
    evidence: list[dict[str, Any]],
) -> str:
    """The same material, the advocate's own option and the others' objections, unnamed."""
    role, head = _advocate_head(slot)
    mine = _within(outputs, {q["id"] for q in questions})
    others = _objections({s: rows for s, rows in mine.items() if s != slot})
    own = _pick_keys(mine[slot], ("card", "option"))
    return "\n\n".join(
        [
            head,
            brief_section(role, "Rebuttal"),
            *_material(questions, evidence),
            _block("Your option", own),
            _block("Objections", others),
        ]
    )


def validate_rebuttal(text: str, cards: list[str]) -> list[dict[str, Any]]:
    by_card = rows_by_card(text, cards, "rebuttal")
    for card, row in by_card.items():
        require_text(row, ("answer",), f"rebuttal for {card}")
        if len(row["answer"].split()) > REBUTTAL_WORDS:
            raise DebateError(
                f"E-BAD-REPLY: rebuttal for {card}: over {REBUTTAL_WORDS} words"
            )
    return [by_card[c] for c in cards]


def judge_brief(
    questions: list[dict[str, Any]],
    evidence: list[dict[str, Any]],
    outputs: dict[str, list[dict[str, Any]]],
    rebuttals: dict[str, list[dict[str, Any]]],
    out: Path,
) -> str:
    """The criteria first, then the material, the sealed options and the nameless objections.
    Notes the brief leaves out are saved in the run folder `out`."""
    role = ref_text("roles/judge.md")
    head = role.split("\n## Sensitivity", 1)[0]
    ids = {q["id"] for q in questions}
    outputs, rebuttals = _within(outputs, ids), _within(rebuttals, ids)
    answers = _distinct(
        [
            row
            for rows in rebuttals.values()
            for row in _pick_keys(rows, ("card", "answer"))
        ]
    )
    asked = _pick_keys(questions, QUESTION_KEYS)
    options, unshown = _options(outputs)
    _keep_unshown(out, unshown)
    return "\n\n".join(
        [
            head,
            _block("Questions", asked),
            _block("Evidence", evidence),
            _block("Proposed options", options),
            _block("Objections", _objections(outputs)),
            _block("Rebuttals", answers),
        ]
    )


def _check_options(
    row: dict[str, Any], proposed: dict[str, dict[str, Any]], what: str
) -> set[str]:
    options = row.get("options")
    if not (isinstance(options, list) and all(isinstance(o, dict) for o in options)):
        raise DebateError(f"E-BAD-REPLY: {what}: no options")
    for option in options:
        require_text(option, ("id", "name"), what)
    ids = [o["id"] for o in options]
    if len(ids) != len(set(ids)):
        raise DebateError(f"E-COMBINE: {what}: two options share an id")
    lost = sorted(set(proposed) - set(ids))
    if lost:
        raise DebateError(f"E-BAD-REPLY: {what}: proposed options are missing: {lost}")
    for option in options:
        was = proposed.get(option["id"])
        if was and any(
            str(option.get(k) or "").strip() != was[k].strip()
            for k in ("name", "description")
        ):  # a combination written over a proposed option is not a new one
            raise DebateError(f"E-COMBINE: {what}: {option['id']} was rewritten")
        parts = option.get("combines") or []
        if not (isinstance(parts, list) and all(isinstance(p, str) for p in parts)):
            raise DebateError(f"E-BAD-REPLY: {what}: `combines` is a list of ids")
        if not parts:
            continue
        # a combination is a new entry: its own id, two or more other options as parts
        if (
            option["id"] in proposed
            or len(set(parts)) < 2
            or option["id"] in parts
            or not set(parts) <= set(ids)
        ):
            raise DebateError(f"E-COMBINE: {what}: {option['id']} is not a new option")
    return set(ids)


def _check_reason(row: dict[str, Any], ids: set[str], what: str) -> None:
    """For each option the pick beats, the one fixed criterion that decides it. The reason has
    no place for anything else, so it can never be a number of advocates."""
    reason = row.get("reason")
    if not (
        isinstance(reason, list)
        and all(
            isinstance(r, dict)
            and set(r) == {"over", "criterion"}
            and isinstance(r["over"], str)
            and r["criterion"] in CRITERIA
            for r in reason
        )
        and sorted(r["over"] for r in reason) == sorted(ids - {row["pick"]})
    ):
        raise DebateError(
            f"E-REASON: {what}: `reason` names, for each other option, one of {CRITERIA}"
        )


def validate_judge(
    text: str, cards: list[str], outputs: dict[str, list[dict[str, Any]]]
) -> list[dict[str, Any]]:
    by_card = rows_by_card(text, cards, "judge result")
    for card, row in by_card.items():
        what = f"judge result for {card}"
        proposed = {
            r["option"]["id"]: r["option"]
            for rows in outputs.values()
            for r in rows
            if r["card"] == card
        }
        ids = _check_options(row, proposed, what)
        comparison = row.get("comparison")
        if not (
            isinstance(comparison, list)
            and all(
                isinstance(c, dict) and isinstance(c.get("option"), str)
                for c in comparison
            )
            and len(comparison) == len(ids)
            and {c.get("option") for c in comparison} == ids
        ):
            raise DebateError(f"E-BAD-REPLY: {what}: compare every option once")
        for entry in comparison:
            require_text(entry, CRITERIA, what)
        require_text(row, ("pick",), what)
        if row["pick"] not in ids:
            raise DebateError(f"E-COMBINE: {what}: the pick is not one of its options")
        _check_reason(row, ids, what)
    return [by_card[c] for c in cards]


# ----------------------------------------------------------------------- the command

FOLDER = "debate"  # in the run folder: one brief and one reply file per call
ROUNDS = ("advocates", "rebuttal", "judge")
INPUTS = ("request.json", "classification.json", "evidence.json")
RESOLUTION = "panel-resolution.json"


def debate_input(run_dir: Path, name: str) -> Any:
    path = run_dir / name
    refuse_symlinks(run_dir, path)
    return lg.read_json(path)


def open_questions(run_dir: Path) -> list[dict[str, Any]]:
    """The request's decisions that `classification.json` leaves `OPEN`, in request order."""
    request, classes = (debate_input(run_dir, name) for name in INPUTS[:2])
    problems = contract.validate_request(request)
    if problems:
        raise lg.BadInput("the request is not valid: " + "; ".join(problems))
    items = classes.get("items") if isinstance(classes, dict) else None
    if not (isinstance(items, list) and all(isinstance(i, dict) for i in items)):
        raise lg.BadInput(f"{INPUTS[1]} has no `items` list of objects")
    # A class that is missing or mistyped, or a decision with no item, is bad input: read as
    # "not open" it would drop the question, and the round would report no call as a success.
    wrong = [i.get("id") for i in items if i.get("class") not in contract.CLASSES]
    if wrong:
        raise lg.BadInput(
            f"{INPUTS[1]}: no class, or a class that is none of "
            f"{', '.join(contract.CLASSES)}, for {wrong}"
        )
    still = {i.get("id") for i in items if i.get("class") == "OPEN"}
    known = {d["id"] for d in request["decisions"]}
    named = {i.get("id") for i in items}
    for item in items:
        aliases = item.get("aliases")
        named |= (
            {a for a in aliases if isinstance(a, str)}
            if isinstance(aliases, list)
            else set()
        )
    if not {i.get("id") for i in items} <= known:
        raise lg.BadInput(f"{INPUTS[1]} names an id the request does not have")
    if known - named:
        raise lg.BadInput(
            f"{INPUTS[1]} has no item and no alias for {sorted(known - named)}"
        )
    return [d for d in request["decisions"] if d["id"] in still]


def evidence_lines(run_dir: Path) -> list[dict[str, Any]]:
    data = debate_input(run_dir, INPUTS[2])
    entries = data.get("entries") if isinstance(data, dict) else None
    if not (isinstance(entries, list) and all(isinstance(e, dict) for e in entries)):
        raise lg.BadInput(f"{INPUTS[2]} has no `entries` list of objects")
    return entries


def _calls(
    run_dir: Path, round_: str, groups: list[list[dict[str, Any]]]
) -> list[dict[str, Any]]:
    """Every call of a round: its seat and the brief and reply files of one batch."""
    try:
        seat = seats(debate_input(run_dir, RESOLUTION))
    except (DebateError, KeyError, TypeError) as exc:
        raise lg.BadInput(f"{RESOLUTION}: {exc}") from None
    folder = run_dir / FOLDER
    refuse_symlinks(folder)
    calls = []
    for number, group in enumerate(groups, 1):
        for slot in ("judge",) if round_ == "judge" else tuple(STANCES):
            stem = folder / f"{round_}-{slot}-{number}"
            calls.append(
                {
                    "slot": slot,
                    "agent": seat[slot]["agent"],
                    "requested_model": seat[slot]["model"],
                    "brief_path": str(stem.with_suffix(".md")),
                    "reply_path": str(stem.with_suffix(".json")),
                    "cards": [q["id"] for q in group],
                }
            )
    return calls


def _replies(
    run_dir: Path, round_: str, groups: list[list[dict[str, Any]]], earlier: dict
) -> dict[str, list[dict[str, Any]]]:
    """`{slot: checked rows}` of a round. A reply file that is missing or is not text is bad
    input; a reply the round's validator refuses is a `DebateError` that ends with the file."""
    rows: dict[str, list[dict[str, Any]]] = {}
    for call in _calls(run_dir, round_, groups):
        path = Path(call["reply_path"])
        refuse_symlinks(path)
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            raise lg.BadInput(f"cannot read {path}: {exc}") from None
        try:
            if round_ == "advocates":
                checked = validate_advocate(text, call["cards"])
            elif round_ == "rebuttal":
                checked = validate_rebuttal(text, call["cards"])
            else:
                checked = validate_judge(text, call["cards"], earlier)
        except DebateError as exc:
            raise DebateError(f"{exc} (reply file {path})") from None
        rows.setdefault(call["slot"], []).extend(checked)
    return rows


def run_round(run_dir: Path, action: str, round_: str) -> dict[str, Any]:
    """`brief` writes the round's brief files and lists its calls; `check` validates its
    replies. Both validate the replies of every earlier round again, so no checked copy is
    kept. Reply fields keep the names `claims.PROSE_FIELDS` lists for a card."""
    questions = open_questions(run_dir)
    if not questions:
        return {"calls": []} if action == "brief" else {"round": round_, "checked": 0}
    evidence, groups = evidence_lines(run_dir), batches(questions)
    outputs: dict[str, list[dict[str, Any]]] = {}
    rebuttals: dict[str, list[dict[str, Any]]] = {}
    if round_ != "advocates" or action == "check":
        outputs = _replies(run_dir, "advocates", groups, {})
    if round_ == "judge" or (round_ == "rebuttal" and action == "check"):
        rebuttals = _replies(run_dir, "rebuttal", groups, {})
    if action == "check":
        if round_ == "judge":
            _replies(run_dir, "judge", groups, outputs)
        return {"round": round_, "checked": len(_calls(run_dir, round_, groups))}
    calls = _calls(run_dir, round_, groups)
    (run_dir / FOLDER).mkdir(exist_ok=True)
    for call in calls:
        group = [q for q in questions if q["id"] in call["cards"]]
        if round_ == "advocates":
            brief = advocate_brief(call["slot"], group, evidence)
        elif round_ == "rebuttal":
            brief = rebuttal_brief(call["slot"], outputs, group, evidence)
        else:
            brief = judge_brief(group, evidence, outputs, rebuttals, run_dir)
        refuse_symlinks(Path(call["brief_path"]), Path(call["reply_path"]))
        contract.write_atomic(Path(call["brief_path"]), brief + "\n")
    return {"calls": [{k: v for k, v in c.items() if k != "cards"} for c in calls]}


def debate_main(args: list[str]) -> None:
    """`debate brief|check --dir <run folder> --round advocates|rebuttal|judge`.

    Reads `request.json`, `classification.json`, `evidence.json` and `panel-resolution.json` of
    the run folder and writes its briefs in the `debate/` folder; `brief --round judge` also
    keeps the notes the judge is not shown in the run folder (`_keep_unshown`). It reserves no
    model call. Exit 0; 1 when a reply is refused, with its named error and the reply file; 2
    for bad input, a missing file, a file that cannot be read as text or JSON, or a symbolic
    link among the files."""
    parser = argparse.ArgumentParser(
        prog="superclaude review decide debate", allow_abbrev=False
    )
    parser.add_argument("action", choices=("brief", "check"))
    parser.add_argument("--dir", type=Path, required=True, help="the run folder")
    parser.add_argument("--round", required=True, choices=ROUNDS)
    ns = parser.parse_args(args)
    finish_command(ns.dir, lambda: run_round(ns.dir, ns.action, ns.round))


def judged(run_dir: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """The open questions and the judge's row for each, every round checked again."""
    questions = open_questions(run_dir)
    if not questions:
        return [], []
    groups = batches(questions)
    outputs = _replies(run_dir, "advocates", groups, {})
    _replies(run_dir, "rebuttal", groups, {})
    return questions, _replies(run_dir, "judge", groups, outputs)["judge"]


def finish_command(run_dir: Path, work: Callable[[], dict[str, Any]]) -> None:
    """Print what `work` returns and exit 0; exit 1 for a refused reply, 2 for bad input."""
    try:
        if not run_dir.is_dir():
            raise lg.BadInput(f"no run folder {run_dir}")
        print(json.dumps(work()))
    except DebateError as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)
    # ValueError: a run file that is not text or not JSON (a `DebateError` is caught above)
    except (lg.BadInput, Refused, OSError, KeyError, TypeError, ValueError) as exc:
        print(f"bad input: {exc}", file=sys.stderr)
        sys.exit(2)
    sys.exit(0)
