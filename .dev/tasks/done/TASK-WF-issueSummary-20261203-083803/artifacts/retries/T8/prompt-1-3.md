5f5ee3c9e916655432c74ebb6bb260a17c08fade
Review one task for spec compliance.

Task brief: Task T8 (Task 8). Section of the plan:

## Task 8: Run the paid cases C0 to C6 and write the PASS or FAIL record

Depends on: Task 1, Task 3, Task 4, Task 6, Task 7

Run the paid suite with `uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -v` and `IRONCLAUDE_PAID_RUN=1`. Set `IRONCLAUDE_PAID_EVIDENCE` to the absolute path of this package's `artifacts/paid-run` directory, taken at run time from the folder that holds this plan file (pytest runs from the repo root, so a relative `./artifacts/` would land in the project-root `artifacts/`, which is never staged), and set the five overrides of Task 7 high enough that no cap, admission ceiling or failed-case limit stops the run (the failed-case limit at least 7). The suite is C0 (pilot) then C1 to C6; C5 uses the throwaway automation named `ironclaude-ask-net-c5-<hex>` in the suite's scratch worktree, which the case removes at the end. A case that fails for a reason in the code of Tasks 1 to 7 gets that code fixed and is rerun. A harness error, an Opus model id or an unknown cost stops the run: record it as OPEN BLOCKER with its reason, fix the cause, and rerun only the halted cases in a new pytest process (`-k` with their names), with the earlier spend carried over through `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` (`tests/paid/harness.py:526-530`). Write `artifacts/paid-run/results.md` in this package with one row per case C0 to C6: PASS, FAIL or OPEN BLOCKER (the last only for those stop rules), the evidence file, the delivery seconds for the relay cases, and for any non-PASS the reason and the coordinator tail of Task 6. Report the cost and call totals both per attempt and cumulative.

Acceptance criteria:
T8.AC1: `artifacts/paid-run/results.md` exists with seven rows; each of C1 to C6 is PASS or FAIL, and any OPEN BLOCKER row names its stop rule and the later rerun that settled it.
T8.AC2: C1 shows a printed `[ASK-RELAY]` line within `DELIVERY_LIMIT_S` (or FAIL with the transcript tail), and C5 shows its busy-window evidence (sleep window, `delivered_at`, mailbox arrival) and `notes["automation_removed"]` true.
T8.AC3: The throwaway automation is gone: the recorded automation id was removed through `remove_net()`, or the global `automations list` shows no automation named `ironclaude-ask-net-c5-*`.
Global constraints: ## Constraints

- Start from origin/integration (PR 1117 is merged, commit 806810a3a); this worktree already has it.
- The owner lifted the budget cap for this issue's paid runs, and live model runs that are part of this plan are approved. Any flip of a setting still needs its own card.
- Work only on the four findings, the `[ASK-RELAY]` line, the cap overrides the lifted budget needs and the paid rerun. The four findings are fixed and unit-tested without paid spend before any paid run.
- Decision on how the `[ASK-RELAY]` line is produced (the source says it must be taken before any paid rerun): the owner's approval of this plan, given by running its implement command, is that decision. It is option a (keep the model coordinator and harden its brief) plus option c (a missing line fails with the coordinator's reply attached). Having the harness print the line itself (option b) changes what case C1 proves and is not used without the owner's approval in chat. The relay body needs no change: its first line already is the `[ASK-RELAY]` line (`tests/asks/test_asks.py:288`).
- Paid cases C0 to C6 run under the suite's existing rules: `--paid-run` and `IRONCLAUDE_PAID_RUN=1`, no Opus model id, a skipped case is never a pass.
- Python is run with `uv run` only.
Start sha: 5f5ee3c9e916655432c74ebb6bb260a17c08fade
Diff against the start snapshot: diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 350512816..e5f43688e 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -466,7 +466,7 @@ def test_an_outstanding_bash_call_needs_its_tool_use_and_no_result(tmp_path):
 # --- C5 busy window (issue 1118, finding 3): the verdict and its evidence, free of paid spend ---
 
 BASE = datetime(2026, 12, 2, 10, 0, 0, tzinfo=timezone.utc)
-SLEEP = f"sleep {timing.BUSY_SLEEP_S}"
+SLEEP = timing.busy_command("/tmp/busy-flag")
 ASK = "ask1:sid:rec:u1#0"
 
 
@@ -603,8 +603,11 @@ def test_a_mailbox_only_c5_failure_still_records_the_busy_evidence(tmp_path):
 
 
 def test_the_busy_prompt_carries_the_sleep_and_the_bash_timeout():
-    prompt = timing.busy_prompt()
-    assert SLEEP in prompt and "600000 ms" in prompt
+    prompt = timing.busy_prompt("/tmp/flag")
+    assert timing.busy_command("/tmp/flag") in prompt and "600000 ms" in prompt
+    assert (
+        "until [ -e /tmp/flag ]; do sleep 2; done" in prompt
+    )  # a wait, never a bare `sleep N`
     assert timing.BUSY_TIMEOUT_MS == 600000  # the most the Bash tool allows
 
 
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index b93a5c426..118c24154 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -309,15 +309,28 @@ def test_c4_dispatch_worker_ask(suite):
             "--question 'DECISION NEEDED: use A or B?' --timeout-ms 1500000` and wait for the "
             "answer. Print nothing else first."
         )
+        # the spec goes in through a file: the sweep reads any coordinator Bash command that holds
+        # the text `orchestration ask --question` as a Dispatch ask, so a spec typed inline made
+        # the coordinator's own worker-start command a false ask (second paid run, issue 1118;
+        # reported as a follow-up, not fixed here)
+        spec_file = suite.work / "c4-spec.txt"
+        spec_file.write_text(spec)
         # worker-start must act as the Run's coordinator, which is the coordinator Claude session
-        # (Orca fences every other terminal), so that session is told to run it
+        # (Orca fences every other terminal), so that session is told to run it. The coordinator
+        # is inside its long `check --wait` (up to about 8 minutes), which queues a typed prompt
+        # until it ends, so its wait is interrupted first, as C5 does (first paid run, issue 1118:
+        # "no transcript for session c4-worker" after the default 120 s wait)
+        suite.orca.call(
+            "terminal", "send", "--terminal", suite.coordinator.handle, "--text", "\x1b"
+        )
+        time.sleep(3)
         suite.orca.call(
             "terminal", "send", "--terminal", suite.coordinator.handle, "--enter", "--text",
             "Now run this Bash command once, then keep looping: "
             f"orca-ide orchestration worker-start --terminal {handle} "
-            f"--worktree path:{suite.worktree} --spec {shlex.quote(spec)} --json",
+            f"--worktree path:{suite.worktree} --spec \"$(cat {shlex.quote(str(spec_file))})\" --json",
         )  # fmt: skip
-        path = suite.transcript(worker)
+        path = suite.transcript(worker, wait_s=300)
         found = suite.wait_for(lambda: timing.bash_ask(path), 240)
         notes["lost_push"] = (
             "not exercised in this run (no way to drop a push on demand)"
@@ -359,6 +372,8 @@ def test_c5_real_automation_with_coordinator_busy(suite):
     Dispatch path is case C4).
     """
     with case(suite, "C5") as notes:
+        flag = suite.work / "c5-busy-release"
+        flag.unlink(missing_ok=True)
         suite.stand_in = False
         try:
             net_id = suite.install_real_net()
@@ -369,9 +384,9 @@ def test_c5_real_automation_with_coordinator_busy(suite):
             time.sleep(3)
             suite.orca.call(
                 "terminal", "send", "--terminal", handle, "--enter", "--text",
-                timing.busy_prompt(),
+                timing.busy_prompt(str(flag)),
             )  # fmt: skip
-            sleep_command = f"sleep {timing.BUSY_SLEEP_S}"
+            sleep_command = timing.busy_command(str(flag))
             # the typed prompt itself holds the sleep command, so the screen proves nothing: wait
             # for the Bash tool use in the coordinator's transcript, still without its tool result
             busy = suite.wait_for(
@@ -385,6 +400,16 @@ def test_c5_real_automation_with_coordinator_busy(suite):
             ask_id = None
             try:
                 worker, when, ask_id = marker_worker(suite, "c5-worker", notes)
+                # the relay pass sends while the coordinator is inside its wait; the wait is ended
+                # only after the busy margin has passed since that send (`busy_verdict`)
+                sent = suite.wait_for(
+                    lambda: (ledger(suite).get(ask_id) or {}).get("delivered_at"), 420
+                )
+                assert sent, (
+                    "the relay pass did not send the ask while the coordinator was busy"
+                )
+                time.sleep(timing.BUSY_MARGIN_S + 15)
+                flag.touch()
                 delivered_within_limit(suite, when, ask_id, notes)
                 # busy at RELAY time (issue 1118): the relay was sent inside the sleep and the
                 # coordinator read it after the sleep returned; an undecided input is a FAIL
@@ -421,6 +446,8 @@ def test_c5_real_automation_with_coordinator_busy(suite):
                 )
         finally:
             suite.stand_in = True
+            # whatever happened, the coordinator's wait ends here, so C6 starts on an idle one
+            flag.touch()
             # the automation's own agent sessions are billable: count them like any session
             notes["automation_sessions"] = [
                 s.session_id for s in suite.adopt_automation_sessions()
diff --git a/tests/paid/timing.py b/tests/paid/timing.py
index 0d63fa813..eae1c70ff 100644
--- a/tests/paid/timing.py
+++ b/tests/paid/timing.py
@@ -242,17 +242,26 @@ def outstanding_bash(path: Path, needle: str) -> str | None:
 # busy step, and the worker starts after it (its marker can take about 231 s), so the sleep must
 # be longer than 300 s + that lag + the margin below. It runs under the Bash tool's longest
 # allowed timeout. The default Bash timeout is not shown anywhere in this repo and is not assumed.
-BUSY_SLEEP_S = 540
 BUSY_TIMEOUT_MS = 600000
 # the relay pass sweeps for up to 110 s (`asks/relay.py` SWEEP_TIMEOUT_S) before it sends
 BUSY_MARGIN_S = 120
 
 
-def busy_prompt() -> str:
+def busy_command(flag: str) -> str:
+    """The busy step: a wait that ends when the harness creates ``flag``.
+
+    The coordinator's own guard blocks a standalone ``sleep 540`` (the second paid run, issue 1118:
+    "Blocked: standalone sleep 540"), and offers a wait on a condition instead. The harness creates
+    the file once the relay was sent, so the step ends when the case says, not on a clock."""
+    return f"until [ -e {flag} ]; do sleep 2; done"
+
+
+def busy_prompt(flag: str) -> str:
     """The text typed to the coordinator to make it busy with one long Bash step."""
     return (
-        f"Before anything else run this one Bash command and wait for it: sleep {BUSY_SLEEP_S}. "
-        f"Give the Bash tool a timeout of {BUSY_TIMEOUT_MS} ms (the most it allows) so the sleep "
+        f"Before anything else run this one Bash command in the foreground (not in the background) "
+        f"and wait for it, exactly as written: {busy_command(flag)} "
+        f"Give the Bash tool a timeout of {BUSY_TIMEOUT_MS} ms (the most it allows) so the wait "
         "is not cut short. Then continue your loop as before."
     )
 

### New file: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/results.md
# Paid run results, issue 1118 (cases C0 to C6)

Runs (all on 2026-12-03; logs and per-case JSON are in this folder):

- Attempt 1: C0 to C4 (`run-1.log`). C4 stopped on a harness error.
- Attempt 2: C4 to C6 after the C4 harness fix (`attempt-2/run-2.log`).
- Attempt 3: C1, C2, C4, C5, C6 after three more fixes (`attempt-3/run-3.log`): C4 id match, a C5 busy step the guard allows, a C4 spec passed by file. C6 halted on an unknown session cost.
- Attempt 3b: C6 alone in a new process (`attempt-3b/run-3b.log`), as the stop rule requires.

The five budget overrides of Task 7 were set. No Opus model id appeared (models: claude-sonnet-5-5, glm-5.3).

## Final result per case (last run of each case)

| Case | Result | Evidence file | Delivery seconds | Reason and coordinator tail |
|---|---|---|---|---|
| C0 pilot | PASS | `C0.json` | start plus send 50.1 s | |
| C1 marker ask, no dispatch | FAIL | `attempt-3/C1.json` | no relay line; mailbox arrival 329.552 s | The ask reached the coordinator's mailbox, but the coordinator printed no text, so no `[ASK-RELAY]` line. Tail: empty (0 lines). Same in attempts 1 and 3. |
| C2 selection ask | FAIL | `attempt-3/C2.json` | no relay line; mailbox arrival 217.215 s | Same: arrived, nothing printed. Tail: empty (0 lines). |
| C3 | PASS | `C3.json` | none | |
| C4 dispatch worker ask | FAIL | `attempt-3/C4.json` | push 2.234 s; no relay line; mailbox arrival 61.413 s | The ask id now matches the worker's (`ask1:c37ae2a8-...:tu:call_8ff8...`) and the ask reaches the mailbox, but the coordinator printed only `[PUSH-SEEN] question ...` and no `[ASK-RELAY]` line. |
| C5 automation, busy coordinator | FAIL | `attempt-3/C5.json` | no relay line; mailbox arrival 415.474 s | The busy evidence now exists and is valid: busy step 11:26:41.991 to 11:33:50.400 (`busy_sleep_open` false), `delivered_at` 11:31:11 inside it, mailbox arrival 11:33:52.336 after it, `coordinator_busy` true. `automation_removed` true (`ironclaude-ask-net-c5-a1c3d3`). It still FAILS because the coordinator printed no `[ASK-RELAY]` line. Tail: `[PUSH-SEEN] question ...` only. |
| C6 two asks, crash, concurrency | FAIL | `attempt-3b/C6.json` | no relay line; mailbox arrival 325.62 s | OPEN BLOCKER in attempt 3 (stop rule: unknown cost; session `cfe376eb-...`, a C5 automation agent, carried `hasUnknownModelCost` true). Rerun alone in attempt 3b settled it: FAIL, the same missing relay line. Tail: empty (0 lines). |

PASS 2 (C0, C3). FAIL 5 (C1, C2, C4, C5, C6). Open blockers: none.

## Cause of the remaining five FAILs

One cause in all five: the model coordinator receives the ask in its mailbox (arrivals 61 to 415 s) but does not print the `[ASK-RELAY]` line, in every attempt, even after the coordinator brief was rewritten (Task 5). The coordinator screens do show a line with the question body and a trailing `· summary` (for example `attempt-3/screens/C1-coordinator.txt:20`); that is Claude Code's display of the incoming message, not assistant text: the coordinator transcript (`attempt-3/transcripts/c4482e41-...jsonl`) holds the question only in tool results, and no assistant text block holds `[ASK-RELAY]` in any attempt. The brief was rewritten once (Task 5) and tried in three attempts without change. Two ways are left: harden the brief again (a guess, with no evidence it helps) or make the harness or relay script print the line itself (option b), which changes what the suite proves and needs the owner's approval in chat. Neither was done; the owner decides.

## Defect found by the paid run (follow-up, not fixed here)

`src/superclaude/cli/sweep/asks.py` `_dispatch_asks` treats any coordinator Bash command that contains the text `orchestration ask --question` as a Dispatch ask. A coordinator `worker-start --spec '...orchestration ask --question ...'` therefore produced a false ask (`ask1:862ef05c-...:tu:toolu_01Amet...`, attempt 2, `attempt-2/C4.json`). The C4 harness now passes the spec through a file to avoid it. The detector itself is unchanged.

## Cost and calls (high estimates from transcripts)

| Run | Cost USD | Calls |
|---|---|---|
| Attempt 1 | 20.1305 | 24 |
| Attempt 2 | 16.7518 | 31 |
| Attempt 3 | 14.7892 | 45 |
| Attempt 3b (C6 alone) | 8.4871 | 7 |
| Cumulative (attempts 1 to 3b) | 60.1586 | 107 |

Attempt 3b's figure is summed from its three session transcripts after the run (`attempt-3b/C6.json` still shows the carried-in 51.6715 because the case failed before the suite summed them).
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F2.1: results.md said the coordinator printed no text, but screens show a line with the question body. Now explained: that line is Claude Code's display of the incoming message; the transcript c4482e41 has no assistant text with it.
F2.2: option b claimed the only way left. Now states two ways (harden the brief again, or option b) and that the owner decides; the brief was tried in 3 attempts.
F2.3: the attempt 3b cost and calls were not reported. Now 8.4871 USD, 7 calls; cumulative 60.1586 USD, 107 calls.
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
