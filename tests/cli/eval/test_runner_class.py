"""Tests for the COMP-004 ``EvalRunner`` class (T03.05 / D-0049).

Pins the four acceptance bullets from the phase file:

* Class ``EvalRunner`` exposes ``run(spec) -> EvalOutcome``.
* Per-eval JSONL log is written under ``home_path/.eval-logs/`` and
  contains at least the four required events
  (``setup_started``, ``spawn_started``, ``assertion_started``,
  ``teardown_started``).
* Per-eval timeout is honoured: tasks exceeding
  ``EvalSpec.timeout_sec`` return outcome with status ``TIMEOUT``.
* JSONL format is deterministic and JSON-parseable.

The lifecycle skeleton itself is exercised by ``test_eval_lifecycle.py``;
this file focuses on the COMP-004 layering on top.
"""

from __future__ import annotations

import json
import sys
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

import pytest

from superclaude.cli.eval.config import EvalConfig
from superclaude.cli.eval.isolation import HomeIsolation
from superclaude.cli.eval.models import (
    EvalContext,
    EvalSpec,
    ExpectResult,
)
from superclaude.cli.eval.runner import (
    EvalRunner,
    ExecutorContext,
    LifecycleExecutor,
    ObservedRun,
    run_eval,
)
from superclaude.cli.eval.signal_handler import CancellationToken

# ---------------------------------------------------------------------------
# FakeHome — same duck-typed surface used by test_eval_lifecycle.py
# ---------------------------------------------------------------------------


class FakeHome:
    """Mutable HomeIsolation stand-in for runner-class tests."""

    def __init__(
        self,
        *,
        eval_id: str,
        home_root: Path,
        session_id: str = "sess-001",
    ) -> None:
        self.eval_id = eval_id
        self.home_root = home_root
        self.session_id = session_id
        self.call_log: list[str] = []
        self._home_path: Path | None = None
        self.setup_impl: Callable[..., Path] = self._default_setup
        self.teardown_impl: Callable[[bool], None] = self._default_teardown
        self.last_teardown_keep: bool | None = None

    def _default_setup(self, *, config: EvalConfig) -> Path:
        self.home_root.mkdir(parents=True, exist_ok=True)
        home = self.home_root / f"{self.eval_id}-fake"
        home.mkdir(parents=True, exist_ok=True)
        self._home_path = home
        return home

    def _default_teardown(self, keep: bool) -> None:
        return None

    def setup(self, *, config: EvalConfig) -> Path:
        self.call_log.append("setup")
        return self.setup_impl(config=config)

    def teardown(self, keep: bool) -> None:
        self.call_log.append(f"teardown(keep={keep})")
        self.last_teardown_keep = keep
        return self.teardown_impl(keep)

    def env(self) -> dict[str, str]:
        return {
            "HOME": str(self.home_path),
            "CLAUDE_SESSION_ID": self.session_id,
        }

    @property
    def home_path(self) -> Path:
        if self._home_path is None:
            raise RuntimeError(
                "FakeHome.setup() must be called before accessing home_path"
            )
        return self._home_path

    @property
    def is_set_up(self) -> bool:
        return self._home_path is not None


# ---------------------------------------------------------------------------
# Stub LifecycleExecutor
# ---------------------------------------------------------------------------


@dataclass
class RecordingExecutor:
    call_log: list[str] = field(default_factory=list)
    observed: ObservedRun = field(
        default_factory=lambda: ObservedRun(
            exit_code=0,
            stdout="stdout-bytes",
            stderr="",
            duration_sec=0.5,
        )
    )
    observe_blocker: threading.Event | None = None
    observe_started_evt: threading.Event | None = None

    def spawn(self, ctx: ExecutorContext) -> None:
        self.call_log.append("spawn")

    def inject(self, ctx: ExecutorContext) -> None:
        self.call_log.append("inject")

    def observe(self, ctx: ExecutorContext) -> ObservedRun:
        self.call_log.append("observe")
        if self.observe_started_evt is not None:
            self.observe_started_evt.set()
        if self.observe_blocker is not None:
            # Block forever to simulate a hung subprocess. The runner's
            # per-eval timeout will fire; the thread is daemon so the
            # test process exits cleanly even though this event is never
            # set.
            self.observe_blocker.wait()
        return self.observed


_PROTOCOL_CHECK: LifecycleExecutor = RecordingExecutor()


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def scratch_root(tmp_path: Path) -> Path:
    root = tmp_path / "scratch"
    root.mkdir()
    return root


@pytest.fixture
def eval_config(scratch_root: Path) -> EvalConfig:
    return EvalConfig(allowed_scratch_roots=(scratch_root,))


@pytest.fixture
def home(scratch_root: Path) -> FakeHome:
    return FakeHome(eval_id="ExampleEval1", home_root=scratch_root)


@pytest.fixture
def eval_spec() -> EvalSpec:
    return EvalSpec(id="ExampleEval1", title="example")


@pytest.fixture
def run_paths(tmp_path: Path) -> dict[str, Path]:
    run_dir = tmp_path / "run"
    run_dir.mkdir()
    artifacts_dir = run_dir / "artifacts"
    artifacts_dir.mkdir()
    return {
        "run_dir": run_dir,
        "artifacts_dir": artifacts_dir,
        "stdout_path": artifacts_dir / "stdout.log",
        "stderr_path": artifacts_dir / "stderr.log",
        "transcript_path": artifacts_dir / "pty.transcript",
    }


def make_runner(
    *,
    home: FakeHome,
    eval_config: EvalConfig,
    executor: LifecycleExecutor,
    run_paths: dict[str, Path],
    expects: tuple = (),
    deploy_hooks: Callable[[Path], None] | None = None,
    default_timeout_sec: float | None = None,
    keep_home_on_pass: bool = False,
    log_path: Path | None = None,
    cancellation_token: CancellationToken | None = None,
) -> EvalRunner:
    # ``log_path`` is passed only when a test sets it, so every other test
    # builds the runner exactly as before the argument existed.
    extra: dict[str, Path] = {} if log_path is None else {"log_path": log_path}
    return EvalRunner(
        home=home,  # type: ignore[arg-type]
        config=eval_config,
        executor=executor,
        run_dir=run_paths["run_dir"],
        artifacts_dir=run_paths["artifacts_dir"],
        stdout_path=run_paths["stdout_path"],
        stderr_path=run_paths["stderr_path"],
        transcript_path=run_paths["transcript_path"],
        expect_callables=expects,
        deploy_hooks=deploy_hooks if deploy_hooks is not None else (lambda _p: None),
        keep_home_on_pass=keep_home_on_pass,
        default_timeout_sec=default_timeout_sec,
        cancellation_token=cancellation_token,
        **extra,
    )


def passing_expect(name: str = "ok"):
    def _expect(ctx: EvalContext) -> ExpectResult:
        return ExpectResult(name=name, passed=True)

    _expect.__name__ = name
    return _expect


def failing_expect(name: str = "nope"):
    def _expect(ctx: EvalContext) -> ExpectResult:
        return ExpectResult(name=name, passed=False, message="bad")

    _expect.__name__ = name
    return _expect


def read_jsonl(path: Path) -> list[dict]:
    lines = path.read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


# ---------------------------------------------------------------------------
# AC1: run(spec) returns an EvalOutcome (PASS through the lifecycle)
# ---------------------------------------------------------------------------


def test_run_returns_eval_outcome(eval_spec, home, eval_config, run_paths):
    executor = RecordingExecutor()
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=executor,
        run_paths=run_paths,
        expects=(passing_expect("ok"),),
    )

    outcome = runner.run(eval_spec)

    assert outcome.status == "PASS"
    assert outcome.eval_id == "ExampleEval1"
    assert outcome.title == "example"
    assert executor.call_log == ["spawn", "inject", "observe"]
    assert home.call_log[0] == "setup"
    assert home.call_log[-1].startswith("teardown(")


def test_run_returns_fail_when_expect_fails(eval_spec, home, eval_config, run_paths):
    executor = RecordingExecutor()
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=executor,
        run_paths=run_paths,
        expects=(failing_expect("bad"),),
    )

    outcome = runner.run(eval_spec)

    assert outcome.status == "FAIL"
    assert outcome.expects[0].passed is False


# ---------------------------------------------------------------------------
# AC2: JSONL log written under home_path/.eval-logs/ with required events
# ---------------------------------------------------------------------------


def test_jsonl_log_written_with_required_events(
    eval_spec, home, eval_config, run_paths
):
    executor = RecordingExecutor()
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=executor,
        run_paths=run_paths,
        expects=(passing_expect("ok"),),
    )

    outcome = runner.run(eval_spec)
    assert outcome.status == "PASS"

    log_path = home.home_path / ".eval-logs" / "ExampleEval1.jsonl"
    assert log_path.is_file(), f"JSONL log missing at {log_path}"

    rows = read_jsonl(log_path)
    events = [row["event"] for row in rows]

    # AC requires at least these four events.
    for required in (
        "setup_started",
        "spawn_started",
        "assertion_started",
        "teardown_started",
    ):
        assert required in events, f"missing required event {required!r} in {events}"

    # Event ordering: setup_started precedes spawn_started precedes
    # assertion_started precedes teardown_started.
    idx = {name: events.index(name) for name in events}
    assert idx["setup_started"] < idx["spawn_started"]
    assert idx["spawn_started"] < idx["assertion_started"]
    assert idx["assertion_started"] < idx["teardown_started"]


def test_jsonl_format_is_deterministic(eval_spec, home, eval_config, run_paths):
    """Each JSONL row carries the documented five-field shape."""

    executor = RecordingExecutor()
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=executor,
        run_paths=run_paths,
        expects=(passing_expect("ok"),),
    )

    runner.run(eval_spec)

    log_path = home.home_path / ".eval-logs" / "ExampleEval1.jsonl"
    rows = read_jsonl(log_path)
    assert rows, "expected at least one row"

    for row in rows:
        assert set(row.keys()) == {"event", "ts_offset_sec", "eval_id", "step", "extra"}
        assert isinstance(row["event"], str)
        assert isinstance(row["ts_offset_sec"], (int, float))
        assert row["ts_offset_sec"] >= 0
        assert row["eval_id"] == "ExampleEval1"
        assert isinstance(row["step"], str)
        assert isinstance(row["extra"], dict)


def test_assertion_event_includes_index_and_name(
    eval_spec, home, eval_config, run_paths
):
    executor = RecordingExecutor()
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=executor,
        run_paths=run_paths,
        expects=(passing_expect("first"), passing_expect("second")),
    )
    runner.run(eval_spec)

    log_path = home.home_path / ".eval-logs" / "ExampleEval1.jsonl"
    rows = read_jsonl(log_path)
    starts = [r for r in rows if r["event"] == "assertion_started"]
    assert len(starts) == 2
    assert starts[0]["extra"]["index"] == 0
    assert starts[0]["extra"]["name"] == "first"
    assert starts[1]["extra"]["index"] == 1
    assert starts[1]["extra"]["name"] == "second"


def test_outcome_event_records_final_status(eval_spec, home, eval_config, run_paths):
    executor = RecordingExecutor()
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=executor,
        run_paths=run_paths,
        expects=(failing_expect("bad"),),
    )
    runner.run(eval_spec)

    log_path = home.home_path / ".eval-logs" / "ExampleEval1.jsonl"
    rows = read_jsonl(log_path)
    outcome_rows = [r for r in rows if r["event"] == "outcome"]
    assert len(outcome_rows) == 1
    assert outcome_rows[0]["extra"]["status"] == "FAIL"


# ---------------------------------------------------------------------------
# AC3: Per-eval timeout honoured → status TIMEOUT
# ---------------------------------------------------------------------------


def test_run_returns_timeout_when_observe_hangs(home, eval_config, run_paths):
    """A hung observe step must return an outcome with status TIMEOUT.

    The observe step blocks on an ``Event`` that is never set; the
    runner's per-eval timeout (50 ms) fires, reclassifies the outcome
    as TIMEOUT, and returns. The daemon worker thread is abandoned —
    NFR-REL1 (T03.07) is responsible for reaping it in production.
    """

    spec = EvalSpec(id="HangEval1", title="hang", timeout_sec=1)
    # Use default_timeout_sec to short-circuit the integer-second
    # minimum from EvalSpec.timeout_sec (which is typed as int seconds).
    blocker = threading.Event()
    observe_started = threading.Event()
    executor = RecordingExecutor(
        observe_blocker=blocker,
        observe_started_evt=observe_started,
    )

    # Re-bind home to the right eval id so the JSONL path matches the
    # spec id (the FakeHome derives the home dir from its construction
    # arg, not from the spec).
    fake_home = FakeHome(eval_id="HangEval1", home_root=home.home_root)

    runner = make_runner(
        home=fake_home,
        eval_config=eval_config,
        executor=executor,
        run_paths=run_paths,
        expects=(passing_expect("noop"),),
        default_timeout_sec=0.05,  # 50 ms
    )

    t0 = time.monotonic()
    outcome = runner.run(spec)
    elapsed = time.monotonic() - t0

    # Unblock the worker so it can exit (daemon thread; not strictly
    # required for test correctness but keeps the fixture clean).
    blocker.set()

    assert observe_started.is_set(), "observe should have started before timeout"
    assert outcome.status == "TIMEOUT"
    assert outcome.error_class == "builtins.TimeoutError"
    assert outcome.eval_id == "HangEval1"
    # Runner returned promptly after the timeout budget elapsed.
    assert elapsed < 2.0, f"runner took {elapsed:.2f}s — timeout did not fire"


def test_timeout_event_recorded_in_jsonl(home, eval_config, run_paths):
    spec = EvalSpec(id="HangEval2", title="hang2")
    blocker = threading.Event()
    executor = RecordingExecutor(observe_blocker=blocker)

    fake_home = FakeHome(eval_id="HangEval2", home_root=home.home_root)
    runner = make_runner(
        home=fake_home,
        eval_config=eval_config,
        executor=executor,
        run_paths=run_paths,
        expects=(passing_expect(),),
        default_timeout_sec=0.05,
    )

    outcome = runner.run(spec)
    blocker.set()

    assert outcome.status == "TIMEOUT"

    log_path = fake_home.home_path / ".eval-logs" / "HangEval2.jsonl"
    rows = read_jsonl(log_path)
    events = [r["event"] for r in rows]
    assert "timeout_fired" in events
    # The outcome row records TIMEOUT explicitly.
    outcome_rows = [r for r in rows if r["event"] == "outcome"]
    assert outcome_rows and outcome_rows[0]["extra"]["status"] == "TIMEOUT"


def test_no_timeout_when_spec_timeout_unset(eval_spec, home, eval_config, run_paths):
    """Without a spec timeout or default, the runner does not abort."""

    executor = RecordingExecutor()  # quick, deterministic observe
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=executor,
        run_paths=run_paths,
        expects=(passing_expect(),),
        default_timeout_sec=None,
    )
    outcome = runner.run(eval_spec)
    assert outcome.status == "PASS"


# ---------------------------------------------------------------------------
# AC4: KeyboardInterrupt in worker propagates to caller
# ---------------------------------------------------------------------------


def test_keyboard_interrupt_in_expect_propagates(
    eval_spec, home, eval_config, run_paths
):
    def boom(ctx: EvalContext) -> ExpectResult:
        raise KeyboardInterrupt("user hit Ctrl-C")

    executor = RecordingExecutor()
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=executor,
        run_paths=run_paths,
        expects=(boom,),
    )

    with pytest.raises(KeyboardInterrupt):
        runner.run(eval_spec)

    # JSONL still flushes — partial events survive Ctrl-C.
    log_path = home.home_path / ".eval-logs" / "ExampleEval1.jsonl"
    assert log_path.is_file()


# ---------------------------------------------------------------------------
# Sanity: log directory matches the documented constant
# ---------------------------------------------------------------------------


def test_log_dir_relpath_constant():
    assert EvalRunner.LOG_DIR_RELPATH == Path(".eval-logs")


# ---------------------------------------------------------------------------
# log_path: the log is written to a path the runner is given, on every ending
# ---------------------------------------------------------------------------


def _run_folder_log(run_paths: dict[str, Path], eval_id: str) -> Path:
    return run_paths["run_dir"] / "per-eval" / eval_id / "logs.jsonl"


def test_timeout_log_is_written_with_a_real_home(scratch_root, eval_config, run_paths):
    """A real ``HomeIsolation`` forgets its path at teardown; the log survives."""
    spec = EvalSpec(id="HangReal1", title="hang")
    real_home = HomeIsolation(
        eval_id="HangReal1", home_root=scratch_root, session_id="sess-001"
    )
    blocker = threading.Event()
    log_path = _run_folder_log(run_paths, "HangReal1")
    runner = make_runner(
        home=real_home,  # type: ignore[arg-type]
        eval_config=eval_config,
        executor=RecordingExecutor(observe_blocker=blocker),
        run_paths=run_paths,
        default_timeout_sec=0.05,
        log_path=log_path,
    )

    try:
        outcome = runner.run(spec)

        assert outcome.status == "TIMEOUT"
        assert log_path.is_file(), f"log missing at {log_path}"
        rows = read_jsonl(log_path)
        assert "timeout_fired" in [r["event"] for r in rows]
        outcome_rows = [r for r in rows if r["event"] == "outcome"]
        assert len(outcome_rows) == 1
        assert outcome_rows[0]["extra"]["status"] == "TIMEOUT"
        assert outcome.artifacts["logs.jsonl"] == "per-eval/HangReal1/logs.jsonl"
    finally:
        blocker.set()


def test_log_path_gets_the_log_of_a_passed_run(eval_spec, home, eval_config, run_paths):
    log_path = _run_folder_log(run_paths, "ExampleEval1")
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=RecordingExecutor(),
        run_paths=run_paths,
        expects=(passing_expect("ok"),),
        log_path=log_path,
    )

    outcome = runner.run(eval_spec)

    assert outcome.status == "PASS"
    assert log_path.is_file(), f"log missing at {log_path}"
    events = [r["event"] for r in read_jsonl(log_path)]
    assert "setup_started" in events
    assert events.count("outcome") == 1
    assert not (home.home_path / ".eval-logs").exists()
    assert (
        outcome.artifacts["logs.jsonl"]
        == log_path.relative_to(run_paths["run_dir"]).as_posix()
    )


def test_log_path_gets_the_log_when_setup_fails(
    eval_spec, home, eval_config, run_paths
):
    def failing_setup(*, config: EvalConfig) -> Path:
        raise OSError("no space")

    home.setup_impl = failing_setup
    log_path = _run_folder_log(run_paths, "ExampleEval1")
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=RecordingExecutor(),
        run_paths=run_paths,
        log_path=log_path,
    )

    outcome = runner.run(eval_spec)

    assert outcome.status == "ERRORED"
    assert log_path.is_file(), f"log missing at {log_path}"
    rows = read_jsonl(log_path)
    assert "setup_started" in [r["event"] for r in rows]
    outcome_rows = [r for r in rows if r["event"] == "outcome"]
    assert len(outcome_rows) == 1
    assert outcome_rows[0]["extra"]["status"] == "ERRORED"


def test_log_path_gets_the_log_on_interrupt(eval_spec, home, eval_config, run_paths):
    # Case 1: the token is already cancelled, so the lifecycle never starts.
    token = CancellationToken()
    token.cancel()
    first_log = _run_folder_log(run_paths, "first")
    outcome = make_runner(
        home=home,
        eval_config=eval_config,
        executor=RecordingExecutor(),
        run_paths=run_paths,
        log_path=first_log,
        cancellation_token=token,
    ).run(eval_spec)

    assert outcome.status == "INTERRUPTED"
    assert first_log.is_file(), f"log missing at {first_log}"
    assert "interrupted_fired" in [r["event"] for r in read_jsonl(first_log)]

    # Case 2: no token, so the interrupt is raised again to the caller.
    def boom(ctx: EvalContext) -> ExpectResult:
        raise KeyboardInterrupt("user hit Ctrl-C")

    second_log = _run_folder_log(run_paths, "second")
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=RecordingExecutor(),
        run_paths=run_paths,
        expects=(boom,),
        log_path=second_log,
    )
    with pytest.raises(KeyboardInterrupt):
        runner.run(eval_spec)
    assert second_log.is_file(), f"log missing at {second_log}"


# ---------------------------------------------------------------------------
# harness_failure: a failing step leaves its message and traceback in the log
# ---------------------------------------------------------------------------


class SpawnFailsExecutor(RecordingExecutor):
    def spawn(self, ctx: ExecutorContext) -> None:
        raise RuntimeError("spawn died")


def test_failure_event_has_message_and_traceback(
    eval_spec, home, eval_config, run_paths
):
    log_path = _run_folder_log(run_paths, "ExampleEval1")
    runner = make_runner(
        home=home,
        eval_config=eval_config,
        executor=SpawnFailsExecutor(),
        run_paths=run_paths,
        log_path=log_path,
    )

    outcome = runner.run(eval_spec)

    assert outcome.status == "ERRORED"
    assert outcome.error_class == "builtins.RuntimeError"
    rows = read_jsonl(log_path)
    events = [r["event"] for r in rows]
    assert events.count("harness_failure") == 1
    failure = rows[events.index("harness_failure")]
    assert failure["step"] == "spawn"
    assert failure["extra"]["error_class"] == "builtins.RuntimeError"
    assert failure["extra"]["message"] == "spawn died"
    assert "Traceback" in failure["extra"]["traceback"]
    assert "RuntimeError: spawn died" in failure["extra"]["traceback"]
    assert events.index("harness_failure") < events.index("outcome")
    # The reason stays in the local log: no field of the outcome carries it.
    assert "spawn died" not in json.dumps(outcome.to_dict())


def test_run_eval_reports_a_failed_step_and_survives_a_failing_callback(
    eval_spec, home, eval_config, run_paths
):
    calls: list[tuple[str, BaseException]] = []

    def recording(step: str, exc: BaseException) -> None:
        calls.append((step, exc))

    def raising(step: str, exc: BaseException) -> None:
        raise ValueError("callback broke")

    outcomes = [
        run_eval(
            eval_spec,
            home=home,  # type: ignore[arg-type]
            config=eval_config,
            run_dir=run_paths["run_dir"],
            artifacts_dir=run_paths["artifacts_dir"],
            stdout_path=run_paths["stdout_path"],
            stderr_path=run_paths["stderr_path"],
            transcript_path=run_paths["transcript_path"],
            executor=SpawnFailsExecutor(),
            deploy_hooks=lambda _p: None,
            on_harness_failure=callback,
        )
        for callback in (recording, raising)
    ]

    assert len(calls) == 1
    assert calls[0][0] == "spawn"
    assert isinstance(calls[0][1], RuntimeError)
    for outcome in outcomes:
        assert outcome.status == "ERRORED"
        assert outcome.error_class == "builtins.RuntimeError"


def test_failure_event_survives_an_exception_that_cannot_be_printed(
    eval_spec, home, eval_config, run_paths
):
    class Unprintable(Exception):
        def __str__(self) -> str:
            raise ValueError("no text")

    class UnprintableSpawn(RecordingExecutor):
        def spawn(self, ctx: ExecutorContext) -> None:
            raise Unprintable()

    log_path = _run_folder_log(run_paths, "ExampleEval1")
    outcome = make_runner(
        home=home,
        eval_config=eval_config,
        executor=UnprintableSpawn(),
        run_paths=run_paths,
        log_path=log_path,
    ).run(eval_spec)

    assert outcome.status == "ERRORED"
    failures = [r for r in read_jsonl(log_path) if r["event"] == "harness_failure"]
    assert len(failures) == 1
    assert failures[0]["step"] == "spawn"
    assert failures[0]["extra"]["error_class"].endswith("Unprintable")
    assert failures[0]["extra"]["message"] == "<exception str() failed>"
    assert "Traceback" in failures[0]["extra"]["traceback"]


@pytest.mark.parametrize("raised", [KeyboardInterrupt, SystemExit])
def test_failure_event_survives_an_exception_whose_text_raises_an_interrupt(
    eval_spec, home, eval_config, run_paths, raised
):
    class Unprintable(Exception):
        def __str__(self) -> str:
            raise raised()

    class UnprintableSpawn(RecordingExecutor):
        def spawn(self, ctx: ExecutorContext) -> None:
            raise Unprintable()

    log_path = _run_folder_log(run_paths, "ExampleEval1")
    outcome = make_runner(
        home=home,
        eval_config=eval_config,
        executor=UnprintableSpawn(),
        run_paths=run_paths,
        log_path=log_path,
    ).run(eval_spec)

    assert outcome.status == "ERRORED"
    failures = [r for r in read_jsonl(log_path) if r["event"] == "harness_failure"]
    assert len(failures) == 1
    assert failures[0]["step"] == "spawn"
    assert failures[0]["extra"]["error_class"].endswith("Unprintable")
    assert failures[0]["extra"]["message"] == "<exception str() failed>"
    assert "Traceback" in failures[0]["extra"]["traceback"]


@pytest.mark.skipif(
    sys.version_info < (3, 11), reason="traceback reads __notes__ from 3.11"
)
def test_failure_event_survives_an_exception_whose_notes_raise_an_interrupt(
    eval_spec, home, eval_config, run_paths
):
    # Python 3.11+ reads ``__notes__`` while formatting the traceback and
    # guards that read with ``except Exception`` only.
    class BadNotes(Exception):
        @property
        def __notes__(self):
            raise KeyboardInterrupt()

    class BadNotesSpawn(RecordingExecutor):
        def spawn(self, ctx: ExecutorContext) -> None:
            raise BadNotes("boom")

    log_path = _run_folder_log(run_paths, "ExampleEval1")
    outcome = make_runner(
        home=home,
        eval_config=eval_config,
        executor=BadNotesSpawn(),
        run_paths=run_paths,
        log_path=log_path,
    ).run(eval_spec)

    assert outcome.status == "ERRORED"
    failures = [r for r in read_jsonl(log_path) if r["event"] == "harness_failure"]
    assert len(failures) == 1
    assert failures[0]["step"] == "spawn"
    assert failures[0]["extra"]["message"] == "boom"
    assert failures[0]["extra"]["traceback"] == "<traceback could not be formatted>"


def test_failure_event_masks_a_token_in_the_message_and_the_traceback(
    eval_spec, home, eval_config, run_paths
):
    # Made up, built at run time so no token-shaped text stands in this file.
    made_up = "gh" + "p_" + "Ab1" * 10

    class LeakySpawn(RecordingExecutor):
        def spawn(self, ctx: ExecutorContext) -> None:
            raise RuntimeError(f"login failed with {made_up}")

    log_path = _run_folder_log(run_paths, "ExampleEval1")
    outcome = make_runner(
        home=home,
        eval_config=eval_config,
        executor=LeakySpawn(),
        run_paths=run_paths,
        log_path=log_path,
    ).run(eval_spec)

    assert outcome.status == "ERRORED"
    assert made_up not in log_path.read_text(encoding="utf-8")
    failures = [r for r in read_jsonl(log_path) if r["event"] == "harness_failure"]
    assert len(failures) == 1
    assert (
        failures[0]["extra"]["message"] == "login failed with [redacted:github-token]"
    )
    assert "[redacted:github-token]" in failures[0]["extra"]["traceback"]
    assert "Traceback" in failures[0]["extra"]["traceback"]


def test_timeout_log_keeps_the_timeout_outcome_after_the_worker_ends(
    scratch_root, eval_config, run_paths
):
    """The worker thread never writes the log; only the caller's thread does."""
    spec = EvalSpec(id="HangLate1", title="hang")
    blocker = threading.Event()
    log_path = _run_folder_log(run_paths, "HangLate1")
    runner = make_runner(
        home=FakeHome(eval_id="HangLate1", home_root=scratch_root),
        eval_config=eval_config,
        executor=RecordingExecutor(observe_blocker=blocker),
        run_paths=run_paths,
        default_timeout_sec=0.05,
        log_path=log_path,
    )

    try:
        outcome = runner.run(spec)
        assert outcome.status == "TIMEOUT"
        before = log_path.read_text(encoding="utf-8")
        workers = [
            t for t in threading.enumerate() if t.name == "EvalRunner[HangLate1]"
        ]
        assert len(workers) == 1, "the timed-out worker should still be running"
    finally:
        blocker.set()
    workers[0].join(timeout=5)
    assert not workers[0].is_alive()

    assert log_path.read_text(encoding="utf-8") == before
    outcome_rows = [r for r in read_jsonl(log_path) if r["event"] == "outcome"]
    assert [r["extra"]["status"] for r in outcome_rows] == ["TIMEOUT"]
