"""Stand-in worker and scripted fake gateway for the issue 901 recoverable-error run.

Everything here is a SIMULATION used by tests; it is not a live worker and no real
session ever receives input from it:

* ``FakeGateway``: a tiny local Anthropic-style server on ``127.0.0.1`` (port 0).
  Its script is "first message request fails with 500, the next succeeds with a short
  streamed ``OK``". The OK is request resumption, not model reasoning.
* ``api_error_fake_worker.py worker ...`` (run as a subprocess in a pseudo-terminal by
  ``PtyWorker``): prints the retained halt screen, writes the retained transcript up to
  the terminal error record, then waits for a line on stdin. It records every line it
  receives in ``received.txt`` and, depending on its mode, resumes (``recover``), fails
  again (``fail-again``), stays busy and never reads input (``busy``), or sits at a
  permission prompt that ignores input (``permission``).

Network use: only ``127.0.0.1``. The only credential is ``DUMMY_KEY``. Standard library only.
"""

from __future__ import annotations

import http.server
import json
import os
import pty
import select
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

DUMMY_KEY = "local-fixture-only"  # the only secret anywhere in the simulated run
FIX = Path(__file__).parent / "fixtures" / "api_error_halt"
HALT_JSONL = FIX / "halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl"
FAILOVER_JSONL = FIX / "failover-5cd44e74-cbae-4b2b-8eec-6f45ab1c640c.jsonl"
HALT_SCREEN = FIX / "halt-before.pty"
FAILOVER_SCREEN = FIX / "failover-inflight.pty"
ERROR_RECORD_LINE = 11  # synthetic assistant record in the halt transcript
FAILOVER_PRE_ANSWER_LINES = 10  # the failover transcript up to the in-flight request

ERROR_BODY = {
    "type": "error",
    "error": {"type": "api_error", "message": "Scripted recoverable API halt"},
}


# --- scripted gateway -------------------------------------------------------------


def _event(name: str, data: dict) -> bytes:
    return f"event: {name}\ndata: {json.dumps(data)}\n\n".encode()


def ok_stream(model: str) -> bytes:
    """Anthropic streaming events for one short assistant message that says OK."""
    return b"".join(
        [
            _event(
                "message_start",
                {
                    "type": "message_start",
                    "message": {
                        "id": "msg_fake_gateway",
                        "type": "message",
                        "role": "assistant",
                        "model": model,
                        "content": [],
                        "stop_reason": None,
                        "stop_sequence": None,
                        "usage": {"input_tokens": 1, "output_tokens": 0},
                    },
                },
            ),
            _event(
                "content_block_start",
                {
                    "type": "content_block_start",
                    "index": 0,
                    "content_block": {"type": "text", "text": ""},
                },
            ),
            _event(
                "content_block_delta",
                {
                    "type": "content_block_delta",
                    "index": 0,
                    "delta": {"type": "text_delta", "text": "OK"},
                },
            ),
            _event("content_block_stop", {"type": "content_block_stop", "index": 0}),
            _event(
                "message_delta",
                {
                    "type": "message_delta",
                    "delta": {"stop_reason": "end_turn", "stop_sequence": None},
                    "usage": {"output_tokens": 1},
                },
            ),
            _event("message_stop", {"type": "message_stop"}),
        ]
    )


class FakeGateway:
    """Local scripted gateway: ``statuses[i]`` is the status of the i-th message request
    (the last entry repeats). ``message_requests`` counts only ``POST .../messages`` calls."""

    def __init__(self, statuses: tuple[int, ...] = (500, 200)):
        self.statuses = list(statuses)
        self.requests: list[tuple[str, str]] = []  # (path, model) of every POST
        self.message_requests = 0
        self._lock = threading.Lock()
        gateway = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *args):  # silence the default stderr log
                pass

            def do_GET(self):
                self._json(200, {"data": []})

            def _json(self, status: int, body: dict):
                data = json.dumps(body).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def do_POST(self):
                raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
                try:
                    body = json.loads(raw or b"{}")
                except ValueError:
                    body = {}
                path = self.path.split("?")[0]
                with gateway._lock:
                    gateway.requests.append((path, str(body.get("model"))))
                    if path.endswith("count_tokens"):
                        return self._json(200, {"input_tokens": 100})
                    index = gateway.message_requests
                    gateway.message_requests += 1
                status = gateway.statuses[min(index, len(gateway.statuses) - 1)]
                if status != 200:
                    return self._json(status, ERROR_BODY)
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.end_headers()
                self.wfile.write(ok_stream(str(body.get("model"))))
                self.wfile.flush()

        self._server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.port = self._server.server_port
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)

    @property
    def base_url(self) -> str:
        return f"http://127.0.0.1:{self.port}"

    def __enter__(self) -> "FakeGateway":
        self._thread.start()
        return self

    def __exit__(self, *exc) -> None:
        self._server.shutdown()
        self._server.server_close()


# --- the stand-in worker (runs as a subprocess in a pty) ----------------------------


def _stamp(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def _request(gateway: str) -> int:
    """One scripted message request to the local gateway; returns its HTTP status."""
    req = urllib.request.Request(
        gateway + "/v1/messages",
        data=json.dumps({"model": "stand-in", "stream": True, "messages": []}).encode(),
        headers={"Content-Type": "application/json", "x-api-key": DUMMY_KEY},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            resp.read()
            return resp.status
    except urllib.error.HTTPError as exc:
        exc.read()
        return exc.code


def _worker_main(
    mode: str, work: Path, clock_file: Path | None, gateway: str | None = None
) -> int:
    """With ``gateway`` set, the first request at start-up and the one made after a typed
    line follow the gateway's script (500 then 200 by default); without it ``mode`` decides."""
    work.mkdir(parents=True, exist_ok=True)
    transcript, received = work / "transcript.jsonl", work / "received.txt"

    def now() -> datetime:
        if clock_file and clock_file.exists():
            return datetime.fromisoformat(
                clock_file.read_text().strip().replace("Z", "+00:00")
            )
        return datetime.now(timezone.utc)

    def emit(raw: bytes) -> None:
        os.write(1, raw)

    busy = mode == "busy"
    source, upto = (
        (FAILOVER_JSONL, FAILOVER_PRE_ANSWER_LINES)
        if busy
        else (HALT_JSONL, ERROR_RECORD_LINE)
    )
    lines = source.read_text(encoding="utf-8").splitlines()[:upto]
    transcript.write_text("\n".join(lines) + "\n", encoding="utf-8")
    last_uuid = next(
        (
            json.loads(ln).get("uuid")
            for ln in reversed(lines)
            if json.loads(ln).get("uuid")
        ),
        None,
    )
    if gateway and not busy:
        _request(
            gateway
        )  # the scripted first request: the terminal 500 the screen shows
    emit((FAILOVER_SCREEN if busy else HALT_SCREEN).read_bytes())
    if mode == "permission":
        emit(b"\r\nPermission Required: Accessing workspace:\r\n$ ")
    if busy:
        while True:  # never reads input
            time.sleep(0.2)

    def append(obj: dict) -> None:
        with open(transcript, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(obj) + "\n")

    while True:
        line = sys.stdin.readline()
        if not line:
            return 0
        text = line.rstrip("\r\n")
        with open(received, "a", encoding="utf-8") as fh:
            fh.write(text + "\n")
        if mode == "permission":
            continue  # a person prompt ignores typed input
        user_uuid = str(uuid.uuid4())
        t = now()
        append(
            {
                "type": "user",
                "uuid": user_uuid,
                "parentUuid": last_uuid,
                "timestamp": _stamp(t),
                "message": {"role": "user", "content": text},
            }
        )
        answer_uuid = str(uuid.uuid4())
        ok = (_request(gateway) == 200) if gateway else mode == "recover"
        if mode == "fail-again" or not ok:
            append(
                {
                    "type": "assistant",
                    "uuid": answer_uuid,
                    "parentUuid": user_uuid,
                    "timestamp": _stamp(t + timedelta(seconds=1)),
                    "isApiErrorMessage": True,
                    "apiErrorStatus": 500,
                    "message": {
                        "model": "<synthetic>",
                        "role": "assistant",
                        "content": [
                            {
                                "type": "text",
                                "text": "API Error: 500 Scripted recoverable API halt.",
                            }
                        ],
                        "stop_reason": "stop_sequence",
                    },
                }
            )
            emit(b"\r\nerror: API Error: 500 Scripted recoverable API halt.\r\n$ ")
        else:  # recover
            append(
                {
                    "type": "assistant",
                    "uuid": answer_uuid,
                    "parentUuid": user_uuid,
                    "timestamp": _stamp(t + timedelta(seconds=1)),
                    "message": {
                        "model": "stand-in",
                        "role": "assistant",
                        "content": [{"type": "text", "text": "OK"}],
                        "stop_reason": "end_turn",
                    },
                }
            )
            emit(b"\r\nclaude: OK\r\n$ ")
        last_uuid = answer_uuid


# --- the harness side: run the worker in a pty ------------------------------------


class PtyWorker:
    """Start the stand-in worker in a pseudo-terminal; read its screen bytes; type to it."""

    def __init__(
        self,
        mode: str,
        work: Path,
        clock_file: Path | None = None,
        gateway: str | None = None,
    ):
        self.mode, self.work = mode, Path(work)
        self.transcript_path = self.work / "transcript.jsonl"
        self.received_path = self.work / "received.txt"
        cmd = [
            sys.executable,
            "-I",
            str(Path(__file__).resolve()),
            "worker",
            mode,
            str(self.work),
        ]
        cmd.append(str(clock_file) if clock_file else "-")
        if gateway:
            cmd.append(gateway)
        master, slave = pty.openpty()
        self._master = master
        self._buffer = bytearray()
        self._lock = threading.Lock()
        self._proc = subprocess.Popen(
            cmd, stdin=slave, stdout=slave, stderr=slave, start_new_session=True
        )
        os.close(slave)
        self._stop = False
        self._thread = threading.Thread(target=self._drain, daemon=True)
        self._thread.start()

    def _drain(self) -> None:
        while not self._stop:
            try:
                if select.select([self._master], [], [], 0.1)[0]:
                    part = os.read(self._master, 65536)
                    if not part:
                        return
                    with self._lock:
                        self._buffer.extend(part)
            except OSError:
                return

    def read_screen(self) -> bytes:
        with self._lock:
            return bytes(self._buffer)

    def read_transcript(self) -> list[dict]:
        if not self.transcript_path.exists():
            return []
        return [
            json.loads(ln)
            for ln in self.transcript_path.read_text(encoding="utf-8").splitlines()
            if ln.strip()
        ]

    def received(self) -> list[str]:
        if not self.received_path.exists():
            return []
        return self.received_path.read_text(encoding="utf-8").splitlines()

    def send(self, text: str) -> None:
        os.write(self._master, text.encode("utf-8") + b"\r")

    def wait_for(self, predicate, timeout: float = 10.0) -> bool:
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if predicate():
                return True
            time.sleep(0.05)
        return predicate()

    def close(self) -> None:
        self._stop = True
        try:
            self._proc.kill()
            self._proc.wait(timeout=5)
        except Exception:
            pass
        try:
            os.close(self._master)
        except OSError:
            pass

    def __enter__(self) -> "PtyWorker":
        return self

    def __exit__(self, *exc) -> None:
        self.close()


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "worker":
        raise SystemExit(
            _worker_main(
                sys.argv[2],
                Path(sys.argv[3]),
                Path(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4] != "-" else None,
                sys.argv[5] if len(sys.argv) > 5 else None,
            )
        )
    raise SystemExit(
        "usage: api_error_fake_worker.py worker <recover|fail-again|busy|permission> <dir> [clock-file|-] [gateway-url]"
    )
