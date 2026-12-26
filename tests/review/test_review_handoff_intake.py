"""Tests for the /sc:handoff log intake (capture, reduce, redact).

Every log is synthetic and lives under tmp_path. No complete secret literal lives
in this file: the canary token is built at run time from a prefix and a random
suffix.
"""

from __future__ import annotations

import hashlib
import json
import os
import secrets
import string

import pytest

from superclaude.cli.review.handoff import intake
from superclaude.cli.review.handoff.intake import (
    PROJECTORS,
    IntakeError,
    capture,
    reduce,
    sniff,
)
from superclaude.cli.review.handoff.roles import Budget

ALNUM = string.ascii_letters + string.digits
LINE_CAP = Budget().line_cap


def canary() -> str:
    return "ghs_" + "".join(secrets.choice(ALNUM) for _ in range(40))


def jl(*records: dict) -> str:
    return "".join(json.dumps(r) + "\n" for r in records)


def user(text, ln: int = 0) -> dict:
    stamp = f"2026-01-01T00:00:{ln % 60:02d}Z"
    return {
        "type": "user",
        "timestamp": stamp,
        "message": {"role": "user", "content": text},
    }


def assistant(*blocks: dict) -> dict:
    return {
        "type": "assistant",
        "message": {"role": "assistant", "content": list(blocks)},
    }


def text_block(text: str) -> dict:
    return {"type": "text", "text": text}


def tool_result(content, **extra) -> dict:
    block = {"type": "tool_result", "tool_use_id": "t1", "content": content}
    return {"type": "user", "message": {"role": "user", "content": [block | extra]}}


def write_log(tmp_path, text: str, name: str = "session.jsonl"):
    path = tmp_path / name
    path.write_bytes(text.encode("utf-8"))
    return path


def run(tmp_path, text: str, name: str = "session.jsonl"):
    cap = capture(write_log(tmp_path, text, name))
    return cap, reduce(cap, tmp_path / "run")


def frozen(reduced) -> list[dict]:
    return [json.loads(line) for line in reduced.lines]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


# ---- capture ---------------------------------------------------------------


def test_capture_records_identity_size_and_hashes(tmp_path):
    data = jl(user("one"), user("two")).encode()
    path = write_log(tmp_path, data.decode())
    cap = capture(path)
    info = os.stat(path)
    assert (cap.device, cap.inode, cap.mtime_ns) == (
        info.st_dev,
        info.st_ino,
        info.st_mtime_ns,
    )
    assert cap.captured_size == cap.covered_end == len(data)
    assert cap.pending_tail_bytes == 0
    assert cap.captured_sha256 == cap.covered_sha256 == sha(data)


def test_capture_ignores_bytes_appended_after_capture(tmp_path):
    path = write_log(tmp_path, jl(user("one"), assistant(text_block("two"))))
    cap = capture(path)
    with open(path, "ab") as handle:
        handle.write(jl(user("three"), user("four")).encode())
    reduced = reduce(cap, tmp_path / "run")
    assert reduced.frozen_lines == 2
    assert len(reduced.frozen_path.read_text().splitlines()) == 2
    assert capture(path).captured_size > cap.captured_size


def test_half_written_last_line_is_excluded_and_counted(tmp_path):
    whole = jl(user("one"), user("two")).encode()
    tail = b'{"type":"user","message":{"role":"us'
    path = tmp_path / "s.jsonl"
    path.write_bytes(whole + tail)
    cap = capture(path)
    assert cap.covered_end == len(whole)
    assert cap.pending_tail_bytes == len(tail)
    assert cap.captured_sha256 == sha(whole + tail)
    assert cap.covered_sha256 == sha(whole)
    assert reduce(cap, tmp_path / "run").frozen_lines == 2


def test_prefix_changed_is_detected(tmp_path):
    path = write_log(tmp_path, jl(user("one"), user("two")))
    cap = capture(path)
    path.write_bytes(path.read_bytes().replace(b"one", b"ONE"))
    with pytest.raises(IntakeError) as caught:
        reduce(cap, tmp_path / "run")
    assert caught.value.reason == "prefix_changed"
    assert not (tmp_path / "run" / intake.FROZEN_FILE).exists()


@pytest.mark.parametrize(
    ("content", "reason"),
    [(b"", "empty_log"), (b'{"type":"user"', "empty_log")],
)
def test_empty_log_raises(tmp_path, content, reason):
    path = tmp_path / "s.jsonl"
    path.write_bytes(content)
    with pytest.raises(IntakeError, match=reason) as caught:
        capture(path)
    assert caught.value.reason == reason


def test_blank_only_log_raises_empty_log(tmp_path):
    cap = capture(write_log(tmp_path, "\n  \n\n"))
    with pytest.raises(IntakeError) as caught:
        reduce(cap, tmp_path / "run")
    assert caught.value.reason == "empty_log"


def test_missing_file_raises_unreadable_log(tmp_path):
    with pytest.raises(IntakeError, match="unreadable_log") as caught:
        capture(tmp_path / "nope.jsonl")
    assert caught.value.reason == "unreadable_log"


def test_log_with_only_attachments_raises_no_conversation(tmp_path):
    cap = capture(
        write_log(tmp_path, jl(*({"type": "attachment", "n": i} for i in range(4))))
    )
    with pytest.raises(IntakeError, match="no_conversation") as caught:
        reduce(cap, tmp_path / "run")
    assert caught.value.reason == "no_conversation"
    assert not (tmp_path / "run" / intake.FROZEN_FILE).exists()


# ---- sniff -----------------------------------------------------------------


def _lines(valid: int, invalid: int) -> list[str]:
    return ['{"type":"user"}'] * valid + ["not json"] * invalid


@pytest.mark.parametrize(
    ("valid", "invalid", "expected"),
    [
        (17, 3, "text"),
        (18, 2, "jsonl"),
        (20, 0, "jsonl"),
        (5, 0, "jsonl"),
        (4, 1, "text"),
    ],
)
def test_sniff_threshold_is_ninety_percent_of_first_twenty(valid, invalid, expected):
    assert sniff(_lines(valid, invalid)) == expected


def test_sniff_only_looks_at_the_first_twenty_non_empty_lines():
    assert sniff(_lines(18, 2) + ["not json"] * 30) == "jsonl"
    assert sniff(["", "  "] + _lines(5, 0)) == "jsonl"


@pytest.mark.parametrize(
    ("lines", "suffix"),
    [
        (_lines(5, 0), ".log"),
        ([], ".jsonl"),
        (["", " "], ".jsonl"),
        (['{"a":1}'] * 5, ".jsonl"),  # objects without a type key
        (["[1]", '"x"'], ".jsonl"),
    ],
)
def test_sniff_gives_text_when_a_condition_fails(lines, suffix):
    assert sniff(lines, suffix=suffix) == "text"


# ---- reduce ----------------------------------------------------------------


def test_frozen_has_one_line_per_covered_line_in_the_same_order(tmp_path):
    text = (
        jl(user("one"))
        + "\n"  # blank line
        + "not json\n"
        + jl({"type": "attachment"}, assistant(text_block("two")))
        + '{"type":"user","half'
    )
    cap, reduced = run(tmp_path, text)
    out = reduced.frozen_path.read_text().splitlines()
    assert len(out) == reduced.frozen_lines == 5
    assert [json.loads(line)["ln"] for line in out] == [1, 2, 3, 4, 5]
    assert json.loads(out[1]) == {"ln": 2, "x": "blank"}
    assert reduced.frozen_path.stat().st_mode & 0o777 == 0o600
    assert cap.pending_tail_bytes == len('{"type":"user","half')


def test_unknown_types_are_stubbed_and_counted(tmp_path):
    token = canary()
    _, reduced = run(
        tmp_path,
        jl(
            user("hi"),
            {"type": "file-history-snapshot", "body": "x"},
            {"type": "attachment", "body": token},
            {"type": "attachment", "body": "y"},
            {"type": "api-request-route", "route": token},
            assistant(text_block("ok")),
        ),
    )
    lines = frozen(reduced)
    assert lines[1] == {"ln": 2, "x": "file-history-snapshot"}
    assert lines[2] == {"ln": 3, "x": "attachment"}
    assert lines[4] == {"ln": 5, "x": "api-request-route"}
    assert reduced.type_histogram == {
        "api-request-route": 1,
        "attachment": 2,
        "file-history-snapshot": 1,
    }
    assert token not in "".join(reduced.lines)


def test_allowlisted_types_are_projected(tmp_path):
    _, reduced = run(
        tmp_path,
        jl(
            user("hello", 1),
            {"type": "system", "content": "sys text", "junk": "x"},
            {"type": "queue-operation", "operation": "enqueue", "content": "queued"},
            {"type": "queue-operation", "operation": "dequeue", "content": "gone"},
            {"type": "summary", "summary": "compacted"},
            {**user("long summary"), "isCompactSummary": True},
        ),
    )
    lines = frozen(reduced)
    assert lines[0] == {
        "ln": 1,
        "type": "user",
        "ts": "2026-01-01T00:00:01Z",
        "content": [{"type": "text", "text": "hello"}],
    }
    assert lines[1] == {"ln": 2, "type": "system", "text": "sys text"}
    assert lines[2]["text"] == "queued"
    assert "text" not in lines[3] and "gone" not in reduced.lines[3]
    assert lines[4]["text"] == "compacted"
    assert lines[5]["compact"] is True
    assert reduced.type_histogram == {}


def test_projector_registry_is_the_allowlist_and_an_extension_point(
    tmp_path, monkeypatch
):
    assert set(PROJECTORS) == {
        "user",
        "assistant",
        "system",
        "queue-operation",
        "summary",
    }
    monkeypatch.setitem(
        PROJECTORS, "custom", lambda ln, rec, cut: {"ln": ln, "type": "custom", "v": 1}
    )
    _, reduced = run(tmp_path, jl(user("hi"), {"type": "custom", "z": 2}))
    assert frozen(reduced)[1] == {"ln": 2, "type": "custom", "v": 1}


def test_text_blocks_keep_head_and_tail_with_marker(tmp_path):
    body = "H" * 4000 + "M" * 4000 + "T" * 2000
    _, reduced = run(tmp_path, jl(user("hi"), assistant(text_block(body))))
    text = frozen(reduced)[1]["content"][0]["text"]
    assert text == "H" * 4000 + "[...4000 chars cut]" + "T" * 2000
    short = "x" * 6000
    _, reduced = run(
        tmp_path, jl(user("hi"), assistant(text_block(short))), name="b.jsonl"
    )
    assert frozen(reduced)[1]["content"][0]["text"] == short


def test_tool_inputs_keep_only_the_listed_keys(tmp_path):
    use = {
        "type": "tool_use",
        "name": "Bash",
        "id": "t1",
        "input": {
            "command": "c" * 2000,
            "file_path": "/tmp/x.py",
            "pattern": "p",
            "description": "d",
            "subagent_type": "s",
            "content": "BODYTEXT",
            "old_string": "OLDTEXT",
        },
    }
    _, reduced = run(tmp_path, jl(user("hi"), assistant(use)))
    block = frozen(reduced)[1]["content"][0]
    assert block["name"] == "Bash"
    assert block["input"] == {
        "command": "c" * 800 + "[...1200 chars cut]",
        "file_path": "/tmp/x.py",
        "pattern": "p",
        "description": "d",
        "subagent_type": "s",
    }
    assert "BODYTEXT" not in reduced.lines[1] and "OLDTEXT" not in reduced.lines[1]


def test_tool_results_keep_is_error_and_600_head_and_tail(tmp_path):
    body = "A" * 600 + "M" * 1800 + "Z" * 600
    listed = [{"type": "text", "text": body}]
    _, reduced = run(
        tmp_path,
        jl(
            user("hi"),
            tool_result(body, is_error=True),
            tool_result(listed),
            tool_result("ok"),
        ),
    )
    cut = "A" * 600 + "[...1800 chars cut]" + "Z" * 600
    results = [frozen(reduced)[i]["content"][0] for i in (1, 2, 3)]
    assert results[0] == {"type": "tool_result", "is_error": True, "content": cut}
    assert results[1] == {"type": "tool_result", "is_error": False, "content": cut}
    assert results[2]["content"] == "ok"
    assert "tool_use_id" not in reduced.lines[1]


def test_thinking_blocks_are_dropped(tmp_path):
    record = assistant(
        {"type": "thinking", "thinking": "PRIVATE-THOUGHT", "signature": "sig"},
        {"type": "redacted_thinking", "data": "PRIVATE-DATA"},
        text_block("visible"),
    )
    _, reduced = run(tmp_path, jl(user("hi"), record))
    assert frozen(reduced)[1]["content"] == [{"type": "text", "text": "visible"}]
    assert (
        "PRIVATE" not in "".join(reduced.lines) and "thinking" not in reduced.lines[1]
    )


def test_canary_never_reaches_frozen_and_is_counted(tmp_path):
    token = canary()
    use = {"type": "tool_use", "name": "Bash", "input": {"command": f"curl -H {token}"}}
    _, reduced = run(
        tmp_path,
        jl(
            user(f"my key is {token}"),
            assistant(use, text_block(f"I saw {token}")),
            tool_result(f"output {token} end"),
        ),
    )
    assert token not in reduced.frozen_path.read_text()
    assert token not in "".join(reduced.lines)
    assert reduced.redactions["github_token"] == 4


def test_key_deny_list_runs_on_records_before_projection(tmp_path):
    value = "plain-looking-value"
    record = {**user("hi"), "token": value}
    _, reduced = run(tmp_path, jl(record))
    assert value not in reduced.lines[0]
    assert reduced.redactions["key_deny_list"] == 1


def test_a_new_key_word_and_a_text_line_of_issue_1930(tmp_path):
    value = "".join(secrets.choice(string.ascii_letters) for _ in range(19))
    record = {**user("hi"), "passphrase": value}
    _, reduced = run(tmp_path, jl(record))
    assert value not in reduced.lines[0]
    assert reduced.redactions["key_deny_list"] == 1

    value = "".join(secrets.choice(ALNUM) for _ in range(40))
    (tmp_path / "text").mkdir()
    log = "note " + "secret={v}".format(v=value) + "\n"
    _, reduced = run(tmp_path / "text", log, name="session.log")
    assert reduced.format == "text"
    assert value not in "".join(reduced.lines)
    assert reduced.redactions["secret_assignment"] == 1


def test_no_line_exceeds_line_cap_and_the_last_prompts_keep_up_to_the_cap(tmp_path):
    prompts = [user(f"{i}" + "p" * 7000, i) for i in range(7)]
    many = assistant(*(text_block("w" * 9000) for _ in range(10)))
    final = user("F" * 12000)
    _, reduced = run(tmp_path, jl(*prompts, many, final))
    assert all(len(line) <= LINE_CAP for line in reduced.lines)
    assert all(
        len(line) <= LINE_CAP for line in reduced.frozen_path.read_text().splitlines()
    )
    texts = [frozen(reduced)[i]["content"][0]["text"] for i in range(7)]
    # 8 human prompts: the first 3 get the normal cut, the last 5 are kept whole
    assert all("chars cut]" in t for t in texts[:3])
    assert all("chars cut]" not in t for t in texts[3:])
    last = frozen(reduced)[8]["content"][0]["text"]
    assert last.startswith("F") and "chars cut]" in last


def test_twelve_thousand_character_last_prompt_fits_the_cap(tmp_path):
    _, reduced = run(tmp_path, jl(user("first"), user("L" * 12000)))
    last = reduced.lines[-1]
    assert len(last) <= LINE_CAP
    assert "chars cut]" in last


def test_a_smaller_line_cap_from_a_budget_is_obeyed(tmp_path):
    cap = capture(write_log(tmp_path, jl(user("x" * 5000))))
    reduced = reduce(cap, tmp_path / "run", budget=Budget(line_cap=1000))
    assert all(len(line) <= 1000 for line in reduced.lines)


def test_invalid_later_lines_go_to_the_text_projector(tmp_path):
    token = canary()
    good = jl(*(user(f"m{i}") for i in range(9)))  # 9 of 10 lines parse: still JSONL
    _, reduced = run(tmp_path, good + f"{{broken {token}\n")
    assert reduced.format == "jsonl"
    assert reduced.invalid_lines == 1
    assert frozen(reduced)[9]["type"] == "text"
    assert "broken" in frozen(reduced)[9]["text"]
    assert token not in "".join(reduced.lines)
    assert reduced.redactions["github_token"] == 1


def test_text_log_is_projected_line_by_line(tmp_path):
    token = canary()
    log = f"first line\n\nsecond {token}\n"
    cap, reduced = run(tmp_path, log, name="session.log")
    assert reduced.format == "text" and reduced.invalid_lines == 0
    assert reduced.frozen_lines == 3
    lines = frozen(reduced)
    assert lines[0] == {"ln": 1, "type": "text", "text": "first line"}
    assert lines[1] == {"ln": 2, "x": "blank"}
    assert token not in "".join(reduced.lines)
    assert [r["text"] for _, r in reduced.records()] == [
        "first line",
        "",
        f"second {token}",
    ]


def test_records_yield_the_full_uncut_record(tmp_path):
    token = canary()
    body = "A" * 3000 + token
    _, reduced = run(tmp_path, jl(user("hi"), tool_result(body)))
    cut_line = reduced.lines[1]
    assert len(cut_line) < 1500 and token not in cut_line
    records = list(reduced.records())
    assert [ln for ln, _ in records] == [1, 2]
    block = records[1][1]["message"]["content"][0]
    assert block["content"] == body


def test_source_does_not_name_the_run_state_file():
    source = open(intake.__file__, encoding="utf-8").read()
    assert "run" + ".json" not in source
