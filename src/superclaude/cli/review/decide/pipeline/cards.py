"""`review decide pack`: the script gate of the cards and the delivery state (spec sections 1, 2).

The skill's `templates/card.json` is the `decide-card/1` schema: every key in it is required, and
its value names what may stand there. The gate then checks labels, coverage, the answer lines and
unexplained references. It never passes a card for its length. A pass is not owner approval.

A card is delivered when the claim check, this gate and the blind read all passed for the file as
it is now. Exit 0 READY, 20 PARTIAL (a card is BLOCKED), 21 EMPTY, 3 a card is not delivered yet,
1 a card fails this gate, 2 bad input.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import claims, debate, evidence
from superclaude.cli.review.decide.pipeline import legend as lg
from superclaude.cli.review.decide.pipeline.quick import Refused, ref_text

KINDS = ("do nothing", "ask the owner", "other")
MAX_WORDS = 700  # a longer open card needs `length_reason`; nothing is ever cut
NONE = re.compile(r"\A(?:UNVERIFIED: )?none: \S", re.I)  # a justified "none"
NONE_FIELDS = (
    "conflicts glossary dependencies constraints defaults unknowns searched_sources effects "
    "options.evidence_refs".split()
)
NOT_OPEN_NONE = ("options", "pick", "flips")  # a card that is not OPEN may say why not
CODE = re.compile(
    r"\b[A-Z]{1,4}-?\d+[a-z]?\b|#\d+|(?i:\b(?:issue|item|question) \d+\b)|(?i:\boption )[A-Z]\b"
)
LOCATED = re.compile(r"https?://\S+|(?<![\w.~-])/[\w./~-]+")
RELATIVE = re.compile(r"(?<![\w/.~:-])(?:[\w.-]+/)+[\w-]+\.[A-Za-z]\w*")
# Card text never names the owner and never uses a word of assent. No phrase is exempt, so no
# words around a phrase can change its meaning. The owner's words reach a page only as an
# evidence quotation the renderer copies.
# shortcut: a paraphrase with none of these words, or words inside a path or web address, pass
# the script; the grader rule in `refs/rubric.md` is the check for them.
WORDS = (
    "owner",
    "approv",
    "preapprov",
    "accepted",
    "agreed",
    "decided",
    "authorized",
    "authorised",
    "endors",
    "ratif",
    "sign off",
    "signs off",
    "signed off",
    "signoff",
    "go ahead",
    "green light",
    "green lit",
    "greenlight",
    "greenlit",
)
SPEAKS = re.compile(
    rf"\b(?:{'|'.join(WORDS)})"
    r"|\byou (?:ve |have |already )*(?:chose|chosen|picked|said|confirmed)\b"
)
# the only values that may hold such a word: complete values, compared for equality
FIXED = {
    "class": contract.CLASSES,
    "options.kind": KINDS,
    "flips.reason": debate.CRITERIA,
}
WHOLE = {
    "options.name": "ask the owner",
    "flips.resolver": "the owner",
    "affected": "the owner",
}
WORDING = "a word that card text may not use"
WORDING_HELP = (
    "Card text may not hold a word or phrase that begins with: "
    + ", ".join(WORDS)
    + " (any letter case; a hyphen counts as a space), nor say that you chose, picked, said or "
    "confirmed something. No sentence is exempt, in the question and premise rows too. Write "
    "`an answer` or `a decision` instead. Only as the complete value: `Ask the owner` for an "
    "option's name, `The owner` for `affected` and `flips.resolver`."
)
LABEL_MARKER = "<label>"
REMOVED = "[removed]"
ANSWER_LINE = re.compile(r"\A(?:UNVERIFIED: )?Answer ([^:]+): \S")
# shortcut: the script sees only the joining words; the blind read judges what a line means
JOINED = re.compile(
    r";|\band also\b|\bas well as\b|\band then\b|\bAnswer [^:]+:.*\bAnswer [^:]+:"
)
SEVERAL = re.compile(
    r"\baccept all\b|\ball (?:of them|the cards|cards|decisions)\b", re.I
)
# spec section 2: in the two fields that hold the confidence and the doubt, every percentage is
# called uncalibrated, whatever the sentence is about. The script reads no other field for this;
# the grader of `refs/rubric.md` does.
PERCENT = re.compile(r"%|\bper ?cent\b", re.I)
CONFIDENCE_FIELDS = ("pick.confidence_basis", "pick.uncertainty")
UNLABELLED = (
    "call it uncalibrated, or move the fact to the text of a premise that cites a saved source "
    "and does not carry one of the first three labels"
)


def template() -> dict[str, Any]:
    return json.loads(ref_text("../templates/card.json"))


def speaks_for_owner(text: str, field: str = "") -> bool:
    """Whether authored text names the owner or uses a word of assent."""
    if text in FIXED.get(field, ()):
        return False
    if text.removeprefix(claims.MARK).strip().rstrip(".").casefold() == WHOLE.get(
        field
    ):
        return False
    plain = re.sub(r"[\W\d_]+", " ", LOCATED.sub(" ", text).casefold())
    return bool(SPEAKS.search(plain))


def safe(text: Any, field: str = "") -> str:
    """A value as it may be printed: a whole text that speaks for the owner is removed."""
    return REMOVED if speaks_for_owner(str(text), field) else str(text)


def _is_none(value: Any) -> bool:
    if isinstance(value, list) and len(value) == 1:
        value = value[0]
    return isinstance(value, str) and bool(NONE.match(value))


def _kind(value: Any, marker: str, known: dict[str, Any]) -> str | None:
    """What is wrong with one value of the card; None when it fits its template marker."""
    if marker == "<number>":
        good = isinstance(value, int) and not isinstance(value, bool) and value >= 0
        return None if good else "a whole number"
    if not (isinstance(value, str) and value.strip()):
        return "a text"
    if marker == "<location>" and not value.startswith(("/", "https://")):
        return "an absolute path or an https address"
    if marker in known and value not in known[marker]:
        return "not one of the allowed words or ids"
    return None


def _shape(
    value: Any, shape: Any, where: tuple, known: dict[str, Any], out: list[tuple]
) -> None:
    """Appends `(fixed sentence, words found)` for each value that does not fit."""
    field = claims.field_name(where)
    if value is None or value in ("", [], {}) or str(value).strip() == "":
        out.append((f"{claims.name(where)}: missing or empty", ""))
    elif (
        field in NONE_FIELDS
        or (field in NOT_OPEN_NONE and not known["open"])
        or (field == "flips" and known["nothing_to_vary"])
    ) and _is_none(value):
        return
    elif isinstance(shape, (dict, list)) and not isinstance(value, type(shape)):
        kind = "an object" if isinstance(shape, dict) else "a list"
        out.append((f"{claims.name(where)}: {kind}", str(value)))
    elif isinstance(shape, dict):
        for key, sub in shape.items():
            _shape(value.get(key), sub, (*where, key), known, out)
    elif isinstance(shape, list):
        for i, item in enumerate(value):
            _shape(item, shape[0], (*where, i), known, out)
    elif problem := _kind(value, shape, known):
        out.append((f"{claims.name(where)}: {problem}", str(value)))


def card_rows(card: dict[str, Any], key: str) -> list[dict[str, Any]]:
    value = card.get(key)
    return [v for v in value if isinstance(v, dict)] if isinstance(value, list) else []


def as_rows(card: dict[str, Any], key: str) -> list[Any]:
    value = card.get(key)
    return value if isinstance(value, list) else []


def _prose(card: dict[str, Any]) -> list[tuple[tuple, str]]:
    return [
        (where, text)
        for where, text in claims.text_fields(card)
        if claims.field_name(where) in claims.PROSE_FIELDS
    ]


def template_fields() -> set[str]:
    """Every field path of the template, list positions left out."""
    found: set[str] = set()

    def walk(value: Any, where: tuple) -> None:
        found.add(claims.field_name(where))
        items = value.items() if isinstance(value, dict) else enumerate(value)
        for key, item in items:
            if isinstance(item, (dict, list)):
                walk(item, (*where, key))
            else:
                found.add(claims.field_name((*where, key)))

    walk(template(), ())
    return found - {""}


def texts(card: dict[str, Any]) -> list[tuple[tuple, str]]:
    """The authored texts of a card: every text of a template field that is not an id."""
    fields = template_fields()
    return [
        (w, t) for w, t in claims.text_fields(card) if claims.field_name(w) in fields
    ]


def owner_rows(card: dict[str, Any], entries: dict[str, dict[str, Any]]) -> set[int]:
    """The premise rows that may carry an owner label: one row, and evidence with that label."""
    rows = as_rows(card, "premises")
    ids = [str(p.get("id")) for p in rows if isinstance(p, dict)]
    return {
        i
        for i, p in enumerate(rows)
        if isinstance(p, dict)
        and p.get("label") in lg.OWNER_LABELS
        and ids.count(str(p.get("id"))) == 1
        and entries.get(str(p.get("id")), {}).get("label") == p.get("label")
    }


def quotations(
    card: dict[str, Any], entries: dict[str, dict[str, Any]]
) -> dict[int, str]:
    """For each supported owner premise row, the owner's words as the evidence holds them."""
    rows = as_rows(card, "premises")
    return {
        i: " ".join(str(entries[str(rows[i]["id"])].get("quotation") or "").split())
        for i in owner_rows(card, entries)
    }


def unexplained(
    card: dict[str, Any], entries: dict[str, dict[str, Any]] | None = None
) -> list[str]:
    """Codes and issue numbers of what is printed that the card's glossary does not explain."""
    terms = {str(row.get("term")).casefold() for row in card_rows(card, "glossary")}
    said = [t for w, t in texts(card) if claims.field_name(w) != "glossary.term"]
    said += quotations(card, entries or {}).values()
    found = {
        code
        for text in said
        for code in CODE.findall(LOCATED.sub(" ", text))
        if code.casefold() not in terms
    }
    return sorted(found)


def _labels(card: dict[str, Any], entries: dict[str, dict[str, Any]]) -> list[tuple]:
    out: list[tuple] = []
    labels, ids = as_rows(card, "authority_labels"), as_rows(card, "premise_ids")
    if len(labels) != len(ids):
        out.append(("authority_labels: one label for each premise id, in order", ""))
    rows: dict[str, Any] = {}
    for i, row in enumerate(as_rows(card, "premises")):
        if not isinstance(row, dict):
            continue
        premise, label = str(row.get("id")), row.get("label")
        if premise in rows:
            out.append((f"premises[{i}]: two rows share one id", premise))
        rows.setdefault(premise, label)
        if premise not in entries and label not in ("Inference", lg.UNVERIFIED):
            said = "no evidence entry and not labelled Inference or Unverified"
            out.append((f"premises[{i}]: {said}", premise))
        elif label in lg.OWNER_LABELS and entries[premise].get("label") != label:
            said = "the evidence entry does not carry this label"
            out.append((f"premises[{i}]: {said}", premise))
    for i, (premise, label) in enumerate(zip(ids, labels)):
        if str(premise) in rows and rows[str(premise)] != label:
            out.append((f"authority_labels[{i}]: two different labels", str(premise)))
    owned = {str(card["premises"][i]["id"]) for i in owner_rows(card, entries)}
    if card.get("class") == "DECIDED" and not owned & {str(i) for i in ids}:
        said = "this class needs a premise with one of the first three labels and an"
        out.append((f"class: {said} evidence entry", ""))
    return out


def nothing_to_vary(card: dict[str, Any], entries: dict[str, dict[str, Any]]) -> bool:
    """Every premise of the card carries one of the first three labels, with its evidence. The
    sensitivity stage varies no such premise, so only then may an open card's `flips` be
    `none: <reason>`. An uncertain dependency, which that stage does vary, stands on a card as
    an `Inference` premise (`refs/roles/judge.md`), so a card that has one is not such a card."""
    rows = as_rows(card, "premises")
    return bool(rows) and len(owner_rows(card, entries)) == len(rows)


NO_FLIPS = "flips: an open card names at least one tested change"


def _coverage(card: dict[str, Any]) -> list[tuple]:
    """What an OPEN card must cover: both fixed options, every rival and one tested change."""
    out: list[tuple] = []
    options = card_rows(card, "options")
    for kind in KINDS[:2]:
        if not any(o.get("kind") == kind for o in options):
            # the second kind's name holds a barred word, so the sentence says what it does
            said = (
                "`do nothing` option"
                if kind == KINDS[0]
                else "option that asks for an answer"
            )
            out.append((f"options: coverage: no {said}", ""))
    pick = card.get("pick") if isinstance(card.get("pick"), dict) else {}
    beaten = {str(r.get("over")) for r in card_rows(pick, "beats_each_rival")}
    for i, option in enumerate(options):
        if str(option.get("id")) not in beaten | {str(pick.get("option_id"))}:
            said = f"nothing says why the pick beats options[{i}]"
            out.append((f"pick.beats_each_rival: {said}", str(option.get("id"))))
    if not card_rows(card, "flips"):
        out.append((NO_FLIPS, ""))
    return out


def _owner_wording(card: dict[str, Any]) -> list[tuple]:
    """Every card and every row: no authored text speaks for the owner."""
    said = [(("id",), str(card.get("id"))), *texts(card)]
    return [
        (f"{claims.name(w)}: {WORDING}", text)
        for w, text in said
        if claims.field_name(w) not in claims.LABEL_FIELDS
        and speaks_for_owner(text, claims.field_name(w))
    ]


def _confidence(card: dict[str, Any]) -> list[tuple]:
    """A percentage in a confidence field whose sentence does not say it is uncalibrated."""
    out: list[tuple] = []
    for where, text in texts(card):
        if claims.field_name(where) not in CONFIDENCE_FIELDS:
            continue
        for sentence in claims.split_sentences(text):
            said = LOCATED.sub(" ", sentence)
            if PERCENT.search(said) and "uncalibrated" not in said.casefold():
                out.append((f"{claims.name(where)}: {UNLABELLED}", sentence))
    return out


def _answers(card: dict[str, Any], others: set[str]) -> list[tuple]:
    out: list[tuple] = []
    lines = [line for line in as_rows(card, "answer_lines") if isinstance(line, str)]
    options = card_rows(card, "options")
    if options:
        names = [m.group(1) for m in map(ANSWER_LINE.match, lines) if m]
        if len(lines) != len(options) or len(set(names)) != len(lines):
            said = "one line for each option, in the form `Answer X: ...`"
            out.append((f"answer_lines: {said}", ""))
    for i, line in enumerate(lines):
        if JOINED.search(line):
            out.append(
                (f"answer_lines[{i}]: one subject and one action on a line", line)
            )
    said_text = " ".join([str(card.get("answer_question") or ""), *lines])
    named = [
        c for c in others if re.search(rf"(?<![\w-]){re.escape(c)}(?![\w-])", said_text)
    ]
    if SEVERAL.search(said_text) or named:
        said = "one answer must not accept several cards"
        out.append((f"answer_question: {said}", ", ".join(named)))
    return out


def gate(
    card: dict[str, Any], card_ids: set[str], entries: dict[str, dict[str, Any]]
) -> list[tuple[str, str]]:
    """Every problem of a card as `(fixed sentence, words found)`. The sentence names the card
    and the field and quotes nothing from it, so it may go into the pack."""
    options = [str(o.get("id")) for o in card_rows(card, "options")]
    known = {
        "open": card.get("class") == "OPEN",
        "<class>": contract.CLASSES,
        "<confidence>": contract.CONFIDENCE,
        LABEL_MARKER: lg.LABELS,
        "<kind>": KINDS,
        "<criterion>": debate.CRITERIA,
        "<option id>": set(options),
        "<premise id>": {str(p.get("id")) for p in card_rows(card, "premises")},
        "<evidence id>": set(entries),
        "<schema>": (contract.SCHEMAS["card"],),
        "nothing_to_vary": nothing_to_vary(card, entries),
    }
    out: list[tuple] = []
    for key, shape in template().items():
        _shape(card.get(key), shape, (key,), known, out)
    if len(options) != len(set(options)):
        out.append(("options: two options share an id", ""))
    out += _labels(card, entries)
    out += _owner_wording(card)
    out += _confidence(card)
    if known["open"]:
        # only owner premises, and `flips` says so: no tested change is asked for
        said_none = known["nothing_to_vary"] and _is_none(card.get("flips"))
        out += [c for c in _coverage(card) if not (said_none and c[0] == NO_FLIPS)]
        # the claim check's mark is not the author's words
        words = sum(
            len(text.removeprefix(claims.MARK).split()) for _, text in _prose(card)
        )
        if words > MAX_WORDS and not card.get("length_reason"):
            said = f"{words} words; record why the card is long"
            out.append((f"length_reason: {said}", ""))
    out += _answers(card, card_ids - {card.get("id")})
    if card.get("claims_total") != card.get("claims_checked"):
        out.append(("claims_checked: not every claim was checked", ""))
    for code in unexplained(card, entries):
        out.append(("glossary: a code is not explained", code))
    for where, text in texts(card):
        if found := RELATIVE.search(LOCATED.sub(" ", text)):
            said = "a path that is not absolute"
            out.append((f"{claims.name(where)}: {said}", found.group()))
    return [(f"card {card.get('id')}: {said}", words) for said, words in out]


def _clean(value: Any, shape: Any, where: tuple) -> Any:
    if isinstance(value, str):
        if shape == LABEL_MARKER:
            return value if value in lg.LABELS else lg.UNVERIFIED
        if shape == "<number>":
            return REMOVED  # a text where a number belongs
        hidden = any(key in claims.NO_CLAIM for key in where) or (
            claims.field_name(where) in claims.ID_FIELDS
        )
        if hidden and where != ("id",):
            return value  # a lookup key: the view prints what it stands for
        return safe(value, claims.field_name(where))
    if isinstance(shape, dict) and isinstance(value, dict):
        return {
            k: _clean(value[k], sub, (*where, k))
            for k, sub in shape.items()
            if k in value
        }
    if isinstance(shape, list) and isinstance(value, list):
        return [_clean(v, shape[0], (*where, i)) for i, v in enumerate(value)]
    if value is None or isinstance(value, int):
        return value
    return REMOVED  # a value of a kind the template does not have is never printed


def cleaned(card: dict[str, Any], entries: dict[str, dict[str, Any]]) -> dict[str, Any]:
    """The only card a page is built from: template fields, no authored text that speaks for the
    owner, no owner label or DECIDED that the evidence does not carry. The template fields of a
    card that passes the gate come out unchanged; every other key, such as `length_reason`, is
    dropped."""
    out = _clean(card, template(), ())
    supported = owner_rows(card, entries)
    for i, row in enumerate(as_rows(out, "premises")):
        if isinstance(row, dict) and row.get("label") in lg.OWNER_LABELS:
            if i not in supported:
                row["label"] = lg.UNVERIFIED
    if out.get("class") == "DECIDED" and not supported:
        out["class"] = "not established"
    return out


def card_state(held: dict[str, Any], digest: str) -> str:
    """passed, BLOCKED, repair, or open while a check of the card is still missing."""
    if held.get("state") == "blocked":
        return "BLOCKED"
    if held.get("state") == "repair":
        return "repair"
    read = held.get("blind") or {}
    current = held.get("state") == "passed" and held.get("sha256") == digest
    if current and read == {"verdict": "PASS", "sha256": digest}:
        return "passed"
    return "open"


def delivery(states: dict[str, str], missing: list[str]) -> str:
    """`missing` are the decisions of the request that have no card."""
    if not states and not missing:
        return "EMPTY"
    if missing or {"open", "repair"} & set(states.values()):
        return "NOT_READY"
    return "PARTIAL" if "BLOCKED" in states.values() else "READY"


def uncovered(
    run_dir: Path, cards: list[tuple[Path, dict[str, Any], str]]
) -> list[str]:
    """The decisions of `request.json` that no card answers."""
    covered = {card["id"] for _, card, _ in cards}
    covered |= {a for _, card, _ in cards for a in as_rows(card, "aliases")}
    return [str(d["id"]) for d in decisions(run_dir) if d["id"] not in covered]


def decisions(run_dir: Path) -> list[dict[str, Any]]:
    text = (run_dir / "request.json").read_text(encoding="utf-8")
    return contract.parse_strict(text)["decisions"]


def dropped(card: dict[str, Any], asked: list[dict[str, Any]]) -> list[tuple[str, str]]:
    """The options the request gave that an open card does not carry under their ids."""
    if card.get("class") != "OPEN":
        return []
    names = {card["id"], *as_rows(card, "aliases")}
    ids = {
        str(o["id"]) for d in asked if d["id"] in names for o in d.get("options") or []
    }
    said = (
        f"card {card['id']}: options: keep every option the request gave, under the "
        "request's id; say on an impossible one that it is impossible"
    )
    kept = {str(o.get("id")) for o in card_rows(card, "options")}
    return [(said, lost) for lost in sorted(ids - kept)]


def stopped(missing: list[str], checks: dict[str, Any]) -> list[str]:
    """The decisions with no card that the run gave up on, such as at the call cap."""
    return [d for d in missing if checks.get(d, {}).get("state") == "blocked"]


def load(run_dir: Path) -> tuple[list[tuple[Path, dict[str, Any], str]], dict, dict]:
    """The card files, what `checks.json` holds for them, and the evidence entries by id."""
    rows = claims.load_run_file(run_dir, evidence.EVIDENCE_FILE, "entries", [])
    checks = claims.load_run_file(run_dir, claims.CHECKS_FILE, "cards", {})
    entries = {str(e["id"]): e for e in rows}
    if len(entries) != len(rows):
        raise lg.BadInput(f"{evidence.EVIDENCE_FILE}: two entries share an id")
    return list(claims.card_files(run_dir)), checks, entries


def pack(run_dir: Path) -> tuple[str, dict[str, str], list[tuple[str, str]]]:
    """Gates every card that is not BLOCKED and records the outcome in `checks.json`."""
    cards, checks, entries = load(run_dir)
    ids = {card["id"] for _, card, _ in cards}
    asked = decisions(run_dir)
    uncarded = uncovered(run_dir, cards)
    blocked = stopped(uncarded, checks)
    missing = [d for d in uncarded if d not in blocked]
    problems = {d: [(f"decision {d}: it has no card", "")] for d in missing}
    for _, card, digest in cards:
        held = checks.get(card["id"], {})
        if held.get("state") == "blocked":
            continue
        found = gate(card, ids, entries) + dropped(card, asked)
        if not found:
            continue
        problems[card["id"]] = found
        held = checks.setdefault(card["id"], {"repairs": 0})
        # one repair for each version of a card, whichever check sent it back first
        if not (held.get("state") == "repair" and held.get("sha256") == digest):
            claims.send_back(held)
            held["sha256"] = digest
        held["defects"] = list(dict.fromkeys(said for said, _ in found))
        held["found"] = [f"{said}: {words}" for said, words in found if words]
        held["defects_sha256"] = digest
    claims.block_dependents(run_dir, checks)
    states = {
        card["id"]: card_state(checks.get(card["id"], {}), digest)
        for _, card, digest in cards
    }
    claims.write_run_file(run_dir / claims.CHECKS_FILE, {"cards": checks})
    states.update(dict.fromkeys(blocked, "BLOCKED"))
    open_problems = [
        line
        for card, lines in problems.items()
        if states.get(card) != "BLOCKED"
        for line in lines
    ]
    return delivery(states, missing), states, open_problems


def pack_main(args: list[str]) -> None:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide pack", allow_abbrev=False
    )
    parser.add_argument("--dir", type=Path, required=True, help="the run folder")
    ns = parser.parse_args(args)
    try:
        if not ns.dir.is_dir():
            raise lg.BadInput(f"no run folder {ns.dir}")
        state, states, problems = pack(ns.dir)
    except (lg.BadInput, Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"bad input: {exc}", file=sys.stderr)
        sys.exit(2)
    if problems:
        for said, words in problems:
            print(f"{said} (found: {words})" if words else said, file=sys.stderr)
        if any(WORDING in said for said, _ in problems):
            print(WORDING_HELP, file=sys.stderr)
        state = "NOT_READY"
    print(json.dumps({"state": state, "cards": states}))
    if problems:
        sys.exit(1)
    codes = {"READY": 0, "PARTIAL": contract.EXIT_PARTIAL, "EMPTY": contract.EXIT_EMPTY}
    sys.exit(codes.get(state, claims.EXIT_REPAIR))
