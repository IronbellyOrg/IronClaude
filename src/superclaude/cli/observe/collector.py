"""The collector: one single-flight, bounded polling loop that publishes ``CycleResult`` (AD-6, AD-20).

It reads pages through one ``CycleSource``, parses them, merges them into the row set and
publishes one immutable result per cycle by replacing a single reference under a lock. It
reads time only from the injected clock and decides nothing about staleness.
"""

from __future__ import annotations

import os
import threading
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Protocol

from superclaude.cli.observe.adapter import SourceResult
from superclaude.cli.observe.parse import (
    Coverage,
    ParsedPage,
    ShapeError,
    Snapshot,
    apply_frozen,
    load_fixture,
    merge,
    parse_page,
    parse_questions,
)
from superclaude.cli.observe.questions import merge_questions, window_is_full
from superclaude.cli.observe.sweepfile import (
    LATEST_NAME,
    SweepRead,
    find_sweep_dir,
    iso_to_epoch,
    progress_timed,
    read_sweep,
)
from superclaude.cli.observe.sweepfile import (
    OK as SWEEP_OK,
)

_SWEEP_FIXTURE_DIR = Path(__file__).parent / "fixtures" / "sweeps"

INTERVAL = 15.0  # seconds between cycle starts
CYCLE_BUDGET = 15.0  # a cycle never runs longer than this
MAX_BACKOFF = 60.0  # after failures the wait doubles, never above this
JOIN_TIMEOUT = 5.0  # how long stop() waits for the polling thread
QUESTION_PAGE_CAP = (
    4  # worker-list calls per cycle when questions are on (4 + 1 message call)
)


@dataclass(frozen=True)
class CycleResult:
    """Everything one cycle published. No STALE flag: ``view.py`` derives it from the clock."""

    cycle: int
    mode: str  # "fixture" | "live"
    fixture_variant: str | None
    state: str  # "NOT_POLLED" | "NOT_AVAILABLE" | "OK" | "FAILED" | "PARTIAL"
    code: (
        str | None
    )  # last SourceResult code, e.g. "timeout", "exit:2", "shape", "overrun"
    diagnostic: str  # sanitized, at most 2 KiB
    snapshot: Snapshot | None  # the last good merged row set
    coverage: Coverage | None  # coverage of the last cycle that read a page
    last_success_mono: float | None  # monotonic time of the last cycle that read a page
    last_success_wall: float | None  # wall time of the same moment (display only)
    namespace: str
    duration: float = 0.0  # monotonic seconds this cycle took
    # R2 question source (one named Run). Defaults describe "questions off".
    question_state: str = "OFF"  # "OFF" | "NOT_POLLED" | "OK" | "FAILED"
    question_code: str | None = None  # code of the last question read when FAILED
    questions: Any = (
        None  # QuestionState of the retained questions, None until a good read
    )
    question_read: Any = (
        None  # ParsedQuestions of the last good read (counts, no bodies)
    )
    question_last_success_mono: float | None = None
    question_run: str | None = None  # the one named Run, only when questions are on
    question_retention_wall: float | None = (
        None  # wall time retention started (display only)
    )
    # The sweep-file read of this cycle (None until the first cycle reads it). Age, stale and
    # last good are the view's job; there is no staleness field here.
    sweep: SweepRead | None = None


class CycleSource(Protocol):
    """What the collector needs from a source: ``LiveSource`` or ``FixtureSource``."""

    mode: str
    variant: str | None

    @property
    def available(self) -> bool: ...

    @property
    def namespace(self) -> str: ...

    def read_pages(
        self, clock: Any, budget_deadline: float, run_id: str | None = None
    ) -> SourceResult: ...

    def read_questions(
        self, clock: Any, budget_deadline: float, run_id: str
    ) -> SourceResult: ...


class FixtureSource:
    """Replays a fixture variant's cycles in order and repeats the last (never calls Orca)."""

    mode = "fixture"

    def __init__(self, variant: str) -> None:
        self.variant = variant
        self._fixture = load_fixture(variant)
        self._index = 0
        self.frozen_positions: frozenset = frozenset()  # of the cycle read last
        # An explicit folder: a replay never searches for the real .dev/sweeps.
        self.sweep_dir: Path = _SWEEP_FIXTURE_DIR

    @property
    def available(self) -> bool:
        return True

    @property
    def namespace(self) -> str:
        return f"fixture:{self.variant}"

    def read_pages(
        self,
        clock: Any,
        budget_deadline: float,
        run_id: str | None = None,
        max_calls: int = 5,
    ) -> SourceResult:
        entry = self._fixture.cycle(self._index)
        self._index += 1
        self.frozen_positions = entry.frozen
        if entry.envelope is None:
            return SourceResult("FAILED", code=entry.fail)
        return SourceResult("OK", pages=(entry.envelope,), calls=1)

    def read_questions(
        self, clock: Any, budget_deadline: float, run_id: str
    ) -> SourceResult:
        """A fixture source has no question fixture: fail with a plain code."""
        return SourceResult("FAILED", code="no-question-fixture")


class Collector:
    """Drives one source on a timer; ``latest()`` is the one published reference."""

    def __init__(
        self,
        source: CycleSource,
        clock: Any,
        interval: float = INTERVAL,
        budget: float = CYCLE_BUDGET,
        max_backoff: float = MAX_BACKOFF,
        run_id: str | None = None,
        questions: bool = False,
        link: bool = False,
        sweep_dir: str | os.PathLike[str] | None = None,
        sweep_max_age: float | None = None,
        sweep_auto_search: bool = False,
    ) -> None:
        self._sweep_dir = sweep_dir
        self._sweep_max_age = sweep_max_age
        self._sweep_auto = sweep_auto_search
        # (folder, name, st_mtime_ns, size) and the read it produced; only a successful read.
        self._sweep_cache: tuple[tuple[Any, ...], SweepRead] | None = None
        self._sweep_last_good: SweepRead | None = None
        # Issue 1099: the last progress object of this session that was believed (its times are
        # not ahead of the clock). Kept in memory only: nothing protects across a restart.
        self._progress_kept: Any = None
        self._source = source
        self._clock = clock
        self._interval = interval
        self._budget = budget
        self._max_backoff = max_backoff
        self._run_id = run_id
        self._questions = bool(questions and run_id)  # one named Run only
        self._link = bool(link and self._questions)  # read the payload link (R3)
        self._wait = interval
        self._lock = threading.Lock()  # guards the published reference
        self._cycle_lock = threading.Lock()  # one cycle at a time
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self._latest = CycleResult(
            cycle=0,
            mode=source.mode,
            fixture_variant=source.variant,
            state="NOT_POLLED",
            code=None,
            diagnostic="",
            snapshot=None,
            coverage=None,
            last_success_mono=None,
            last_success_wall=None,
            namespace="",
            question_state="NOT_POLLED" if self._questions else "OFF",
            question_run=run_id if self._questions else None,
            question_retention_wall=clock.wall() if self._questions else None,
        )

    # -- publication -----------------------------------------------------------------------
    def latest(self) -> CycleResult:
        with self._lock:
            return self._latest

    def _publish(self, result: CycleResult) -> CycleResult:
        with self._lock:
            self._latest = result
        return result

    @property
    def next_interval(self) -> float:
        """Seconds to wait before the next cycle: the interval, doubled after failures."""
        return self._wait

    # -- the question source (R2) ----------------------------------------------------------
    @staticmethod
    def _carry(previous: CycleResult) -> dict[str, Any]:
        """The question fields of ``previous``: a failed or absent read changes none of them."""
        return {
            "question_state": previous.question_state,
            "question_code": previous.question_code,
            "questions": previous.questions,
            "question_read": previous.question_read,
            "question_last_success_mono": previous.question_last_success_mono,
            "question_run": previous.question_run,
            "question_retention_wall": previous.question_retention_wall,
            "sweep": previous.sweep,
        }

    # -- the sweep file --------------------------------------------------------------------
    @property
    def sweep_max_age(self) -> float | None:
        """The ``--sweep-max-age`` limit in seconds, None when no limit is set."""
        return self._sweep_max_age

    @property
    def sweep_last_good(self) -> SweepRead | None:
        """The previous good read; kept only when a max age is set, else always None."""
        return self._sweep_last_good

    def _keep_newest_progress(self, read: SweepRead) -> SweepRead:
        """Never show an older progress object as newer within one session (issue 1099).

        A newly read object that is believed (its times are not ahead of the clock) becomes the
        kept one, unless its ``observedAt`` is older than the kept one's: then the kept object
        replaces it and ``progress_stale`` is set. The kept object is not changed, so its age
        still counts from its own ``observedAt``. The cache holds the result, so a cached read
        of an unchanged file returns the same object.
        """
        new = read.progress
        if new is None or not progress_timed(new, self._clock.wall()):
            return read
        kept = self._progress_kept
        kept_at = None if kept is None else iso_to_epoch(kept.observed_at)
        new_at = iso_to_epoch(new.observed_at)
        if kept_at is not None and new_at is not None and new_at < kept_at:
            return replace(
                read, progress=kept, progress_state="ok", progress_stale=True
            )
        self._progress_kept = new
        return read

    def _read_sweep(self) -> SweepRead:
        """Read latest.json, unless its folder, inode, mtime and size are those of the last good read.

        The sweep rewrites the file in place (the same inode), which moves the modification time
        and usually the size; its first run, and a person who replaces the file, give a new inode.
        """
        fixed = getattr(
            self._source, "sweep_dir", None
        )  # a replay: explicit, no search
        folder_arg, auto = (
            (fixed, False)
            if fixed is not None
            else (
                self._sweep_dir,
                self._sweep_auto,
            )
        )
        key: tuple[Any, ...] | None = None
        folder = find_sweep_dir(folder_arg, auto)
        if folder is not None:
            try:
                info = os.stat(folder / LATEST_NAME, follow_symlinks=False)
                key = (
                    str(folder),
                    LATEST_NAME,
                    info.st_ino,
                    info.st_mtime_ns,
                    info.st_size,
                )
            except OSError:
                key = None
        cache = self._sweep_cache
        if key is not None and cache is not None and cache[0] == key:
            return cache[1]
        read = read_sweep(folder_arg, auto)
        if read.state == SWEEP_OK:
            read = self._keep_newest_progress(read)
            self._sweep_cache = (key, read) if key is not None else None
            if self._sweep_max_age is not None:
                self._sweep_last_good = read
        else:
            self._sweep_cache = None
            if self._sweep_last_good is not None:  # only ever set when a limit is set
                read = replace(read, last_good=self._sweep_last_good)
        return read

    def _question_fields(
        self, previous: CycleResult, started: float, number: int, namespace: str
    ) -> dict[str, Any]:
        fields = self._carry(previous)
        if not self._questions:
            return fields
        deadline = started + self._budget
        if self._clock.monotonic() >= deadline:
            return {**fields, "question_state": "FAILED", "question_code": "overrun"}
        reply = self._source.read_questions(self._clock, deadline, self._run_id)
        parsed = None
        code = reply.code if reply.state != "OK" else None
        if reply.state == "OK" and reply.pages:
            try:
                parsed = parse_questions(
                    reply.pages[0], namespace, number, self._run_id, link=self._link
                )
            except ShapeError:
                code = "shape"
        if parsed is None:
            return {
                **fields,
                "question_state": "FAILED",
                "question_code": code or "json",
            }
        retained = merge_questions(
            previous.questions,
            parsed.rows,
            number,
            window_is_full(parsed.raw_count),
            True,
            self._run_id,
        )
        return {
            **fields,
            "question_state": "OK",
            "question_code": None,
            "questions": retained,
            "question_read": parsed,
            "question_last_success_mono": self._clock.monotonic(),
        }

    # -- one cycle -------------------------------------------------------------------------
    def run_once(self) -> CycleResult:
        """One synchronous cycle (used by ``--once``, by tests and by the polling thread)."""
        with self._cycle_lock:
            previous = self.latest()
            if not self._source.available:
                if previous.state == "NOT_AVAILABLE":
                    return previous
                return self._publish(
                    CycleResult(
                        cycle=previous.cycle + 1,
                        mode=previous.mode,
                        fixture_variant=previous.fixture_variant,
                        state="NOT_AVAILABLE",
                        code="not-found",
                        diagnostic="",
                        snapshot=None,
                        coverage=None,
                        last_success_mono=None,
                        last_success_wall=None,
                        namespace="",
                        **self._carry(previous),
                    )
                )
            number = previous.cycle + 1
            started = self._clock.monotonic()
            extra = {"max_calls": QUESTION_PAGE_CAP} if self._questions else {}
            reply = self._source.read_pages(
                self._clock, started + self._budget, self._run_id, **extra
            )
            namespace = self._source.namespace
            pages: list[ParsedPage] = []
            error = reply.code if reply.state != "OK" else None
            base = 0
            frozen = getattr(self._source, "frozen_positions", frozenset())
            for raw in reply.pages:
                try:
                    parsed = parse_page(raw, namespace, number, base)
                except ShapeError:
                    error = "shape"  # a broken page ends the read; earlier pages still count
                    break
                pages.append(apply_frozen(parsed, frozen, base))
                base += parsed.raw_count
            # One message call in the same cycle budget; its failure touches nothing below.
            question_fields = self._question_fields(
                previous, started, number, namespace
            )
            duration = self._clock.monotonic() - started
            common: dict[str, Any] = {
                "cycle": number,
                "mode": previous.mode,
                "fixture_variant": previous.fixture_variant,
                "diagnostic": reply.diagnostic,
                "namespace": namespace,
                "duration": duration,
                **question_fields,
                "sweep": self._read_sweep(),  # after the Orca read, same thread
            }
            if not pages:
                # First page failed: the previous snapshot, coverage and last success stay.
                self._wait = min(self._wait * 2, self._max_backoff)
                return self._publish(
                    CycleResult(
                        state="FAILED",
                        code=error or "json",
                        snapshot=previous.snapshot,
                        coverage=previous.coverage,
                        last_success_mono=previous.last_success_mono,
                        last_success_wall=previous.last_success_wall,
                        **common,
                    )
                )
            snapshot, coverage = merge(
                previous.snapshot, pages, reply.capped, error, self._clock
            )
            self._wait = self._interval
            return self._publish(
                CycleResult(
                    state="PARTIAL" if coverage.partial else "OK",
                    code=error,
                    snapshot=snapshot,
                    coverage=coverage,
                    last_success_mono=self._clock.monotonic(),
                    last_success_wall=self._clock.wall(),
                    **common,
                )
            )

    # -- the polling thread --------------------------------------------------------------------
    def start(self) -> None:
        """Start the daemon polling thread (the ``OutputMonitor`` shape); safe to call twice."""
        if self._thread is not None and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(
            target=self._loop, name="observe-collector", daemon=True
        )
        self._thread.start()

    def _loop(self) -> None:
        while not self._stop.is_set():
            try:
                result = self.run_once()
            except Exception as exc:  # the polling thread must outlive one bad cycle
                result = self._publish_error(exc)
            if result.state == "NOT_AVAILABLE":
                return  # no Orca CLI validated: no cycle ever starts
            if self._stop.wait(self.next_interval):
                return

    def _publish_error(self, exc: Exception) -> CycleResult:
        """A FAILED result naming the exception type; the last good rows stay."""
        with self._cycle_lock:
            previous = self.latest()
            self._wait = min(self._wait * 2, self._max_backoff)
            name = type(exc).__name__
            return self._publish(
                replace(
                    previous,
                    cycle=previous.cycle + 1,
                    state="FAILED",
                    code=f"error:{name}",
                    diagnostic=name,
                )
            )

    def stop(self) -> None:
        self._stop.set()
        cancel = getattr(self._source, "cancel", None)
        if cancel is not None:
            cancel()  # kill an in-flight Orca call so quitting never leaves it running
        thread = self._thread
        if thread is not None:
            thread.join(timeout=JOIN_TIMEOUT)
        self._thread = None
