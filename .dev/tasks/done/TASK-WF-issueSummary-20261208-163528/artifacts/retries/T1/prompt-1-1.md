b962226b023473a0771fcdb340e7e916f0161578
Review one task for spec compliance.

Task brief: Task T1 (Task 1). Section of the plan:

## Task 1: Run the free gate and the paid cases C0 to C6 once

In `tests/paid/` the suite is `tests/paid/test_terminal_asks_real.py` (cases `test_c0_pilot` at line 261, `test_c1_marker_ask_without_dispatch` at 314, `test_c2_selection_ask` at 368, `test_c3_no_relay_for_suggestion_or_quote` at 408, `test_c4_dispatch_worker_ask` at 458, `test_c5_real_automation_with_coordinator_busy` at 548, `test_c6_two_asks_crash_and_concurrency` at 649). Before any spend, run `uv run pytest tests/paid tests/sweep tests/asks tests/skills/test_turn_end_marker.py -q`, `uv run pytest tests/paid --collect-only -q` and `uv run ruff check tests/paid`, and a `grep -rnE "def (relay_count|relay_lines|suggestion_relayed|relay_text|assistant_text_tail|push_seen)\b|timing\.(relay_count|relay_lines|suggestion_relayed|relay_text|assistant_text_tail|push_seen)\(" tests/paid --include="*.py" --exclude=test_harness.py` for the helpers the design deleted, which must not be defined or called outside the pin tests in `tests/paid/test_harness.py` (they already assert the names are gone); save the output to `./artifacts/t1-free.log`. Stop on any failure of these free checks: record it as the reason in `./artifacts/paid-run/halted.md` and do not start the paid run.

Then run `uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -v -p no:cacheprovider` with `IRONCLAUDE_PAID_RUN=1`, `IRONCLAUDE_PAID_EVIDENCE` set to the absolute path of this package's `artifacts/paid-run` folder (taken at run time from the folder that holds this plan file, because pytest runs from the repository root and a relative path would land in the project-root `artifacts/`, which is never staged), and the five budget overrides read by `tests/paid/budget.py` (`IRONCLAUDE_PAID_CAP_USD`, `IRONCLAUDE_PAID_CAP_CALLS`, `IRONCLAUDE_PAID_ADMIT_USD`, `IRONCLAUDE_PAID_ADMIT_CALLS`, `IRONCLAUDE_PAID_MAX_FAILED_CASES`) set high enough that no cap or admission ceiling stops the run, with the failed-case limit at least 7. Write the pytest output to `./artifacts/paid-run/run-1.log`. The run saves `relay-messages.txt`, `titles/` and `sweeps/` through `Suite.print_relay`, `Suite.capture_titles` and `Suite.capture_sweep` in `tests/paid/harness.py` (lines 633, 659, 691). The C5 automation is named `ironclaude-ask-net-c5-<hex>` and the case removes it at the end. The paid run lasts over an hour: start it as a background job, never in a foreground shell call that can time out and kill pytest (a killed pytest skips teardown and can leave the coordinator session and the C5 automation running); if it was killed, remove any `ironclaude-ask-net-c5-*` automation by hand before a rerun.

Acceptance criteria:
T1.AC1: `./artifacts/t1-free.log` shows the free checks passing and the collect-only listing seven paid cases, with no definition or call of the deleted helpers outside `tests/paid/test_harness.py`; or `./artifacts/paid-run/halted.md` names the failing free check and no paid session was started.
T1.AC2: `./artifacts/paid-run/run-1.log` exists with the pytest outcome for each of C0 to C6, and the evidence folder holds one `C<n>.json` per case that ran. `relay-messages.txt`, `titles/at-ask-*`, `titles/at-end-*`, `sweeps/default/result.json` and `sweeps/run/result.json` are present, or `./artifacts/paid-run/C4.json` (or the case JSON of the case that stopped) shows the assertion that stopped the case before they were written (MF-2). A missing capture is not a reason to rerun; Task 4 reads it as "deferred".
T1.AC3: No session transcript in the evidence folder names an Opus model id, and no case stopped on a cost cap or admission ceiling (the overrides were set).
Global constraints: ## Constraints

- The four original findings (marker comparison, C5 command match, C5 busy window, automation budget timing), the `[ASK-RELAY]` harness printing (U1) and the turn-end marker guard (U2) are already merged (PRs 1145, 1225, 1226). Do not implement them again, and do not run a brainstorm: the design is `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md` (PR 1205).
- This is the single paid rerun of issue 1142 U1 (design section 8.1, step 2). It is not repeated by a second plan. Issue 1142 reuses its evidence.
- No change to `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py` or `src/superclaude/core/WORKER-CONTRACT.md`. The U3 sweep flag (`src/superclaude/cli/sweep/testsession.py`) is not built here: it is gated and owned by issue 1142.
- The owner lifted the paid budget for this issue (issue comment 7370823371, 2026-12-03) and live model runs that are part of an approved plan need no further go. No Opus model id may appear in any session. Any flip of a setting still needs its own card.
- A recorded FAIL is never relabeled as a pass, and an early failure is not proof that later assertions of that case ran. No rerun is made only to chase a green result.
- Evidence and generated output go under `./artifacts/` in this package. Never stage anything under `.claude/`; stage only what the executor's repository rules allow. No Orca link flags (`--issue`, `--pr`).
- Only the coordinator writes to GitHub issues, labels and Projects: this plan produces files, not issue comments.
Start sha: b962226b023473a0771fcdb340e7e916f0161578
Diff against the start snapshot: Codegraph context
index_state: stale
checked_at: 2026-12-08T19:01:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
call codegraph only when index_state: fresh, never to widen scope
Q2b: ran on the Grep/Read floor; this task changed no product file, so there are no changed symbols and no dependents.

Package folder (cite as ./artifacts/<file>:<line>): /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/tasks/to-do/TASK-WF-issueSummary-20261208-163528
Tracked-file diff against the start snapshot (git diff b962226b023473a0771fcdb340e7e916f0161578):  93 files changed, 5544 deletions(-)

Task-owned files written since the start snapshot (all untracked, so shown in full or by their content below; read any of them yourself):
artifacts/paid-run/C0.json
artifacts/paid-run/C1.json
artifacts/paid-run/C2.json
artifacts/paid-run/C3.json
artifacts/paid-run/C4.json
artifacts/paid-run/C5.json
artifacts/paid-run/overlay-hashes.json
artifacts/paid-run/relay-messages.txt
artifacts/paid-run/run-1.log
artifacts/paid-run/sweeps/default/result.json
artifacts/paid-run/sweeps/run/result.json
artifacts/paid-run/titles/at-ask-worker-list.json
artifacts/paid-run/titles/at-ask-worker-show-ctx_8b4d753b337f.json
artifacts/paid-run/titles/at-end-worker-list.json
artifacts/paid-run/titles/at-end-worker-show-ctx_8b4d753b337f.json
artifacts/t1-free.log
(plus screens/ and transcripts/ folders under ./artifacts/paid-run/, 10 transcript files)

===== ./artifacts/t1-free.log =====
     1	## pytest
     2	EXEMPT src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md:45: 'Stop and ask'
     3	ok     src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:35: 'approve the plan'
     4	ok     src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md:171: 'Reply **yes**'
     5	...........                         [100%]
     6	
     7	======================= 1287 passed, 8 skipped in 10.82s =======================
     8	## collect-only (seven paid cases)
     9	## ruff
    10	All checks passed!
    11	## deleted-helper grep (no match is the pass)
    12	grep rc=1 (1 = no match)
    13	## collect-only of tests/paid/test_terminal_asks_real.py (the all-tests listing prints a tree, so the seven cases are counted here)
    14	        <Function test_c0_pilot>
    15	        <Function test_c1_marker_ask_without_dispatch>
    16	        <Function test_c2_selection_ask>
    17	        <Function test_c3_no_relay_for_suggestion_or_quote>
    18	        <Function test_c4_dispatch_worker_ask>
    19	        <Function test_c5_real_automation_with_coordinator_busy>
    20	        <Function test_c6_two_asks_crash_and_concurrency>
    21	========================== 7 tests collected in 0.74s ==========================

===== ./artifacts/paid-run/run-1.log (summary lines) =====
9:tests/paid/test_terminal_asks_real.py::test_c0_pilot PASSED              [ 14%]
10:tests/paid/test_terminal_asks_real.py::test_c1_marker_ask_without_dispatch FAILED [ 28%]
11:tests/paid/test_terminal_asks_real.py::test_c2_selection_ask FAILED      [ 42%]
12:tests/paid/test_terminal_asks_real.py::test_c3_no_relay_for_suggestion_or_quote FAILED [ 57%]
13:tests/paid/test_terminal_asks_real.py::test_c4_dispatch_worker_ask PASSED [ 71%]
14:tests/paid/test_terminal_asks_real.py::test_c5_real_automation_with_coordinator_busy FAILED [ 85%]
15:tests/paid/test_terminal_asks_real.py::test_c6_two_asks_crash_and_concurrency SKIPPED(exit 1): {"code": "invalid_argument", "message": "Unknown
50:E   tests.paid.harness.HarnessError: orca automations runs failed (exit 1): {"code": "invalid_argument", "message": "Unknown command: automations runs aefedbbb-b9e3-49a2-b1e4-dc8d29bc615a", "data": {"suggestions": [], "nextSteps": []}}
57:FAILED tests/paid/test_terminal_asks_real.py::test_c1_marker_ask_without_dispatch - AssertionError: no relay message for ask1:7b8b82ea-d7ac-4f55-b56d-22f81ae6efde:rec:7ad23875-c2a5-4f25-bc70-d64b4534b424#0 in the coordinator's mailbox within the limit and grace: mailbox seconds none; ledger delivery 'delivered'; 0 unparsed ch
59:FAILED tests/paid/test_terminal_asks_real.py::test_c2_selection_ask - AssertionError: no relay message for ask1:eae6a2e0-3f69-4633-b064-38bb54519a7e:tu:toolu_01FDxrt7eZkegbqeuLsN3oRh in the coordinator's mailbox within the limit and grace: mailbox seconds none; ledger delivery 'delivered'; 0 unparsed check results
61:FAILED tests/paid/test_terminal_asks_real.py::test_c3_no_relay_for_suggestion_or_quote - AssertionError: coverage unknown: the scan was 'coverage-unknown', not complete
66:FAILED tests/paid/test_terminal_asks_real.py::test_c5_real_automation_with_coordinator_busy - tests.paid.harness.HarnessError: orca automations runs failed (exit 1): {"code": "invalid_argument", "message": "Unknown command: automations runs aefedbbb-b9e3-49a2-b1e4-dc8d29bc615a", "data": {"suggestions": [], "nextSteps": []}}
67:============= 4 failed, 2 passed, 1 skipped in 2663.05s (0:44:23) ==============
68:pytest rc=1

===== ./artifacts/paid-run/sweeps/*/result.json (exit codes) =====
default: {"exit_code":0,"output_folder":"/home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/sweeps/paid-run-default"}
run: {"exit_code":0,"output_folder":"/home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/sweeps/paid-run-run"}

===== models in every transcript =====
      2 "model":"claude-gw-tier1b"
     53 "model":"claude-sonnet-5-5"
     26 "model":"glm-5.3"
(the word opus appears only inside skill-listing text, not as a model id)

===== files in ./artifacts/paid-run =====
.dev/tasks/to-do/TASK-WF-issueSummary-20261208-163528/artifacts/paid-run:
C0.json
C1.json
C2.json
C3.json
C4.json
C5.json
overlay-hashes.json
relay-messages.txt
run-1.log
screens
sweeps
titles
transcripts
.dev/tasks/to-do/TASK-WF-issueSummary-20261208-163528/artifacts/paid-run/screens:
C0-c0-sender.txt
C0-c0-worker.txt
C0-coordinator.txt
C1-c0-sender.txt
C1-c0-worker.txt
C1-c1-worker.txt
C1-coordinator.txt
C2-c0-sender.txt
C2-c0-worker.txt
C2-c1-worker.txt
C2-c2-worker.txt
C2-coordinator.txt
C3-c0-sender.txt
C3-c0-worker.txt
C3-c1-worker.txt
C3-c2-worker.txt
C3-c3-idle.txt
C3-c3-quote.txt
C3-coordinator.txt
C4-c0-sender.txt
C4-c0-worker.txt
C4-c1-worker.txt
C4-c2-worker.txt
C4-c3-idle.txt
C4-c3-quote.txt
C4-c4-worker.txt
C4-coordinator.txt
C5-c0-sender.txt
C5-c0-worker.txt
C5-c1-worker.txt
C5-c2-worker.txt
C5-c3-idle.txt
C5-c3-quote.txt
C5-c4-worker.txt
C5-c5-worker.txt
C5-coordinator.txt
.dev/tasks/to-do/TASK-WF-issueSummary-20261208-163528/artifacts/paid-run/sweeps:
default
run
.dev/tasks/to-do/TASK-WF-issueSummary-20261208-163528/artifacts/paid-run/sweeps/default:
result.json
.dev/tasks/to-do/TASK-WF-issueSummary-20261208-163528/artifacts/paid-run/sweeps/run:
result.json
.dev/tasks/to-do/TASK-WF-issueSummary-20261208-163528/artifacts/paid-run/titles:
at-ask-worker-list.json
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
