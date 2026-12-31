"""The decision-ledger record format and the fold (issue 989).

Task 1 holds the schema tests; Task 7 holds the fold tests (status, closing order, authority
table, flags, time to answer) at the end. The locked append and the reader are tested in the
neighbouring decision test files. Every fold fixture writes under ``tmp_path``.
"""

from __future__ import annotations

import copy
import dataclasses
import itertools
import json
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import decision_commands as dc
from superclaude.cli.asks import decision_fold as df
from superclaude.cli.asks import decision_record as rec
from superclaude.cli.asks import decision_store as ds
from superclaude.cli.asks.commands import asks_group
from superclaude.cli.asks.decision_ingest import _append_batch
from superclaude.cli.asks.decision_record import Problem, build_event_id, validate_line
from superclaude.cli.asks.decision_store import (
    Checkout,
    ReadResult,
    Source,
    _put,
    _repaired_ids,
    append,
    copy_mirror,
    created_marker,
    mark_created,
    read_source,
    was_created,
)
from superclaude.cli.asks.store import payload_hash
from tests.asks.test_decision_rollup import FakeGit, porcelain

ASK = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
TOOL_ASK = "ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC"
AT = "2026-12-17T19:10:05Z"
TRANSCRIPT = "/home/coder/.claude/projects/-x/6f1c2d40.jsonl"
OPTIONS = [
    {"label": "integration", "description": "the testing branch"},
    {"label": "master", "description": "the production branch"},
]
HASH = payload_hash({"kind": "selection", "question": "Which?", "options": OPTIONS})
RECORD_EVIDENCE = {"record_uuid": "d4e5f6a7", "transcript": TRANSCRIPT}


def envelope(event: str, ask_id: str | None = ASK, **fields) -> dict:
    line = {
        "v": 1,
        "event": event,
        "event_id": f"{event}:{ask_id}",
        "ask_id": ask_id,
        "at": AT,
        "by": "engine:asks",
    }
    line.update(fields)
    return line


def encode(line: dict) -> bytes:
    return json.dumps(line, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def asked(**over) -> dict:
    line = envelope(
        "asked",
        code="q-ff6c8d",
        worktree="issue-989",
        session="6f1c2d40",
        run=None,
        dispatch=None,
        kind="selection",
        question="Which branch should the fix target?",
        options=OPTIONS,
        payload_hash=HASH,
        asked_at="2026-12-17T19:07:30Z",
    )
    line.update(over)
    return line


def answer_fields(**over) -> dict:
    fields = {
        "answer": "approved",
        "channel": "chat",
        "evidence_at": "2026-12-17T19:20:41Z",
        "match": "bound_code",
        "payload_hash": HASH,
        "evidence": RECORD_EVIDENCE,
    }
    fields.update(over)
    return fields


# One valid line for each of the nine event names.
VALID = {
    "asked": asked(),
    "answered": envelope("answered", **answer_fields()),
    "withdrawn": envelope(
        "withdrawn", **answer_fields(reason="q-3ed68e: drop it, not needed now")
    ),
    "corrected": envelope(
        "corrected",
        corrects="answered:x:y",
        status="answered",
        answer="no, keep the branch",
        channel="chat",
        match="named_by_cli",
        evidence_at=None,
        payload_hash=HASH,
        evidence=RECORD_EVIDENCE,
    ),
    "flagged": envelope(
        "flagged",
        reason="hash_mismatch",
        candidates=[ASK],
        words="approved",
        evidence=RECORD_EVIDENCE,
    ),
    "classified": envelope(
        "classified",
        category="plan-approval",
        complexity="small",
        taxonomy_version="t/1",
    ),
    "decided": envelope(
        "decided",
        pipeline="quick",
        config="q1",
        attempt="a1",
        answer=None,
        tokens=None,
        seconds=95.2,
        result_ref=None,
    ),
    "repaired": envelope(
        "repaired",
        ask_id=None,
        source="issue-989.jsonl",
        evidence_copy="/x/issue-989.jsonl.evidence",
        valid_bytes=40960,
    ),
    "source_retired": envelope(
        "source_retired", source="issue-989.jsonl", retired_at=AT
    ),
}

# One broken line for each of the nine event names, with the reason it must give.
INVALID = {
    "asked": (asked(question=7), "bad_field:question"),
    "answered": (
        envelope("answered", **answer_fields(match="guessed")),
        "bad_field:match",
    ),
    "withdrawn": (
        envelope("withdrawn", **answer_fields(match="tool_result", reason="r")),
        "bad_field:match",
    ),
    "corrected": (
        envelope(
            "corrected",
            corrects="answered:x:y",
            status="closed",
            answer=None,
            channel="chat",
            match="bound_code",
            evidence_at=None,
            payload_hash=HASH,
            evidence=RECORD_EVIDENCE,
        ),
        "bad_field:status",
    ),
    "flagged": (
        envelope(
            "flagged", reason="torn_tail", candidates=[], words=None, evidence=None
        ),
        "missing_field:offset",
    ),
    "classified": (
        envelope("classified", category="a", complexity="b"),
        "missing_field:taxonomy_version",
    ),
    "decided": (
        envelope(
            "decided",
            pipeline="slow",
            config="q1",
            attempt="a1",
            answer=None,
            tokens=None,
            seconds=None,
            result_ref=None,
        ),
        "bad_field:pipeline",
    ),
    "repaired": (
        envelope(
            "repaired",
            ask_id=None,
            source="s.jsonl",
            evidence_copy="/x",
            valid_bytes=-1,
        ),
        "bad_field:valid_bytes",
    ),
    "source_retired": (
        envelope("source_retired", source="s.jsonl", retired_at="yesterday"),
        "bad_field:retired_at",
    ),
}


def test_constants_and_sets():
    assert rec.MAX_EVENT_BYTES == 262144
    assert rec.MAX_SOURCE_BYTES == 67108864
    assert rec.MAX_FOLDER_BYTES == 268435456
    assert rec.RECORD_VERSION == 1
    assert rec.DASHBOARD_ANSWERS_RELEASED is False
    assert rec.WORKER_SESSION_CLOSURE_RELEASED is False
    assert rec.STATUS_EVENTS == ("asked", "answered", "withdrawn", "corrected")
    assert rec.ANNOTATIONS == (
        "flagged",
        "classified",
        "decided",
        "repaired",
        "source_retired",
    )
    assert set(VALID) == set(rec.STATUS_EVENTS) | set(rec.ANNOTATIONS)
    assert set(INVALID) == set(VALID)


@pytest.mark.parametrize("name", sorted(VALID))
def test_valid_line_for_each_event(name):
    result = validate_line(encode(VALID[name]))
    assert result == VALID[name]
    assert validate_line(encode(VALID[name]) + b"\n") == VALID[name]


@pytest.mark.parametrize("name", sorted(INVALID))
def test_invalid_line_for_each_event(name):
    line, reason = INVALID[name]
    result = validate_line(encode(line), source="s.jsonl", offset=12)
    assert result == Problem("s.jsonl", 12, reason)


def test_asked_holds_question_options_source_and_time_verbatim():
    line = asked(
        question="Merge PR 12?\n\nLine two, with 'quotes' and \"doubles\"",
        options=[
            {"label": "yes", "description": "go"},
            {"label": "no", "description": ""},
        ],
        run="run_0123456789ab",
        dispatch="d-1",
        asked_at=None,
    )
    event = validate_line(encode(line))
    assert event == line
    assert [o["label"] for o in event["options"]] == ["yes", "no"]
    assert (event["worktree"], event["session"], event["run"], event["dispatch"]) == (
        "issue-989",
        "6f1c2d40",
        "run_0123456789ab",
        "d-1",
    )
    assert event["asked_at"] is None


def test_asked_requires_every_source_and_time_field():
    for key in ("code", "worktree", "session", "run", "dispatch", "kind", "asked_at"):
        line = asked()
        del line[key]
        assert validate_line(encode(line)) == Problem("", 0, f"missing_field:{key}")
    for bad in (
        asked(options=[{"label": "a"}]),
        asked(options={"label": "a", "description": ""}),
        asked(kind="chat"),
        asked(payload_hash="A" * 64),
        asked(payload_hash="0" * 63),
        asked(asked_at="2026-12-17 19:07:30"),
    ):
        assert isinstance(validate_line(encode(bad)), Problem)


def test_unicode_and_embedded_newlines_round_trip_exactly():
    question = 'Café 日本語 😀\nline two\r\n\ttabbed \u2028 sep \\ back "q" \x00 nul'
    line = asked(question=question, options=[{"label": "é\nb", "description": "😀"}])
    for ensure_ascii in (False, True):
        raw = json.dumps(line, ensure_ascii=ensure_ascii).encode("utf-8")
        assert b"\n" not in raw  # the newlines are JSON-escaped, never raw
        event = validate_line(raw + b"\n")
        assert event["question"] == question
        assert event["options"][0] == {"label": "é\nb", "description": "😀"}


def test_unknown_annotation_name_and_unknown_keys_are_kept():
    line = envelope("brand_new", ask_id=None, extra={"a": [1, 2]}, note="kept")
    assert validate_line(encode(line)) == line
    line = asked(future_key=[1, {"x": None}])
    assert validate_line(encode(line))["future_key"] == [1, {"x": None}]
    # An unknown event still needs the envelope.
    broken = copy.deepcopy(envelope("brand_new"))
    del broken["by"]
    assert validate_line(encode(broken)) == Problem("", 0, "missing_field:by")


def _asked_of_size(size: int, unicode: bool) -> bytes:
    base = len(encode(asked(question="")))
    fill = size - base
    if unicode:  # two-byte characters, one ASCII filler when the gap is odd
        question = "é" * (fill // 2) + "a" * (fill % 2)
    else:
        question = "a" * fill
    raw = encode(asked(question=question))
    assert len(raw) == size
    return raw


@pytest.mark.parametrize("unicode", [False, True])
def test_event_byte_limit_is_exact(unicode):
    cap = rec.MAX_EVENT_BYTES
    below = validate_line(_asked_of_size(cap - 1, unicode))
    at = validate_line(_asked_of_size(cap, unicode))
    over = validate_line(_asked_of_size(cap + 1, unicode), source="s", offset=5)
    assert isinstance(below, dict) and isinstance(at, dict)
    assert over == Problem("s", 5, "oversized")
    # The trailing LF is not part of the event.
    assert isinstance(validate_line(_asked_of_size(cap, unicode) + b"\n"), dict)
    assert validate_line(_asked_of_size(cap + 1, unicode) + b"\n") == Problem(
        "", 0, "oversized"
    )


def test_newer_version_is_a_problem_and_never_valid():
    assert validate_line(encode(asked(v=2)), source="s", offset=9) == Problem(
        "s", 9, "newer_version"
    )
    # Nothing else is checked on a newer line: its fields may mean something else.
    assert validate_line(encode({"v": 7, "shape": "unknown"})) == Problem(
        "", 0, "newer_version"
    )
    for bad in (0, -1, 1.0, True, "1", None):
        assert validate_line(encode(asked(v=bad))) == Problem("", 0, "bad_version")
    assert validate_line(encode({"event": "asked"})) == Problem("", 0, "bad_version")


@pytest.mark.parametrize(
    ("raw", "reason"),
    [
        (b"", "not_json"),
        (b"{not json", "not_json"),
        (b"[1, 2]", "not_object"),
        (b'"text"', "not_object"),
        (b"\xff\xfe{}", "not_utf8"),
        (b'{"v": 1,\n"event": "asked"}', "embedded_newline"),
    ],
)
def test_malformed_lines_give_a_reason(raw, reason):
    assert validate_line(raw) == Problem("", 0, reason)


def test_envelope_checks():
    for key in ("event", "event_id", "ask_id", "at", "by"):
        line = asked()
        del line[key]
        assert validate_line(encode(line)) == Problem("", 0, f"missing_field:{key}")
    assert validate_line(encode(asked(at="2026-12-17T19:10:05+00:00"))) == Problem(
        "", 0, "bad_field:at"
    )
    assert validate_line(encode(asked(by=""))) == Problem("", 0, "bad_field:by")
    assert validate_line(encode(asked(event_id="answered:x"))) == Problem(
        "", 0, "bad_field:event_id"
    )
    assert validate_line(encode(asked(event_id="asked:other"))) == Problem(
        "", 0, "bad_field:event_id"
    )
    # ask_id is null only on repaired and on flagged torn_tail lines.
    assert validate_line(encode(asked(ask_id=None, event_id="asked:None"))) == Problem(
        "", 0, "bad_field:ask_id"
    )
    torn = envelope(
        "flagged",
        ask_id=None,
        reason="torn_tail",
        candidates=[],
        words=None,
        evidence=None,
        offset=40960,
        event_id="flagged:torn_tail:issue-989.jsonl:40960",
    )
    assert validate_line(encode(torn)) == torn
    not_torn = dict(torn, reason="hash_mismatch")
    assert validate_line(encode(not_torn)) == Problem("", 0, "bad_field:ask_id")


def test_closing_events_pin_channel_and_match():
    for event in ("withdrawn", "corrected"):
        line = copy.deepcopy(VALID[event])
        line["channel"] = "dashboard"
        assert validate_line(encode(line)) == Problem("", 0, "bad_field:channel")
    # A reserved channel on answered is schema-valid: the fold, not the schema, refuses it.
    dashboard = envelope("answered", **answer_fields(channel="dashboard"))
    assert validate_line(encode(dashboard)) == dashboard
    selection = envelope(
        "answered",
        **answer_fields(
            channel="selection",
            match="tool_result",
            evidence={"tool_use_id": "toolu_1", "transcript": TRANSCRIPT},
            selected_options=[0],
        ),
    )
    assert validate_line(encode(selection)) == selection
    assert isinstance(
        validate_line(
            encode(envelope("answered", **answer_fields(selected_options=[-1])))
        ),
        Problem,
    )
    assert isinstance(
        validate_line(encode(envelope("answered", **answer_fields(shared_span="yes")))),
        Problem,
    )


def test_booleans_are_not_integers():
    line = copy.deepcopy(VALID["decided"])
    line["tokens"] = True
    assert validate_line(encode(line)) == Problem("", 0, "bad_field:tokens")
    line = copy.deepcopy(VALID["repaired"])
    line["valid_bytes"] = False
    assert validate_line(encode(line)) == Problem("", 0, "bad_field:valid_bytes")


# ------------------------------------------------------------------ event ids

CASES = [
    ("asked", {"ask_id": ASK}, f"asked:{ASK}"),
    ("answered", {"ask_id": ASK, "ref": "d4e5"}, f"answered:{ASK}:d4e5"),
    (
        "answered",
        {"ask_id": TOOL_ASK, "ref": "tu:toolu_01"},
        f"answered:{TOOL_ASK}:tu:toolu_01",
    ),
    ("withdrawn", {"ask_id": ASK, "record_uuid": "f0e1"}, f"withdrawn:{ASK}:f0e1"),
    ("corrected", {"ask_id": ASK, "record_uuid": "a9b8"}, f"corrected:{ASK}:a9b8"),
    (
        "flagged",
        {"reason": "hash_mismatch", "ask_id": ASK, "ref": "d4e5"},
        f"flagged:hash_mismatch:{ASK}:d4e5",
    ),
    (
        "flagged",
        {"reason": "torn_tail", "ask_id": None, "source": "issue-989.jsonl", "ref": 0},
        "flagged:torn_tail:issue-989.jsonl:0",
    ),
    (
        "flagged",
        {"reason": "torn_tail", "source": "issue-989.jsonl", "ref": 40960},
        "flagged:torn_tail:issue-989.jsonl:40960",
    ),
    (
        "flagged",
        {"reason": "payload_conflict", "ask_id": ASK, "ref": HASH},
        f"flagged:payload_conflict:{ASK}:{HASH}",
    ),
    (
        "classified",
        {"ask_id": ASK, "taxonomy_version": "example-only/1"},
        f"classified:{ASK}:example-only/1",
    ),
    (
        "decided",
        {"ask_id": ASK, "pipeline": "quick", "config": "q1", "attempt": "a1"},
        f"decided:{ASK}:quick:q1:a1",
    ),
    (
        "repaired",
        {"source": "issue-989.jsonl", "time": "2026-12-17T21:15:00Z"},
        "repaired:issue-989.jsonl:2026-12-17T21:15:00Z",
    ),
    (
        "source_retired",
        {"ask_id": ASK, "source": "issue-989.jsonl"},
        f"source_retired:{ASK}:issue-989.jsonl",
    ),
]


@pytest.mark.parametrize(("event", "parts", "expected"), CASES)
def test_event_id_patterns(event, parts, expected):
    assert build_event_id(event, **parts) == expected
    assert build_event_id(event, **parts) == expected  # same inputs, same id


@pytest.mark.parametrize(("event", "parts", "expected"), CASES)
def test_event_id_missing_part_raises(event, parts, expected):
    del expected
    needed = (
        {"reason", "ref", "source" if parts.get("ask_id") is None else "ask_id"}
        if event == "flagged"
        else set(parts)
    )
    for name in sorted(needed):
        short = {k: v for k, v in parts.items() if k != name}
        with pytest.raises(ValueError):
            build_event_id(event, **short)
        with pytest.raises(ValueError):
            build_event_id(event, **{**parts, name: None})
        with pytest.raises(ValueError):
            build_event_id(event, **{**parts, name: ""})


def test_event_id_flagged_without_ask_or_source_and_unknown_event():
    with pytest.raises(ValueError):
        build_event_id("flagged", reason="torn_tail", ref=1)
    with pytest.raises(ValueError):
        build_event_id("brand_new", ask_id=ASK)


def test_repeated_observation_of_one_ask_gives_one_event_id():
    first = build_event_id("asked", ask_id=ASK)
    again = build_event_id("asked", ask_id=ASK)
    assert first == again == f"asked:{ASK}"
    # The id never depends on the observation time or on the question text.
    assert validate_line(encode(asked(at="2026-12-18T01:00:00Z")))["event_id"] == first
    assert validate_line(encode(asked(question="Other?")))["event_id"] == first


def test_evidence_ref_and_ids_match_the_lines_they_name():
    assert rec.evidence_ref({"record_uuid": "d4e5", "transcript": "t"}) == "d4e5"
    assert (
        rec.evidence_ref({"tool_use_id": "toolu_1", "transcript": "t"}) == "tu:toolu_1"
    )
    with pytest.raises(ValueError):
        rec.evidence_ref({"transcript": "t"})
    line = envelope(
        "answered",
        ask_id=TOOL_ASK,
        **answer_fields(
            channel="selection",
            match="tool_result",
            evidence={"tool_use_id": "toolu_1", "transcript": TRANSCRIPT},
        ),
    )
    line["event_id"] = build_event_id(
        "answered", ask_id=TOOL_ASK, ref=rec.evidence_ref(line["evidence"])
    )
    assert validate_line(encode(line)) == line
    assert line["event_id"] == f"answered:{TOOL_ASK}:tu:toolu_1"


# ===================================================================== the fold (Task 7)

T1 = "2026-12-17T19:08:02Z"
T2 = "2026-12-17T19:20:41Z"
W = "issue-989.jsonl"
COORD = "Coordinator.jsonl"


@pytest.fixture
def root(tmp_path: Path) -> Path:
    path = tmp_path / "worktrees"
    path.mkdir()
    assert (
        tmp_path.resolve() in path.resolve().parents
    )  # every writable root is temporary
    return path


def ask_event(n: int = 1, **over) -> dict:
    """An ``asked`` event of ask number ``n``; each ask has its own payload hash."""
    ask_id = ASK if n == 1 else f"ask1:6f1c2d40:rec:{n:08d}#0"
    line = asked(
        ask_id=ask_id,
        event_id=f"asked:{ask_id}",
        code=f"q-{n:06x}",
        kind="marker",
        question=f"Question {n}?",
        options=[],
        payload_hash=f"{n:064x}",
        asked_at="2026-12-17T19:00:00Z",
    )
    line.update(over)
    return line


def close_event(
    kind: str = "answered",
    ask_id: str = ASK,
    ref: str = "rec1",
    *,
    by: str | None = None,
    **fields,
) -> dict:
    """A closing event; a selection channel cites a tool use id, every other one a record."""
    channel = fields.get("channel", "chat")
    if channel == "selection":
        fields.setdefault("match", "tool_result")
        fields["evidence"] = {"tool_use_id": ref, "transcript": TRANSCRIPT}
        id_ref = f"tu:{ref}"
    else:
        fields["evidence"] = {"record_uuid": ref, "transcript": TRANSCRIPT}
        id_ref = ref
    if kind == "withdrawn":
        fields.setdefault("reason", "drop it")
    line = envelope(kind, ask_id, **answer_fields(**fields))
    if kind == "answered":
        line["event_id"] = build_event_id("answered", ask_id=ask_id, ref=id_ref)
    else:
        line["event_id"] = build_event_id(kind, ask_id=ask_id, record_uuid=ref)
    line["by"] = by or (
        "engine:asks" if channel == "selection" else "coordinator:COORD"
    )
    return line


def correction(
    corrects: str,
    ask_id: str = ASK,
    ref: str = "fix1",
    *,
    status: str = "answered",
    answer: str | None = "fixed",
    **over,
) -> dict:
    line = envelope(
        "corrected",
        ask_id,
        corrects=corrects,
        status=status,
        answer=answer,
        channel="chat",
        match="named_by_cli",
        evidence_at="2026-12-17T20:00:00Z",
        payload_hash=HASH,
        evidence={"record_uuid": ref, "transcript": TRANSCRIPT},
    )
    line["event_id"] = build_event_id("corrected", ask_id=ask_id, record_uuid=ref)
    line["by"] = "coordinator:COORD"
    line.update(over)
    return line


def write_source(root: Path, name: str, events: list[dict]) -> Path:
    path = root / name
    for event in events:
        assert append(path, event, by=event["by"]).ok
    assert root.resolve() in path.resolve().parents
    return path


def folded(root: Path, files: dict[str, list[dict]], registered=()) -> df.Fold:
    return df.fold(
        [
            (name, read_source(write_source(root, name, evs)))
            for name, evs in files.items()
        ],
        registered=registered,
    )


_folds = itertools.count()


def folded_c(
    root: Path, worker: list[dict], coordinator: list[dict], *, name: str = W
) -> df.Fold:
    """Fold a worker source ``name`` and the Coordinator's own ``Coordinator.jsonl`` in a fresh folder.

    A ``chat`` closer (an answer, a withdrawal, a correction) is released only when it is read from
    ``Coordinator.jsonl``, where the one writer puts it; the asks stay in the worker's source.
    """
    folder = root / f"f{next(_folds)}"
    folder.mkdir()
    return folded(folder, {name: worker, COORD: coordinator})


def names(fold: df.Fold, ask_id: str = ASK) -> list[str]:
    return [f.name for f in fold.flags if f.ask_id == ask_id]


def test_a_selection_answer_and_a_later_different_chat_answer_fold_to_the_first_plus_double_close(
    root,
):
    selection = close_event(
        ask_id=ASK,
        ref="toolu_9",
        channel="selection",
        answer="integration",
        evidence_at=T1,
    )
    chat = close_event(ref="rec_chat", answer="master", evidence_at=T2)
    out = folded(root, {W: [ask_event(), selection], COORD: [chat]})
    (done,) = out.resolved
    assert (done.status, done.answer, done.channel, done.source) == (
        "answered",
        "integration",
        "selection",
        W,
    )
    assert done.evidence == selection["evidence"]
    assert out.outstanding == []
    (flag,) = [f for f in out.flags if f.name == "double_close"]
    assert flag.detail == (selection["event_id"], chat["event_id"])
    assert out.rows[0].flags == ("double_close",)


def test_any_read_order_gives_byte_identical_output(root):
    selection = close_event(
        ref="toolu_9", channel="selection", answer="integration", evidence_at=T1
    )
    chat = close_event(ref="rec_chat", answer="master", evidence_at=T2)
    sources = [
        (W, read_source(write_source(root, W, [ask_event(), ask_event(2), selection]))),
        (COORD, read_source(write_source(root, COORD, [chat]))),
        (
            "issue-1.jsonl",
            read_source(write_source(root, "issue-1.jsonl", [ask_event(3)])),
        ),
    ]
    outputs = {df.fold(order).to_json() for order in itertools.permutations(sources)}
    assert len(outputs) == 1
    data = json.loads(outputs.pop())
    assert [r["ask_id"] for r in data["rows"]] == sorted(
        r["ask_id"] for r in data["rows"]
    )
    assert data["complete"] is True


def test_equal_times_resolve_by_channel_rank_then_source_then_offset(root):
    # The chat answer sits in the source that sorts first; the channel rank still decides.
    chat = close_event(ref="c1", answer="chat words", evidence_at=T1)
    selection = close_event(
        ref="t1", channel="selection", answer="picked", evidence_at=T1
    )
    out = folded(root, {COORD: [chat], "Z.jsonl": [ask_event(), selection]})
    assert [r.answer for r in out.resolved] == ["picked"]
    # Same time, same channel: the source name decides, then the byte offset.
    one = close_event(ref="t3", channel="selection", answer="from Z", evidence_at=T1)
    two = close_event(ref="t4", channel="selection", answer="from A", evidence_at=T1)
    out = folded(root, {"Z2.jsonl": [one], "A2.jsonl": [two, ask_event()]})
    assert out.resolved[0].answer == "from A"
    first = close_event(ref="c3", answer="first line", evidence_at=T1)
    second = close_event(ref="c4", answer="second line", evidence_at=T1)
    out = folded_c(root, [ask_event()], [first, second])
    assert out.resolved[0].answer == "first line"
    assert [f.name for f in out.flags] == ["double_close"]
    assert out.flags[0].detail == (first["event_id"], second["event_id"])


def test_closing_order_key_puts_a_missing_time_last_and_ranks_the_channels():
    key = df.closing_order_key
    assert key({"evidence_at": T1, "channel": "chat"}) < key(
        {"evidence_at": T2, "channel": "chat"}
    )
    assert key({"evidence_at": T2, "channel": "chat"}) < key(
        {"evidence_at": None, "channel": "selection"}
    )
    ranks = [
        key({"evidence_at": T1, "channel": c})
        for c in ("selection", "chat", "relay", "dashboard")
    ]
    assert ranks == sorted(ranks)
    assert key({"evidence_at": T1, "channel": "chat"}, "a", 9) < key(
        {"evidence_at": T1, "channel": "chat"}, "b", 0
    )
    assert key({"evidence_at": T1, "channel": "chat"}, "a", 1) < key(
        {"evidence_at": T1, "channel": "chat"}, "a", 2
    )


def test_the_same_text_twice_gives_no_flag(root):
    one = close_event(ref="c1", answer="approved", evidence_at=T1)
    two = close_event(ref="c2", answer="approved", evidence_at=T2)
    out = folded_c(root, [ask_event()], [one, two])
    assert out.flags == []
    assert out.rows[0].flags == ()
    assert len(out.resolved) == 1
    assert out.resolved[0].event_id == one["event_id"]


def test_an_answer_then_a_withdrawal_is_a_double_close_and_the_first_stays(root):
    answer = close_event(ref="c1", answer="approved", evidence_at=T1)
    withdrawal = close_event("withdrawn", ref="c2", answer="drop it", evidence_at=T2)
    out = folded_c(root, [ask_event()], [answer, withdrawal])
    assert out.resolved[0].status == "answered"
    assert names(out) == ["double_close"]
    # In the other order the withdrawal is first: the entry is withdrawn, never answered.
    earlier = close_event("withdrawn", ref="c3", answer="drop it", evidence_at=T1)
    later = close_event(ref="c4", answer="approved", evidence_at=T2)
    out = folded_c(root, [ask_event()], [earlier, later])
    assert [r.status for r in out.resolved] == ["withdrawn"]
    assert out.resolved[0].seconds is None and out.resolved[0].seconds_reason is None
    assert names(out) == ["double_close"]


def test_an_owner_correction_settles_a_double_close_and_changes_the_answer(root):
    one = close_event(ref="c1", answer="yes", evidence_at=T1)
    two = close_event(ref="c2", answer="no", evidence_at=T2)
    fix = correction(one["event_id"], answer="no, keep the branch")
    out = folded_c(root, [ask_event()], [one, two, fix])
    assert out.flags == []
    (done,) = out.resolved
    assert (done.answer, done.via, done.event_id) == (
        "no, keep the branch",
        "corrected",
        fix["event_id"],
    )
    # Naming the other event of the conflict settles it as well; the corrected event stays history.
    out = folded_c(
        root,
        [ask_event()],
        [one, two, correction(two["event_id"], status="withdrawn", answer="gone")],
    )
    assert [(r.status, r.via) for r in out.resolved] == [("withdrawn", "corrected")]
    assert out.flags == []


def test_a_correction_can_reopen_an_entry_and_one_that_names_nothing_is_ignored(root):
    answer = close_event(ref="c1", answer="yes", evidence_at=T1)
    reopen = correction(answer["event_id"], status="open", answer=None)
    out = folded_c(root, [ask_event()], [answer, reopen])
    assert [r.ask_id for r in out.outstanding] == [ASK]
    assert out.resolved == []
    ghost = correction("answered:no:such:event", ref="fix2")
    out = folded_c(root, [ask_event()], [answer, ghost])
    assert [r.answer for r in out.resolved] == [
        "yes"
    ]  # the ignored correction changed nothing
    (flag,) = out.flags
    assert (flag.name, flag.detail) == ("invalid_close", (ghost["event_id"],))
    # A correction cannot close an entry that nobody closed.
    out = folded_c(root, [ask_event()], [correction("answered:x:y", ref="fix3")])
    assert out.resolved == [] and [r.ask_id for r in out.outstanding] == [ASK]


def test_a_correction_may_correct_an_earlier_correction(root):
    answer = close_event(ref="c1", answer="yes", evidence_at=T1)
    first = correction(
        answer["event_id"], ref="f1", answer="maybe", evidence_at="2026-12-17T20:00:00Z"
    )
    second = correction(
        first["event_id"], ref="f2", answer="no", evidence_at="2026-12-17T20:10:00Z"
    )
    out = folded_c(root, [ask_event()], [answer, second, first])
    assert [r.answer for r in out.resolved] == ["no"]
    assert out.flags == []


@pytest.mark.parametrize(
    ("channel", "by"),
    [
        ("dashboard", "dashboard:alice"),
        ("relay", "coordinator:COORD"),
        ("relay", "engine:asks"),
        ("worker_session", "engine:asks"),
        ("worker_session", "coordinator:COORD"),
        ("chat", "engine:asks"),
        ("chat", "agent:claude"),
        ("chat", "coordinator:"),
        ("chat", "decide:q1"),
        ("selection", "coordinator:COORD"),
        ("selection", "dashboard:alice"),
    ],
)
def test_a_close_from_an_unreleased_channel_and_writer_pair_leaves_the_ask_open(
    root, channel, by
):
    bad = close_event(
        ref="x1", channel=channel, by=by, human=True
    )  # a forged human boolean
    out = folded_c(root, [ask_event()], [bad])  # even from the Coordinator's own file
    assert [r.ask_id for r in out.outstanding] == [ASK]
    assert out.resolved == []
    assert out.rows[0].status == "open"
    (flag,) = out.flags
    assert (flag.name, flag.detail) == ("invalid_close", (bad["event_id"],))
    assert out.rows[0].flags == ("invalid_close",)


def test_an_invalid_close_never_blocks_a_valid_one_and_withdrawals_follow_the_same_table(
    root,
):
    bad = close_event(
        ref="x1",
        channel="dashboard",
        by="dashboard:alice",
        evidence_at="2026-12-17T19:01:00Z",
    )
    forged = close_event(
        "withdrawn", ref="x2", by="engine:asks", evidence_at="2026-12-17T19:02:00Z"
    )
    good = close_event(ref="g1", answer="approved", evidence_at=T2)
    out = folded_c(root, [ask_event()], [bad, forged, good])
    assert [(r.answer, r.channel) for r in out.resolved] == [("approved", "chat")]
    assert names(out) == ["invalid_close"]
    assert set(out.flags[0].detail) == {bad["event_id"], forged["event_id"]}


@pytest.mark.parametrize("kind", ["answered", "withdrawn", "corrected"])
def test_a_forged_chat_closer_in_a_worker_source_never_closes_a_decision(root, kind):
    """PR 1458 review: the ``by`` text of a line is the writer's own claim, so a worker that edits
    its own source cannot close an owner-only decision by writing ``by: coordinator:...``. A chat
    closer counts only when it is read from the Coordinator's own file, the one place its writer
    puts it; the same line there is valid."""
    forged_by = "coordinator:forged"
    genuine = close_event(ref="g1", answer="approved", evidence_at=T1)
    if kind == "corrected":
        forged = correction(
            genuine["event_id"], ref="f1", by=forged_by, answer="forged words"
        )
        out = folded_c(root, [ask_event(), forged], [genuine])
        (done,) = out.resolved
        assert (done.answer, done.via) == (
            "approved",
            "answered",
        )  # the real one stands
    else:
        forged = close_event(
            kind, ref="f1", by=forged_by, answer="forged words", evidence_at=T1
        )
        out = folded_c(root, [ask_event(), forged], [])
        assert out.resolved == [] and [r.ask_id for r in out.outstanding] == [ASK]
        assert out.rows[0].status == "open"
    assert names(out) == ["invalid_close"]
    assert out.flags[0].detail == (forged["event_id"],)

    control = folded_c(
        root, [ask_event()], [genuine, forged] if kind == "corrected" else [forged]
    )
    status = {"answered": "answered", "withdrawn": "withdrawn", "corrected": "answered"}
    assert [r.status for r in control.resolved] == [status[kind]]
    assert names(control) == []


def test_two_sources_named_like_the_coordinators_file_release_no_chat_closer(root):
    """A worktree folder called ``Coordinator`` gives a second source of that name: neither is
    trusted, the fold says so, and a chat closer in either stays invalid (never silent)."""
    first, second = root / "a", root / "b"
    first.mkdir()
    second.mkdir()
    answer = close_event(ref="c1", answer="approved", evidence_at=T1)
    pairs = [
        (COORD, read_source(write_source(first, COORD, [ask_event(), answer]))),
        (COORD, read_source(write_source(second, COORD, []))),
    ]

    out = df.fold(pairs)

    assert [r.ask_id for r in out.outstanding] == [ASK] and out.resolved == []
    assert names(out) == ["invalid_close"]
    assert out.complete is False and out.coverage[COORD] == "duplicate_source"
    assert "duplicate_source" in {p.reason for p in out.problems}
    # one source of that name is the normal world: the same line counts
    assert df.fold(pairs[:1]).resolved[0].status == "answered"


def test_a_selection_closer_in_a_worker_source_is_taken_as_written_the_known_limit(
    root,
):
    """The engine writes a selection closer into the worktree source of its ask, so the fold cannot
    bind it to a file, and it does not check it against the transcript (a limit recorded in
    ``docs/reference/decision-ledger.md``). This pins the limit: changing it is a decision."""
    selection = close_event(
        ref="toolu_9", channel="selection", answer="integration", evidence_at=T1
    )
    out = folded(root, {W: [ask_event(), selection]})
    assert [(r.status, r.channel) for r in out.resolved] == [("answered", "selection")]
    assert out.outstanding == [] and out.flags == []


def test_the_dashboard_and_worker_session_rows_open_only_with_their_constants(
    root, monkeypatch
):
    dash = close_event(
        ref="d1", channel="dashboard", by="dashboard:alice", answer="yes"
    )
    session = close_event(
        ref="s1",
        ask_id=ask_event(2)["ask_id"],
        channel="worker_session",
        by="engine:asks",
        answer="yes",
    )
    events = {W: [ask_event(), ask_event(2), dash, session]}
    assert folded(root, events).resolved == []
    monkeypatch.setattr(rec, "DASHBOARD_ANSWERS_RELEASED", True)
    monkeypatch.setattr(rec, "WORKER_SESSION_CLOSURE_RELEASED", True)
    out = folded(root, {"W6.jsonl": events[W]})
    assert sorted(r.channel for r in out.resolved) == ["dashboard", "worker_session"]
    relay = close_event(ref="r1", channel="relay", by="coordinator:COORD")
    assert (
        folded(root, {"W7.jsonl": [ask_event(), relay]}).resolved == []
    )  # relay has no writer


def test_a_closing_event_with_no_asked_line_is_missing_evidence_and_is_resolved_history(
    root,
):
    answer = close_event(ref="c1", answer="approved", evidence_at=T1)
    out = folded(root, {COORD: [answer]})
    assert out.outstanding == []
    (done,) = out.resolved
    assert (done.answer, done.channel, done.source, done.offset) == (
        "approved",
        "chat",
        COORD,
        0,
    )
    assert done.asked_at is None and done.seconds_reason == "asked_at_missing"
    assert out.rows[0].flags == ("missing_evidence",)
    assert out.rows[0].question is None


def test_the_answer_lives_only_in_resolved_history_never_in_the_outstanding_rows(root):
    answer = close_event(ref="c1", answer="approved", evidence_at=T1)
    out = folded_c(root, [ask_event(), ask_event(2)], [answer])
    assert [r.ask_id for r in out.outstanding] == [ask_event(2)["ask_id"]]
    fields = {f.name for f in dataclasses.fields(df.Row)}
    assert not fields & {"answer", "channel", "by", "evidence", "evidence_at", "offset"}
    row_text = json.dumps([dataclasses.asdict(r) for r in out.outstanding])
    assert "approved" not in row_text
    assert out.resolved[0].evidence == answer["evidence"]


@pytest.mark.parametrize(
    ("asked_at", "evidence_at", "seconds", "reason"),
    [
        ("2026-12-17T19:07:30Z", "2026-12-17T19:20:41Z", 791, None),
        ("2026-12-17T19:07:30Z", "2026-12-17T19:07:30Z", 0, None),
        (None, "2026-12-17T19:20:41Z", None, "asked_at_missing"),
        ("2026-12-17T19:07:30Z", None, None, "evidence_at_missing"),
        (None, None, None, "asked_at_missing"),
        ("2026-12-17T19:30:00Z", "2026-12-17T19:20:41Z", None, "negative"),
    ],
)
def test_time_to_answer_is_the_evidence_time_minus_the_ask_time_or_null_with_a_reason(
    root, asked_at, evidence_at, seconds, reason
):
    answer = close_event(ref="c1", answer="approved", evidence_at=evidence_at)
    out = folded_c(root, [ask_event(asked_at=asked_at)], [answer])
    (done,) = out.resolved
    assert df.time_to_answer(done) == (seconds, reason)
    assert (done.seconds, done.seconds_reason) == (seconds, reason)
    assert ("no_evidence_time" in names(out)) == (evidence_at is None)


def test_time_to_answer_is_null_without_a_reason_while_open_or_withdrawn():
    class Entry:
        asked_at = "2026-12-17T19:07:30Z"
        evidence_at = "2026-12-17T19:20:41Z"

    for status in ("open", "withdrawn"):
        entry = Entry()
        entry.status = status
        assert df.time_to_answer(entry) == (None, None)


def test_a_closing_event_without_a_time_sorts_last_and_adds_no_evidence_time(root):
    undated = close_event(ref="c1", answer="no date", evidence_at=None)
    dated = close_event(ref="c2", answer="dated", evidence_at=T2)
    out = folded_c(root, [ask_event()], [undated, dated])
    assert out.resolved[0].answer == "dated"
    assert sorted(names(out)) == ["double_close", "no_evidence_time"]
    only = folded_c(root, [ask_event()], [undated])
    assert only.resolved[0].answer == "no date" and names(only) == ["no_evidence_time"]


def test_two_open_asks_with_one_payload_hash_in_one_source_are_possible_duplicates(
    root,
):
    other = ask_event(2, payload_hash=ask_event()["payload_hash"])
    out = folded(
        root,
        {
            W: [ask_event(), other],
            "issue-2.jsonl": [ask_event(3, payload_hash=ask_event()["payload_hash"])],
        },
    )
    dup = [f for f in out.flags if f.name == "possible_duplicate"]
    assert sorted(f.ask_id for f in dup) == sorted([ASK, other["ask_id"]])
    assert all(f.detail == tuple(sorted([ASK, other["ask_id"]])) for f in dup)
    # Once one of them is answered the pair is no longer open: no flag.
    answered = close_event(ref="c1", answer="approved", evidence_at=T1)
    out = folded_c(root, [ask_event(), other], [answered])
    assert out.flags == []


def test_annotations_and_unknown_events_never_change_status(root):
    extras = [
        envelope(
            "flagged",
            reason="hash_mismatch",
            candidates=[ASK],
            words="approved",
            evidence=RECORD_EVIDENCE,
            event_id=f"flagged:hash_mismatch:{ASK}:d4e5f6a7",
        ),
        envelope(
            "classified",
            category="a",
            complexity="b",
            taxonomy_version="t/1",
            event_id=f"classified:{ASK}:t/1",
        ),
        envelope(
            "decided",
            pipeline="quick",
            config="q1",
            attempt="a1",
            answer="approve",
            tokens=1,
            seconds=1.0,
            result_ref=None,
            status="succeeded",
            event_id=f"decided:{ASK}:quick:q1:a1",
            by="decide:q1",
        ),
        envelope(
            "source_retired",
            source=W,
            retired_at=AT,
            event_id=f"source_retired:{ASK}:{W}",
            by="retire",
        ),
        envelope(
            "repaired",
            ask_id=None,
            source=W,
            evidence_copy="/x",
            valid_bytes=0,
            event_id="repaired:issue-989.jsonl:t",
            by="repair",
        ),
        envelope(
            "brand_new", answer="approved", channel="chat", event_id="brand_new:1"
        ),
    ]
    out = folded(root, {W: [ask_event(), *extras]})
    assert [r.ask_id for r in out.outstanding] == [ASK]
    assert out.resolved == [] and out.flags == []


def test_a_source_that_is_registered_but_not_read_is_missing_evidence_never_empty(root):
    present = Source("issue-989", root / "issue-989")
    absent = Source("issue-1", root / "issue-1")
    out = df.fold([(W, ReadResult())], registered=[present, absent])
    assert out.complete is False
    assert out.coverage == {W: "ok", "issue-1.jsonl": "missing_source"}
    assert [(p.source, p.reason) for p in out.problems] == [
        ("issue-1.jsonl", "missing_source")
    ]
    assert df.fold([(W, ReadResult())], registered=[present]).complete is True


def test_damage_makes_the_fold_incomplete_but_the_good_rows_stay(root):
    path = write_source(root, W, [ask_event()])
    with open(path, "ab") as handle:
        handle.write(b"this is not json\n")
    out = df.fold([(W, read_source(path))])
    assert [r.ask_id for r in out.outstanding] == [ASK]
    assert out.complete is False and out.coverage == {W: "damaged"}
    assert [p.reason for p in out.problems] == ["not_json"]


def test_a_torn_tail_that_a_flag_acknowledges_is_not_damage(root):
    path = write_source(root, W, [ask_event()])
    with open(path, "ab") as handle:
        handle.write(b'{"v":1,"event":"answ')  # a fragment with no LF
    assert append(path, ask_event(2), by="engine:asks").ok  # LF, torn_tail flag, event
    out = df.fold([(W, read_source(path))])
    assert out.complete is True and out.coverage == {W: "ok"}
    assert len(out.rows) == 2


def test_a_newer_version_line_is_counted_and_makes_the_fold_incomplete(root):
    path = write_source(root, W, [ask_event()])
    with open(path, "ab") as handle:
        handle.write(b'{"v":2,"event":"asked"}\n')
    out = df.fold([(W, read_source(path))])
    assert (out.skipped_newer, out.complete, out.coverage) == (
        1,
        False,
        {W: "newer_version"},
    )
    assert out.problems == []


def test_a_file_level_problem_is_the_coverage_label(root):
    broken = ReadResult(
        problems=[Problem("/x/issue-989.jsonl", -1, "unreadable:EACCES")]
    )
    out = df.fold([(W, broken)])
    assert out.coverage == {W: "unreadable:EACCES"} and out.complete is False
    assert [p.reason for p in out.problems] == ["unreadable:EACCES"]


def deep_damaged_line() -> bytes:
    """A line nested far past any parser's depth that still holds the text ``"repaired"``."""
    depth = 100_000
    return b"[" * depth + b'"repaired"' + b"]" * depth


def test_a_deeply_nested_damaged_line_is_skipped_by_the_repair_event_scan():
    readable = b'{"event": "repaired", "event_id": "r1"}\n'

    # the damaged line is skipped and the readable repair line after it still counts
    assert _repaired_ids(deep_damaged_line() + b"\n" + readable) == {"r1"}
    # a damaged line with no readable line behind it gives nothing
    assert _repaired_ids(deep_damaged_line() + b"\n") == set()
    # the behavior for a readable repair line alone is unchanged
    assert _repaired_ids(readable) == {"r1"}


COPY_NOW = datetime(2026, 12, 18, 10, 15, tzinfo=timezone.utc)
FIRST_LINE = b'{"v": 1, "event": "asked"}\n'
# a mirror that is not a byte prefix of any source below
OLD_MIRROR = FIRST_LINE + b'{"event_id": "m2"}\n'


def mirror_scene(tmp_path: Path, source_bytes: bytes) -> tuple[Source, Checkout]:
    """A source holding ``source_bytes`` and a Coordinator mirror that is not a prefix of it."""
    source = Source("issue-989", tmp_path / "issue-989")
    coordinator = Checkout(tmp_path / "Coordinator")
    source.path.parent.mkdir(parents=True)
    coordinator.folder.mkdir(parents=True)
    source.path.write_bytes(source_bytes)
    (coordinator.folder / "issue-989.jsonl").write_bytes(OLD_MIRROR)
    return source, coordinator


def test_a_deeply_nested_damaged_line_does_not_stop_the_copy_that_keeps_a_diverged_mirror(
    tmp_path,
):
    source, coordinator = mirror_scene(
        tmp_path, FIRST_LINE + deep_damaged_line() + b"\n"
    )

    result = copy_mirror(source, coordinator, lambda: 100.0, now=COPY_NOW)

    assert (result.status, result.reason) == ("diverged", "mirror_diverged")
    assert (coordinator.folder / "issue-989.jsonl").read_bytes() == OLD_MIRROR
    assert list(coordinator.folder.glob("issue-989.diverged-*")) == []


def test_a_readable_repair_event_after_a_deeply_nested_damaged_line_still_renames_and_recopies(
    tmp_path,
):
    repair = b'{"event": "repaired", "event_id": "repaired:issue-989.jsonl:later"}\n'
    committed = FIRST_LINE + deep_damaged_line() + b"\n" + repair
    source, coordinator = mirror_scene(tmp_path, committed)

    result = copy_mirror(source, coordinator, lambda: 100.0, now=COPY_NOW)

    renamed = coordinator.folder / "issue-989.diverged-20261218T101500Z.jsonl"
    assert (result.status, result.renamed) == ("copied", renamed)
    assert renamed.read_bytes() == OLD_MIRROR
    assert (coordinator.folder / "issue-989.jsonl").read_bytes() == committed


# --- the creation marker of the Coordinator ledger (issue 1558) --------------------------------
#
# The conftest of this folder points XDG_STATE_HOME at a folder under ``tmp_path``, so the markers
# these tests write never reach the real home.


def marker_event(n: int = 0) -> dict:
    ask_id = f"ask1:6f1c2d40:rec:00000000-0000-4000-8000-{n:012d}#0"
    fields = {"kind": "marker", "question": "Which branch?", "options": []}
    return {
        "event": "asked",
        "event_id": build_event_id("asked", ask_id=ask_id),
        "ask_id": ask_id,
        "code": f"q-{n:06x}",
        "worktree": "issue-989",
        "session": "6f1c2d40",
        "run": None,
        "dispatch": None,
        **fields,
        "payload_hash": payload_hash(fields),
        "asked_at": AT,
        "at": AT,
    }


def coordinator_ledger(tmp_path: Path, name: str = "Coordinator.jsonl") -> Path:
    path = tmp_path / "coordinator" / ".dev" / "decisions" / name
    assert tmp_path.resolve() in path.resolve().parents
    return path


def write_through_append(source: Path) -> None:
    assert append(source, marker_event(0), by="engine:asks").status == "appended"


def write_through_put(source: Path) -> None:
    source.parent.mkdir(parents=True, exist_ok=True)
    assert _put(source, marker_event(0), "engine:asks").status == "appended"


def write_through_batch(source: Path) -> None:
    [result] = _append_batch(source, [marker_event(0)], 5.0)
    assert result.status == "appended"


WRITERS = [write_through_append, write_through_put, write_through_batch]


def test_the_marker_lives_outside_the_checkout_and_is_a_file_per_ledger_path(tmp_path):
    ledger = coordinator_ledger(tmp_path)
    home = tmp_path / "own-home"
    marker = created_marker(ledger, home)
    assert marker.parent == home / "superclaude" / "decisions-created"
    assert marker.suffix == ".json"
    assert tmp_path / "coordinator" not in marker.parents
    assert created_marker(ledger, home) == marker
    assert created_marker(coordinator_ledger(tmp_path, "other.jsonl"), home) != marker
    assert not was_created(ledger, home)
    mark_created(ledger, home)
    assert was_created(ledger, home)
    assert json.loads(marker.read_text())["ledger"] == str(ledger.resolve())


def test_a_marker_is_private_and_a_second_mark_leaves_it_unchanged(tmp_path):
    ledger = coordinator_ledger(tmp_path)
    home = tmp_path / "own-home"
    mark_created(ledger, home)
    marker = created_marker(ledger, home)
    first = marker.read_bytes()
    assert marker.stat().st_mode & 0o777 == 0o600
    assert marker.parent.stat().st_mode & 0o777 == 0o700
    mark_created(ledger, home)
    assert marker.read_bytes() == first


def test_a_marker_syncs_its_folder_and_the_folders_above_it_after_the_rename(
    tmp_path, monkeypatch
):
    ledger = coordinator_ledger(tmp_path)
    home = tmp_path / "own-home"
    marker = created_marker(ledger, home)
    synced = []

    def record(folder):
        assert marker.exists()  # the rename is done before any folder is synced
        synced.append(folder)

    monkeypatch.setattr(ds, "_fsync_dir", record)
    # the state home itself does not exist yet: its parent holds the new entry, so it is synced too
    mark_created(ledger, home)
    assert synced == [marker.parent, marker.parent.parent, home, tmp_path]
    mark_created(ledger, home)  # an existing marker is left alone, nothing more to sync
    assert len(synced) == 4


def test_a_marker_in_an_existing_state_home_syncs_only_what_it_made(
    tmp_path, monkeypatch
):
    ledger = coordinator_ledger(tmp_path)
    home = tmp_path / "own-home"
    home.mkdir()
    marker = created_marker(ledger, home)
    synced = []
    monkeypatch.setattr(ds, "_fsync_dir", synced.append)
    mark_created(ledger, home)
    assert synced == [marker.parent, marker.parent.parent, home]
    other = coordinator_ledger(tmp_path, "other.jsonl")
    synced.clear()
    mark_created(other, home)  # every folder exists now: only the marker folder
    assert synced == [created_marker(other, home).parent]


def test_a_failed_folder_sync_is_retried_by_the_next_mark(tmp_path, monkeypatch):
    ledger = coordinator_ledger(tmp_path)
    home = tmp_path / "own-home"  # not there yet: the first call makes three folders
    marker = created_marker(ledger, home)
    synced = []
    calls = 0

    def fail_once(folder):
        nonlocal calls
        calls += 1
        if calls == 1:
            raise OSError(5, "folder sync failed")
        synced.append(folder)

    monkeypatch.setattr(ds, "_fsync_dir", fail_once)
    with pytest.raises(OSError):
        mark_created(ledger, home)
    assert was_created(ledger, home)  # visible although nothing was synced
    first = marker.read_bytes()
    mark_created(ledger, home)  # owes every sync of the first call (issue 1641)
    assert synced == [marker.parent, marker.parent.parent, home, tmp_path]
    assert marker.read_bytes() == first
    assert not list(marker.parent.glob("*.unsynced"))
    mark_created(ledger, home)
    assert len(synced) == 4  # nothing is owed any more


def test_an_unreadable_note_syncs_every_folder_above_the_marker(tmp_path, monkeypatch):
    ledger = coordinator_ledger(tmp_path)
    home = tmp_path / "own-home"
    marker = created_marker(ledger, home)
    note = marker.with_suffix(".unsynced")
    synced = []

    def refuse(folder):
        raise OSError(5, "folder sync failed")

    monkeypatch.setattr(ds, "_fsync_dir", refuse)
    with pytest.raises(OSError):
        mark_created(ledger, home)
    assert note.exists()
    monkeypatch.setattr(ds, "_fsync_dir", synced.append)
    read_bytes = Path.read_bytes

    def unreadable(path):
        if path == note:
            raise PermissionError(13, "permission denied")
        return read_bytes(path)

    marker.unlink()
    monkeypatch.setattr(Path, "read_bytes", unreadable)
    # the note never becomes readable: the owed syncs must not wait for it
    mark_created(ledger, home)
    assert was_created(ledger, home)
    assert synced == [marker.parent, *marker.parent.parents]
    assert not note.exists()
    mark_created(ledger, home)
    assert len(synced) == len(
        [marker.parent, *marker.parent.parents]
    )  # nothing is owed


@pytest.mark.parametrize(
    "junk",
    [
        b"\xff not json",
        b"[" * 100_000,
        b"[]",
        b'{"folders": []}',
        b'{"folders": [7]}',
        b'{"folders": ["/somewhere/else"]}',
        b'{"folders": "/"}',
        b'{"folders": ["/"]}',
    ],
    ids=["bytes", "deep", "list", "empty", "number", "outside", "string", "root-only"],
)
def test_a_junk_note_never_fails_the_append(tmp_path, monkeypatch, junk):
    ledger = coordinator_ledger(tmp_path)
    marker = created_marker(ledger)
    note = marker.with_suffix(".unsynced")
    note.parent.mkdir(parents=True)
    note.write_bytes(junk)
    synced = []
    fsync_dir = ds._fsync_dir

    def record(folder):
        synced.append(folder)
        fsync_dir(folder)

    monkeypatch.setattr(ds, "_fsync_dir", record)
    assert append(ledger, marker_event(0), by="engine:asks").status == "appended"
    assert was_created(ledger) and not note.exists()
    # junk says nothing about what is owed, so every folder above the marker is synced
    above = [marker.parent, *marker.parent.parents]
    assert (
        synced[: len(above)] == above
    )  # the append syncs the ledger folder after them


def test_an_unreadable_marker_still_counts_as_created(tmp_path):
    ledger = coordinator_ledger(tmp_path)
    home = tmp_path / "own-home"
    mark_created(ledger, home)
    created_marker(ledger, home).chmod(0)
    assert was_created(ledger, home)


@pytest.mark.parametrize("write", WRITERS, ids=lambda w: w.__name__)
def test_every_writer_marks_a_coordinator_ledger_and_not_a_worker_ledger(
    tmp_path, write
):
    ledger = coordinator_ledger(tmp_path)
    worker = coordinator_ledger(tmp_path, "issue-989.jsonl")
    assert not was_created(ledger)
    write(worker)
    assert not was_created(worker) and not was_created(ledger)
    assert not (created_marker(worker).parent).exists()
    write(ledger)
    assert was_created(ledger) and ledger.exists()
    shutil.rmtree(ledger.parent)  # deleting the checkout's folder keeps the marker
    assert was_created(ledger) and not ledger.exists()


def test_a_second_append_leaves_the_marker_unchanged_and_an_unmarked_ledger_gains_one(
    tmp_path,
):
    ledger = coordinator_ledger(tmp_path)
    write_through_append(ledger)
    marker = created_marker(ledger)
    first = marker.read_bytes()
    assert append(ledger, marker_event(1), by="engine:asks").status == "appended"
    assert marker.read_bytes() == first
    marker.unlink()  # an existing ledger written before the marker existed
    assert not was_created(ledger)
    assert append(ledger, marker_event(2), by="engine:asks").status == "appended"
    assert was_created(ledger)


def test_a_marker_that_cannot_be_written_never_fails_the_append(tmp_path, monkeypatch):
    ledger = coordinator_ledger(tmp_path)

    def refuse(path, data):
        raise OSError(28, "no space left")

    with monkeypatch.context() as patched:
        patched.setattr(ds, "write_atomic", refuse)
        result = append(ledger, marker_event(0), by="engine:asks")
        assert result.status == "appended" and result.ok
        assert len(read_source(ledger).events) == 1
        assert not was_created(ledger)
    assert append(ledger, marker_event(1), by="engine:asks").status == "appended"
    assert was_created(ledger)  # the next append writes the marker


def test_a_marker_folder_sync_failure_never_fails_the_append_and_the_next_append_retries(
    tmp_path, monkeypatch
):
    ledger = coordinator_ledger(tmp_path)
    state_home = tmp_path / "state-home"  # the state home of tests/asks/conftest.py
    fsync_dir = ds._fsync_dir
    synced = []

    def marker_side_fails(folder):
        # only the marker's folders fail: the ledger's own folder is really synced
        if folder == tmp_path or state_home in (folder, *folder.parents):
            raise OSError(5, "folder sync failed")
        fsync_dir(folder)

    def record(folder):
        synced.append(folder)
        fsync_dir(folder)

    with monkeypatch.context() as patched:
        patched.setattr(ds, "_fsync_dir", marker_side_fails)
        result = append(ledger, marker_event(0), by="engine:asks")
        assert result.status == "appended" and result.ok
        assert len(read_source(ledger).events) == 1
        assert was_created(ledger)
    monkeypatch.setattr(ds, "_fsync_dir", record)
    assert append(ledger, marker_event(1), by="engine:asks").status == "appended"
    # the retry ran through the append path, up to the parent of the state home
    assert {created_marker(ledger).parent, tmp_path} <= set(synced)
    synced.clear()
    assert append(ledger, marker_event(2), by="engine:asks").status == "appended"
    assert not [f for f in synced if state_home in (f, *f.parents)]


# --- ``asks create-ledger`` (issue 1558) ---------------------------------------------------------


class Scene:
    """A main checkout and a Coordinator checkout whose lookups are answered by a fake runner."""

    def __init__(self, tmp_path: Path, monkeypatch):
        self.base = tmp_path / "repo"
        self.main = self.base / "main"
        self.coord = self.base / "Coordinator"
        for folder in (self.main, self.coord):
            folder.mkdir(parents=True)
        assert tmp_path.resolve() in self.coord.resolve().parents
        runner = FakeGit(porcelain((self.main, "master"), (self.coord, "Coordinator")))
        monkeypatch.setattr(ds, "default_git_runner", runner)
        monkeypatch.chdir(self.coord)
        self.monkeypatch = monkeypatch

    @property
    def ledger(self) -> Path:
        return self.coord / ".dev" / "decisions" / "Coordinator.jsonl"

    def create(self):
        return CliRunner().invoke(asks_group, ["create-ledger"])

    def outstanding(self, *args: str):
        return CliRunner().invoke(asks_group, ["outstanding", *args])


@pytest.fixture
def scene(tmp_path, monkeypatch) -> Scene:
    return Scene(tmp_path, monkeypatch)


def said(result) -> dict:
    lines = result.output.splitlines()
    assert len(lines) == 1, result.output  # one JSON line
    return json.loads(lines[0])


def test_create_ledger_twice_creates_then_finds_an_empty_private_ledger(scene):
    first = scene.create()
    assert first.exit_code == 0
    out = said(first)
    assert out["status"] == "created" and out["ledger"] == str(scene.ledger)
    assert out["marker"] == str(created_marker(scene.ledger))
    assert scene.ledger.read_bytes() == b""
    assert scene.ledger.stat().st_mode & 0o777 == 0o600
    assert scene.ledger.parent.stat().st_mode & 0o777 == 0o700
    assert was_created(scene.ledger)
    marker = created_marker(scene.ledger).read_bytes()

    second = scene.create()
    assert second.exit_code == 0 and said(second)["status"] == "exists"
    assert scene.ledger.read_bytes() == b""
    assert created_marker(scene.ledger).read_bytes() == marker


def test_create_ledger_marks_an_existing_unmarked_ledger_and_keeps_its_bytes(scene):
    scene.ledger.parent.mkdir(parents=True)
    scene.ledger.write_bytes(b'{"kept": "as it was"}\n')
    result = scene.create()
    assert result.exit_code == 0 and said(result)["status"] == "marked"
    assert scene.ledger.read_bytes() == b'{"kept": "as it was"}\n'
    assert was_created(scene.ledger)
    assert said(scene.create())["status"] == "exists"


def test_create_ledger_never_recreates_a_deleted_ledger_and_makes_no_folder_or_lock(
    scene,
):
    mark_created(scene.ledger)  # a ledger that existed, now gone with its folder
    result = scene.create()
    assert result.exit_code == 3
    out = said(result)
    assert (out["status"], out["reason"]) == ("failed", "missing_source")
    assert out["detail"] == str(created_marker(scene.ledger))  # the file to delete
    assert not (scene.coord / ".dev").exists()  # no folder, no decisions.lock
    assert not scene.ledger.exists()


def test_create_ledger_outside_the_coordinator_checkout_exits_2_and_writes_nothing(
    scene,
):
    scene.monkeypatch.chdir(scene.main)
    result = scene.create()
    assert result.exit_code == 2
    out = said(result)
    assert (out["status"], out["reason"]) == ("refused", "not_coordinator_checkout")
    assert not (scene.main / ".dev").exists() and not (scene.coord / ".dev").exists()
    assert not created_marker(scene.ledger).parent.exists()


def test_create_ledger_after_a_failed_marker_write_is_finished_by_a_rerun(scene):
    def refuse(path, data):
        raise OSError(28, "no space left")

    with scene.monkeypatch.context() as patched:
        patched.setattr(ds, "write_atomic", refuse)
        failed = scene.create()
    assert failed.exit_code == 3 and said(failed)["reason"] == "io_error"
    assert scene.ledger.exists() and not was_created(scene.ledger)
    rerun = scene.create()
    assert rerun.exit_code == 0 and said(rerun)["status"] == "marked"
    assert was_created(scene.ledger)


def test_a_failed_marker_write_leaves_a_window_that_create_ledger_closes_only_before_a_deletion(
    scene,
):
    def refuse(path, data):
        raise OSError(28, "no space left")

    scene.ledger.parent.mkdir(parents=True)
    with scene.monkeypatch.context() as patched:
        patched.setattr(ds, "write_atomic", refuse)
        first = append(scene.ledger, marker_event(0), by="engine:asks")
        assert first.status == "appended" and not was_created(scene.ledger)
        scene.ledger.unlink()  # deleted before any marker was written
        gone = scene.outstanding()
        assert (gone.exit_code, gone.output) == (0, "No outstanding decisions.\n")
        # a later append recreates it, again without a marker
        again = append(scene.ledger, marker_event(1), by="engine:asks")
        assert again.status == "appended" and not was_created(scene.ledger)
    assert said(scene.create())["status"] == "marked"  # run before a deletion
    scene.ledger.unlink()
    for args in ((), ("--if-changed",)):
        lost = scene.outstanding(*args)
        assert (lost.exit_code, lost.output) == (
            3,
            "outstanding: failed missing_source\n",
        )
    created_marker(
        scene.ledger
    ).unlink()  # a deletion after which nothing marks the ledger
    assert said(scene.create())["status"] == "created"  # it hides the loss


def test_create_ledger_refuses_a_ledger_path_that_is_a_directory(scene):
    scene.ledger.mkdir(parents=True)  # Coordinator.jsonl is a directory by accident
    for _ in range(2):  # a repeat gives the same refusal, never exists
        result = scene.create()
        assert result.exit_code == 3
        out = said(result)
        assert (out["status"], out["reason"]) == ("failed", "not_a_regular_file")
        assert out["detail"] == str(scene.ledger)
        assert not was_created(scene.ledger)
    mark_created(scene.ledger)  # a marker does not turn the directory into a ledger
    result = scene.create()
    assert result.exit_code == 3
    assert said(result)["reason"] == "not_a_regular_file"
    assert scene.ledger.is_dir()


def test_create_ledger_takes_the_lock_only_on_the_writing_paths(scene):
    taken = []
    real = dc.locked

    def counting(*args, **kwargs):
        taken.append(args[0])
        return real(*args, **kwargs)

    scene.monkeypatch.setattr(dc, "locked", counting)
    assert said(scene.create())["status"] == "created" and len(taken) == 1
    assert (scene.ledger.parent / "decisions.lock").exists()
    assert said(scene.create())["status"] == "exists" and len(taken) == 1
    scene.ledger.unlink()
    assert scene.create().exit_code == 3 and len(taken) == 1  # a refusal takes no lock
    created_marker(scene.ledger).unlink()
    scene.ledger.write_bytes(b"")  # an unmarked ledger: the marker-only write path
    assert said(scene.create())["status"] == "marked" and len(taken) == 2


def test_create_ledger_refuses_a_ledger_that_is_a_symbolic_link(scene):
    scene.ledger.parent.mkdir(parents=True)
    scene.ledger.symlink_to(scene.coord / "elsewhere.jsonl")
    result = scene.create()
    assert result.exit_code == 3 and said(result)["reason"] == "symlink"
    assert not was_created(scene.ledger)


def test_outstanding_reads_a_created_ledger_as_empty_and_fails_once_it_is_deleted(
    scene,
):
    assert scene.create().exit_code == 0
    plain = scene.outstanding()
    assert (plain.exit_code, plain.output) == (0, "No outstanding decisions.\n")
    checked = scene.outstanding("--if-changed")
    assert checked.exit_code == 0
    assert checked.output.startswith("outstanding: empty ")
    scene.ledger.unlink()
    for args in ((), ("--if-changed",)):
        gone = scene.outstanding(*args)
        assert (gone.exit_code, gone.output) == (
            3,
            "outstanding: failed missing_source\n",
        )


def _source(root: Path, *lines: bytes) -> Path:
    path = root / "issue-989.jsonl"
    path.write_bytes(b"".join(line + b"\n" for line in lines))
    return path


def test_a_very_deeply_nested_line_is_not_json_and_an_append_still_succeeds(root):
    old = b"[" * 100_000
    path = _source(root, old)
    assert [p.reason for p in ds.read_source(path).problems] == ["not_json"]
    assert ds.append(path, ask_event(), by="test").ok
    assert path.read_bytes().startswith(old + b"\n")


def _torn(offset: int) -> bytes:
    return encode(
        envelope(
            "flagged",
            ask_id=None,
            event_id=f"flagged:torn_tail:issue-989.jsonl:{offset}",
            reason="torn_tail",
            candidates=[],
            words=None,
            evidence=None,
            offset=offset,
        )
    )


def _repaired(valid: int, n: int) -> bytes:
    return encode(
        envelope(
            "repaired",
            ask_id=None,
            event_id=f"repaired:issue-989.jsonl:{n}",
            source="issue-989.jsonl",
            evidence_copy="copy",
            valid_bytes=valid,
        )
    )


def test_a_replayed_torn_flag_does_not_cover_a_new_bad_line_at_its_old_offset(root):
    path = _source(root, b"junk", encode(ask_event()), _torn(0))
    assert [p.offset for p in ds.read_source(path).damage] == [0]
    path = _source(root, b"junk", _torn(0))
    assert ds.read_source(path).damage == []


def test_a_replayed_repaired_line_no_longer_covers_the_kept_prefix(root):
    first = encode(ask_event())
    bad_at = len(first) + 1
    path = _source(root, first, b"junk", _repaired(0, 1), _repaired(bad_at + 5, 2))
    assert [p.offset for p in ds.read_source(path).damage] == [bad_at]


def _reused_name(tmp_path: Path, mirror_age: float):
    """A coordinator holding a mirror of ``issue-989`` and a linked worktree of that name."""
    gitdir = tmp_path / "admin"
    gitdir.mkdir()
    (gitdir / "commondir").write_text("../..\n")
    wt = tmp_path / "issue-989"
    wt.mkdir()
    (wt / ".git").write_text(f"gitdir: {gitdir}\n")
    coordinator = ds.Checkout(tmp_path / "coord")
    coordinator.folder.mkdir(parents=True)
    mirror = coordinator.folder / "issue-989.jsonl"
    mirror.write_bytes(encode(ask_event()) + b"\n")
    made = (gitdir / "commondir").stat().st_mtime
    os.utime(mirror, (made + mirror_age, made + mirror_age))
    return ds.Source("issue-989", wt, "b"), coordinator, mirror


def test_a_retired_mirror_does_not_make_a_new_worktree_of_the_name_missing(tmp_path):
    source, coordinator, mirror = _reused_name(tmp_path, -100)
    assert ds.read_registered(source, coordinator).problems == []
    runner = FakeGit(
        porcelain((coordinator.root, "Coordinator"), (source.root, "ironbelly/b"))
    )
    world = dc._read_world(runner, coordinator.root)
    read = dict(world.pairs)
    assert [e["ask_id"] for e in read["issue-989.retired.jsonl"].events] == [
        ask_event()["ask_id"]
    ]
    assert world.where["issue-989.retired.jsonl"] == (str(mirror), "mirror")


def test_a_ledger_deleted_from_a_live_worktree_is_still_missing(tmp_path):
    source, coordinator, _ = _reused_name(tmp_path, 100)
    result = ds.read_registered(source, coordinator)
    assert [p.reason for p in result.problems] == ["missing_source"]
