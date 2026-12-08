8e222a7587e973ddd3fe0194545e0cf2481f62d3
Review one task for spec compliance.

Task brief: Task T2 (Task 2). Section of the plan:

## Task 2: Settle every case the stop rules halted, once

Depends on: Task 1

Read `./artifacts/paid-run/run-1.log` and the case JSON files. A harness error, an Opus model id or an unknown cost stops the suite: record each such stop as OPEN BLOCKER in `./artifacts/paid-run/halted.md` with its stop rule and the case it halted. Fix the cause only when it is a defect in `tests/paid/` code (`tests/paid/harness.py`, `tests/paid/timing.py`, `tests/paid/test_terminal_asks_real.py`), with one free regression test for it in `tests/paid/test_harness.py`, then rerun only the halted and not-run cases in a new pytest process (`-k` with their names), with the earlier spend carried over through `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` (read at `tests/paid/harness.py:728-729`), writing to `./artifacts/paid-run/attempt-2/` (and `run-2.log`). A case that ran to its assertions and failed on a recorded reason is a finding, not a halt: it is not rerun. At most one such extra attempt is made; if the stop still holds after it, the case stays OPEN BLOCKER with the reason. If nothing halted, write "none halted" in `halted.md`.

Acceptance criteria:
T2.AC1: `./artifacts/paid-run/halted.md` exists and lists every halted case with its stop rule and the attempt that settled it, or states "none halted".
T2.AC2: If a `tests/paid/` defect was fixed, `uv run pytest tests/paid -q` passes with the new regression test, `uv run ruff check tests/paid` is clean, and `./artifacts/paid-run/attempt-2/run-2.log` exists; no file outside `tests/paid/` is edited.
T2.AC3: The callers of the changed helper (`delivered_within_limit` at `tests/paid/test_terminal_asks_real.py:118`, `Suite.wait_relay` at `tests/paid/harness.py:622`, `mailbox_arrival` at `tests/paid/timing.py:356`) still behave as before for the unchanged cases, shown by `uv run pytest tests/paid -q`.
Global constraints: ## Constraints

- The four original findings (marker comparison, C5 command match, C5 busy window, automation budget timing), the `[ASK-RELAY]` harness printing (U1) and the turn-end marker guard (U2) are already merged (PRs 1145, 1225, 1226). Do not implement them again, and do not run a brainstorm: the design is `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md` (PR 1205).
- This is the single paid rerun of issue 1142 U1 (design section 8.1, step 2). It is not repeated by a second plan. Issue 1142 reuses its evidence.
- No change to `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py` or `src/superclaude/core/WORKER-CONTRACT.md`. The U3 sweep flag (`src/superclaude/cli/sweep/testsession.py`) is not built here: it is gated and owned by issue 1142.
- The owner lifted the paid budget for this issue (issue comment 7370823371, 2026-12-03) and live model runs that are part of an approved plan need no further go. No Opus model id may appear in any session. Any flip of a setting still needs its own card.
- A recorded FAIL is never relabeled as a pass, and an early failure is not proof that later assertions of that case ran. No rerun is made only to chase a green result.
- Evidence and generated output go under `./artifacts/` in this package. Never stage anything under `.claude/`; stage only what the executor's repository rules allow. No Orca link flags (`--issue`, `--pr`).
- Only the coordinator writes to GitHub issues, labels and Projects: this plan produces files, not issue comments.
Start sha: 8e222a7587e973ddd3fe0194545e0cf2481f62d3
Diff against the start snapshot: Codegraph context
index_state: stale
checked_at: 2026-12-08T19:01:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): changed symbols and their dependents outside the touched files:
- Suite.net_runs (new): its one caller is tests/paid/test_terminal_asks_real.py (touched); stub suite C5Suite in tests/paid/test_harness.py (touched) got a net_runs method.
- Grep result for the old call form: tests/paid/test_harness.py:273:    assert calls == [["automations", "runs", "--id", "auto_1", "--json"]];tests/paid/test_harness.py:2176:        return self.runs if args[:2] == ("automations", "runs") else {};tests/paid/harness.py:610:        return self.orca.call("automations", "runs", "--id", self.net_id);

Package folder (cite evidence as ./artifacts/<file>:<line>): /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/tasks/to-do/TASK-WF-issueSummary-20261208-163528

===== git diff 8e222a7587e973ddd3fe0194545e0cf2481f62d3 (tracked files) =====
diff --git a/tests/paid/harness.py b/tests/paid/harness.py
index 6b41aa191..0c6de1fac 100644
--- a/tests/paid/harness.py
+++ b/tests/paid/harness.py
@@ -600,6 +600,15 @@ class Suite:
             self.net_id = None
         return gone
 
+    def net_runs(self) -> dict:
+        """The run history of the throwaway automation.
+
+        Orca takes the automation id as the named flag ``--id`` (first paid run of issue 1118, 2026-12-08:
+        ``automations runs <id>`` failed with "Unknown command" and halted C5 after its relay passed)."""
+        if self.net_id is None:
+            raise HarnessError("no throwaway automation to list runs of")
+        return self.orca.call("automations", "runs", "--id", self.net_id)
+
     # --- waiting and checking ------------------------------------------------------------------
 
     @staticmethod
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 5e07d51d9..31cd3d4f5 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -254,6 +254,25 @@ def test_the_real_net_command_uses_the_isolated_home_ledger_and_run(tmp_path):
     assert suite.net_command("send").endswith("--send --run run_0123456789ab")
 
 
+def test_the_automation_run_history_is_asked_with_the_named_id_flag(tmp_path):
+    """Issue 1118, first paid run: `automations runs <id>` is an unknown Orca command; `--id` is the form."""
+    calls = []
+
+    def runner(args):
+        calls.append(args)
+        return 0, json.dumps({"ok": True, "result": {"runs": [{"id": "r1"}]}})
+
+    suite = harness.Suite(
+        repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
+    )
+    with pytest.raises(harness.HarnessError):
+        suite.net_runs()  # no automation yet: never a call with a missing id
+    assert calls == []
+    suite.net_id = "auto_1"
+    assert suite.net_runs() == {"runs": [{"id": "r1"}]}
+    assert calls == [["automations", "runs", "--id", "auto_1", "--json"]]
+
+
 def test_the_throwaway_automation_is_created_unique_and_removed(tmp_path, monkeypatch):
     calls = []
 
@@ -2156,6 +2175,9 @@ class C5Suite:
     def call(self, *args):
         return self.runs if args[:2] == ("automations", "runs") else {}
 
+    def net_runs(self):
+        return self.runs
+
     def install_real_net(self):
         return self.net_id
 
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 2d786bcc0..d6d40e68e 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -619,7 +619,7 @@ def test_c5_real_automation_with_coordinator_busy(suite):
                 assert len(timing.distinct_relay_ids(scan, ask_id)) == 1, (
                     "a second relay after the coordinator woke"
                 )
-                runs = suite.orca.call("automations", "runs", suite.net_id)
+                runs = suite.net_runs()
                 notes["automation_runs"] = runs
                 assert find_runs(runs), "Orca shows no run of the automation"
                 gate_note(notes, "c5_find_runs", "Orca lists a run of the automation")

===== ./artifacts/paid-run/halted.md =====
     1	# Halted cases of attempt 1 (`run-1.log`)
     2	
     3	| Case | Stop rule | What stopped it | Settled by |
     4	|---|---|---|---|
     5	| C5 | harness error | `orca automations runs <id>` failed ("Unknown command"): Orca takes the id as the named flag `--id`. C5 had already passed its busy-window verdict and received its relay message (266.606 s); it stopped at the run-history assertion (`tests/paid/test_terminal_asks_real.py:622`). `automation_removed` was true. | Fixed in `tests/paid/harness.py` (`Suite.net_runs`) with a free regression test; rerun in attempt 2 (`./attempt-2/`) |
     6	| C6 | not run (skipped after the C5 halt) | the suite stops at the first harness error | attempt 2 |
     7	
     8	Not halted, so not rerun: C1, C2 and C3 ran to their assertions and failed (no relay message in the coordinator mailbox for C1 and C2; C3 "coverage unknown"). They are findings and are read in `results.md`. C0 and C4 passed.
     9	
    10	No Opus model id and no cost-cap or unknown-cost stop occurred in attempt 1.

===== ./artifacts/t2-free.log =====
     1	9 files already formatted
     2	All checks passed!
     3	tests/paid/test_terminal_asks_real.py sssssss                            [100%]
     4	
     5	======================== 149 passed, 8 skipped in 1.89s ========================

===== ./artifacts/paid-run/attempt-2/run-2.log (summary lines) =====
9:tests/paid/test_terminal_asks_real.py::test_c5_real_automation_with_coordinator_busy PASSED [ 50%]
10:tests/paid/test_terminal_asks_real.py::test_c6_two_asks_crash_and_concurrency FAILED [100%]
21:FAILED tests/paid/test_terminal_asks_real.py::test_c6_two_asks_crash_and_concurrency - AssertionError: no relay message for ask1:1779d85a-4b8c-408a-9201-a4b9923cab31:rec:b99ab1b9-ee22-4149-866f-b31a77854125#0 in the coordinator's mailbox within the limit and grace: mailbox seconds none; ledger de
23:============ 1 failed, 1 passed, 5 deselected in 1463.15s (0:24:23) ============
24:pytest rc=1

===== attempt-2/C5.json key facts =====
{"case":"C5","coordinator_busy":true,"mailbox_seconds":222.604,"delivery_seconds":222.604,"busy_verdict":{"busy":true,"reason":"busy: the relay was sent inside the busy step and read after it"},"automation_removed":true,"automation_run_count":1}
(no C6.json assertion passed: C6 failed at its first ask; its evidence file is attempt-2/C6.json)
environment of the rerun: IRONCLAUDE_PAID_SPENT_USD=32.5714 IRONCLAUDE_PAID_SPENT_CALLS=41 (from attempt-1 C5.json total_usd and the sum of its costs calls)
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
