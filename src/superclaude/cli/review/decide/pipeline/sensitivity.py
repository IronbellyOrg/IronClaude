"""The sensitivity stage of the full pipeline (spec section 8): what would change each pick.

The `judge` seat runs it on the draft cards. A card here is
`{"card", "options": [ids], "pick", "premises": [{"id", "text", "label"}],
"uncertain_dependencies": [{"id", "text"}]}`. A premise the owner said is not varied unless the
owner asks; every other premise and every uncertain dependency is.
"""

from __future__ import annotations

import json
from typing import Any

from superclaude.cli.review.decide.pipeline import debate
from superclaude.cli.review.decide.pipeline import legend as lg
from superclaude.cli.review.decide.pipeline.quick import _ref_text

ROW_TEXT = ("change", "alternate_winner", "trigger", "resolver")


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
    role = _ref_text("roles/judge.md")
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
    task = debate._section(role, "Sensitivity")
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
