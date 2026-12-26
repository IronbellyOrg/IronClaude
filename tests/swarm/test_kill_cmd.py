"""T07.08 / FR-005 -- ``superclaude swarm kill`` subcommand.

Covers roadmap row R-124 (FR-005). Pins the operator-visible contract
of ``cli/swarm/commands.py::kill_cmd``:

1. Registered with ``swarm_group`` under the ``kill`` name (replaces
   the T01.08 placeholder).
2. Accepts a positional ``JOB_ID`` and an optional ``--output DIR``.
3. Behaviour:

       * Terminates the live ``swarm-<JOB_ID>`` tmux session via
         :func:`tmux.kill`.
       * When ``--output`` is supplied, writes a terminal-state
         ``.swarm-state.json`` AND emits ``done.json`` carrying
         ``terminal_status: killed``. Both writes are atomic
         (tmp + ``os.replace``).
       * Idempotent: a second invocation against the same job_id is a
         clean no-op (tmux session already gone, done.json already on
         disk) and still exits 0.

4. Exit codes:

       * 0  -- session terminated cleanly OR no session was present
               (the AC "Idempotent (kill twice no-op)" branch).
       * 1  -- tmux refused the kill and the session is still running;
               nothing is written to ``--output``.
       * 2  -- usage error: tmux missing on PATH, JOB_ID carries
               tmux-illegal characters, or ``--output`` references a
               non-directory.

5. The tmux integration is monkeypatched in the live tests so the
   suite never spawns a real session; the live-tmux branch is gated
   on ``shutil.which('tmux')``.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.swarm import swarm_group
from superclaude.cli.swarm import tmux as swarm_tmux
from superclaude.cli.swarm.commands import (
    DONE_SENTINEL_FILENAME,
    EXIT_INVALID,
    EXIT_OK,
    EXIT_USAGE,
    KILLED_TERMINAL_STATUS,
    SWARM_STATE_FILENAME,
    kill_cmd,
)
from superclaude.cli.swarm.models import SwarmState
from superclaude.cli.swarm.state import read_state, write_state

TMUX_PRESENT = shutil.which("tmux") is not None
requires_tmux = pytest.mark.skipif(
    not TMUX_PRESENT,
    reason="tmux binary not installed; detached swarm mode unavailable",
)


# ---------------------------------------------------------------------------
# Registration -- AC-002 / T01.08 placeholder replacement.
# ---------------------------------------------------------------------------


def test_kill_cmd_registered_with_swarm_group() -> None:
    """``kill`` is bound on swarm_group to the concrete command."""
    assert "kill" in swarm_group.commands
    assert swarm_group.commands["kill"] is kill_cmd


def test_kill_help_advertises_job_id_argument() -> None:
    """``--help`` documents the positional JOB_ID and ``--output``."""
    runner = CliRunner()
    result = runner.invoke(swarm_group, ["kill", "--help"])
    assert result.exit_code == 0, result.output
    assert "JOB_ID" in result.output
    assert "--output" in result.output


# ---------------------------------------------------------------------------
# Usage-error paths -- EXIT_USAGE.
# ---------------------------------------------------------------------------


def test_kill_rejects_missing_argument() -> None:
    """Missing JOB_ID is a Click usage error (exit 2)."""
    runner = CliRunner()
    result = runner.invoke(swarm_group, ["kill"])
    # Click's own usage-error exit code is also 2.
    assert result.exit_code == 2, result.output


def test_kill_rejects_tmux_illegal_job_id() -> None:
    """A JOB_ID containing tmux-illegal chars exits EXIT_USAGE."""
    runner = CliRunner()
    result = runner.invoke(swarm_group, ["kill", "bad:job"])
    assert result.exit_code == EXIT_USAGE, result.output
    assert "invalid job_id" in result.stderr


def test_kill_tmux_unavailable_exits_usage(monkeypatch) -> None:
    """tmux missing on PATH yields EXIT_USAGE with a clear stderr line."""
    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _name: None)
    runner = CliRunner()
    result = runner.invoke(swarm_group, ["kill", "job-x"])
    assert result.exit_code == EXIT_USAGE, result.output
    assert "tmux is not installed" in result.stderr


def test_kill_runs_inside_tmux(monkeypatch) -> None:
    """Typed inside tmux (``TMUX`` set), kill still reaches ``tmux.kill``.

    ``is_tmux_available`` is not patched: killing a session nests nothing,
    so being inside tmux is no reason to refuse.
    """
    calls: list[str] = []
    monkeypatch.setenv("TMUX", "/tmp/tmux-0/default,1,0")
    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _name: "/usr/bin/tmux")

    def _fake_kill(job_id: str) -> bool:
        calls.append(job_id)
        return True

    monkeypatch.setattr(swarm_tmux, "kill", _fake_kill)

    runner = CliRunner()
    result = runner.invoke(swarm_group, ["kill", "job-in"])
    assert result.exit_code == EXIT_OK, result.output
    assert calls == ["job-in"]


def test_kill_help_states_known_limit_and_drops_nested() -> None:
    """``--help`` names the own-session limit and no longer says "nested"."""
    runner = CliRunner()
    result = runner.invoke(swarm_group, ["kill", "--help"])
    assert result.exit_code == 0, result.output
    text = " ".join(result.output.split())
    assert "own tmux session" in text
    assert "nested" not in text


# ---------------------------------------------------------------------------
# Happy path -- live session terminated, exit 0.
# ---------------------------------------------------------------------------


def test_kill_present_session_calls_tmux_kill(monkeypatch) -> None:
    """When session exists, kill delegates to tmux.kill and exits 0."""
    calls: list[str] = []

    def _fake_kill(job_id: str) -> bool:
        calls.append(job_id)
        return True

    monkeypatch.setattr(swarm_tmux, "kill", _fake_kill)

    runner = CliRunner()
    result = runner.invoke(swarm_group, ["kill", "job-present"])
    assert result.exit_code == EXIT_OK, result.output
    assert calls == ["job-present"]
    assert "terminated tmux session" in result.stderr
    assert "job-present" in result.stderr


def test_kill_missing_session_is_graceful_no_op(monkeypatch) -> None:
    """No live session => exit 0 with a diagnostic on stderr (idempotent)."""
    monkeypatch.setattr(swarm_tmux, "kill", lambda _job_id: False)

    runner = CliRunner()
    result = runner.invoke(swarm_group, ["kill", "job-missing"])
    assert result.exit_code == EXIT_OK, result.output
    assert "no live tmux session" in result.stderr
    assert "job-missing" in result.stderr


# ---------------------------------------------------------------------------
# Terminal-state writes -- --output supplied.
# ---------------------------------------------------------------------------


def _patch_tmux_killed(monkeypatch, killed: bool = True) -> None:
    monkeypatch.setattr(swarm_tmux, "kill", lambda _job_id: killed)


def test_kill_writes_terminal_state_and_done_sentinel(
    tmp_path: Path, monkeypatch
) -> None:
    """With ``--output``, write .swarm-state.json terminal + done.json killed."""
    _patch_tmux_killed(monkeypatch, killed=True)

    # Seed a mid-flight state so the kill flips it to terminal.
    write_state(
        tmp_path / SWARM_STATE_FILENAME,
        SwarmState(state="dispatching", job_id="job-k"),
    )

    runner = CliRunner()
    result = runner.invoke(
        swarm_group,
        ["kill", "job-k", "--output", str(tmp_path)],
    )
    assert result.exit_code == EXIT_OK, result.output

    # State flipped to terminal, job_id preserved.
    state = read_state(tmp_path / SWARM_STATE_FILENAME)
    assert state is not None
    assert state.state == "terminal"
    assert state.job_id == "job-k"

    # done.json carries terminal_status="killed".
    done_path = tmp_path / DONE_SENTINEL_FILENAME
    assert done_path.is_file()
    payload = json.loads(done_path.read_text(encoding="utf-8"))
    assert payload["terminal_status"] == KILLED_TERMINAL_STATUS == "killed"
    assert payload["atomic_write"] is True
    # contract_path is "" for killed runs (no return contract to point at).
    assert payload["contract_path"] == ""


def test_kill_creates_state_when_absent(tmp_path: Path, monkeypatch) -> None:
    """If state file is missing, kill writes a terminal-state stub."""
    _patch_tmux_killed(monkeypatch, killed=True)

    runner = CliRunner()
    result = runner.invoke(
        swarm_group,
        ["kill", "job-fresh", "--output", str(tmp_path)],
    )
    assert result.exit_code == EXIT_OK, result.output

    state = read_state(tmp_path / SWARM_STATE_FILENAME)
    assert state is not None
    assert state.state == "terminal"
    assert state.job_id == "job-fresh"


def test_kill_writes_done_sentinel_when_no_session(tmp_path: Path, monkeypatch) -> None:
    """Even with no tmux session, ``--output`` still gets the killed sentinel.

    This pins the AC "Idempotent (kill twice no-op)" branch: a re-invocation
    after the session is gone must still leave the four-artifact
    observability set in a consistent killed-terminal shape.
    """
    _patch_tmux_killed(monkeypatch, killed=False)

    runner = CliRunner()
    result = runner.invoke(
        swarm_group,
        ["kill", "job-gone", "--output", str(tmp_path)],
    )
    assert result.exit_code == EXIT_OK, result.output

    done_path = tmp_path / DONE_SENTINEL_FILENAME
    assert done_path.is_file()
    payload = json.loads(done_path.read_text(encoding="utf-8"))
    assert payload["terminal_status"] == "killed"


def test_kill_is_idempotent_second_invocation_no_op(
    tmp_path: Path, monkeypatch
) -> None:
    """Calling kill twice must not corrupt state or change the sentinel."""
    _patch_tmux_killed(monkeypatch, killed=True)

    runner = CliRunner()
    first = runner.invoke(
        swarm_group,
        ["kill", "job-twice", "--output", str(tmp_path)],
    )
    assert first.exit_code == EXIT_OK, first.output

    done_path = tmp_path / DONE_SENTINEL_FILENAME
    first_payload = done_path.read_bytes()

    # Second call: tmux session is now gone.
    _patch_tmux_killed(monkeypatch, killed=False)
    second = runner.invoke(
        swarm_group,
        ["kill", "job-twice", "--output", str(tmp_path)],
    )
    assert second.exit_code == EXIT_OK, second.output

    # done.json content unchanged (writer is idempotent when target exists).
    assert done_path.read_bytes() == first_payload

    state = read_state(tmp_path / SWARM_STATE_FILENAME)
    assert state is not None
    assert state.state == "terminal"
    assert state.job_id == "job-twice"


def test_kill_rejects_output_that_is_a_file(tmp_path: Path, monkeypatch) -> None:
    """``--output`` pointing at a regular file is a usage error."""
    _patch_tmux_killed(monkeypatch, killed=True)
    not_a_dir = tmp_path / "regular.txt"
    not_a_dir.write_text("x", encoding="utf-8")

    runner = CliRunner()
    result = runner.invoke(
        swarm_group,
        ["kill", "job-x", "--output", str(not_a_dir)],
    )
    # Click's path-type guard raises a usage error (exit 2) before kill_cmd
    # runs; either Click's own 2 or our EXIT_USAGE is acceptable.
    assert result.exit_code == 2, result.output


def test_kill_creates_output_dir_when_missing(tmp_path: Path, monkeypatch) -> None:
    """``--output`` path that does not yet exist is materialised."""
    _patch_tmux_killed(monkeypatch, killed=True)
    target = tmp_path / "nested" / "out"
    assert not target.exists()

    runner = CliRunner()
    result = runner.invoke(
        swarm_group,
        ["kill", "job-mkdir", "--output", str(target)],
    )
    assert result.exit_code == EXIT_OK, result.output
    assert (target / SWARM_STATE_FILENAME).is_file()
    assert (target / DONE_SENTINEL_FILENAME).is_file()


# ---------------------------------------------------------------------------
# Race-condition paths -- tmux state shifts between probes.
# ---------------------------------------------------------------------------


def test_kill_handles_tmux_unavailable_race(monkeypatch) -> None:
    """If ``tmux.kill`` reports tmux unavailable, EXIT_USAGE with its message."""

    def _raise_unavailable(_job_id: str) -> bool:
        raise swarm_tmux.TmuxUnavailableError("tmux vanished")

    monkeypatch.setattr(swarm_tmux, "kill", _raise_unavailable)

    runner = CliRunner()
    result = runner.invoke(swarm_group, ["kill", "job-x"])
    assert result.exit_code == EXIT_USAGE, result.output
    assert "tmux vanished" in result.stderr


# ---------------------------------------------------------------------------
# Atomic-write contract -- IMM-6.
# ---------------------------------------------------------------------------


def test_kill_done_sentinel_uses_os_replace(tmp_path: Path, monkeypatch) -> None:
    """The done.json writer must leave no .tmp residue after success."""
    _patch_tmux_killed(monkeypatch, killed=True)

    runner = CliRunner()
    result = runner.invoke(
        swarm_group,
        ["kill", "job-atomic", "--output", str(tmp_path)],
    )
    assert result.exit_code == EXIT_OK, result.output

    # No leftover tmp file from the atomic-replace sequence.
    leftovers = list(tmp_path.glob(f"{DONE_SENTINEL_FILENAME}.tmp*"))
    assert leftovers == [], f"unexpected tmp residue: {leftovers}"


# ---------------------------------------------------------------------------
# Live tmux gate -- exercises the real availability probe.
# ---------------------------------------------------------------------------


@requires_tmux
def test_kill_live_tmux_missing_session_is_graceful() -> None:
    """With tmux installed but no matching session, exit 0 gracefully.

    Does NOT monkeypatch ``is_tmux_available`` / ``kill`` -- the real probes
    run against the live tmux binary. The job_id is unique so no prior test
    run could have left a stray session behind.
    """
    import uuid

    job_id = f"kill-live-{uuid.uuid4().hex[:10]}"
    runner = CliRunner()
    result = runner.invoke(swarm_group, ["kill", job_id])
    assert result.exit_code == EXIT_OK, result.output
    assert "no live tmux session" in result.stderr


# ---------------------------------------------------------------------------
# Exact session name -- a job id that starts another job's id (issue 1765).
# ---------------------------------------------------------------------------


class _RunRecorder:
    """Stand-in for ``subprocess.run``: records each argv and returns exit 0."""

    def __init__(self) -> None:
        self.calls: list[list[str]] = []

    def __call__(self, argv, **_kwargs):
        self.calls.append(list(argv))
        return subprocess.CompletedProcess(argv, 0, stdout="", stderr="")


def _target_values(calls: list[list[str]]) -> list[str]:
    return [argv[argv.index("-t") + 1] for argv in calls if "-t" in argv]


def test_kill_and_lookup_pass_exact_session_name(monkeypatch) -> None:
    """Every ``-t`` value of lookup and kill is ``=swarm-<id>`` (exact match)."""
    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _name: "/usr/bin/tmux")
    recorder = _RunRecorder()
    monkeypatch.setattr(swarm_tmux.subprocess, "run", recorder)

    assert swarm_tmux.kill("job1") is True
    assert [argv[1] for argv in recorder.calls] == ["has-session", "kill-session"]
    assert _target_values(recorder.calls) == ["=swarm-job1", "=swarm-job1"]

    recorder.calls.clear()
    assert swarm_tmux.has_session("job1") is True
    assert _target_values(recorder.calls) == ["=swarm-job1"]


# ---------------------------------------------------------------------------
# Refused kill -- tmux answers non-zero to kill-session (issue 1765, part 06).
# ---------------------------------------------------------------------------


class _ScriptedRun:
    """Stand-in for ``subprocess.run``: exit codes per tmux subcommand, in order."""

    def __init__(self, codes: dict[str, list[int]]) -> None:
        self.codes = {name: list(values) for name, values in codes.items()}
        self.calls: list[list[str]] = []

    def __call__(self, argv, **_kwargs):
        self.calls.append(list(argv))
        return subprocess.CompletedProcess(
            argv, self.codes[argv[1]].pop(0), stdout="", stderr=""
        )


def _patch_tmux_run(monkeypatch, codes: dict[str, list[int]]) -> _ScriptedRun:
    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _name: "/usr/bin/tmux")
    scripted = _ScriptedRun(codes)
    monkeypatch.setattr(swarm_tmux.subprocess, "run", scripted)
    return scripted


def test_kill_refused_raises_when_session_still_lives(monkeypatch) -> None:
    """kill-session answers 1 and the session is still there: an error, not True."""
    scripted = _patch_tmux_run(
        monkeypatch, {"has-session": [0, 0], "kill-session": [1]}
    )
    with pytest.raises(swarm_tmux.TmuxKillFailedError) as excinfo:
        swarm_tmux.kill("job1")
    assert "exit code 1" in str(excinfo.value)
    assert [argv[1] for argv in scripted.calls] == [
        "has-session",
        "kill-session",
        "has-session",
    ]


def test_kill_cmd_refused_kill_exits_invalid_and_writes_nothing(
    monkeypatch, tmp_path: Path
) -> None:
    """A refused kill is not reported as terminated and records nothing."""
    _patch_tmux_run(monkeypatch, {"has-session": [0, 0], "kill-session": [1]})
    out = tmp_path / "out"
    result = CliRunner().invoke(swarm_group, ["kill", "job1", "--output", str(out)])
    assert result.exit_code == EXIT_INVALID, result.output
    assert "terminated" not in result.stderr
    assert "still running" in result.stderr
    assert not (out / DONE_SENTINEL_FILENAME).exists()
    assert not (out / SWARM_STATE_FILENAME).exists()


def test_kill_cmd_session_ended_by_itself_is_already_terminated(
    monkeypatch, tmp_path: Path
) -> None:
    """kill-session answers 1 because the session ended first: the no-op path."""
    _patch_tmux_run(monkeypatch, {"has-session": [0, 1], "kill-session": [1]})
    out = tmp_path / "out"
    result = CliRunner().invoke(swarm_group, ["kill", "job1", "--output", str(out)])
    assert result.exit_code == EXIT_OK, result.output
    assert "no live tmux session" in result.stderr
    assert "terminated tmux session" not in result.stderr
    assert (out / DONE_SENTINEL_FILENAME).is_file()


@requires_tmux
def test_kill_real_tmux_leaves_job_with_longer_id_alone(monkeypatch) -> None:
    """With only ``swarm-job10`` alive, ``job1`` finds and kills nothing.

    Runs against a private tmux server: ``TMUX`` removed, ``TMUX_TMPDIR``
    pointed at a short new folder (a socket path has a length limit, so not
    ``tmp_path``). The server and the folder are removed at the end.
    """
    socket_dir = tempfile.mkdtemp(prefix="swk-")
    monkeypatch.delenv("TMUX", raising=False)
    monkeypatch.setenv("TMUX_TMPDIR", socket_dir)
    try:
        swarm_tmux.launch_detached("job10", ["sleep", "60"])
        assert swarm_tmux.has_session("job1") is False
        assert swarm_tmux.kill("job1") is False
        assert swarm_tmux.list_swarm_sessions() == ["swarm-job10"]

        swarm_tmux.launch_detached("job1", ["sleep", "60"])
        assert swarm_tmux.kill("job1") is True
        assert swarm_tmux.list_swarm_sessions() == ["swarm-job10"]
    finally:
        subprocess.run(["tmux", "kill-server"], check=False, capture_output=True)
        shutil.rmtree(socket_dir, ignore_errors=True)
