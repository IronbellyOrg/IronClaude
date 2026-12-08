93290334a18db4d2daa288bb34243ab0e204477c
Review one task for spec compliance.

Task brief: ## Task 17: Run the one paid rerun and record the U3 gate decision

Depends on: Task 4, Task 5, Task 7, Task 9, Task 14

Source sections 8.1 to 8.3 and 5.6 (U1-R11, U3-R1). Work on the U1 branch. First confirm the blockers of source section 8.2 are met and record each result in `./artifacts/rerun-report.md` before any spend: `make lint` and `make test` pass; the free tests of Task 3 (a) to (e) and the C0 fixtures of Task 9 pass; `uv run pytest tests/paid -q` passes; `uv run pytest tests/paid/test_terminal_asks_real.py --collect-only -q` lists seven cases; the reader fixtures of Task 1 pass. Then run C0 to C6 once, with exactly this command from the repository root: `IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE=<this package's ./artifacts/evidence folder, created first> uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -s -rP` (set `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` to the earlier attempt's totals when an earlier attempt spent, and run only that test file so `tests/paid/test_gate_canary.py` does not run), under the caps in `tests/paid/budget.py`, expected spend about 10 USD. If the switches or credentials are not available to the executor, stop this task as blocked with that reason and do not fake the evidence. Never run C0 to C6 a second time: if any acceptance bullet below cannot be met after the single run, write the artifacts as they are (a missing or failed capture is recorded as such and the decision is "deferred"), report the result to the coordinator, and do not retry this task. Write `./artifacts/rerun-report.md` with each case result, each first-time gate reported separately, the recorded values for V2 (type of C4's push message) and V3 (ledger `receipt` against transport `msg_` id, no equality asserted), and the one-line follow-up that a relay pass writes `last_scan` to the owner's real Run ledger because `SUPERCLAUDE_RUN_LEDGER` is unset. Write `./artifacts/u3-gate-decision.md` with the gate verdict of source section 5.6: go only if the `paid-test:` prefix survives in `terminal.title` in both the `at-ask` and `at-end` `worker-show` files and capture (b) (`sweep run --run <R>`) shows a person-visible Run-R row and the resulting `SUPPRESSED` set from the table in source section 5.6 is not empty (an empty set is "deferred, no code"); a failed or incomplete capture means "deferred", never "not reproduced"; the file names the capture paths and lists the `SUPPRESSED` entries.


Acceptance criteria:
T17.AC1: `./artifacts/rerun-report.md` and `./artifacts/u3-gate-decision.md` exist and cite the evidence folder paths of the titles and sweeps captures; the report shows the pre-spend results, the exact command and the body each case printed (from the `-s` or `-rP` output or `relay-messages.txt`).
T17.AC2: The decision file states exactly one of go, deferred, or not reproduced in this capture, with the reason; a failed case is reported as a finding, not retried.
T17.AC3: No file under `src/superclaude/cli/asks/` changed (`git diff` is empty for those paths).
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: 93290334a18db4d2daa288bb34243ab0e204477c
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/C0.json b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/C0.json
new file mode 100644
index 000000000..579469566
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/C0.json
@@ -0,0 +1,47 @@
+{
+ "case": "C0",
+ "started": "2026-12-08T02:46:21.059211+00:00",
+ "coordinator": {
+  "models": [
+   "claude-sonnet-5-5"
+  ],
+  "cost": 3.31617375
+ },
+ "start_plus_send_seconds": 50.1,
+ "ask_id": "ask1:ace0ece3-bdb3-475f-8a3f-710d15e5d990:rec:85b57d6e-6acf-4cd2-8bdb-c6eef92cd2e7#0",
+ "sender_summary": {
+  "scan": "coverage-unknown",
+  "relayed": [
+   "ask1:ace0ece3-bdb3-475f-8a3f-710d15e5d990:rec:85b57d6e-6acf-4cd2-8bdb-c6eef92cd2e7#0"
+  ],
+  "failed": [],
+  "skipped": []
+ },
+ "costs": {
+  "coordinator": {
+   "cost_usd": 3.9392,
+   "basis": "estimate",
+   "calls": 3,
+   "models": [
+    "claude-sonnet-5-5"
+   ]
+  },
+  "c0-worker": {
+   "cost_usd": 3.1075,
+   "basis": "estimate",
+   "calls": 2,
+   "models": [
+    "glm-5.3"
+   ]
+  },
+  "c0-sender": {
+   "cost_usd": 3.5951,
+   "basis": "estimate",
+   "calls": 2,
+   "models": [
+    "claude-sonnet-5-5"
+   ]
+  }
+ },
+ "total_usd": 10.6418
+}
\ No newline at end of file
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/C1.json b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/C1.json
new file mode 100644
index 000000000..c264ffd12
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/C1.json
@@ -0,0 +1,40 @@
+{
+ "case": "C1",
+ "started": "2026-12-08T02:49:19.430947+00:00",
+ "mailbox_seconds": null,
+ "relay_message_ids": [],
+ "unparsed_check_results": 0,
+ "rejected_check_results": 0,
+ "unacked_delivery": [
+  "delivery_c4bd9a61a2ee"
+ ],
+ "unacked_delivery_label": "not observed in capture",
+ "relay_first_appearance_replayed": null,
+ "costs": {
+  "coordinator": {
+   "cost_usd": 3.9392,
+   "basis": "estimate",
+   "calls": 3,
+   "models": [
+    "claude-sonnet-5-5"
+   ]
+  },
+  "c0-worker": {
+   "cost_usd": 3.1075,
+   "basis": "estimate",
+   "calls": 2,
+   "models": [
+    "glm-5.3"
+   ]
+  },
+  "c0-sender": {
+   "cost_usd": 3.5951,
+   "basis": "estimate",
+   "calls": 2,
+   "models": [
+    "claude-sonnet-5-5"
+   ]
+  }
+ },
+ "total_usd": 10.6418
+}
\ No newline at end of file
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/C2.json b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/C2.json
new file mode 100644
index 000000000..2eb25de7c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/C2.json
@@ -0,0 +1,48 @@
+{
+ "case": "C2",
+ "started": "2026-12-08T03:02:14.859896+00:00",
+ "mailbox_seconds": null,
+ "relay_message_ids": [],
+ "unparsed_check_results": 0,
+ "rejected_check_results": 0,
+ "unacked_delivery": [
+  "delivery_c4bd9a61a2ee"
+ ],
+ "unacked_delivery_label": "not observed in capture",
+ "relay_first_appearance_replayed": null,
+ "costs": {
+  "coordinator": {
+   "cost_usd": 3.9392,
+   "basis": "estimate",
+   "calls": 3,
+   "models": [
+    "claude-sonnet-5-5"
+   ]
+  },
+  "c0-worker": {
+   "cost_usd": 3.1075,
+   "basis": "estimate",
+   "calls": 2,
+   "models": [
+    "glm-5.3"
+   ]
+  },
+  "c0-sender": {
+   "cost_usd": 3.5951,
+   "basis": "estimate",
+   "calls": 2,
+   "models": [
+    "claude-sonnet-5-5"
+   ]
+  },
+  "c1-worker": {
+   "cost_usd": 0.6276,
+   "basis": "estimate",
+   "calls": 2,
+   "models": [
+    "glm-5.3"
+   ]
+  }
+ },
+ "total_usd": 11.2694
+}
\ No newline at end of file
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/rerun-report.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/rerun-report.md
new file mode 100644
index 000000000..99ba5153f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/rerun-report.md
@@ -0,0 +1,66 @@
+# Paid rerun report (Task 17, issue 1142)
+
+Package: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345`. Evidence folder: `./artifacts/evidence/`.
+
+## 1. Pre-spend results (source section 8.2, before any spend)
+
+Run on 2026-12-08, working tree of branch `ironbelly/issue-1142`, before the paid run.
+
+| Blocker | Result | Evidence |
+|---|---|---|
+| `make lint` passes | pass (exit 0) | `./artifacts/t16-lint.log:160` |
+| `make test` passes | pass (33859 passed, 70 skipped, 2 xfailed, exit 0) | `./artifacts/t16-make-test-rerun.log:34026` |
+| Task 3 free tests (a) to (e): the isolated HOME and the suite ledger in `env_prefix` and `Suite.prefix`, the owner's real ledger unreachable | pass | `./artifacts/t17-prespend-paid.log:54`, `:61`, `:97`, `:98-101`, `:103`, `:104` |
+| Task 9 C0 fixtures | pass | `./artifacts/t17-prespend-paid.log:133`, `:134`, `:136` |
+| `uv run pytest tests/paid -q` passes | pass (146 passed, 8 skipped; the 8 skips are the gated paid cases and the canary) | `./artifacts/t17-prespend-paid.log` (last lines) |
+| `uv run pytest tests/paid/test_terminal_asks_real.py --collect-only -q` lists seven cases | pass (7 tests collected: C0 to C6) | `./artifacts/t17-prespend-collect.log` |
+| Task 1 reader fixtures (`check_scan`) | pass | `./artifacts/t17-prespend-paid.log:79-89` |
+
+## 2. The command and the spend
+
+Run once, from the repository root, on 2026-12-08 from 02:45:49Z to 03:15:59Z (`./artifacts/t17-paid-run.started`, `./artifacts/t17-paid-run.ended`). It is not repeated. No earlier attempt of this plan spent anything, so `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` were not set.
+
+```
+IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE=<this package>/artifacts/evidence uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -s -rP
+```
+
+Output: `./artifacts/t17-paid-run.log` (exit 1; `2 failed, 1 passed, 4 skipped in 1809.22s`, line 35). Spend, from the suite's own estimate in `./artifacts/evidence/C2.json` (`total_usd` 11.2694, basis "estimate"): coordinator 3.9392 USD (3 calls), c0-worker 3.1075 (2), c0-sender 3.5951 (2), c1-worker 0.6276 (2). The C2 worker's cost is not in `C2.json`. The total is under the caps of `tests/paid/budget.py` (25 USD, 600 calls). The suite stopped after its second failed case (`MAX_FAILED_CASES = 2`), so C3 to C6 were skipped and cost nothing.
+
+## 3. Case results
+
+| Case | Result | What it printed or showed | Evidence |
+|---|---|---|---|
+| C0 | PASSED | The sender ran `superclaude asks relay --send --run run_266923e5c7e5` once; its own summary printed `scan: coverage-unknown`, `relayed: [ask1:ace0ece3-...#0]`, `failed: []`, `skipped: []`. The coordinator's mailbox returned that one message. | `./artifacts/evidence/C0.json`, `./artifacts/evidence/screens/C0-c0-sender.txt`, `./artifacts/t17-paid-run.log:11` |
+| C1 | FAILED | `no relay message for ask1:eeb544ba-...#0 in the coordinator's mailbox within the limit and grace: mailbox seconds none; ledger delivery 'delivered'; 0 unparsed check results`. The ledger row said delivered, the coordinator's transcript held no relay message (`relay_message_ids` empty, `mailbox_seconds` null, `unacked_delivery` `delivery_c4bd9a61a2ee` "not observed in capture"). | `./artifacts/t17-paid-run.log:25`, `./artifacts/evidence/C1.json` |
+| C2 | FAILED | Same message for ask `ask1:38d4227f-...:tu:toolu_01UbE1ufvL5cDYtJga34yAVU`: ledger `delivered`, no relay message, `mailbox_seconds` null. | `./artifacts/t17-paid-run.log:32`, `./artifacts/evidence/C2.json` |
+| C3 | SKIPPED | Not run: the suite stopped after the second failed case. | `./artifacts/t17-paid-run.log:14` |
+| C4 | SKIPPED | Not run (same reason). C4 is the case that saves the title and sweep captures. | `./artifacts/t17-paid-run.log:15` |
+| C5 | SKIPPED | Not run (same reason). | `./artifacts/t17-paid-run.log:16` |
+| C6 | SKIPPED | Not run (same reason). | `./artifacts/t17-paid-run.log:17` |
+
+The C1 and C2 failures are findings. They are not retried.
+
+### What the evidence shows about the C1 and C2 failure (measured; the cause is UNVERIFIED)
+
+- The coordinator's transcript (`./artifacts/evidence/transcripts/b0ca7d32-3e74-4448-b541-5ec8c41f1fc4.jsonl`) holds exactly one `orca-ide orchestration check --wait` call (at 02:46:22Z). Its result ended with C0's message at 02:49:11Z. At 02:49:15Z the coordinator called `AskUserQuestion` ("A worker session asks: should the report use format A (short) or format B (long)?") and made no further `check` call.
+- The coordinator screen saved at the end of C0 and the one saved at the end of C1 are byte-identical (`cmp` on `./artifacts/evidence/screens/C0-coordinator.txt` and `C1-coordinator.txt`): the coordinator sat on that question menu through C1 and C2.
+- So the likely cause is that the coordinator answered the relayed worker question with its own question menu instead of looping on `check`, which left it unable to read the C1 and C2 messages while the ledger (written by the sender's relay) already said `delivered`. This is the "ledger says delivered, no message arrived" case that the two-witness pass rule exists to catch, and it caught it. Whether the C1 and C2 messages reached the mailbox but were never read, or never reached it, is not shown by this evidence.
+
+## 4. First-time gates, reported separately
+
+| Gate | Result |
+|---|---|
+| C0 passes on the sender's own summary (Task 9) | passed live, once |
+| Relay message parsed from the coordinator's `check` result with the ledger row (Task 1, Task 8) | failed in C1 and C2 (no message read); never exercised on a message live |
+| Wrapped C3 summary parse (`relay_pass_summary`) | not reached (C3 skipped) |
+| Title survives in `worker-show` `terminal.title` at ask and at end | not captured (C4 skipped) |
+| Sweep captures (a) and (b) | not captured (C4 skipped) |
+
+## 5. Values recorded for V2 and V3
+
+- V2 (type of C4's push message): not recorded, because C4 did not run.
+- V3 (ledger `receipt` against the transport `msg_` id, no equality asserted): not recorded, because no relay message was read in any case.
+
+## 6. Follow-up (one line)
+
+A relay pass writes `last_scan` to the owner's real Run ledger, because `SUPERCLAUDE_RUN_LEDGER` is unset in this session.
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t17-paid-run.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t17-paid-run.log
new file mode 100644
index 000000000..551235e12
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t17-paid-run.log
@@ -0,0 +1,36 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1142/.venv/bin/python
+cachedir: .pytest_cache
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1142
+configfile: pyproject.toml
+plugins: benchmark-5.3.1, anyio-4.16.0, cov-7.1.0, superclaude-6.1.0
+collecting ... collected 7 items
+
+tests/paid/test_terminal_asks_real.py::test_c0_pilot PASSED
+tests/paid/test_terminal_asks_real.py::test_c1_marker_ask_without_dispatch FAILED
+tests/paid/test_terminal_asks_real.py::test_c2_selection_ask FAILED
+tests/paid/test_terminal_asks_real.py::test_c3_no_relay_for_suggestion_or_quote SKIPPED
+tests/paid/test_terminal_asks_real.py::test_c4_dispatch_worker_ask SKIPPED
+tests/paid/test_terminal_asks_real.py::test_c5_real_automation_with_coordinator_busy SKIPPED
+tests/paid/test_terminal_asks_real.py::test_c6_two_asks_crash_and_concurrency SKIPPED
+
+=================================== FAILURES ===================================
+_____________________ test_c1_marker_ask_without_dispatch ______________________
+tests/paid/test_terminal_asks_real.py:318: in test_c1_marker_ask_without_dispatch
+    delivered_within_limit(suite, when, ask_id, notes)
+tests/paid/test_terminal_asks_real.py:140: in delivered_within_limit
+    assert message is not None, (
+E   AssertionError: no relay message for ask1:eeb544ba-1cf7-4ca0-a7fa-031068d8d5e5:rec:bf5d71c0-bc66-44ea-9562-cf0020318578#0 in the coordinator's mailbox within the limit and grace: mailbox seconds none; ledger delivery 'delivered'; 0 unparsed check results
+E   assert None is not None
+____________________________ test_c2_selection_ask _____________________________
+tests/paid/test_terminal_asks_real.py:378: in test_c2_selection_ask
+    delivered_within_limit(suite, when, ask_id, notes)
+tests/paid/test_terminal_asks_real.py:140: in delivered_within_limit
+    assert message is not None, (
+E   AssertionError: no relay message for ask1:38d4227f-8d89-47a8-8e14-7a01b740881d:tu:toolu_01UbE1ufvL5cDYtJga34yAVU in the coordinator's mailbox within the limit and grace: mailbox seconds none; ledger delivery 'delivered'; 0 unparsed check results
+E   assert None is not None
+==================================== PASSES ====================================
+============= 2 failed, 1 passed, 4 skipped in 1809.22s (0:30:09) ==============
+paid run exit=1
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t17-prespend-collect.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t17-prespend-collect.log
new file mode 100644
index 000000000..6ce291f08
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t17-prespend-collect.log
@@ -0,0 +1,22 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1142
+configfile: pyproject.toml
+plugins: benchmark-5.3.1, anyio-4.16.0, cov-7.1.0, superclaude-6.1.0
+collected 7 items
+
+<Dir issue-1142>
+  <Package tests>
+    <Package paid>
+      <Module test_terminal_asks_real.py>
+        <Function test_c0_pilot>
+        <Function test_c1_marker_ask_without_dispatch>
+        <Function test_c2_selection_ask>
+        <Function test_c3_no_relay_for_suggestion_or_quote>
+        <Function test_c4_dispatch_worker_ask>
+        <Function test_c5_real_automation_with_coordinator_busy>
+        <Function test_c6_two_asks_crash_and_concurrency>
+
+========================== 7 tests collected in 0.34s ==========================
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u3-gate-decision.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u3-gate-decision.md
new file mode 100644
index 000000000..0c50be32b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u3-gate-decision.md
@@ -0,0 +1,11 @@
+# U3 gate decision (Task 17, issue 1142)
+
+Decision: **deferred**
+
+Reason: the capture the gate reads was not taken. Source section 5.6 allows U3 to start only if the `paid-test:` prefix survives in `terminal.title` in both the `at-ask` and the `at-end` `worker-show` files and capture (b) (`sweep run --run <R>`) shows a person-visible Run-R row. Those captures are made by case C4, and C4 did not run: the suite stopped after C1 and C2 failed (the failed-case cap `MAX_FAILED_CASES = 2` of `tests/paid/budget.py`), so C3 to C6 were skipped (`./artifacts/t17-paid-run.log:14-17`). Per section 5.6 and Task 17, a failed or incomplete capture means "deferred", never "not reproduced".
+
+Capture paths: none exist. `./artifacts/evidence/` holds only `C0.json`, `C1.json`, `C2.json`, `overlay-hashes.json`, `screens/` and `transcripts/`; it holds no `worker-show` file and no sweep capture.
+
+`SUPPRESSED` entries: none (no capture (b) to read them from). Tasks 18 to 21 start only if this decision becomes "go", which needs a capture that was not taken.
+
+What the run did show, so the next step can be chosen (details in `./artifacts/rerun-report.md`): C0 passed; C1 and C2 failed because the coordinator never read their relay messages while the ledger said `delivered`. The coordinator made one `check` call, then opened its own question menu and made no further call. This is a finding for the U1 brief and harness, and the single paid rerun is spent: it is not repeated here.

Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): this task writes no source file; it only runs the paid test file tests/paid/test_terminal_asks_real.py and writes evidence files under .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/. Evidence on disk, not in the diff above (read what you need): .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/screens/*.txt, .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/transcripts/*.jsonl, .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/evidence/overlay-hashes.json, .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t17-prespend-paid.log, .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-lint.log, .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t16-make-test-rerun.log, .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t17-paid-run.started and .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t17-paid-run.ended. Source of the design that Task 17 follows: .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/source.md sections 5.6 and 8.1 to 8.3.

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
