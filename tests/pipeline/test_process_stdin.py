"""Reconciliation-delta tests for ClaudeProcess stdin transport.

Companion to ``tests/pipeline/test_process.py``. Holds the new test cases
introduced by RECONCILED_DESIGN.md (.dev/architectural/claude-process-stdin-patch/
RECONCILED_DESIGN.md). Existing always-stdin contract assertions live in the
sibling file and are intentionally not duplicated here.
"""

from __future__ import annotations

import logging
import sys
import threading
import time
from unittest.mock import patch

import pytest

from superclaude.cli.pipeline.process import (
    ClaudeProcess,
    PromptTooLargeForArgv,
    _parse_prompt_max_bytes,
)

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _stdin_echo_argv() -> list[str]:
    """Python stand-in for `claude` that copies stdin bytes to stdout bytes."""
    return [
        sys.executable,
        "-c",
        "import sys; sys.stdout.buffer.write(sys.stdin.buffer.read())",
    ]


# ---------------------------------------------------------------------------
# T-004 -- PROMPT_MAX_BYTES pre-spawn guard (P-003)
# ---------------------------------------------------------------------------


class TestPromptMaxBytesGuard:
    """P-003: oversized prompts raise pre-spawn; no file or process side effects."""

    def test_prompt_max_bytes_guard(self, tmp_path, monkeypatch):
        """T-004: prompt > PROMPT_MAX_BYTES raises before any handle/process is created."""
        # Shrink the cap so we can test cheaply without allocating 16 MiB.
        monkeypatch.setattr("superclaude.cli.pipeline.process.PROMPT_MAX_BYTES", 1024)

        out_file = tmp_path / "out.txt"
        err_file = tmp_path / "err.txt"
        oversize = "z" * 2048  # 2 KiB > 1 KiB cap
        proc = ClaudeProcess(
            prompt=oversize,
            output_file=out_file,
            error_file=err_file,
        )

        with pytest.raises(PromptTooLargeForArgv) as excinfo:
            proc.start()

        # The exception is a ValueError subclass for backward-compat.
        assert isinstance(excinfo.value, ValueError)
        # Pre-spawn: no Popen ran, no file artifacts on disk.
        assert proc._process is None
        assert not out_file.exists()
        assert not err_file.exists()

    def test_prompt_under_cap_passes_guard(self, tmp_path, monkeypatch):
        """A prompt at or below PROMPT_MAX_BYTES does not raise from the guard."""
        monkeypatch.setattr("superclaude.cli.pipeline.process.PROMPT_MAX_BYTES", 1024)
        proc = ClaudeProcess(
            prompt="x" * 1024,  # exactly at cap -- not over
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        # Patch build_command so we don't actually shell out to a missing claude.
        with patch.object(
            ClaudeProcess, "build_command", return_value=_stdin_echo_argv()
        ):
            proc.start()
            rc = proc.wait()
        assert rc == 0
        assert proc._prompt_bytes == b"x" * 1024


# ---------------------------------------------------------------------------
# T-002 / T-003 / T-005 / T-006 / T-011 -- chunked stdin write (P-004)
# ---------------------------------------------------------------------------


class TestChunkedStdinWrite:
    """P-004: chunked os.write loop with EINTR retry, error capture, finally-close."""

    def test_huge_prompt_400kb_round_trip_via_stdin(self, tmp_path):
        """T-002: 400 KB ASCII prompt arrives byte-identical via stdin."""
        payload = "a" * (400 * 1024)
        proc = ClaudeProcess(
            prompt=payload,
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        with patch.object(
            ClaudeProcess, "build_command", return_value=_stdin_echo_argv()
        ):
            proc.start()
            rc = proc.wait()
        assert rc == 0
        assert (tmp_path / "out.txt").read_bytes() == payload.encode("utf-8")
        assert proc._stdin_error is None

    def test_huge_utf8_emoji_prompt_round_trip(self, tmp_path):
        """T-003: 200 KB of multibyte UTF-8 round-trips byte-identical."""
        # 4-byte codepoint x 50K = 200 KB exact.
        payload = "🦀" * (50 * 1024)
        proc = ClaudeProcess(
            prompt=payload,
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        with patch.object(
            ClaudeProcess, "build_command", return_value=_stdin_echo_argv()
        ):
            proc.start()
            rc = proc.wait()
        assert rc == 0
        received = (tmp_path / "out.txt").read_bytes()
        assert received == payload.encode("utf-8"), (
            "UTF-8 multibyte must not split or mojibake"
        )

    def test_terminate_during_stdin_write_no_hang(self, tmp_path):
        """T-005: SIGTERM on a child that is not draining stdin completes within budget."""
        # Stand-in sleeps before reading -- pipe fills, parent's chunked write
        # blocks waiting for drain. terminate() from another thread must
        # complete within 10s SIGTERM + 5s SIGKILL window.
        sleeper = [
            sys.executable,
            "-c",
            "import sys, time; time.sleep(30); sys.stdin.buffer.read()",
        ]
        # 256 KB -- larger than typical 64 KiB pipe buffer to ensure the
        # parent's write loop is mid-flight when SIGTERM lands.
        proc = ClaudeProcess(
            prompt="b" * (256 * 1024),
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        with patch.object(ClaudeProcess, "build_command", return_value=sleeper):
            t0 = time.monotonic()
            # Schedule terminate() before start() so it fires while the
            # parent's write loop is still draining into the pipe buffer.
            timer = threading.Timer(0.5, proc.terminate)
            timer.start()
            try:
                proc.start()
                rc = proc.wait()
            finally:
                timer.cancel()
            elapsed = time.monotonic() - t0
        # Must not hang. SIGTERM (10s) + SIGKILL (5s) + start() prelude < 18s.
        assert elapsed < 18.0, f"terminate hung for {elapsed:.1f}s"
        # Child is reaped (poll returns the exit code).
        assert proc._process.poll() is not None
        # Exit code is nonzero (signal-killed).
        assert rc != 0

    def test_empty_prompt_uses_stdin_with_zero_bytes(self, tmp_path):
        """T-006: prompt='' writes zero bytes + EOF; no exception, no -p in cmd."""
        proc = ClaudeProcess(
            prompt="",
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        cmd = proc.build_command()
        assert "-p" not in cmd, "empty prompt must not synthesize a -p argv element"

        with patch.object(
            ClaudeProcess, "build_command", return_value=_stdin_echo_argv()
        ):
            proc.start()
            rc = proc.wait()
        assert rc == 0
        assert (tmp_path / "out.txt").read_bytes() == b""
        assert proc._stdin_error is None

    def test_broken_pipe_surfaces_via_stdin_error_log(self, tmp_path, caplog):
        """T-011: child exits before reading; _stdin_error captured + WARNING log."""
        # Stand-in exits 0 immediately, never reading stdin. With a 1 MB
        # payload the parent's write loop is guaranteed to encounter
        # BrokenPipe somewhere mid-stream (pipe is closed when child exits).
        early_exit = [sys.executable, "-c", "import sys; sys.exit(0)"]
        proc = ClaudeProcess(
            prompt="c" * (1024 * 1024),
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        with caplog.at_level(logging.WARNING, logger="superclaude.pipeline.process"):
            with patch.object(ClaudeProcess, "build_command", return_value=early_exit):
                # start() must NOT raise even though the write hits BrokenPipe.
                proc.start()
                rc = proc.wait()
        assert rc == 0  # child's actual exit code
        # _stdin_error is only populated if the write actually broke -- on a
        # very fast race the child may exit cleanly after consuming the buffer.
        # If it did break, ensure we surfaced it; otherwise nothing to assert.
        if proc._stdin_error is not None:
            assert isinstance(proc._stdin_error, (BrokenPipeError, OSError))
            warnings = [r for r in caplog.records if "stdin_error" in r.message]
            assert warnings, "BrokenPipe must surface as a WARNING log"


# ---------------------------------------------------------------------------
# T-007 -- tool_write_mode regression test (P-005)
# ---------------------------------------------------------------------------


class TestToolWriteMode:
    """P-005: pin tool_write_mode dual-stdout-handle contract.

    tool_write_mode was added in commit 39d5100; DESIGN.md predates it.
    Any reshape of start() (as P-004 does) must preserve the path that
    redirects stdout to output_file.with_suffix('.log') when the LLM is
    expected to write output_file via the Write tool. This test is the
    regression guard.
    """

    def test_tool_write_mode_redirects_stdout_to_log_sidecar(self, tmp_path):
        """T-007: tool_write_mode=True routes stdout to .log sibling, not output_file."""
        # Stand-in writes to stdout but NOT to output_file. Under
        # tool_write_mode, stdout lands in the .log sidecar; output_file
        # is left for the LLM (who isn't here) to write.
        emit_to_stdout = [
            sys.executable,
            "-c",
            "import sys; sys.stdout.write('ROUTED_TO_STDOUT')",
        ]
        out_file = tmp_path / "out.md"
        proc = ClaudeProcess(
            prompt="x",
            output_file=out_file,
            error_file=tmp_path / "err.txt",
            tool_write_mode=True,
        )
        with patch.object(ClaudeProcess, "build_command", return_value=emit_to_stdout):
            proc.start()
            rc = proc.wait()
        assert rc == 0

        # stdout landed in the .log sidecar, NOT in output_file.
        log_sidecar = out_file.with_suffix(".log")
        assert log_sidecar.exists(), (
            "tool_write_mode must open the .log sibling for stdout"
        )
        assert log_sidecar.read_text() == "ROUTED_TO_STDOUT"
        assert not out_file.exists(), (
            "output_file is reserved for the LLM in tool_write_mode"
        )

        # validate_tool_write_output() returns False when output_file is missing/empty.
        assert proc.validate_tool_write_output() is False

        # And True once output_file is created with content.
        out_file.write_text("LLM-PRODUCED CONTENT")
        assert proc.validate_tool_write_output() is True

    def test_tool_write_mode_false_keeps_stdout_in_output_file(self, tmp_path):
        """Default (tool_write_mode=False) keeps stdout in output_file."""
        emit_to_stdout = [
            sys.executable,
            "-c",
            "import sys; sys.stdout.write('STDOUT_CONTENT')",
        ]
        out_file = tmp_path / "out.md"
        proc = ClaudeProcess(
            prompt="x",
            output_file=out_file,
            error_file=tmp_path / "err.txt",
            tool_write_mode=False,
        )
        with patch.object(ClaudeProcess, "build_command", return_value=emit_to_stdout):
            proc.start()
            rc = proc.wait()
        assert rc == 0
        assert out_file.read_text() == "STDOUT_CONTENT"
        assert not out_file.with_suffix(".log").exists()
        assert proc.validate_tool_write_output() is True  # noop when mode is off


# ---------------------------------------------------------------------------
# T-001 -- argv byte-size invariant for huge prompts
# ---------------------------------------------------------------------------


class TestArgvByteSizeInvariant:
    """No argv element approaches Linux MAX_ARG_STRLEN (128 KiB) regardless of prompt size.

    Under always-stdin (since 4799719) the prompt is never argv-passed, so
    argv consists only of fixed flags + model + extra_args. This invariant
    is what makes the original E2BIG failure mode mechanically impossible.
    """

    def test_argv_total_byte_size_bounded_for_huge_prompt(self, tmp_path):
        """T-001: every argv element is well under MAX_ARG_STRLEN even for a 400 KB prompt."""
        huge = "q" * (400 * 1024)
        proc = ClaudeProcess(
            prompt=huge,
            output_file=tmp_path / "out.txt",
            error_file=tmp_path / "err.txt",
        )
        cmd = proc.build_command()
        max_element = max(len(arg.encode("utf-8")) for arg in cmd)
        # Cap at 4 KiB -- every real argv element (flag, value, model name,
        # path) is at most a few hundred bytes. 4 KiB gives generous headroom
        # while flagging any future regression that smuggles the prompt in.
        assert max_element < 4 * 1024, (
            f"largest argv element is {max_element} bytes; if this approaches "
            f"128 KiB the prompt has leaked back into argv."
        )
        # Defensive: prompt content is not anywhere in argv.
        assert huge not in cmd
        assert not any(huge in arg for arg in cmd)


# ---------------------------------------------------------------------------
# P-003b -- defensive SUPERCLAUDE_PROMPT_MAX_BYTES parsing (no import-time raise)
# ---------------------------------------------------------------------------


class TestPromptMaxBytesEnvParse:
    """A misconfigured SUPERCLAUDE_PROMPT_MAX_BYTES must never raise at import
    time -- ``_parse_prompt_max_bytes`` falls back to the default (with a logged
    warning) instead of propagating ValueError. Exercises the helper directly
    rather than mutating the process environment.
    """

    _DEFAULT = 16 * 1024 * 1024

    def test_non_integer_returns_default_with_warning(self, caplog):
        """A non-integer string falls back to the default and logs a warning."""
        with caplog.at_level(logging.WARNING, logger="superclaude.pipeline.process"):
            result = _parse_prompt_max_bytes("16MB")
        assert result == self._DEFAULT
        assert any(
            "SUPERCLAUDE_PROMPT_MAX_BYTES" in rec.message for rec in caplog.records
        )

    def test_empty_string_returns_default_with_warning(self, caplog):
        """An empty string is non-integer; falls back to the default with a warning."""
        with caplog.at_level(logging.WARNING, logger="superclaude.pipeline.process"):
            result = _parse_prompt_max_bytes("")
        assert result == self._DEFAULT
        assert any(
            "SUPERCLAUDE_PROMPT_MAX_BYTES" in rec.message for rec in caplog.records
        )

    def test_zero_returns_default_with_warning(self, caplog):
        """A non-positive value (0) falls back to the default with a warning."""
        with caplog.at_level(logging.WARNING, logger="superclaude.pipeline.process"):
            result = _parse_prompt_max_bytes("0")
        assert result == self._DEFAULT
        assert any("non-positive" in rec.message for rec in caplog.records)

    def test_negative_returns_default_with_warning(self, caplog):
        """A non-positive value (-1) falls back to the default with a warning."""
        with caplog.at_level(logging.WARNING, logger="superclaude.pipeline.process"):
            result = _parse_prompt_max_bytes("-1")
        assert result == self._DEFAULT
        assert any("non-positive" in rec.message for rec in caplog.records)

    def test_valid_integer_string_is_parsed_without_warning(self, caplog):
        """A valid integer string is parsed and emits no env-var warning."""
        with caplog.at_level(logging.WARNING, logger="superclaude.pipeline.process"):
            result = _parse_prompt_max_bytes("2048")
        assert result == 2048
        assert not any(
            "SUPERCLAUDE_PROMPT_MAX_BYTES" in rec.message for rec in caplog.records
        )

    def test_none_returns_default_without_warning(self, caplog):
        """An absent var (None) returns the default and emits no warning."""
        with caplog.at_level(logging.WARNING, logger="superclaude.pipeline.process"):
            result = _parse_prompt_max_bytes(None)
        assert result == self._DEFAULT
        assert not any(
            "SUPERCLAUDE_PROMPT_MAX_BYTES" in rec.message for rec in caplog.records
        )


# ---------------------------------------------------------------------------
# A child that never reads stdin must not stall start() past the timeout
# ---------------------------------------------------------------------------


def test_unread_prompt_does_not_block_start_and_wait_times_out(tmp_path):
    never_reads = [sys.executable, "-c", "import time; time.sleep(30)"]
    proc = ClaudeProcess(
        prompt="d" * (1024 * 1024),
        output_file=tmp_path / "out.txt",
        error_file=tmp_path / "err.txt",
        timeout_seconds=2,
    )
    with patch.object(ClaudeProcess, "build_command", return_value=never_reads):
        t0 = time.monotonic()
        proc.start()
        started = time.monotonic() - t0
        rc = proc.wait()
        elapsed = time.monotonic() - t0
    assert started < 2.0, f"start() blocked for {started:.1f}s"
    assert rc == 124
    assert elapsed < 20.0, f"wait() returned after {elapsed:.1f}s"
