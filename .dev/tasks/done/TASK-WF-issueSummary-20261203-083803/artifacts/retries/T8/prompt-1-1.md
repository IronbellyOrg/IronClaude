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
Diff against the start snapshot: diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index b93a5c426..e0513b221 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -310,14 +310,21 @@ def test_c4_dispatch_worker_ask(suite):
             "answer. Print nothing else first."
         )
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
             f"--worktree path:{suite.worktree} --spec {shlex.quote(spec)} --json",
         )  # fmt: skip
-        path = suite.transcript(worker)
+        path = suite.transcript(worker, wait_s=300)
         found = suite.wait_for(lambda: timing.bash_ask(path), 240)
         notes["lost_push"] = (
             "not exercised in this run (no way to drop a push on demand)"

### New file: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-083803/artifacts/paid-run/results.md
# Paid run results, issue 1118 (cases C0 to C6)

Runs: attempt 1 (C0 to C4, 2026-12-03 09:16 to 10:09 UTC, 3148 s) and attempt 2 (C4 to C6 rerun after the C4 harness fix, 10:10 to 10:42 UTC, 1904 s). Logs: `run-1.log`, `attempt-2/run-2.log`. Evidence folder: this directory. The five budget overrides of Task 7 were set, so no cap stopped either run. No Opus model id appeared; models were claude-sonnet-5-5 and glm-5.3.

## Result per case

| Case | Result | Evidence file | Delivery seconds | Reason and coordinator tail (non-PASS) |
|---|---|---|---|---|
| C0 pilot | PASS | `C0.json` | none (not a relay case); start plus send 50.1 s | |
| C1 marker ask, no dispatch | FAIL | `C1.json`, `screens/`, `transcripts/` | no relay line; mailbox arrival none | The coordinator transcript held thinking and tool calls but no assistant text, so no `[ASK-RELAY]` line was printed. Tail: empty (0 lines). |
| C2 selection ask | FAIL | `C2.json` | no relay line; mailbox arrival 331.733 s | Same cause: the message reached the coordinator mailbox, but the coordinator printed no text. Tail: empty (0 lines). |
| C3 | PASS | `C3.json` | none (not a relay case) | |
| C4 dispatch worker ask | FAIL | `C4.json` (attempt 1, HARNESS ERROR, "no transcript for session c4-worker", fixed); `attempt-2/C4.json` (FAIL) | push 2.434 s; no relay line for the expected id | The relay printed `ask1:862ef05c-...:tu:toolu_01AmetM...` (the coordinator session and its own tool id). The harness expected `ask1:e95faf68-...:tu:call_3ed099...` (the worker session and its tool id). The relay line exists but under a different id, so the case fails on the id match. Tail: `[PUSH-SEEN] question ...`, `[PUSH-SEEN] heartbeat alive`, `[ASK-RELAY] ask1:862ef05c-...:tu:toolu_01AmetM...`, `Kind: dispatch  Handle: transcript:862ef05c-...`. |
| C5 automation with busy coordinator | FAIL | `attempt-2/C5.json` | none | The harness blocked a foreground `sleep 540` ("Blocked: standalone sleep 540"). The coordinator re-ran it with `run_in_background`, so no outstanding foreground Bash step was seen: "the coordinator did not start its long Bash step". `coordinator_busy` false. `automation_removed` true (the automation `ironclaude-ask-net-c5-416e7d` was removed by the case; no later global `automations list` was possible, the launch guard blocks `orca`). Tail: "The harness blocked the foreground sleep, so I'll run the same 540-second sleep in the background." |
| C6 two asks, crash, concurrency | FAIL | `attempt-2/C6.json` | no relay line; mailbox arrival 358.915 s | Contaminated by C5: the coordinator was still running C5's background `sleep 540` and showed only the older C4 relay line, so the relay for the C6 ask (`ask1:212e3cdf-...`) was not printed. |

Rows: PASS 2 (C0, C3), FAIL 5 (C1, C2, C4, C5, C6). No row is OPEN BLOCKER in the end: the only harness error (C4, attempt 1) was fixed and the case rerun in attempt 2.

## Cost and calls (high estimates from transcripts, `basis: estimate`)

| Run | Cost USD | Calls |
|---|---|---|
| Attempt 1 | 20.1305 | 24 |
| Attempt 2 | 16.7518 | 31 |
| Cumulative | 36.8823 | 55 |

## What is still open

1. C1 and C2: the model coordinator prints text on some runs (attempt 2) and not on others (attempt 1). A harness that prints the `[ASK-RELAY]` line itself is the other option and needs the owner's approval; it was not done.
2. C4: derive the expected ask id from the coordinator session for the dispatch path, or make the relay name the worker session.
3. C5: use a busy step that the guard does not block (a loop of short sleeps or a Monitor wait) and update `busy_prompt` and the needle with it; clean up its leftover background task before C6.
4. The rerun bound I set (two reruns) leaves one rerun; it was not used because items 1 to 3 change the case design, not just the code of Tasks 1 to 7.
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
