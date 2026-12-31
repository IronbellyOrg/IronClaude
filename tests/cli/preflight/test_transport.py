"""The question file and the sender, against a loopback server only."""

from __future__ import annotations

import hashlib
import http.client
import importlib.util
import inspect
import json
import socket
import struct
import threading
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

from superclaude.cli.preflight import transport

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = ROOT / "src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py"
SPEC_PATH = Path(transport.__file__).parent / "specs" / "troubleshoot.json"
TYPES = ["bug", "build", "performance", "deployment", "security", "test"]
# Changes only when the wording of a question changes.
QUESTIONS_DIGEST = "8d5dfe7881168301315f5a8c0698114a7b372fd22a1ed76bea04733910868844"
KEY = "test-key"


def _spec() -> dict:
    return json.loads(SPEC_PATH.read_text(encoding="utf-8"))


def test_spec_file_fields() -> None:
    spec = _spec()
    assert set(spec) == {
        "flag",
        "model",
        "max_chars",
        "fit_none_at_or_below",
        "fit_answer_above",
        "choice_question",
        "fit_question",
    }
    assert spec["flag"] == "type"
    assert spec["model"] == "jev-1.14.0"
    assert spec["max_chars"] == 2000
    assert spec["fit_none_at_or_below"] == 0.3
    assert spec["fit_answer_above"] == 0.7
    assert spec["choice_question"]["name"] == "problem_type"
    assert list(spec["choice_question"]["criteria"]) == TYPES
    assert spec["fit_question"]["name"] == "any_type_fits"
    assert list(spec["fit_question"]["criteria"]) == ["true", "false"]


def test_question_wording_is_pinned() -> None:
    spec = _spec()
    questions = [spec["choice_question"], spec["fit_question"]]
    digest = hashlib.sha256(json.dumps(questions).encode()).hexdigest()
    assert digest == QUESTIONS_DIGEST


class _Server:
    """A loopback server that runs ``handle`` for each POST and records requests."""

    def __init__(self, handle) -> None:
        seen = self.seen = []
        stop = self.stop = threading.Event()

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self) -> None:
                length = int(self.headers.get("Content-Length", 0))
                seen.append((self.path, self.rfile.read(length)))
                handle(self, stop)

            do_GET = do_POST  # noqa: N815  (a followed redirect asks with GET)

            def log_message(self, *args) -> None:
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.server.daemon_threads = True
        self.url = f"http://127.0.0.1:{self.server.server_port}/decide"

    def __enter__(self) -> "_Server":
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        return self

    def __exit__(self, *args) -> None:
        self.stop.set()
        self.server.shutdown()
        self.server.server_close()


def _reply(body: bytes, *, declared: int | None = -1, headers=()):
    """A handler that answers 200 with ``body``; ``declared`` -1 means the true size."""

    def handle(request, stop) -> None:
        request.send_response(200)
        if declared is not None:
            size = len(body) if declared == -1 else declared
            request.send_header("Content-Length", str(size))
        for name, value in headers:
            request.send_header(name, value)
        request.end_headers()
        request.wfile.write(body)
        request.close_connection = True

    return handle


def _post(url: str, timeout: float = 5.0) -> bytes:
    return transport.post(url, KEY, b"{}", timeout)


def test_a_whole_reply_is_returned() -> None:
    with _Server(_reply(b'{"a":1}')) as server:
        assert _post(server.url) == b'{"a":1}'
    assert server.seen == [("/decide", b"{}")]


def test_a_redirect_is_an_error_and_is_not_followed() -> None:
    with _Server(_reply(b"{}")) as target:

        def handle(request, stop) -> None:
            request.send_response(302)
            request.send_header("Location", target.url)
            request.send_header("Content-Length", "0")
            request.end_headers()

        with _Server(handle) as server:
            with pytest.raises(urllib.error.HTTPError) as raised:
                _post(server.url)
    assert raised.value.code == 302
    assert target.seen == []


def test_a_declared_length_body_cut_short_raises() -> None:
    with _Server(_reply(b'{"a":', declared=40)) as server:
        with pytest.raises(http.client.IncompleteRead):
            _post(server.url)


def test_a_connection_reset_while_reading_is_a_cut_off_reply() -> None:
    def handle(request, stop) -> None:
        request.send_response(200)
        request.send_header("Content-Length", "40")
        request.end_headers()
        request.wfile.flush()
        stop.wait(0.2)
        linger = struct.pack("ii", 1, 0)  # close with a reset
        request.connection.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, linger)
        request.connection.close()

    with _Server(handle) as server:
        with pytest.raises(http.client.IncompleteRead):
            _post(server.url)


def test_a_cut_off_chunked_body_raises() -> None:
    handler = _reply(
        b'7\r\n{"a":1}', declared=None, headers=[("Transfer-Encoding", "chunked")]
    )
    with _Server(handler) as server:
        with pytest.raises(http.client.IncompleteRead):
            _post(server.url)


def test_a_silent_server_times_out() -> None:
    def handle(request, stop) -> None:
        stop.wait(10)

    with _Server(handle) as server:
        with pytest.raises(TimeoutError):
            _post(server.url, timeout=0.3)


def test_no_proxy_is_used_for_an_http_address(monkeypatch) -> None:
    with _Server(_reply(b"{}")) as proxy:
        for name in ("http_proxy", "HTTP_PROXY", "all_proxy", "ALL_PROXY"):
            monkeypatch.setenv(name, f"http://127.0.0.1:{proxy.server.server_port}")
        for name in ("no_proxy", "NO_PROXY"):
            monkeypatch.delenv(name, raising=False)
        with _Server(_reply(b'{"direct":1}')) as server:
            assert _post(server.url) == b'{"direct":1}'
    assert proxy.seen == []


@pytest.mark.parametrize(
    ("body", "declared"),
    [
        (b"x" * 65537, -1),
        (b"x" * 200000, 200000),
        (b"x" * 200000, None),
    ],
    ids=["65537 bytes", "declared 200000", "200000 undeclared"],
)
def test_an_oversize_reply_raises_the_size_error(body, declared) -> None:
    with _Server(_reply(body, declared=declared)) as server:
        with pytest.raises(transport.ReplyTooLarge):
            _post(server.url)


def test_a_reply_of_exactly_the_cap_is_returned() -> None:
    body = b'"' + b"x" * 65534 + b'"'
    with _Server(_reply(body)) as server:
        assert _post(server.url) == body


def _script():
    if not SCRIPT.exists():
        pytest.skip("the script the sender was copied from is gone")
    spec = importlib.util.spec_from_file_location("jev_trial_parity", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ADDRESSES = [
    "",
    "https://host.example/v1",
    "http://10.1.2.3/v1",
    "http://127.0.0.1:8/v1",
    "http://100.64.0.9/v1",
    "http://[::1]:8/v1",
    "http://8.8.8.8/v1",
    "http://host.example/v1",
    "https://someone" + "@host.example/v1",
    "https://host.example\\path",
    "ftp://10.1.2.3/v1",
    "http://10.1.2.3:notaport/v1",
]


def test_the_copied_address_rule_matches_the_script() -> None:
    script = _script()
    for url in ADDRESSES:
        for key in ("", KEY):
            assert transport.refusal(url, key) == script.refusal(url, key), (url, key)


def test_the_exchange_clock_is_five_seconds() -> None:
    assert transport.TIMEOUT_SECONDS == 5.0
    default = inspect.signature(transport.post).parameters["timeout"].default
    assert default == transport.TIMEOUT_SECONDS


# 302 is the one the standard library would follow; it refuses a 307 POST by itself.
@pytest.mark.parametrize("status", [302, 307])
def test_both_senders_refuse_to_follow_a_redirect(status) -> None:
    script = _script()
    with _Server(_reply(b"{}")) as target:

        def handle(request, stop) -> None:
            request.send_response(status)
            request.send_header("Location", target.url)
            request.send_header("Content-Length", "0")
            request.end_headers()

        with _Server(handle) as server:
            for post in (transport.post, script.post):
                with pytest.raises(urllib.error.HTTPError):
                    post(server.url, KEY, b"{}", 5.0)
    assert target.seen == []
