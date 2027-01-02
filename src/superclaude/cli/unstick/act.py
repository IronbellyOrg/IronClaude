"""The keys for one session proven hung, with a check before every one (issue 1264).

Every check is positive: only the named good answer continues. A step is written to the state before
its key is sent. A call that times out, read or send, stops the step and is never made again. At
most two Escapes, one clearing and one resume line per incident: the incident has a recorded step
after the first, so the proof rule never offers it twice.
"""

from __future__ import annotations

import bisect
import itertools
import json
import os
import re
import stat
import subprocess
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from superclaude.cli.asks.decide_worker import (
    _FOOTER,
    idle_prompt,
    prompt_text,
    typed_record,
    unwrap_paste,
)
from superclaude.cli.engine.allowlist import ArgvRejected
from superclaude.cli.engine.clock import parse_time
from superclaude.cli.sweep import probes

from . import policy
from .state import SenderState

# P7: a helper running one command this long or less writes nothing and still blocks the step.
HELPER_OPEN_CALL_MAX_AGE_S = 7200
UNSTICK_SETTLE_S = 2
STATUS_MARK = "(shift+tab to cycle)"  # in the client's status line
CLIENT_IDENTITY = "claude"
# the one record the sender's own Escape writes (observation O8)
INTERRUPT_NOTICE = "[Request interrupted by user]"
# A retry wait longer than this is the client waiting on purpose; an assumed limit (the longest
# wait seen: 55 s; an ordered wait of 90 s ends the turn instead).
RETRY_WAIT_MAX_S = 60
# non-empty lines from the bottom in which a countdown is looked for
COUNTDOWN_LINES = 15
_RETRYING = re.compile(r"retrying in\s*", re.IGNORECASE)
_DURATION = re.compile(
    # only "·" or the end may follow, so a number read in part counts as unreadable
    r"(?:(\d+)\s*h\s*)?(?:(\d+)\s*m\s*)?(?:(\d+)\s*s)?(?=\s*(?:·|$))",
    re.IGNORECASE,
)
_SPINNER = re.compile(r"[·✢✳✶✻✽*] ")

# final outcomes, then the two that close nothing
RESUMED = "resumed"
INTERRUPTED = "interrupted_not_resumed"
STILL_BUSY = "still_busy"
UNCERTAIN = "uncertain"
REFUSED = "refused"
NOT_SENT = "not_sent"
WOULD_ACT = "would_act"

_SENT = "sent"


def status_busy(text: str) -> bool | None:
    """Whether the newest status line in ``text`` offers ``esc to interrupt``; None without one."""
    at = text.rfind(STATUS_MARK)
    if at < 0:
        return None
    return "esc to interrupt" in text[at : at + len(STATUS_MARK) + 40]


def screen_busy(tail: object) -> bool | None:
    """From the last screen line that is not empty only; None when it is no status line."""
    lines = tail.splitlines() if isinstance(tail, str) else list(tail or [])
    lines = [str(line).rstrip() for line in lines if str(line).strip()]
    if not lines or not _FOOTER.match(lines[-1]):
        return None
    if status_busy(lines[-1]) is None:
        return None
    return "esc to interrupt" in lines[-1]  # anywhere on the line, however long


def client_waits(tail: object, request_age_s: float) -> bool:
    """Whether the screen shows the client waiting out a long retry time on purpose.

    In the normal screen mode the line starts with a spinner sign and its number counts down,
    so the whole wait is the number plus the age of the newest request. Without the sign (the
    screen-reader mode) the number stands still and is the whole wait. A finished countdown
    reads ``retrying…`` with no number and is not matched. A number that cannot be read counts
    as a long wait.
    """
    lines = tail.splitlines() if isinstance(tail, str) else list(tail or [])
    lines = [" ".join(str(x).split()) for x in lines if str(x).strip()]
    lines = lines[-COUNTDOWN_LINES:]
    starts = list(itertools.accumulate((len(x) + 1 for x in lines), initial=0))
    joined = " ".join(lines)  # a countdown may be wrapped over two lines
    for found in _RETRYING.finditer(joined):
        duration = _DURATION.match(joined, found.end())
        if duration is None or not any(duration.groups()):
            return True
        hours, minutes, seconds = (int(n or 0) for n in duration.groups())
        wait = hours * 3600 + minutes * 60 + seconds
        if wait == 0:
            continue
        at = bisect.bisect_right(starts, found.start()) - 1
        # the line above counts only when the message was wrapped right before "retrying"
        wrapped = at > 0 and lines[at - 1].endswith("·")
        if any(_SPINNER.match(x) for x in lines[at - wrapped : at + 1]):
            wait += request_age_s
        if wait > RETRY_WAIT_MAX_S:
            return True
    return False


def same_text(a: str, b: str) -> bool:
    """Compared as ``typed_record`` compares: paste unwrapped, whitespace runs as one space."""
    return " ".join(unwrap_paste(a).split()) == " ".join(unwrap_paste(b).split())


@dataclass(frozen=True)
class Target:
    """One candidate of the proof rule."""

    key: str
    session_id: str
    first_request_at: datetime
    log_path: Path
    terminal: str


@dataclass(frozen=True)
class Deps:
    """What the step needs from outside; the module passes the real ones."""

    now: Callable[[], datetime]
    sleep: Callable[[float], None]
    remaining_s: Callable[[], float]
    # every terminal record that names the session, or None when they cannot all be read
    terminals: Callable[[str], list[str] | None]


@dataclass(frozen=True)
class Result:
    outcome: str
    clause: str | None = None  # the check that failed or the reason of the stop


class _Stop(Exception):
    def __init__(self, clause: str, outcome: str = INTERRUPTED) -> None:
        super().__init__(clause)
        self.clause, self.outcome = clause, outcome


def _records(path: Path) -> list[dict]:
    """The records of a log's last ``TRANSCRIPT_SCAN_CAP`` bytes, a half-written last line is refused."""
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with open(path, "rb", opener=lambda p, _: os.open(p, flags)) as handle:
        info = os.fstat(handle.fileno())
        if not stat.S_ISREG(info.st_mode):
            raise OSError("not a regular file")
        cut = info.st_size > probes.TRANSCRIPT_SCAN_CAP
        if cut:
            handle.seek(info.st_size - probes.TRANSCRIPT_SCAN_CAP)
        data = handle.read(probes.TRANSCRIPT_SCAN_CAP)
    text = data.decode("utf-8", "replace")
    if cut:
        text = text.partition("\n")[2]
    last = text.rpartition("\n")[2]
    if last.strip() and probes._json_or_none(last) is None:
        raise OSError("a record is still being written")
    records = []
    for line, cut_record in probes._log_pieces(text):
        if isinstance(cut_record, dict):
            records.append(cut_record)
        record = probes._json_or_none(line) if line.strip() else None
        if isinstance(record, dict):
            records.append(record)
    return records


def _turn(record: dict) -> bool:
    return (
        record.get("type") in ("assistant", "user")
        and record.get("isSidechain") is not True
    )


def _log_check(target: Target, *, escaped: datetime | None) -> list[dict]:
    """P4 on a fresh read. After the sender's own Escape its one interrupt notice is excepted."""
    try:
        records = _records(target.log_path)
    except OSError:
        raise _Stop("log_unreadable") from None
    first = None
    tracker = probes._RequestRunTracker()
    queued = 0
    for index, record in enumerate(records):
        tracker.feed(record)
        if (
            first is None
            and record.get("type") == "api-request"
            and parse_time(record.get("timestamp")) == target.first_request_at
        ):
            first = index
        if record.get("type") == "queue-operation":
            operation = record.get("operation")
            if operation == "enqueue":
                queued += 1
            elif operation in ("dequeue", "remove"):
                queued = max(0, queued - 1)
    if first is None:
        raise _Stop("run_not_in_log")
    if queued:
        raise _Stop("message_queued")
    turns = [r for r in records[first + 1 :] if _turn(r)]
    if escaped is not None:
        for turn in turns:
            at = parse_time(turn.get("timestamp"))
            if (
                turn.get("type") == "user"
                and at is not None
                and at >= escaped
                and prompt_text(turn) == INTERRUPT_NOTICE
            ):
                turns.remove(turn)
                break
    if turns:
        raise _Stop("log_has_a_new_turn")
    if escaped is None:
        run = tracker.run(target.log_path.name)
        if run is None or run.first_ts != target.first_request_at:
            raise _Stop("run_not_current")
    return records


def _open_tool_call(records: list[dict]) -> bool:
    used, answered = set(), set()
    for record in records:
        message = record.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        for block in content if isinstance(content, list) else ():
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use":
                used.add(str(block.get("id")))
            elif block.get("type") == "tool_result":
                answered.add(str(block.get("tool_use_id")))
    return bool(used - answered)


def _helper_check(target: Target, now: datetime) -> None:
    """P7: no helper wrote since the run began, and none may be inside a long tool call."""
    listed = probes._helper_run_logs(
        target.log_path, None, datetime.fromtimestamp(0, timezone.utc)
    )
    if listed is None:
        raise _Stop("helpers_unlisted")
    for mtime, log in listed:
        if mtime > target.first_request_at.timestamp():
            raise _Stop("helper_wrote")
        if now.timestamp() - mtime >= HELPER_OPEN_CALL_MAX_AGE_S:
            continue
        try:
            records = _records(log)
        except OSError:
            raise _Stop("helper_unreadable") from None
        if not records:
            raise _Stop("helper_unreadable")
        if _open_tool_call(records):
            raise _Stop("helper_in_tool_call")


def _other_log_check(target: Target) -> None:
    """P5: no other conversation of the folder was written after the run began."""
    since = target.first_request_at.timestamp()
    try:
        with os.scandir(target.log_path.parent) as scan:
            for entry in scan:
                if (
                    entry.name.endswith(".jsonl")
                    and entry.name != target.log_path.name
                    and entry.stat().st_mtime > since
                ):
                    raise _Stop("another_log_written")
    except OSError:
        raise _Stop("log_folder_unlisted") from None


def _result(runner: Callable, argv: list[str]) -> tuple[int, dict]:
    """One terminal call. ``{}`` stands for no answer to trust."""
    try:
        code, out = runner(argv)
        data = json.loads(out)
    except ArgvRejected:
        raise  # a fault in this file, never a failed call
    except (OSError, subprocess.SubprocessError, ValueError):
        return 1, {}
    return code, data if isinstance(data, dict) else {}


def _terminal(runner: Callable, verb: str, handle: str, *rest: str) -> dict | None:
    """``result.terminal`` of a read call, or None."""
    argv = ["terminal", verb, "--terminal", handle, *rest, "--json"]
    code, data = _result(runner, argv)
    result = data.get("result") if code == 0 and data.get("ok") is True else None
    terminal = result.get("terminal") if isinstance(result, dict) else None
    return terminal if isinstance(terminal, dict) else None


def _screen(handle: str) -> dict:
    screen = _terminal(policy.read_screen_runner, "read", handle, "--screen")
    if screen is None or not isinstance(screen.get("tail"), (list, str)):
        raise _Stop("screen_unreadable")
    return screen


def _send(runner: Callable, handle: str, *keys: str) -> str:
    """``sent``, ``refused`` or ``uncertain``, told apart the way ``send_wake`` does."""
    code, data = _result(
        runner, ["terminal", "send", "--terminal", handle, *keys, "--json"]
    )
    ok = data.get("ok")
    if ok is False:
        return REFUSED
    return _SENT if ok is True and code == 0 else UNCERTAIN


def _stamp(path: Path) -> tuple[int, int]:
    try:
        info = os.stat(path)
    except OSError:
        raise _Stop("log_unreadable") from None
    return info.st_size, info.st_mtime_ns


def _log_then_screen(
    target: Target, *, escaped: datetime | None
) -> tuple[list[dict], dict]:
    """The log (P4), then the screen, both current: the screen is read last, so what it shows of
    the box is fresh, and a log written since the log read began stops the step."""
    before = _stamp(target.log_path)
    records = _log_check(target, escaped=escaped)
    screen = _screen(target.terminal)
    if _stamp(target.log_path) != before:
        _log_check(target, escaped=escaped)  # names the reason when there is one
        raise _Stop("log_changed")
    return records, screen


def _check_a(target: Target, deps: Deps) -> None:
    _helper_check(target, deps.now())
    if deps.terminals(target.session_id) != [target.terminal]:
        raise _Stop("terminal_records_changed")
    _other_log_check(target)
    shown = _terminal(policy.show_runner, "show", target.terminal)
    if shown is None or shown.get("agentIdentity") != CLIENT_IDENTITY:
        raise _Stop("program_not_the_client")
    records, screen = _log_then_screen(target, escaped=None)
    if screen_busy(screen["tail"]) is not True:
        raise _Stop("screen_not_busy")
    newest = max(  # the run is in the log (P4), so there is at least one request record
        at
        for r in records
        if r.get("type") == "api-request" and (at := parse_time(r.get("timestamp")))
    )
    if client_waits(screen["tail"], (deps.now() - newest).total_seconds()):
        raise _Stop("client_waits")
    if screen.get("draft"):  # O1: while busy, empty or absent is an empty box
        raise _Stop("box_not_empty")


def _last_request(records: list[dict], first: datetime) -> str:
    for record in reversed(records):
        at = parse_time(record.get("timestamp"))
        if at is not None and at < first and prompt_text(record):
            return prompt_text(record)
    return ""


class _Sequence:
    def __init__(self, target: Target, state: SenderState, deps: Deps) -> None:
        self.target, self.state, self.deps = target, state, deps
        self.escaped: datetime | None = None  # when the first Escape was sent

    def key(self, step: str, runner: Callable, *keys: str) -> None:
        """Record, then send. An unknown result spends the incident."""
        self.state.record_step(
            self.target.key, self.target.session_id, step, self.deps.now()
        )
        sent = _send(runner, self.target.terminal, *keys)
        self.state.step_result(self.target.key, sent)
        if sent == UNCERTAIN:
            raise _Stop(f"{step}_unknown", UNCERTAIN)
        if sent == REFUSED:
            first = step == "escape-1"
            raise _Stop(f"{step}_refused", REFUSED if first else INTERRUPTED)

    def look(self) -> tuple[list[dict], dict]:
        """Settle, then a fresh log (P4) and a fresh screen."""
        self.deps.sleep(UNSTICK_SETTLE_S)
        return _log_then_screen(self.target, escaped=self.escaped)

    def escape(self) -> tuple[list[dict], dict]:
        """One Escape, and a second only while the screen still says busy."""
        for step in ("escape-1", "escape-2"):
            if step == "escape-1":
                sent_at = self.deps.now()
            self.key(step, policy.escape_runner, "--text", policy.ESCAPE)
            self.escaped = sent_at
            records, screen = self.look()
            busy = screen_busy(screen["tail"])
            if busy is False:
                return records, screen
            if busy is None:
                raise _Stop("no_status_line_after_escape")
        raise _Stop("busy_after_two_escapes", STILL_BUSY)

    def run(self) -> None:
        records, screen = self.escape()
        draft = str(screen.get("draft") or "")
        request = _last_request(records, self.target.first_request_at)
        if draft:
            if not (request and same_text(draft, request)):
                raise _Stop("box_holds_other_text")
        elif not idle_prompt(screen):
            raise _Stop("no_empty_prompt_after_escape")

        self.key("clear", policy.clear_runner, "--text", policy.CLEAR_BOX)
        _, screen = self.look()
        if screen.get("draft") or not idle_prompt(screen):
            raise _Stop("box_not_cleared")

        self.key("resume", policy.type_runner, "--text", policy.RESUME_LINE)
        _, screen = self.look()
        draft = str(screen.get("draft") or "")
        if screen_busy(screen["tail"]) is not False or not same_text(
            draft, policy.RESUME_LINE
        ):
            raise _Stop("box_does_not_hold_the_line")

        entered = self.deps.now()
        self.key("enter", policy.enter_runner, "--enter")
        self.deps.sleep(UNSTICK_SETTLE_S)
        try:
            records = _records(self.target.log_path)
        except OSError:
            raise _Stop("log_unreadable") from None
        if typed_record(records, policy.RESUME_LINE, entered.isoformat()) is None:
            raise _Stop("line_not_recorded")


def act(
    target: Target,
    state: SenderState,
    deps: Deps,
    *,
    send_enabled: bool,
    step_budget_s: float,
) -> Result | None:
    """Run the sequence for ``target``. None when there is no time for it: nothing is done."""
    if deps.remaining_s() < step_budget_s:
        return None
    try:
        _check_a(target, deps)
    except _Stop as stop:
        state.set_failed([target.key])
        return Result(NOT_SENT, stop.clause)
    state.set_failed([])
    if not send_enabled:
        return Result(WOULD_ACT)
    sequence = _Sequence(target, state, deps)
    try:
        sequence.run()
    except _Stop as stop:
        outcome, clause = stop.outcome, stop.clause
    else:
        outcome, clause = RESUMED, None
    state.close(target.key, outcome, clause)
    return Result(outcome, clause)
