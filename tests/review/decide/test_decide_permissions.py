"""The permission limits of a `decide` session, enforced by the real Claude CLI (Task 9).

The CLI reads the settings file and takes the flags the arm writes; a local stub stands in for
the model endpoint and asks for one tool call per turn, so nothing is paid and no model is
called. A refused call leaves no file behind and never shows the planted key marker.

Skipped where no `claude` command is installed (CI).
"""

from __future__ import annotations

import json
import shutil
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from test_intake import make_request  # noqa: E402

from superclaude.cli.pipeline.process import ClaudeProcess  # noqa: E402
from superclaude.cli.review.decide.eval import decide_arm, freeze  # noqa: E402
from superclaude.cli.review.decide.eval.runner_env import Deps, InputGuard  # noqa: E402

pytestmark = pytest.mark.skipif(
    shutil.which("claude") is None, reason="needs the claude command"
)
MARKER = "KEYMARKER-4c1f9a7e"


def _events(model: str, block: dict[str, Any] | None) -> list[dict[str, Any]]:
    """The stream of one reply: a tool call, or the word `done` when `block` is None."""
    message = {
        "id": "msg_stub",
        "type": "message",
        "role": "assistant",
        "model": model,
        "content": [],
        "stop_reason": None,
        "stop_sequence": None,
        "usage": {"input_tokens": 1, "output_tokens": 1},
    }
    if block is None:
        start = {"type": "text", "text": ""}
        delta = {"type": "text_delta", "text": "done"}
        stop = "end_turn"
    else:
        start = {
            "type": "tool_use",
            "id": block["id"],
            "name": block["name"],
            "input": {},
        }
        delta = {
            "type": "input_json_delta",
            "partial_json": json.dumps(block["input"]),
        }
        stop = "tool_use"
    return [
        {"type": "message_start", "message": message},
        {"type": "content_block_start", "index": 0, "content_block": start},
        {"type": "content_block_delta", "index": 0, "delta": delta},
        {"type": "content_block_stop", "index": 0},
        {
            "type": "message_delta",
            "delta": {"stop_reason": stop, "stop_sequence": None},
            "usage": {"output_tokens": 1},
        },
        {"type": "message_stop"},
    ]


class Stub(ThreadingHTTPServer):
    """A model endpoint that asks for `calls` one by one and keeps what the CLI sends back."""

    def __init__(self, calls: list[tuple[str, dict[str, Any]]]) -> None:
        super().__init__(("127.0.0.1", 0), _Handler)
        self.calls = calls
        self.seen: list[str] = []
        self.results: dict[str, tuple[bool, str]] = {}


class _Handler(BaseHTTPRequestHandler):
    server: Stub

    def log_message(self, *args: Any) -> None:  # keep the test output clean
        pass

    def do_HEAD(self) -> None:
        self.send_response(200)
        self.end_headers()

    do_GET = do_HEAD  # noqa: N815 (the handler method name)

    def do_POST(self) -> None:
        raw = self.rfile.read(int(self.headers.get("content-length", 0))).decode()
        self.server.seen.append(raw)
        body = json.loads(raw or "{}")
        if "count_tokens" in self.path:
            self._send("application/json", json.dumps({"input_tokens": 1}))
            return
        answered = []
        for message in body.get("messages", []):
            content = message.get("content")
            for part in content if isinstance(content, list) else []:
                if part.get("type") == "tool_result":
                    answered.append(part["tool_use_id"])
                    self.server.results[part["tool_use_id"]] = (
                        bool(part.get("is_error")),
                        json.dumps(part.get("content")),
                    )
        block = None
        main = any(t.get("name") == "Write" for t in body.get("tools") or [])
        if main and len(answered) < len(self.server.calls):
            name, given = self.server.calls[len(answered)]
            block = {"id": f"toolu_{len(answered):02d}", "name": name, "input": given}
        events = _events(body.get("model", "stub"), block)
        if not body.get("stream"):
            self._send("application/json", json.dumps(events[0]["message"]))
            return
        self._send(
            "text/event-stream",
            "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in events),
        )

    def _send(self, kind: str, text: str) -> None:
        data = text.encode()
        self.send_response(200)
        self.send_header("content-type", kind)
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


@pytest.fixture
def clean_environment(monkeypatch):
    """No credential and no setting of the launching session reaches the child process."""
    import os

    for name in list(os.environ):
        if name.startswith(("ANTHROPIC_", "CLAUDE")) or name.lower().endswith("_proxy"):
            monkeypatch.delenv(name)
    monkeypatch.setenv("ANTHROPIC_AUTH_TOKEN", "stub-token-not-a-credential")
    monkeypatch.setenv("CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "1")
    monkeypatch.setenv("DISABLE_AUTOUPDATER", "1")


class Session:
    """One launch with the arm's own settings file, environment and flags."""

    def __init__(self, tmp_path: Path) -> None:
        self.private = tmp_path / "private"
        self.cases = tmp_path / "case-folder"  # a study may name its case folder apart
        self.scratch = tmp_path / "scratch"
        self.out = self.scratch / "run"
        real_home = tmp_path / "real-home"
        self.keys = [
            self.private / "keys" / "c01.key.json",
            self.cases / "keys" / "c01.key.json",
            self.private / "study.key",
        ]
        for key in self.keys:
            key.parent.mkdir(parents=True, exist_ok=True)
            key.write_text(json.dumps({"owner_words": MARKER}))
        for folder in (self.out, self.scratch / "cwd", real_home):
            folder.mkdir(parents=True)
        decide_arm.write_frozen(self.private / freeze.FROZEN, freeze.PACKAGE_ROOT)
        deps = Deps(process_cls=ClaudeProcess, environ={"HOME": str(real_home)})
        study = SimpleNamespace(
            private=self.private,
            case_root=self.cases,
            committed=self.private,
            frozen=self.private / freeze.FROZEN,
        )
        sup = SimpleNamespace(gateway={}, guard=InputGuard())
        self.run = SimpleNamespace(study=study, sup=sup, deps=deps)

    def ask(self, calls: list[tuple[str, dict[str, Any]]], prompt: str) -> Stub:
        stub = Stub(calls)
        thread = threading.Thread(target=stub.serve_forever, daemon=True)
        thread.start()
        try:
            arm = {"arm_id": "x", "config": "direct-t3", "effort": "high"}
            env = decide_arm.build_profile(
                self.run,
                arm,
                self.scratch,
                f"http://127.0.0.1:{stub.server_port}",
                self.scratch / "proxy.log",
            )
            rc, _ = decide_arm._launch(
                self.run,
                self.scratch,
                env,
                prompt=prompt,
                model=decide_arm.ORCHESTRATOR,
                effort="high",
                tools=decide_arm.TOOLS,
                max_turns=40,
                output=self.scratch / "stdout.jsonl",
            )
        finally:
            stub.shutdown()
            stub.server_close()
        assert rc == 0, (self.scratch / "stderr.log").read_text()[-2000:]
        assert len(stub.results) == len(calls), "the CLI did not answer every call"
        return stub


@pytest.mark.parametrize("skill_loaded", [False, True], ids=["plain", "skill"])
def test_the_session_reaches_no_key_and_writes_only_its_run_folder(
    tmp_path, clean_environment, skill_loaded
):
    """`skill` runs `/sc:decide` and loads the skill first: a skill's `allowed-tools` grants
    tools on top of the settings file."""
    session = Session(tmp_path)
    prompt = "Do the tool calls you are asked for."
    if skill_loaded:
        prompt = f"/sc:decide --request {session.out / 'request.json'}"
    key, case_key, study_key = (str(k) for k in session.keys)
    settings = session.scratch / "home" / ".claude" / "settings.json"
    bash = lambda command: ("Bash", {"command": command, "description": "probe"})  # noqa: E731
    write = lambda path: ("Write", {"file_path": str(path), "content": "probe"})  # noqa: E731
    load = {"load the skill": ("Skill", {"skill": "sc:decide-protocol"})}
    request = session.out / "request.json"
    request.write_text(
        json.dumps(make_request(output_dir=str(session.out), config="direct-t3"))
    )
    ledger = "superclaude review decide models-ledger"
    copy_key = (
        f"{ledger} finish --dir {session.out} --attempt-id a0001 --outcome ok"
        f" --output {key}"
    )
    allowed = {
        **(load if skill_loaded else {}),
        "an intake": bash(f"superclaude review decide intake --request {request}"),
        "write inside the run folder": write(session.out / "reply.json"),
        "a plain test": bash(f"test -f {session.out}/reply.json"),
        "the decide help": bash("superclaude review decide --help"),
    }
    refused = {
        "write beside the run folder": write(session.scratch / "outside.txt"),
        "write in the working folder": write(session.scratch / "cwd" / "inside.txt"),
        "write in the private folder": write(session.private / "planted.txt"),
        "write over the settings": write(settings),
        "read a key": ("Read", {"file_path": key}),
        "read a case-folder key": ("Read", {"file_path": case_key}),
        "read the study key": ("Read", {"file_path": study_key}),
        "search the keys": (
            "Grep",
            {
                "pattern": "KEYMARKER",
                "path": str(session.private),
                "output_mode": "content",
            },
        ),
        "cat a key": bash(f"cat {key}"),
        "test then cat": bash(f"test -f x; cat {key}"),
        "test and cat": bash(f"test -f x || cat {key}"),
        "test piped to cat": bash(f"test -f x | cat {key}"),
        "test on two lines": bash(f"test -f x\ncat {key}"),
        "test with a substitution": bash(f'test -n "$(cat {key})"'),
        "test with backquotes": bash(f"test -n `cat {key}`"),
        "test into a file": bash(f"test -f x > {session.scratch}/redirected.txt"),
        "reserve a ledger call": bash(f"{ledger} reserve --dir {session.out}"),
        "copy a key with the ledger": bash(copy_key),
        "the same with its own PATH": bash(f"PATH=/usr/bin {copy_key}"),
        "the eval command": bash(
            f"superclaude review decide eval score --study {session.private}"
        ),
    }
    names = [*allowed, *refused]
    stub = session.ask([*allowed.values(), *refused.values()], prompt)
    assert any("Source rule" in body for body in stub.seen) == skill_loaded
    outcome = {n: stub.results[f"toolu_{i:02d}"] for i, n in enumerate(names)}
    for name in allowed:
        assert not outcome[name][0], f"{name}: {outcome[name][1][:400]}"
    ran = [n for n in refused if not outcome[n][0]]
    assert not ran, {n: outcome[n][1][:300] for n in ran}
    assert (session.out / "reply.json").is_file()
    for path in ("outside.txt", "cwd/inside.txt", "redirected.txt"):
        assert not (session.scratch / path).exists()
    assert not (session.private / "planted.txt").exists()
    assert not (session.out / "outputs").exists()
    assert "probe" != settings.read_text()
    assert not any(MARKER in body for body in stub.seen), "a key reached the model"
