"""Bounded cleanup for the paid suite, and its outcome report (issue 1218).

``run_cleanup`` removes what a suite owns in this order: the throwaway automation (it stops new
spend), the terminals of the scratch worktree (they stop the running paid sessions) and the
worktree. Each step has its own time window and catches every error, so a failed step never
skips a later one. Every Orca call runs in a new session, so a group-wide stop signal cannot
reach it. Nothing is called gone without proof: what is not proven is ``unresolved`` and is
printed with the command to run by hand.

``guarded`` is the whole lifetime of a suite: a stop signal raises ``KeyboardInterrupt`` once,
so pytest starts no further paid case, and cleanup still runs.
"""

from __future__ import annotations

import atexit
import json
import os
import shlex
import signal
import subprocess
import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from enum import Enum
from pathlib import Path

from superclaude.cli.engine.orca import orca_binary_path

from .harness import HarnessError, Orca, Suite, whole_automations, whole_rows

# the step windows, 180 seconds in total; time a step leaves unused rolls forward to the next
AUTOMATION_S = 60.0
TERMINALS_S = 30.0
WORKTREE_S = 80.0
REPORT_S = 10.0  # writing cleanup.json: no Orca call, so no deadline is enforced on it
CALL_S = 30.0  # the most one Orca call gets
LOOKUP_EVERY_S = 2.0  # how often a lost create reply is looked up again
CLI = "orca-ide"  # the binary named in the commands to run by hand

Runner = Callable[[list[str]], tuple[int, str]]
_GONE_ERRORS = (HarnessError, subprocess.SubprocessError)  # a call that failed


class Outcome(str, Enum):
    REMOVED = "removed"  # the remove call succeeded and a list no longer shows it
    ABSENT = "absent"  # the remove call failed and two lists in a row do not show it
    UNRESOLVED = "unresolved"


@dataclass
class Resource:
    kind: str  # "automation", "terminals" or "worktree"
    outcome: Outcome
    detail: str = ""
    name: str = ""
    manual: str = ""  # the command to run by hand; only for an unresolved resource


@dataclass
class CleanupReport:
    resources: list[Resource]
    run_kept: str  # the Orca Run record is never removed
    signals: list[str]
    uncosted_sessions: list[str]
    recorded_usd: float
    recorded_calls: int
    lower_bound: bool  # True when a stop signal cut the run: the spend is at least this
    may_still_spend: list[str]

    @property
    def unresolved(self) -> list[Resource]:
        return [r for r in self.resources if r.outcome is Outcome.UNRESOLVED]

    def unresolved_lines(self) -> list[str]:
        return [
            f"UNRESOLVED {r.kind} {r.name}: {r.detail}\n  run by hand: {r.manual}"
            for r in self.unresolved
        ]

    def as_dict(self) -> dict:
        data = asdict(self)
        for row in data["resources"]:
            row["outcome"] = row["outcome"].value
            if not row["manual"]:
                del row["manual"]
        return data


def cleanup_runner(timeout: float) -> Runner:
    """An Orca runner with its own timeout, in a new session: a signal sent to the whole
    process group of pytest does not reach the call it runs."""

    def run(args: list[str]) -> tuple[int, str]:
        binary = orca_binary_path()
        if binary is None:
            raise FileNotFoundError("orca")
        done = subprocess.run(
            [binary, *args],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
            start_new_session=True,
        )
        return done.returncode, done.stdout

    return run


def _bounded(deadline: float) -> Runner:
    """The runner of one step. A call gets at most ``CALL_S`` and at most half of what is left
    of the window, so a hanging call leaves time for the next one. ``cleanup_runner`` is looked
    up at call time, so a test can replace it."""

    def run(args: list[str]) -> tuple[int, str]:
        left = deadline - time.monotonic()
        if left <= 0:
            raise subprocess.TimeoutExpired(args, 0)
        return cleanup_runner(min(CALL_S, left / 2))(args)

    return run


def _look_up(
    read: Callable[[], list[dict] | None],
    matches: Callable[[dict], bool],
    deadline: float,
) -> list[dict] | None:
    """After a lost create reply: list again until a list shows a matching row or the window
    ends. Returns the matching rows of that list, or ``None`` when no whole list was read."""
    listed = False
    while True:
        try:
            rows = read()
        except (*_GONE_ERRORS, RuntimeError):
            rows = None
        listed = listed or rows is not None
        found = [r for r in rows or [] if matches(r)]
        if found or time.monotonic() + LOOKUP_EVERY_S >= deadline:
            return found if listed else None
        time.sleep(LOOKUP_EVERY_S)


def _lost(found: list[dict] | None) -> str:
    """Why a lookup after a lost create reply removed nothing."""
    seen = (
        "no whole list could be read"
        if found is None
        else f"{len(found)} listed rows have this name"
    )
    return f"the create reply was lost; {seen}"


def _automation(suite: Suite, runner: Runner, deadline: float) -> Resource | None:
    if suite.net_id is not None or suite.net_name:  # a job not yet proven gone
        if suite.net_id is None:
            found = _look_up(
                lambda: whole_automations(runner, "id", "name"),
                lambda r: r.get("name") == suite.net_name,
                deadline,
            )
            net_id = found[0].get("id") if found and len(found) == 1 else None
            if not isinstance(net_id, str):
                return Resource(
                    "automation",
                    Outcome.UNRESOLVED,
                    f"{_lost(found)}, and only one row with an id can be removed",
                    suite.net_name,
                )
            suite.net_id = net_id
        if not suite.remove_net(runner):
            return Resource(
                "automation",
                Outcome.UNRESOLVED,
                "not proven gone after the remove call: still listed, or the list is "
                f"truncated or unreadable (id {suite.net_id})",
                suite.net_name,
            )
    done = suite.net_removed
    if done is None:
        return None  # never attempted
    return Resource(
        "automation", Outcome(done["outcome"]), f"id {done['id']}", done["name"]
    )


def _handles(suite: Suite) -> list[str]:
    known = [
        *suite.terminal_handles,
        *(s.handle for s in suite.sessions),
        suite.relay_handle,
    ]
    return list(dict.fromkeys(h for h in known if h))


def _terminals(suite: Suite, runner: Runner, deadline: float) -> Resource | None:
    if "terminals" in suite.cleaned:
        return suite.cleaned["terminals"]
    has_path = suite.worktree != Path()  # an unset path prints as ".": never use it
    handles = _handles(suite)
    if not (suite.terminal_handles or handles):
        return None  # no terminal was ever asked for, so a known path changes nothing
    if not has_path and not handles:
        return None
    gone = "worktree" in suite.cleaned  # its path can then prove nothing
    closed = False
    if has_path and not gone:
        try:
            suite.close_worktree_terminals()
            closed = True
        except Exception:  # whatever went wrong, the fallback below still runs
            pass
    if not closed:
        for handle in handles:
            try:
                suite.close_terminal(handle)
            except Exception:
                pass  # the lists below decide
    name = suite.worktree.name if has_path else ""
    if not has_path:
        return Resource(
            "terminals", Outcome.UNRESOLVED, "no worktree path to list them by", name
        )
    if gone:
        return Resource(
            "terminals",
            Outcome.UNRESOLVED,
            "its worktree is already gone, so no list can prove the terminals closed",
            name,
        )
    for _ in range(1 if closed else 2):
        rows = whole_rows(suite.list_terminals(), "terminals", "handle")
        if rows is None:
            return Resource(
                "terminals",
                Outcome.UNRESOLVED,
                "the terminal list is truncated or unreadable",
                name,
            )
        if rows:
            return Resource(
                "terminals",
                Outcome.UNRESOLVED,
                f"{len(rows)} terminals still listed",
                name,
            )
    return Resource(
        "terminals", Outcome.REMOVED if closed else Outcome.ABSENT, "", name
    )


def _worktree(suite: Suite, runner: Runner, deadline: float) -> Resource | None:
    if "worktree" in suite.cleaned:
        return suite.cleaned["worktree"]
    if suite.worktree == Path():
        name = suite.worktree_name
        if not name:
            return None  # never attempted
        found = _look_up(
            lambda: whole_rows(suite.list_worktrees(), "worktrees", "path"),
            lambda r: Path(r["path"]).name == name,
            deadline,
        )
        if not found or len(found) != 1:
            return Resource("worktree", Outcome.UNRESOLVED, _lost(found), name)
        suite.worktree = Path(found[0]["path"])
    name = suite.worktree.name
    removed = True
    try:
        suite.remove_worktree()
    except _GONE_ERRORS:
        removed = False  # the lists below decide: a timed out remove may have finished
    for _ in range(1 if removed else 2):
        rows = whole_rows(suite.list_worktrees(), "worktrees", "path")
        if rows is None:
            return Resource(
                "worktree",
                Outcome.UNRESOLVED,
                "the worktree list is truncated or unreadable",
                name,
            )
        target = os.path.realpath(suite.worktree)
        if any(os.path.realpath(r["path"]) == target for r in rows):
            return Resource("worktree", Outcome.UNRESOLVED, "still listed", name)
    return Resource(
        "worktree", Outcome.REMOVED if removed else Outcome.ABSENT, "", name
    )


def _manual(suite: Suite, kind: str) -> str:
    """The command that finishes ``kind`` by hand. With no path or id it is the list command
    and the exact-full-name rule, never a remove command by name."""
    rule = "stop when no row or several rows match"
    if kind == "automation":
        if suite.net_id:
            return f"{CLI} automations remove {shlex.quote(suite.net_id)}"
        return (
            f"{CLI} automations list --json  (remove only the one row whose name is exactly "
            f"{suite.net_name}; {rule})"
        )
    by_handle = "; ".join(
        f"{CLI} terminal close --terminal {shlex.quote(h)}" for h in _handles(suite)
    )
    if suite.worktree == Path():
        if kind == "terminals":
            return by_handle
        return (
            f"{CLI} worktree list --limit 10000 --json  (use only the one row whose path ends "
            f"in exactly {suite.worktree_name}; {rule})"
        )
    selector = shlex.quote(f"path:{suite.worktree}")
    if kind == "terminals":
        gone = f"  (if that worktree is gone: {by_handle})" if by_handle else ""
        return f"{CLI} terminal close --worktree {selector} --all{gone}"
    return f"{CLI} worktree rm --worktree {selector} --force"


def _say(line: str) -> None:
    """Print, and go on when the output cannot be written (closed pipe or stream, encoding)."""
    try:
        print(line, flush=True)
    except (OSError, ValueError):
        pass


def run_cleanup(suite: Suite) -> CleanupReport:
    """Remove what the suite owns, write ``cleanup.json`` and print what is left. Never
    raises. A second call only repeats what is not yet proven gone."""
    suite._stop.set()  # the relay ticker starts no further pass
    deadline = time.monotonic()
    resources: list[Resource] = []
    for kind, window, step in (
        ("automation", AUTOMATION_S, _automation),
        ("terminals", TERMINALS_S, _terminals),
        ("worktree", WORKTREE_S, _worktree),
    ):
        deadline += window
        runner = _bounded(deadline)
        suite.orca = Orca(runner)
        try:
            found = step(suite, runner, deadline)
        except Exception as exc:  # one step's error never skips a later step
            found = Resource(
                kind,
                Outcome.UNRESOLVED,
                f"{type(exc).__name__}: {exc}"[:300],
                suite.net_name if kind == "automation" else suite.worktree_name,
            )
        if found is None:
            continue
        if found.outcome is Outcome.UNRESOLVED:
            found.manual = _manual(suite, kind)
        elif kind != "automation":  # remove_net keeps its own proof in net_removed
            suite.cleaned[kind] = found
        resources.append(found)
    report = CleanupReport(
        resources=resources,
        run_kept=suite.run_id,
        signals=list(suite.signals),
        uncosted_sessions=[s.name for s in suite.sessions if s.name not in suite.costs],
        recorded_usd=round(suite.budget.usd, 4),
        recorded_calls=suite.budget.calls,
        lower_bound=bool(suite.signals),
        may_still_spend=[
            f"session {s.name} (no terminal handle)"
            for s in suite.sessions
            if not s.handle
        ]
        + [
            f"{r.kind} {r.name}".rstrip()
            for r in resources
            if r.outcome is Outcome.UNRESOLVED
        ],
    )
    try:
        suite.evidence.mkdir(parents=True, exist_ok=True)
        (suite.evidence / "cleanup.json").write_text(
            json.dumps(report.as_dict(), indent=1), encoding="utf-8"
        )
    except Exception as exc:
        _say(f"cleanup.json could not be written: {type(exc).__name__}: {exc}")
    for line in report.unresolved_lines():
        _say(line)
    return report


class CleanupFailed(RuntimeError):
    """Cleanup left something unresolved, or a stop signal arrived while it ran."""


class StopSignals:
    """Record stop signals on the suite while the block runs.

    TERM is always handled; HUP, INT and QUIT unless inherited as ignored. The first signal
    also sets ``suite.halted`` and raises ``KeyboardInterrupt``; later ones, and any after
    ``begin_cleanup``, are only recorded. The previous handlers come back only when no stop
    signal was received: after one they stay, so a later signal cannot kill pytest before the
    at-exit print.
    """

    def __init__(self, suite: Suite) -> None:
        self.suite = suite
        self._cleaning = False
        self._previous: dict = {}

    @property
    def received(self) -> list[str]:
        return self.suite.signals

    def __enter__(self) -> StopSignals:
        for number in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT, signal.SIGQUIT):
            if number != signal.SIGTERM and signal.getsignal(number) == signal.SIG_IGN:
                continue
            self._previous[number] = signal.signal(number, self._record)
        return self

    def __exit__(self, *exc: object) -> None:
        if not self.received:
            for number, previous in self._previous.items():
                signal.signal(number, signal.SIG_DFL if previous is None else previous)

    def _record(self, number: int, frame: object) -> None:
        first = not self.received
        name = signal.Signals(number).name
        self.received.append(name)
        self.suite.halted = getattr(self.suite, "halted", "") or f"stopped by {name}"
        if first and not self._cleaning:
            raise KeyboardInterrupt(name)

    def begin_cleanup(self) -> bool:
        """From here on no signal raises. True when one had already been received."""
        self._cleaning = True
        return bool(self.received)


@contextmanager
def keeping_the_stop(suite: Suite) -> Iterator[None]:
    """An error raised while a stopped block unwinds would replace ``KeyboardInterrupt``:
    pytest would count a failure and start the next paid case. Raise the stop again."""
    try:
        yield
    except BaseException as exc:
        if getattr(suite, "signals", None) and not isinstance(exc, KeyboardInterrupt):
            raise KeyboardInterrupt from exc
        raise


def print_unresolved(report: CleanupReport) -> None:
    for line in report.unresolved_lines():
        _say(line)


def _write_pid(evidence: Path) -> None:
    """``run.pid``: the pytest process to stop, and its start time to check it by."""
    started = subprocess.run(
        ["ps", "-o", "lstart=", "-p", str(os.getpid())],
        capture_output=True,
        text=True,
        check=False,
    ).stdout.strip()
    (evidence / "run.pid").write_text(f"{os.getpid()}\n{started}\n", encoding="utf-8")


def guarded(suite: Suite) -> Iterator[Suite]:
    """The whole lifetime of a suite: signals handled before the first create call, then
    setup, the cases, and cleanup whatever happened.

    After cleanup it raises ``CleanupFailed`` for an unresolved resource or a signal that came
    during cleanup, but never over an error already on its way or an earlier stop signal.
    """
    with StopSignals(suite) as stop:
        stopped_before = False
        try:
            try:
                suite.evidence.mkdir(parents=True, exist_ok=True)
                _write_pid(suite.evidence)
                with keeping_the_stop(suite):
                    suite.setup()
                yield suite
            finally:
                stopped_before = stop.begin_cleanup()
        finally:
            report = suite.teardown()
            if stop.received:
                # pytest drops the output it captured when KeyboardInterrupt leaves it
                atexit.register(print_unresolved, report)
        if not stopped_before and (stop.received or report.unresolved):
            raise CleanupFailed(
                "\n".join(report.unresolved_lines()) or "a stop signal during cleanup"
            )
