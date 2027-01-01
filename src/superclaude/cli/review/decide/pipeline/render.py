"""`review decide render`: the chat view of each card and the pack (spec section 2).

The JSON cards are the only authored source; nobody edits what is rendered. `views/<id>.md` is the
one-decision-at-a-time chat view of a card, `reader/<id>.md` the blind reader's input, and
`pack.md` holds the index and every card, BLOCKED cards first. Ids are replaced by the names and
words they stand for, and every page is built from `cards.cleaned`.

Exit 0: written. Exit 1: a card holds a code its glossary does not explain. Exit 2: bad input.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.pipeline import cards, claims
from superclaude.cli.review.decide.pipeline import legend as lg
from superclaude.cli.review.decide.pipeline.quick import Refused

VIEWS, READER = "views", "reader"
NO_OPTION = "an option the card does not list"
NO_OWNER_PREMISE = "No premise on this card is an owner answer, ruling or direction."
NO_PREMISE = "an assumption the card does not list"
NOT_APPROVAL = (
    "A recommendation is a proposal. No recommendation here is an owner decision."
)


def _items(value: Any) -> list[Any]:
    """A list field as a list; a justified "none" may stand as a text."""
    if isinstance(value, list):
        return value
    return [value] if value not in (None, "") else []


def _bullets(title: str, rows: list[Any]) -> list[str]:
    return [f"{title}:", *(f"- {row}" for row in rows), ""] if rows else []


def view(
    card: dict[str, Any],
    held: dict[str, Any] | None = None,
    entries: dict[str, dict[str, Any]] | None = None,
) -> str:
    """One card as a person reads it. Also the bytes the blind reader gets."""
    held, entries = held or {}, entries or {}
    quoted = cards.quotations(card, entries)
    card = cards.cleaned(card, entries)
    options = cards.card_rows(card, "options")
    names = {o.get("id"): o.get("name") for o in options}
    premises = cards.card_rows(card, "premises")
    words = {p.get("id"): p.get("text") for p in premises}
    get = card.get
    out = [f"# {get('title')}", "", f"Question: {get('question')}"]
    out += [
        f"Status: {get('class')}. Card {get('id')}, revision {get('revision')}.",
        "",
    ]
    out += [
        f"The choice: {get('choice')}",
        f"Why now: {get('why_now')}",
        f"Affected: {get('affected')}",
        f"Cost of waiting: {get('cost_of_waiting')}",
        "",
    ]
    said = []
    for i, p in enumerate(cards.as_rows(card, "premises")):
        if not isinstance(p, dict):
            continue
        line = f"{p.get('label')}: {p.get('text')}"
        if i in quoted:
            line += f' Quoted from the evidence: "{quoted[i]}"'
        said.append(line)
    out += _bullets("Premises", said)
    if not quoted:
        out += [NO_OWNER_PREMISE, ""]
    out += _bullets("Constraints", _items(get("constraints")))
    out += _bullets(
        "Agent defaults (the owner can lift these)", _items(get("defaults"))
    )
    out += _bullets("Depends on", _items(get("dependencies")))
    out += _bullets("Unresolved conflicts", _items(get("conflicts")))

    out += ["## Options", ""]
    for option in options:
        out += [f"### {option.get('name')}", f"{option.get('description')}"]
        out += [
            f"- {label}: {option.get(key)}"
            for label, key in (
                ("Benefit", "benefit"),
                ("Cost", "cost"),
                ("Reversibility", "reversibility"),
                ("Feasibility", "feasibility"),
            )
        ]
        out.append("")
    if not options:
        out += [*map(str, _items(get("options"))), ""]

    out += ["## Recommendation (a proposal, not an owner decision)", ""]
    pick = get("pick")
    if isinstance(pick, dict):
        out.append(f"Recommended: {names.get(pick.get('option_id'), NO_OPTION)}")
        out += [
            f"- Over {names.get(r.get('over'), NO_OPTION)}: {r.get('why')}"
            for r in cards.card_rows(pick, "beats_each_rival")
        ]
        out += [
            f"Confidence: {pick.get('confidence_level')}. {pick.get('confidence_basis')}",
            f"Uncertainty: {pick.get('uncertainty')}",
            "",
        ]
    else:
        out += [f"{pick}", ""]

    out += ["## What was checked", ""]
    out += [f"Claims checked: {get('claims_checked')} of {get('claims_total')}.", ""]
    unknown = _items(get("unknowns")) + [
        f"UNVERIFIED ({cards.safe(row['field'].replace('.', ' ').replace('_', ' '))}): "
        f"{cards.safe(row['value'], row['field'])}"
        for row in held.get("unmarked") or []
    ]
    out += _bullets("Unknowns", unknown)
    out += _bullets("Searched", _items(get("searched_sources")))
    out += _bullets("Effects on other work", _items(get("effects")))

    flips = []
    for flip in _items(get("flips")):
        if not isinstance(flip, dict):
            flips.append(flip)
            continue
        named = "; ".join(
            str(words.get(p, NO_PREMISE)) for p in _items(flip.get("premises"))
        )
        winner = flip.get("alternate_winner")
        flips.append(
            f"{flip.get('change')} (premise: {named}) Then {names.get(winner, NO_OPTION)} "
            f"wins on {str(flip.get('reason')).replace('_', ' ')}. Watch for: "
            f"{flip.get('trigger')} Can settle it: {flip.get('resolver')}"
        )
    out += _bullets("What would change the recommendation", flips)

    out += ["## Your answer", "", f"{get('answer_question')}"]
    out += [f"- {line}" for line in _items(get("answer_lines"))]
    out += [
        f"If you wait: {get('wait_consequence')}",
        f"If unanswered: {get('default_if_unanswered')}",
        f"Your answer authorizes: {get('authorizes')}",
        "",
    ]
    glossary = [
        f"{row.get('term')}: {row.get('meaning')}" if isinstance(row, dict) else row
        for row in _items(get("glossary"))
    ]
    out += _bullets("Glossary", glossary)
    out += [f"Source: {get('source_location')}", NOT_APPROVAL]
    return "\n".join(out) + "\n"


def _cell(value: Any) -> str:
    return " ".join(str(value).split()).replace("|", "\\|")


def _write(path: Path, text: str) -> None:
    claims.refuse_symlinks(path.parent, path)
    path.parent.mkdir(exist_ok=True)
    path.write_text(text, encoding="utf-8")


def render(run_dir: Path) -> Path:
    """Writes the views and `pack.md`; raises on an unexplained code in a card that is not
    BLOCKED. A BLOCKED card is delivered with its codes named in its banner.

    `reader/<id>.md` is the card alone, the blind reader's input. `views/<id>.md` is what a person
    sees: a card that has not passed says so first, with its defects."""
    loaded, checks, entries = cards.load(run_dir)
    uncarded = cards.uncovered(run_dir, loaded)
    blocked = cards.stopped(uncarded, checks)
    missing = [d for d in uncarded if d not in blocked]
    states = {
        card["id"]: cards.card_state(checks.get(card["id"], {}), digest)
        for _, card, digest in loaded
    }
    codes = {card["id"]: cards.unexplained(card, entries) for _, card, _ in loaded}
    bad = [
        f"card {card_id}: glossary: {code} is not explained"
        for card_id, found in codes.items()
        if states[card_id] != "BLOCKED"
        for code in found
    ]
    if bad:
        raise claims.ClaimsError("\n".join(bad))
    ids = set(states)
    ordered = sorted(
        ((card, digest) for _, card, digest in loaded),
        key=lambda row: states[row[0]["id"]] != "BLOCKED",
    )
    delivered = {**states, **dict.fromkeys(blocked, "BLOCKED")}
    out = [
        f"# Decision pack: {cards.delivery(delivered, missing)}",
        "",
        NOT_APPROVAL,
        "",
    ]
    out += [f"Decision {cards.safe(d)} has no card." for d in missing]
    for d in blocked:
        why = "; ".join(cards.safe(x) for x in checks[d].get("defects") or [])
        out.append(f"**BLOCKED: decision {cards.safe(d)} has no card.** {why}")
    if ordered:
        out += ["| Card | Question | Status | State |", "|---|---|---|---|"]
        for card, _ in ordered:
            shown = cards.cleaned(card, entries)
            out.append(
                f"| {_cell(shown.get('id'))} | {_cell(shown.get('question'))} "
                f"| {_cell(shown.get('class'))} | {states[card['id']]} |"
            )
    elif not uncarded:
        out.append("No decisions were supplied.")
    for card, digest in ordered:
        card_id, held = card["id"], checks.get(card["id"], {})
        text = view(card, held, entries)
        if not cards.gate(card, ids, entries):
            _write(run_dir / READER / f"{card_id}.md", text)
        banner: list[str] = []
        if states[card_id] != "passed":
            word = "BLOCKED" if states[card_id] == "BLOCKED" else "NOT PASSED"
            banner = [f"**{word}: card {cards.safe(card_id)}.**"]
            if blocked_by := held.get("blocked_by"):
                banner.append(
                    f"It depends on the blocked card {cards.safe(blocked_by)}."
                )
            defects = held.get("defects") or []
            if defects and held.get("defects_sha256") != digest:
                banner.append("These were found in an earlier version of the card:")
            banner += [f"- {cards.safe(defect)}" for defect in defects]
            banner += [f"- not explained in the glossary: {c}" for c in codes[card_id]]
            banner.append("")
        shown_text = "\n".join([*banner, text])
        _write(run_dir / VIEWS / f"{card_id}.md", shown_text)
        out += ["", "---", "", shown_text]
    pack = run_dir / "pack.md"
    claims.refuse_symlinks(pack)
    pack.write_text("\n".join(out) + "\n", encoding="utf-8")
    return pack


def render_main(args: list[str]) -> None:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide render", allow_abbrev=False
    )
    parser.add_argument("--dir", type=Path, required=True, help="the run folder")
    ns = parser.parse_args(args)
    try:
        if not ns.dir.is_dir():
            raise lg.BadInput(f"no run folder {ns.dir}")
        print(render(ns.dir).resolve())
    except claims.ClaimsError as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)
    except (lg.BadInput, Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"bad input: {exc}", file=sys.stderr)
        sys.exit(2)
    sys.exit(0)
