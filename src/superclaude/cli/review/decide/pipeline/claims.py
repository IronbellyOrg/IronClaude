"""`review decide claims`: the claim check of the cards (spec section 7).

`extract` writes `claims.json` for every card that still needs a check: one claim for each
sentence of a text field, and one for each value of a field that is not prose or that holds a
double quote mark. Nothing is picked
out of a sentence, so nothing can be dropped or cut: the claims of a field joined together give
the field back.
`brief` prints the verifier brief: the role, the claim rows and the snapshot files.
`check` takes the verifier's reply and records the outcome of each card in `checks.json`.

A card with a contradicted claim goes back to the judge. It is checked again only after it
changed, at most `REPAIRS` times; after that it is BLOCKED, and so is every card that depends on
it. The verifier must run in a context that did no earlier stage, as the run record names them.

Exit 0: every checked card passed. Exit 1: the reply does not dispose of every claim, or the
verifier's context is not fresh. Exit 2: bad input. Exit 3: a card goes back to the judge.
Exit 20: a card is BLOCKED.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from superclaude.cli.engine.digest import sha256_file
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import debate, deps, evidence
from superclaude.cli.review.decide.pipeline import legend as lg
from superclaude.cli.review.decide.pipeline.fences import unfence
from superclaude.cli.review.decide.pipeline.quick import (
    Refused,
    ref_text,
    refuse_symlinks,
)

CARDS = "cards"
CLAIMS_FILE = "claims.json"
CHECKS_FILE = "checks.json"
REPAIRS = 2  # per card, plus one for each regeneration an owner answer asks for
STATUSES = ("supported", "contradicted", "unverified")
EXIT_REPAIR, EXIT_BLOCKED = 3, 20
MARK = "UNVERIFIED: "

# card fields that hold an id or a count of the script, and so no text to check
NO_CLAIM = frozenset(
    "schema id revision digest option_id aliases premise_ids evidence_refs defender "
    "claims_total claims_checked".split()
)
NOT_PROSE = ("class", "confidence_level", "label")  # one claim for the whole value
# The only fields an unverified claim rewrites, list positions left out: the card table of spec
# section 2 and what debate.py and sensitivity.py write. A field not named here keeps its value,
# so a forgotten one can never break a card.
PROSE_FIELDS = frozenset(
    "title question choice why_now affected cost_of_waiting conflicts glossary.meaning dependencies "
    "constraints defaults options.name options.description options.benefit options.cost "
    "options.reversibility options.feasibility pick.beats_each_rival.why pick.confidence_basis "
    "pick.uncertainty unknowns effects flips.change flips.trigger flips.resolver "
    "answer_question answer_lines wait_consequence default_if_unanswered authorizes "
    "premises.text uncertain_dependencies.text comparison.cost comparison.reversibility "
    "comparison.evidence comparison.owner_fit".split()
)
LABEL_FIELDS = ("authority_labels", "premises.label")  # these become `Unverified`
ID_FIELDS = (  # ids and the script's own words: no claim
    "flips.alternate_winner",
    "flips.premises",
    "pick.beats_each_rival.over",
    "options.kind",
)
# a field with a double quote mark stays whole: no quotation can be cut, without matching marks
QUOTE_MARK = re.compile(r"[\"\u201c\u201d]")


class ClaimsError(ValueError):
    """The message starts with a named error, such as `E-CLAIMS-COVERAGE`."""


def field_name(where: tuple | list) -> str:
    """The keys that lead to a text, without the list positions."""
    return ".".join(key for key in where if isinstance(key, str))


def name(where: tuple | list) -> str:
    """A field with its list positions, as in `flips[0].change`."""
    out = ""
    for key in where:
        out += f"[{key}]" if isinstance(key, int) else f".{key}" if out else str(key)
    return out


def text_fields(value: Any, where: tuple = ()) -> Iterator[tuple[tuple, str]]:
    """Every text of a card with the keys that lead to it."""
    if isinstance(value, str):
        yield where, value
    elif isinstance(value, (dict, list)):
        items = value.items() if isinstance(value, dict) else enumerate(value)
        for key, item in items:
            if key not in NO_CLAIM and field_name((*where, key)) not in ID_FIELDS:
                yield from text_fields(item, (*where, key))


def split_sentences(value: str) -> list[str]:
    """The sentences of a text, each with the space after it, so that joined they are the text."""
    parts = re.split(r"((?<=[.?!])\s+)", value)
    pieces = ("".join(parts[i : i + 2]) for i in range(0, len(parts), 2))
    return [one for one in pieces if one]


def _premise(
    card: dict[str, Any], where: tuple, words: dict[str, str]
) -> dict[str, str]:
    """The premise an authority label belongs to: `authority_labels[i]` labels
    `premise_ids[i]`, whose words are in the card's `premises` or in that evidence entry."""
    listed = {
        p.get("id"): p.get("text")
        for p in card.get("premises") or []
        if isinstance(p, dict)
    }
    try:
        premise = card["premise_ids"][where[1]]
        said = listed.get(premise) or words[premise]
    except (KeyError, IndexError, TypeError):
        raise lg.BadInput(
            f"{card['id']}: authority label {where[1:]} has no premise with words"
        ) from None
    return {"id": premise, "words": said}


def extract_card(
    card: dict[str, Any], words: dict[str, str] | None = None
) -> list[dict[str, Any]]:
    """One claim for each sentence of a text field, and one for each value of a field that is
    not prose (a list entry, a label) or that holds a double quote mark. `words` holds the
    evidence quotations by id."""
    rows: list[dict[str, Any]] = []
    for where, value in text_fields(card):
        label = where[0] == "authority_labels"
        whole = (
            label
            or isinstance(where[-1], int)
            or where[-1] in NOT_PROSE
            or QUOTE_MARK.search(value)
        )
        texts = [value] if whole and value else split_sentences(value)
        for text in texts:
            row = {
                "id": f"{card['id']}-{len(rows) + 1}",
                "card": card["id"],
                "kind": "label" if label else "value" if whole else "sentence",
                "text": text,
                "where": list(where),
                "field": ".".join(str(key) for key in where),
            }
            if len(texts) > 1:
                row["context"] = value
            if label:
                row["premise"] = _premise(card, where, words or {})
            rows.append(row)
    return rows


def card_files(run_dir: Path) -> Iterator[tuple[Path, dict[str, Any], str]]:
    for path in sorted((run_dir / CARDS).glob("*.json")):
        refuse_symlinks(run_dir / CARDS, path)
        card = lg.read_json(path)
        if not (isinstance(card, dict) and card.get("id") == path.stem):
            raise lg.BadInput(
                f"{path}: a card is an object whose `id` is its file name"
            )
        yield path, card, sha256_file(path)


def load_run_file(run_dir: Path, name: str, key: str, empty: Any = None) -> Any:
    path = run_dir / name
    refuse_symlinks(path)
    if empty is not None and not path.exists():
        return empty
    data = lg.read_json(path)
    if not (isinstance(data, dict) and isinstance(data.get(key), (dict, list))):
        raise lg.BadInput(f"{name} has no `{key}`")
    return data[key]


def write_run_file(path: Path, data: Any) -> None:
    refuse_symlinks(path)
    contract.write_atomic(path, json.dumps(data, indent=2) + "\n")


def extract(run_dir: Path) -> dict[str, int]:
    """Writes the claim rows of the cards to check. A BLOCKED card, and a card that did not
    change since it passed or was sent back, is left as it is."""
    checks = load_run_file(run_dir, CHECKS_FILE, "cards", {})
    claims: list[dict[str, Any]] = []
    counts: dict[str, int] = {}
    entries = load_run_file(run_dir, evidence.EVIDENCE_FILE, "entries", [])
    words = {e["id"]: e["quotation"] for e in entries}
    for _, card, digest in card_files(run_dir):
        old = checks.get(card["id"], {})
        same = old.get("state") in ("passed", "repair") and old.get("sha256") == digest
        if same or old.get("state") == "blocked":
            continue
        rows = extract_card(card, words)
        claims += rows
        counts[card["id"]] = len(rows)
        checks[card["id"]] = {
            "repairs": 0,
            **old,
            "state": "pending",
            "sha256": digest,
            "extracted": len(rows),
        }
    write_run_file(run_dir / CLAIMS_FILE, {"claims": claims})
    write_run_file(run_dir / CHECKS_FILE, {"cards": checks})
    return counts


def verifier_brief(run_dir: Path) -> str:
    """The role, the claim rows and the snapshot files. No card file, option id or private
    reasoning goes along; the text of a card is in the claim rows."""
    keys = ("id", "card", "kind", "text", "field", "context", "premise")
    claims = [
        {k: c[k] for k in keys if k in c}
        for c in load_run_file(run_dir, CLAIMS_FILE, "claims")
    ]
    snapshots = [
        {
            "id": e["id"],
            "snapshot": str(run_dir / e["snapshot"]),
            "source": e["source"],
        }
        for e in load_run_file(run_dir, evidence.EVIDENCE_FILE, "entries")
    ]
    return "\n\n".join(
        [
            ref_text("roles/verifier.md"),
            f"## Claims\n\n```json\n{json.dumps(claims, indent=2)}\n```",
            f"## Snapshots\n\n```json\n{json.dumps(snapshots, indent=2)}\n```",
        ]
    )


def require_fresh_context(run_dir: Path, context: str) -> None:
    """The run record holds one line per stage context: `{"stage", "context"}`."""
    path = run_dir / debate.RUN_RECORD
    refuse_symlinks(path)
    ran: dict[str, str] = {}
    try:
        for line in path.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            if row.get("stage") != "verify" and row.get("context"):
                ran[str(row["context"])] = row["stage"]
    except (OSError, ValueError, AttributeError) as exc:
        raise ClaimsError(f"E-CONTEXT: the run record cannot be read: {exc}") from None
    if not ran:
        raise ClaimsError(
            "E-CONTEXT: the run record names no context of an earlier stage"
        )
    if not context or context in ran:
        raise ClaimsError(
            f"E-CONTEXT: the verifier needs a context of its own; {context!r} ran "
            f"{ran.get(context, 'nothing that can be named')}"
        )


def _from_items(items: Any) -> str | None:
    """The status a row's checked items give it; None when there is no proper list of them."""
    if not (
        isinstance(items, list)
        and items
        and all(
            isinstance(i, dict)
            and isinstance(i.get("item"), str)
            and i["item"]
            and i.get("status") in STATUSES
            for i in items
        )
    ):
        return None
    found = {i["status"] for i in items}
    return next(s for s in ("contradicted", "unverified", "supported") if s in found)


def _reply_rows(text: str) -> list[dict[str, Any]]:
    body = unfence(text)
    try:
        rows = json.loads(body)["claims"]
        if not all(isinstance(r, dict) and isinstance(r.get("id"), str) for r in rows):
            raise ValueError("a row without a claim id")
    except (ValueError, KeyError, TypeError, RecursionError) as exc:
        raise ClaimsError(f"E-CLAIMS-REPLY: {exc}") from None
    for row in rows:
        needed = ["source", "method", "revision", "effect"]
        if row.get("status") != "supported":
            needed.append("correction")
        empty = [k for k in needed if not (isinstance(row.get(k), str) and row[k])]
        if row.get("status") not in STATUSES or empty:
            raise ClaimsError(
                f"E-CLAIMS-REPLY: {row['id']}: a status of {STATUSES} and text for "
                + ", ".join(needed)
            )
        # a sentence with several facts is not passed on one of them
        if _from_items(row.get("checked")) != row["status"]:
            raise ClaimsError(
                f"E-CLAIMS-REPLY: {row['id']}: `checked` lists each item of the claim with "
                "its status; one contradicted makes the row contradicted, else one "
                "unverified makes it unverified"
            )
    return rows


def _by_card(
    claims: list[dict[str, Any]], rows: list[dict[str, Any]], pending: set[str]
) -> dict[str, list[dict[str, Any]]]:
    """Every claim of a pending card has exactly one row. A row the verifier adds names the
    claim whose sentence holds it, and takes its card and field from that claim."""
    asked = {c["id"]: c for c in claims if c["card"] in pending}
    ids = [r["id"] for r in rows]
    if len(ids) != len(set(ids)):
        raise ClaimsError("E-CLAIMS-REPLY: a claim has two rows")
    missing = sorted(set(asked) - set(ids))
    if missing:
        raise ClaimsError("E-CLAIMS-COVERAGE: no disposition for " + ", ".join(missing))
    out: dict[str, list[dict[str, Any]]] = {card: [] for card in pending}
    for row in rows:
        claim = asked.get(row["id"])
        added = claim is None
        if added:
            of = row.get("of")
            claim = asked.get(of) if isinstance(of, str) else None
            own = row["id"].startswith("added-") and claim is not None
            if not (own and isinstance(row.get("text"), str) and row["text"]):
                raise ClaimsError(f"E-CLAIMS-REPLY: unknown claim {row['id']}")
        said = row["text"] if added else claim["text"]
        kept = {"id": row["id"], "status": row["status"], "added": added}
        kept["text"] = said.strip()
        kept["unsettled"] = [
            i["item"] for i in row["checked"] if i["status"] == "unverified"
        ]
        out[claim["card"]].append({**kept, "where": claim["where"]})
    return out


def _contradicted(card: str, claims: list[dict[str, Any]], row: dict[str, Any]) -> str:
    """A contradicted claim as a fixed sentence: the field and the position, never the words."""
    said = f"card {card}: {name(row['where'])}"
    if row["added"]:
        return f"{said}: a fact the checker found here is contradicted by the evidence"
    same = [c["id"] for c in claims if c["card"] == card and c["where"] == row["where"]]
    return (
        f"{said}: sentence {same.index(row['id']) + 1} is contradicted by the evidence"
    )


def send_back(held: dict[str, Any]) -> None:
    """One more repair for this card, or BLOCKED once its repairs are used up."""
    repairs = held.get("repairs", 0)
    if repairs < REPAIRS + held.get("owner_regenerations", 0):
        held.update(state="repair", repairs=repairs + 1)
    else:
        held["state"] = "blocked"


def _mark(card: dict[str, Any], where: list[Any]) -> str | None:
    """Rewrite a prose field of an unverified claim as UNVERIFIED, once, and a label as the
    label `Unverified`. Every other field keeps its value, which is returned."""
    field = field_name(where)
    holder: Any = card
    for key in where[:-1]:
        holder = holder[key]
    if field not in PROSE_FIELDS and field not in LABEL_FIELDS:
        return holder[where[-1]]
    if field in LABEL_FIELDS:
        holder[where[-1]] = lg.UNVERIFIED
        _same_label(card, where)
    elif not holder[where[-1]].startswith(MARK):
        holder[where[-1]] = MARK + holder[where[-1]]
    return None


def _same_label(card: dict[str, Any], where: list[Any]) -> None:
    """A premise has two labels, in `authority_labels` and in its `premises` row: both fall."""
    ids = card.get("premise_ids") or []
    rows = [p for p in card.get("premises") or [] if isinstance(p, dict)]
    if where[0] == "authority_labels":
        for row in rows:
            if row.get("id") == ids[where[1]] and "label" in row:
                row["label"] = lg.UNVERIFIED
        return
    premise = card["premises"][where[1]].get("id")
    for i, _ in enumerate(card.get("authority_labels") or []):
        if i < len(ids) and ids[i] == premise:
            card["authority_labels"][i] = lg.UNVERIFIED


def block_dependents(run_dir: Path, checks: dict[str, Any]) -> None:
    path = run_dir / deps.EDGES_FILE
    edges = deps.read_edges(lg.read_json(path)) if path.exists() else []
    changed = True
    while changed:
        changed = False
        for edge in edges:
            blocker, card = edge["depends_on"], edge["card"]
            held = checks.get(card, {"repairs": 0})
            if checks.get(blocker, {}).get("state") == "blocked" and (
                held.get("state") != "blocked"
            ):
                checks[card] = {**held, "state": "blocked", "blocked_by": blocker}
                changed = True


def check(run_dir: Path, reply: str, context: str) -> dict[str, Any]:
    """Records the outcome of every pending card and returns `checks.json`."""
    require_fresh_context(run_dir, context)
    claims = load_run_file(run_dir, CLAIMS_FILE, "claims")
    checks = load_run_file(run_dir, CHECKS_FILE, "cards")
    pending = {card for card, held in checks.items() if held["state"] == "pending"}
    disposed = _by_card(claims, _reply_rows(reply), pending)
    loaded = [row for row in card_files(run_dir) if row[1]["id"] in pending]
    for path, card, digest in loaded:  # every card is checked before one is written
        if digest != checks[card["id"]]["sha256"]:
            raise lg.BadInput(f"{path} changed after its claims were extracted")
    for path, card, digest in loaded:
        held, rows = checks[card["id"]], disposed[card["id"]]
        wrong = [r["id"] for r in rows if r["status"] == "contradicted"]
        unsure = [r for r in rows if r["status"] == "unverified"]
        # an earlier check's defects are over
        held.pop("defects", None)
        held.pop("contradicted_text", None)
        if wrong:
            send_back(held)
            held["defects"] = [
                _contradicted(card["id"], claims, row)
                for row in rows
                if row["status"] == "contradicted"
            ]
            # the words may be anyone's: they are never rendered
            held["contradicted_text"] = [
                r["text"] for r in rows if r["status"] == "contradicted"
            ]
        else:
            held["state"] = "passed"
        unmarked = []  # unverified, and not rewritten: the rendered unknowns show them
        for row in unsure:
            value = _mark(card, row["where"])
            if value is not None:
                unmarked.append({"field": field_name(row["where"]), "value": value})
        card["claims_total"] = card["claims_checked"] = len(rows)
        write_run_file(path, card)
        if wrong:
            held["defects_sha256"] = sha256_file(path)
        held.update(
            added=sum(1 for r in rows if r.get("added")),
            contradicted=wrong,
            unverified=[r["id"] for r in unsure],
            unmarked=unmarked,
            # which part of each unverified claim failed
            unsettled={r["id"]: r["unsettled"] for r in unsure},
            sha256=sha256_file(path),
        )
    block_dependents(run_dir, checks)
    write_run_file(run_dir / CHECKS_FILE, {"cards": checks})
    return checks


def claims_main(args: list[str]) -> None:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide claims", allow_abbrev=False
    )
    sub = parser.add_subparsers(dest="action", required=True)
    for name in ("extract", "brief", "check"):
        one = sub.add_parser(name, allow_abbrev=False)
        one.add_argument("--dir", type=Path, required=True, help="the run folder")
    one.add_argument("--reply", type=Path, required=True, help="the verifier's reply")
    one.add_argument("--context", required=True, help="the verifier's context id")
    ns = parser.parse_args(args)
    try:
        if not ns.dir.is_dir():
            raise lg.BadInput(f"no run folder {ns.dir}")
        if ns.action == "extract":
            print(json.dumps({"cards": extract(ns.dir)}))
            sys.exit(0)
        if ns.action == "brief":
            print(verifier_brief(ns.dir))
            sys.exit(0)
        checks = check(ns.dir, ns.reply.read_text(encoding="utf-8"), ns.context)
    except ClaimsError as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)
    except (lg.BadInput, Refused, OSError, KeyError, TypeError) as exc:
        print(f"bad input: {exc}", file=sys.stderr)
        sys.exit(2)
    states = {card: held["state"] for card, held in checks.items()}
    print(json.dumps({"cards": states}))
    if "repair" in states.values():
        sys.exit(EXIT_REPAIR)
    sys.exit(EXIT_BLOCKED if "blocked" in states.values() else 0)
