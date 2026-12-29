"""Unit tests of the scripted gateway in the API retry hang harness (issue 1264)."""

from __future__ import annotations

import argparse
import json
import socket
import time
import urllib.error
import urllib.request
from pathlib import Path

import pytest

from tests.skills import api_retry_hang_harness as harness
from tests.skills.api_retry_hang_harness import (
    TOOL_CALLS,
    Gateway,
    ProbeTerminal,
    Session,
    describe_hang,
    escape_and_clear,
    longest_gap_without_turn_record,
    main,
    screen_busy,
    terminal_busy,
    type_resume,
)

CAPTURES = Path(__file__).parent / "fixtures" / "api_retry_hang"


def test_terminal_busy_reads_the_newest_status_line_of_the_kept_captures():
    # Escape writes no log record, so the second Escape is decided from the terminal
    assert terminal_busy((CAPTURES / "silent-2-hang.pty").read_bytes()) is True
    assert terminal_busy((CAPTURES / "silent-3-after-escape.pty").read_bytes()) is False
    assert terminal_busy((CAPTURES / "error-2-hang.pty").read_bytes()) is False
    assert terminal_busy(b"no status line yet") is None


@pytest.mark.parametrize("body", ["exit 0", "exec node /opt/claude/cli.js"])
def test_a_launcher_script_is_refused_before_anything_starts(
    tmp_path, monkeypatch, capsys, body
):
    launcher = tmp_path / "claude"
    launcher.write_text(f"#!/bin/sh\n{body}\n")
    launcher.chmod(0o755)
    out = tmp_path / "out"
    monkeypatch.setattr(
        "sys.argv", ["harness", "--out", str(out), "--claude", str(launcher)]
    )
    with pytest.raises(SystemExit) as stopped:
        main()
    assert stopped.value.code == 2
    assert "is a launcher script" in capsys.readouterr().err
    assert not out.exists()


@pytest.fixture
def gateway(tmp_path):
    control = tmp_path / "control"
    control.write_text("error")
    server = Gateway(control, slow_seconds=0.2, slow_piece_seconds=0.1).start()
    yield server
    server.stop()


def _post(gateway: Gateway, stream: bool = False, timeout: float = 5.0):
    request = urllib.request.Request(
        f"http://127.0.0.1:{gateway.port}/v1/messages",
        data=json.dumps({"model": "harness-model", "stream": stream}).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read().decode()


def test_control_file_switches_error_to_answer_without_restart(gateway):
    with pytest.raises(urllib.error.HTTPError) as caught:
        _post(gateway)
    assert caught.value.code == 500
    assert caught.value.headers["x-should-retry"] == "true"
    gateway.control.write_text("answer")
    assert json.loads(_post(gateway))["content"] == [{"type": "text", "text": "OK"}]
    assert [r["behaviour"] for r in gateway.requests] == ["error", "answer"]


def test_control_file_switches_silent_to_answer_without_restart(gateway):
    gateway.control.write_text("silent")
    with pytest.raises((socket.timeout, TimeoutError, urllib.error.URLError)):
        _post(gateway, timeout=1.0)
    gateway.control.write_text("answer")
    body = _post(gateway, stream=True)
    assert '"text": "OK"' in body
    assert "event: message_stop" in body


@pytest.mark.parametrize("word", ["bash", "question"])
def test_tool_request_returns_each_tool_call(gateway, word):
    gateway.control.write_text(f"tool_request {word}")
    name, tool_input = TOOL_CALLS[word]
    plain = json.loads(_post(gateway))
    assert plain["stop_reason"] == "tool_use"
    assert plain["content"][0]["name"] == name
    assert plain["content"][0]["input"] == tool_input
    streamed = _post(gateway, stream=True)
    assert f'"name": "{name}"' in streamed
    assert '"stop_reason": "tool_use"' in streamed


def test_slow_answer_is_valid_and_sent_in_pieces(gateway):
    gateway.control.write_text("slow")
    body = _post(gateway, stream=True)
    assert body.count('"text": "."') == 2
    assert "event: message_stop" in body


def test_unknown_behaviour_is_refused(gateway):
    gateway.control.write_text("anything-else")
    with pytest.raises(ValueError):
        gateway.behaviour()


def test_rate_limit_answers_429_with_the_ordered_wait(gateway):
    gateway.control.write_text("rate_limit")
    with pytest.raises(urllib.error.HTTPError) as caught:
        _post(gateway)
    assert caught.value.code == 429
    assert caught.value.headers["retry-after"] == "300"
    assert gateway.requests[-1]["tools"] is False


@pytest.mark.parametrize(
    ("tail", "shown"),
    [
        (["500 error · Retrying in 36s · attempt 8/10"], True),
        (["429 rate limit · retrying", "  in 5m 0s"], True),
        (["✻ Working…", "esc to interrupt"], False),
        ([], False),
    ],
)
def test_the_countdown_is_seen_in_any_case_and_across_lines(tail, shown):
    assert harness.shows_countdown({"tail": tail}) is shown


class RetryClient:
    """Stands in for the terminal and the client: a countdown, then a held request."""

    def __init__(self, gateway_of, countdown=True):
        self.gateway_of, self.countdown, self.closed = gateway_of, countdown, False
        self.handle = "term_fake"

    def read(self):
        line = "retrying in 3s" if self.countdown else "no retry line"
        return {"tail": [line]}

    def send(self, text, enter=False):
        pass

    def close(self):
        self.closed = True


def _retry_probe(tmp_path, monkeypatch, behaviour, countdown=True):
    made: list[Gateway] = []

    class Recorded(Gateway):
        def __init__(self, control):
            super().__init__(control)
            made.append(self)

    term = RetryClient(lambda: made[0], countdown)

    def wait(condition, cap_s):
        if condition.__name__ == "held":  # the client asks again once silent is set
            made[0].requests.append({"at": 0, "behaviour": "silent", "tools": True})
        return bool(condition())

    monkeypatch.setattr(harness, "Gateway", Recorded)
    monkeypatch.setattr(harness, "ProbeTerminal", lambda command: term)
    monkeypatch.setattr(harness, "idle_prompt", lambda screen: True)
    monkeypatch.setattr(harness, "_wait", wait)
    monkeypatch.setattr(harness.time, "sleep", lambda seconds: None)
    args = argparse.Namespace(claude="/bin/true", out=tmp_path)
    result = harness.run_retry_probe(behaviour, tmp_path, args)
    assert term.closed
    return result, sorted(p.name for p in tmp_path.glob("probe-retry-*.json"))


@pytest.mark.parametrize(
    ("behaviour", "labels"),
    [
        ("error", ["after-countdown", "countdown"]),
        ("rate_limit", ["after-countdown", "countdown-later", "countdown"]),
    ],
)
def test_a_retry_case_saves_the_live_and_the_left_over_screen(
    tmp_path, monkeypatch, behaviour, labels
):
    result, files = _retry_probe(tmp_path, monkeypatch, behaviour)
    assert files == [f"probe-retry-{behaviour}-{label}.json" for label in labels]
    assert result["held_request_seen"] and "failed" not in result


def test_a_retry_case_without_a_countdown_keeps_the_screen_and_fails(
    tmp_path, monkeypatch
):
    result, files = _retry_probe(tmp_path, monkeypatch, "error", countdown=False)
    assert result["failed"] == "no countdown"
    assert files == ["probe-retry-error-countdown.json"]


def test_the_retry_probe_runs_only_its_two_cases(tmp_path, monkeypatch, capsys):
    ran = []
    monkeypatch.setattr(
        harness,
        "run_retry_probe",
        lambda behaviour, out, args: ran.append(behaviour) or {"run": behaviour},
    )
    monkeypatch.setattr(harness, "run_probe", None)  # calling it would fail a case
    args = argparse.Namespace(out=tmp_path, retry_cases=harness.RETRY_RUNS)
    assert harness.retry_probe_main(args, "9.9") == 0
    assert ran == ["error", "rate_limit"]
    assert (tmp_path / "retry-probe-result.json").is_file()
    ran.clear()
    args.retry_cases = ("rate_limit-45", "rate_limit-90")
    assert harness.retry_probe_main(args, "9.9") == 0
    assert ran == ["rate_limit-45", "rate_limit-90"]  # the first result file stays
    name = "retry-probe-result-rate_limit-45-rate_limit-90.json"
    assert (tmp_path / name).is_file()


def test_a_rate_limit_case_orders_the_wait_it_names(gateway):
    gateway.control.write_text("rate_limit 45")
    with pytest.raises(urllib.error.HTTPError) as caught:
        _post(gateway)
    assert caught.value.headers["retry-after"] == "45"


def test_a_case_with_seconds_is_read_twice(tmp_path, monkeypatch):
    _, files = _retry_probe(tmp_path, monkeypatch, "rate_limit-45")
    assert "probe-retry-rate_limit-45-countdown-later.json" in files


def _record(kind: str, second: int, **extra) -> dict:
    return {
        "type": kind,
        "timestamp": f"2026-12-25T00:{second // 60:02d}:{second % 60:02d}Z",
        **extra,
    }


def test_describe_hang_reads_fixed_fields_only():
    base = 1798156800.0  # 2026-12-25T00:00:00Z
    retry = {
        "subtype": "api_error",
        "retryAttempt": 1,
        "maxRetries": 10,
        "retryInMs": 500,
    }
    records = [
        _record("user", 1),
        _record("system", 5, **retry),
        _record("system", 9, **dict(retry, retryAttempt=2)),
        _record(
            "system",
            12,
            subtype="api_error",
            retryAttempt="3",
            maxRetries=10,
            retryInMs=1,
        ),
    ]
    hang = describe_hang(
        records, [{"at": base + 2, "behaviour": "silent"}], base, base + 1000
    )
    assert (
        hang["retry_records"] == 2
    )  # a non-integer retry number is not a retry record
    assert hang["newest_retry"] == {
        "retryAttempt": 2,
        "maxRetries": 10,
        "retryInMs": 500,
    }
    assert hang["attempts"] == [
        {
            "behaviour": "silent",
            "silent_seconds": 3.0,
            "ended_by": "system/api_error",
            "request_timeout": True,
        }
    ]
    assert hang["client_ended_run"] is None
    assert hang["reaches_mark_run_age_900"] is True
    ended = describe_hang([*records, _record("assistant", 20)], [], base, base + 1000)
    assert ended["client_ended_run"] == "assistant"
    assert ended["reaches_mark_run_age_900"] is False


def test_longest_gap_without_turn_record():
    base = 1798156800.0
    records = [_record("user", 10), _record("system", 20), _record("assistant", 100)]
    assert longest_gap_without_turn_record(records, base, base + 100) == 90.0


def test_run_end_is_found_without_any_retry_record():
    base = 1798156800.0
    records = [_record("user", 1), _record("api-request", 2), _record("assistant", 181)]
    hang = describe_hang(records, [], base, base + 2400)
    assert hang["retry_records"] == 0
    assert hang["client_ended_run"] == "assistant"
    assert hang["client_ended_run_after_prompt_seconds"] == 181.0


def test_wait_quiet_counts_from_the_call_not_from_old_output():
    session = Session.__new__(Session)  # no process: only the wait is under test
    session.last_output_at = time.time() - 3600
    started = time.time()
    assert session.wait_quiet(0.4, 5.0) is True
    assert time.time() - started >= 0.4


class FakeTerminal:
    """Screens in order (the last one repeats); ``sent`` is every send with the reads before it."""

    def __init__(self, *screens):
        self.screens = list(screens)
        self.reads = 0
        self.sent = []

    def read(self):
        self.reads += 1
        return self.screens[0] if len(self.screens) == 1 else self.screens.pop(0)

    def send(self, text, enter=False):
        self.sent.append((text, enter, self.reads))


RULE = "─" * 40
BUSY = {
    "tail": [
        "✻ Working…",
        "  ⏵⏵ accept edits on (shift+tab to cycle) · esc to interrupt",
    ]
}
IDLE = {"tail": [RULE, "❯", RULE, "  ⏵⏵ accept edits on (shift+tab to cycle)"]}


def test_screen_busy_reads_the_last_line_that_is_not_empty():
    assert screen_busy(BUSY["tail"]) is True
    assert screen_busy(IDLE["tail"] + [""]) is False
    assert screen_busy(BUSY["tail"] + ["user@host:~$"]) is None
    assert screen_busy([]) is None


def test_no_clearing_key_is_sent_while_the_screen_is_busy():
    term = FakeTerminal(BUSY)
    out = escape_and_clear(term, list, lambda *a: None, settle=0)
    assert [sent for sent, _, _ in term.sent] == ["\x1b"]
    assert out["busy_after_escape"] is True and out["cleared_with"] is None


def test_the_clearing_keys_follow_a_screen_that_shows_the_busy_state_ended():
    term = FakeTerminal(IDLE)
    out = escape_and_clear(term, list, lambda *a: None, settle=0)
    assert [(sent, reads) for sent, _, reads in term.sent] == [
        ("\x1b", 0),
        ("\x15" * 50, 1),
        ("\x15" * 50, 2),
    ]
    assert out["cleared_with"] == "ctrl-u-x50" and out["empty_box_unchanged"] is True


def test_with_enter_apart_the_screen_is_read_between_the_line_and_enter():
    term = FakeTerminal({"draft": "something else"})
    out = type_resume(term, list, lambda *a: None, two_step=True, settle=0)
    assert [(enter, reads) for _, enter, reads in term.sent] == [(False, 0), (True, 1)]
    assert out["draft_shows_the_line"] is False and out["record_equals_line"] is False


@pytest.mark.parametrize("scenarios", ["error", "slow", "silent,slow"])
def test_the_probe_refuses_the_error_and_slow_scenarios(
    tmp_path, monkeypatch, capsys, scenarios
):
    argv = ["harness", "--out", str(tmp_path), "--unstick-probe"]
    monkeypatch.setattr("sys.argv", [*argv, "--scenarios", scenarios])
    with pytest.raises(SystemExit):
        main()
    assert "silent hang only" in capsys.readouterr().err


def test_a_probe_terminal_takes_its_handle_from_the_create_reply_only():
    handle = "term_01234567-89ab-cdef-0123-456789abcdef"
    replies = {"create": {"ok": True, "result": {"terminal": {"handle": handle}}}}
    seen = []

    def run(args):
        seen.append(args)
        return 0, json.dumps(replies.get(args[1], {}))

    term = ProbeTerminal("bash x", run=run)
    term.send("\x1b")
    assert term.handle == handle
    assert seen[1] == [
        "terminal",
        "send",
        "--terminal",
        handle,
        "--text",
        "\x1b",
        "--json",
    ]
    with pytest.raises(RuntimeError):
        ProbeTerminal("bash x", run=lambda args: (1, "no"))
