"""The order of the checks, the reply rules and the thresholds, with no live service."""

from __future__ import annotations

import http.client
import io
import json
import socket
import sys
import threading
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from superclaude.cli.preflight import runner, transport

KEYS = [
    "status",
    "type",
    "candidate",
    "probability",
    "fit_probability",
    "abstain",
    "use_keyword_list",
    "reason",
    "audit",
    "sent",
]
TYPES = ["bug", "build", "performance", "deployment", "security", "test"]
TEXT = "the report page takes forty seconds to open"
ADDRESS = "https://gateway.invalid/decide"
KEY = "test-key"
ENV = {"JEV_API_URL": ADDRESS, "JEV_API_KEY": KEY}


def reply(choice: str = "performance", fit: object = 0.9, top: float = 0.93) -> dict:
    rest = (1 - top) / 5
    return {
        "model": "jev-1.14.0",
        "answers": {
            "problem_type": {
                "type": "choice",
                "choice": choice,
                "probabilities": {t: top if t == choice else rest for t in TYPES},
                "confidence": 0.5,
            },
            "any_type_fits": {"type": "noul", "noul": fit},
        },
        "usage": {"input_tokens": 1},
    }


class Sender:
    """A stand-in sender that records each call."""

    def __init__(self, result: object = None) -> None:
        self.result = reply() if result is None else result
        self.calls: list = []

    def __call__(self, url, key, body, timeout) -> bytes:
        self.calls.append((url, key, body, timeout))
        if isinstance(self.result, BaseException):
            raise self.result
        if isinstance(self.result, bytes):
            return self.result
        return json.dumps(self.result).encode()


def run(text: str = TEXT, *, env=ENV, send=None, override=None) -> dict:
    result = runner.run(text, override=override, env=env, send=send or Sender())
    check(result)
    return result


def check(result: dict) -> None:
    """Every result has the ten keys and agrees with the status table."""
    assert list(result) == KEYS
    status, reason = result["status"], result["reason"]
    assert result["abstain"] is (status == "abstained")
    assert result["use_keyword_list"] is (status in ("fallback", "error"))
    assert (result["type"] is not None) is (status in ("answered", "overridden"))
    probability = result["probability"]
    audit, sent = {
        "answered": lambda: (f"preflight p={probability:.2f}", {"yes"}),
        "abstained": lambda: (f"preflight abstained p={probability:.2f}", {"yes"}),
        "overridden": lambda: ("user", {"no"}),
        "fallback": lambda: (f"keyword list; preflight fallback: {reason}", {"no"}),
        "error": lambda: (
            f"keyword list; preflight error: {reason}",
            {"no", "yes", "unknown"},
        ),
    }[status]()
    assert result["audit"] == audit
    assert result["sent"] in sent


@pytest.mark.parametrize(
    ("fit", "status", "reason"),
    [
        (0, "abstained", "none_fit"),
        (0.29, "abstained", "none_fit"),
        (0.3, "abstained", "none_fit"),
        (0.31, "abstained", "unsure"),
        (0.69, "abstained", "unsure"),
        (0.7, "abstained", "unsure"),
        (0.71, "answered", None),
    ],
)
def test_threshold_band(fit, status, reason) -> None:
    result = run(send=Sender(reply(fit=fit)))
    assert (result["status"], result["reason"], result["sent"]) == (
        status,
        reason,
        "yes",
    )
    assert result["type"] == ("performance" if status == "answered" else None)
    assert result["candidate"] == "performance"
    assert result["probability"] == 0.93
    assert result["fit_probability"] == fit


def test_the_request() -> None:
    sender = Sender()
    run(send=sender)
    ((url, key, body, timeout),) = sender.calls
    assert (url, key, timeout) == (ADDRESS, KEY, 5.0)
    request = json.loads(body)
    assert body == json.dumps(request, separators=(",", ":")).encode()
    assert list(request) == ["model", "state", "questions"]
    assert request["model"] == "jev-1.14.0"
    assert request["state"] == {"prompt": TEXT}
    assert list(request["questions"]) == ["problem_type", "any_type_fits"]
    kinds = [q["type"] for q in request["questions"].values()]
    assert kinds == ["choice", "noul"]
    for question in request["questions"].values():
        assert list(question) == ["type", "instructions", "criteria"]
    assert list(request["questions"]["problem_type"]["criteria"]) == TYPES


def test_the_override_wins_and_checks_nothing(monkeypatch) -> None:
    monkeypatch.setitem(sys.modules, "superclaude.cli.preflight.screen", None)
    monkeypatch.setattr(runner, "SPEC_PATH", runner.SPEC_PATH / "missing")
    sender = Sender(reply("security"))
    result = run(send=sender, override="bug")
    assert (result["type"], result["status"]) == ("bug", "overridden")
    assert sender.calls == []


@pytest.mark.parametrize(
    "env",
    [
        {"JEV_API_URL": ADDRESS},
        {"JEV_API_URL": ADDRESS, "TYPESAFE_API_KEY": KEY},
        {"JEV_API_KEY": KEY},
        {},
    ],
    ids=["no key", "only the TypeSafe key", "no address", "nothing"],
)
def test_missing_settings_fall_back(env) -> None:
    sender = Sender()
    result = run(env=env, send=sender)
    assert (result["status"], result["reason"]) == ("fallback", "no_key")
    assert result["use_keyword_list"] is True
    assert sender.calls == []


def test_an_unsafe_address_falls_back() -> None:
    sender = Sender()
    env = {"JEV_API_URL": "http://host.example/x", "JEV_API_KEY": KEY}
    result = run(env=env, send=sender)
    assert (result["status"], result["reason"]) == ("fallback", "unsafe_address")
    assert sender.calls == []


def _closed_port() -> int:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


def test_a_refused_connection_is_an_error_that_uses_the_keyword_list() -> None:
    url = f"http://127.0.0.1:{_closed_port()}/decide"
    env = {"JEV_API_URL": url, "JEV_API_KEY": KEY}
    result = runner.run(TEXT, env=env)  # the real sender
    check(result)
    assert (result["status"], result["reason"]) == ("error", "connection_failed")
    assert result["use_keyword_list"] is True
    assert result["sent"] == "unknown"


@pytest.mark.parametrize("text", ["", "  \n\t "], ids=["empty", "blank"])
def test_no_description(text) -> None:
    sender = Sender()
    result = run(text, send=sender)
    assert (result["status"], result["reason"]) == ("fallback", "no_description")
    assert sender.calls == []


def test_length_edge(monkeypatch) -> None:
    sender = Sender()
    assert run("a " * 1000, send=sender)["status"] == "answered"
    assert len(sender.calls) == 1

    def never(*args):
        raise AssertionError("the secret check was called")

    from superclaude.cli.preflight import screen

    monkeypatch.setattr(screen, "secret_like", never)
    result = run("a " * 1000 + "b", send=sender)
    assert (result["status"], result["reason"]) == ("fallback", "too_long")
    assert len(sender.calls) == 1


def test_a_held_text_is_not_sent() -> None:
    sender = Sender()
    result = run("pass" + "word=plumtree fails", send=sender)
    assert (result["status"], result["reason"]) == ("fallback", "secret_like")
    assert sender.calls == []


def _http_error(code: int) -> urllib.error.HTTPError:
    return urllib.error.HTTPError(ADDRESS, code, "no", {}, io.BytesIO(b""))


@pytest.mark.parametrize(
    ("failure", "reason", "sent"),
    [
        (TimeoutError(), "timeout", "unknown"),
        (urllib.error.URLError(TimeoutError()), "timeout", "unknown"),
        (urllib.error.URLError(OSError("name")), "connection_failed", "unknown"),
        (ConnectionResetError(), "connection_failed", "unknown"),
        (_http_error(500), "http_500", "yes"),
        (_http_error(302), "http_302", "yes"),
        (http.client.IncompleteRead(b""), "connection_lost", "yes"),
        (transport.ReplyTooLarge(), "bad_reply", "yes"),
    ],
    ids=[
        "timeout",
        "wrapped timeout",
        "no such name",
        "reset",
        "500",
        "redirect",
        "cut off",
        "oversized",
    ],
)
def test_failed_requests(failure, reason, sent) -> None:
    result = run(send=Sender(failure))
    assert (result["status"], result["reason"], result["sent"]) == (
        "error",
        reason,
        sent,
    )


def _edit(change) -> dict:
    data = reply()
    change(data)
    return data


def _choice(data: dict) -> dict:
    return data["answers"]["problem_type"]


def _fit(data: dict) -> dict:
    return data["answers"]["any_type_fits"]


@pytest.mark.parametrize(
    "bad",
    [
        b"not json",
        b"[1]",
        b"[" * 100000,
        _edit(lambda d: d.update(model="jev-0.0.0")),
        _edit(lambda d: d["answers"].update(extra={})),
        _edit(lambda d: d["answers"].pop("any_type_fits")),
        _edit(lambda d: _choice(d).pop("type")),
        _edit(lambda d: _fit(d).pop("type")),
        _edit(lambda d: _choice(d).update(type="noul")),
        _edit(lambda d: _choice(d).update(choice="other")),
        _edit(lambda d: _choice(d).update(choice="bug")),
        _edit(lambda d: _choice(d)["probabilities"].update(bug=0.5)),
        _edit(lambda d: _choice(d)["probabilities"].pop("bug")),
        _edit(lambda d: _choice(d)["probabilities"].update(bug=-0.001)),
        _edit(lambda d: _choice(d)["probabilities"].update(bug="0.01")),
        _edit(lambda d: _fit(d).update(noul=1.2)),
        _edit(lambda d: _fit(d).update(noul=float("nan"))),
        _edit(lambda d: _fit(d).update(noul=True)),
        _edit(lambda d: _fit(d).update(noul=10**400)),
    ],
    ids=[
        "not JSON",
        "not an object",
        "nested too deep",
        "wrong model",
        "extra answer",
        "missing answer",
        "choice without type",
        "fit without type",
        "wrong type",
        "unknown choice",
        "choice is not the highest",
        "sum is not 1",
        "missing probability",
        "negative probability",
        "text probability",
        "fit above 1",
        "fit not a number",
        "fit is a boolean",
        "fit is huge",
    ],
)
def test_bad_replies(bad) -> None:
    result = run(send=Sender(bad))
    assert (result["status"], result["reason"], result["sent"]) == (
        "error",
        "bad_reply",
        "yes",
    )
    assert result["candidate"] is None


def test_a_sum_within_tolerance_and_a_tie_count() -> None:
    near = _edit(lambda d: _choice(d)["probabilities"].update(bug=0.03))
    assert run(send=Sender(near))["status"] == "answered"
    tie = reply()
    _choice(tie)["probabilities"] = dict.fromkeys(TYPES, 0.0) | {
        "bug": 0.5,
        "performance": 0.5,
    }
    assert run(send=Sender(tie))["probability"] == 0.5


@pytest.mark.parametrize(
    ("top", "rest", "status"),
    [
        (0.98, 0.0, "answered"),
        (0.92, 0.02, "answered"),
        (0.979, 0.0, "error"),
        (0.921, 0.02, "error"),
    ],
    ids=["sum 0.98", "sum 1.02", "sum 0.979", "sum 1.021"],
)
def test_the_edges_of_the_sum_rule(top, rest, status) -> None:
    data = reply()
    _choice(data)["probabilities"] = {
        t: top if t == "performance" else rest for t in TYPES
    }
    assert run(send=Sender(data))["status"] == status


@pytest.mark.parametrize(
    "damage",
    [
        lambda spec: spec.update(extra=1),
        lambda spec: spec.pop("model"),
        lambda spec: spec["fit_question"].pop("criteria"),
        None,
    ],
    ids=["unknown field", "missing field", "missing question field", "not JSON"],
)
def test_a_damaged_spec_file_is_an_error(monkeypatch, tmp_path, damage) -> None:
    spec = json.loads(runner.SPEC_PATH.read_text(encoding="utf-8"))
    path = tmp_path / "spec.json"
    if damage is None:
        path.write_text("{", encoding="utf-8")
    else:
        damage(spec)
        path.write_text(json.dumps(spec), encoding="utf-8")
    monkeypatch.setattr(runner, "SPEC_PATH", path)
    sender = Sender()
    result = run(send=sender)
    assert (result["status"], result["reason"], result["sent"]) == (
        "error",
        "internal",
        "no",
    )
    assert sender.calls == []


@pytest.mark.parametrize("how", ["raises", "cannot load"])
def test_a_secret_check_that_fails_sends_nothing(monkeypatch, how) -> None:
    if how == "raises":
        from superclaude.cli.preflight import screen

        def broken(text):
            raise RuntimeError(text)

        monkeypatch.setattr(screen, "secret_like", broken)
    else:
        monkeypatch.setitem(sys.modules, "superclaude.cli.preflight.screen", None)
    sender = Sender()
    result = run(send=sender)
    assert (result["status"], result["reason"], result["sent"]) == (
        "error",
        "internal",
        "no",
    )
    assert sender.calls == []


def test_a_key_that_ends_in_a_newline_is_an_error_and_is_not_shown() -> None:
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self) -> None:
            self.send_error(500)

        def log_message(self, *args) -> None:
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    marker = "marker" + "Kq93"
    env = {
        "JEV_API_URL": f"http://127.0.0.1:{server.server_port}/decide",
        "JEV_API_KEY": marker + "\n",
    }
    try:
        result = runner.run(TEXT, env=env)  # the real sender
    finally:
        server.shutdown()
        server.server_close()
    check(result)
    assert result["status"] == "error"
    assert marker not in json.dumps(result)


def test_no_result_holds_the_text_key_address_or_reply() -> None:
    marker = "marker" + "Zr47"
    env = {"JEV_API_URL": f"https://{marker}.invalid/x", "JEV_API_KEY": marker}
    body = io.BytesIO(marker.encode())
    failures = [
        urllib.error.HTTPError(env["JEV_API_URL"], 500, marker, {}, body),
        RuntimeError(marker),
        marker.encode(),
        reply(),
    ]
    text = f"the {marker} page is slow"
    for failure in failures:
        sender = Sender(failure)
        assert marker not in json.dumps(run(text, env=env, send=sender))
        assert len(sender.calls) == 1
