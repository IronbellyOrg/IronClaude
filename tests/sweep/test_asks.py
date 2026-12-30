"""Open asks read from a transcript tail (issue 980, WORKER-CONTRACT.md WC-20 and S14).

The transcript records here follow the shape read from a real transcript: an assistant record
holds the ask, a user record holds its tool result, and ``api-request-blob`` copies carry no
uuid (``.dev/tasks/.../artifacts/brainstorm/enrichment/transcript-evidence.md``).
"""

from __future__ import annotations

import dataclasses
import json
import random
import re
from pathlib import Path

import pytest

from superclaude.cli.sweep import ask_format
from superclaude.cli.sweep import asks as asks_module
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


# ------------------------------------------- what answers a Bash ask (issue 1332, paid run 2)

CHECK = "orca-ide orchestration check --wait --timeout-ms 500000"
BACKGROUND = (
    "Command running in background with ID: bfdjzbixq. "
    "Output is being written to: /tmp/x.output."
)
MOVED = (
    "Command was moved to the background (ID: bx1) so that a message that arrived "
    "while it was running can reach you."
)
RECEIPT = "Question msg_1cebaa22ba17 sent.\nNext: End your turn; Orca wakes you with the answer."
RECEIPT_JSON = '{"ok":true,"result":{"messageId":"msg_1cebaa22ba17","pending":true}}'
REPLY = "msg_1 status from run:run_1\n  Re: Question\n  Use A."
GAVE_UP = (
    "msg_2 status from run:run_1\n  Re: Question\n  Your coordinator stopped without "
    "answering (stopped). Decide it yourself and say what you chose."
)


def _says(tid: str, content: str, **extra) -> dict:
    block = {"type": "tool_result", "tool_use_id": tid, "content": content, **extra}
    return _rec("user", [block], "2026-12-02T10:01:00.000Z")


def _checked(tid: str, content: str, command: str = CHECK) -> list[dict]:
    return [_bash(tid, command), _says(tid, content)]


def _sent(tid: str = "toolu_X") -> list[dict]:
    return [_bash(tid, ORCA_ASK), _says(tid, RECEIPT)]


def _json_check(*bodies: tuple[str, str]) -> str:
    """A ``check --json`` result: a keep-alive line, then compact JSON."""
    messages = [
        {"id": mid, "type": "status", "subject": "Re: Question", "body": body}
        for mid, body in bodies
    ]
    payload = {"ok": True, "result": {"messages": messages, "count": len(messages)}}
    return '{"_keepalive":true}\n' + json.dumps(payload, separators=(",", ":"))


def _open(tmp_path: Path, records: list[dict]) -> list[str]:
    return [a.tool_use_id for a in _tail(tmp_path, records).asks]


@pytest.mark.parametrize("result", [BACKGROUND, MOVED, RECEIPT, RECEIPT_JSON])
@pytest.mark.parametrize(
    "command",
    [
        ORCA_ASK,
        ORCA_ASK + " --wait",
        _ask_command("DECISION NEEDED: drop --wait?"),
    ],
)
def test_a_send_receipt_or_background_notice_is_not_an_answer(
    tmp_path, command, result
):
    assert _open(tmp_path, [_bash("toolu_X", command), _says("toolu_X", result)]) == [
        "toolu_X"
    ]


@pytest.mark.parametrize(
    "result",
    [
        REPLY,
        GAVE_UP + "\n" + REPLY,
        _json_check(("msg_1", "Use A.")),
        _json_check(
            ("msg_2", "Decide it yourself and say what you chose."), ("msg_1", "A")
        ),
        "msg_1 status from run:run_1\n  Re: Question\n  Use A, the timeout is fine.",
    ],
)
def test_a_later_reply_answers_a_sent_ask(tmp_path, result):
    assert _open(tmp_path, _sent()) == ["toolu_X"]
    assert _open(tmp_path, [*_sent(), *_checked("toolu_C", result)]) == []


@pytest.mark.parametrize(
    "notice",
    [
        "Decide it yourself and say what you chose.",
        "Your question there may already be answered. Check the replies in this thread.",
        "Your question there will not be answered. Decide without it, or ask again.",
    ],
)
def test_orcas_own_notice_is_not_an_answer(tmp_path, notice):
    plain = f"msg_2 status from run:run_1\n  Re: Question\n  {notice}"
    for result in (plain, _json_check(("msg_2", notice))):
        assert _open(tmp_path, [*_sent(), *_checked("toolu_C", result)]) == ["toolu_X"]


def test_only_an_ordinary_check_after_the_ask_brings_its_reply(tmp_path):
    for command in (CHECK + " --all", CHECK + " --peek"):
        records = [*_sent(), *_checked("toolu_C", REPLY, command)]
        assert _open(tmp_path, records) == ["toolu_X"]
    assert _open(tmp_path, [*_checked("toolu_C", REPLY), *_sent()]) == ["toolu_X"]


def test_one_reply_answers_the_latest_waiting_ask_only_once(tmp_path):
    asks = [*_sent("toolu_1"), *_sent("toolu_2")]
    once = _checked("toolu_C", REPLY)
    again = _checked("toolu_D", REPLY)
    assert _open(tmp_path, [*asks, *once, *again]) == ["toolu_1"]


def test_a_refused_later_ask_takes_no_reply(tmp_path):
    refused = [
        _bash("toolu_2", ORCA_ASK),
        _says("toolu_2", '{"ok":false,"error":{"code":"dispatch_inactive"}}'),
    ]
    records = [*_sent("toolu_1"), *refused]
    assert _open(tmp_path, records) == ["toolu_1", "toolu_2"]
    records += _checked("toolu_C", REPLY)
    assert _open(tmp_path, records) == ["toolu_2"]


@pytest.mark.parametrize("first", [CHECK, CHECK + " --peek", CHECK + " --all"])
def test_a_reply_seen_before_the_ask_never_answers_it(tmp_path, first):
    records = [*_checked("toolu_A", REPLY, first), *_sent()]
    records += _checked("toolu_C", REPLY)
    assert _open(tmp_path, records) == ["toolu_X"]
    new = "msg_3 status from run:run_1\n  Re: Question\n  Use B."
    records += _checked("toolu_D", f"{REPLY}\n{new}")
    assert _open(tmp_path, records) == []


def test_a_reply_seen_between_two_asks_answers_only_the_first(tmp_path):
    records = [*_sent("toolu_1"), *_checked("toolu_A", REPLY, CHECK + " --peek")]
    records += _sent("toolu_2")
    assert _open(tmp_path, records) == ["toolu_1", "toolu_2"]
    records += _checked("toolu_C", REPLY)
    assert _open(tmp_path, records) == ["toolu_2"]


def test_one_command_that_checks_and_asks_reads_the_reply_in_order(tmp_path):
    def run(command: str, result: str) -> list[str]:
        return _open(tmp_path, [_bash("toolu_X", command), _says("toolu_X", result)])

    assert run(f"{CHECK} && {ORCA_ASK}", f"{REPLY}\n{RECEIPT}") == ["toolu_X"]
    assert run(f"{ORCA_ASK} && {CHECK}", RECEIPT) == ["toolu_X"]
    assert run(f"{ORCA_ASK} && {CHECK}", f"{RECEIPT}\n{REPLY}") == []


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


def test_a_background_task_notice_does_not_split_a_question_in_two(tmp_path):
    """Issue 1332: a finished background command is a user record, not a person's reply."""
    notice = _text("user", "<task-notification>\n<status>completed</status>")
    said = _text("assistant", "DECISION NEEDED: use A or B?")
    assert [a.tool_use_id for a in _tail(tmp_path, [*_sent(), notice, said]).asks] == [
        "toolu_X"
    ]
    person = _text("user", "Ask me again.")
    assert len(_tail(tmp_path, [*_sent(), notice, person, said]).asks) == 2


# --- golden baseline of `detect_asks` (issue 1298, Task 15) ------------------------------------------
# Ids and payload hashes of every ask form on the tree before the shared-reader work. Records here carry
# fixed uuids so the ids do not depend on the order of the other tests. A later change of an id or a hash
# fails the test; the only allowed differences are the names in DISPATCH_QUESTION_CUT_ALLOWED.
FIXTURES = Path(__file__).parent / "fixtures"
GOLDEN_FIXTURES = (
    "synthetic-ask-c1-marker",
    "synthetic-ask-c2-selection",
    "synthetic-ask-c3-grey",
)
# Dispatch cases whose stored question the old reader cut at the first inner quote or apostrophe; the shared
# reader (`ask_format.read_question_arg`) now reads them whole, so their golden literals stay as the old
# (cut) values and the test below requires exactly these two names to differ.
DISPATCH_QUESTION_CUT_ALLOWED: tuple[str, ...] = (
    "dispatch-inner-double-quotes",
    "dispatch-apostrophe",
)


def _g(uuid: str, kind: str, content, ts: str = "2026-12-02T10:00:00.000Z") -> dict:
    return {
        "type": kind,
        "uuid": uuid,
        "sessionId": SID,
        "timestamp": ts,
        "message": {"role": kind, "content": content},
    }


def _gtext(
    uuid: str, kind: str, text: str, ts: str = "2026-12-02T10:00:00.000Z"
) -> dict:
    return _g(uuid, kind, [{"type": "text", "text": text}], ts)


def _gbash(
    uuid: str, tid: str, command: str, ts: str = "2026-12-02T10:00:00.000Z"
) -> dict:
    block = {
        "type": "tool_use",
        "id": tid,
        "name": "Bash",
        "input": {"command": command},
    }
    return _g(uuid, "assistant", [block], ts)


def _gselection(uuid: str, tid: str) -> dict:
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
    return _g(uuid, "assistant", [block])


def _gresult(uuid: str, tid: str, content: str = "ok") -> dict:
    return _g(
        uuid,
        "user",
        [{"type": "tool_result", "tool_use_id": tid, "content": content}],
        "2026-12-02T10:05:00.000Z",
    )


def _golden_inline_cases() -> dict[str, list[dict]]:
    """Name -> the records of one scenario (the marker, selection and dispatch cases of this file)."""
    go = _gtext("g-user", "user", "go")
    return {
        "marker-single-with-options": [
            go,
            _gtext(
                "g-m1",
                "assistant",
                "Done with the plan.\n\nDECISION NEEDED: Merge PR 12?\n- A: yes\n- B: no",
            ),
        ],
        "marker-two-lines-one-record": [
            _gtext(
                "g-m2",
                "assistant",
                "DECISION NEEDED: first?\nDECISION NEEDED: second? [ask_id=alias-7]",
            ),
        ],
        "marker-unbalanced-fence": [
            _gtext(
                "g-m3",
                "assistant",
                "```\nDECISION NEEDED: real, the fence never closes",
            ),
        ],
        "marker-fenced-is-no-ask": [
            _gtext(
                "g-m4",
                "assistant",
                "Example:\n```\nDECISION NEEDED: not real\n```\nDone.",
            ),
        ],
        "selection-pending": [go, _gselection("g-s1", "toolu_77")],
        "dispatch-pending": [go, _gbash("g-d1", "toolu_X", ORCA_ASK)],
        "dispatch-timeout-stays-open": [
            _gbash("g-d2", "toolu_X", ORCA_ASK),
            _gresult("g-r2", "toolu_X", "timed out; resume with --resume m1"),
        ],
        "dispatch-answered-no-ask": [
            _gbash("g-d3", "toolu_X", ORCA_ASK),
            _gresult("g-r3", "toolu_X"),
        ],
        "marker-copy-of-dispatch-one-ask": [
            _gtext("g-m5", "assistant", "DECISION NEEDED: use A or B?"),
            _gbash("g-d4", "toolu_X", ORCA_ASK),
        ],
        "marker-with-options-copy-of-dispatch-one-ask": [
            _gtext(
                "g-m6", "assistant", "DECISION NEEDED: use A or B?\n- A: yes\n- B: no"
            ),
            _gbash("g-d5", "toolu_X", ORCA_ASK),
        ],
        "short-dispatch-does-not-hide-longer-marker": [
            _gtext("g-m7", "assistant", "DECISION NEEDED: Use A or B?"),
            _gbash("g-d6", "toolu_X", _ask_command("Use A")),
        ],
        "decorated-marker-copy-is-a-second-ask": [
            _gtext("g-m8", "assistant", "DECISION NEEDED: Use A or B? (reply A/B)"),
            _gbash("g-d7", "toolu_X", _ask_command("Use A or B?")),
        ],
        "later-independent-marker-is-an-ask": [
            _gtext("g-m9", "assistant", "DECISION NEEDED: use A or B?"),
            _gbash("g-d8", "toolu_X", ORCA_ASK, ts="2026-12-02T10:00:01.000Z"),
            _gresult("g-r8", "toolu_X"),
            _gtext(
                "g-u9",
                "user",
                "Now do the next release.",
                ts="2026-12-02T10:30:00.000Z",
            ),
            _gtext(
                "g-m10",
                "assistant",
                "DECISION NEEDED: use A or B?",
                ts="2026-12-02T10:31:00.000Z",
            ),
        ],
        "marker-prefix-alone-copy-of-dispatch-one-ask": [
            _gtext("g-m11", "assistant", "DECISION NEEDED:\nuse A or B?\n- A: yes"),
            _gbash("g-d11", "toolu_X", ORCA_ASK),
        ],
        "marker-case-and-blank-space-copy-of-dispatch-one-ask": [
            _gtext("g-m12", "assistant", "DECISION NEEDED:   USE a  OR b?  \n- A: yes"),
            _gbash("g-d12", "toolu_Y", _ask_command("use A or B?")),
        ],
        "marker-copy-of-answered-dispatch-then-other-marker": [
            _gtext("g-m13", "assistant", "DECISION NEEDED: use A or B?"),
            _gbash("g-d13", "toolu_X", ORCA_ASK, ts="2026-12-02T10:00:01.000Z"),
            _gresult("g-r13", "toolu_X"),
            _gtext(
                "g-m14",
                "assistant",
                "DECISION NEEDED: ship it today?",
                ts="2026-12-02T10:06:00.000Z",
            ),
        ],
        "selection-other-result-leaves-it-open": [
            _gselection("g-s2", "toolu_A"),
            _gresult("g-r14", "toolu_OTHER"),
        ],
        "selection-two-asks-one-answered": [
            _gselection("g-s3", "toolu_A"),
            _gselection("g-s4", "toolu_B"),
            _gresult("g-r15", "toolu_A"),
        ],
        "marker-unrelated-user-records-do-not-settle": [
            _gtext("g-m15", "assistant", "DECISION NEEDED: ship it?"),
            _gtext("g-u1", "user", "continue"),
            _gresult("g-r16", "toolu_other"),
            _gtext(
                "g-u2", "user", "<system-reminder>\nhook says hi\n</system-reminder>"
            ),
            {
                **_gtext("g-u3", "user", "wake up", ts="2026-12-02T10:01:00.000Z"),
                "isMeta": True,
            },
        ],
        "marker-later-human-reply-settles-no-ask": [
            _gtext("g-m16", "assistant", "DECISION NEEDED: ship it?"),
            _gtext("g-u4", "user", "yes, ship it"),
        ],
        "marker-moved-on-stays-open": [
            _gtext("g-m17", "assistant", "DECISION NEEDED: ship it?"),
            _g(
                "g-w1",
                "assistant",
                [{"type": "tool_use", "id": "t9", "name": "Bash", "input": {}}],
                "2026-12-02T10:02:00.000Z",
            ),
        ],
        "selection-api-request-blob-copies-neither-mint-nor-settle": [
            _gselection("g-s5", "toolu_C"),
            {
                "type": "api-request-blob",
                "sessionId": SID,
                "message": {
                    "content": [
                        {
                            "type": "tool_use",
                            "id": "toolu_C",
                            "name": "AskUserQuestion",
                            "input": {},
                        }
                    ]
                },
            },
            {
                "type": "api-request-blob",
                "sessionId": SID,
                "message": {
                    "content": [{"type": "tool_result", "tool_use_id": "toolu_C"}]
                },
            },
        ],
        "marker-workers-own-later-message-settles-nothing": [
            _gtext("g-m18", "assistant", "DECISION NEEDED: use A or B?"),
            _gtext(
                "g-w2",
                "assistant",
                "waiting, meanwhile I tidy up",
                ts="2026-12-02T10:03:00.000Z",
            ),
        ],
        "dispatch-refused-result-stays-open": [
            _gbash("g-d14", "toolu_X", ORCA_ASK),
            _gresult(
                "g-r17",
                "toolu_X",
                '{"ok": false, "error": {"code": "dispatch_inactive"}}',
            ),
        ],
        "dispatch-error-result-stays-open": [
            _gbash("g-d15", "toolu_X", ORCA_ASK),
            {
                **_gresult("g-r18", "toolu_X", "Error: Exit code 1"),
                "message": {
                    "role": "user",
                    "content": [
                        {
                            "type": "tool_result",
                            "tool_use_id": "toolu_X",
                            "content": "Error: Exit code 1",
                            "is_error": True,
                        }
                    ],
                },
            },
        ],
        # the old reader stops at the first inner quote or apostrophe of the question; Task 17 changes these two
        "dispatch-inner-double-quotes": [
            _gbash(
                "g-d9",
                "toolu_X",
                'orca-ide orchestration ask --question "say \\"owner words\\" now" --timeout-ms 1500000',
            ),
        ],
        "dispatch-apostrophe": [
            _gbash(
                "g-d10",
                "toolu_X",
                "orca-ide orchestration ask --question 'it'\\''s fine to push?' --timeout-ms 1500000",
            ),
        ],
    }


def _ask_dict(ask: AskEvidence) -> dict:
    """The keys of an ask that `store.payload_hash` reads, in the shape the sweep report carries."""
    return {
        "kind": ask.kind,
        "question": ask.question,
        "options": [{"label": lb, "description": d} for lb, d in ask.options],
    }


def _golden_actual(tmp_path: Path) -> dict[str, list[tuple[str, str]]]:
    from superclaude.cli.asks.store import payload_hash

    actual: dict[str, list[tuple[str, str]]] = {}
    for stem in GOLDEN_FIXTURES:
        tail = read_transcript_tail(FIXTURES / f"{stem}.jsonl")
        actual[stem] = [(a.ask_id, payload_hash(_ask_dict(a))) for a in tail.asks]
    for name, records in _golden_inline_cases().items():
        sub = tmp_path / name
        sub.mkdir()
        tail = _tail(sub, records)
        actual[name] = [(a.ask_id, payload_hash(_ask_dict(a))) for a in tail.asks]
    return actual


GOLDEN: dict[str, list[tuple[str, str]]] = {
    "synthetic-ask-c1-marker": [
        (
            "ask1:synthetic-ask-c1-marker:rec:00000000-0000-4000-8000-0000000001a2#0",
            "3d7f1c4160aa80da37cd205771b9a9ce0a08907a9706ebab0f03f075a99259cb",
        ),
    ],
    "synthetic-ask-c2-selection": [
        (
            "ask1:synthetic-ask-c2-selection:tu:toolu_01PUSHMERGE",
            "bc89821bf281f038358fa178cbd6b06f7e135f08b767d333a9916784e219a801",
        ),
    ],
    "synthetic-ask-c3-grey": [],
    "marker-single-with-options": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m1#0",
            "d3c15f4ec353571836c5b475f30bd2f0cb9cddf0b2a12506e62c883da9d427f6",
        ),
    ],
    "marker-two-lines-one-record": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m2#0",
            "d5431ef59f98392b308a736d39d9da1388afcb3869573e4e2dfed6792f803097",
        ),
        (
            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m2#1",
            "76776dcadfe81193661a0fce5634ad8f1cb866d477411bed40614301dcc92c0b",
        ),
    ],
    "marker-unbalanced-fence": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m3#0",
            "2e3e864ef57f50fc368444027f6d0b46cd6e6592fa1e4be73973b452816d0ff4",
        ),
    ],
    "marker-fenced-is-no-ask": [],
    "selection-pending": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_77",
            "0a8889371d0b90648ff09857b6de24af8d36a9b2bfed183a7069818b3abf103c",
        ),
    ],
    "dispatch-pending": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
        ),
    ],
    "dispatch-timeout-stays-open": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
        ),
    ],
    "dispatch-answered-no-ask": [],
    "marker-copy-of-dispatch-one-ask": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
        ),
    ],
    "marker-with-options-copy-of-dispatch-one-ask": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
        ),
    ],
    "short-dispatch-does-not-hide-longer-marker": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m7#0",
            "9ced91a58ef304ae9e8f034d2192c82d7c64904a89f3af12ce735026b4ddb414",
        ),
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
            "ff0394554c5b00950fc0ab266cc1ce387925d17716a12b874a158f0e0f1aac5e",
        ),
    ],
    "decorated-marker-copy-is-a-second-ask": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m8#0",
            "992cca49949454c481fc88771a0652b156a1af7db07c6c89943df97d49cd227e",
        ),
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
            "1592e35004e1e18df6fc6171bdd3e943ee961d665d4a3572f4828ca206ca7f1e",
        ),
    ],
    "later-independent-marker-is-an-ask": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m10#0",
            "e1eb5fcbda0c8023541e2a94806b794b4f9af7206068dbb8b7c05f96962a6a5b",
        ),
    ],
    "marker-prefix-alone-copy-of-dispatch-one-ask": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
        ),
    ],
    "marker-case-and-blank-space-copy-of-dispatch-one-ask": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_Y",
            "81c7a4647dff9c96d7596330ec56e8d80454822626ac7afc570fe90550af36d0",
        ),
    ],
    "marker-copy-of-answered-dispatch-then-other-marker": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m14#0",
            "ade791052c3327dc3aa9419e9f32da04e027a621a70e0fa3704601a00fb5d188",
        ),
    ],
    "selection-other-result-leaves-it-open": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_A",
            "0a8889371d0b90648ff09857b6de24af8d36a9b2bfed183a7069818b3abf103c",
        ),
    ],
    "selection-two-asks-one-answered": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_B",
            "0a8889371d0b90648ff09857b6de24af8d36a9b2bfed183a7069818b3abf103c",
        ),
    ],
    "marker-unrelated-user-records-do-not-settle": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m15#0",
            "1391d83cb25c70d610433491ea62ec0adb4f29eb164c1bc841dd3d8a99c90615",
        ),
    ],
    "marker-later-human-reply-settles-no-ask": [],
    "marker-moved-on-stays-open": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m17#0",
            "1391d83cb25c70d610433491ea62ec0adb4f29eb164c1bc841dd3d8a99c90615",
        ),
    ],
    "selection-api-request-blob-copies-neither-mint-nor-settle": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_C",
            "0a8889371d0b90648ff09857b6de24af8d36a9b2bfed183a7069818b3abf103c",
        ),
    ],
    "marker-workers-own-later-message-settles-nothing": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:rec:g-m18#0",
            "e1eb5fcbda0c8023541e2a94806b794b4f9af7206068dbb8b7c05f96962a6a5b",
        ),
    ],
    "dispatch-refused-result-stays-open": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
        ),
    ],
    "dispatch-error-result-stays-open": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
            "30834bdc30a22daddabd99860c826f2f8f41e38461192efc2c4ba1009262915c",
        ),
    ],
    "dispatch-inner-double-quotes": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
            "7b3cb97fb385900b3a163cc1287a9d4a501e91d5c56ec40d0f6723235be8307f",
        ),
    ],
    "dispatch-apostrophe": [
        (
            "ask1:11111111-2222-3333-4444-555555555555:tu:toolu_X",
            "a1f61319f92d11beb3434f208c226dab54700b8d80b59426c7fb8e67d21a22ba",
        ),
    ],
}


def test_golden_baseline_of_every_existing_ask_form(tmp_path):
    actual = _golden_actual(tmp_path)
    assert set(actual) == set(GOLDEN), (
        "the golden test lists every fixture and case by name"
    )
    changed = {name for name in GOLDEN if actual[name] != GOLDEN[name]}
    assert changed == set(DISPATCH_QUESTION_CUT_ALLOWED), {
        n: (GOLDEN[n], actual[n]) for n in changed
    }


# --- the shared question reader and the copy rule (issue 1298, Task 17) ------------------------------


def test_a_question_with_inner_double_quotes_is_relayed_whole(tmp_path):
    command = 'orca-ide orchestration ask --question "say \\"owner words\\" now" --timeout-ms 1500000'
    (ask,) = _tail(tmp_path, [_text("user", "go"), _bash("toolu_Q", command)]).asks
    assert ask.question == 'say "owner words" now' and "unparsed" not in ask.quality


def test_a_question_with_an_apostrophe_written_quote_backslash_quote_quote_is_relayed_whole(
    tmp_path,
):
    command = "orca-ide orchestration ask --question 'it'\\''s fine to push?' --timeout-ms 1500000"
    (ask,) = _tail(tmp_path, [_text("user", "go"), _bash("toolu_Q", command)]).asks
    assert ask.question == "it's fine to push?"


def test_an_unbalanced_quote_keeps_the_full_marker_copy_and_flags_the_dispatch_ask(
    tmp_path,
):
    said = _text("assistant", "DECISION NEEDED: use A or B?")
    command = "orca-ide orchestration ask --question 'use A or B? --timeout-ms 1500000"
    tail = _tail(tmp_path, [said, _bash("toolu_U", command)])
    assert len(tail.asks) == 2 and _kinds(tail) == {"tu", "rec"}
    (dispatch,) = [a for a in tail.asks if a.kind == "dispatch"]
    assert "unparsed" in dispatch.quality


def test_a_block_with_field_lines_is_not_dropped_by_a_differing_dispatch_question(
    tmp_path,
):
    block = (
        "DECISION NEEDED: use A or B?\n"
        "Category: open-decision\n"
        "Context: two ways exist and none is chosen yet.\n"
        "Evidence: src/a.py"
    )
    said = _text("assistant", block)
    tail = _tail(
        tmp_path, [said, _bash("toolu_X", ORCA_ASK)]
    )  # the Bash question is the first line only
    assert len(tail.asks) == 2 and _kinds(tail) == {"tu", "rec"}


def test_a_block_with_field_lines_that_equals_the_dispatch_question_is_one_ask(
    tmp_path,
):
    block = (
        "use A or B?\nCategory: open-decision\n"
        "Context: two ways exist and none is chosen yet.\nEvidence: src/a.py"
    )
    said = _text("assistant", "DECISION NEEDED: " + block)
    command = f"orca-ide orchestration ask --question '{block}' --timeout-ms 1500000"
    tail = _tail(tmp_path, [said, _bash("toolu_X", command)])
    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_X"]


def test_the_dispatch_detector_keeps_answered_asks_for_the_shared_reader(tmp_path):
    from superclaude.cli.sweep import asks as sweep_asks

    records = [
        _bash("toolu_A", ORCA_ASK),
        _result("toolu_A"),
        _bash("toolu_B", ORCA_ASK),
    ]
    flags = [
        (a.tool_use_id, answered)
        for a, answered in sweep_asks._dispatch_all(records, SID, lambda _: None)
    ]
    assert flags == [("toolu_A", True), ("toolu_B", False)]
    assert [
        a.tool_use_id for a in sweep_asks._dispatch_asks(records, SID, lambda _: None)
    ] == ["toolu_B"]


# --- asks written into files (issue 1298, Task 18) -----------------------------------------------------

FILE_BLOCK = (
    "DECISION NEEDED: Which rollout order should the release train use?\n"
    "Category: open-decision\n"
    "Context: Two orders are possible and the team has not chosen one yet.\n"
    "Options:\n"
    "- First: ship the sweep part before the hook part\n"
    "- Second: ship the hook part before the sweep part\n"
    "Recommend: First (Agent triage): the sweep part is the safer start\n"
    "Evidence: src/superclaude/cli/sweep/asks.py"
)
OPTED_IN = (
    "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: x\n\n"
    + FILE_BLOCK
    + "\n"
)


def _write(
    tid: str, path: str, content: str, ts: str = "2026-12-02T10:00:00.000Z"
) -> dict:
    block = {
        "type": "tool_use",
        "id": tid,
        "name": "Write",
        "input": {"file_path": path, "content": content},
    }
    return _rec("assistant", [block], ts)


def _edit(tid: str, path: str, new_string: str) -> dict:
    block = {
        "type": "tool_use",
        "id": tid,
        "name": "Edit",
        "input": {"file_path": path, "old_string": "x", "new_string": new_string},
    }
    return _rec("assistant", [block], "2026-12-02T10:00:00.000Z")


def _file_asks(tmp_path, records):
    return [a for a in _tail(tmp_path, records).asks if a.kind == "file"]


@pytest.mark.parametrize("path", [".dev/holds/hold-1.md", ".dev/holds/hold-1.txt"])
def test_a_write_with_the_opt_in_line_is_a_file_ask_whatever_its_name(tmp_path, path):
    records = [_write("toolu_W", path, OPTED_IN), _result("toolu_W")]
    (ask,) = _file_asks(tmp_path, records)
    assert ask.ask_id == f"ask1:{SID}:tu:toolu_W#0"
    assert ask.source_path == path and ask.quality == ("unannounced",)
    assert ask.question.startswith("DECISION NEEDED: Which rollout order")


def test_an_edit_whose_new_string_holds_the_opt_in_is_a_file_ask(tmp_path):
    records = [_edit("toolu_E", "hold.md", OPTED_IN), _result("toolu_E")]
    (ask,) = _file_asks(tmp_path, records)
    assert ask.ask_id == f"ask1:{SID}:tu:toolu_E#0" and ask.source_path == "hold.md"


def test_the_legacy_file_form_is_a_file_ask_with_the_legacy_flag(tmp_path):
    text = "---\nneeds_human_decision: true\nstatus: OPEN\n---\n\n# Hold\n\n## Question\n\nMay we ship on Friday?\n\n## Notes\n\nnone\n"
    records = [_write("toolu_L", "holds/hold.md", text), _result("toolu_L")]
    (ask,) = _file_asks(tmp_path, records)
    assert ask.question == "May we ship on Friday?"
    assert ask.quality == ("legacy_form", "unannounced")


def test_an_opted_in_file_without_a_block_still_yields_its_legacy_ask(tmp_path):
    text = (
        "---\nask_format: 1\nneeds_human_decision: true\nstatus: OPEN\n---\n\n"
        "# Hold\n\n## Question\n\nMay we ship on Friday?\n\n## Notes\n\nnone\n"
    )
    records = [_write("toolu_F", "holds/hold.md", text), _result("toolu_F")]
    (ask,) = _file_asks(tmp_path, records)
    assert ask.question == "May we ship on Friday?"
    assert "legacy_form" in ask.quality


@pytest.mark.parametrize(
    "path,text",
    [
        (
            "REPORT.md",
            "# Reflect report\n\n```yaml\nstatus: needs_human_decision\n```\n\n## Question\n\nx?\n",
        ),
        ("return-contract.yaml", "status: partial\nneeds_human_decision: true\n"),
        (
            "tasklist.md",
            "---\nneeds_human_decision: true\n---\n\n## Reflect Verdict State\n\nx\n\n## Question\n\nx?\n",
        ),
        (
            "hold.md",
            "---\nneeds_human_decision: true\nstatus: RESOLVED\n---\n\n## Question\n\nx?\n",
        ),
        (
            "hold.md",
            "---\nask_format: 1\nask_status: answered\n---\n\n" + FILE_BLOCK + "\n",
        ),
        ("hold.md", "---\nask_format: 1\n---\n\nNo block here, only prose.\n"),
        ("notes.md", "Plain notes with no frontmatter and no marker.\n"),
    ],
    ids=[
        "reflect-report",
        "return-contract",
        "reflect-tasklist",
        "legacy-resolved",
        "ask-status-answered",
        "opt-in-without-a-block",
        "no-frontmatter",
    ],
)
def test_files_that_are_not_asks_mint_none(tmp_path, path, text):
    records = [_write("toolu_N", path, text), _result("toolu_N")]
    assert _file_asks(tmp_path, records) == []


def test_an_error_result_and_a_hook_denial_are_not_file_asks(tmp_path):
    error = _rec(
        "user",
        [
            {
                "type": "tool_result",
                "tool_use_id": "toolu_A",
                "content": "boom",
                "is_error": True,
            }
        ],
        "2026-12-02T10:01:00.000Z",
    )
    assert _file_asks(tmp_path, [_write("toolu_A", "h.md", OPTED_IN), error]) == []
    denied = _rec(
        "user",
        [
            {
                "type": "tool_result",
                "tool_use_id": "toolu_B",
                "content": "ask-format: this question does not match",
            }
        ],
        "2026-12-02T10:01:00.000Z",
    )
    assert _file_asks(tmp_path, [_write("toolu_B", "h.md", OPTED_IN), denied]) == []


def test_a_write_with_no_result_yet_is_a_file_ask_with_delivery_unknown(tmp_path):
    (ask,) = _file_asks(tmp_path, [_write("toolu_P", "h.md", OPTED_IN)])
    assert ask.quality == ("delivery_unknown", "unannounced")


def test_an_unknown_ask_format_version_still_counts_and_is_flagged(tmp_path):
    text = OPTED_IN.replace("ask_format: 1", "ask_format: 2")
    records = [_write("toolu_V", "h.md", text), _result("toolu_V")]
    (ask,) = _file_asks(tmp_path, records)
    assert ask.quality == ("unknown_version", "unannounced")


def test_one_write_with_two_blocks_gives_two_asks(tmp_path):
    second = FILE_BLOCK.replace("rollout order", "rollback plan")
    text = "---\nask_format: 1\n---\n\n" + FILE_BLOCK + "\n\n" + second + "\n"
    records = [_write("toolu_T", "h.md", text), _result("toolu_T")]
    asks = _file_asks(tmp_path, records)
    assert [a.ask_id.rsplit("#", 1)[1] for a in asks] == ["0", "1"]
    assert "rollback plan" in asks[1].question


def test_a_later_person_reply_settles_a_file_ask(tmp_path):
    records = [
        _write("toolu_S", "h.md", OPTED_IN),
        _result("toolu_S"),
        _text("user", "Take the first order.", ts="2026-12-02T10:30:00.000Z"),
    ]
    assert _file_asks(tmp_path, records) == []


# --- announcements, repair links, quality and fields (issue 1298, Task 19) ------------------------------

HOLD_PATH = "/work/holds/hold-1.md"
BLOCK_NAMING_THE_FILE = FILE_BLOCK.replace(
    "Evidence: src/superclaude/cli/sweep/asks.py", f"Evidence: {HOLD_PATH}"
)
HOLD_FILE = (
    "---\nask_format: 1\n---\n\n## In plain words\n\nBackground: x\n\n"
    + BLOCK_NAMING_THE_FILE
    + "\n"
)
BAD_BLOCK = (
    "DECISION NEEDED: Which rollout order should the release train use?\n"
    "Category: open-decision\n"
    "Options:\n"
    "- First: ship the sweep part before the hook part\n"
    "- Second: ship the hook part before the sweep part"
)


def _all_asks(tmp_path, records):
    return list(_tail(tmp_path, records).asks)


def test_an_equal_announcement_leaves_one_ask_under_the_write_id(tmp_path):
    said = _text("assistant", "I wrote the hold.\n\n" + BLOCK_NAMING_THE_FILE)
    records = [said, _write("toolu_W", HOLD_PATH, HOLD_FILE), _result("toolu_W")]
    (ask,) = _all_asks(tmp_path, records)
    assert ask.kind == "file" and ask.ask_id == f"ask1:{SID}:tu:toolu_W#0"
    assert "unannounced" not in ask.quality


def test_each_file_ask_is_matched_to_the_announcement_that_names_its_path(tmp_path):
    other_path = "/work/holds/hold-2.md"
    other_block = BLOCK_NAMING_THE_FILE.replace(HOLD_PATH, other_path)
    said = _text("assistant", BLOCK_NAMING_THE_FILE + "\n\n" + other_block)
    records = [
        said,
        _write("toolu_A", HOLD_PATH, HOLD_FILE),
        _result("toolu_A"),
        _write("toolu_B", other_path, HOLD_FILE.replace(HOLD_PATH, other_path)),
        _result("toolu_B"),
    ]
    asks = _all_asks(tmp_path, records)
    assert sorted(a.kind for a in asks) == [
        "file",
        "file",
    ]  # both announcements dropped
    assert all("unannounced" not in a.quality for a in asks)


def test_announcement_matching_stays_fast_for_hundreds_of_pairs():
    import time

    from superclaude.cli.sweep import asks as asks_module

    announcements, files, records = [], [], []
    for k in range(800):
        path = f"/work/holds/hold-{k}.md"
        block = BLOCK_NAMING_THE_FILE.replace(HOLD_PATH, path)
        records += [
            {"type": "assistant", "uuid": f"m{k}"},
            {"type": "assistant", "uuid": f"f{k}"},
        ]
        announcements.append(AskEvidence(f"m{k}", "marker", block, record_uuid=f"m{k}"))
        files.append(
            AskEvidence(f"f{k}", "file", block, record_uuid=f"f{k}", source_path=path)
        )
    index = {r["uuid"]: i for i, r in enumerate(records)}
    started = time.monotonic()
    kept = asks_module._dedupe_announcements(announcements, files, [], records, index)
    assert time.monotonic() - started < 5
    assert len(kept) == 800 and all(a.kind == "file" for a in kept)
    assert all("unannounced" not in a.quality for a in kept)


def _reference_dedupe_announcements(asks, files, answered_dispatch, records, index):
    """Oracle, do not edit: the pair loop of ``_dedupe_announcements`` before issue 1451."""
    drop: set[str] = set()
    kept_files: list[AskEvidence] = []
    humans = [k for k, r in enumerate(records) if asks_module._is_human_reply(r)]
    by_path: dict[str, list[tuple[AskEvidence, str, bool]]] = {}
    for answered, group in ((False, asks), (True, answered_dispatch)):
        for c in group:
            if c.kind not in ("marker", "dispatch"):
                continue
            block = asks_module._norm_block(asks_module._strip_marker(c.question))
            named_paths = {
                asks_module._norm_path(token)
                for token in ask_format.parse(c.question)["evidence"]
            }
            for named_path in named_paths:
                by_path.setdefault(named_path, []).append((c, block, answered))
    for f in files:
        path = f.source_path or ""
        named = False
        removed = False
        f_block = asks_module._norm_block(asks_module._strip_marker(f.question))
        m = index.get(f.record_uuid)
        for c, block, answered in by_path.get(asks_module._norm_path(path), []):
            n = index.get(c.record_uuid)
            if (
                m is None
                or n is None
                or asks_module._any_between(humans, min(m, n), max(m, n))
            ):
                continue
            named = True
            if block != f_block:
                continue
            if answered:
                removed = True
            else:
                drop.add(c.ask_id)
        if removed:
            continue
        kept_files.append(
            f
            if named
            else dataclasses.replace(
                f, quality=asks_module._merge_ids(f.quality, ("unannounced",))
            )
        )
    return [a for a in asks if a.ask_id not in drop] + kept_files


class _CountingIndex(dict):
    """A ``record uuid -> position`` index that counts how often it is read."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.reads = 0

    def get(self, key, default=None):
        self.reads += 1
        return super().get(key, default)

    def __getitem__(self, key):
        self.reads += 1
        return super().__getitem__(key)


def _same_path_reads(fn, n):
    """Index reads of ``fn`` for ``n`` file asks and ``n`` announcements that all name HOLD_PATH."""
    records = [{"type": "assistant", "uuid": f"r{i}"} for i in range(2 * n)]
    index = _CountingIndex({r["uuid"]: i for i, r in enumerate(records)})
    announcements = [
        AskEvidence(
            f"a{k}",
            "marker",
            BLOCK_NAMING_THE_FILE.replace("rollout order", f"rollout order {k}"),
            record_uuid=f"r{k}",
        )
        for k in range(n)
    ]
    files = [
        AskEvidence(
            f"f{k}",
            "file",
            BLOCK_NAMING_THE_FILE.replace("rollout order", f"rollback plan {k}"),
            record_uuid=f"r{n + k}",
            source_path=HOLD_PATH,
        )
        for k in range(n)
    ]
    kept = fn(announcements, files, [], records, index)
    return index.reads, kept


def test_same_path_matching_work_grows_linearly():
    reads_100, _ = _same_path_reads(asks_module._dedupe_announcements, 100)
    reads_200, kept = _same_path_reads(asks_module._dedupe_announcements, 200)
    assert reads_100 > 0
    assert reads_200 <= 2.5 * reads_100
    assert len(kept) == 400
    assert all("unannounced" not in a.quality for a in kept if a.kind == "file")


def test_the_counter_sees_the_reference_loop():
    reads_100, _ = _same_path_reads(_reference_dedupe_announcements, 100)
    reads_200, _ = _same_path_reads(_reference_dedupe_announcements, 200)
    assert reads_200 > 3 * reads_100


def _asst(uuid):
    return {"type": "assistant", "uuid": uuid}


def _human(uuid):
    return {
        "type": "user",
        "uuid": uuid,
        "message": {"content": "take the first order"},
    }


def _announce(ask_id, uuid, text=BLOCK_NAMING_THE_FILE, kind="dispatch"):
    return AskEvidence(ask_id, kind, text, record_uuid=uuid)


def _file_ask(ask_id, uuid, path=HOLD_PATH, text=BLOCK_NAMING_THE_FILE):
    return AskEvidence(ask_id, "file", text, record_uuid=uuid, source_path=path)


def _dedupe_checked(asks, files, answered_dispatch, records):
    """Kept ids and each kept file ask's quality, after checking the result against the oracle."""
    index = {r["uuid"]: i for i, r in enumerate(records)}
    kept = asks_module._dedupe_announcements(
        list(asks), list(files), list(answered_dispatch), records, index
    )
    reference = _reference_dedupe_announcements(
        list(asks), list(files), list(answered_dispatch), records, index
    )
    assert [(a.ask_id, a.quality) for a in kept] == [
        (a.ask_id, a.quality) for a in reference
    ]
    return [a.ask_id for a in kept], {
        a.ask_id: a.quality for a in kept if a.kind == "file"
    }


def test_a_person_reply_cut_is_not_crowded_out_by_older_answered_asks():
    # T1: 25 older answered announcements, each cut off by a person's reply, must not hide the marker.
    records = []
    for i in range(25):
        records += [_asst(f"ans{i}"), _human(f"h{i}")]
    records += [_asst("mk"), _asst("w")]
    answered = [_announce(f"ans-{i}", f"ans{i}") for i in range(25)]
    marker = _announce("mark-0", "mk", kind="marker")
    kept, quality = _dedupe_checked(
        [marker], [_file_ask("file-0", "w")], answered, records
    )
    assert kept == ["file-0"]
    assert quality["file-0"] == ()


def test_an_old_answered_dispatch_in_the_same_exchange_still_removes_the_file_ask():
    # T2: only the oldest of 25 answered announcements in the exchange has the equal block.
    other = BLOCK_NAMING_THE_FILE.replace("Recommend: First", "Recommend: Second")
    records = [_asst(f"ans{i}") for i in range(25)] + [_asst("w")]
    answered = [
        _announce(f"ans-{i}", f"ans{i}", BLOCK_NAMING_THE_FILE if i == 0 else other)
        for i in range(25)
    ]
    kept, _ = _dedupe_checked([], [_file_ask("file-0", "w")], answered, records)
    assert kept == []


def test_every_equal_open_announcement_in_one_exchange_is_dropped():
    # T3: more than 20 equal open announcements, every one of them is dropped.
    records = [_asst(f"d{i}") for i in range(25)] + [_asst("w")]
    opened = [_announce(f"d-{i}", f"d{i}") for i in range(25)]
    kept, quality = _dedupe_checked(opened, [_file_ask("file-0", "w")], [], records)
    assert kept == ["file-0"]
    assert quality["file-0"] == ()


_OTHER_BLOCK = BLOCK_NAMING_THE_FILE.replace("Recommend: First", "Recommend: Second")
_DOT_BLOCK = BLOCK_NAMING_THE_FILE.replace(HOLD_PATH, "./w/a.md")
_TWO_PATH_BLOCK = BLOCK_NAMING_THE_FILE.replace(HOLD_PATH, "w/a.md; w/b.md")

_EDGE_ROWS = {
    "reply-between-differing-text": (
        [_asst("a"), _human("h"), _asst("w")],
        [_announce("d-0", "a", _OTHER_BLOCK)],
        [_file_ask("file-0", "w")],
        [],
        ["d-0", "file-0"],
        {"file-0": ("unannounced",)},
    ),
    "differing-text-same-exchange": (
        [_asst("a"), _asst("w")],
        [_announce("d-0", "a", _OTHER_BLOCK)],
        [_file_ask("file-0", "w")],
        [],
        ["d-0", "file-0"],
        {"file-0": ()},
    ),
    "dot-slash-path-matches": (
        [_asst("a"), _asst("w")],
        [_announce("d-0", "a", _DOT_BLOCK)],
        [_file_ask("file-0", "w", "w/a.md", _DOT_BLOCK)],
        [],
        ["file-0"],
        {"file-0": ()},
    ),
    "candidate-uuid-missing-from-index": (
        [_asst("w")],
        [_announce("d-0", "zz")],
        [_file_ask("file-0", "w")],
        [],
        ["d-0", "file-0"],
        {"file-0": ("unannounced",)},
    ),
    "file-ask-uuid-missing-from-index": (
        [_asst("a")],
        [_announce("d-0", "a")],
        [_file_ask("file-0", "zz")],
        [],
        ["d-0", "file-0"],
        {"file-0": ("unannounced",)},
    ),
    "one-candidate-naming-two-paths": (
        [_asst("a"), _asst("w1"), _asst("w2")],
        [_announce("d-0", "a", _TWO_PATH_BLOCK)],
        [
            _file_ask("file-0", "w1", "w/a.md", _TWO_PATH_BLOCK),
            _file_ask("file-1", "w2", "w/b.md", _TWO_PATH_BLOCK),
        ],
        [],
        ["file-0", "file-1"],
        {"file-0": (), "file-1": ()},
    ),
    "two-file-asks-one-open-candidate": (
        [_asst("a"), _asst("w1"), _asst("w2")],
        [_announce("d-0", "a")],
        [_file_ask("file-0", "w1"), _file_ask("file-1", "w2")],
        [],
        ["file-0", "file-1"],
        {"file-0": (), "file-1": ()},
    ),
    "file-ask-without-source-path": (
        [_asst("a"), _asst("w")],
        [_announce("d-0", "a")],
        [
            AskEvidence(
                "file-0",
                "file",
                BLOCK_NAMING_THE_FILE,
                record_uuid="w",
                source_path=None,
            )
        ],
        [],
        ["d-0", "file-0"],
        {"file-0": ("unannounced",)},
    ),
    "answered-and-open-equal-in-one-slot": (
        [_asst("a"), _asst("b"), _asst("w")],
        [_announce("d-0", "a")],
        [_file_ask("file-0", "w")],
        [_announce("ans-0", "b")],
        [],
        {},
    ),
    "two-assistant-records-share-a-uuid": (
        # D-1: index keeps the later position of "s" (record 2), in the same exchange as "w".
        # A person's reply as the later holder of a shared uuid is the excluded case; the
        # record-type test of Task 5 guards it.
        [_asst("s"), _human("h"), _asst("s"), _asst("w")],
        [_announce("d-0", "s")],
        [_file_ask("file-0", "w")],
        [],
        ["file-0"],
        {"file-0": ()},
    ),
    "candidate-and-file-ask-on-one-record": (
        [_asst("a")],
        [_announce("d-0", "a")],
        [_file_ask("file-0", "a")],
        [],
        ["file-0"],
        {"file-0": ()},
    ),
}


@pytest.mark.parametrize("row", list(_EDGE_ROWS))
def test_pinned_matching_edges(row):
    records, asks, files, answered, want_ids, want_quality = _EDGE_ROWS[row]
    kept, quality = _dedupe_checked(asks, files, answered, records)
    assert kept == want_ids
    assert quality == want_quality


def _ask_id_reads(fn, n):
    """Reads of ``ask_id`` on ``n`` equal open announcements that ``n`` equal file asks all meet."""
    reads = [0]

    class _Counted(AskEvidence):
        def __getattribute__(self, name):
            if name == "ask_id":
                reads[0] += 1
            return super().__getattribute__(name)

    records = [_asst(f"r{i}") for i in range(2 * n)]
    index = {r["uuid"]: i for i, r in enumerate(records)}
    announcements = [
        _Counted(f"d-{k}", "dispatch", BLOCK_NAMING_THE_FILE, record_uuid=f"r{k}")
        for k in range(n)
    ]
    files = [_file_ask(f"file-{k}", f"r{n + k}") for k in range(n)]
    kept = fn(announcements, files, [], records, index)
    return reads[0], kept


def test_the_open_ids_of_a_key_are_added_to_drop_once():
    # ``drop`` is local to the function, so the adds are seen through reads of ``ask_id``.
    reads_100, _ = _ask_id_reads(asks_module._dedupe_announcements, 100)
    reads_200, kept = _ask_id_reads(asks_module._dedupe_announcements, 200)
    assert reads_100 > 0
    assert reads_200 <= 2.5 * reads_100
    assert len(kept) == 200 and all(a.kind == "file" for a in kept)
    assert all("unannounced" not in a.quality for a in kept)
    reference_100, _ = _ask_id_reads(_reference_dedupe_announcements, 100)
    reference_200, _ = _ask_id_reads(_reference_dedupe_announcements, 200)
    assert reference_200 > 3 * reference_100


_SCENE_PATHS = ("w/a.md", "./w/a.md", "w/b.md")


def _scene_block(rng, paths, variant=None):
    variant = variant or rng.choice(("First", "Second"))
    block = BLOCK_NAMING_THE_FILE.replace(HOLD_PATH, "; ".join(paths)).replace(
        "Recommend: First", f"Recommend: {variant}"
    )
    if rng.random() < 0.3:
        block = block.replace(
            "Category: open-decision",
            "Category:" + " " * rng.randint(2, 4) + "open-decision",
        )
    return block


def _heavy_specs(rng):
    """More than 20 candidates naming one path in one exchange, the oldest the only equal open one."""
    records = [_human(f"h{i}") for i in range(rng.randint(0, 2))]
    first = len(records)
    count = rng.randint(21, 30)
    records += [_asst(f"a{i}") for i in range(count)]
    specs: list[tuple[int, str, str, str | None]] = []
    for i in range(count):
        role = "open" if i == 0 else rng.choice(("open", "answered", "marker"))
        path = rng.choice(("w/a.md", "./w/a.md"))
        variant = "First" if i == 0 else "Second"
        specs.append((first + i, role, _scene_block(rng, [path], variant), None))
    for j in range(rng.randint(2, 4)):
        records.append(_asst(f"w{j}"))
        variant = "First" if j == 0 else "Second"
        specs.append(
            (len(records) - 1, "file", _scene_block(rng, ["w/a.md"], variant), "w/a.md")
        )
    return records, specs


def _normal_specs(rng):
    records: list[dict] = []
    specs: list[tuple[int, str, str, str | None]] = []
    for i in range(rng.randint(4, 40)):
        roll = rng.random()
        if roll < 0.2:
            records.append(_human(f"h{i}"))
        elif roll < 0.3:
            records.append(
                {
                    "type": "user",
                    "uuid": f"t{i}",
                    "message": {
                        "content": [
                            {"type": "tool_result", "tool_use_id": "x", "content": "ok"}
                        ]
                    },
                }
            )
        else:
            records.append(_asst(f"a{i}"))
            for _ in range(rng.choice((0, 1, 1, 2))):
                role = rng.choice(("file", "file", "marker", "open", "answered"))
                paths = rng.sample(_SCENE_PATHS, rng.choice((1, 2)))
                source = rng.choice(_SCENE_PATHS) if role == "file" else None
                if role == "file" and rng.random() < 0.8:
                    paths = [source]
                specs.append((i, role, _scene_block(rng, paths), source))
    return records, specs


def _scene(seed):
    """``(asks, files, answered_dispatch, records, index)`` for one seeded random transcript."""
    rng = random.Random(seed)
    records, specs = _heavy_specs(rng) if seed % 10 == 0 else _normal_specs(rng)
    if seed % 7 == 0:
        # D-1: two assistant records share one uuid; a person's reply is never the later holder.
        assistant = [k for k, r in enumerate(records) if r["type"] == "assistant"]
        if len(assistant) >= 2:
            first, second = sorted(rng.sample(assistant, 2))
            records[second]["uuid"] = records[first]["uuid"]
    index = {r["uuid"]: k for k, r in enumerate(records)}
    asks, files, answered = [], [], []
    for n, (position, role, text, source) in enumerate(specs):
        uuid = f"missing-{n}" if rng.random() < 0.05 else records[position]["uuid"]
        ask_id = f"{role}-{n}"
        if role == "file":
            files.append(
                AskEvidence(ask_id, "file", text, record_uuid=uuid, source_path=source)
            )
        elif role == "marker":
            asks.append(AskEvidence(ask_id, "marker", text, record_uuid=uuid))
        elif role == "open":
            asks.append(AskEvidence(ask_id, "dispatch", text, record_uuid=uuid))
        else:
            answered.append(AskEvidence(ask_id, "dispatch", text, record_uuid=uuid))
    return asks, files, answered, records, index


def _outcome(kept):
    return [(a.ask_id, a.kind, a.quality) for a in kept]


def test_dedupe_announcements_matches_the_reference_loop_on_random_scenes():
    dropped = removed = flagged = 0
    for seed in range(300):
        asks, files, answered, records, index = _scene(seed)
        got = asks_module._dedupe_announcements(
            list(asks), list(files), list(answered), records, index
        )
        want = _reference_dedupe_announcements(
            list(asks), list(files), list(answered), records, index
        )
        assert _outcome(got) == _outcome(want), f"seed {seed}"
        kept_ids = {a.ask_id for a in want}
        dropped += any(a.ask_id not in kept_ids for a in asks)
        removed += any(f.ask_id not in kept_ids for f in files)
        flagged += any("unannounced" in a.quality for a in want if a.kind == "file")
    assert dropped and removed and flagged


def _transcript_records(rng):
    """Real-shaped records: markers, Bash asks (some answered), a person's replies and file writes."""
    records = []
    for i in range(rng.randint(3, 12)):
        variant = rng.choice(("First", "Second"))
        block = BLOCK_NAMING_THE_FILE.replace(
            "Recommend: First", f"Recommend: {variant}"
        )
        path = rng.choice((HOLD_PATH, "/work/holds/hold-2.md"))
        block = block.replace(HOLD_PATH, path)
        piece = rng.choice(("bash", "bash-answered", "marker", "reply", "file", "file"))
        if piece.startswith("bash"):
            command = (
                f"orca-ide orchestration ask --question '{block}' --timeout-ms 1500000"
            )
            records.append(_bash(f"toolu_B{i}", command))
            if piece == "bash-answered":
                records.append(_result(f"toolu_B{i}"))
        elif piece == "marker":
            records.append(_text("assistant", "I wrote the hold.\n\n" + block))
        elif piece == "reply":
            records.append(_text("user", "take the first order"))
        else:
            content = HOLD_FILE.replace(HOLD_PATH, path).replace(
                "Recommend: First", f"Recommend: {variant}"
            )
            records += [_write(f"toolu_W{i}", path, content), _result(f"toolu_W{i}")]
    return records


def test_detect_asks_agrees_with_the_reference_loop_on_real_records(
    tmp_path, monkeypatch
):
    announced = unannounced = 0
    for seed in range(40):
        records = _transcript_records(random.Random(seed))
        got = _outcome(_tail(tmp_path, records).asks)
        with monkeypatch.context() as mp:
            mp.setattr(
                asks_module, "_dedupe_announcements", _reference_dedupe_announcements
            )
            want = _outcome(_tail(tmp_path, records).asks)
        assert got == want, f"seed {seed}"
        files = [q for _, kind, q in got if kind == "file"]
        announced += any("unannounced" not in q for q in files)
        unannounced += any("unannounced" in q for q in files)
    assert announced and unannounced


def test_every_ask_sits_on_an_assistant_record():
    command = f"orca-ide orchestration ask --question '{BLOCK_NAMING_THE_FILE}' --timeout-ms 1500000"
    records = [
        _text("user", "go"),
        _text("assistant", "I wrote the hold.\n\n" + BLOCK_NAMING_THE_FILE),
        _bash("toolu_D", command),
        _result("toolu_D"),
        _bash("toolu_O", command),
        _write("toolu_W", HOLD_PATH, HOLD_FILE),
        _result("toolu_W"),
    ]
    index = {r["uuid"]: k for k, r in enumerate(records)}

    def parse_time(value):
        return None

    markers = asks_module._marker_asks(records, SID, parse_time)
    dispatch = [a for a, _ in asks_module._dispatch_all(records, SID, parse_time)]
    files = asks_module._file_asks(records, SID, parse_time)
    assert markers and dispatch and files
    for ask in [*markers, *dispatch, *files]:
        assert records[index[ask.record_uuid]]["type"] == "assistant", ask.ask_id


def test_a_differing_announcement_keeps_both_asks(tmp_path):
    other = BLOCK_NAMING_THE_FILE.replace("Recommend: First", "Recommend: Second")
    said = _text("assistant", "I wrote the hold.\n\n" + other)
    records = [said, _write("toolu_W", HOLD_PATH, HOLD_FILE), _result("toolu_W")]
    asks = _all_asks(tmp_path, records)
    assert sorted(a.kind for a in asks) == ["file", "marker"]
    (file_ask,) = [a for a in asks if a.kind == "file"]
    assert (
        "unannounced" not in file_ask.quality
    )  # a message names the file, even if its text differs


def test_a_file_ask_that_no_message_names_gets_unannounced(tmp_path):
    records = [_write("toolu_W", HOLD_PATH, HOLD_FILE), _result("toolu_W")]
    (ask,) = _all_asks(tmp_path, records)
    assert "unannounced" in ask.quality


def test_an_answered_announcing_dispatch_ask_removes_the_file_ask(tmp_path):
    command = (
        "orca-ide orchestration ask --question '"
        + BLOCK_NAMING_THE_FILE
        + "' --timeout-ms 1500000"
    )
    records = [
        _bash("toolu_D", command),
        _result("toolu_D"),
        _write("toolu_W", HOLD_PATH, HOLD_FILE),
        _result("toolu_W"),
    ]
    assert _all_asks(tmp_path, records) == []


def test_an_open_announcing_dispatch_ask_is_removed_and_the_file_ask_stays(tmp_path):
    command = (
        "orca-ide orchestration ask --question '"
        + BLOCK_NAMING_THE_FILE
        + "' --timeout-ms 1500000"
    )
    records = [
        _bash("toolu_D", command),
        _write("toolu_W", HOLD_PATH, HOLD_FILE),
        _result("toolu_W"),
    ]
    (ask,) = _all_asks(tmp_path, records)
    assert ask.kind == "file"


def test_a_block_split_by_a_tool_call_is_relayed_with_its_quality_list(tmp_path):
    record = _rec(
        "assistant",
        [
            {
                "type": "text",
                "text": "DECISION NEEDED: Which rollout order should the release train use?\nCategory: open-decision",
            },
            {
                "type": "tool_use",
                "id": "toolu_L",
                "name": "Bash",
                "input": {"command": "ls"},
            },
            {"type": "text", "text": "Context: two orders exist.\nEvidence: src/a.py"},
        ],
        "2026-12-02T10:00:00.000Z",
    )
    (ask,) = [a for a in _all_asks(tmp_path, [record]) if a.kind == "marker"]
    assert "T2" in ask.quality


def test_an_unbalanced_fence_ask_is_relayed_with_its_quality_list(tmp_path):
    record = _text("assistant", "```\nDECISION NEEDED: real, the fence never closes")
    (ask,) = _all_asks(tmp_path, [record])
    assert ask.quality == ("legacy_marker",)


def test_a_bare_legacy_marker_gets_only_the_legacy_flag(tmp_path):
    (ask,) = _all_asks(
        tmp_path, [_text("assistant", "DECISION NEEDED: ship it today?")]
    )
    assert ask.quality == ("legacy_marker",)
    assert ask.fields is not None and ask.fields["category"] is None


def test_a_full_block_carries_its_parsed_fields(tmp_path):
    (ask,) = _all_asks(tmp_path, [_text("assistant", FILE_BLOCK)])
    assert ask.quality == ()
    assert ask.fields["category"] == "open-decision"
    assert [o["label"] for o in ask.fields["options"]] == ["First", "Second"]
    assert ask.fields["evidence"] == ["src/superclaude/cli/sweep/asks.py"]


def test_a_selection_ask_with_two_questions_gets_multi_question(tmp_path):
    block = {
        "type": "tool_use",
        "id": "toolu_M",
        "name": "AskUserQuestion",
        "input": {
            "questions": [
                {
                    "question": "Which order should the train use?",
                    "options": [
                        {
                            "label": "A (Recommended)",
                            "description": "ship the sweep first",
                        },
                        {"label": "B", "description": "ship the hook first"},
                    ],
                },
                {
                    "question": "Which branch should hold it?",
                    "options": [
                        {
                            "label": "main (Recommended)",
                            "description": "the default branch",
                        },
                        {"label": "integration", "description": "the testing branch"},
                    ],
                },
            ]
        },
    }
    (ask,) = _all_asks(
        tmp_path, [_rec("assistant", [block], "2026-12-02T10:00:00.000Z")]
    )
    assert ask.kind == "selection" and "multi_question" in ask.quality
    assert ask.fields["category"] is None and ask.fields["evidence"] == []
    assert [o["label"] for o in ask.fields["options"]] == [
        "A (Recommended)",
        "B",
        "main (Recommended)",
        "integration",
    ]


def test_a_selection_ask_without_a_recommended_label_is_flagged(tmp_path):
    (ask,) = _all_asks(tmp_path, [_selection("toolu_R")])
    assert ask.quality == ("no_recommended_label",)


def _refusal(
    text: str = "Stop hook feedback: ask-format: this question does not match the ask block.",
) -> dict:
    return _text("user", text, ts="2026-12-02T10:01:00.000Z")


def test_a_repair_after_a_refusal_is_linked_and_nothing_is_removed(tmp_path):
    first = _text("assistant", BAD_BLOCK)
    fixed = _text("assistant", FILE_BLOCK, ts="2026-12-02T10:02:00.000Z")
    asks = _all_asks(tmp_path, [first, _refusal(), fixed])
    assert len(asks) == 2  # the earlier ask stays in the output
    early, late = sorted(asks, key=lambda a: a.record_ts)
    assert early.repairs is None and late.repairs == early.ask_id
    assert "T2" in early.quality and "T2" not in late.quality


def test_a_repair_links_to_the_latest_of_many_identical_failing_asks(tmp_path):
    """Thirty equal bad markers now merge into one in `detect_asks` (issue 1452), so the lookback of
    `_annotate` is tested here on thirty hand-made asks."""
    from superclaude.cli.sweep import asks as sweep_asks

    bad = [
        _text("assistant", BAD_BLOCK, ts=f"2026-12-02T10:00:{k:02d}.000Z")
        for k in range(30)
    ]
    fixed = _text("assistant", FILE_BLOCK, ts="2026-12-02T10:02:00.000Z")
    records = [*bad, _refusal(), fixed]
    index = {r["uuid"]: k for k, r in enumerate(records)}

    def ask_of(record: dict, text: str) -> AskEvidence:
        return AskEvidence(
            ask_id=f"ask1:{SID}:rec:{record['uuid']}#0",
            kind="marker",
            question=text.removeprefix("DECISION NEEDED:").strip(),
            record_uuid=record["uuid"],
        )

    made = [ask_of(r, BAD_BLOCK) for r in bad] + [ask_of(fixed, FILE_BLOCK)]
    asks = sweep_asks._annotate(made, records, index)
    assert len(asks) == 31
    assert asks[-1].repairs == asks[-2].ask_id
    assert all(a.repairs is None for a in asks[:-1])


# --- equal marker asks of one session merge into the earliest copy (issue 1452, Task 1) ----------------


def _machine(ts: str) -> dict:
    """An injected wake record: a user record with `isMeta`, never a person's reply."""
    return _rec("user", [{"type": "text", "text": "wake up"}], ts, isMeta=True)


def _at(k: int) -> str:
    return f"2026-12-02T10:{k:02d}:00.000Z"


def _ask_id_of(record: dict) -> str:
    return f"ask1:{SID}:rec:{record['uuid']}#0"


def test_five_equal_marker_copies_with_machine_records_between_give_one_ask_with_the_earliest_id(
    tmp_path,
):
    copies = [_text("assistant", FILE_BLOCK, ts=_at(2 * k)) for k in range(5)]
    records = [r for k, c in enumerate(copies) for r in (c, _machine(_at(2 * k + 1)))]
    (ask,) = _tail(tmp_path, records).asks
    assert ask.ask_id == _ask_id_of(copies[0])
    assert ask.moved_on is True


def test_a_persons_reply_between_two_equal_marker_copies_leaves_the_later_copy_at_sweep_level(
    tmp_path,
):
    first = _text("assistant", FILE_BLOCK, ts=_at(0))
    reply = _text("user", "Take the first order.", ts=_at(1))
    second = _text("assistant", FILE_BLOCK, ts=_at(2))
    (ask,) = _tail(tmp_path, [first, reply, second]).asks
    assert ask.ask_id == _ask_id_of(second)


def test_a_persons_reply_between_two_equal_marker_copies_leaves_two_asks_in_the_ledger_reader():
    from superclaude.cli.asks.decision_ingest import _all_asks as ledger_all_asks

    first = _text("assistant", FILE_BLOCK, ts=_at(0))
    reply = _text("user", "Take the first order.", ts=_at(1))
    second = _text("assistant", FILE_BLOCK, ts=_at(2))
    found = ledger_all_asks([first, reply, second], SID)
    assert [a.ask_id for a in found] == [_ask_id_of(first), _ask_id_of(second)]


def test_a_b_a_marker_sequence_keeps_the_first_a_and_b(tmp_path):
    other = FILE_BLOCK.replace("rollout order", "rollback plan")
    a1 = _text("assistant", FILE_BLOCK, ts=_at(0))
    b = _text("assistant", other, ts=_at(1))
    a2 = _text("assistant", FILE_BLOCK, ts=_at(2))
    asks = sorted(_tail(tmp_path, [a1, b, a2]).asks, key=lambda a: a.record_ts)
    assert [a.ask_id for a in asks] == [_ask_id_of(a1), _ask_id_of(b)]


def test_equal_first_line_with_different_option_lines_stays_two_asks(tmp_path):
    other = FILE_BLOCK.replace(
        "- Second: ship the hook part before the sweep part",
        "- Second: ship both parts on the same day",
    )
    one = _text("assistant", FILE_BLOCK, ts=_at(0))
    two = _text("assistant", other, ts=_at(1))
    assert len(_tail(tmp_path, [one, two]).asks) == 2


def test_valid_marker_copies_that_differ_only_in_whitespace_merge(tmp_path):
    from superclaude.cli.sweep import ask_format

    spaced = FILE_BLOCK.replace("Context: Two", "Context:   Two") + "\n\n"
    assert ask_format.check(spaced, source="chat").result != "invalid"
    assert ask_format.check(FILE_BLOCK, source="chat").result != "invalid"
    one = _text("assistant", FILE_BLOCK, ts=_at(0))
    two = _text("assistant", spaced, ts=_at(1))
    (ask,) = _tail(tmp_path, [one, two]).asks
    assert ask.ask_id == _ask_id_of(one)


def test_the_same_marker_text_in_two_sessions_keeps_two_ids():
    from superclaude.cli.sweep.asks import detect_asks

    records = [_text("assistant", FILE_BLOCK, ts=_at(0))]
    (one,) = detect_asks(records, "session-one", lambda _: None)
    (two,) = detect_asks(records, "session-two", lambda _: None)
    assert one.ask_id != two.ask_id


def test_an_empty_marker_block_never_merges():
    from superclaude.cli.sweep import asks as sweep_asks

    empties = [
        AskEvidence(ask_id=f"ask1:{SID}:rec:e{k}#0", kind="marker", question=text)
        for k, text in enumerate(["", "   ", "\n"])
    ]
    assert sweep_asks._first_copies(empties) == empties


def test_equal_selection_dispatch_and_file_asks_stay_separate(tmp_path):
    records = [
        _selection("toolu_S1", ts=_at(0)),
        _selection("toolu_S2", ts=_at(1)),
        _bash("toolu_D1", ORCA_ASK, ts=_at(2)),
        _bash("toolu_D2", ORCA_ASK, ts=_at(3)),
        _write("toolu_F1", ".dev/holds/one.md", OPTED_IN, ts=_at(4)),
        _write("toolu_F2", ".dev/holds/two.md", OPTED_IN, ts=_at(5)),
    ]
    kinds = sorted(a.kind for a in _tail(tmp_path, records).asks)
    assert kinds == ["dispatch", "dispatch", "file", "file", "selection", "selection"]


def test_a_failing_copy_and_an_indentation_only_repaired_copy_stay_two_asks_and_keep_the_repairs_link(
    tmp_path,
):
    # one key line indented: the parser reads key lines at column 0 only, so the block fails (T2)
    indented = "\n".join(
        "  " + line if line.startswith("Evidence:") else line
        for line in FILE_BLOCK.split("\n")
    )
    failing = _text("assistant", indented, ts=_at(0))
    fixed = _text("assistant", FILE_BLOCK, ts=_at(2))
    early, late = sorted(
        _tail(tmp_path, [failing, _refusal(), fixed]).asks, key=lambda a: a.record_ts
    )
    assert early.ask_id == _ask_id_of(failing) and early.repairs is None
    assert late.ask_id == _ask_id_of(fixed) and late.repairs == early.ask_id


def test_two_equal_bad_markers_a_refusal_and_a_fixed_marker_link_the_repair_to_the_earliest_bad_copy(
    tmp_path,
):
    bad1 = _text("assistant", BAD_BLOCK, ts=_at(0))
    bad2 = _text("assistant", BAD_BLOCK, ts="2026-12-02T10:00:30.000Z")
    fixed = _text("assistant", FILE_BLOCK, ts=_at(2))
    early, late = sorted(
        _tail(tmp_path, [bad1, bad2, _refusal(), fixed]).asks,
        key=lambda a: a.record_ts,
    )
    assert early.ask_id == _ask_id_of(bad1)
    assert late.ask_id == _ask_id_of(fixed) and late.repairs == _ask_id_of(bad1)


def test_a_rewrite_after_a_persons_reply_is_not_linked(tmp_path):
    first = _text("assistant", BAD_BLOCK)
    reply = _text("user", "Please try again.", ts="2026-12-02T10:01:30.000Z")
    fixed = _text("assistant", FILE_BLOCK, ts="2026-12-02T10:02:00.000Z")
    asks = _all_asks(tmp_path, [first, _refusal(), reply, fixed])
    assert all(a.repairs is None for a in asks)


def test_a_rewrite_prompted_only_by_a_warning_is_not_linked(tmp_path):
    first = _text("assistant", BAD_BLOCK)
    fixed = _text("assistant", FILE_BLOCK, ts="2026-12-02T10:02:00.000Z")
    warning = _refusal("Stop hook feedback: a warning about something else.")
    asks = _all_asks(tmp_path, [first, warning, fixed])
    assert len(asks) == 2 and all(a.repairs is None for a in asks)


def test_a_rewrite_that_drops_an_option_is_not_linked(tmp_path):
    first = _text("assistant", BAD_BLOCK)
    shorter = FILE_BLOCK.replace(
        "- Second: ship the hook part before the sweep part\n", ""
    )
    fixed = _text("assistant", shorter, ts="2026-12-02T10:02:00.000Z")
    asks = _all_asks(tmp_path, [first, _refusal(), fixed])
    assert all(a.repairs is None for a in asks)


def test_detect_asks_still_returns_a_tuple_of_ask_evidence(tmp_path):
    asks = _tail(tmp_path, [_text("assistant", FILE_BLOCK)]).asks
    assert isinstance(asks, tuple) and all(isinstance(a, AskEvidence) for a in asks)


# --- replay of the coverage fixture (issue 1298, Task 22) ----------------------------------------------

COVERAGE_FIXTURE = FIXTURES / "ask-format-coverage.jsonl"
# The forms the slice 0 review observed. Each needs at least one example that is not synthetic.
OBSERVED_FORMS = (
    "marker",
    "selection",
    "dispatch",
    "announced-file-ask",
    "unannounced-write",
    "unmarked-chat",
)
# Forms with no sweep route: named as failed criteria here, never skipped. The hook heuristic only
# logs them and relays nothing, so the sweep reports no ask for them.
FAILED_CRITERIA = {
    "unmarked-chat": "no sweep route captures a question asked in chat with no marker line; the hook heuristic only logs it",
    "announced-file-ask": "an announced file ask whose file has no ask_format line and whose chat announcement has no marker line is read by no route; slice 0 found 2 of 3 such asks undetected",
    "unannounced-write": "a Markdown file with the block but no ask_format line and no announcement in chat is not read by the file route",
}
TOKEN_LIKE = re.compile(
    r"[A-Za-z0-9+/_=-]{32,}|sk-[A-Za-z0-9]{8,}|gh[pousr]_[A-Za-z0-9]{8,}|AKIA[0-9A-Z]{8,}"
    r"|eyJ[A-Za-z0-9_-]{8,}|[\w.+-]+@[\w-]+\.[\w.-]+|-----BEGIN"
)
REAL_NAMES = ("/home/", "/Users/", "coder", "ironbelly", "Ironbelly", "IronbellyOrg")


def _coverage_examples() -> list[dict]:
    return [
        json.loads(ln) for ln in COVERAGE_FIXTURE.read_text().splitlines() if ln.strip()
    ]


def _replay_problem(example: dict) -> str | None:
    """None when `detect_asks` gives what the example expects, else the reason."""
    from superclaude.cli.engine.clock import parse_time
    from superclaude.cli.sweep.asks import detect_asks

    expect = example["expect"]
    asks = detect_asks(example["records"], "ex-session", parse_time)
    if len(asks) != expect["count"]:
        return f"{len(asks)} asks, expected {expect['count']}"
    if not asks:
        return None
    (ask,) = asks
    if ask.kind != expect["kind"]:
        return f"kind {ask.kind}, expected {expect['kind']}"
    for part in expect.get("question_has", []):
        if part not in ask.question:
            return f"the field {part!r} is missing from the question"
    if "options" in expect and [lb for lb, _ in ask.options] != expect["options"]:
        return "the options differ"
    if "quality" in expect and list(ask.quality) != expect["quality"]:
        return f"quality {list(ask.quality)}, expected {expect['quality']}"
    if "source_path" in expect and ask.source_path != expect["source_path"]:
        return "the source path differs"
    return None


def _real_examples() -> list[dict]:
    return [e for e in _coverage_examples() if e["records"]]


def _is_synthetic(example: dict) -> bool:
    """Synthetic by name, or by content: any records holding the opt-in line are never replay evidence."""
    return example["example"].startswith("synthetic") or "ask_format" in json.dumps(
        example["records"]
    )


@pytest.mark.parametrize("example", _real_examples(), ids=lambda e: e["example"])
def test_the_replay_gives_exactly_the_expected_ask_with_every_field_intact(example):
    assert _replay_problem(example) is None, example["example"]


def test_a_replay_example_with_a_field_dropped_fails():
    """Changing an example so a field is dropped makes the replay fail (no example passes by luck)."""
    kept = 0
    for example in _real_examples():
        parts = example["expect"].get("question_has") or []
        for part in parts:
            if not part.startswith(
                ("Category:", "Context:", "Recommend:", "Evidence:")
            ):
                continue
            # Drop the field from the records only; the expectation stays as it is.
            dropped = json.dumps(example["records"]).replace("\\n" + part, "")
            dropped = dropped.replace(part, "")
            mutated = {**example, "records": json.loads(dropped)}
            if mutated["records"] == example["records"]:
                continue
            assert _replay_problem(mutated) is not None, (example["example"], part)
            kept += 1
    assert kept >= 4


def test_every_observed_form_has_a_replay_example_that_is_not_synthetic():
    real = {e["form"] for e in _real_examples() if not _is_synthetic(e)}
    assert set(OBSERVED_FORMS) <= real
    # The opt-in line is newer than the logs: no example named derived/ may carry it.
    assert not [
        e["example"]
        for e in _real_examples()
        if e["example"].startswith("derived/") and _is_synthetic(e)
    ]


def test_synthetic_examples_carry_the_label_and_are_never_replay_evidence():
    synthetic = [e for e in _real_examples() if e["example"].startswith("synthetic")]
    assert synthetic, "the ask_format: 1 forms are present as synthetic examples"
    labels = {e["example"] for e in _real_examples() if e["form"] not in ("negative",)}
    assert all(
        name.startswith(
            ("derived/", "synthetic", "short-session/", "helper-transcript/")
        )
        for name in labels
    )
    assert any(e["example"].startswith("short-session/") for e in _real_examples())
    assert any(e["example"].startswith("helper-transcript/") for e in _real_examples())


def test_the_three_file_negatives_are_in_the_fixture_and_mint_no_ask():
    negatives = [e for e in _real_examples() if e["form"] == "negative"]
    assert len(negatives) == 3 and all(_replay_problem(e) is None for e in negatives)


def test_forms_with_no_sweep_route_are_named_as_failed_criteria_not_skipped():
    named = {
        e["expect"]["failed_criterion"]
        for e in _real_examples()
        if "failed_criterion" in e["expect"]
    }
    assert named == set(FAILED_CRITERIA)
    assert set(FAILED_CRITERIA) <= set(OBSERVED_FORMS)
    for form in named:
        (example,) = [
            e for e in _real_examples() if e["expect"].get("failed_criterion") == form
        ]
        assert example["example"].startswith("derived/"), form
        assert example["form"] == form
        assert example["expect"]["count"] == 0
        assert (
            _replay_problem(example) is None
        )  # the sweep reports no ask for it: a recorded failure
        assert FAILED_CRITERIA[form]


def test_the_fixture_holds_no_token_like_string_and_no_real_name():
    text = COVERAGE_FIXTURE.read_text()
    assert TOKEN_LIKE.findall(text) == []
    for name in REAL_NAMES:
        assert name not in text, name


def test_machine_prefixes_and_nudges_are_public_and_still_reject_replies():
    """Issue 989: the decision ledger reads the public names; the private aliases stay."""
    from superclaude.cli.sweep import asks as sweep_asks

    assert sweep_asks.MACHINE_PREFIXES is sweep_asks._INJECTED_PREFIXES
    assert sweep_asks.NUDGES is sweep_asks._NUDGES
    assert sweep_asks.MACHINE_PREFIXES and sweep_asks.NUDGES
    for prefix in sweep_asks.MACHINE_PREFIXES:
        assert not sweep_asks._is_human_reply(_text("user", f"{prefix} body"))
    for nudge in sweep_asks.NUDGES:
        assert not sweep_asks._is_human_reply(_text("user", nudge))
        assert not sweep_asks._is_human_reply(_text("user", nudge.upper() + "."))
    assert sweep_asks._is_human_reply(_text("user", "Yes, ship it."))


# ------------------------------------------- a background job notice is no reply (issue 1700)


def _notice(tid: str = "toolu_job", path: str = "/tmp/x.output") -> dict:
    """The record Claude Code writes when a background job finishes."""
    return _rec(
        "user",
        f"<task-notification>\n<tool-use-id>{tid}</tool-use-id>\n"
        f"<output-file>{path}</output-file>\n<status>completed</status>\n"
        "</task-notification>",
        "2026-12-02T10:02:00.000Z",
    )


def _hold_announcement() -> dict:
    return _bash("toolu_A", _ask_command(BLOCK_NAMING_THE_FILE))


def _hold_write() -> list[dict]:
    return [_write("toolu_W", HOLD_PATH, HOLD_FILE), _result("toolu_W")]


@pytest.mark.parametrize(
    "records",
    [
        lambda: [_hold_announcement(), _notice(), *_hold_write()],
        lambda: [*_hold_write(), _hold_announcement(), _notice()],
    ],
    ids=["ask-notice-write", "write-ask-notice"],
)
def test_a_notice_does_not_keep_a_question_file_from_its_announcement(
    tmp_path, records
):
    (ask,) = _all_asks(tmp_path, records())
    assert ask.ask_id == f"ask1:{SID}:tu:toolu_W#0"


def test_a_persons_reply_or_other_words_still_keep_two_questions(tmp_path):
    reply = _text("user", "Ask me again.")
    two = _all_asks(tmp_path, [_hold_announcement(), reply, *_hold_write()])
    assert sorted(a.kind for a in two) == ["dispatch", "file"]
    other = _bash(
        "toolu_A", _ask_command(BLOCK_NAMING_THE_FILE.replace("rollout", "rollback"))
    )
    two = _all_asks(tmp_path, [other, _notice(), *_hold_write()])
    assert sorted(a.kind for a in two) == ["dispatch", "file"]
    # the reply settles the file written before it
    (ask,) = _all_asks(tmp_path, [*_hold_write(), reply, _hold_announcement()])
    assert ask.kind == "dispatch"


def test_the_backward_read_goes_past_a_notice_to_an_open_question_file(
    tmp_path, small_limits
):
    busy = [_text("assistant", "w" * 1000) for _ in range(40)]
    later = [_text("assistant", "w" * 1000) for _ in range(25)]
    tail = _tail(tmp_path, [*_hold_write(), *busy, _notice(), *later])
    assert [a.ask_id for a in tail.asks] == [f"ask1:{SID}:tu:toolu_W#0"]


# ------------------------------------------- one rule for an ask's own result (issue 1700)

NO_OUTPUT = "(Bash completed with no output)"


def _json_answer(answer: str | None = "Use A.", **extra) -> str:
    """An ``ask --json`` result: keep-alive lines, then the object Orca prints."""
    result = {"answer": answer, "timedOut": False, "timeoutMs": 1500000, **extra}
    body = json.dumps({"ok": True, "result": result}, indent=2)
    return '{"_keepalive":true}\n{"_keepalive":true}\n' + body


@pytest.mark.parametrize(
    "result",
    [_json_answer(), "1", "true", '{"_keepalive":true}\nUse A.'],
    ids=["answered-json", "one", "true", "text-after-keepalive"],
)
def test_an_asks_own_answer_settles_it(tmp_path, result):
    assert _open(tmp_path, [_bash("toolu_X", ORCA_ASK), _says("toolu_X", result)]) == []


@pytest.mark.parametrize(
    "result",
    [
        "",
        "  \n",
        NO_OUTPUT,
        '{"_keepalive":true}\n',
        _json_answer(None, timedOut=True),
        _json_answer(None),
        _json_answer(""),
        _json_answer(cancelled=True),
        RECEIPT_JSON,
        GAVE_UP,
    ],
    ids=[
        "empty",
        "blank",
        "no-output",
        "keepalive-only",
        "timed-out",
        "null-answer",
        "empty-answer",
        "cancelled",
        "receipt",
        "gave-up",
    ],
)
def test_an_asks_own_result_without_an_answer_keeps_it_open(tmp_path, result):
    records = [_bash("toolu_X", ORCA_ASK), _says("toolu_X", result)]
    assert _open(tmp_path, records) == ["toolu_X"]


# ------------------------------------------- a late result read from a job's output (issue 1700)

OUTPUT = "/tmp/x.output"  # the file BACKGROUND names
EXIT0 = "[exited with code 0]"


def _numbered(text: str) -> str:
    """A whole ``Read`` of a finished job's file: numbered lines, then one empty numbered line."""
    return "".join(f"{n}\t{line}\n" for n, line in enumerate(text.split("\n"), 1)) + (
        f"{text.count(chr(10)) + 2}\t"
    )


def _finished(*lines: str, code: int = 0) -> str:
    return "\n".join(['{"_keepalive":true}', *lines, f"[exited with code {code}]"])


def _read(tid: str, path: str = OUTPUT, **extra) -> dict:
    block = {
        "type": "tool_use",
        "id": tid,
        "name": "Read",
        "input": {"file_path": path, **extra},
    }
    return _rec("assistant", [block], "2026-12-02T10:00:00.000Z")


def _reads(tid: str, text: str, path: str = OUTPUT, **extra) -> list[dict]:
    return [_read(tid, path, **extra), _says(tid, _numbered(text))]


def _job(tid: str, command: str) -> list[dict]:
    return [_bash(tid, command), _says(tid, BACKGROUND)]


def _notice_of(tid: str, path: str = OUTPUT) -> dict:
    text = (
        f"<task-notification>\n<task-id>b1</task-id>\n<tool-use-id>{tid}</tool-use-id>\n"
        f"<output-file>{path}</output-file>\n<status>completed</status>\n"
        "</task-notification>"
    )
    return _rec("user", text, "2026-12-02T10:01:00.000Z")


PRETTY = json.dumps(json.loads(_json_check(("msg_1", "A")).split("\n", 1)[1]), indent=2)


def _waited() -> list[dict]:
    """A sent ask, then a background ``check --wait`` and its notice."""
    return [*_sent(), *_job("toolu_C", CHECK), _notice_of("toolu_C")]


@pytest.mark.parametrize("output", [REPLY, PRETTY], ids=["plain", "pretty-json"])
@pytest.mark.parametrize("how", ["read", "cat", "cat-quoted"])
def test_a_reply_read_from_a_background_checks_output_settles_the_ask(
    tmp_path, how, output
):
    text = _finished(output)
    command = f"cat {OUTPUT}" if how == "cat" else f"cat '{OUTPUT}'"
    late = (
        _reads("toolu_R", text) if how == "read" else _checked("toolu_R", text, command)
    )
    assert _open(tmp_path, _waited()) == ["toolu_X"]
    assert _open(tmp_path, [*_waited(), *late]) == []


def test_a_read_with_a_reminder_block_is_still_whole(tmp_path):
    body = _numbered(_finished(REPLY)) + "\n<system-reminder>\nnote\n</system-reminder>"
    late = [_read("toolu_R"), _says("toolu_R", body)]
    assert _open(tmp_path, [*_waited(), *late]) == []


def test_a_job_moved_to_the_background_is_found_by_its_notice(tmp_path):
    records = [*_sent(), _bash("toolu_C", CHECK), _says("toolu_C", MOVED)]
    records += [_notice_of("toolu_C"), *_reads("toolu_R", _finished(REPLY))]
    assert _open(tmp_path, records) == []


@pytest.mark.parametrize(
    "output",
    ["Use A.", _json_answer()],
    ids=["plain", "json"],
)
def test_a_background_asks_own_finished_output_settles_it(tmp_path, output):
    records = [*_job("toolu_X", ORCA_ASK), _notice_of("toolu_X")]
    assert _open(tmp_path, records) == ["toolu_X"]
    assert _open(tmp_path, [*records, *_reads("toolu_R", _finished(output))]) == []


@pytest.mark.parametrize(
    "late",
    [
        lambda: _checked("toolu_R", _finished(REPLY), f"tail -n 2 {OUTPUT}"),
        lambda: _checked("toolu_R", _finished(REPLY), f"ls -l {OUTPUT}"),
        lambda: _checked("toolu_R", _finished(REPLY), f"wc -l {OUTPUT}"),
        lambda: _checked("toolu_R", _finished(REPLY), f"cat {OUTPUT} /tmp/y"),
        lambda: _reads("toolu_R", _finished(REPLY), offset=2),
        lambda: _reads("toolu_R", _finished(REPLY), limit=9),
        lambda: _reads("toolu_R", _finished(REPLY), path="/tmp/y.output"),
        lambda: _reads("toolu_R", _finished(RECEIPT)),
        lambda: _reads("toolu_R", _finished()),
        lambda: _reads("toolu_R", _finished(REPLY, code=1)),
        lambda: _reads("toolu_R", '{"_keepalive":true}\n' + REPLY),
        lambda: [
            _read("toolu_R"),
            _says("toolu_R", _numbered(_finished(REPLY)), is_error=True),
        ],
    ],
    ids=[
        "tail",
        "ls",
        "wc",
        "cat-two-files",
        "offset",
        "limit",
        "other-file",
        "receipt-only",
        "keepalive-only",
        "exit-1",
        "still-running",
        "read-error",
    ],
)
def test_anything_but_a_whole_read_of_a_finished_answer_keeps_the_ask_open(
    tmp_path, late
):
    assert _open(tmp_path, [*_waited(), *late()]) == ["toolu_X"]


def test_a_background_peek_check_answers_nothing(tmp_path):
    records = [*_sent(), *_job("toolu_C", CHECK + " --peek"), _notice_of("toolu_C")]
    assert _open(tmp_path, [*records, *_reads("toolu_R", _finished(REPLY))]) == [
        "toolu_X"
    ]


@pytest.mark.parametrize("notice", [True, False], ids=["notice", "no-notice"])
def test_a_late_reply_never_closes_an_ask_sent_after_the_job_started(tmp_path, notice):
    records = [*_sent("toolu_1"), *_job("toolu_C", CHECK)]
    records += [_notice_of("toolu_C")] if notice else []
    records += [*_sent("toolu_2"), *_reads("toolu_R", _finished(REPLY))]
    assert _open(tmp_path, records) == ["toolu_2"]


@pytest.mark.parametrize("result", [BACKGROUND, MOVED], ids=["background", "moved"])
def test_a_late_reply_never_closes_an_ask_sent_before_the_job_reported_background(
    tmp_path, result
):
    # issue 1758: the newer ask goes out after the check started, before its background result
    records = [*_sent("toolu_1"), _bash("toolu_C", CHECK), *_sent("toolu_2")]
    records += [_says("toolu_C", result), _notice_of("toolu_C")]
    records += _reads("toolu_R", _finished(REPLY))
    assert _open(tmp_path, records) == ["toolu_2"]


@pytest.mark.parametrize(
    "late",
    [_finished(RECEIPT), _finished(REPLY, code=1), '{"_keepalive":true}\n' + REPLY],
    ids=["receipt-only", "exit-1", "still-running"],
)
def test_a_doubtful_late_result_in_the_overlapping_order_keeps_both_asks_open(
    tmp_path, late
):
    records = [*_sent("toolu_1"), _bash("toolu_C", CHECK), *_sent("toolu_2")]
    records += [_says("toolu_C", BACKGROUND), _notice_of("toolu_C")]
    records += _reads("toolu_R", late)
    assert _open(tmp_path, records) == ["toolu_1", "toolu_2"]


REPLY_2 = "msg_2 status from run:run_1\n  Re: Question\n  Use B."
REPLY_3 = REPLY_2.replace("msg_2", "msg_3")


def _overlapping(*late: str) -> list[dict]:
    """Ask 1, a check started, ask 2, the check's background result, its late text."""
    records = [*_sent("toolu_1"), _bash("toolu_C", CHECK), *_sent("toolu_2")]
    records += [_says("toolu_C", BACKGROUND), _notice_of("toolu_C")]
    return records + _reads("toolu_R", _finished(*late))


def test_a_late_reply_meant_for_the_newer_ask_still_settles_the_older_one(tmp_path):
    # known limit: a reply does not name its ask, so the text of this reply ("Use B.",
    # written for ask 2) changes nothing; the older ask is settled, the newer stays open
    assert _open(tmp_path, _overlapping(REPLY_2)) == ["toolu_2"]


@pytest.mark.parametrize(
    "late", [(REPLY, REPLY_2), (REPLY_2, REPLY)], ids=["1-2", "2-1"]
)
def test_two_late_replies_in_the_overlapping_order_settle_only_the_older_ask(
    tmp_path, late
):
    # known limit: only ask 1 was out when the check started, so the second reply settles nothing
    assert _open(tmp_path, _overlapping(*late)) == ["toolu_2"]


@pytest.mark.parametrize("again, still_open", [(REPLY_2, ["toolu_2"]), (REPLY_3, [])])
def test_after_two_late_replies_only_a_new_reply_settles_the_newer_ask(
    tmp_path, again, still_open
):
    # known limit: the second late reply's id is used up, so printing it again settles nothing
    records = _overlapping(REPLY, REPLY_2) + _checked("toolu_D", again)
    assert _open(tmp_path, records) == still_open


def test_an_old_reply_above_the_receipt_in_late_text_leaves_the_own_ask_open(tmp_path):
    records = [*_job("toolu_X", f"{CHECK} && {ORCA_ASK}"), _notice_of("toolu_X")]
    records += _reads("toolu_R", _finished(REPLY, RECEIPT))
    assert _open(tmp_path, records) == ["toolu_X"]


# ------------------------------------------- an answer returned by ``ask --resume`` (issue 1700)

MSG = "msg_1cebaa22ba17"  # the id of RECEIPT
RESUME = f"orca-ide orchestration ask --resume {MSG} --timeout-ms 1500000"
TIMED_OUT = f"Timed out after 1500000 ms. Resume with --resume {MSG}."


def _resumed(result: str, command: str = RESUME, **extra) -> list[dict]:
    return [_bash("toolu_W", command), _says("toolu_W", result, **extra)]


@pytest.mark.parametrize("answer", ["Use A.", _json_answer()], ids=["plain", "json"])
@pytest.mark.parametrize(
    "first",
    [RECEIPT, RECEIPT_JSON, TIMED_OUT],
    ids=["receipt", "receipt-json", "timeout"],
)
def test_a_resumed_asks_result_settles_the_question_it_resumes(tmp_path, first, answer):
    records = [_bash("toolu_X", ORCA_ASK), _says("toolu_X", first)]
    assert _open(tmp_path, records) == ["toolu_X"]
    assert _open(tmp_path, [*records, *_resumed(answer)]) == []


def test_a_background_resume_is_read_from_its_output(tmp_path):
    records = [*_sent(), *_job("toolu_W", RESUME), _notice_of("toolu_W")]
    assert _open(tmp_path, records) == ["toolu_X"]
    records += _reads("toolu_R", _finished("Use A."))
    assert _open(tmp_path, records) == []


@pytest.mark.parametrize(
    ("result", "extra"),
    [
        (TIMED_OUT, {}),
        (_json_answer(None, timedOut=True), {"is_error": True}),
        ("Error: Exit code 1", {"is_error": True}),
        (RECEIPT, {}),
        (BACKGROUND, {}),
        (GAVE_UP, {}),
        (NO_OUTPUT, {}),
    ],
    ids=[
        "timeout",
        "timed-out-json",
        "error",
        "receipt",
        "background",
        "gave-up",
        "no-output",
    ],
)
def test_a_resume_without_an_answer_keeps_the_question_open(tmp_path, result, extra):
    records = [*_sent(), *_resumed(result, **extra)]
    assert _open(tmp_path, records) == ["toolu_X"]


def test_a_resume_of_another_id_answers_nothing(tmp_path):
    command = RESUME.replace(MSG, "msg_other")
    records = [*_sent(), *_resumed("Use A.", command)]
    assert _open(tmp_path, records) == ["toolu_X"]


def test_a_resume_settles_only_the_question_it_names(tmp_path):
    second = [
        _bash("toolu_Y", _ask_command("DECISION NEEDED: use C or D?")),
        _says("toolu_Y", RECEIPT.replace(MSG, "msg_2")),
    ]
    records = [*_sent(), *second, *_resumed("Use A.")]
    assert _open(tmp_path, records) == ["toolu_Y"]


def test_a_timed_out_background_ask_is_settled_by_its_resume(tmp_path):
    records = [*_job("toolu_X", ORCA_ASK), _notice_of("toolu_X")]
    records += _reads("toolu_R", _finished(TIMED_OUT, code=1))
    assert _open(tmp_path, records) == ["toolu_X"]
    assert _open(tmp_path, [*records, *_resumed("Use A.")]) == []


def test_a_line_that_only_ends_with_the_exit_trailer_is_a_running_job(tmp_path):
    late = _reads("toolu_R", f"{REPLY}\necho {EXIT0}")
    assert _open(tmp_path, [*_waited(), *late]) == ["toolu_X"]


@pytest.mark.parametrize("layout", ["compact", "pretty"])
def test_a_json_receipt_after_a_check_keeps_its_id_for_the_resume(tmp_path, layout):
    receipt = RECEIPT_JSON
    if layout == "pretty":
        receipt = json.dumps(json.loads(RECEIPT_JSON), indent=2)
    above = "msg_1 status from run:run_1\n  Re: Question\n  Run --resume msg_other."
    records = [
        _bash("toolu_X", f"{CHECK} && {ORCA_ASK}"),
        _says("toolu_X", f"{above}\n{receipt}"),
    ]
    assert _open(tmp_path, records) == ["toolu_X"]
    other = _resumed("Use B.", RESUME.replace(MSG, "msg_other"))
    assert _open(tmp_path, [*records, *other]) == ["toolu_X"]
    assert _open(tmp_path, [*records, *_resumed("Use A.")]) == []


# ------------------------------------------- what a check printed is not the ask's output

NOTICE_MSG = (
    "msg_9 status from run:run_1\n  Re: Question\n  Decide it yourself and say what you chose.\n"
    "\nReply: orca-ide orchestration reply --id msg_9 --body '...'"
)
SLOW_MSG = "msg_9 status from run:run_1\n  Re: Question\n  Raise the timeout."


@pytest.mark.parametrize(
    "above",
    [
        NOTICE_MSG,
        SLOW_MSG,
        _json_check(("msg_9", "Decide it yourself and say what you chose.")),
    ],
    ids=["notice", "timeout-word", "json-check"],
)
def test_a_checks_message_does_not_reject_the_asks_own_answer(tmp_path, above):
    command = f"{CHECK} && {ORCA_ASK} --wait"
    records = [_bash("toolu_X", command), _says("toolu_X", f"{above}\nUse A.")]
    assert _open(tmp_path, records) == []


def test_a_checks_message_alone_is_not_the_asks_answer(tmp_path):
    command = f"{CHECK} && {ORCA_ASK} --wait"
    records = [_bash("toolu_X", command), _says("toolu_X", SLOW_MSG)]
    assert _open(tmp_path, records) == ["toolu_X"]


@pytest.mark.parametrize(
    "above",
    [
        "msg_9 status from run:run_1\n  Re: Question\n  Run --resume msg_other.",
        _json_check(("msg_9", "Run --resume msg_other.")),
    ],
    ids=["plain", "json-check"],
)
def test_a_timed_out_background_ask_takes_no_id_from_a_checks_message(tmp_path, above):
    records = [*_job("toolu_X", f"{CHECK} && {ORCA_ASK}"), _notice_of("toolu_X")]
    records += _reads("toolu_R", _finished(above, TIMED_OUT, code=1))
    other = _resumed("Use B.", RESUME.replace(MSG, "msg_other"))
    assert _open(tmp_path, [*records, *other]) == ["toolu_X"]
    assert _open(tmp_path, [*records, *_resumed("Use A.")]) == []


@pytest.mark.parametrize("above", [None, NOTICE_MSG], ids=["alone", "after-a-message"])
def test_an_answer_that_starts_with_a_message_id_is_still_an_answer(tmp_path, above):
    command = f"{CHECK} && {ORCA_ASK} --wait"
    result = "msg_abc123 is the one to resume."
    if above:
        result = f"{above}\n{result}"
    records = [_bash("toolu_X", command), _says("toolu_X", result)]
    assert _open(tmp_path, records) == []


def _pasted(body: str) -> str:
    """The shape Claude Code stores a long typed message in: the closing tag repeats the id."""
    return f'\n\n<pasted_content id="9618">\n{body}\n</pasted_content id="9618">\n'


def test_a_coordinator_line_stored_as_a_paste_or_merged_is_not_a_persons_reply():
    line = '[coordinator] For your question q-ab12cd ("Ship it?"): Pick: yes'
    quoted_opening = f"you sent `{line}` but I want the other one"
    own_words_then_paste = "my half typed words " + _pasted(line)
    for text in (
        _pasted("[coordinator] go on with task 2"),
        _pasted(line),
        "half typed words " + line,
        quoted_opening,
        own_words_then_paste,
    ):
        assert not asks_module._is_human_reply(_text("user", text)), text
    for text in (
        _pasted("Yes, ship it."),
        _pasted("[coordinator] go on") + "and my own words",
    ):
        assert asks_module._is_human_reply(_text("user", text)), text


def test_the_tail_scans_run_once_per_transcript(monkeypatch):
    seen = []
    real = asks_module._is_human_reply

    def counted(record):
        seen.append(1)
        return real(record)

    records = [_text("assistant", f"step {n}") for n in range(200)]
    monkeypatch.setattr(asks_module, "_is_human_reply", counted)

    asks_module.detect_asks(records, SID, lambda _: None)

    assert len(seen) <= 5 * len(records)  # a scan per record would be over 20000
