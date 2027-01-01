"""The sensitivity stage of the full pipeline (spec section 8): what would change each pick.

The `judge` seat runs it on the draft cards. A card here is
`{"card", "options": [ids], "pick", "premises": [{"id", "text", "label"}],
"uncertain_dependencies": [{"id", "text"}]}`. A premise the owner said is not varied unless the
owner asks; every other premise and every uncertain dependency is. A card the command builds
also holds `option_details` (`[{"id", "name", "description"}]`) and the judge's `comparison`,
which the brief shows and the reply check does not read.

`review decide sensitivity brief|check --dir <run folder>` builds those cards from the run's
files (`draft_cards`), writes the judge's brief and checks its reply.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import debate, deps
from superclaude.cli.review.decide.pipeline import legend as lg
from superclaude.cli.review.decide.pipeline.quick import ref_text, refuse_symlinks

ROW_TEXT = ("change", "alternate_winner", "trigger", "resolver")
FOLDER = "sensitivity"  # in the run folder: the judge's brief and its reply
BRIEF, REPLY = "judge.md", "judge.json"


def to_vary(card: dict[str, Any], owner_asked: tuple[str, ...] = ()) -> list[str]:
    premises = [
        p["id"]
        for p in card.get("premises") or []
        if p.get("label") not in lg.OWNER_LABELS or p["id"] in owner_asked
    ]
    return premises + [d["id"] for d in card.get("uncertain_dependencies") or []]


def sensitivity_brief(
    cards: list[dict[str, Any]], owner_asked: tuple[str, ...] = ()
) -> str:
    role = ref_text("roles/judge.md")
    shown = []
    for card in cards:
        vary = set(to_vary(card, owner_asked))
        shown.append(
            {
                **card,
                "premises": [
                    {**p, "vary": p["id"] in vary} for p in card.get("premises") or []
                ],
            }
        )
    head = role.split("\n## Comparison", 1)[0]
    task = debate.brief_section(role, "Sensitivity")
    return f"{head}\n\n{task}\n\n```json\n{json.dumps(shown, indent=2)}\n```"


def validate_sensitivity(
    text: str, cards: list[dict[str, Any]], owner_asked: tuple[str, ...] = ()
) -> dict[str, list[dict[str, Any]]]:
    """`{card: flip rows}`; every variable premise and dependency is named in some row."""
    ids = [c["card"] for c in cards]
    by_card = debate.rows_by_card(text, ids, "sensitivity result")
    out: dict[str, list[dict[str, Any]]] = {}
    for card in cards:
        what = f"sensitivity result for {card['card']}"
        flips = by_card[card["card"]].get("flips")
        vary = set(to_vary(card, owner_asked))
        if not isinstance(flips, list) or (vary and not flips):
            raise debate.DebateError(f"E-BAD-REPLY: {what}: no flip rows")
        said = {p["id"] for p in card.get("premises") or []} - vary
        tested: set[str] = set()
        for flip in flips:
            if not isinstance(flip, dict):
                raise debate.DebateError(f"E-BAD-REPLY: {what}: a row is not an object")
            debate.require_text(flip, ROW_TEXT, what)
            if flip.get("reason") not in debate.CRITERIA:
                raise debate.DebateError(
                    f"E-REASON: {what}: `reason` is one of {debate.CRITERIA}"
                )
            named = flip.get("premises")
            if not (
                named
                and isinstance(named, list)
                and all(isinstance(p, str) for p in named)
            ):
                raise debate.DebateError(f"E-BAD-REPLY: {what}: a row names no premise")
            if set(named) & said:
                raise debate.DebateError(
                    f"E-OWNER-PREMISE: {what}: an owner premise was varied"
                )
            if not set(named) <= vary:
                raise debate.DebateError(
                    f"E-BAD-REPLY: {what}: unknown premise {named}"
                )
            if flip["alternate_winner"] not in card["options"]:
                raise debate.DebateError(
                    f"E-BAD-REPLY: {what}: the winner is not an option of the card"
                )
            tested.update(named)
        if vary - tested:
            raise debate.DebateError(
                f"E-UNTESTED: {what}: no row for " + ", ".join(sorted(vary - tested))
            )
        out[card["card"]] = flips
    return out


# ----------------------------------------------------------------------- the command


def draft_cards(run_dir: Path) -> list[dict[str, Any]]:
    """One card for each open question, from the run's files alone.

    Options, their names and descriptions, the comparison and the pick: the judge's checked
    reply. Premises: the evidence entries that name the
    question, each with its own label. Uncertain dependencies: the `edges.json` rows that lead
    from the question to another question that is still open."""
    questions, rows = debate.judged(run_dir)
    if not questions:
        return []
    entries = debate.evidence_lines(run_dir)
    edges = deps.read_edges(debate.debate_input(run_dir, deps.EDGES_FILE))
    still_open = {q["id"] for q in questions}
    cards = []
    for row in rows:
        card = row["card"]
        uncertain: dict[str, list[str]] = {}
        for edge in edges:
            if edge["card"] == card and edge["depends_on"] in still_open:
                uncertain.setdefault(edge["depends_on"], []).append(edge["premise"])
        premises = [
            {
                "id": str(e.get("id")),
                "text": str(e.get("quotation") or ""),
                "label": e.get("label"),
            }
            for e in entries
            if card in (e.get("questions") or [])
        ]
        # A row is varied, and a flip row names it, by its id: two rows that shared one would
        # share a mark, and an owner premise could then be varied.
        ids = [p["id"] for p in premises] + list(uncertain)
        twice = sorted({i for i in ids if ids.count(i) > 1})
        if twice:
            raise lg.BadInput(
                f"{card}: an id names two premises, or a premise and a question it "
                "depends on: " + ", ".join(twice)
            )
        cards.append(
            {
                "card": card,
                "options": [o["id"] for o in row["options"]],
                # what each id stands for and how the options compared: without these the
                # judge could not tell what an alternative does
                "option_details": [
                    {k: o.get(k) for k in ("id", "name", "description")}
                    for o in row["options"]
                ],
                "comparison": row["comparison"],
                "pick": row["pick"],
                "premises": premises,
                "uncertain_dependencies": [
                    {"id": target, "text": " ".join(said)}
                    for target, said in uncertain.items()
                ],
            }
        )
    return cards


def _run(run_dir: Path, action: str) -> dict[str, Any]:
    cards = draft_cards(run_dir)
    if not cards:
        return {"calls": []} if action == "brief" else {"checked": 0}
    folder = run_dir / FOLDER
    brief, reply = folder / BRIEF, folder / REPLY
    refuse_symlinks(folder, brief, reply)
    if action == "check":
        try:
            text = reply.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            raise lg.BadInput(f"cannot read {reply}: {exc}") from None
        try:
            flips = validate_sensitivity(text, cards)
        except debate.DebateError as exc:
            raise debate.DebateError(f"{exc} (reply file {reply})") from None
        return {"checked": len(flips)}
    try:
        seat = debate.seats(debate.debate_input(run_dir, debate.RESOLUTION))["judge"]
    except (debate.DebateError, KeyError, TypeError) as exc:
        raise lg.BadInput(f"{debate.RESOLUTION}: {exc}") from None
    folder.mkdir(exist_ok=True)
    contract.write_atomic(brief, sensitivity_brief(cards) + "\n")
    call = {
        "slot": "judge",
        "agent": seat["agent"],
        "requested_model": seat["model"],
        "brief_path": str(brief),
        "reply_path": str(reply),
    }
    return {"calls": [call]}


def sensitivity_main(args: list[str]) -> None:
    """`sensitivity brief|check --dir <run folder>`.

    Reads the files `debate` reads, the checked replies in `debate/` and `edges.json`, and works
    in the run folder's `sensitivity/` folder. It reserves no model call. Exit 0; 1 when a reply
    is refused, with its named error and the reply file; 2 for bad input, a missing file, a file
    that cannot be read as text or JSON, or a symbolic link among the files."""
    parser = argparse.ArgumentParser(
        prog="superclaude review decide sensitivity", allow_abbrev=False
    )
    parser.add_argument("action", choices=("brief", "check"))
    parser.add_argument("--dir", type=Path, required=True, help="the run folder")
    ns = parser.parse_args(args)
    debate.finish_command(ns.dir, lambda: _run(ns.dir, ns.action))
