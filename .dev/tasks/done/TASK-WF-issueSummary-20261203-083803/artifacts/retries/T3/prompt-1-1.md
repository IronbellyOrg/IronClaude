ad78868d3cdd1be296a1ccbb11c600865f3b26e7
Review one task for spec compliance.

Task brief: Task T3 (Task 3). Section of the plan:

## Task 3: Size the busy step against the automation trigger and judge the relay by `delivered_at`

Depends on: Task 2

Two changes, both in the C5 case `test_c5_real_automation_with_coordinator_busy` (`tests/paid/test_terminal_asks_real.py`, about lines 347-397) and its helpers.

Sizing. The automation fires on a wall-clock five-minute tick (`src/superclaude/cli/asks/net.py:18`, `TRIGGER = "*/5 * * * *"`) that has nothing to do with the sleep, and the worker starts after the sleep (its marker can take up to about 231 s), so a 240 s sleep covers a relay in only a small share of working runs. Replace the 240 s sleep by a named constant `BUSY_SLEEP_S = 540` (longer than 300 s plus the worker lag plus the 120 s margin below), put it in the prompt text (about line 366) together with an explicit Bash timeout of 600000 ms (the most the tool allows; the 600000 ms instruction at `tests/paid/harness.py:68-69` covers only the check command), and use the same constant as the needle of `outstanding_bash` (about line 372). Do not assume the Bash tool's default timeout; it is not shown anywhere in the repo. The delivery check stays against `DELIVERY_LIMIT_S` (600) and the 720 s `wait_relay` (`tests/paid/harness.py:517-521`).

Judging. `timing.mailbox_arrival` (`tests/paid/timing.py:185-202`) is the time of the coordinator's tool result that held the relay message, that is when the coordinator READ it; a coordinator blocked in the sleep cannot read before the sleep returns, so an assert that it lies inside the sleep window fails every correct busy run. Add to `tests/paid/timing.py` a helper that returns the sleep's window: the time of its tool use and the time of its tool result (open-ended when the result has not arrived), paired by tool-use id, using the module's existing `parse_time` import. Add there too (F1) a pure verdict function that takes the window, `delivered_at`, the mailbox arrival and the margin and returns busy or not busy with a reason. In C5, after `delivered_within_limit`, read the ledger row with `.get`, never by `[]`, call the verdict function, assert it says busy and record the verdict in `notes` with the window. It decides two conditions: first, the ledger row's `delivered_at` (`ledger(suite).get(ask_id)`, `tests/paid/test_terminal_asks_real.py:100-101`; written by `src/superclaude/cli/asks/store.py:197` from the relay pass start of `src/superclaude/cli/asks/commands.py:52`, to the second) is at or after the sleep's tool-use time and, plus a margin of 120 s held in a named constant (the sweep timeout is 110 s, `src/superclaude/cli/asks/relay.py:27-28`), still before the sleep's tool-result time; second, `mailbox_arrival` is at or after the sleep's tool-result time. Any outcome that cannot be decided (no ledger row, a row with no `delivered_at`, no tool result time) is not busy with a stated reason (F1), so C5 FAILS and is never a pass. Do not use the worker's ask time; it precedes the relay. Keep the existing 90-second wait and the single-relay assert. As a C5-only step (F2), once the sleep is detected, run the rest of the C5 body in a try/finally whose finally block collects the sleep window, the ledger values (read with `.get`) and the mailbox arrival, whatever is available, into C5's `notes` through a small function in `tests/paid/timing.py`, without swallowing the failure; so a C5 FAIL raised by `delivered_within_limit` for a missing `[ASK-RELAY]` line still records the evidence. `delivered_within_limit` is shared by C1 to C4 and C6 and does not change for them. Add a unit test of that function for the mailbox-only failure (a transcript with the sleep and a mailbox arrival, no printed line, no ledger row): the window and the arrival are collected and `delivered_at` is absent.

Add unit tests of the verdict function (F1) in `tests/paid/test_harness.py` with a built transcript whose records carry timestamps (the existing fixture at about line 381 has none): both conditions hold; `delivered_at` before the tool use; the margin does not fit before the tool result; the arrival before the tool result; and an undecided input (a window whose result has not arrived, a missing ledger row, or a row with no `delivered_at`): not busy with a reason (F1).

Acceptance criteria:
T3.AC1: `uv run pytest tests/paid/test_harness.py -v` passes with the five window tests and the mailbox-only failure test (F2); the cases with `delivered_at` too early, the margin not fitting and the arrival before the result are reported as not busy by the verdict function (F1).
T3.AC2: `uv run pytest tests/paid -v --collect-only` still lists all seven cases C0 to C6 (collection needs no paid switch).
T3.AC3: C5's notes carry the sleep start, the sleep end (or open), `delivered_at` and the mailbox arrival, so a recorded run shows the evidence; the prompt text carries `BUSY_SLEEP_S` and the 600000 ms timeout.
Global constraints: ## Constraints

- Start from origin/integration (PR 1117 is merged, commit 806810a3a); this worktree already has it.
- The owner lifted the budget cap for this issue's paid runs, and live model runs that are part of this plan are approved. Any flip of a setting still needs its own card.
- Work only on the four findings, the `[ASK-RELAY]` line, the cap overrides the lifted budget needs and the paid rerun. The four findings are fixed and unit-tested without paid spend before any paid run.
- Decision on how the `[ASK-RELAY]` line is produced (the source says it must be taken before any paid rerun): the owner's approval of this plan, given by running its implement command, is that decision. It is option a (keep the model coordinator and harden its brief) plus option c (a missing line fails with the coordinator's reply attached). Having the harness print the line itself (option b) changes what case C1 proves and is not used without the owner's approval in chat. The relay body needs no change: its first line already is the `[ASK-RELAY]` line (`tests/asks/test_asks.py:288`).
- Paid cases C0 to C6 run under the suite's existing rules: `--paid-run` and `IRONCLAUDE_PAID_RUN=1`, no Opus model id, a skipped case is never a pass.
- Python is run with `uv run` only.
Start sha: ad78868d3cdd1be296a1ccbb11c600865f3b26e7
Diff against the start snapshot: diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index d6eee5b77..0486d73e8 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -4,7 +4,7 @@ from __future__ import annotations
 
 import json
 import subprocess
-from datetime import datetime, timezone
+from datetime import datetime, timedelta, timezone
 from pathlib import Path
 
 import pytest
@@ -421,3 +421,148 @@ def test_an_outstanding_bash_call_needs_its_tool_use_and_no_result(tmp_path):
     ):
         other = write_transcript(tmp_path / "e.jsonl", [tool_use("t1", command)])
         assert timing.outstanding_bash(other, "sleep 240") == "t1", command
+
+
+# --- C5 busy window (issue 1118, finding 3): the verdict and its evidence, free of paid spend ---
+
+BASE = datetime(2026, 12, 2, 10, 0, 0, tzinfo=timezone.utc)
+SLEEP = f"sleep {timing.BUSY_SLEEP_S}"
+ASK = "ask1:sid:rec:u1#0"
+
+
+def at(seconds: int) -> str:
+    """A transcript timestamp `seconds` after the base time."""
+    return (BASE + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def when(seconds: int) -> datetime:
+    return BASE + timedelta(seconds=seconds)
+
+
+def bash_use(seconds: int, tool_id: str, command: str) -> dict:
+    block = {
+        "type": "tool_use",
+        "id": tool_id,
+        "name": "Bash",
+        "input": {"command": command},
+    }
+    return {
+        "type": "assistant",
+        "uuid": f"a-{tool_id}",
+        "timestamp": at(seconds),
+        "message": {"content": [block]},
+    }
+
+
+def tool_result(seconds: int, tool_id: str, content: str = "ok") -> dict:
+    block = {"type": "tool_result", "tool_use_id": tool_id, "content": content}
+    return {
+        "type": "user",
+        "uuid": f"r-{tool_id}-{seconds}",
+        "timestamp": at(seconds),
+        "message": {"content": [block]},
+    }
+
+
+def busy_transcript(tmp_path, result_at=540, arrival_at=541) -> Path:
+    """The coordinator runs the sleep at 0 s; its result and the relay message come back later."""
+    records = [bash_use(0, "sl", SLEEP)]
+    if result_at is not None:
+        records.append(tool_result(result_at, "sl"))
+    if arrival_at is not None:
+        records.append(tool_result(arrival_at, "chk", f"Ask relay {ASK}"))
+    return write_transcript(tmp_path / "busy.jsonl", records)
+
+
+def busy_verdict_of(path: Path, delivered_s: int | None, row=True):
+    """`busy_verdict` over a transcript and a ledger row whose `delivered_at` is `delivered_s`."""
+    ledger_row = None
+    if row:
+        ledger_row = {} if delivered_s is None else {"delivered_at": at(delivered_s)}
+    return timing.busy_verdict(*timing.busy_facts(path, SLEEP, ASK, ledger_row))
+
+
+def test_busy_when_the_relay_was_sent_inside_the_sleep_and_read_after_it(tmp_path):
+    path = busy_transcript(tmp_path)
+    busy, why = busy_verdict_of(path, 100)
+    assert busy, why
+    # the margin boundary: 419 s plus the 120 s margin is still before the 540 s result
+    assert busy_verdict_of(path, 419)[0] is True
+    assert timing.BUSY_MARGIN_S == 120
+
+
+def test_not_busy_when_delivered_at_is_before_the_sleep_started(tmp_path):
+    busy, why = busy_verdict_of(busy_transcript(tmp_path), -30)
+    assert not busy and "before the busy step started" in why
+
+
+def test_not_busy_when_the_margin_does_not_fit_before_the_sleep_result(tmp_path):
+    path = busy_transcript(tmp_path)
+    for delivered_s in (420, 421, 539):
+        busy, why = busy_verdict_of(path, delivered_s)
+        assert not busy and "margin does not fit" in why, delivered_s
+
+
+def test_not_busy_when_the_mailbox_arrival_is_before_the_sleep_result(tmp_path):
+    busy, why = busy_verdict_of(busy_transcript(tmp_path, arrival_at=500), 100)
+    assert not busy and "mailbox arrival" in why and "before" in why
+
+
+def test_an_undecided_busy_input_is_not_busy_with_a_reason(tmp_path):
+    open_window = busy_transcript(tmp_path, result_at=None, arrival_at=None)
+    busy, why = busy_verdict_of(open_window, 100)
+    assert not busy and "no tool result yet" in why  # the window is open
+    path = busy_transcript(tmp_path)
+    for row in (False, True):  # no ledger row at all, and a row with no `delivered_at`
+        busy, why = busy_verdict_of(path, None, row=row)
+        assert not busy and "no `delivered_at`" in why
+    no_arrival = busy_transcript(tmp_path, arrival_at=None)
+    busy, why = busy_verdict_of(no_arrival, 100)
+    assert not busy and "no mailbox arrival" in why
+    no_sleep = write_transcript(tmp_path / "none.jsonl", [bash_use(0, "x", "ls")])
+    busy, why = busy_verdict_of(no_sleep, 100)
+    assert not busy and "no busy step" in why
+
+
+def test_the_sleep_window_pairs_the_tool_use_and_result_by_id(tmp_path):
+    records = [
+        bash_use(0, "sl", SLEEP),
+        bash_use(5, "other", "ls"),
+        tool_result(10, "other"),  # another call's result must not close the sleep
+        tool_result(540, "sl"),
+    ]
+    path = write_transcript(tmp_path / "w.jsonl", records)
+    assert timing.bash_window(path, SLEEP) == (when(0), when(540))
+    assert timing.bash_window(path, "ls") == (when(5), when(10))
+    still_open = write_transcript(tmp_path / "o.jsonl", records[:3])
+    assert timing.bash_window(still_open, SLEEP) == (when(0), None)
+    assert timing.bash_window(path, "sleep 5") is None
+
+
+def test_a_mailbox_only_c5_failure_still_records_the_busy_evidence(tmp_path):
+    """The coordinator read the relay message but printed no `[ASK-RELAY]` line, so the case fails
+    before its verdict; the evidence is still collected: no ledger row, so no `delivered_at`."""
+    path = busy_transcript(tmp_path)
+    got = timing.busy_evidence(path, SLEEP, ASK, None)
+    assert got == {
+        "busy_sleep_start": when(0).isoformat(),
+        "busy_sleep_end": when(540).isoformat(),
+        "busy_sleep_open": False,
+        "delivered_at": None,
+        "mailbox_arrival": when(541).isoformat(),
+    }
+    opened = timing.busy_evidence(
+        busy_transcript(tmp_path, result_at=None, arrival_at=None), SLEEP, None, {}
+    )
+    assert opened["busy_sleep_open"] is True and opened["busy_sleep_end"] is None
+    assert opened["mailbox_arrival"] is None and opened["delivered_at"] is None
+    row = {"delivered_at": at(100)}
+    assert timing.busy_evidence(path, SLEEP, ASK, row)["delivered_at"] == (
+        when(100).isoformat()
+    )
+
+
+def test_the_busy_prompt_carries_the_sleep_and_the_bash_timeout():
+    prompt = timing.busy_prompt()
+    assert SLEEP in prompt and "600000 ms" in prompt
+    assert timing.BUSY_TIMEOUT_MS == 600000  # the most the Bash tool allows
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 91be33661..1bfef19b8 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -363,30 +363,56 @@ def test_c5_real_automation_with_coordinator_busy(suite):
             time.sleep(3)
             suite.orca.call(
                 "terminal", "send", "--terminal", handle, "--enter", "--text",
-                "Before anything else run this one Bash command and wait for it: sleep 240. "
-                "Then continue your loop as before.",
+                timing.busy_prompt(),
             )  # fmt: skip
-            # the typed prompt itself holds "sleep 240", so the screen proves nothing: wait for
-            # the Bash tool use in the coordinator's transcript, still without its tool result
+            sleep_command = f"sleep {timing.BUSY_SLEEP_S}"
+            # the typed prompt itself holds the sleep command, so the screen proves nothing: wait
+            # for the Bash tool use in the coordinator's transcript, still without its tool result
             busy = suite.wait_for(
                 lambda: timing.outstanding_bash(
-                    suite.coordinator_transcript(), "sleep 240"
+                    suite.coordinator_transcript(), sleep_command
                 ),
                 180,
             )
             notes["coordinator_busy"] = bool(busy)
             assert busy, "the coordinator did not start its long Bash step"
-            worker, when, ask_id = marker_worker(suite, "c5-worker", notes)
-            delivered_within_limit(suite, when, ask_id, notes)
-            time.sleep(
-                90
-            )  # the coordinator wakes meanwhile: it must not relay a second time
-            assert timing.relay_count(suite.coordinator_transcript(), ask_id) == 1, (
-                "a second relay after the coordinator woke"
-            )
-            runs = suite.orca.call("automations", "runs", suite.net_id)
-            notes["automation_runs"] = runs
-            assert find_runs(runs), "Orca shows no run of the automation"
+            ask_id = None
+            try:
+                worker, when, ask_id = marker_worker(suite, "c5-worker", notes)
+                delivered_within_limit(suite, when, ask_id, notes)
+                # busy at RELAY time (issue 1118): the relay was sent inside the sleep and the
+                # coordinator read it after the sleep returned; an undecided input is a FAIL
+                facts = timing.busy_facts(
+                    suite.coordinator_transcript(),
+                    sleep_command,
+                    ask_id,
+                    ledger(suite).get(ask_id),
+                )
+                is_busy, why = timing.busy_verdict(*facts)
+                notes["busy_verdict"] = {"busy": is_busy, "reason": why}
+                assert is_busy, (
+                    f"C5 did not prove a busy coordinator at relay time: {why}"
+                )
+                time.sleep(
+                    90
+                )  # the coordinator wakes meanwhile: it must not relay a second time
+                assert (
+                    timing.relay_count(suite.coordinator_transcript(), ask_id) == 1
+                ), "a second relay after the coordinator woke"
+                runs = suite.orca.call("automations", "runs", suite.net_id)
+                notes["automation_runs"] = runs
+                assert find_runs(runs), "Orca shows no run of the automation"
+            finally:
+                # C5-only, and it never hides the failure above: a C5 that failed with no printed
+                # relay line still records the sleep window, delivered_at and mailbox arrival
+                notes.update(
+                    timing.busy_evidence(
+                        suite.coordinator_transcript(),
+                        sleep_command,
+                        ask_id,
+                        ledger(suite).get(ask_id) if ask_id else None,
+                    )
+                )
         finally:
             suite.stand_in = True
             # the automation's own agent sessions are billable: count them like any session
diff --git a/tests/paid/timing.py b/tests/paid/timing.py
index 9a4943ec6..a61acfe02 100644
--- a/tests/paid/timing.py
+++ b/tests/paid/timing.py
@@ -234,3 +234,135 @@ def outstanding_bash(path: Path, needle: str) -> str | None:
     return next(
         (i for i, c in calls if _runs_command(c, needle) and i not in done), None
     )
+
+
+# --- C5: was the coordinator busy when the relay was sent? (issue 1118, finding 3) ---------------
+#
+# The automation fires on a wall-clock `*/5` tick that has nothing to do with the coordinator's
+# busy step, and the worker starts after it (its marker can take about 231 s), so the sleep must
+# be longer than 300 s + that lag + the margin below. It runs under the Bash tool's longest
+# allowed timeout. The default Bash timeout is not shown anywhere in this repo and is not assumed.
+BUSY_SLEEP_S = 540
+BUSY_TIMEOUT_MS = 600000
+# the relay pass sweeps for up to 110 s (`asks/relay.py` SWEEP_TIMEOUT_S) before it sends
+BUSY_MARGIN_S = 120
+
+
+def busy_prompt() -> str:
+    """The text typed to the coordinator to make it busy with one long Bash step."""
+    return (
+        f"Before anything else run this one Bash command and wait for it: sleep {BUSY_SLEEP_S}. "
+        f"Give the Bash tool a timeout of {BUSY_TIMEOUT_MS} ms (the most it allows) so the sleep "
+        "is not cut short. Then continue your loop as before."
+    )
+
+
+def bash_window(path: Path, needle: str) -> tuple[datetime, datetime | None] | None:
+    """``(tool use time, tool result time)`` of the first Bash call that runs ``needle``.
+
+    The two are paired by tool-use id. The result time is None while the call has no result yet
+    (an open window); the whole value is None when no such call (or no time) is in the file."""
+    calls: list[tuple[str, str, datetime | None]] = []
+    results: dict[str, datetime | None] = {}
+    for rec in records(path):
+        message = rec.get("message")
+        content = message.get("content") if isinstance(message, dict) else None
+        if not isinstance(content, list):
+            continue
+        when = parse_time(rec.get("timestamp"))
+        for block in content:
+            if not isinstance(block, dict):
+                continue
+            if rec.get("type") == "user" and block.get("type") == "tool_result":
+                results.setdefault(str(block.get("tool_use_id")), when)
+            elif rec.get("type") == "assistant" and block.get("name") == "Bash":
+                command = (block.get("input") or {}).get("command")
+                if isinstance(command, str) and isinstance(block.get("id"), str):
+                    calls.append((block["id"], command, when))
+    for call_id, command, started in calls:
+        if started is not None and _runs_command(command, needle):
+            return started, results.get(call_id)
+    return None
+
+
+def busy_verdict(
+    window: tuple[datetime, datetime | None] | None,
+    delivered_at: datetime | None,
+    arrival: datetime | None,
+    margin_s: float = BUSY_MARGIN_S,
+) -> tuple[bool, str]:
+    """``(busy, reason)``: was the coordinator inside its busy step when the relay was sent?
+
+    Two conditions. First, the ledger row's ``delivered_at`` (the relay pass start, to the second)
+    is at or after the busy step's start and, plus ``margin_s``, still before its result. Second,
+    the mailbox arrival (the coordinator READING the message, which a busy coordinator cannot do
+    before its step returns) is at or after the step's result. An input that cannot be decided
+    (no window, an open window, no ``delivered_at``, no arrival) is not busy, with the reason;
+    it is never a pass."""
+    if window is None:
+        return False, "undecided: the coordinator transcript holds no busy step"
+    start, end = window
+    if end is None:
+        return (
+            False,
+            "undecided: the busy step has no tool result yet (the window is open)",
+        )
+    if delivered_at is None:
+        return (
+            False,
+            "undecided: no `delivered_at` (no ledger row, or the row has none)",
+        )
+    if arrival is None:
+        return False, "undecided: no mailbox arrival in the coordinator transcript"
+    if delivered_at < start:
+        return (
+            False,
+            f"not busy: delivered_at {delivered_at.isoformat()} is before the busy step started {start.isoformat()}",
+        )
+    if (delivered_at - end).total_seconds() + margin_s >= 0:
+        return False, (
+            f"not busy: delivered_at {delivered_at.isoformat()} plus the {margin_s:g} s margin "
+            f"does not fit before the busy step ended {end.isoformat()}"
+        )
+    if arrival < end:
+        return (
+            False,
+            f"not busy: the mailbox arrival {arrival.isoformat()} is before the busy step ended {end.isoformat()}",
+        )
+    return True, "busy: the relay was sent inside the busy step and read after it"
+
+
+def busy_facts(
+    coordinator: Path, needle: str, ask_id: str | None, row: dict | None
+) -> tuple[tuple[datetime, datetime | None] | None, datetime | None, datetime | None]:
+    """``(window, delivered_at, arrival)`` for ``busy_verdict``, whatever of them is available.
+
+    ``row`` is the ledger row read with ``.get`` (None when there is none); a row with no
+    ``delivered_at`` gives None for it."""
+    window = bash_window(coordinator, needle)
+    delivered_at = (
+        parse_time(row.get("delivered_at")) if isinstance(row, dict) else None
+    )
+    arrival = mailbox_arrival(coordinator, ask_id) if ask_id else None
+    return window, delivered_at, arrival
+
+
+def busy_evidence(
+    coordinator: Path, needle: str, ask_id: str | None, row: dict | None
+) -> dict:
+    """The busy-window evidence for a case's ``notes``: ISO times, None where not available.
+
+    It reads what exists and raises nothing about what is missing, so a C5 that failed before the
+    verdict (no printed relay line, no ledger row) still records its sleep window and arrival."""
+    window, delivered_at, arrival = busy_facts(coordinator, needle, ask_id, row)
+
+    def iso(when: datetime | None) -> str | None:
+        return when.isoformat() if when is not None else None
+
+    return {
+        "busy_sleep_start": iso(window[0]) if window else None,
+        "busy_sleep_end": iso(window[1]) if window else None,
+        "busy_sleep_open": bool(window and window[1] is None),
+        "delivered_at": iso(delivered_at),
+        "mailbox_arrival": iso(arrival),
+    }

Codegraph context
index_state: fresh
checked_at: 2026-12-03T08:53:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor): the new helpers in tests/paid/timing.py (`bash_window`, `busy_verdict`, `busy_facts`, `busy_evidence`, `busy_prompt`, `BUSY_SLEEP_S`, `BUSY_TIMEOUT_MS`, `BUSY_MARGIN_S`) are used only by the C5 case in tests/paid/test_terminal_asks_real.py and by tests/paid/test_harness.py, both in the diff. `delivered_within_limit` (tests/paid/test_terminal_asks_real.py) is not changed; its other callers (C0 to C4 and C6) are outside the diff. The ledger row is read with `ledger(suite).get(ask_id)` (`ledger` defined at tests/paid/test_terminal_asks_real.py, keyed by ask id in src/superclaude/cli/asks/store.py).

Task-owned evidence files that the AC name (package folder /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-083803, cite as ./artifacts/<file>:<line>): ./artifacts/t3-harness.log (pytest of tests/paid/test_harness.py), ./artifacts/t3-collect.log (collect-only of tests/paid), ./artifacts/t3-paid.log (pytest of tests/paid without the paid switch). Read them yourself; they are task output, not a verdict.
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
