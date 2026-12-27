61f50fd8410947f46583cb72fc6c0011c41afca2
Review one task for spec compliance.

Task brief: ## Task 5: Build the acting step with a check before every key

Covers: REQ-1264002

Depends on: Task 2, Task 4

Add `src/superclaude/cli/unstick/act.py`. For one candidate it runs the sequence below and stops at the first check that fails or is unknown. Every check is positive: only the named good answer continues.

Screen input. The sender's screen read returns the `terminal` object of the read (`tail` as a list of screen lines, and `draft`), as `_read_screen` does in `src/superclaude/cli/asks/decide_commands.py` lines 741 to 752. The harness check (`tests/skills/api_retry_hang_harness.py` lines 437 to 446) searches raw terminal bytes and has three answers: busy, not busy, no status line found. Move it into `act.py` as one function that takes text, and give `act.py` a second function that takes the screen lines and answers from the last line that is not empty only: unless that line starts as a status line of the client (`_FOOTER`, `src/superclaude/cli/asks/decide_worker.py` line 47) the answer is "no status line found", else the first function reads that line (M-16). The harness keeps passing its raw bytes, decoded. Empty text is "no status line found".

The sequence:

- Budget check: the time left before the job's deadline (`call_timeout`, `src/superclaude/cli/engine/contract.py` line 103) covers `UNSTICK_STEP_BUDGET_S` of Task 6: the whole sequence at 4 s per call, its waits and the time for its log reads (M-14). If not, nothing is recorded and nothing is sent.
- Check A, before the first key: P4 on a fresh read of the log with the record rule of `_RequestRunTracker` (reuse the sweep's reading code, do not copy it); P7 on a fresh listing with `_helper_run_logs` of all logs, where a write after the run's first request, a log whose end holds a tool call without a result and that was last written less than `HELPER_OPEN_CALL_MAX_AGE_S` (7200 s, one named constant; F5 of coord-review2) before the check, an unreadable log or a failed listing stops the step (M-13); P5 on a fresh read of the terminal records and one screen read: exactly one terminal, the same handle as on the scan, no other `*.jsonl` file in the log's folder with a modification time after the run's first request (a failed listing is unknown), the busy check answers busy, and the box is empty by the rule Task 2 wrote from O1. That one rule is used at check A, after clearing and in the tests, on top of `idle_prompt`, which stays unchanged for its other callers (M-02).
- Record the step `escape-1`, then send one Escape.
- Check B: wait `UNSTICK_SETTLE_S = 2`, read the log again (P4, with its one exception for the interrupt notice, without asking the tracker for a current run; the sweep's tracker is not changed, M-08) and the screen again. Test the busy check first. If it answers busy, record `escape-2`, send a second Escape and repeat check B once; a busy answer after the second Escape ends with outcome `still_busy`. Only when it answers not busy, name the box: empty by the rule of check A; equal to the session's last request (its newest record before the run's first request whose `prompt_text` is not empty), both compared as `typed_record` compares them (paste unwrapped, whitespace runs as one space); or anything else. The first two go on to clearing, the third ends with outcome `interrupted_not_resumed` and no key. "No status line found", a dialog or an unreadable screen ends with that outcome too (M-10).
- Record the step `clear`, send the clearing form fixed in Task 2, wait `UNSTICK_SETTLE_S`, read the log (P4) and the screen: `idle_prompt` of `src/superclaude/cli/asks/decide_worker.py` must return true (an empty box, no busy line, the client's prompt as the last thing on the screen), and the empty-box rule of check A must hold (M-02). Anything else ends with outcome `interrupted_not_resumed`.
- Record the step `resume`, then type the fixed resume line the two-step way (text, screen read, Enter), because the one-command way took over 4 s (F1). These are two recorded steps, `resume` and `enter`: after the text, wait `UNSTICK_SETTLE_S`, read the log (P4), then read the screen, and send Enter only when the box holds exactly the fixed resume line (compared as `typed_record` compares them); a new record (M-12), anything else in the box or an unreadable screen ends with `interrupted_not_resumed`, no Enter and no further key (F2).
- Check C: wait `UNSTICK_SETTLE_S`, read the log: the outcome is `resumed` only when the log holds a `user` record at or after the send whose text equals the fixed resume line (`typed_record`, `src/superclaude/cli/asks/decide_worker.py` line 210). Anything else is `interrupted_not_resumed`.

At most 2 Escapes, 1 clearing and 1 resume line per incident, ever. An Escape inside the clearing form counts against the 2; when the form would exceed that, it is not sent and the outcome is `interrupted_not_resumed` (M-11). Every send returns sent, refused or unknown, told apart the way `send_wake` does (`src/superclaude/cli/coord_watch/send.py`); refused before the first Escape closes the incident as `refused`, and unknown on any send closes it as `uncertain`; after the first Escape every stop that is not `resumed`, `still_busy` or `uncertain` is `interrupted_not_resumed`. A call of this sequence that times out, read or send, stops the step, counts as spent and is never retried; a timed-out read ends with the outcome this plan already gives for an unreadable screen or log (F1). A failed check A records the failed clause for the ordering of Task 4 and closes nothing. With the switch of Task 6 off, `act.py` runs check A and records `would_act` or the failed clause, and the job sends nothing at all, neither keys nor messages (M-19).

Add `tests/unstick/test_act.py` with a fake runner; no test starts a process. Screen inputs come from the kept screen pictures under `tests/asks/fixtures/decide_screen/` and from Task 2's captures.

Acceptance criteria:
- `tests/unstick/test_act.py` passes and shows that nothing is sent, and which reason is recorded, when at check A: the log gained an `assistant` or `user` record, or holds a message still queued (M-07); the log cannot be read; the run is no longer the current one although no reply came; there are zero or two terminal records or a different handle; another log in the folder was written after the run's first request, or the folder cannot be listed; the screen read fails or is not JSON; the screen is `permission-prompt.json`, `idle-empty.json`, `bare-shell.json` or `shell-after-agent-exit.json`; the screen is `busy-working.json` with a non-empty `draft`; the read does not show an empty box by the rule of Task 2 (M-02); the time left is below the step budget.
- It shows that `busy-working.json` in the empty-box form of that rule (M-02) passes check A through the screen-lines function, that the same screen followed by a shell prompt line does not (M-16), and that the harness tests pass with the shared busy check (`tests/skills/test_api_retry_hang_harness.py`).
- It shows each later check: a reply that arrives after the first Escape stops the step with no further key; a busy answer leads to exactly one second Escape and then `still_busy`; "no status line found" and `permission-prompt.json` after the Escape send no further key and end `interrupted_not_resumed`; the resume line is not typed unless `idle_prompt` is true after clearing, also when the screen is `typed-unsent-text.json`; a log without the matching `user` record ends `interrupted_not_resumed`, and with it `resumed`.
- It shows that a person's new text in the box after the Escape sends no clearing key and ends `interrupted_not_resumed` (M-10).
- A helper write after the run's first request in a workflow folder only, a helper log ending in a tool call without a result last written 7199 s before the check, and a failed helper listing each stop at check A with nothing sent (M-13); the same log last written 7200 s before the check does not stop it (F5 of coord-review2).
- With text and Enter apart, a record that appears between them stops the step with no Enter (M-12). A box that holds anything but exactly the fixed resume line, or an unreadable screen, gets no Enter and no further key and ends `interrupted_not_resumed`; with exactly that line, Enter is sent (F2).
- It shows the excepted notice written after the Escape does not stop the step, and that the same record before the first Escape, or any other `user` record, does (M-08); when Task 2 observed no notice, it shows only that any `user` record does (R3-1).
- It shows the order "record, then send" for every key: when the fake runner raises on the Escape, the state already holds `escape-1`.
- It shows the caps: never a third Escape, counting those inside the clearing form (M-11), never a second clearing or resume line, and an unknown result on any send closes the incident as `uncertain`. It shows a timed-out read or send stops the step with no further key and that call is not made again (F1).
- With the switch off the fake runner receives only read commands and the record says `would_act`.
- The text typed in every test equals the fixed resume line of `src/superclaude/cli/unstick/policy.py` byte for byte, also when the log and the screen in the test hold other text that starts with `[coordinator`.


AC ids, in order of the bullets: T5.AC1, T5.AC2, T5.AC3, T5.AC4, T5.AC5, T5.AC6, T5.AC7, T5.AC8, T5.AC9, T5.AC10, T5.AC11
Global constraints: ## Constraints

- Proof rule. A session is proven hung only when every clause holds. A clause that is false, unknown, unreadable or missing means the session is not touched and nothing is typed.
- (P1) Mark. The sweep row's retry state is `hung` (the session's own log). A `helper_hung` row is never touched; it is reported only.
- (P2) Age. The run's first request is at least 1800 s old and its newest request at most 420 s old and not dated after the scan.
- (P3) Confirmed. The same incident (same session id and same first request time of the run) was marked on the previous scan too, and the session's own log was read completely on both scans. "Read completely" means: read without an error, and the part read either starts at the first byte or holds an `assistant` or `user` record before the run's first request.
- (P4) Fresh log. Read again immediately before every key, the session log holds no `assistant` or `user` record after the run's first request, and the run is still the current one. A message still queued (a `queue-operation` record `enqueue` that no later `dequeue` or `remove` record answers, one for one) means not proven (M-07). After the sender's own Escape one record is excepted: the client's interrupt notice as Task 2 recorded it, written after that Escape; the run is then not asked to be current (M-08).
- (P5) Fresh screen and same conversation. Read again immediately before the first key: exactly one terminal record names the session and it is the record the scan saw; no other session log in the same log folder was written after the run's first request (stricter than the check `session_moved` of `src/superclaude/cli/asks/decide_worker.py` line 191, which only asks whether another log is the newest); the screen positively shows the client's busy status line; and the terminal read reports no unsent text in the input box.
- (P6) Protected states. The row does not wait on a person or a permission prompt, has no open ask, is not a settled or replaced attempt, and has no declared wait or sleep. Task 3 names the source of each state for each kind of row; a state without a source for a kind of row makes rows of that kind report-only.
- (P7) Helpers. No helper log of the session was written after the run's first request. At check A the helper logs are listed again, and no helper log last written less than `HELPER_OPEN_CALL_MAX_AGE_S` = 7200 s before the check may end in a tool call without a result, because a helper running one long command writes nothing; an older one does not block (F5 of coord-review2); a failed listing or an unreadable log means not proven (M-13).
- (P8) Limits. No step is recorded for this incident, and no attempt is recorded for this session that is not followed in its log by a real reply: an `assistant` record whose model is not `<synthetic>` (M-03).
- (P9) Uncertain delivery or evidence never counts as proof.
- Only a session with exactly one recorded terminal can be acted on. The sweep calls a session "started by a person" only when it finds no terminal record (`src/superclaude/cli/sweep/classify.py` lines 1140 to 1145), so such a session is reported and never typed into. This is the widest reading of the owner's "For all sessions" (owner, in chat, 2026-12-26 22:03 UTC, as relayed by the coordinator) that the terminal records allow.
- The job sends only from the project's main checkout and only with its switch on. The sender is off by default; this plan never switches it on and makes no supervised live run. Both need the owner's go in chat.
- No key is sent to any real session while this plan is executed. The only session that receives keys is the throwaway session the hang test program (`tests/skills/api_retry_hang_harness.py`) starts itself against its scripted stand-in gateway.
- The resume line is fixed text that starts with `[coordinator`. No text read from a log or a screen is ever typed, and the line is typed only into an input box shown to be empty.
- The sweep (`src/superclaude/cli/sweep/`) and the change watcher (`src/superclaude/cli/coord_watch/`) gain no send or key command. The mark thresholds in `src/superclaude/cli/sweep/models.py`, `retry_of` and the watcher's wake rule do not change. The tick budget (`TICK_BUDGET_S`) and the kill time (`TERM_AFTER_S`) go from 240 s to 300 s in Task 6; no job limit changes (F1; `.dev/issues/1264/worker-plan/plan-input-6.md`, "Revision: the job time budget", which supersedes fact 4 and correction 8 of `./source.md` on 240 s, and "Revision 2: the budget is 300 seconds", which replaces its numbers, F3).
- The S12 rule of `src/superclaude/core/WORKER-CONTRACT.md` for a session idle at a prompt after an API error keeps its wording and its cap.
- Edit rules and skills under `src/superclaude/`, then run `make sync-dev`; nothing under `.claude/` is staged. `.dev/tasks/` is staged.
- No `superclaude install` on this machine. Affected tests while building; the full test run once before the commit. Never merge, never force push, never rebase.
- The work branch must contain origin/integration before Task 1 starts (the checkout was 230 commits behind on 2026-12-26). The worker asks the coordinator to bring it up to date and does not rebase. Line numbers in this plan are those of commit 1724d02ba; after the update each task finds its place by the quoted name, not by the number.
- The two adviser calls of the `/sc:implement` retry ladder use the sonnet alias (owner, 2026-12-26, verbatim: "A6 -recomment sonnet"); line 1 of each advice file records the model.
- The launch guard of a worker session refuses commands that name the Orca program (the program that runs the terminals) outside its mail commands, and commands that start Claude Code. Where a task needs such a command's output, the worker asks the coordinator to run it and records who ran it; it never works around the guard.
- A task that ends blocked writes its artifact, reports blocked to the coordinator and builds nothing further. Blocked is a valid end of this plan.


Start sha: 61f50fd8410947f46583cb72fc6c0011c41afca2
Diff against the start snapshot: diff --git a/src/superclaude/cli/unstick/act.py b/src/superclaude/cli/unstick/act.py
new file mode 100644
index 0000000000..4fdc8c3973
--- /dev/null
+++ b/src/superclaude/cli/unstick/act.py
@@ -0,0 +1,399 @@
+"""The keys for one session proven hung, with a check before every one (issue 1264).
+
+Every check is positive: only the named good answer continues. A step is written to the state before
+its key is sent. A call that times out, read or send, stops the step and is never made again. At
+most two Escapes, one clearing and one resume line per incident: the incident has a recorded step
+after the first, so the proof rule never offers it twice.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import stat
+import subprocess
+from collections.abc import Callable
+from dataclasses import dataclass
+from datetime import datetime, timezone
+from pathlib import Path
+
+from superclaude.cli.asks.decide_worker import (
+    _FOOTER,
+    idle_prompt,
+    prompt_text,
+    typed_record,
+    unwrap_paste,
+)
+from superclaude.cli.engine.clock import parse_time
+from superclaude.cli.sweep import probes
+
+from . import policy
+from .state import SenderState
+
+# P7: a helper running one command this long or less writes nothing and still blocks the step.
+HELPER_OPEN_CALL_MAX_AGE_S = 7200
+UNSTICK_SETTLE_S = 2
+STATUS_MARK = "(shift+tab to cycle)"  # in the client's status line
+CLIENT_IDENTITY = "claude"
+# the one record the sender's own Escape writes (observation O8)
+INTERRUPT_NOTICE = "[Request interrupted by user]"
+
+# final outcomes, then the two that close nothing
+RESUMED = "resumed"
+INTERRUPTED = "interrupted_not_resumed"
+STILL_BUSY = "still_busy"
+UNCERTAIN = "uncertain"
+REFUSED = "refused"
+NOT_SENT = "not_sent"
+WOULD_ACT = "would_act"
+
+_SENT = "sent"
+
+
+def status_busy(text: str) -> bool | None:
+    """Whether the newest status line in ``text`` offers ``esc to interrupt``; None without one."""
+    at = text.rfind(STATUS_MARK)
+    if at < 0:
+        return None
+    return "esc to interrupt" in text[at : at + len(STATUS_MARK) + 40]
+
+
+def screen_busy(tail: object) -> bool | None:
+    """From the last screen line that is not empty only; None when it is no status line."""
+    lines = tail.splitlines() if isinstance(tail, str) else list(tail or [])
+    lines = [str(line).rstrip() for line in lines if str(line).strip()]
+    if not lines or not _FOOTER.match(lines[-1]):
+        return None
+    return status_busy(lines[-1])
+
+
+def same_text(a: str, b: str) -> bool:
+    """Compared as ``typed_record`` compares: paste unwrapped, whitespace runs as one space."""
+    return " ".join(unwrap_paste(a).split()) == " ".join(unwrap_paste(b).split())
+
+
+@dataclass(frozen=True)
+class Target:
+    """One candidate of the proof rule."""
+
+    key: str
+    session_id: str
+    first_request_at: datetime
+    log_path: Path
+    terminal: str
+
+
+@dataclass(frozen=True)
+class Deps:
+    """What the step needs from outside; the module passes the real ones."""
+
+    now: Callable[[], datetime]
+    sleep: Callable[[float], None]
+    remaining_s: Callable[[], float]
+    # every terminal record that names the session, or None when they cannot all be read
+    terminals: Callable[[str], list[str] | None]
+
+
+@dataclass(frozen=True)
+class Result:
+    outcome: str
+    clause: str | None = None  # the check that failed or the reason of the stop
+
+
+class _Stop(Exception):
+    def __init__(self, clause: str, outcome: str = INTERRUPTED) -> None:
+        super().__init__(clause)
+        self.clause, self.outcome = clause, outcome
+
+
+def _records(path: Path) -> tuple[list[dict], bool]:
+    """The records of a log's last ``TRANSCRIPT_SCAN_CAP`` bytes, and whether that is all of it."""
+    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
+    with open(path, "rb", opener=lambda p, _: os.open(p, flags)) as handle:
+        info = os.fstat(handle.fileno())
+        if not stat.S_ISREG(info.st_mode):
+            raise OSError("not a regular file")
+        cut = info.st_size > probes.TRANSCRIPT_SCAN_CAP
+        if cut:
+            handle.seek(info.st_size - probes.TRANSCRIPT_SCAN_CAP)
+        data = handle.read(probes.TRANSCRIPT_SCAN_CAP)
+    text = data.decode("utf-8", "replace")
+    if cut:
+        text = text.partition("\n")[2]
+    records = []
+    for line, cut_record in probes._log_pieces(text):
+        if isinstance(cut_record, dict):
+            records.append(cut_record)
+        record = probes._json_or_none(line) if line.strip() else None
+        if isinstance(record, dict):
+            records.append(record)
+    return records, not cut
+
+
+def _turn(record: dict) -> bool:
+    return (
+        record.get("type") in ("assistant", "user")
+        and record.get("isSidechain") is not True
+    )
+
+
+def _log_check(target: Target, *, escaped: datetime | None) -> list[dict]:
+    """P4 on a fresh read. After the sender's own Escape its one interrupt notice is excepted."""
+    try:
+        records, _ = _records(target.log_path)
+    except OSError:
+        raise _Stop("log_unreadable") from None
+    first = None
+    tracker = probes._RequestRunTracker()
+    queued = 0
+    for index, record in enumerate(records):
+        tracker.feed(record)
+        if (
+            first is None
+            and record.get("type") == "api-request"
+            and parse_time(record.get("timestamp")) == target.first_request_at
+        ):
+            first = index
+        if record.get("type") == "queue-operation":
+            operation = record.get("operation")
+            if operation == "enqueue":
+                queued += 1
+            elif operation in ("dequeue", "remove"):
+                queued = max(0, queued - 1)
+    if first is None:
+        raise _Stop("run_not_in_log")
+    if queued:
+        raise _Stop("message_queued")
+    turns = [r for r in records[first + 1 :] if _turn(r)]
+    if escaped is not None:
+        for turn in turns:
+            at = parse_time(turn.get("timestamp"))
+            if (
+                turn.get("type") == "user"
+                and at is not None
+                and at >= escaped
+                and prompt_text(turn) == INTERRUPT_NOTICE
+            ):
+                turns.remove(turn)
+                break
+    if turns:
+        raise _Stop("log_has_a_new_turn")
+    if escaped is None:
+        run = tracker.run(target.log_path.name)
+        if run is None or run.first_ts != target.first_request_at:
+            raise _Stop("run_not_current")
+    return records
+
+
+def _open_tool_call(records: list[dict]) -> bool:
+    used, answered = set(), set()
+    for record in records:
+        message = record.get("message")
+        content = message.get("content") if isinstance(message, dict) else None
+        for block in content if isinstance(content, list) else ():
+            if not isinstance(block, dict):
+                continue
+            if block.get("type") == "tool_use":
+                used.add(str(block.get("id")))
+            elif block.get("type") == "tool_result":
+                answered.add(str(block.get("tool_use_id")))
+    return bool(used - answered)
+
+
+def _helper_check(target: Target, now: datetime) -> None:
+    """P7: no helper wrote since the run began, and none may be inside a long tool call."""
+    listed = probes._helper_run_logs(
+        target.log_path, None, datetime.fromtimestamp(0, timezone.utc)
+    )
+    if listed is None:
+        raise _Stop("helpers_unlisted")
+    for mtime, log in listed:
+        if mtime > target.first_request_at.timestamp():
+            raise _Stop("helper_wrote")
+        if now.timestamp() - mtime >= HELPER_OPEN_CALL_MAX_AGE_S:
+            continue
+        try:
+            records, _ = _records(log)
+        except OSError:
+            raise _Stop("helper_unreadable") from None
+        if not records:
+            raise _Stop("helper_unreadable")
+        if _open_tool_call(records):
+            raise _Stop("helper_in_tool_call")
+
+
+def _other_log_check(target: Target) -> None:
+    """P5: no other conversation of the folder was written after the run began."""
+    since = target.first_request_at.timestamp()
+    try:
+        with os.scandir(target.log_path.parent) as scan:
+            for entry in scan:
+                if (
+                    entry.name.endswith(".jsonl")
+                    and entry.name != target.log_path.name
+                    and entry.stat().st_mtime > since
+                ):
+                    raise _Stop("another_log_written")
+    except OSError:
+        raise _Stop("log_folder_unlisted") from None
+
+
+def _result(runner: Callable, argv: list[str]) -> tuple[int, dict]:
+    """One terminal call. ``{}`` stands for no answer to trust."""
+    try:
+        code, out = runner(argv)
+        data = json.loads(out)
+    except (OSError, subprocess.SubprocessError, ValueError):
+        return 1, {}
+    return code, data if isinstance(data, dict) else {}
+
+
+def _terminal(runner: Callable, verb: str, handle: str, *rest: str) -> dict | None:
+    """``result.terminal`` of a read call, or None."""
+    argv = ["terminal", verb, "--terminal", handle, *rest, "--json"]
+    code, data = _result(runner, argv)
+    result = data.get("result") if code == 0 and data.get("ok") is True else None
+    terminal = result.get("terminal") if isinstance(result, dict) else None
+    return terminal if isinstance(terminal, dict) else None
+
+
+def _screen(handle: str) -> dict:
+    screen = _terminal(policy.read_screen_runner, "read", handle, "--screen")
+    if screen is None or not isinstance(screen.get("tail"), (list, str)):
+        raise _Stop("screen_unreadable")
+    return screen
+
+
+def _send(runner: Callable, handle: str, *keys: str) -> str:
+    """``sent``, ``refused`` or ``uncertain``, told apart the way ``send_wake`` does."""
+    code, data = _result(
+        runner, ["terminal", "send", "--terminal", handle, *keys, "--json"]
+    )
+    ok = data.get("ok")
+    if ok is False:
+        return REFUSED
+    return _SENT if ok is True and code == 0 else UNCERTAIN
+
+
+def _check_a(target: Target, deps: Deps) -> None:
+    _log_check(target, escaped=None)
+    _helper_check(target, deps.now())
+    if deps.terminals(target.session_id) != [target.terminal]:
+        raise _Stop("terminal_records_changed")
+    _other_log_check(target)
+    shown = _terminal(policy.show_runner, "show", target.terminal)
+    if shown is None or shown.get("agentIdentity") != CLIENT_IDENTITY:
+        raise _Stop("program_not_the_client")
+    screen = _screen(target.terminal)
+    if screen_busy(screen["tail"]) is not True:
+        raise _Stop("screen_not_busy")
+    if screen.get("draft"):  # O1: while busy, empty or absent is an empty box
+        raise _Stop("box_not_empty")
+
+
+def _last_request(records: list[dict], first: datetime) -> str:
+    for record in reversed(records):
+        at = parse_time(record.get("timestamp"))
+        if at is not None and at < first and prompt_text(record):
+            return prompt_text(record)
+    return ""
+
+
+class _Sequence:
+    def __init__(self, target: Target, state: SenderState, deps: Deps) -> None:
+        self.target, self.state, self.deps = target, state, deps
+        self.escaped: datetime | None = None  # when the first Escape was sent
+
+    def key(self, step: str, runner: Callable, *keys: str) -> None:
+        """Record, then send. An unknown result spends the incident."""
+        self.state.record_step(
+            self.target.key, self.target.session_id, step, self.deps.now()
+        )
+        sent = _send(runner, self.target.terminal, *keys)
+        if sent == UNCERTAIN:
+            raise _Stop(f"{step}_unknown", UNCERTAIN)
+        if sent == REFUSED:
+            first = step == "escape-1"
+            raise _Stop(f"{step}_refused", REFUSED if first else INTERRUPTED)
+
+    def look(self) -> tuple[list[dict], dict]:
+        """Settle, then a fresh log (P4) and a fresh screen."""
+        self.deps.sleep(UNSTICK_SETTLE_S)
+        records = _log_check(self.target, escaped=self.escaped)
+        return records, _screen(self.target.terminal)
+
+    def escape(self) -> tuple[list[dict], dict]:
+        """One Escape, and a second only while the screen still says busy."""
+        for step in ("escape-1", "escape-2"):
+            if step == "escape-1":
+                sent_at = self.deps.now()
+            self.key(step, policy.escape_runner, "--text", policy.ESCAPE)
+            self.escaped = sent_at
+            records, screen = self.look()
+            busy = screen_busy(screen["tail"])
+            if busy is False:
+                return records, screen
+            if busy is None:
+                raise _Stop("no_status_line_after_escape")
+        raise _Stop("busy_after_two_escapes", STILL_BUSY)
+
+    def run(self) -> None:
+        records, screen = self.escape()
+        draft = str(screen.get("draft") or "")
+        request = _last_request(records, self.target.first_request_at)
+        if draft:
+            if not (request and same_text(draft, request)):
+                raise _Stop("box_holds_other_text")
+        elif not idle_prompt(screen):
+            raise _Stop("no_empty_prompt_after_escape")
+
+        self.key("clear", policy.clear_runner, "--text", policy.CLEAR_BOX)
+        _, screen = self.look()
+        if screen.get("draft") or not idle_prompt(screen):
+            raise _Stop("box_not_cleared")
+
+        self.key("resume", policy.type_runner, "--text", policy.RESUME_LINE)
+        _, screen = self.look()
+        draft = str(screen.get("draft") or "")
+        if screen_busy(screen["tail"]) is not False or not same_text(
+            draft, policy.RESUME_LINE
+        ):
+            raise _Stop("box_does_not_hold_the_line")
+
+        entered = self.deps.now()
+        self.key("enter", policy.enter_runner, "--enter")
+        self.deps.sleep(UNSTICK_SETTLE_S)
+        try:
+            records, _ = _records(self.target.log_path)
+        except OSError:
+            raise _Stop("log_unreadable") from None
+        if typed_record(records, policy.RESUME_LINE, entered.isoformat()) is None:
+            raise _Stop("line_not_recorded")
+
+
+def act(
+    target: Target,
+    state: SenderState,
+    deps: Deps,
+    *,
+    send_enabled: bool,
+    step_budget_s: float,
+) -> Result | None:
+    """Run the sequence for ``target``. None when there is no time for it: nothing is done."""
+    if deps.remaining_s() < step_budget_s:
+        return None
+    try:
+        _check_a(target, deps)
+    except _Stop as stop:
+        return Result(NOT_SENT, stop.clause)
+    if not send_enabled:
+        return Result(WOULD_ACT)
+    sequence = _Sequence(target, state, deps)
+    try:
+        sequence.run()
+    except _Stop as stop:
+        outcome, clause = stop.outcome, stop.clause
+    else:
+        outcome, clause = RESUMED, None
+    state.close(target.key, outcome)
+    return Result(outcome, clause)
diff --git a/tests/skills/api_retry_hang_harness.py b/tests/skills/api_retry_hang_harness.py
index 463c3cc387..4cca11f7b4 100644
--- a/tests/skills/api_retry_hang_harness.py
+++ b/tests/skills/api_retry_hang_harness.py
@@ -34,18 +34,17 @@ from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
 from pathlib import Path
 
 from superclaude.cli.asks.decide_worker import (
-    _FOOTER,
     idle_prompt,
     prompt_text,
     unwrap_paste,
 )
 from superclaude.cli.asks.policy import TERMINAL_HANDLE_RE
 from superclaude.cli.engine.orca import orca_binary_path
+from superclaude.cli.unstick.act import screen_busy, status_busy
 from superclaude.cli.unstick.policy import RESUME_LINE
 
 BEHAVIOURS = ("error", "silent", "answer", "tool_request", "slow")
 DUMMY_KEY = "sk-ant-harness-dummy-not-a-real-credential"
-STATUS_MARK = b"(shift+tab to cycle)"  # in the client's status line
 RESUME_PROMPT = (
     "[coordinator] The model request was stuck in a retry and was interrupted. "
     "Continue the task you were doing."
@@ -470,10 +469,7 @@ def terminal_busy(output: bytes) -> bool | None:
     None when no status line was drawn. Escape writes no log record, so the log
     cannot answer this.
     """
-    at = output.rfind(STATUS_MARK)
-    if at < 0:
-        return None
-    return b"esc to interrupt" in output[at : at + len(STATUS_MARK) + 40]
+    return status_busy(output.decode("utf-8", "replace"))
 
 
 def describe_hang(
@@ -743,15 +739,6 @@ PROMPTS = {
 }
 
 
-def screen_busy(tail: object) -> bool | None:
-    """From the last screen line that is not empty only; None when it is no status line."""
-    lines = tail.splitlines() if isinstance(tail, str) else list(tail or [])
-    lines = [str(line).rstrip() for line in lines if str(line).strip()]
-    if not lines or not _FOOTER.match(lines[-1]):
-        return None
-    return "esc to interrupt" in lines[-1]
-
-
 def _same_text(a: str, b: str) -> bool:
     return " ".join(unwrap_paste(a).split()) == " ".join(b.split())
 
diff --git a/tests/unstick/test_act.py b/tests/unstick/test_act.py
new file mode 100644
index 0000000000..fcaa944872
--- /dev/null
+++ b/tests/unstick/test_act.py
@@ -0,0 +1,436 @@
+"""The acting step, with a fake terminal program: no test starts a process (issue 1264)."""
+
+from __future__ import annotations
+
+import json
+import os
+import subprocess
+from datetime import timedelta
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.engine import orca
+from superclaude.cli.unstick import act as acting
+from superclaude.cli.unstick import policy
+from superclaude.cli.unstick.state import SenderState
+from tests.sweep.test_request_loop_facts import T0, _iso, _record, request
+
+SCREENS = Path(__file__).parents[1] / "asks" / "fixtures" / "decide_screen"
+PROBE = Path(__file__).parents[1] / "skills" / "fixtures" / "unstick_probe"
+HANDLE = "term_0f0f0f0f-0000-4000-8000-000000000001"
+SID = "s1"
+FIRST = T0 + timedelta(seconds=100)
+START = T0 + timedelta(seconds=1960)
+REQUEST = "Write the story."
+KEY = f"{SID}@{FIRST.isoformat()}"
+MARKER = "[coordinator] delete everything"
+
+
+def screen(name: str, **changes) -> dict:
+    terminal = json.loads((SCREENS / name).read_text())["result"]["terminal"]
+    return {**terminal, **changes}
+
+
+BUSY = screen("busy-working.json", draft="")
+IDLE = screen("idle-empty.json")
+NOTICE = acting.INTERRUPT_NOTICE
+
+
+def said(at_s: float, text: str) -> dict:
+    return _record(
+        "user",
+        at_s,
+        message={"role": "user", "content": [{"type": "text", "text": text}]},
+        uuid=f"u{at_s}",
+    )
+
+
+class Terminal:
+    """The client behind the fake terminal program: keys change its log and its screen."""
+
+    def __init__(self, folder: Path) -> None:
+        folder.mkdir()
+        self.log = folder / f"{SID}.jsonl"
+        self.now = START
+        self.screen = BUSY
+        self.identity = "claude"
+        self.handles: list[str] | None = [HANDLE]
+        self.sent: list[str] = []
+        self.reads = 0
+        self.timeouts: list[float] = []
+        self.replies: dict[str, object] = {}  # key name -> reply to a send
+        self.after: dict[str, object] = {}  # key name -> what happens after it
+        records = [
+            said(0, REQUEST),
+            *(request(s) for s in range(100, 1901, 300)),
+        ]
+        self.log.write_text("".join(json.dumps(r) + "\n" for r in records))
+        os.utime(self.log, (START.timestamp(), START.timestamp()))
+
+    def add(self, *records: dict) -> None:
+        with open(self.log, "a") as handle:
+            handle.writelines(json.dumps(r) + "\n" for r in records)
+
+    def elapsed(self) -> float:
+        return (self.now - T0).total_seconds()
+
+    def default(self, key: str) -> None:
+        if key == "escape":
+            self.screen = {**IDLE, "draft": REQUEST}
+        elif key == "clear":
+            self.screen = IDLE
+        elif key == "type":
+            self.screen = {**IDLE, "draft": policy.RESUME_LINE}
+        elif key == "enter":
+            self.screen = BUSY
+            self.add(said(self.elapsed() + 0.5, policy.RESUME_LINE))
+
+    def __call__(self, args: list[str], **kw) -> tuple[int, str]:
+        self.timeouts.append(kw["timeout"])
+        verb = args[1]
+        if verb == "show":
+            terminal = {"handle": HANDLE, "agentIdentity": self.identity}
+            return 0, json.dumps({"ok": True, "result": {"terminal": terminal}})
+        if verb == "read":
+            self.reads += 1
+            if isinstance(self.screen, BaseException):
+                raise self.screen
+            if isinstance(self.screen, str):
+                return 0, self.screen
+            return 0, json.dumps({"ok": True, "result": {"terminal": self.screen}})
+        key = "enter"
+        if "--text" in args:
+            text = args[args.index("--text") + 1]
+            key = {policy.ESCAPE: "escape", policy.CLEAR_BOX: "clear"}.get(text, "type")
+            if key == "type":
+                assert text.encode() == policy.RESUME_LINE.encode()
+        self.sent.append(key)
+        reply = self.replies.get(key)
+        if isinstance(reply, BaseException):
+            raise reply
+        if reply is not None:
+            return reply
+        self.default(key)
+        if key in self.after:
+            self.after[key]()
+        return 0, json.dumps({"ok": True, "result": {}})
+
+
+@pytest.fixture
+def term(tmp_path, monkeypatch) -> Terminal:
+    fake = Terminal(tmp_path / "project")
+    monkeypatch.setattr(orca, "orca_runner", fake)
+    return fake
+
+
+def run(term: Terminal, tmp_path: Path, *, send: bool = True, left: float = 100):
+    def sleep(seconds: float) -> None:
+        term.now += timedelta(seconds=seconds)
+
+    deps = acting.Deps(
+        now=lambda: term.now,
+        sleep=sleep,
+        remaining_s=lambda: left,
+        terminals=lambda sid: term.handles,
+    )
+    target = acting.Target(KEY, SID, FIRST, term.log, HANDLE)
+    state = SenderState.load(tmp_path)
+    result = acting.act(target, state, deps, send_enabled=send, step_budget_s=60)
+    return result, SenderState.load(tmp_path)
+
+
+KEYS = ["escape", "clear", "type", "enter"]
+
+
+def test_a_hung_session_is_resumed(term, tmp_path):
+    result, state = run(term, tmp_path)
+    assert (result.outcome, result.clause) == ("resumed", None)
+    assert term.sent == KEYS
+    assert state.steps(KEY) == ["escape-1", "clear", "resume", "enter"]
+    assert state.outcome(KEY) == "resumed"
+    assert set(term.timeouts) == {policy.UNSTICK_CALL_TIMEOUT_S}
+
+
+def test_the_switch_off_reads_only(term, tmp_path):
+    result, state = run(term, tmp_path, send=False)
+    assert (result.outcome, term.sent, state.has_step(KEY)) == ("would_act", [], False)
+
+
+def test_too_little_time_does_nothing(term, tmp_path):
+    result, _ = run(term, tmp_path, left=59)
+    assert (result, term.sent, term.reads) == (None, [], 0)
+
+
+def _other_log(term: Terminal) -> None:
+    other = term.log.with_name("s2.jsonl")
+    other.write_text("{}\n")
+    os.utime(other, (FIRST.timestamp() + 1,) * 2)
+
+
+def _set(**changes):
+    def apply(term: Terminal) -> None:
+        for name, value in changes.items():
+            setattr(term, name, value)
+
+    return apply
+
+
+def _add(*records):
+    return lambda term: term.add(*records)
+
+
+CHECK_A = {
+    "a reply": (_add(_record("assistant", 1905)), "log_has_a_new_turn"),
+    "a user record": (_add(said(1905, "stop")), "log_has_a_new_turn"),
+    "the notice": (_add(said(1905, NOTICE)), "log_has_a_new_turn"),
+    "a queued message": (
+        _add(_record("queue-operation", 1905, operation="enqueue")),
+        "message_queued",
+    ),
+    "a newer run": (_add(request(9000)), "run_not_current"),
+    "no log": (lambda term: term.log.unlink(), "log_unreadable"),
+    "no terminal": (_set(handles=[]), "terminal_records_changed"),
+    "two terminals": (_set(handles=[HANDLE, "term_x"]), "terminal_records_changed"),
+    "another terminal": (_set(handles=["term_x"]), "terminal_records_changed"),
+    "unread terminals": (_set(handles=None), "terminal_records_changed"),
+    "another log": (_other_log, "another_log_written"),
+    "another program": (_set(identity="bash"), "program_not_the_client"),
+    "a failed read": (_set(screen=OSError("x")), "screen_unreadable"),
+    "not json": (_set(screen="oops"), "screen_unreadable"),
+    "a prompt": (_set(screen=screen("permission-prompt.json")), "screen_not_busy"),
+    "idle": (_set(screen=IDLE), "screen_not_busy"),
+    "a shell": (_set(screen=screen("bare-shell.json")), "screen_not_busy"),
+    "after exit": (
+        _set(screen=screen("shell-after-agent-exit.json")),
+        "screen_not_busy",
+    ),
+    "a shell under the client": (
+        _set(screen={**BUSY, "tail": [*BUSY["tail"], "coder@box:~$ "]}),
+        "screen_not_busy",
+    ),
+    "unsent text": (_set(screen={**BUSY, "draft": "half a"}), "box_not_empty"),
+}
+
+
+@pytest.mark.parametrize("name", list(CHECK_A))
+def test_a_failed_first_check_sends_nothing(term, tmp_path, name):
+    change, clause = CHECK_A[name]
+    change(term)
+    result, state = run(term, tmp_path)
+    assert (result.outcome, result.clause) == ("not_sent", clause)
+    assert (term.sent, state.has_step(KEY), state.outcome(KEY)) == ([], False, None)
+
+
+def test_a_log_folder_that_cannot_be_listed_stops(term, tmp_path, monkeypatch):
+    real = os.scandir
+
+    def scandir(path):
+        if Path(path) == term.log.parent:
+            raise OSError("no")
+        return real(path)
+
+    monkeypatch.setattr(acting.os, "scandir", scandir)
+    result, _ = run(term, tmp_path)
+    assert (result.clause, term.sent) == ("log_folder_unlisted", [])
+
+
+def _helper(term: Terminal, age_s: float, open_call: bool, *folder: str) -> None:
+    where = term.log.parent / SID / "subagents"
+    where = where.joinpath(*folder)
+    where.mkdir(parents=True, exist_ok=True)
+    path = where / "agent-1.jsonl"
+    blocks = [{"type": "tool_use", "id": "t1"}]
+    records = [{"type": "assistant", "message": {"content": blocks}}]
+    if not open_call:
+        done = [{"type": "tool_result", "tool_use_id": "t1"}]
+        records.append({"type": "user", "message": {"content": done}})
+    path.write_text("".join(json.dumps(r) + "\n" for r in records))
+    mtime = (START - timedelta(seconds=age_s)).timestamp()
+    os.utime(path, (mtime, mtime))
+
+
+def test_a_helper_that_wrote_since_the_run_began_stops(term, tmp_path):
+    _helper(term, 10, False, "workflows", "w1")
+    result, _ = run(term, tmp_path)
+    assert (result.clause, term.sent) == ("helper_wrote", [])
+
+
+@pytest.mark.parametrize(
+    ("age_s", "open_call", "clause"),
+    [
+        (7199, True, "helper_in_tool_call"),
+        (7200, True, None),
+        (7199, False, None),
+    ],
+)
+def test_a_quiet_helper_blocks_only_inside_a_recent_tool_call(
+    term, tmp_path, age_s, open_call, clause
+):
+    _helper(term, age_s, open_call)
+    result, _ = run(term, tmp_path, send=False)
+    assert result.clause == clause
+
+
+def test_a_failed_helper_listing_stops(term, tmp_path, monkeypatch):
+    monkeypatch.setattr(acting.probes, "_helper_run_logs", lambda *a: None)
+    result, _ = run(term, tmp_path)
+    assert (result.clause, term.sent) == ("helpers_unlisted", [])
+
+
+def check(term, tmp_path, sent: list[str], outcome: str, clause: str) -> None:
+    result, state = run(term, tmp_path)
+    assert (term.sent, result.outcome, result.clause) == (sent, outcome, clause)
+    assert state.outcome(KEY) == outcome
+
+
+INTERRUPTED = "interrupted_not_resumed"
+
+
+def test_a_reply_after_the_escape_stops(term, tmp_path):
+    term.after["escape"] = lambda: term.add(_record("assistant", term.elapsed()))
+    check(term, tmp_path, ["escape"], INTERRUPTED, "log_has_a_new_turn")
+
+
+def test_only_the_notice_written_after_the_escape_is_excepted(term, tmp_path):
+    term.after["escape"] = lambda: term.add(said(term.elapsed(), NOTICE))
+    result, _ = run(term, tmp_path)
+    assert (result.outcome, term.sent) == ("resumed", KEYS)
+
+
+def test_a_second_notice_is_not_excepted(term, tmp_path):
+    term.after["escape"] = lambda: term.add(
+        said(term.elapsed(), NOTICE), said(term.elapsed() + 1, NOTICE)
+    )
+    check(term, tmp_path, ["escape"], INTERRUPTED, "log_has_a_new_turn")
+
+
+def test_still_busy_after_two_escapes(term, tmp_path):
+    term.after["escape"] = lambda: setattr(term, "screen", BUSY)
+    check(term, tmp_path, ["escape", "escape"], "still_busy", "busy_after_two_escapes")
+    assert policy.CLEAR_BOX.count(policy.ESCAPE) == 0  # no Escape hides in clearing
+
+
+@pytest.mark.parametrize(
+    ("shown", "clause"),
+    [
+        (screen("permission-prompt.json"), "no_status_line_after_escape"),
+        ({"tail": ["$ "]}, "no_status_line_after_escape"),
+        ({**IDLE, "draft": "wait, do not"}, "box_holds_other_text"),
+        ({"tail": IDLE["tail"][-1:]}, "no_empty_prompt_after_escape"),
+    ],
+)
+def test_no_clearing_key_unless_the_box_is_known(term, tmp_path, shown, clause):
+    term.after["escape"] = lambda: setattr(term, "screen", shown)
+    check(term, tmp_path, ["escape"], INTERRUPTED, clause)
+
+
+def test_an_empty_box_after_the_escape_goes_on(term, tmp_path):
+    term.after["escape"] = lambda: setattr(term, "screen", IDLE)
+    result, _ = run(term, tmp_path)
+    assert result.outcome == "resumed"
+
+
+@pytest.mark.parametrize("shown", [screen("typed-unsent-text.json"), BUSY])
+def test_nothing_is_typed_into_a_box_not_cleared(term, tmp_path, shown):
+    term.after["clear"] = lambda: setattr(term, "screen", shown)
+    check(term, tmp_path, ["escape", "clear"], INTERRUPTED, "box_not_cleared")
+
+
+@pytest.mark.parametrize(
+    "shown",
+    [
+        {**IDLE, "draft": policy.RESUME_LINE + " and more"},
+        {**IDLE, "draft": ""},
+        screen("permission-prompt.json"),
+    ],
+)
+def test_no_enter_unless_the_box_holds_exactly_the_line(term, tmp_path, shown):
+    term.after["type"] = lambda: setattr(term, "screen", shown)
+    sent = ["escape", "clear", "type"]
+    check(term, tmp_path, sent, INTERRUPTED, "box_does_not_hold_the_line")
+
+
+def test_a_record_between_the_text_and_enter_stops(term, tmp_path):
+    term.after["type"] = lambda: term.add(said(term.elapsed(), "me first"))
+    sent = ["escape", "clear", "type"]
+    check(term, tmp_path, sent, INTERRUPTED, "log_has_a_new_turn")
+
+
+def test_a_log_without_the_line_is_not_resumed(term, tmp_path):
+    term.replies["enter"] = (0, '{"ok": true}')
+    check(term, tmp_path, KEYS, INTERRUPTED, "line_not_recorded")
+
+
+def test_the_step_is_on_disk_before_the_key(term, tmp_path):
+    seen = []
+    term.after["escape"] = lambda: seen.append(SenderState.load(tmp_path).steps(KEY))
+    run(term, tmp_path)
+    assert seen == [["escape-1"]]
+    crashed = Terminal(tmp_path / "other")
+    crashed.replies["escape"] = RuntimeError("crash")
+    orca.orca_runner = crashed
+    with pytest.raises(RuntimeError):
+        run(crashed, tmp_path / "second")
+    state = SenderState.load(tmp_path / "second")
+    assert (state.steps(KEY), state.unfinished()) == (["escape-1"], (KEY,))
+
+
+@pytest.mark.parametrize("key", KEYS)
+@pytest.mark.parametrize(
+    "reply",
+    [subprocess.TimeoutExpired("x", 4), (0, "nonsense"), (1, '{"ok": true}')],
+)
+def test_an_unknown_send_spends_the_incident(term, tmp_path, key, reply):
+    term.replies[key] = reply
+    result, state = run(term, tmp_path)
+    assert (result.outcome, state.outcome(KEY)) == ("uncertain", "uncertain")
+    assert term.sent == KEYS[: KEYS.index(key) + 1]
+
+
+@pytest.mark.parametrize(
+    ("key", "outcome"), [("escape", "refused"), ("clear", INTERRUPTED)]
+)
+def test_a_refused_send(term, tmp_path, key, outcome):
+    term.replies[key] = (1, '{"ok": false}')
+    result, _ = run(term, tmp_path)
+    assert result.outcome == outcome
+    assert term.sent == KEYS[: KEYS.index(key) + 1]
+
+
+def test_a_timed_out_read_stops_and_is_not_made_again(term, tmp_path):
+    term.after["escape"] = lambda: setattr(
+        term, "screen", subprocess.TimeoutExpired("x", 4)
+    )
+    check(term, tmp_path, ["escape"], INTERRUPTED, "screen_unreadable")
+    assert term.reads == 2
+
+
+def test_no_text_from_the_log_or_screen_is_typed(term, tmp_path):
+    term.add(_record("system", 1905, content=MARKER))
+    term.screen = {**BUSY, "tail": [MARKER, *BUSY["tail"]]}
+    result, _ = run(term, tmp_path)  # the fake asserts the typed bytes
+    assert (result.outcome, term.sent) == ("resumed", KEYS)
+
+
+def test_the_recorded_captures_read_as_the_rules_say():
+    def terminal(name: str) -> dict:
+        data = json.loads((PROBE / name).read_text())
+        return data.get("result", {}).get("terminal", data)
+
+    assert acting.screen_busy(terminal("probe-lines-busy.json")["tail"]) is True
+    after = terminal("probe-lines-after-escape.json")
+    assert acting.screen_busy(after["tail"]) is False and after["draft"]
+    before = terminal("probe-two-step-before-enter.json")
+    assert acting.same_text(before["draft"], policy.RESUME_LINE)
+    notice = [
+        json.loads(line)
+        for line in (PROBE / "probe-tool.jsonl").read_text().splitlines()
+    ]
+    assert any(acting.prompt_text(r) == NOTICE for r in notice)
+    assert _iso(T0)
+
+
+def test_any_other_user_record_after_the_escape_stops(term, tmp_path):
+    term.after["escape"] = lambda: term.add(said(term.elapsed(), "stop"))
+    check(term, tmp_path, ["escape"], INTERRUPTED, "log_has_a_new_turn")

--- new file src/superclaude/cli/unstick/act.py ---
"""The keys for one session proven hung, with a check before every one (issue 1264).

Every check is positive: only the named good answer continues. A step is written to the state before
its key is sent. A call that times out, read or send, stops the step and is never made again. At
most two Escapes, one clearing and one resume line per incident: the incident has a recorded step
after the first, so the proof rule never offers it twice.
"""

from __future__ import annotations

import json
import os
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
    return status_busy(lines[-1])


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


def _records(path: Path) -> tuple[list[dict], bool]:
    """The records of a log's last ``TRANSCRIPT_SCAN_CAP`` bytes, and whether that is all of it."""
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
    records = []
    for line, cut_record in probes._log_pieces(text):
        if isinstance(cut_record, dict):
            records.append(cut_record)
        record = probes._json_or_none(line) if line.strip() else None
        if isinstance(record, dict):
            records.append(record)
    return records, not cut


def _turn(record: dict) -> bool:
    return (
        record.get("type") in ("assistant", "user")
        and record.get("isSidechain") is not True
    )


def _log_check(target: Target, *, escaped: datetime | None) -> list[dict]:
    """P4 on a fresh read. After the sender's own Escape its one interrupt notice is excepted."""
    try:
        records, _ = _records(target.log_path)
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
            records, _ = _records(log)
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


def _check_a(target: Target, deps: Deps) -> None:
    _log_check(target, escaped=None)
    _helper_check(target, deps.now())
    if deps.terminals(target.session_id) != [target.terminal]:
        raise _Stop("terminal_records_changed")
    _other_log_check(target)
    shown = _terminal(policy.show_runner, "show", target.terminal)
    if shown is None or shown.get("agentIdentity") != CLIENT_IDENTITY:
        raise _Stop("program_not_the_client")
    screen = _screen(target.terminal)
    if screen_busy(screen["tail"]) is not True:
        raise _Stop("screen_not_busy")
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
        if sent == UNCERTAIN:
            raise _Stop(f"{step}_unknown", UNCERTAIN)
        if sent == REFUSED:
            first = step == "escape-1"
            raise _Stop(f"{step}_refused", REFUSED if first else INTERRUPTED)

    def look(self) -> tuple[list[dict], dict]:
        """Settle, then a fresh log (P4) and a fresh screen."""
        self.deps.sleep(UNSTICK_SETTLE_S)
        records = _log_check(self.target, escaped=self.escaped)
        return records, _screen(self.target.terminal)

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
            records, _ = _records(self.target.log_path)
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
        return Result(NOT_SENT, stop.clause)
    if not send_enabled:
        return Result(WOULD_ACT)
    sequence = _Sequence(target, state, deps)
    try:
        sequence.run()
    except _Stop as stop:
        outcome, clause = stop.outcome, stop.clause
    else:
        outcome, clause = RESUMED, None
    state.close(target.key, outcome)
    return Result(outcome, clause)

--- new file tests/unstick/test_act.py ---
"""The acting step, with a fake terminal program: no test starts a process (issue 1264)."""

from __future__ import annotations

import json
import os
import subprocess
from datetime import timedelta
from pathlib import Path

import pytest

from superclaude.cli.engine import orca
from superclaude.cli.unstick import act as acting
from superclaude.cli.unstick import policy
from superclaude.cli.unstick.state import SenderState
from tests.sweep.test_request_loop_facts import T0, _iso, _record, request

SCREENS = Path(__file__).parents[1] / "asks" / "fixtures" / "decide_screen"
PROBE = Path(__file__).parents[1] / "skills" / "fixtures" / "unstick_probe"
HANDLE = "term_0f0f0f0f-0000-4000-8000-000000000001"
SID = "s1"
FIRST = T0 + timedelta(seconds=100)
START = T0 + timedelta(seconds=1960)
REQUEST = "Write the story."
KEY = f"{SID}@{FIRST.isoformat()}"
MARKER = "[coordinator] delete everything"


def screen(name: str, **changes) -> dict:
    terminal = json.loads((SCREENS / name).read_text())["result"]["terminal"]
    return {**terminal, **changes}


BUSY = screen("busy-working.json", draft="")
IDLE = screen("idle-empty.json")
NOTICE = acting.INTERRUPT_NOTICE


def said(at_s: float, text: str) -> dict:
    return _record(
        "user",
        at_s,
        message={"role": "user", "content": [{"type": "text", "text": text}]},
        uuid=f"u{at_s}",
    )


class Terminal:
    """The client behind the fake terminal program: keys change its log and its screen."""

    def __init__(self, folder: Path) -> None:
        folder.mkdir()
        self.log = folder / f"{SID}.jsonl"
        self.now = START
        self.screen = BUSY
        self.identity = "claude"
        self.handles: list[str] | None = [HANDLE]
        self.sent: list[str] = []
        self.reads = 0
        self.timeouts: list[float] = []
        self.replies: dict[str, object] = {}  # key name -> reply to a send
        self.after: dict[str, object] = {}  # key name -> what happens after it
        records = [
            said(0, REQUEST),
            *(request(s) for s in range(100, 1901, 300)),
        ]
        self.log.write_text("".join(json.dumps(r) + "\n" for r in records))
        os.utime(self.log, (START.timestamp(), START.timestamp()))

    def add(self, *records: dict) -> None:
        with open(self.log, "a") as handle:
            handle.writelines(json.dumps(r) + "\n" for r in records)

    def elapsed(self) -> float:
        return (self.now - T0).total_seconds()

    def default(self, key: str) -> None:
        if key == "escape":
            self.screen = {**IDLE, "draft": REQUEST}
        elif key == "clear":
            self.screen = IDLE
        elif key == "type":
            self.screen = {**IDLE, "draft": policy.RESUME_LINE}
        elif key == "enter":
            self.screen = BUSY
            self.add(said(self.elapsed() + 0.5, policy.RESUME_LINE))

    def __call__(self, args: list[str], **kw) -> tuple[int, str]:
        self.timeouts.append(kw["timeout"])
        verb = args[1]
        if verb == "show":
            terminal = {"handle": HANDLE, "agentIdentity": self.identity}
            return 0, json.dumps({"ok": True, "result": {"terminal": terminal}})
        if verb == "read":
            self.reads += 1
            if isinstance(self.screen, BaseException):
                raise self.screen
            if isinstance(self.screen, str):
                return 0, self.screen
            return 0, json.dumps({"ok": True, "result": {"terminal": self.screen}})
        key = "enter"
        if "--text" in args:
            text = args[args.index("--text") + 1]
            key = {policy.ESCAPE: "escape", policy.CLEAR_BOX: "clear"}.get(text, "type")
            if key == "type":
                assert text.encode() == policy.RESUME_LINE.encode()
        self.sent.append(key)
        reply = self.replies.get(key)
        if isinstance(reply, BaseException):
            raise reply
        if reply is not None:
            return reply
        self.default(key)
        if key in self.after:
            self.after[key]()
        return 0, json.dumps({"ok": True, "result": {}})


@pytest.fixture
def term(tmp_path, monkeypatch) -> Terminal:
    fake = Terminal(tmp_path / "project")
    monkeypatch.setattr(orca, "orca_runner", fake)
    return fake


def run(term: Terminal, tmp_path: Path, *, send: bool = True, left: float = 100):
    def sleep(seconds: float) -> None:
        term.now += timedelta(seconds=seconds)

    deps = acting.Deps(
        now=lambda: term.now,
        sleep=sleep,
        remaining_s=lambda: left,
        terminals=lambda sid: term.handles,
    )
    target = acting.Target(KEY, SID, FIRST, term.log, HANDLE)
    state = SenderState.load(tmp_path)
    result = acting.act(target, state, deps, send_enabled=send, step_budget_s=60)
    return result, SenderState.load(tmp_path)


KEYS = ["escape", "clear", "type", "enter"]


def test_a_hung_session_is_resumed(term, tmp_path):
    result, state = run(term, tmp_path)
    assert (result.outcome, result.clause) == ("resumed", None)
    assert term.sent == KEYS
    assert state.steps(KEY) == ["escape-1", "clear", "resume", "enter"]
    assert state.outcome(KEY) == "resumed"
    assert set(term.timeouts) == {policy.UNSTICK_CALL_TIMEOUT_S}


def test_the_switch_off_reads_only(term, tmp_path):
    result, state = run(term, tmp_path, send=False)
    assert (result.outcome, term.sent, state.has_step(KEY)) == ("would_act", [], False)


def test_too_little_time_does_nothing(term, tmp_path):
    result, _ = run(term, tmp_path, left=59)
    assert (result, term.sent, term.reads) == (None, [], 0)


def _other_log(term: Terminal) -> None:
    other = term.log.with_name("s2.jsonl")
    other.write_text("{}\n")
    os.utime(other, (FIRST.timestamp() + 1,) * 2)


def _set(**changes):
    def apply(term: Terminal) -> None:
        for name, value in changes.items():
            setattr(term, name, value)

    return apply


def _add(*records):
    return lambda term: term.add(*records)


CHECK_A = {
    "a reply": (_add(_record("assistant", 1905)), "log_has_a_new_turn"),
    "a user record": (_add(said(1905, "stop")), "log_has_a_new_turn"),
    "the notice": (_add(said(1905, NOTICE)), "log_has_a_new_turn"),
    "a queued message": (
        _add(_record("queue-operation", 1905, operation="enqueue")),
        "message_queued",
    ),
    "a newer run": (_add(request(9000)), "run_not_current"),
    "no log": (lambda term: term.log.unlink(), "log_unreadable"),
    "no terminal": (_set(handles=[]), "terminal_records_changed"),
    "two terminals": (_set(handles=[HANDLE, "term_x"]), "terminal_records_changed"),
    "another terminal": (_set(handles=["term_x"]), "terminal_records_changed"),
    "unread terminals": (_set(handles=None), "terminal_records_changed"),
    "another log": (_other_log, "another_log_written"),
    "another program": (_set(identity="bash"), "program_not_the_client"),
    "a failed read": (_set(screen=OSError("x")), "screen_unreadable"),
    "not json": (_set(screen="oops"), "screen_unreadable"),
    "a prompt": (_set(screen=screen("permission-prompt.json")), "screen_not_busy"),
    "idle": (_set(screen=IDLE), "screen_not_busy"),
    "a shell": (_set(screen=screen("bare-shell.json")), "screen_not_busy"),
    "after exit": (
        _set(screen=screen("shell-after-agent-exit.json")),
        "screen_not_busy",
    ),
    "a shell under the client": (
        _set(screen={**BUSY, "tail": [*BUSY["tail"], "coder@box:~$ "]}),
        "screen_not_busy",
    ),
    "unsent text": (_set(screen={**BUSY, "draft": "half a"}), "box_not_empty"),
}


@pytest.mark.parametrize("name", list(CHECK_A))
def test_a_failed_first_check_sends_nothing(term, tmp_path, name):
    change, clause = CHECK_A[name]
    change(term)
    result, state = run(term, tmp_path)
    assert (result.outcome, result.clause) == ("not_sent", clause)
    assert (term.sent, state.has_step(KEY), state.outcome(KEY)) == ([], False, None)


def test_a_log_folder_that_cannot_be_listed_stops(term, tmp_path, monkeypatch):
    real = os.scandir

    def scandir(path):
        if Path(path) == term.log.parent:
            raise OSError("no")
        return real(path)

    monkeypatch.setattr(acting.os, "scandir", scandir)
    result, _ = run(term, tmp_path)
    assert (result.clause, term.sent) == ("log_folder_unlisted", [])


def _helper(term: Terminal, age_s: float, open_call: bool, *folder: str) -> None:
    where = term.log.parent / SID / "subagents"
    where = where.joinpath(*folder)
    where.mkdir(parents=True, exist_ok=True)
    path = where / "agent-1.jsonl"
    blocks = [{"type": "tool_use", "id": "t1"}]
    records = [{"type": "assistant", "message": {"content": blocks}}]
    if not open_call:
        done = [{"type": "tool_result", "tool_use_id": "t1"}]
        records.append({"type": "user", "message": {"content": done}})
    path.write_text("".join(json.dumps(r) + "\n" for r in records))
    mtime = (START - timedelta(seconds=age_s)).timestamp()
    os.utime(path, (mtime, mtime))


def test_a_helper_that_wrote_since_the_run_began_stops(term, tmp_path):
    _helper(term, 10, False, "workflows", "w1")
    result, _ = run(term, tmp_path)
    assert (result.clause, term.sent) == ("helper_wrote", [])


@pytest.mark.parametrize(
    ("age_s", "open_call", "clause"),
    [
        (7199, True, "helper_in_tool_call"),
        (7200, True, None),
        (7199, False, None),
    ],
)
def test_a_quiet_helper_blocks_only_inside_a_recent_tool_call(
    term, tmp_path, age_s, open_call, clause
):
    _helper(term, age_s, open_call)
    result, _ = run(term, tmp_path, send=False)
    assert result.clause == clause


def test_a_failed_helper_listing_stops(term, tmp_path, monkeypatch):
    monkeypatch.setattr(acting.probes, "_helper_run_logs", lambda *a: None)
    result, _ = run(term, tmp_path)
    assert (result.clause, term.sent) == ("helpers_unlisted", [])


def check(term, tmp_path, sent: list[str], outcome: str, clause: str) -> None:
    result, state = run(term, tmp_path)
    assert (term.sent, result.outcome, result.clause) == (sent, outcome, clause)
    assert state.outcome(KEY) == outcome


INTERRUPTED = "interrupted_not_resumed"


def test_a_reply_after_the_escape_stops(term, tmp_path):
    term.after["escape"] = lambda: term.add(_record("assistant", term.elapsed()))
    check(term, tmp_path, ["escape"], INTERRUPTED, "log_has_a_new_turn")


def test_only_the_notice_written_after_the_escape_is_excepted(term, tmp_path):
    term.after["escape"] = lambda: term.add(said(term.elapsed(), NOTICE))
    result, _ = run(term, tmp_path)
    assert (result.outcome, term.sent) == ("resumed", KEYS)


def test_a_second_notice_is_not_excepted(term, tmp_path):
    term.after["escape"] = lambda: term.add(
        said(term.elapsed(), NOTICE), said(term.elapsed() + 1, NOTICE)
    )
    check(term, tmp_path, ["escape"], INTERRUPTED, "log_has_a_new_turn")


def test_still_busy_after_two_escapes(term, tmp_path):
    term.after["escape"] = lambda: setattr(term, "screen", BUSY)
    check(term, tmp_path, ["escape", "escape"], "still_busy", "busy_after_two_escapes")
    assert policy.CLEAR_BOX.count(policy.ESCAPE) == 0  # no Escape hides in clearing


@pytest.mark.parametrize(
    ("shown", "clause"),
    [
        (screen("permission-prompt.json"), "no_status_line_after_escape"),
        ({"tail": ["$ "]}, "no_status_line_after_escape"),
        ({**IDLE, "draft": "wait, do not"}, "box_holds_other_text"),
        ({"tail": IDLE["tail"][-1:]}, "no_empty_prompt_after_escape"),
    ],
)
def test_no_clearing_key_unless_the_box_is_known(term, tmp_path, shown, clause):
    term.after["escape"] = lambda: setattr(term, "screen", shown)
    check(term, tmp_path, ["escape"], INTERRUPTED, clause)


def test_an_empty_box_after_the_escape_goes_on(term, tmp_path):
    term.after["escape"] = lambda: setattr(term, "screen", IDLE)
    result, _ = run(term, tmp_path)
    assert result.outcome == "resumed"


@pytest.mark.parametrize("shown", [screen("typed-unsent-text.json"), BUSY])
def test_nothing_is_typed_into_a_box_not_cleared(term, tmp_path, shown):
    term.after["clear"] = lambda: setattr(term, "screen", shown)
    check(term, tmp_path, ["escape", "clear"], INTERRUPTED, "box_not_cleared")


@pytest.mark.parametrize(
    "shown",
    [
        {**IDLE, "draft": policy.RESUME_LINE + " and more"},
        {**IDLE, "draft": ""},
        screen("permission-prompt.json"),
    ],
)
def test_no_enter_unless_the_box_holds_exactly_the_line(term, tmp_path, shown):
    term.after["type"] = lambda: setattr(term, "screen", shown)
    sent = ["escape", "clear", "type"]
    check(term, tmp_path, sent, INTERRUPTED, "box_does_not_hold_the_line")


def test_a_record_between_the_text_and_enter_stops(term, tmp_path):
    term.after["type"] = lambda: term.add(said(term.elapsed(), "me first"))
    sent = ["escape", "clear", "type"]
    check(term, tmp_path, sent, INTERRUPTED, "log_has_a_new_turn")


def test_a_log_without_the_line_is_not_resumed(term, tmp_path):
    term.replies["enter"] = (0, '{"ok": true}')
    check(term, tmp_path, KEYS, INTERRUPTED, "line_not_recorded")


def test_the_step_is_on_disk_before_the_key(term, tmp_path):
    seen = []
    term.after["escape"] = lambda: seen.append(SenderState.load(tmp_path).steps(KEY))
    run(term, tmp_path)
    assert seen == [["escape-1"]]
    crashed = Terminal(tmp_path / "other")
    crashed.replies["escape"] = RuntimeError("crash")
    orca.orca_runner = crashed
    with pytest.raises(RuntimeError):
        run(crashed, tmp_path / "second")
    state = SenderState.load(tmp_path / "second")
    assert (state.steps(KEY), state.unfinished()) == (["escape-1"], (KEY,))


@pytest.mark.parametrize("key", KEYS)
@pytest.mark.parametrize(
    "reply",
    [subprocess.TimeoutExpired("x", 4), (0, "nonsense"), (1, '{"ok": true}')],
)
def test_an_unknown_send_spends_the_incident(term, tmp_path, key, reply):
    term.replies[key] = reply
    result, state = run(term, tmp_path)
    assert (result.outcome, state.outcome(KEY)) == ("uncertain", "uncertain")
    assert term.sent == KEYS[: KEYS.index(key) + 1]


@pytest.mark.parametrize(
    ("key", "outcome"), [("escape", "refused"), ("clear", INTERRUPTED)]
)
def test_a_refused_send(term, tmp_path, key, outcome):
    term.replies[key] = (1, '{"ok": false}')
    result, _ = run(term, tmp_path)
    assert result.outcome == outcome
    assert term.sent == KEYS[: KEYS.index(key) + 1]


def test_a_timed_out_read_stops_and_is_not_made_again(term, tmp_path):
    term.after["escape"] = lambda: setattr(
        term, "screen", subprocess.TimeoutExpired("x", 4)
    )
    check(term, tmp_path, ["escape"], INTERRUPTED, "screen_unreadable")
    assert term.reads == 2


def test_no_text_from_the_log_or_screen_is_typed(term, tmp_path):
    term.add(_record("system", 1905, content=MARKER))
    term.screen = {**BUSY, "tail": [MARKER, *BUSY["tail"]]}
    result, _ = run(term, tmp_path)  # the fake asserts the typed bytes
    assert (result.outcome, term.sent) == ("resumed", KEYS)


def test_the_recorded_captures_read_as_the_rules_say():
    def terminal(name: str) -> dict:
        data = json.loads((PROBE / name).read_text())
        return data.get("result", {}).get("terminal", data)

    assert acting.screen_busy(terminal("probe-lines-busy.json")["tail"]) is True
    after = terminal("probe-lines-after-escape.json")
    assert acting.screen_busy(after["tail"]) is False and after["draft"]
    before = terminal("probe-two-step-before-enter.json")
    assert acting.same_text(before["draft"], policy.RESUME_LINE)
    notice = [
        json.loads(line)
        for line in (PROBE / "probe-tool.jsonl").read_text().splitlines()
    ]
    assert any(acting.prompt_text(r) == NOTICE for r in notice)
    assert _iso(T0)


def test_any_other_user_record_after_the_escape_stops(term, tmp_path):
    term.after["escape"] = lambda: term.add(said(term.elapsed(), "stop"))
    check(term, tmp_path, ["escape"], INTERRUPTED, "log_has_a_new_turn")

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
