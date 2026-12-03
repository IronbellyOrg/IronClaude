Plan the fix for issue 980 (asks from worker terminals must reach the coordinator or the owner) from @.dev/issues/980/issue-summary.md and the issue body. The four owner decisions of 2026-12-02 in the issue are FIXED inputs: both channels (push where a Dispatch is bound, polling as the safety net, one id per ask), the marker line DECISION NEEDED: at the end of any decision message (worker contract, launch prompt and a test that pins it), asks from sessions started by /sc:issue --claim bound to the Run with a stated delivery time, and a safety net that does not depend on one session's memory. Start the plan with the brainstorm step of the issue's Fix approach (how to build the four decisions only), include the real paid end-to-end suite of the Test plan as plan tasks (live runs that are part of a plan are approved by the owner), and stop at the tasklist package.

---

The text below is a snapshot of the inputs the prompt names (the issue summary and the load-bearing parts of the issue body), added so the package is self-contained. The prompt above is the source; this is context.

## Issue 980: [BUG] Asks from terminals with no Orca Dispatch fail to reach the coordinator

Bug summary: questions and approval prompts in worker terminals without an active Orca Dispatch can remain invisible to the coordinator and owner. Even a question seen on screen can be wrongly treated as already answered rather than relayed.

Failures observed (2026-12-01): #942 plan approval ask failed with `dispatch_inactive`; #949 `worker_done` and escalation failed with no active dispatch and `E-MANAGED-REVIEW-FAIL` reached the coordinator only through a screen read; #949 `/sc:pr-submit` stopped at an interactive "Push merge?" selection (Yes, No, type, chat); #468 answers sent by `orca orchestration reply` were unread by an idle worker and an ask times out after about 590 seconds; #942 grey suggestions, the startup placeholder and typed input all appear as plain `❯ <text>` on a screen read; `worker-start --terminal` returned `start_unknown` for terminal-reuse starts although workers ran.

Expected: every real ask reaches the coordinator or is seen and relayed by it to the owner, including interactive selections. The coordinator never answers for the owner by assumption and never treats a grey suggestion as an ask or answer. Owner approvals, go decisions and rulings are given in chat or the dashboard; the coordinator continues polling.

### Owner decision (2026-12-02, in chat): FIXED inputs

1. Both channels. Pushing each decision to the coordinator as a message stays the main channel where a Dispatch is bound, and polling every open worker session stays the safety net. Each ask carries an id so a question seen through both channels is one question.
2. A fixed marker. Any worker that needs the owner or the coordinator ends the message with a line that starts `DECISION NEEDED:` followed by the question, so polling matches that line exactly and does not guess from free text (grey suggestions, the startup placeholder and typed input must not match). The marker goes into the worker contract and the launch prompt, with a test that pins it.
3. Asks from claimed sessions bind to the Run. A session started by `/sc:issue --claim` can send an ask that the coordinator receives, with a stated delivery time.
4. The safety net must not depend on one session's memory. The sweep that reads open sessions re-arms itself, or the dashboard (issues 409 and 716) shows the same asks, so a lapsed monitor cannot leave an ask unseen for 45 minutes.

The brainstorm of Step 1 starts from these four decisions and compares only how to build them.

### Fix approach (from the issue)

Repo: IronbellyOrg/IronClaude. Base branch: integration. Commands, in order: `/sc:brainstorm` with the real paid test suite in its brief, `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Step 1: brainstorm how terminal-only asks reach the coordinator or are relayed to the owner, including the real paid test suite. Compare without choosing in advance: start every worker as an Orca Dispatch; create a Dispatch for each typed task; a coordinator-loop screen watcher for an idle worker plus a recommendation or interactive selection; a worker-side relay file read by the sweep; and #950's `cap_reached` row and sweep read. Inspect the #950 worker design in its actual location when available. Post the completed brainstorm output to the issue.
Step 2: plan the selected approach against the worker contract, sweep, issue launch and supervised worker-start paths; implement it and its tests after the appropriate approval, then submit to the named repo and base.
Assumption: the brainstorm selects and documents a measurable delivery time limit before implementation.

### Test plan (from the issue)

Build a real, paid end-to-end suite: a worker without a Dispatch asking a question, a worker stopped at an interactive selection, and a worker showing only a grey suggestion. Verify the coordinator shows the owner each real ask within the stated time and never presents the suggestion as an ask; include the selected mechanism's focused regression tests. Regression gate: `uv run pytest`, `make lint`, `make verify-sync` must pass. A reviewer runs the paid suite with real worker and coordinator sessions and inspects timing and owner-visible evidence for all three cases.

### Prior brainstorm (2026-12-01, line numbers UNVERIFIED) summary

Recommended: read the transcript, not the screen. Contract rule (idle terminal whose last turn is an ask goes to the owner word for word; today the S3 idle row nudges the worker and requires "no pending ask"). Sweep detector row kind `terminal_ask` for every Orca terminal, firing on a pending AskUserQuestion (tool_use with no tool_result) or a last assistant turn ending in a recommendation or question; dedupe key session id plus assistant record uuid. One confirming `orca terminal read --screen` attaches the options; the screen is never the trigger. Phase 2 only if the paid suite shows the sweep too slow: a hook writing a closed-key row per session id, built on the issue 950 design. Proposed delivery limit (not measured): 10 minutes after the worker's turn ends, 15 if the coordinator is mid-turn; the contract allows a sweep at most every 5 minutes. Its decisions D1 to D6 are partly superseded by the owner's four decisions above.

Paid test cases C1 to C6 (no-Dispatch plain ask; interactive selection with AskUserQuestion; grey suggestion only; control with Dispatch; coordinator mid-turn; two asks at once). Coordinator brief requires each relayed ask to print a line starting `[ASK-RELAY]`. Workers haiku (sonnet for C2), coordinator sonnet; any transcript model id containing "opus" stops the run. Estimates: about 14 USD and 460 calls for one pass; cap 25 USD, call budget 600 including at most 2 retries; stop on first harness error, cost cap, an opus model id, or two failed cases. Run gate: env `IRONCLAUDE_PAID_RUN=1` plus pytest option `--paid-run`, marker `paid_real` deselected by default (names NEW). Existing real-CLI tooling: `superclaude eval run --suite real` (`src/superclaude/cli/eval/suites/real.yaml`) and `tests/skills/test_api_error_recovery_run.py`. Free regression tests: a transcript fixture each for C1 to C3 fed to the detector; the forbidden-verb scan of probes.py stays green.

### Accuracy check (2026-12-02, against origin/integration 347d0049d)

Verdict out_of_date: every line reference of the issue moved. Verified places: WORKER-CONTRACT.md WC-14 (:66), sweep (:129), S3 to S6 (:140-143), S13 hook cap reached (:150), ladder L1 to L5 (:172-176), adoption and handoff H1 to H9 (:332-347); probes.py Orca allowlist (:56-73), `read_contract` (:868), `read_transcript_tail` (:952); classify.py `_blocked_contract` (:162-189), rules table (:347-353); `orca_worktree.py` launch (:47-60); `worker-stop-guard.sh` log-only hook (PR #981); launch-prompt.md still says to print `Waiting for approval` (:31, :64) with no marker (PR #1017 added C9 handoff rules); report.py group "Settled workers with no contract read" (:43, PR #1036). PR #968 moved the start of governed work agents to the coordinator (a claimed session can have a Dispatch). `git grep 'DECISION NEEDED'` finds nothing; nothing for the four decisions exists yet. Issues 950, 788, 793, 781, 409, 716, 770, 772, 757, 791, 800 are open; 942, 949, 468 are closed. Contract edits need the owner's go.

### Issue summary (`.dev/issues/980/issue-summary.md`)

Type bug, complexity complex, effort estimate 40 hours, spec-route brainstorm: the four decisions are fixed, so the brainstorm compares only how to build them and fixes the delivery time limit and the paid test design. Relevant files: src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/cli/sweep/probes.py, src/superclaude/cli/sweep/classify.py, src/superclaude/cli/sweep/report.py, src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md, src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py, src/superclaude/hooks/scripts/worker-stop-guard.sh, src/superclaude/cli/eval/suites/real.yaml, tests/skills/test_api_error_recovery_run.py.

## Revision 1

- Replaces package: TASK-WF-planTheFixForIss-20261202-174248 (archived under .dev/tasks/archive/TASK-WF-planTheFixForIss-20261202-174248/)
- Review report: .dev/reflect/pre-planTheFixForIss-20261202-175500/adversarial/merged-verdict.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-planTheFixForIss-20261202-180908 (archived under .dev/tasks/archive/TASK-WF-planTheFixForIss-20261202-180908/)
- Review report: .dev/reflect/pre-planTheFixForIss-20261202-175500/re-review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
