"""Tests for pipeline/process.py -- ClaudeProcess output_format and command building."""

from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path
from unittest.mock import patch

import pytest

import superclaude.cli.pipeline
from superclaude.cli.pipeline.process import ClaudeProcess


class TestClaudeProcessCommand:
    def test_default_output_format_stream_json(self, tmp_path):
        p = ClaudeProcess(
            prompt="test",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        assert p.output_format == "stream-json"
        cmd = p.build_command()
        idx = cmd.index("--output-format")
        assert cmd[idx + 1] == "stream-json"

    def test_text_output_format(self, tmp_path):
        p = ClaudeProcess(
            prompt="test",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
            output_format="text",
        )
        cmd = p.build_command()
        idx = cmd.index("--output-format")
        assert cmd[idx + 1] == "text"

    def test_required_flags(self, tmp_path):
        p = ClaudeProcess(
            prompt="hello",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        cmd = p.build_command()
        assert "claude" in cmd
        assert "--print" in cmd
        assert "--verbose" in cmd
        assert "--no-session-persistence" in cmd
        assert "--tools" in cmd
        assert "default" in cmd
        assert "--dangerously-skip-permissions" in cmd
        # Prompt is delivered via stdin, never as a -p argv value.
        assert "-p" not in cmd
        assert "hello" not in cmd

    def test_with_model(self, tmp_path):
        p = ClaudeProcess(
            prompt="test",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
            model="opus",
        )
        cmd = p.build_command()
        assert "--model" in cmd
        idx = cmd.index("--model")
        assert cmd[idx + 1] == "opus"

    def test_without_model(self, tmp_path):
        p = ClaudeProcess(
            prompt="test",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        cmd = p.build_command()
        assert "--model" not in cmd

    def test_extra_args(self, tmp_path):
        p = ClaudeProcess(
            prompt="test",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
            extra_args=["--file", "/tmp/spec.md"],
        )
        cmd = p.build_command()
        assert "--file" in cmd
        assert "/tmp/spec.md" in cmd

    def test_max_turns_in_command(self, tmp_path):
        p = ClaudeProcess(
            prompt="test",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
            max_turns=100,
        )
        cmd = p.build_command()
        idx = cmd.index("--max-turns")
        assert cmd[idx + 1] == "100"

    def test_tools_default_in_command(self, tmp_path):
        p = ClaudeProcess(
            prompt="test",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        cmd = p.build_command()
        assert "--tools" in cmd
        assert cmd[cmd.index("--tools") + 1] == "default"


class TestClaudeProcessEnv:
    def test_removes_claudecode_env(self, tmp_path):
        p = ClaudeProcess(
            prompt="test",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        with patch.dict(
            "os.environ", {"CLAUDECODE": "1", "CLAUDE_CODE_ENTRYPOINT": "cli"}
        ):
            env = p.build_env()
            assert "CLAUDECODE" not in env
            assert "CLAUDE_CODE_ENTRYPOINT" not in env


class TestClaudeProcessStreamJsonCompat:
    """Verify stream-json output produces identical subprocess args to sprint."""

    def test_stream_json_matches_sprint_flags(self, tmp_path):
        p = ClaudeProcess(
            prompt="/sc:task-unified test prompt",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
            max_turns=50,
            output_format="stream-json",
            permission_flag="--dangerously-skip-permissions",
        )
        cmd = p.build_command()

        # These flags must all be present for sprint compatibility
        assert cmd[0] == "claude"
        assert "--print" in cmd
        assert "--verbose" in cmd
        assert "--dangerously-skip-permissions" in cmd
        assert "--no-session-persistence" in cmd
        assert "--tools" in cmd
        assert "default" in cmd
        assert "--output-format" in cmd
        idx = cmd.index("--output-format")
        assert cmd[idx + 1] == "stream-json"
        assert "--max-turns" in cmd
        idx2 = cmd.index("--max-turns")
        assert cmd[idx2 + 1] == "50"


class TestClaudeProcessStdinDelivery:
    """Prompt is delivered via stdin, not argv.

    Replaces the legacy ``-p <prompt>`` transport, which tripped the Linux
    MAX_ARG_STRLEN = 128 KB per-argv-entry ceiling. Stdin has no such limit.
    """

    def _patch_claude_binary(self, cmd_override: list[str]):
        """Patch build_command() to return a Python-based stand-in for `claude`."""
        return patch.object(ClaudeProcess, "build_command", return_value=cmd_override)

    def test_build_command_excludes_prompt(self, tmp_path):
        """-p and the prompt value must never appear in argv."""
        prompt = "Do the thing.\nWith a multi-line body."
        p = ClaudeProcess(
            prompt=prompt,
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        cmd = p.build_command()
        assert "-p" not in cmd
        assert prompt not in cmd
        # No element of cmd should equal the prompt (defensive — covers partial escape).
        assert not any(arg == prompt for arg in cmd)

    def test_start_writes_prompt_to_stdin(self, tmp_path):
        """Child process receives the prompt byte-for-byte on stdin."""
        prompt = "Hello from stdin!\nLine 2."
        stand_in = [
            sys.executable,
            "-c",
            "import sys; sys.stdout.write(sys.stdin.read())",
        ]
        p = ClaudeProcess(
            prompt=prompt,
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        with self._patch_claude_binary(stand_in):
            p.start()
            rc = p.wait()
        assert rc == 0
        assert (tmp_path / "out.txt").read_text(encoding="utf-8") == prompt

    def test_stdin_handles_large_payload(self, tmp_path):
        """A 200 KB prompt — historical crash size — is delivered without OSError."""
        payload = "x" * (200 * 1024)  # 200 KB, above old 128 KB execve ceiling
        stand_in = [
            sys.executable,
            "-c",
            "import sys; sys.stdout.write(sys.stdin.read())",
        ]
        p = ClaudeProcess(
            prompt=payload,
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        with self._patch_claude_binary(stand_in):
            p.start()
            rc = p.wait()
        assert rc == 0
        received = (tmp_path / "out.txt").read_text(encoding="utf-8")
        assert len(received) == len(payload)
        assert received == payload

    def test_broken_pipe_tolerated(self, tmp_path):
        """Child exits before reading stdin — parent must not raise."""
        # Child exits immediately with rc=0 and ignores stdin.
        stand_in = [sys.executable, "-c", "import sys; sys.exit(0)"]
        p = ClaudeProcess(
            prompt="a" * (1024 * 1024),  # 1 MB — forces the write to flush real bytes
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        with self._patch_claude_binary(stand_in):
            # Must not raise BrokenPipeError out of start().
            p.start()
            rc = p.wait()
        assert rc == 0


class TestClaudeProcessSpawn:
    def test_child_leads_its_own_process_group_without_preexec_fn(self, tmp_path):
        leader = [sys.executable, "-c", "import os; print(os.getpgrp() == os.getpid())"]
        proc = ClaudeProcess(
            prompt="",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        with (
            patch.object(ClaudeProcess, "build_command", return_value=leader),
            patch("subprocess.Popen", wraps=subprocess.Popen) as popen,
        ):
            proc.start()
            assert proc.wait() == 0
        assert (tmp_path / "out.txt").read_text().strip() == "True"
        assert "preexec_fn" not in popen.call_args.kwargs

    def test_handles_are_closed_when_the_spawn_raises(self, tmp_path):
        proc = ClaudeProcess(
            prompt="x",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "errors" / "err.txt",
        )
        missing = [str(tmp_path / "no-such-binary")]
        with patch.object(ClaudeProcess, "build_command", return_value=missing):
            with pytest.raises(FileNotFoundError):
                proc.start()
        assert proc._stdout_fh.closed
        assert proc._stderr_fh.closed


def test_launcher_import_loads_only_the_kept_modules():
    probe = (
        "import superclaude.cli.pipeline.process, sys; "
        "print(sorted(m for m in sys.modules if m.startswith('superclaude.cli.pipeline')))"
    )
    out = subprocess.run(
        [sys.executable, "-c", probe], capture_output=True, text=True, check=True
    ).stdout.strip()
    assert out == str(
        [
            "superclaude.cli.pipeline",
            "superclaude.cli.pipeline.frontmatter",
            "superclaude.cli.pipeline.process",
        ]
    )
    package = Path(superclaude.cli.pipeline.__file__).parent
    assert sorted(p.name for p in package.glob("*.py")) == [
        "__init__.py",
        "frontmatter.py",
        "gates.py",
        "models.py",
        "process.py",
        "validation_text.py",
    ]


def test_child_is_stopped_when_the_prompt_writer_cannot_start(tmp_path):
    sleeper = [sys.executable, "-c", "import time; time.sleep(30)"]
    proc = ClaudeProcess(
        prompt="x",
        output_file=tmp_path / "out.txt",
        error_file=tmp_path / "err.txt",
    )
    with (
        patch.object(ClaudeProcess, "build_command", return_value=sleeper),
        patch("threading.Thread.start", side_effect=RuntimeError("no threads")),
        pytest.raises(RuntimeError, match="no threads"),
    ):
        proc.start()
    assert proc._process.poll() is not None
    assert proc._stdout_fh.closed
    assert proc._stderr_fh.closed


@pytest.mark.skipif(not Path("/proc").is_dir(), reason="reads /proc")
def test_grandchildren_are_stopped_when_the_prompt_writer_cannot_start(tmp_path):
    out = tmp_path / "out.txt"
    spawner = [
        sys.executable,
        "-c",
        "import subprocess, sys, time; "
        "p = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(30)']); "
        "print(p.pid, flush=True); time.sleep(30)",
    ]
    proc = ClaudeProcess(prompt="x", output_file=out, error_file=tmp_path / "e.txt")

    def fail_once_the_grandchild_exists(_thread):
        deadline = time.monotonic() + 10
        while not out.read_text().endswith("\n") and time.monotonic() < deadline:
            time.sleep(0.05)
        raise RuntimeError("no threads")

    with (
        patch.object(ClaudeProcess, "build_command", return_value=spawner),
        patch("threading.Thread.start", fail_once_the_grandchild_exists),
        pytest.raises(RuntimeError, match="no threads"),
    ):
        proc.start()

    status = Path(f"/proc/{int(out.read_text())}/status")

    def running():
        try:
            return "State:\tZ" not in status.read_text()
        except OSError:
            return False

    deadline = time.monotonic() + 5
    while running() and time.monotonic() < deadline:
        time.sleep(0.05)
    assert not running()
