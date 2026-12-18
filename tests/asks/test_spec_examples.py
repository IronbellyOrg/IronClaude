"""The example records of docs/reference/decision-ledger.md are real, valid lines (issue 989).

Every JSON line inside a ``jsonl`` block of the document is parsed, validated with
``validate_line``, and has its ``payload_hash``, ``code`` and ``event_id`` recomputed. A line
with an ellipsis or a placeholder hash fails. The document is the durable home of the examples
(design section 13, decision D-3).
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import pytest

from superclaude.cli.asks import decision_record as rec
from superclaude.cli.asks.decision_record import (
    Problem,
    build_event_id,
    evidence_ref,
    validate_line,
)
from superclaude.cli.asks.store import payload_hash

DOC = Path(__file__).resolve().parents[2] / "docs" / "reference" / "decision-ledger.md"
ELLIPSES = ("...", "\u2026")


def jsonl_lines(text: str) -> list[tuple[int, str]]:
    """(line number, text) of every non-blank line inside a fenced ``jsonl`` block."""
    found: list[tuple[int, str]] = []
    inside = False
    for number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if not inside:
            inside = stripped == "```jsonl"
        elif stripped.startswith("```"):
            inside = False
        elif stripped:
            found.append((number, line))
    return found


def expected_code(ask_id: str) -> str:
    return "q-" + hashlib.sha256(ask_id.encode("utf-8")).hexdigest()[:6]


ASK_ROW = re.compile(
    r"^\|[^|]*\|\s*`(?P<ask_id>[^`]+)`\s*\|\s*`(?P<code>q-[0-9a-f]+)`\s*\|"
    r"\s*`(?P<hash>[0-9a-f]{64})`\s*\|\s*$"
)


def ask_table(text: str) -> dict[str, tuple[str, str]]:
    """ask_id -> (code, payload_hash) of the example asks table of the document."""
    rows = (ASK_ROW.match(line) for line in text.splitlines())
    return {m["ask_id"]: (m["code"], m["hash"]) for m in rows if m}


ASK_TABLE = ask_table(DOC.read_text(encoding="utf-8")) if DOC.exists() else {}


def expected_event_id(ev: dict) -> str | None:
    """The id the patterns of requirements section 5.5 give ``ev``; None for an unknown event."""
    name, ask_id = ev["event"], ev["ask_id"]
    if name == "asked":
        return build_event_id(name, ask_id=ask_id)
    if name == "answered":
        return build_event_id(name, ask_id=ask_id, ref=evidence_ref(ev["evidence"]))
    if name in ("withdrawn", "corrected"):
        return build_event_id(
            name, ask_id=ask_id, record_uuid=ev["evidence"]["record_uuid"]
        )
    if name == "flagged":
        reason = ev["reason"]
        if reason == "torn_tail":
            ref = ev["offset"]
        elif reason == "payload_conflict":
            ref = ev["refused"]["payload_hash"]
        elif ev["evidence"] is not None:
            ref = evidence_ref(ev["evidence"])
        else:  # event_conflict: the evidence is in the refused body
            ref = evidence_ref(ev["refused"]["evidence"])
        if ask_id is None:
            # The line holds no source name; the id itself carries it as its third part.
            source = ev["event_id"].split(":")[2]
            return build_event_id(name, reason=reason, source=source, ref=ref)
        return build_event_id(name, reason=reason, ask_id=ask_id, ref=ref)
    if name == "classified":
        return build_event_id(
            name, ask_id=ask_id, taxonomy_version=ev["taxonomy_version"]
        )
    if name == "decided":
        return build_event_id(
            name,
            ask_id=ask_id,
            pipeline=ev["pipeline"],
            config=ev["config"],
            attempt=ev["attempt"],
        )
    if name == "repaired":
        return build_event_id(name, source=ev["source"], time=ev["at"])
    if name == "source_retired":
        return build_event_id(name, ask_id=ask_id, source=ev["source"])
    return None


def check_event(ev: dict, label: str) -> list[str]:
    """What is wrong with one event (a line, or the ``refused`` body inside a flag)."""
    wrong: list[str] = []
    expected = expected_event_id(ev)
    if expected is not None and ev["event_id"] != expected:
        wrong.append(f"{label}: event_id {ev['event_id']!r}, expected {expected!r}")
    row = ASK_TABLE.get(ev["ask_id"])
    # An ``asked`` body recomputes its own hash below (a refused ``asked`` body of a
    # payload_conflict carries a different hash on purpose); every other event names its ask's hash.
    if (
        row is not None
        and ev["event"] != "asked"
        and "payload_hash" in ev
        and ev["payload_hash"] != row[1]
    ):
        # every closing line and refused body names the hash of its ask (review F1.2)
        wrong.append(
            f"{label}: payload_hash differs from the hash of its ask in the table"
        )
    if ev["event"] == "asked":
        body = {
            "kind": ev["kind"],
            "question": ev["question"],
            "options": ev["options"],
        }
        if ev["payload_hash"] != payload_hash(body):
            wrong.append(
                f"{label}: payload_hash is not the hash of kind, question, options"
            )
        if ev["code"] != expected_code(ev["ask_id"]):
            wrong.append(f"{label}: code is not q- plus 6 hex of the ask id hash")
    return wrong


def check_line(text: str) -> list[str]:
    """Every reason one example line fails; empty when the line is a true example."""
    if any(mark in text for mark in ELLIPSES):
        return ["ellipsis in the line"]
    checked = validate_line(text.encode("utf-8"))
    if isinstance(checked, Problem):
        return [f"validate_line: {checked.reason}"]
    wrong = check_event(checked, "line")
    refused = checked.get("refused")
    if refused is not None:
        inner = validate_line(json.dumps(refused).encode("utf-8"))
        if isinstance(inner, Problem):
            wrong.append(f"refused body: {inner.reason}")
        else:
            wrong += check_event(inner, "refused body")
    return wrong


EXAMPLES = jsonl_lines(DOC.read_text(encoding="utf-8")) if DOC.exists() else []


def test_document_holds_examples() -> None:
    assert DOC.exists(), f"missing {DOC}"
    assert len(EXAMPLES) >= 9


@pytest.mark.parametrize(
    "number,text", EXAMPLES, ids=[f"line{number}" for number, _ in EXAMPLES]
)
def test_example_line_is_true(number: int, text: str) -> None:
    assert check_line(text) == []


def test_every_event_name_has_an_example() -> None:
    names = {json.loads(text)["event"] for _, text in EXAMPLES}
    assert names >= set(rec.STATUS_EVENTS) | set(rec.ANNOTATIONS)


def test_every_written_flag_reason_has_an_example() -> None:
    reasons = {
        json.loads(text)["reason"]
        for _, text in EXAMPLES
        if json.loads(text)["event"] == "flagged"
    }
    assert reasons >= set(rec.FLAG_REASONS)


def test_document_states_the_privacy_rule() -> None:
    text = DOC.read_text(encoding="utf-8")
    assert "verbatim" in text and "private" in text
    assert "0600" in text and "0700" in text


def first(name: str) -> str:
    return next(t for _, t in EXAMPLES if json.loads(t)["event"] == name)


def test_a_clean_example_passes_the_check() -> None:
    assert check_line(first("asked")) == []


@pytest.mark.parametrize("mark", ELLIPSES)
def test_an_ellipsis_fails(mark: str) -> None:
    line = first("asked").replace("Approve the plan", f"Approve {mark} the plan")
    assert check_line(line) == ["ellipsis in the line"]


def test_a_wrong_hash_fails() -> None:
    event = json.loads(first("asked"))
    event["payload_hash"] = "0" * 64
    wrong = check_line(json.dumps(event))
    assert any("payload_hash" in reason for reason in wrong)


def test_a_placeholder_hash_fails() -> None:
    event = json.loads(first("asked"))
    event["payload_hash"] = "H"
    assert check_line(json.dumps(event)) == ["validate_line: bad_field:payload_hash"]


def test_an_edited_question_fails() -> None:
    event = json.loads(first("asked"))
    event["question"] += " now"
    wrong = check_line(json.dumps(event))
    assert any("payload_hash" in reason for reason in wrong)


def test_a_wrong_code_fails() -> None:
    event = json.loads(first("asked"))
    event["code"] = "q-000000"
    assert any("code" in reason for reason in check_line(json.dumps(event)))


def test_a_wrong_event_id_fails() -> None:
    event = json.loads(first("answered"))
    event["event_id"] += "x"
    assert any("event_id" in reason for reason in check_line(json.dumps(event)))


@pytest.mark.parametrize("name", ["answered", "withdrawn", "corrected"])
def test_a_wrong_but_well_formed_hash_on_a_closing_line_fails(name: str) -> None:
    event = json.loads(first(name))
    event["payload_hash"] = "0" * 64  # well formed, so validate_line accepts it
    wrong = check_line(json.dumps(event))
    assert any("payload_hash" in reason for reason in wrong)


def test_a_wrong_but_well_formed_hash_in_an_event_conflict_body_fails() -> None:
    event = json.loads(next(t for _, t in EXAMPLES if '"reason":"event_conflict"' in t))
    event["refused"]["payload_hash"] = "0" * 64
    wrong = check_line(json.dumps(event))
    assert any(
        "refused body" in reason and "payload_hash" in reason for reason in wrong
    )


def test_the_ask_table_is_true() -> None:
    assert len(ASK_TABLE) == 4
    for ask_id, (code, digest) in ASK_TABLE.items():
        assert code == expected_code(ask_id), ask_id
    for _, text in EXAMPLES:
        ev = json.loads(text)
        if ev["event"] == "asked":
            assert ASK_TABLE[ev["ask_id"]] == (ev["code"], ev["payload_hash"])


def test_a_wrong_hash_in_a_refused_body_fails() -> None:
    event = json.loads(
        next(t for _, t in EXAMPLES if '"reason":"payload_conflict"' in t)
    )
    event["refused"]["question"] += " now"
    assert any("refused body" in reason for reason in check_line(json.dumps(event)))
