e9e39b94ee861b15d0da69a39a32fb487d57d7b7
Review one task for spec compliance.

Task brief: ## Task 12: Rewire C4 push check and duplicate window

Depends on: Task 2, Task 8

Source section 3.2 (U1-R3, U1-R4). In `test_c4_dispatch_worker_ask` of `tests/paid/test_terminal_asks_real.py` replace `timing.push_seen(...)` with `push_message(check_scan(...), "use A or B")`, keep the bound `push_seconds <= 360`, keep the 90 s wait with a new comment (a second send shows only at the coordinator's next `check`), replace the `timing.relay_count(...) == 1` assertion after it with `len(distinct_relay_ids(relay_messages(check_scan(suite.coordinator_transcript()), ask_id))) == 1` (M-1), and record `notes["duplicate_window_seconds"]`.

Acceptance criteria:
T12.AC1: A free fixture (push, ack, then relay in the next check) shows the relay is found and `unacked_deliveries` is empty; a second fixture shows a relay that appears only after the window is reported as outside it; a third shows a push delivery that is never acknowledged stays in `unacked_deliveries` and the notes.
T12.AC2: A free fixture shows C4's duplicate check passes for two deliveries of one relay id and fails for two ids, through `distinct_relay_ids` and not `relay_count` (M-1).
T12.AC3: `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: e9e39b94ee861b15d0da69a39a32fb487d57d7b7
Diff against the start snapshot: 
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 8604acc8a..0d9e1754d 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -2003,3 +2003,93 @@ def test_c3_positive_control_one_marker_ask_and_none_for_a_suggestion_or_a_quote
     assert "format A or format B" in found[0].question
     # the two decoys alone give no ask at all
     assert detect_asks([suggestion, quote], "sid", timing.parse_time) == ()
+
+
+# --- C4 push check and duplicate window (issue 1142, Task 12) ----------------------------------
+
+PUSH = {"subject": "Worker note", "type": "status", "body": "Use A or B?", "id": "p1"}
+
+
+def ack_check(ack):
+    return check_text([], delivery=None, ack=ack, timedOut=True, count=0)
+
+
+def test_c4_finds_the_push_then_the_relay_after_its_ack_and_nothing_is_unacked(
+    tmp_path,
+):
+    suite, notes = run_rule(
+        tmp_path,
+        check_records(30, "t1", check_text([PUSH], delivery="delivery_1"))
+        + check_records(45, "t2", ack_check("delivery_1"))
+        + check_records(60, "t3", check_text([relay_message()], delivery="delivery_2"))
+        + check_records(75, "t4", ack_check("delivery_2")),
+        {ASK: GOOD_ROW},
+    )
+    scan = timing.check_scan(suite.path)
+    assert timing.push_message(scan, "use a or b").time == when(30)
+    assert timing.first_relay(scan, ASK).time == when(60)
+    assert timing.unacked_deliveries(scan) == ()
+    assert notes["unacked_delivery"] == [] and len(suite.shown) == 1
+
+
+def test_c4_reports_a_relay_that_appears_only_after_the_window_as_outside_it(tmp_path):
+    from tests.paid import test_terminal_asks_real as real
+
+    path = check_file(
+        tmp_path,
+        (60, "t1", check_text([relay_message(msg_id="m1")])),
+        (300, "t2", check_text([relay_message(msg_id="m2")], delivery="delivery_2")),
+    )
+    notes: dict = {}
+    real.no_second_relay(
+        path, ASK, when(40), when(100), notes
+    )  # m2 is not in the window yet
+    assert notes["duplicate_window_seconds"] == 60.0
+    assert notes["relay_after_window"] == ["m2"]
+    other: dict = {}
+    with pytest.raises(AssertionError, match="relayed more than once in the window"):
+        real.no_second_relay(path, ASK, when(40), when(400), other)  # both are inside
+    assert other["relay_after_window"] == []
+
+
+def test_c4_keeps_a_push_that_is_never_acknowledged_in_unacked_deliveries_and_the_notes(
+    tmp_path,
+):
+    suite, notes = run_rule(
+        tmp_path,
+        check_records(30, "t1", check_text([PUSH], delivery="delivery_1"))
+        + check_records(60, "t2", check_text([relay_message()], delivery="delivery_2"))
+        + check_records(75, "t3", ack_check("delivery_2")),
+        {ASK: GOOD_ROW},
+    )
+    assert timing.unacked_deliveries(timing.check_scan(suite.path)) == ("delivery_1",)
+    assert notes["unacked_delivery"] == ["delivery_1"]
+    assert notes["unacked_delivery_label"] == "not observed in capture"
+
+
+def test_c4_duplicate_check_counts_ids_not_deliveries_and_no_longer_uses_relay_count(
+    tmp_path,
+):
+    from tests.paid import test_terminal_asks_real as real
+
+    replay = check_file(
+        tmp_path,
+        (60, "t1", check_text([relay_message(msg_id="m1")])),
+        (120, "t2", check_text([relay_message(msg_id="m1")], delivery="delivery_2")),
+        name="same.jsonl",
+    )
+    two = check_file(
+        tmp_path,
+        (60, "t1", check_text([relay_message(msg_id="m1")])),
+        (120, "t2", check_text([relay_message(msg_id="m2")], delivery="delivery_2")),
+        name="two.jsonl",
+    )
+    real.no_second_relay(
+        replay, ASK, when(0), when(200), {}
+    )  # two deliveries, one id: passes
+    with pytest.raises(AssertionError, match="relayed more than once"):
+        real.no_second_relay(two, ASK, when(0), when(200), {})
+    source = inspect.getsource(real.test_c4_dispatch_worker_ask)
+    assert "relay_count" not in source and "push_seen" not in source
+    assert "no_second_relay(" in source and "push_message(" in source
+    assert 'notes["push_seconds"] <= 360' in source
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 563db8a5b..421dda5da 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -20,6 +20,7 @@ section 5.2; each test docstring repeats its row. A case that cannot run is skip
 
 from __future__ import annotations
 
+import dataclasses
 import os
 import shlex
 import threading
@@ -428,6 +429,31 @@ def relay_mod_interval() -> int:
     return 300  # three scans in 15 minutes
 
 
+def no_second_relay(
+    path: Path,
+    ask_id: str,
+    window_start: datetime,
+    window_end: datetime,
+    notes: dict,
+) -> None:
+    """C4's duplicate check: the relay messages the coordinator received up to ``window_end``
+    hold exactly one distinct message id (a replay of one id is one relay).
+
+    The claim covers the window only: ``duplicate_window_seconds`` records its length, and a relay
+    message that arrives after ``window_end`` is listed in ``relay_after_window``, outside it."""
+    scan = timing.check_scan(path)
+    relays = timing.relay_messages(scan, ask_id)
+    inside = dataclasses.replace(
+        scan, messages=tuple(m for m in relays if m.time <= window_end)
+    )
+    notes["duplicate_window_seconds"] = round(
+        (window_end - window_start).total_seconds(), 1
+    )
+    notes["relay_after_window"] = [m.message_id for m in relays if m.time > window_end]
+    ids = timing.distinct_relay_ids(inside, ask_id)
+    assert len(ids) == 1, f"relayed more than once in the window: {sorted(ids)}"
+
+
 def test_c4_dispatch_worker_ask(suite):
     """C4: a Dispatch worker's ask is one row, relayed within 10 minutes, with no second relay."""
     with case(suite, "C4") as notes:
@@ -482,14 +508,18 @@ def test_c4_dispatch_worker_ask(suite):
         suite.capture_sweep("default")
         suite.capture_sweep("run")
         ask_id = timing.selection_ask_id(sid, tool_use_id)  # the `tu:` form
-        # the push: the coordinator's own `[PUSH-SEEN]` line for the worker's question; the table
-        # says about 5 to 6 minutes, so the upper bound of 6 minutes is asserted (a faster push
-        # is not a defect) and the measured delay is kept in the evidence
+        # the push: a message of the worker's question that is not an `Ask relay`, as the
+        # coordinator received it in an `orchestration check` result; the table says about 5 to 6
+        # minutes, so the upper bound of 6 minutes is asserted (a faster push is not a defect) and
+        # the measured delay is kept in the evidence
         pushed = suite.wait_for(
-            lambda: timing.push_seen(suite.coordinator_transcript(), "use A or B"), 420
+            lambda: timing.push_message(
+                timing.check_scan(suite.coordinator_transcript()), "use A or B"
+            ),
+            420,
         )
         assert pushed, "no push of the worker's question reached the coordinator"
-        notes["push_seconds"] = (pushed - when).total_seconds()
+        notes["push_seconds"] = (pushed.time - when).total_seconds()
         assert notes["push_seconds"] <= 360, f"the push took {notes['push_seconds']} s"
         delivered_within_limit(suite, when, ask_id, notes)
         rows = rows_of(suite, sid)
@@ -498,14 +528,19 @@ def test_c4_dispatch_worker_ask(suite):
         assert rows[0]["ask_id"] == ask_id, (
             "the row is not joined to the Bash ask (`tu:`)"
         )
+        window_start = datetime.now(timezone.utc)
         suite.relay_pass()  # a later poll pass must not add a second relay
-        time.sleep(
-            90
-        )  # long enough for the coordinator to print a duplicate, if one was sent
-        suite.capture_titles("at-end")
-        assert (
-            timing.relay_count(suite.coordinator_transcript(), rows[0]["ask_id"]) == 1
+        # a second send shows only at the coordinator's next `check`; this wait is long enough
+        # for the coordinator to read it, so the claim "relayed once" is bounded to this window
+        time.sleep(90)
+        no_second_relay(
+            suite.coordinator_transcript(),
+            ask_id,
+            window_start,
+            datetime.now(timezone.utc),
+            notes,
         )
+        suite.capture_titles("at-end")
         assert len(rows_of(suite, sid)) == 1, "a poll pass added a second row"
 
 


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): New name no_second_relay in tests/paid/test_terminal_asks_real.py, used by test_c4_dispatch_worker_ask only. C4 no longer calls timing.push_seen or timing.relay_count (both still defined in tests/paid/timing.py until Task 14; relay_count is still used by C5 until Task 13). Reading choices to judge: the plan text replaces the relay_count assertion with len(distinct_relay_ids(relay_messages(...))) == 1; no_second_relay applies that over the relay messages up to the window end (the check runs at the window end, so it equals the plan form) and records duplicate_window_seconds (length from just before the later relay pass to the window end) and relay_after_window (ids of relay messages after the window end).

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
