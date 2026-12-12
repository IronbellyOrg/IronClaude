"""Open asks read from a transcript tail (issue 980, WORKER-CONTRACT.md WC-20 and S14).

The transcript records here follow the shape read from a real transcript: an assistant record
holds the ask, a user record holds its tool result, and ``api-request-blob`` copies carry no
uuid (``.dev/tasks/.../artifacts/brainstorm/enrichment/transcript-evidence.md``).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from superclaude.cli.sweep.models import AskEvidence, TranscriptTail
from superclaude.cli.sweep.probes import TRANSCRIPT_TAIL, read_transcript_tail

SID = "11111111-2222-3333-4444-555555555555"
_n = 0


def _rec(kind: str, content, ts: str, **extra) -> dict:
    global _n
    _n += 1
    return {
        "type": kind,
        "uuid": f"uuid-{_n:04d}",
        "sessionId": SID,
        "timestamp": ts,
        "message": {"role": kind, "content": content},
        **extra,
    }


def _text(kind: str, text: str, ts: str = "2026-12-02T10:00:00.000Z") -> dict:
    return _rec(kind, [{"type": "text", "text": text}], ts)


def _selection(tid: str = "toolu_01", ts: str = "2026-12-02T10:00:00.000Z") -> dict:
    block = {
        "type": "tool_use",
        "id": tid,
        "name": "AskUserQuestion",
        "input": {
            "questions": [
                {
                    "question": "Push merge?",
                    "header": "Push",
                    "multiSelect": False,
                    "options": [
                        {"label": "Yes", "description": "push now"},
                        {"label": "No", "description": "stay local"},
                        {"label": "chat", "description": "talk first"},
                    ],
                }
            ]
        },
    }
    return _rec("assistant", [block], ts)


def _result(tid: str, ts: str = "2026-12-02T10:05:00.000Z") -> dict:
    return _rec(
        "user",
        [{"type": "tool_result", "tool_use_id": tid, "content": "ok"}],
        ts,
    )


def _tail(tmp_path: Path, records: list[dict], pad: int = 0) -> TranscriptTail:
    path = tmp_path / f"{SID}.jsonl"
    lines = [json.dumps(r) for r in records]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    if pad:
        with path.open("a", encoding="utf-8") as handle:
            filler = json.dumps(
                {
                    "type": "attachment",
                    "sessionId": SID,
                    "timestamp": "2026-12-02T10:09:00.000Z",
                    "x": "p" * 1000,
                }
            )
            handle.write((filler + "\n") * pad)
    return read_transcript_tail(path)


def test_marker_line_in_the_last_assistant_text_is_an_ask(tmp_path):
    rec = _text(
        "assistant",
        "Done with the plan.\n\nDECISION NEEDED: Merge PR 12?\n- A: yes\n- B: no",
    )
    tail = _tail(tmp_path, [_text("user", "go"), rec])
    assert len(tail.asks) == 1
    ask = tail.asks[0]
    assert isinstance(ask, AskEvidence) and ask.kind == "marker"
    assert ask.question == "Merge PR 12?\n- A: yes\n- B: no"
    assert ask.ask_id == f"ask1:{SID}:rec:{rec['uuid']}#0"
    assert ask.record_uuid == rec["uuid"] and ask.record_ts is not None
    assert not ask.moved_on and not tail.ask_coverage_unknown
    # a second scan of the same bytes gives the same id
    assert _tail(tmp_path, [_text("user", "go"), rec]).asks[0].ask_id == ask.ask_id


@pytest.mark.parametrize(
    "text",
    [
        "I will print DECISION NEEDED: later.",
        "See the rule: `DECISION NEEDED:` ends a message.",
        "  DECISION NEEDED: indented is not the start of the line",
        "> DECISION NEEDED: quoted",
        "decision needed: wrong case",
        "merge the pull request",  # a grey-suggestion-like last text
    ],
)
def test_words_that_merely_contain_the_marker_are_not_an_ask(tmp_path, text):
    assert _tail(tmp_path, [_text("assistant", text)]).asks == ()


def test_marker_inside_a_code_fence_is_not_an_ask_but_an_unbalanced_fence_is(tmp_path):
    fenced = "Example:\n```\nDECISION NEEDED: not real\n```\nDone."
    assert _tail(tmp_path, [_text("assistant", fenced)]).asks == ()
    unbalanced = "```\nDECISION NEEDED: real, the fence never closes"
    assert len(_tail(tmp_path, [_text("assistant", unbalanced)]).asks) == 1


def test_two_marker_lines_in_one_record_get_two_ids(tmp_path):
    rec = _text(
        "assistant",
        "DECISION NEEDED: first?\nDECISION NEEDED: second? [ask_id=alias-7]",
    )
    asks = _tail(tmp_path, [rec]).asks
    assert [a.ask_id.rsplit("#", 1)[1] for a in asks] == ["0", "1"]
    assert (
        asks[0].question == "first?" and asks[1].question == "second? [ask_id=alias-7]"
    )
    assert asks[0].alias is None and asks[1].alias == "alias-7"


def test_pending_selection_is_an_ask_with_options_in_order(tmp_path):
    rec = _selection("toolu_77")
    tail = _tail(tmp_path, [_text("user", "go"), rec])
    ask = tail.asks[0]
    assert ask.kind == "selection" and ask.question == "Push merge?"
    assert ask.options == (
        ("Yes", "push now"),
        ("No", "stay local"),
        ("chat", "talk first"),
    )
    assert ask.ask_id == f"ask1:{SID}:tu:toolu_77" and ask.tool_use_id == "toolu_77"


def test_a_selection_stays_pending_94_minutes_with_no_tool_result(tmp_path):
    """C2 fixture: age never settles a selection; only its own tool_result does."""
    ask = _selection("toolu_94", ts="2026-12-02T10:00:00.000Z")
    later = [
        _text("user", "any news?", ts="2026-12-02T11:30:00.000Z"),
        _text("assistant", "still waiting", ts="2026-12-02T11:34:00.000Z"),
    ]  # 94 minutes after the ask
    tail = _tail(tmp_path, [ask, *later])
    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_94"]


def _bash(tid: str, command: str, ts: str = "2026-12-02T10:00:00.000Z") -> dict:
    block = {
        "type": "tool_use",
        "id": tid,
        "name": "Bash",
        "input": {"command": command},
    }
    return _rec("assistant", [block], ts)


ORCA_ASK = "orca-ide orchestration ask --question 'DECISION NEEDED: use A or B?' --timeout-ms 1500000"


def test_a_bash_orchestration_ask_is_a_tu_ask(tmp_path):
    tail = _tail(tmp_path, [_text("user", "go"), _bash("toolu_X", ORCA_ASK)])
    (ask,) = tail.asks
    assert ask.ask_id == f"ask1:{SID}:tu:toolu_X" and ask.kind == "dispatch"
    assert (
        ask.question == "DECISION NEEDED: use A or B?" and ask.tool_use_id == "toolu_X"
    )


def test_a_bash_ask_is_settled_only_by_its_own_tool_result(tmp_path):
    ask = _bash("toolu_X", ORCA_ASK)
    other = _result("toolu_OTHER")
    assert len(_tail(tmp_path, [ask, other]).asks) == 1  # a result of another tool use
    assert _tail(tmp_path, [ask, _result("toolu_X")]).asks == ()


def test_a_timeout_result_does_not_settle_a_bash_ask(tmp_path):
    ask = _bash("toolu_X", ORCA_ASK)
    timeout = _rec(
        "user",
        [
            {
                "type": "tool_result",
                "tool_use_id": "toolu_X",
                "content": "timed out; resume with --resume m1",
            }
        ],
        "2026-12-02T10:10:00.000Z",
    )
    assert len(_tail(tmp_path, [ask, timeout]).asks) == 1


def test_a_marker_line_that_repeats_the_bash_question_is_the_same_ask(tmp_path):
    said = _text("assistant", "DECISION NEEDED: use A or B?")
    tail = _tail(tmp_path, [said, _bash("toolu_X", ORCA_ASK)])
    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_X"]


def _ask_command(question: str) -> str:
    return f"orca-ide orchestration ask --question '{question}' --timeout-ms 1500000"


def _kinds(tail: TranscriptTail) -> set[str]:
    """The id kinds (`tu` for a Bash ask, `rec` for a marker ask) of the asks in a tail."""
    return {a.ask_id.split(":")[2] for a in tail.asks}


def test_a_short_bash_question_does_not_hide_a_longer_marker_that_contains_it(tmp_path):
    """Issue 1118 finding 1: "Use A" is a substring of "Use A or B?" but not its copy."""
    said = _text("assistant", "DECISION NEEDED: Use A or B?")
    tail = _tail(tmp_path, [said, _bash("toolu_X", _ask_command("Use A"))])
    assert len(tail.asks) == 2 and _kinds(tail) == {"tu", "rec"}


def test_a_marker_with_option_lines_that_repeats_the_bash_question_is_one_ask(tmp_path):
    """The marker's question is its whole body; the Bash question is one line."""
    said = _text("assistant", "DECISION NEEDED: use A or B?\n- A: yes\n- B: no")
    tail = _tail(tmp_path, [said, _bash("toolu_X", ORCA_ASK)])
    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_X"]
    # a difference in case or in surrounding and inner blank space is still the same ask
    loud = _text("assistant", "DECISION NEEDED:   USE a  OR b?  \n- A: yes")
    tail = _tail(tmp_path, [loud, _bash("toolu_Y", _ask_command("use A or B?"))])
    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_Y"]


def test_a_marker_whose_prefix_stands_alone_on_its_line_matches_the_bash_question(
    tmp_path,
):
    said = _text("assistant", "DECISION NEEDED:\nuse A or B?\n- A: yes")
    tail = _tail(tmp_path, [said, _bash("toolu_X", ORCA_ASK)])
    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_X"]


def test_a_decorated_marker_copy_counts_as_a_separate_ask(tmp_path):
    """Intended behaviour (issue 1118): only the first line decides, and it must be equal."""
    said = _text("assistant", "DECISION NEEDED: Use A or B? (reply A/B)")
    tail = _tail(tmp_path, [said, _bash("toolu_X", _ask_command("Use A or B?"))])
    assert len(tail.asks) == 2 and _kinds(tail) == {"tu", "rec"}


def test_other_bash_commands_and_resume_waits_are_not_asks(tmp_path):
    records = [
        _bash("toolu_1", "ls -la"),
        _bash("toolu_2", "orca-ide orchestration ask --resume msg_1"),
        _bash("toolu_3", "orca-ide orchestration check --wait"),
    ]
    assert _tail(tmp_path, records).asks == ()


def test_selection_is_settled_only_by_its_own_tool_result(tmp_path):
    ask, other = _selection("toolu_A"), _selection("toolu_B")
    # a result of another tool use leaves the ask open (M1)
    tail = _tail(tmp_path, [ask, _result("toolu_OTHER")])
    assert [a.tool_use_id for a in tail.asks] == ["toolu_A"]
    # its own result settles it, however late
    assert (
        _tail(tmp_path, [ask, _result("toolu_A", "2026-12-02T11:45:00.000Z")]).asks
        == ()
    )
    # only the answered one of two is settled
    tail = _tail(tmp_path, [ask, other, _result("toolu_A")])
    assert [a.tool_use_id for a in tail.asks] == ["toolu_B"]


def test_unrelated_user_records_do_not_settle_a_marker_ask(tmp_path):
    ask = _text("assistant", "DECISION NEEDED: ship it?")
    nudge = _text("user", "continue")
    other_result = _result("toolu_other")
    system = _text("user", "<system-reminder>\nhook says hi\n</system-reminder>")
    meta = _rec(
        "user",
        [{"type": "text", "text": "wake up"}],
        "2026-12-02T10:01:00.000Z",
        isMeta=True,
    )
    tail = _tail(tmp_path, [ask, nudge, other_result, system, meta])
    assert [a.kind for a in tail.asks] == ["marker"]


def test_a_later_human_reply_settles_a_marker_ask(tmp_path):
    ask = _text("assistant", "DECISION NEEDED: ship it?")
    assert _tail(tmp_path, [ask, _text("user", "yes, ship it")]).asks == ()


def test_a_later_assistant_record_marks_the_ask_moved_on_but_keeps_it_open(tmp_path):
    ask = _text("assistant", "DECISION NEEDED: ship it?")
    work = _rec(
        "assistant",
        [{"type": "tool_use", "id": "t9", "name": "Bash", "input": {}}],
        "2026-12-02T10:02:00.000Z",
    )
    ask_after = _tail(tmp_path, [ask, work]).asks[0]
    assert ask_after.moved_on is True


def test_api_request_blob_copies_neither_mint_nor_settle_an_ask(tmp_path):
    ask = _selection("toolu_C")
    blob_copy = {
        "type": "api-request-blob",
        "sessionId": SID,
        "message": ask["message"],
    }
    blob_result = {
        "type": "api-request-blob",
        "sessionId": SID,
        "message": {"content": [{"type": "tool_result", "tool_use_id": "toolu_C"}]},
    }
    tail = _tail(tmp_path, [ask, blob_copy, blob_result])
    assert [a.tool_use_id for a in tail.asks] == [
        "toolu_C"
    ]  # one ask, not settled by the copy
    only_blob = _tail(tmp_path, [_text("user", "go"), blob_copy])
    assert only_blob.asks == ()  # a copy without a uuid mints nothing


@pytest.fixture
def small_limits(monkeypatch):
    """Tail window 64 KiB, chunk 16 KiB, scan cap 128 KiB: long files stay a few hundred KiB."""
    from superclaude.cli.sweep import probes

    monkeypatch.setattr(probes, "TRANSCRIPT_TAIL", 64 * 1024)
    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", 16 * 1024, raising=False)
    monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", 128 * 1024, raising=False)


def test_ask_cut_off_by_the_first_line_drop_yields_no_ask_and_keeps_tail_incomplete(
    tmp_path, small_limits
):
    rec = _selection("toolu_D")
    pad = 200  # about 220 KiB of records after the ask, more than the 128 KiB scan cap
    tail = _tail(tmp_path, [rec], pad=pad)
    assert tail.tail_complete is False
    assert tail.asks == ()
    assert tail.ask_coverage_unknown is True  # "could not determine", never "no ask"


@pytest.mark.parametrize(
    "bad",
    [
        {"type": "assistant", "uuid": "u-a", "sessionId": SID, "message": "a string"},
        {"type": "user", "uuid": "u-b", "sessionId": SID, "message": ["a list"]},
        {
            "type": "assistant",
            "uuid": "u-c",
            "sessionId": SID,
            "message": {
                "content": [
                    {
                        "type": "tool_use",
                        "id": "t1",
                        "name": "AskUserQuestion",
                        "input": ["not", "a", "dict"],
                    }
                ]
            },
        },
        {
            "type": "assistant",
            "uuid": "u-d",
            "sessionId": SID,
            "message": {
                "content": [
                    {
                        "type": "tool_use",
                        "id": "t2",
                        "name": "AskUserQuestion",
                        "input": {"questions": [{"question": "q", "options": "none"}]},
                    }
                ]
            },
        },
    ],
    ids=["message-string", "message-list", "input-list", "options-string"],
)
def test_malformed_records_are_skipped_not_fatal(tmp_path, bad):
    """A record of an unexpected shape never aborts the tail read (review note F1.1)."""
    bad = {**bad, "timestamp": "2026-12-02T10:00:00.000Z"}
    tail = _tail(tmp_path, [_text("user", "go"), bad])
    assert tail.readable
    assert all(a.kind != "marker" for a in tail.asks)


def test_existing_constructors_keep_working_with_the_new_fields():
    from datetime import datetime, timezone

    now = datetime(2026, 12, 2, tzinfo=timezone.utc)
    tail = TranscriptTail(Path("x.jsonl"), None, False, None, None, False, now, "p")
    assert tail.asks == () and tail.ask_coverage_unknown is False


def test_an_earlier_marker_stays_open_after_the_workers_own_later_message(tmp_path):
    """S14: a worker's own later message settles nothing (only a person's reply does)."""
    ask = _text(
        "assistant", "DECISION NEEDED: use A or B?", ts="2026-12-02T10:00:00.000Z"
    )
    later = _text(
        "assistant", "waiting, meanwhile I tidy up", ts="2026-12-02T10:03:00.000Z"
    )
    tail = _tail(tmp_path, [ask, later])
    (found,) = tail.asks
    assert found.question == "use A or B?" and found.moved_on is True
    reply = _text("user", "Use format A.", ts="2026-12-02T10:04:00.000Z")
    assert _tail(tmp_path, [ask, later, reply]).asks == ()


def test_a_failed_bash_ask_result_does_not_settle_it(tmp_path):
    """A refused ask (no active Dispatch) never reached anyone, so it is still an ask."""
    ask = _bash("toolu_X", ORCA_ASK)
    for body, extra in (
        ('{"ok": false, "error": {"code": "dispatch_inactive"}}', {}),
        ("Error: Exit code 1", {"is_error": True}),
    ):
        refused = _rec(
            "user",
            [
                {
                    "type": "tool_result",
                    "tool_use_id": "toolu_X",
                    "content": body,
                    **extra,
                }
            ],
            "2026-12-02T10:01:00.000Z",
        )
        assert len(_tail(tmp_path, [ask, refused]).asks) == 1
    answered = _result("toolu_X")  # an ordinary result is the answer
    assert _tail(tmp_path, [ask, answered]).asks == ()


def test_a_cut_tail_is_known_only_when_a_person_replied_in_it(tmp_path, small_limits):
    """The worker's own later messages settle no ask, so an older ask may hide before the cut."""
    busy = [_text("assistant", f"working {i}") for i in range(40)]
    path = tmp_path / f"{SID}.jsonl"
    lines = [json.dumps(r) for r in busy]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    cut = read_transcript_tail(path, tmp_path)
    assert cut.ask_coverage_unknown is False  # whole file read: nothing is hidden
    # a tail that starts mid-file (cut) with only assistant records: unknown
    big = "x" * 4000
    many = [
        _text("assistant", big) for _ in range(128 * 1024 // 4000 + 20)
    ]  # over the cap
    path.write_text("\n".join(json.dumps(r) for r in many) + "\n", encoding="utf-8")
    tail = read_transcript_tail(path, tmp_path)
    assert tail.tail_complete is False and tail.ask_coverage_unknown is True
    with_reply = [*many, _text("user", "Use format A.")]
    path.write_text(
        "\n".join(json.dumps(r) for r in with_reply) + "\n", encoding="utf-8"
    )
    tail = read_transcript_tail(path, tmp_path)
    assert tail.tail_complete is False and tail.ask_coverage_unknown is False


def test_a_short_session_behind_a_huge_fixed_record_is_known(tmp_path):
    """Issue 1142: a short session behind one huge fixed record is read whole, so it is known.

    The shape of a real session: one human record, then one `instructions` attachment of
    hundreds of KB, then a few assistant records and no later human record. A window that cuts
    inside the attachment drops the human record, so the tail holds no reply and coverage is
    unknown; a window that holds the file reads it whole.
    """
    path = tmp_path / f"{SID}.jsonl"

    def build(pad: int) -> None:
        records = [
            _text("user", "Use format A."),
            {
                "type": "attachment",
                "sessionId": SID,
                "timestamp": "2026-12-02T10:00:30.000Z",
                "attachment": {"type": "instructions", "content": "i" * pad},
            },
            _text("assistant", "working", ts="2026-12-02T10:01:00.000Z"),
            _text("assistant", "still working", ts="2026-12-02T10:02:00.000Z"),
        ]
        path.write_text(
            "\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8"
        )

    build(300 * 1024)  # over the old 256 KiB window, under the new one
    tail = read_transcript_tail(path, tmp_path)
    assert (tail.tail_complete, tail.ask_coverage_unknown) == (True, False)
    # over the window: read back in chunks to byte 0, so the human record is read: still known
    build(TRANSCRIPT_TAIL + 1)
    tail = read_transcript_tail(path, tmp_path)
    assert (tail.tail_complete, tail.ask_coverage_unknown) == (True, False)


def _far_reply_tail(tmp_path, monkeypatch, *, ask: bool):
    """A person's reply about 110 KB before the end, behind a 40 KiB fixed record.

    The limits are patched small so the fixture stays a few hundred KiB: the tail window is
    64 KiB, so the reply lies beyond it, and the scan cap is 256 KiB, so the reply lies within
    it. `TRANSCRIPT_CHUNK` and `TRANSCRIPT_SCAN_CAP` are new names, hence `raising=False`.
    """
    from superclaude.cli.sweep import probes

    monkeypatch.setattr(probes, "TRANSCRIPT_TAIL", 64 * 1024)
    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", 16 * 1024, raising=False)
    monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", 256 * 1024, raising=False)
    records = [
        {
            "type": "attachment",
            "sessionId": SID,
            "timestamp": "2026-12-02T09:59:00.000Z",
            "attachment": {"type": "instructions", "content": "i" * (40 * 1024)},
        },
        _text("user", "Use format A.", ts="2026-12-02T10:00:00.000Z"),
    ]
    if ask:
        records.append(
            _text(
                "assistant",
                "DECISION NEEDED: ship it today?",
                ts="2026-12-02T10:01:00.000Z",
            )
        )
    return _tail(tmp_path, records, pad=100)


def test_a_reply_far_before_the_end_of_a_long_transcript_reads_as_known(
    tmp_path, monkeypatch
):
    """Issue 1142: the last human reply lies beyond the tail window, so look further back for it."""
    tail = _far_reply_tail(tmp_path, monkeypatch, ask=False)
    assert tail.ask_coverage_unknown is False
    assert tail.tail_complete is False  # the head of the file was not read


def test_an_open_ask_right_after_a_far_reply_is_found(tmp_path, monkeypatch):
    """An ask that lies beyond the tail window, after the last reply, is an open ask."""
    tail = _far_reply_tail(tmp_path, monkeypatch, ask=True)
    assert [a.question for a in tail.asks] == ["ship it today?"]
    assert tail.ask_coverage_unknown is False


def test_a_plain_text_dispatch_prompt_counts_as_a_persons_reply(tmp_path, small_limits):
    """A worker's only person's record is its dispatch prompt, at the start of a long file.

    `_is_human_reply` counts a plain-text prompt as a reply (a slash-command start such as
    `<command-message>` is not one: see `test_a_command_message_start_is_no_reply_so_the_read_goes_to_the_cap`
    in `test_probes_allowlist.py`).
    The read goes back to byte 0, so the file is complete and known.
    """
    from superclaude.cli.sweep.asks import has_human_reply

    prompt = _rec(
        "user", "Implement issue 12 as described.", "2026-12-02T09:00:00.000Z"
    )
    assert has_human_reply([prompt])
    # about 90 KB after the prompt: over the patched 64 KiB window, under the 128 KiB cap
    tail = _tail(tmp_path, [prompt], pad=80)
    assert (tail.tail_complete, tail.ask_coverage_unknown) == (True, False)


def test_a_stretch_of_tool_results_is_not_a_reply_so_the_read_goes_on_to_the_earlier_one(
    tmp_path, small_limits, reads
):
    before = [_text("assistant", "w" * 1000) for _ in range(30)]
    reply = _text("user", "Use format A.", ts="2026-12-02T10:00:00.000Z")
    results = [  # 60 KB of tool results: a tool result is not a person's reply
        _rec(
            "user",
            [{"type": "tool_result", "tool_use_id": f"t{i}", "content": "r" * 1000}],
            "2026-12-02T10:01:00.000Z",
        )
        for i in range(60)
    ]
    tail = _tail(tmp_path, [*before, reply, *results])

    assert len(reads) >= 3  # the stretch spans several chunks: the read went on past it
    assert (tail.tail_complete, tail.ask_coverage_unknown) == (False, False)


def test_a_marker_copy_of_an_answered_bash_ask_does_not_come_back(tmp_path):
    """Codex P2 on PR 1111: answering the Bash ask settles its marker copy too."""
    said = _text(
        "assistant", "DECISION NEEDED: use A or B?", ts="2026-12-02T10:00:00.000Z"
    )
    ask = _bash("toolu_X", ORCA_ASK, ts="2026-12-02T10:00:01.000Z")
    # open: one ask, the `tu:` one, never a second `rec:` copy
    assert [a.ask_id for a in _tail(tmp_path, [said, ask]).asks] == [
        f"ask1:{SID}:tu:toolu_X"
    ]
    answered = _result("toolu_X")
    assert _tail(tmp_path, [said, ask, answered]).asks == ()  # no ask at all
    # a marker that does not repeat the Bash question is still its own ask
    other = _text(
        "assistant", "DECISION NEEDED: ship it today?", ts="2026-12-02T10:06:00.000Z"
    )
    left = _tail(tmp_path, [said, ask, answered, other]).asks
    assert [a.question for a in left] == ["ship it today?"]


def test_a_later_independent_marker_with_the_same_words_is_still_an_ask(tmp_path):
    """Codex and Augment on PR 1117: only the marker of the same exchange is a copy."""
    said = _text(
        "assistant", "DECISION NEEDED: use A or B?", ts="2026-12-02T10:00:00.000Z"
    )
    ask = _bash("toolu_X", ORCA_ASK, ts="2026-12-02T10:00:01.000Z")
    answered = _result("toolu_X")
    person = _text("user", "Now do the next release.", ts="2026-12-02T10:30:00.000Z")
    again = _text(
        "assistant", "DECISION NEEDED: use A or B?", ts="2026-12-02T10:31:00.000Z"
    )
    tail = _tail(tmp_path, [said, ask, answered, person, again])
    assert [a.question for a in tail.asks] == ["use A or B?"]
    assert tail.asks[0].ask_id.startswith(
        f"ask1:{SID}:rec:"
    )  # the new marker, not the old copy
