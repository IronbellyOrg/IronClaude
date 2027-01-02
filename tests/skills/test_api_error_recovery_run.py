"""Issue 901: SIMULATED coordinator recovery run, through a pseudo-terminal.

What this is: a test-side coordinator (``api_error_coordinator_sim``) on a simulated
clock, a stand-in worker process in a pty (``api_error_fake_worker``) and a scripted
local gateway. The scripted ``OK`` shows request resumption, not model reasoning.
What it is not: a live production recovery. Only throwaway local processes receive input.
"""

from __future__ import annotations

import contextlib
import json
import os
import pty
import re
import select
import shutil
import signal
import subprocess
import time
import types
import urllib.error
import urllib.request
from datetime import timedelta
from pathlib import Path

import pytest

from tests.skills import api_error_coordinator_sim as sim
from tests.skills import api_error_fake_worker as fw

HERE = Path(__file__).parent


def error_record() -> dict:
    """The retained error record; an empty read names the file instead of IndexError."""
    entries = sim.load_transcript(fw.HALT_JSONL, upto_line=fw.ERROR_RECORD_LINE)
    if not entries:
        stat = fw.HALT_JSONL.stat()
        raise AssertionError(
            f"no transcript entries in {fw.HALT_JSONL}: "
            f"size {stat.st_size} bytes, mtime {stat.st_mtime} (read just after)"
        )
    return entries[-1]


def error_time():
    return sim.parse_ts(error_record()["timestamp"])


def clock_file(tmp_path, minutes: float) -> Path:
    f = tmp_path / "clock.txt"
    f.write_text(fw._stamp(error_time() + timedelta(minutes=minutes)), encoding="utf-8")
    return f


# --- the stand-in worker alone ---------------------------------------------------


def test_an_empty_retained_transcript_names_itself(tmp_path, monkeypatch):
    empty = tmp_path / "halt.jsonl"
    empty.write_text("", encoding="utf-8")
    monkeypatch.setattr(fw, "HALT_JSONL", empty)
    with pytest.raises(AssertionError) as caught:
        clock_file(tmp_path, 10)
    message = str(caught.value)
    assert str(empty) in message and "size 0 bytes" in message
    assert f"mtime {empty.stat().st_mtime}" in message


def test_stand_in_worker_prints_the_halt_screen_then_resumes_after_the_retry_message(
    tmp_path,
):
    clock = clock_file(tmp_path, 10)
    with fw.PtyWorker("recover", tmp_path / "w", clock) as worker:
        assert worker.wait_for(
            lambda: "API Error" in sim.current_screen(worker.read_screen())
        )
        screen = sim.current_screen(worker.read_screen())
        assert (
            screen.splitlines()[-1].strip() == "$" and "esc to interrupt" not in screen
        )
        worker.send("retry the interrupted request")
        assert worker.wait_for(
            lambda: "claude: OK" in sim.current_screen(worker.read_screen())
        )
        entries = worker.read_transcript()
        user = next(e for e in reversed(entries) if e.get("type") == "user")
        answer = entries[-1]
        assert answer["type"] == "assistant" and sim.is_substantive(answer)
        assert (
            sim.parse_ts(answer["timestamp"])
            > sim.parse_ts(user["timestamp"])
            > error_time()
        )
        assert worker.received() == ["retry the interrupted request"]


def test_stand_in_worker_can_fail_again(tmp_path):
    with fw.PtyWorker("fail-again", tmp_path / "w", clock_file(tmp_path, 10)) as worker:
        assert worker.wait_for(
            lambda: "API Error" in sim.current_screen(worker.read_screen())
        )
        worker.send("retry")
        assert worker.wait_for(
            lambda: (
                len([e for e in worker.read_transcript() if sim.is_api_error(e)]) == 2
            )
        )
        assert not any(sim.is_substantive(e) for e in worker.read_transcript())


def test_busy_stand_in_worker_never_reads_input(tmp_path):
    with fw.PtyWorker("busy", tmp_path / "w", clock_file(tmp_path, 10)) as worker:
        assert worker.wait_for(
            lambda: "esc to interrupt" in sim.current_screen(worker.read_screen())
        )
        worker.send("typed into a busy worker")
        worker.wait_for(lambda: False, timeout=0.5)
        assert worker.received() == []


# --- the scripted gateway --------------------------------------------------------


def _post(base: str) -> int:
    req = urllib.request.Request(
        base + "/v1/messages",
        data=json.dumps({"model": "m", "stream": True, "messages": []}).encode(),
        headers={"Content-Type": "application/json", "x-api-key": fw.DUMMY_KEY},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            body = resp.read()
            assert b"OK" in body and b"message_stop" in body
            return resp.status
    except urllib.error.HTTPError as exc:
        assert json.loads(exc.read()) == fw.ERROR_BODY
        return exc.code


def test_fake_gateway_returns_500_once_then_200():
    with fw.FakeGateway() as gw:
        assert gw.base_url.startswith("http://127.0.0.1:")
        assert [_post(gw.base_url), _post(gw.base_url)] == [500, 200]
        assert gw.message_requests == 2


def test_count_tokens_requests_do_not_use_up_the_scripted_failure():
    with fw.FakeGateway() as gw:
        req = urllib.request.Request(
            gw.base_url + "/v1/messages/count_tokens", data=b"{}", method="POST"
        )
        assert urllib.request.urlopen(req, timeout=5).status == 200
        assert gw.message_requests == 0 and _post(gw.base_url) == 500


def test_only_loopback_and_the_dummy_credential_are_used():
    source = Path(fw.__file__).read_text(encoding="utf-8")
    assert "https://" not in source
    hosts = re.findall(r"http://([^/\"' {:]+)", source)
    assert hosts and all(h == "127.0.0.1" for h in hosts)
    assert fw.DUMMY_KEY == "local-fixture-only"
    assert not re.search(r"sk-ant-[A-Za-z0-9]|ANTHROPIC_AUTH_TOKEN|Bearer ", source)


# --- the simulated coordinator against the stand-in worker ------------------------


@contextlib.contextmanager
def session(tmp_path, mode, statuses=(500, 200)):
    """A simulated coordinator, a stand-in worker in a pty and a scripted gateway.

    The worker stamps its transcript entries from the simulated clock (the clock file),
    so entry ages and the coordinator's ``now`` agree. ``facts`` records what the run
    notes held at the moment of the one typed send.
    """
    clock = sim.SimClock(error_time())
    clock_path = tmp_path / "clock.txt"
    notes = tmp_path / "run-notes.jsonl"
    facts: dict = {}

    def tick():  # atomic: the worker must never read a half-written clock file
        tmp = clock_path.with_suffix(".tmp")
        tmp.write_text(fw._stamp(clock.now), encoding="utf-8")
        os.replace(tmp, clock_path)

    tick()
    with (
        fw.FakeGateway(statuses) as gw,
        fw.PtyWorker(mode, tmp_path / "w", clock_path, gw.base_url) as worker,
    ):
        assert worker.wait_for(
            lambda: sim.current_screen(worker.read_screen()).rstrip().endswith("$")
        ), "the stand-in worker never drew its screen"

        def send(text):
            facts["notes_at_send"] = (
                notes.read_text(encoding="utf-8") if notes.exists() else ""
            )
            facts["entries_at_send"] = len(worker.read_transcript())
            worker.send(text)
            # The worker stamps its entries from the clock file, so it must finish before
            # the next sweep moves the simulated clock (otherwise the stamps race the tick).
            assert worker.wait_for(
                lambda: len(worker.read_transcript()) >= facts["entries_at_send"] + 2,
                timeout=10,
            ), "the stand-in worker did not answer the typed line"

        def on_sweep(coord, minute):
            tick()
            if (
                coord.sent
            ):  # the worker answers in real time; let it before the next sweep
                worker.wait_for(
                    lambda: (
                        len(worker.read_transcript()) >= facts["entries_at_send"] + 2
                    ),
                    timeout=10,
                )

        coord = sim.Coordinator(
            clock=clock,
            read_screen=worker.read_screen,
            read_transcript=worker.read_transcript,
            send=send,
            notes_path=notes,
        )
        yield types.SimpleNamespace(
            coord=coord,
            worker=worker,
            gw=gw,
            facts=facts,
            notes=notes,
            on_sweep=on_sweep,
        )


def incident_id() -> str:
    return error_record()["uuid"]


def test_recoverable_error_run_detect_record_send_resume(tmp_path, capsys):
    with session(tmp_path, "recover") as s:
        s.coord.run(15, s.on_sweep)  # sweeps at +0, +5, +10, +15 simulated minutes
        c, inc = s.coord, incident_id()
        message = sim.load_constants().message_template.replace("<incident>", inc)
        assert c.detected_at_min == 10 and len(c.sent) == 1
        assert c.sent == [message] and "<incident>" not in message and inc in message
        assert s.worker.received() == [message]  # the one typed send reached the worker
        # the run notes held the intent line, with identity and the spent allowance, BEFORE the send
        first = s.facts["notes_at_send"].splitlines()[0]
        assert (
            '"event": "intent"' in first
            and inc in first
            and '"allowance_spent": true' in first
        )
        # input acceptance is not progress: progress is a later assistant turn, seen at a later sweep
        entries = s.worker.read_transcript()
        user = next(e for e in reversed(entries) if e["type"] == "user")
        assert (
            sim.is_substantive(entries[-1])
            and entries[-1]["timestamp"] > user["timestamp"]
        )
        assert c.progress_at_min == 15 > c.detected_at_min
        assert c.l5_reports == []
        assert (
            s.gw.message_requests == 2
        )  # the scripted 500, then the request after the message
        line = (
            f"detect +{c.detected_at_min:.0f} min -> record intent in run notes -> send once "
            f"(+{c.detected_at_min:.0f} min) -> observe progress +{c.progress_at_min:.0f} min | "
            f"gateway message requests: {s.gw.message_requests} | simulated coordinator, scripted gateway"
        )
        (tmp_path / "recovery-run.txt").write_text(
            "\n".join(c.log + [line]), encoding="utf-8"
        )
        with capsys.disabled():
            print("\n" + "\n".join("  " + ln for ln in c.log))
            print("  " + line)


def test_worker_that_fails_again_gets_one_message_and_a_report(tmp_path):
    with session(tmp_path, "recover", statuses=(500, 500)) as s:
        s.coord.run(15, s.on_sweep)
        c = s.coord
        assert len(c.sent) == 1 and s.worker.received() == c.sent
        assert len(c.l5_reports) == 1
        assert "repeated terminal API error" in c.l5_reports[0]["reason"]
        assert not any(sim.is_substantive(e) for e in s.worker.read_transcript())
        assert s.gw.message_requests == 2


def test_no_second_message_when_the_new_error_ages_in(tmp_path):
    """A second incident without substantive resumed work in between cannot reset the allowance."""
    with session(tmp_path, "recover", statuses=(500, 500)) as s:
        decisions = s.coord.run(30, s.on_sweep)
        # the second error is eligible (S12 for a different incident) but must not be sent to
        s12 = [d for d in decisions if d.state == "S12"]
        assert len({d.incident for d in s12}) == 2, (
            "the second incident never became eligible"
        )
        assert len(s.coord.sent) == 1 and s.worker.received() == s.coord.sent
        assert s.gw.message_requests == 2
        assert any(
            "repeated terminal API error" in r["reason"] for r in s.coord.l5_reports
        )


def test_busy_worker_gets_no_input_for_30_simulated_minutes(tmp_path):
    with session(tmp_path, "busy") as s:
        decisions = s.coord.run(30, s.on_sweep)
        assert not any(d.send_allowed for d in decisions)
        assert s.coord.sent == [] and s.worker.received() == []
        assert s.gw.message_requests == 0
        assert set(
            ln.split("sweep: ")[1].split(" ")[0] for ln in s.coord.log if "sweep:" in ln
        ) == {"busy"}


def test_worker_at_a_permission_prompt_gets_no_input(tmp_path):
    with session(tmp_path, "permission") as s:
        decisions = s.coord.run(30, s.on_sweep)
        assert not any(d.send_allowed for d in decisions)
        assert s.coord.sent == [] and s.worker.received() == []
        assert any(
            "person or permission prompt" in r for d in decisions for r in d.reasons
        )


# --- negative controls: remove one protection and the run changes ----------------


def test_control_skipping_the_notes_write_sends_without_a_record(tmp_path, monkeypatch):
    monkeypatch.setattr(sim.Coordinator, "_note", lambda self, obj: None)
    with session(tmp_path, "recover") as s:
        s.coord.run(10, s.on_sweep)
        assert len(s.coord.sent) == 1
        assert (
            '"event": "intent"' not in s.facts["notes_at_send"]
        )  # the ordering check would fail


def test_control_allowing_a_second_send_would_send_twice(tmp_path, monkeypatch):
    # the one-message guard is two parts: the in-memory incident state and its run-notes rebuild
    monkeypatch.setattr(
        sim.Coordinator, "_observe_sent", lambda self, entries: self._incidents.clear()
    )
    monkeypatch.setattr(
        sim.Coordinator, "_unresolved_before", lambda self, inc, entries: False
    )
    with session(tmp_path, "recover", statuses=(500, 500)) as s:
        s.coord.run(25, s.on_sweep)
        assert len(s.coord.sent) == 2  # the one-message cap is what keeps this at 1


def test_control_treating_input_acceptance_as_progress_would_send_twice(
    tmp_path, monkeypatch
):
    def input_accepted_is_progress(self, entries):
        for (
            inc,
            st,
        ) in self._incidents.items():  # mutation: a typed line that was accepted counts
            if st["sent"] and not st["progress"]:
                if any(e.get("type") == "user" for e in entries[st["sent_index"] :]):
                    st["progress"] = True
                    self._note(
                        {"event": "progress", "incident": inc}
                    )  # as the real one does

    monkeypatch.setattr(sim.Coordinator, "_observe_sent", input_accepted_is_progress)
    with session(tmp_path, "recover", statuses=(500, 500)) as s:
        s.coord.run(25, s.on_sweep)
        assert (
            len(s.coord.sent) == 2
        )  # the substantive-progress check is what keeps this at 1


# --- the real CLI, when it is installed --------------------------------------------


def _claude_binary() -> str:
    """The real Claude Code binary, never a launcher script that rewrites the credentials.

    The workspace's ``claude`` is a wrapper that runs ``unset ANTHROPIC_API_KEY`` and routes
    through ccsession, so the test's dummy key never reaches the CLI: it halts with an auth
    error before it makes any request, and the scripted gateway sees none. The wrapper names the
    real binary in ``claude_bin="..."``; use that one when it exists.
    """
    path = shutil.which("claude")
    if path is None:
        return "claude"
    try:
        head = Path(path).read_text(encoding="utf-8", errors="ignore")[:4000]
    except OSError:
        return path
    if not head.startswith("#!"):
        return path
    named = re.search(r'^claude_bin="([^"]+)"', head, re.MULTILINE)
    return named.group(1) if named and Path(named.group(1)).exists() else path


def _real_cli_env(base_url: str, config_dir: str) -> dict:
    env = os.environ.copy()
    for key in list(env):
        if key.endswith(
            ("_KEY", "_TOKEN", "_SECRET", "_PASSWORD", "_COOKIE")
        ) or key in (
            "CLAUDECODE",
            "ANTHROPIC_AUTH_TOKEN",
        ):
            env.pop(key, None)
    env.update(
        ANTHROPIC_API_KEY=fw.DUMMY_KEY,
        ANTHROPIC_BASE_URL=base_url,
        CLAUDE_CODE_MAX_RETRIES="0",
        CLAUDE_CODE_FORCE_SESSION_PERSISTENCE="1",
        CLAUDE_CONFIG_DIR=config_dir,
        TERM="xterm-256color",
    )
    return env


@pytest.mark.skipif(shutil.which("claude") is None, reason="claude CLI not installed")
def test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message(
    tmp_path, capsys
):
    """Simulated coordinator, real interactive CLI, scripted local gateway, dummy credential.

    Test-setup input (the first-run answers, as in .dev/issues/901/evidence/screen_probe.py)
    is allowed; the coordinator types only the one retry message, and only after S12.
    CLI wording varies by version; this was written against Claude Code 2.1.332.
    """
    work, config = tmp_path / "work", tmp_path / "config"
    work.mkdir()
    config.mkdir()
    with fw.FakeGateway((500, 200)) as gw:
        master, slave = pty.openpty()
        command = [
            _claude_binary(), "Reply with the word OK", "--bare", "--ax-screen-reader",
            "--model", "claude-gw-tier2", "--tools", "", "--disable-slash-commands",
            "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}',
        ]  # fmt: skip
        proc = subprocess.Popen(
            command, cwd=work, env=_real_cli_env(gw.base_url, str(config)),
            stdin=slave, stdout=slave, stderr=slave, start_new_session=True,
        )  # fmt: skip
        os.close(slave)
        raw = bytearray()

        def drain(seconds: float) -> None:
            end = time.monotonic() + seconds
            while time.monotonic() < end:
                if select.select([master], [], [], 0.1)[0]:
                    try:
                        part = os.read(master, 65536)
                    except OSError:
                        return
                    if not part:
                        return
                    raw.extend(part)

        def transcript() -> list[dict]:
            return [
                json.loads(ln)
                for f in sorted(config.glob("projects/**/*.jsonl"))
                for ln in f.read_text(encoding="utf-8").splitlines()
                if ln.strip()
            ]

        try:
            answered: set[str] = set()
            setup = [  # (name, marker present in the raw stream, answer): test-setup input
                ("theme", lambda b: b"Select with numbers [1-7]" in b, b"1\r"),
                ("key", lambda b: b"Do you want to use this API key?" in b, b"y\r"),
                ("notes", lambda b: b"Security notes:" in b and b"Press Enter to continue" in b, b"\r"),
                # A long path wraps onto a second "> " line, so join the wrapped lines first.
                ("trust", lambda b: b"y. Yes, I trust this folder" in b and str(work).encode() in b.replace(b"\r\n> ", b""), b"y\r"),
            ]  # fmt: skip
            deadline = time.monotonic() + 90
            while time.monotonic() < deadline:
                drain(0.3)
                for name, seen, answer in setup:
                    if name not in answered and seen(bytes(raw)):
                        os.write(master, answer)
                        answered.add(name)
                halted = "API Error" in sim.current_screen(bytes(raw)) and any(
                    sim.is_api_error(e) for e in transcript()
                )
                if halted or proc.poll() is not None:
                    break
            drain(1.0)
            tail = sim.current_screen(bytes(raw))[-600:]
            assert any(sim.is_api_error(e) for e in transcript()), (
                f"no terminal error record; screen tail:\n{tail}"
            )
            error = next(e for e in transcript() if sim.is_api_error(e))
            assert gw.message_requests == 1, (
                "the CLI should have made exactly the one scripted failing request"
            )
            sent_typed: list[str] = []

            def send(text):
                sent_typed.append(text)
                # Text, a pause, then Enter: one chunk that ends in Enter is read as a paste
                # and does not submit. (The Orca send path also types the text and then Enter.)
                os.write(master, text.encode("utf-8"))
                drain(0.8)
                os.write(master, b"\r")

            def on_sweep(coord, minute):
                if coord.sent:  # let the real CLI make its second request and answer
                    deadline2 = time.monotonic() + 45
                    while time.monotonic() < deadline2:
                        drain(0.3)
                        after = transcript()
                        if gw.message_requests >= 2 and any(
                            sim.is_substantive(e)
                            and (e.get("message") or {}).get("stop_reason")
                            == "end_turn"
                            for e in after[
                                coord._incidents[error["uuid"]]["sent_index"] :
                            ]
                        ):
                            break

            def screen():
                drain(0.2)
                return bytes(raw)

            coord = sim.Coordinator(
                clock=sim.SimClock(sim.parse_ts(error["timestamp"])),
                read_screen=screen,
                read_transcript=transcript,
                send=send,
                notes_path=tmp_path / "run-notes.jsonl",
            )
            coord.run(
                15, on_sweep
            )  # the clock is advanced past W by the sweep schedule
            assert (
                coord.detected_at_min == 10 and len(sent_typed) == 1
            )  # no coordinator input before S12
            assert gw.message_requests == 2
            entries = transcript()
            retry_user = next(
                i for i, e in enumerate(entries) if e.get("type") == "user" and "[coordinator API-error recovery" in json.dumps(e)
            )  # fmt: skip
            assert any(
                sim.is_substantive(e)
                and (e.get("message") or {}).get("stop_reason") == "end_turn"
                for e in entries[retry_user + 1 :]
            )
            assert coord.progress_at_min == 15 and coord.l5_reports == []
            with capsys.disabled():
                print(
                    f"\n  REAL CLI (simulated coordinator, scripted gateway): detect +{coord.detected_at_min:.0f} min -> "
                    f"send once -> observe progress +{coord.progress_at_min:.0f} min | gateway message requests: {gw.message_requests}"
                )
        finally:
            with contextlib.suppress(ProcessLookupError):
                os.killpg(proc.pid, signal.SIGTERM)
            with contextlib.suppress(Exception):
                proc.wait(timeout=10)
            with contextlib.suppress(OSError):
                os.close(master)
