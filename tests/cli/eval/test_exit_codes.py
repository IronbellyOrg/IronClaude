"""TEST-008 — exit-code semantics for ``superclaude eval run``.

T04.19 / D-0079 — pins the four exit codes named in design-spec §4, the
single surface every operator, CI job, and downstream pipeline reads.
Codes 0 and 2 are tested with a real program run (the ``run_eval_cli``
fixture). Codes 1 and 3 are tested inside the test process with a
substitute executor, because no real executor exists yet.

The four exit codes (design-spec §4):

* ``0`` — clean: every expanded eval reached PASS / SKIPPED / XFAIL and
  no breach occurred.
* ``1`` — failing run: at least one eval ended FAIL / ERRORED / TIMEOUT
  / XPASS but the harness itself ran to completion.
* ``2`` — harness contract error: invalid flag, scratch-root violation,
  suite-not-found, disk-budget exceeded, Reporter contract violation,
  capability gate breach, etc. The harness rejected the run before /
  during dispatch.
* ``3`` — interrupted: SIGINT / SIGTERM landed mid-run and the
  cooperative cancellation path drained.

Sibling tests:

* :mod:`tests.cli.eval.test_reporter_contract` (T04.17) pins the same
  exit-code-2 contract at the *library* boundary
  (``REPORTER_CONTRACT_VIOLATION_EXIT_CODE`` constant + exception
  type). This module pins the same number through the process boundary
  so the constant cannot drift without breaking the operator-visible
  surface.

How each code is reached:

The exit-code-2 paths (``--timeout-mult <=0``, ``--max-disk-mb <0``)
are flag validation that runs before any evaluation starts, so a real
program run reaches them. The exit-code-0 path is a real program run of
the ``real`` suite with ``--no-pty``, which skips every evaluation. The
exit-code-1 and exit-code-3 paths need an evaluation that fails or is
interrupted, so they run ``eval run`` in the test process with a
substitute executor.
"""

from __future__ import annotations

import json
import runpy
import signal
import sys
import threading
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner

from superclaude.cli.eval import commands as commands_module
from superclaude.cli.eval.commands import (
    RUN_FAILURES_EXIT_CODE,
    RUN_INTERRUPTED_EXIT_CODE,
    eval_group,
)
from superclaude.cli.eval.models import EvalOutcome
from superclaude.cli.eval.runner import ObservedRun
from superclaude.cli.eval.signal_handler import EXIT_INTERRUPTED

# ---------------------------------------------------------------------------
# The shared fixture that starts the program
# ---------------------------------------------------------------------------


def test_run_eval_cli_skips_only_its_user_without_the_program(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    request: pytest.FixtureRequest,
) -> None:
    """Without the program, ``run_eval_cli`` skips the test that asks for it."""

    monkeypatch.setattr(sys, "executable", str(tmp_path / "bin" / "python"))
    monkeypatch.setattr("shutil.which", lambda *_args, **_kwargs: None)

    with pytest.raises(pytest.skip.Exception):
        request.getfixturevalue("run_eval_cli")


def test_modules_import_without_the_program(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Without the program, importing these test files skips nothing."""

    monkeypatch.setattr(sys, "executable", str(tmp_path / "bin" / "python"))
    monkeypatch.setattr("shutil.which", lambda *_args, **_kwargs: None)

    for name in ("test_exit_codes.py", "test_retention_policy.py"):
        try:
            runpy.run_path(str(Path(__file__).with_name(name)))
        except pytest.skip.Exception as exc:
            # A skip raised here would skip this test itself, so it is a failure.
            pytest.fail(f"importing {name} raised a skip: {exc}")


# ---------------------------------------------------------------------------
# Exit code 0 — clean run
# ---------------------------------------------------------------------------


def test_exit_code_0_clean_run(
    run_eval_cli: Callable[..., Any], allowlisted_output_dir: Path
) -> None:
    """``--suite real --no-pty`` skips every E1-E15 → clean exit 0.

    The DOC-OQ3 / D-0077 exclusion set tags every eval in ``real.yaml``
    ``no_pty: skip``. With ``--no-pty`` on the CLI the orchestrator
    short-circuits the whole suite into SKIPPED outcomes — no failures,
    no breaches, so design-spec §4 lands at exit ``0``.
    """

    output_dir = allowlisted_output_dir / "run"
    result = run_eval_cli(
        "--suite",
        "real",
        "--no-pty",
        "--output-dir",
        str(output_dir),
    )

    assert result.returncode == 0, (
        f"clean run must exit 0, got {result.returncode}\n"
        f"--- stdout ---\n{result.stdout}\n--- stderr ---\n{result.stderr}"
    )


# ---------------------------------------------------------------------------
# Exit code 1 — failing run
# ---------------------------------------------------------------------------


class _PassingExecutor:
    """Substitute executor: every step succeeds, so ``run_one`` reaches ``_run_one_spec``."""

    def spawn(self, ctx: Any) -> None:
        return None

    def inject(self, ctx: Any) -> None:
        return None

    def observe(self, ctx: Any) -> ObservedRun:
        return ObservedRun(exit_code=0, stdout="", stderr="", duration_sec=0.0)


class _SpawnRaisesExecutor(_PassingExecutor):
    def spawn(self, ctx: Any) -> None:
        raise RuntimeError("spawn died")


def _invoke_smoke(output_dir: Path, *extra_args: str) -> Any:
    """Run ``eval run --suite eval_smoke`` inside the test process."""

    return CliRunner().invoke(
        eval_group,
        [
            "run",
            "--suite",
            "eval_smoke",
            "--output-dir",
            str(output_dir),
            "--parallel",
            "1",
            *extra_args,
        ],
        catch_exceptions=False,
    )


@pytest.mark.parametrize(
    ("status", "executor_raises"),
    [
        pytest.param("FAIL", False, id="fail"),
        pytest.param("ERRORED", False, id="errored"),
        pytest.param("TIMEOUT", False, id="timeout"),
        pytest.param("XPASS", False, id="xpass"),
        pytest.param("ERRORED", True, id="executor-raises"),
    ],
)
def test_exit_code_1_failing_run(
    inject_executor: Callable[[Callable[[], Any]], None],
    allowlisted_output_dir: Path,
    monkeypatch: pytest.MonkeyPatch,
    status: str,
    executor_raises: bool,
) -> None:
    """A run whose rows end FAIL, ERRORED, TIMEOUT or XPASS exits 1.

    Four cases hand ``eval run`` rows of one status through a replaced
    ``_run_one_spec``; the fifth lets a raising executor go through the real
    classification, which makes ERRORED rows.
    """

    if executor_raises:
        inject_executor(_SpawnRaisesExecutor)
    else:
        inject_executor(_PassingExecutor)

        def outcome_with_status(spec: Any, **_kwargs: Any) -> EvalOutcome:
            return EvalOutcome(
                eval_id=spec.id, title=spec.title, status=status, duration_sec=0.0
            )

        monkeypatch.setattr(commands_module, "_run_one_spec", outcome_with_status)

    result = _invoke_smoke(allowlisted_output_dir / "run", "--json")

    assert result.exit_code == RUN_FAILURES_EXIT_CODE == 1, (
        f"failing run must exit 1, got {result.exit_code}\n"
        f"--- stdout ---\n{result.stdout}\n--- stderr ---\n{result.stderr}"
    )
    rows = json.loads(result.stdout)["evals"]
    assert rows, "the summary holds no row"
    assert [row["status"] for row in rows] == [status] * len(rows)


# ---------------------------------------------------------------------------
# Exit code 2 — harness contract error
# ---------------------------------------------------------------------------


def test_exit_code_2_harness_error(
    run_eval_cli: Callable[..., Any], tmp_path: Path
) -> None:
    """Invalid flags trigger ``HARD_FAIL_EXIT_CODE`` (= 2).

    Pins the contract through two independent harness-error gates so
    the exit-code-2 surface is verified from more than one entry
    point:

    1. ``--timeout-mult 0`` — flag validation at
       ``commands.py:1398`` raises ``HARD_FAIL_EXIT_CODE``.
    2. ``--max-disk-mb -1`` — flag validation at
       ``commands.py:1405`` raises ``HARD_FAIL_EXIT_CODE``.

    Both gates run before any evaluation starts.

    The test also asserts the harness's exit-code-2 constant equals
    ``2`` at the library boundary; together with the process-level
    assertion that guards against the constant drifting away from the
    contract that operators and CI consume.
    """

    from superclaude.cli.eval.commands import HARD_FAIL_EXIT_CODE

    # Library-boundary constant pin — guards against the constant
    # drifting silently away from design-spec §4.
    assert HARD_FAIL_EXIT_CODE == 2, (
        f"HARD_FAIL_EXIT_CODE must equal 2 per design-spec §4, "
        f"got {HARD_FAIL_EXIT_CODE}"
    )

    output_dir = tmp_path / "run"

    # Gate 1 — --timeout-mult must be > 0.
    timeout_result = run_eval_cli(
        "--suite",
        "real",
        "--no-pty",
        "--timeout-mult",
        "0",
        "--output-dir",
        str(output_dir / "tm"),
    )
    assert timeout_result.returncode == 2, (
        "invalid --timeout-mult must exit 2 (HARD_FAIL_EXIT_CODE); "
        f"got {timeout_result.returncode}\n"
        f"--- stdout ---\n{timeout_result.stdout}\n"
        f"--- stderr ---\n{timeout_result.stderr}"
    )
    assert "--timeout-mult" in timeout_result.stderr, (
        "stderr must surface the validated flag name "
        f"(--timeout-mult); got:\n{timeout_result.stderr}"
    )

    # Gate 2 — --max-disk-mb must be >= 0.
    disk_result = run_eval_cli(
        "--suite",
        "real",
        "--no-pty",
        "--max-disk-mb",
        "-1",
        "--output-dir",
        str(output_dir / "mdmb"),
    )
    assert disk_result.returncode == 2, (
        "invalid --max-disk-mb must exit 2 (HARD_FAIL_EXIT_CODE); "
        f"got {disk_result.returncode}\n"
        f"--- stdout ---\n{disk_result.stdout}\n"
        f"--- stderr ---\n{disk_result.stderr}"
    )
    assert "--max-disk-mb" in disk_result.stderr, (
        "stderr must surface the validated flag name "
        f"(--max-disk-mb); got:\n{disk_result.stderr}"
    )


# ---------------------------------------------------------------------------
# Exit code 3 — interrupted run
# ---------------------------------------------------------------------------


_HARNESS_HANDLER_MODULE = "superclaude.cli.eval.signal_handler"


class _InterruptState:
    """What the interrupting executor did, for the test to read."""

    def __init__(self) -> None:
        self.steps: list[str] = []
        self.tokens: list[Any] = []
        self.cancelled_in_time: bool | None = None


class _InterruptingExecutor(_PassingExecutor):
    """Substitute executor that interrupts the run it is part of.

    It sends SIGINT to the main thread, and only while the handler that
    ``eval run`` installed is the active one. With any other handler it sends
    nothing, so it can never deliver a signal that Python's default handler
    would turn into ``KeyboardInterrupt`` in the test runner.
    """

    def __init__(self, state: _InterruptState) -> None:
        self._state = state

    def observe(self, ctx: Any) -> ObservedRun:
        state = self._state
        handler = signal.getsignal(signal.SIGINT)
        if getattr(handler, "__module__", None) != _HARNESS_HANDLER_MODULE:
            state.steps.append("refused")
            return super().observe(ctx)
        if "sent" not in state.steps:
            signal.pthread_kill(threading.main_thread().ident, signal.SIGINT)
            state.steps.append("sent")
            # Wait, with a limit, until the harness handler has taken the
            # signal; only then may the run end and the installer put the
            # earlier handler back.
            state.cancelled_in_time = state.tokens[-1].wait(10.0)
        return super().observe(ctx)


def test_exit_code_3_interrupted_run(
    inject_executor: Callable[[Callable[[], Any]], None],
    allowlisted_output_dir: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A real SIGINT during the run ends it with ``RUN_INTERRUPTED_EXIT_CODE`` (= 3).

    The run happens inside the test process. A substitute executor sends the
    signal to the main thread while ``eval run`` waits for it, the handler
    that ``eval run`` installed cancels the run, and the command exits 3.
    The signal-handler contract itself is pinned by
    :mod:`tests.cli.eval.test_signal_handling`.
    """

    if threading.current_thread() is not threading.main_thread():
        pytest.fail(
            "this test must run on the main thread: eval run installs its "
            "signal handler only there, so elsewhere the test proves nothing"
        )

    state = _InterruptState()
    real_token_class = commands_module.CancellationToken

    def make_token() -> Any:
        token = real_token_class()
        state.tokens.append(token)
        return token

    monkeypatch.setattr(commands_module, "CancellationToken", make_token)
    inject_executor(lambda: _InterruptingExecutor(state))

    # While the test runs, the handler eval run restores on leaving is this
    # harmless one, never Python's default, so a late signal cannot stop the
    # test run.
    stray_signals: list[int] = []

    def harmless_handler(signum: int, _frame: Any) -> None:
        stray_signals.append(signum)

    handler_before = signal.signal(signal.SIGINT, harmless_handler)
    try:
        try:
            result = _invoke_smoke(allowlisted_output_dir / "run", "--json")
        except KeyboardInterrupt:
            pytest.fail("a KeyboardInterrupt left eval run instead of exit code 3")
    finally:
        signal.signal(signal.SIGINT, handler_before)

    assert "sent" in state.steps and "refused" not in state.steps, state.steps
    assert state.cancelled_in_time is True, (
        "the run's cancellation token was not cancelled within 10 seconds"
    )
    assert result.exit_code == RUN_INTERRUPTED_EXIT_CODE == EXIT_INTERRUPTED == 3, (
        f"an interrupted run must exit 3, got {result.exit_code}\n"
        f"--- stdout ---\n{result.stdout}\n--- stderr ---\n{result.stderr}"
    )
    assert stray_signals == [], "the harness handler did not take the signal"
    assert signal.getsignal(signal.SIGINT) is handler_before


def test_interrupt_executor_sends_nothing_without_the_harness_handler() -> None:
    """Outside ``eval run`` the interrupting executor refuses to send a signal."""

    state = _InterruptState()
    stray_signals: list[int] = []

    def harmless_handler(signum: int, _frame: Any) -> None:
        stray_signals.append(signum)

    handler_before = signal.signal(signal.SIGINT, harmless_handler)
    try:
        _InterruptingExecutor(state).observe(None)
    finally:
        signal.signal(signal.SIGINT, handler_before)

    assert state.steps == ["refused"]
    assert stray_signals == []


# --- T9 / CC2: No magic exit codes outside exit_codes.py -------------------


def test_no_magic_exit_code_literals_in_eval_module() -> None:
    """CC2 — exit_codes.py is the sole declaration site for exit-code integer
    values. All consumers re-export via descriptive local names. Per OQ-2
    4-canonical-value contract.
    """

    import re as _re

    eval_dir = (
        Path(__file__).resolve().parents[3] / "src" / "superclaude" / "cli" / "eval"
    )
    assert eval_dir.is_dir(), f"eval module dir not found: {eval_dir}"

    sysexit_pattern = _re.compile(
        r"sys\.exit\([0-9]+\)|click\.exceptions\.Exit\([0-9]+\)"
    )
    decl_pattern = _re.compile(
        r"^\s*[A-Z_]+_EXIT_CODE\s*:?\s*int\s*=\s*[0-9]+\s*$",
        _re.MULTILINE,
    )
    canonical_pattern = _re.compile(
        r"^[A-Z_]+\s*:\s*int\s*=\s*[0-9]+(\s*#.*)?\s*$",
        _re.MULTILINE,
    )

    sysexit_hits: list[tuple[Path, str]] = []
    declaration_hits: list[Path] = []
    for path in eval_dir.rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        for m in sysexit_pattern.finditer(text):
            sysexit_hits.append((path, m.group(0)))
        if decl_pattern.search(text):
            declaration_hits.append(path)

    # (1) No literal sys.exit(N) / click.exceptions.Exit(N) anywhere.
    assert sysexit_hits == [], (
        "sys.exit(<literal>) / click.exceptions.Exit(<literal>) calls found "
        f"in eval module: {sysexit_hits}"
    )

    # (2) No *_EXIT_CODE: int = <literal-int> declarations outside exit_codes.py.
    assert all(p.name == "exit_codes.py" for p in declaration_hits), (
        f"*_EXIT_CODE literal declarations found outside exit_codes.py: "
        f"{[str(p) for p in declaration_hits if p.name != 'exit_codes.py']}"
    )

    # (3) exit_codes.py contains exactly 4 canonical-value declarations.
    canonical_lines = [
        line
        for line in (eval_dir / "exit_codes.py")
        .read_text(encoding="utf-8")
        .splitlines()
        if canonical_pattern.match(line)
    ]
    assert len(canonical_lines) == 4, (
        f"exit_codes.py must declare exactly 4 canonical values (SUCCESS, "
        f"FAILURES, USAGE_ERROR, INTERRUPTED); found {len(canonical_lines)}: "
        f"{canonical_lines}"
    )
