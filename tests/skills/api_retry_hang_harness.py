"""Reproduce a Claude Code session hung in a model request retry (issue 1264).

Starts a local scripted gateway (dummy credential, no model is called, nothing
is paid) and one throwaway interactive Claude Code session per scenario in a
pseudo-terminal this harness owns. It saves the session log and the raw
terminal bytes at fixed marks and writes its measurements to
``<out>/<scenario>-result.json``.

Run: ``uv run python tests/skills/api_retry_hang_harness.py --out <dir>``
"""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import pty
import select
import shutil
import signal
import socket
import struct
import subprocess
import tempfile
import termios
import threading
import time
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BEHAVIOURS = ("error", "silent", "answer", "tool_request", "slow")
DUMMY_KEY = "sk-ant-harness-dummy-not-a-real-credential"
STATUS_MARK = b"(shift+tab to cycle)"  # in the client's status line
RESUME_PROMPT = (
    "[coordinator] The model request was stuck in a retry and was interrupted. "
    "Continue the task you were doing."
)
TOOL_CALLS = {
    "bash": (
        "Bash",
        {"command": "mkdir harness-permission-probe", "description": "Create a folder"},
    ),
    "question": (
        "AskUserQuestion",
        {
            "questions": [
                {
                    "question": "Which option should the harness pick?",
                    "header": "Harness",
                    "multiSelect": False,
                    "options": [
                        {"label": "One", "description": "The first option"},
                        {"label": "Two", "description": "The second option"},
                    ],
                }
            ]
        },
    ),
}


def _sse(event: str, data: dict) -> bytes:
    return f"event: {event}\ndata: {json.dumps(data)}\n\n".encode()


def answer_content(tool: str | None) -> tuple[dict, dict, str]:
    """Return (content block start, delta, stop reason) of the one fixed answer."""
    if tool is None:
        return (
            {"type": "text", "text": ""},
            {"type": "text_delta", "text": "OK"},
            "end_turn",
        )
    name, tool_input = TOOL_CALLS[tool]
    return (
        {"type": "tool_use", "id": f"toolu_harness_{tool}", "name": name, "input": {}},
        {"type": "input_json_delta", "partial_json": json.dumps(tool_input)},
        "tool_use",
    )


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args) -> None:  # silence the default stderr log
        pass

    def _json(self, status: int, body: dict, headers: dict | None = None) -> None:
        raw = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        self._json(
            404,
            {
                "type": "error",
                "error": {"type": "not_found_error", "message": "harness"},
            },
        )

    def do_POST(self) -> None:
        gateway: Gateway = self.server.gateway  # type: ignore[attr-defined]
        length = int(self.headers.get("Content-Length") or 0)
        try:
            request = json.loads(self.rfile.read(length) or b"{}")
        except ValueError:
            request = {}
        if self.path.split("?")[0] != "/v1/messages":
            self._json(200, {"input_tokens": 1})
            return
        behaviour, word = gateway.behaviour()
        gateway.requests.append({"at": time.time(), "behaviour": behaviour})
        model = request.get("model") or "harness-model"
        if behaviour == "error":
            self._json(
                500,
                {
                    "type": "error",
                    "error": {
                        "type": "api_error",
                        "message": "Scripted retryable server error",
                    },
                },
                {"x-should-retry": "true"},
            )
        elif behaviour == "silent":
            self._hold_open(gateway)
        else:
            tool = (word or "bash") if behaviour == "tool_request" else None
            slow_s = gateway.slow_seconds if behaviour == "slow" else 0.0
            self._answer(gateway, model, tool, bool(request.get("stream")), slow_s)

    def _hold_open(self, gateway: Gateway) -> None:
        # Accept the request and never answer: wait until the client goes away.
        self.close_connection = True
        while not gateway.stopping.is_set():
            readable, _, _ = select.select([self.connection], [], [], 0.5)
            if readable:
                try:
                    if self.connection.recv(1, socket.MSG_PEEK) == b"":
                        return
                except OSError:
                    return

    def _answer(
        self,
        gateway: Gateway,
        model: str,
        tool: str | None,
        stream: bool,
        slow_s: float,
    ) -> None:
        block, delta, stop_reason = answer_content(tool)
        usage = {"input_tokens": 1, "output_tokens": 1}
        message = {
            "id": "msg_harness",
            "type": "message",
            "role": "assistant",
            "model": model,
            "content": [],
            "stop_reason": None,
            "stop_sequence": None,
            "usage": usage,
        }
        if not stream:
            if tool is None:
                content = [{"type": "text", "text": "OK"}]
            else:
                content = [dict(block, input=TOOL_CALLS[tool][1])]
            self._json(200, dict(message, content=content, stop_reason=stop_reason))
            return
        self.close_connection = True
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Connection", "close")
        self.end_headers()
        try:
            self.wfile.write(
                _sse("message_start", {"type": "message_start", "message": message})
            )
            self.wfile.write(
                _sse(
                    "content_block_start",
                    {"type": "content_block_start", "index": 0, "content_block": block},
                )
            )
            self.wfile.flush()
            pieces = int(slow_s // gateway.slow_piece_seconds)
            for _ in range(pieces):  # a valid answer sent in small pieces
                if gateway.stopping.wait(gateway.slow_piece_seconds):
                    return
                piece = {"type": "text_delta", "text": "."}
                self.wfile.write(
                    _sse(
                        "content_block_delta",
                        {"type": "content_block_delta", "index": 0, "delta": piece},
                    )
                )
                self.wfile.flush()
            self.wfile.write(
                _sse(
                    "content_block_delta",
                    {"type": "content_block_delta", "index": 0, "delta": delta},
                )
            )
            self.wfile.write(
                _sse("content_block_stop", {"type": "content_block_stop", "index": 0})
            )
            self.wfile.write(
                _sse(
                    "message_delta",
                    {
                        "type": "message_delta",
                        "delta": {"stop_reason": stop_reason, "stop_sequence": None},
                        "usage": {"output_tokens": 1},
                    },
                )
            )
            self.wfile.write(_sse("message_stop", {"type": "message_stop"}))
            self.wfile.flush()
        except OSError:
            return  # the client went away mid-answer


class Gateway:
    """Scripted stand-in model server; the control file picks the behaviour per request."""

    def __init__(
        self,
        control: Path,
        slow_seconds: float = 1200.0,
        slow_piece_seconds: float = 10.0,
    ) -> None:
        self.control = control
        self.slow_seconds = slow_seconds
        self.slow_piece_seconds = slow_piece_seconds
        self.requests: list[dict] = []
        self.stopping = threading.Event()
        self._server = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        self._server.daemon_threads = True
        self._server.gateway = self  # type: ignore[attr-defined]
        self.port = self._server.server_address[1]
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)

    def behaviour(self) -> tuple[str, str | None]:
        words = self.control.read_text().split()
        if not words or words[0] not in BEHAVIOURS:
            raise ValueError(f"control file holds no known behaviour: {words!r}")
        word = words[1] if len(words) > 1 else None
        if words[0] == "tool_request" and word is not None and word not in TOOL_CALLS:
            raise ValueError(f"unknown tool word: {word!r}")
        return words[0], word

    def start(self) -> Gateway:
        self._thread.start()
        return self

    def stop(self) -> None:
        self.stopping.set()
        self._server.shutdown()
        self._server.server_close()


class Session:
    """One interactive Claude Code process in a pseudo-terminal owned by the harness."""

    def __init__(self, claude: str, port: int, workdir: Path, config_dir: Path) -> None:
        self.session_id = str(uuid.uuid4())
        self.config_dir = config_dir
        self.flags = ["--bare", "--ax-screen-reader", "--session-id", self.session_id]
        env = {
            key: value
            for key, value in os.environ.items()
            if not key.upper().startswith(
                ("CCSESSION", "ANTHROPIC", "CLAUDE", "LITELLM")
            )
        }
        env.update(
            ANTHROPIC_BASE_URL=f"http://127.0.0.1:{port}",
            ANTHROPIC_API_KEY=DUMMY_KEY,
            CLAUDE_CONFIG_DIR=str(config_dir),
            CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1",
            DISABLE_AUTOUPDATER="1",
            NO_PROXY="127.0.0.1,localhost",
            TERM="xterm-256color",
        )
        # Skip the first-run dialogs of a fresh config folder.
        (config_dir / ".claude.json").write_text(
            json.dumps(
                {
                    "hasCompletedOnboarding": True,
                    "theme": "dark",
                    "customApiKeyResponses": {
                        "approved": [DUMMY_KEY[-20:]],
                        "rejected": [],
                    },
                    "projects": {str(workdir): {"hasTrustDialogAccepted": True}},
                }
            )
        )
        self._master, slave = pty.openpty()
        fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", 40, 120, 0, 0))
        self.process = subprocess.Popen(
            [claude, *self.flags],
            stdin=slave,
            stdout=slave,
            stderr=slave,
            cwd=workdir,
            env=env,
            start_new_session=True,
        )
        os.close(slave)
        self._chunks: list[bytes] = []
        self.last_output_at = time.time()
        self._lock = threading.Lock()
        threading.Thread(target=self._read, daemon=True).start()

    def _read(self) -> None:
        while True:
            try:
                chunk = os.read(self._master, 65536)
            except OSError:
                return
            if not chunk:
                return
            with self._lock:
                self._chunks.append(chunk)
                self.last_output_at = time.time()

    def output(self) -> bytes:
        with self._lock:
            return b"".join(self._chunks)

    def send(self, data: bytes) -> None:
        os.write(self._master, data)

    def type_line(self, text: str) -> None:
        self.send(text.encode())
        time.sleep(1.0)  # a line and its Enter in one write is read as a paste
        self.send(b"\r")

    def wait_quiet(self, quiet_s: float, cap_s: float) -> bool:
        """Wait until no terminal byte arrived for quiet_s; False when cap_s passed first."""
        started = time.time()  # quiet time counts from this call, never from before it
        deadline = started + cap_s
        while time.time() < deadline:
            if time.time() - max(self.last_output_at, started) >= quiet_s:
                return True
            time.sleep(0.2)
        return False

    def log_path(self) -> Path | None:
        found = list((self.config_dir / "projects").glob(f"*/{self.session_id}.jsonl"))
        return found[0] if found else None

    def records(self) -> list[dict]:
        path = self.log_path()
        if path is None:
            return []
        out = []
        for line in path.read_text(errors="replace").splitlines():
            try:
                record = json.loads(line)
            except ValueError:
                continue
            if isinstance(record, dict):
                out.append(record)
        return out

    def close(self) -> None:
        try:
            os.killpg(self.process.pid, signal.SIGTERM)
            self.process.wait(timeout=10)
        except (OSError, subprocess.TimeoutExpired):
            try:
                os.killpg(self.process.pid, signal.SIGKILL)
            except OSError:
                pass
        try:
            os.close(self._master)
        except OSError:
            pass


def _epoch(record: dict) -> float | None:
    stamp = record.get("timestamp")
    if not isinstance(stamp, str):
        return None
    try:
        return datetime.fromisoformat(stamp.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def is_retry(record: dict) -> bool:
    return (
        record.get("type") == "system"
        and record.get("subtype") == "api_error"
        and all(
            type(record.get(key)) is int
            for key in ("retryAttempt", "maxRetries", "retryInMs")
        )
    )


def ends_run(record: dict) -> bool:
    return record.get("type") in ("assistant", "user")


def is_reply(record: dict) -> bool:
    message = record.get("message")
    return (
        record.get("type") == "assistant"
        and isinstance(message, dict)
        and message.get("model") != "<synthetic>"
    )


def _kind(record: dict) -> str:
    return (
        f"{record.get('type')}/{record.get('subtype')}"
        if record.get("subtype")
        else str(record.get("type"))
    )


def terminal_busy(output: bytes) -> bool | None:
    """Whether the newest status line still offers ``esc to interrupt``.

    None when no status line was drawn. Escape writes no log record, so the log
    cannot answer this.
    """
    at = output.rfind(STATUS_MARK)
    if at < 0:
        return None
    return b"esc to interrupt" in output[at : at + len(STATUS_MARK) + 40]


def describe_hang(
    records: list[dict], requests: list[dict], since: float, until: float
) -> dict:
    """Measure the hang from fixed record fields only (no message text is read)."""
    window = [
        r for r in records if (_epoch(r) or 0) >= since and (_epoch(r) or 0) <= until
    ]
    retries = [r for r in window if is_retry(r)]
    first_retry = _epoch(retries[0]) if retries else None
    # The first run-ending record is the typed request; a second one ended the run,
    # with or without a retry record before it.
    enders = [r for r in window if ends_run(r)]
    run_end = enders[1] if len(enders) > 1 else None
    # The current run is the retry records after the newest run-ending record.
    newest_end = max(((_epoch(r) or 0) for r in window if ends_run(r)), default=since)
    current_run = [r for r in retries if (_epoch(r) or 0) > newest_end]
    attempts = []
    for request in requests:
        if not since <= request["at"] <= until:
            continue
        ender = next((r for r in window if (_epoch(r) or 0) > request["at"]), None)
        attempts.append(
            {
                "behaviour": request["behaviour"],
                "silent_seconds": round((_epoch(ender) or 0) - request["at"], 1)
                if ender
                else None,
                "ended_by": _kind(ender)
                if ender
                else "no record before the capture ended",
                "request_timeout": bool(ender and is_retry(ender))
                and request["behaviour"] == "silent",
            }
        )
    age = (
        until - _epoch(current_run[0])
        if current_run and _epoch(current_run[0])
        else None
    )
    return {
        "record_kinds_gained": sorted({_kind(r) for r in window}),
        "retry_records": len(retries),
        "newest_retry": (
            {
                key: retries[-1].get(key)
                for key in ("retryAttempt", "maxRetries", "retryInMs")
            }
            if retries
            else None
        ),
        "first_retry_after_prompt_seconds": round(first_retry - since, 1)
        if first_retry
        else None,
        "attempts": attempts,
        "client_ended_run": _kind(run_end) if run_end else None,
        "client_ended_run_after_prompt_seconds": (
            round((_epoch(run_end) or 0) - since, 1) if run_end else None
        ),
        "client_ended_run_after_first_retry_seconds": (
            round((_epoch(run_end) or 0) - first_retry, 1)
            if run_end and first_retry
            else None
        ),
        "current_run_retry_records_at_capture": len(current_run),
        "current_run_age_seconds_at_capture": round(age, 1)
        if age is not None
        else None,
        "reaches_mark_run_age_900": bool(age is not None and age >= 900),
    }


def longest_gap_without_turn_record(
    records: list[dict], since: float, until: float
) -> float:
    """Longest stretch in [since, until] with no assistant or user record."""
    marks = sorted(
        stamp
        for r in records
        if ends_run(r) and (stamp := _epoch(r)) is not None and since <= stamp <= until
    )
    points = [since, *marks, until]
    return round(max(b - a for a, b in zip(points, points[1:])), 1)


def run_scenario(name: str, out: Path, args: argparse.Namespace) -> dict:
    scratch = Path(tempfile.mkdtemp(prefix=f"api-retry-hang-{name}-"))
    workdir, config_dir, control = (
        scratch / "work",
        scratch / "config",
        scratch / "control",
    )
    workdir.mkdir()
    config_dir.mkdir()
    control.write_text("silent" if name == "silent" else "error")
    gateway = Gateway(control, slow_seconds=args.slow_s).start()
    session = Session(args.claude, gateway.port, workdir, config_dir)
    result: dict = {
        "scenario": name,
        "session_id": session.session_id,
        "flags": session.flags,
    }

    def mark(label: str) -> None:
        (out / f"{name}-{label}.pty").write_bytes(session.output())

    def save_log(label: str) -> None:
        path = session.log_path()
        if path is not None:
            shutil.copyfile(path, out / f"{name}-{label}.jsonl")

    try:
        session.wait_quiet(3.0, 60.0)
        mark("1-before")
        prompted_at = time.time()
        session.type_line("Reply with the single word OK.")
        while not gateway.requests and time.time() - prompted_at < 120:
            time.sleep(0.05)
        if not gateway.requests:
            # Stop early: a session stuck on a first-run dialog would waste the whole capture.
            mark("failed")
            raise RuntimeError(
                f"no request reached the gateway in 120 seconds; see {name}-failed.pty"
            )
        if name == "slow":
            # One error answer, then a valid answer sent in small pieces.
            control.write_text("slow")
            deadline = prompted_at + args.slow_s + 300
            reply_at = None
            while time.time() < deadline and reply_at is None:
                time.sleep(2.0)
                reply_at = next(
                    (
                        _epoch(r)
                        for r in session.records()
                        if is_reply(r) and (_epoch(r) or 0) > prompted_at
                    ),
                    None,
                )
            session.wait_quiet(3.0, 30.0)
            mark("2-after-reply")
            save_log("session")
            records = session.records()
            until = reply_at or time.time()
            retries = [
                r for r in records if is_retry(r) and (_epoch(r) or 0) >= prompted_at
            ]
            result.update(
                reply_seen=reply_at is not None,
                reply_after_prompt_seconds=round(until - prompted_at, 1),
                retry_records=len(retries),
                record_kinds_gained=sorted(
                    {_kind(r) for r in records if (_epoch(r) or 0) >= prompted_at}
                ),
                longest_seconds_without_assistant_or_user_record=longest_gap_without_turn_record(
                    records, prompted_at, until
                ),
                requests=[r["behaviour"] for r in gateway.requests],
            )
            return result

        first_retry_at = None
        while True:
            time.sleep(2.0)
            now = time.time()
            if first_retry_at is None:
                first_retry_at = next(
                    (
                        _epoch(r)
                        for r in session.records()
                        if is_retry(r) and (_epoch(r) or 0) >= prompted_at
                    ),
                    None,
                )
                if first_retry_at is not None:
                    save_log("first-retry")
            if (
                first_retry_at is not None
                and now - first_retry_at >= args.hang_after_retry_s
            ):
                break
            if now - prompted_at >= args.hang_max_s:
                break
        hang_end = time.time()
        mark("2-hang")
        save_log("session")
        result["hang"] = describe_hang(
            session.records(), gateway.requests, prompted_at, hang_end
        )
        result["hang"]["capture_seconds_after_prompt"] = round(
            hang_end - prompted_at, 1
        )

        escapes = []
        for _ in range(2):
            before = len(session.records())
            sent_at = time.time()
            session.send(b"\x1b")
            settled = session.wait_quiet(5.0, 30.0)
            gained = session.records()[before:]
            interrupted = any(r.get("type") == "user" for r in gained)
            busy = terminal_busy(session.output())
            escapes.append(
                {
                    "sent_at": datetime.fromtimestamp(sent_at, timezone.utc).isoformat(
                        timespec="milliseconds"
                    ),
                    "settled": settled,
                    "settle_seconds": round(
                        max(session.last_output_at - sent_at, 0.0), 1
                    )
                    if settled
                    else None,
                    "record_kinds_gained": sorted({_kind(r) for r in gained}),
                    "user_record_gained": interrupted,
                    "busy_after": busy,
                }
            )
            # A second Escape only when the first left the session busy: none is sent
            # once the newest status line no longer offers the interrupt, once the
            # log gained a user record, or when the client had already ended the run.
            if busy is False or interrupted or result["hang"]["client_ended_run"]:
                break
        result["escapes"] = escapes
        mark("3-after-escape")
        save_log("after-escape")

        control.write_text("answer")
        resumed_at = time.time()
        session.type_line(RESUME_PROMPT)
        answered = False
        while time.time() - resumed_at < 90 and not answered:
            time.sleep(1.0)
            answered = any(
                is_reply(r) and (_epoch(r) or 0) > resumed_at for r in session.records()
            )
        session.wait_quiet(3.0, 30.0)
        mark("4-after-resume")
        save_log("final")
        result["answered_resume_prompt"] = answered
        result["requests"] = [r["behaviour"] for r in gateway.requests]
        return result
    finally:
        session.close()
        gateway.stop()
        (out / f"{name}-result.json").write_text(json.dumps(result, indent=2) + "\n")
        shutil.rmtree(scratch, ignore_errors=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--scenarios", default="error,silent,slow")
    parser.add_argument(
        "--claude",
        default="claude",
        help="the real Claude Code program, not a launcher script",
    )
    parser.add_argument(
        "--hang-after-retry-s",
        type=float,
        default=960.0,
        help="16 minutes after the first retry",
    )
    parser.add_argument(
        "--hang-max-s", type=float, default=2400.0, help="40 minutes in all"
    )
    parser.add_argument(
        "--slow-s", type=float, default=1200.0, help="length of the slow answer"
    )
    args = parser.parse_args()
    names = [name for name in args.scenarios.split(",") if name]
    if any(name not in ("error", "silent", "slow") for name in names):
        parser.error("scenarios are error, silent and slow")
    resolved = shutil.which(args.claude)
    if resolved is None:
        parser.error(f"program not found: {args.claude}")
    # A launcher script can swap in a real credential and a real gateway, so refuse one.
    with open(resolved, "rb") as handle:
        head = handle.read(64)
    # Only the interpreter line counts: a shell launcher may name node further down.
    if head[:2] == b"#!" and b"node" not in head.split(b"\n", 1)[0]:
        parser.error(
            f"{resolved} is a launcher script; pass --claude <the real Claude Code program>"
        )
    args.claude = resolved
    args.out.mkdir(parents=True, exist_ok=True)
    version = subprocess.run(
        [args.claude, "--version"], capture_output=True, text=True, check=False
    ).stdout.strip()
    results: dict[str, dict] = {}

    def work(name: str) -> None:
        try:
            results[name] = run_scenario(name, args.out, args)
        except Exception as error:  # one failed scenario must not hide the others
            results[name] = {"scenario": name, "failed": repr(error)}

    threads = [threading.Thread(target=work, args=(name,)) for name in names]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    summary = {
        "cli_version": version,
        "date": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "results": [results[name] for name in names],
    }
    (args.out / "run.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 1 if any("failed" in r for r in results.values()) else 0


if __name__ == "__main__":
    raise SystemExit(main())
