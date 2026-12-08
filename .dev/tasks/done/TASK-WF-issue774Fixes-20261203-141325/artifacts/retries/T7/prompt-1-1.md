5ae9cf3a9aa27fc7423a71e7a621c8533551d639
Review one task for spec compliance.

Task brief:
## Task 7: Qualify docs/designs/issue-pipeline-fu1.md

Edit `docs/designs/issue-pipeline-fu1.md` at lines 9, 12, 32, 62 and 138-139: qualify the None-only baseline and the approval-label descriptions as the state at the time of the first live test, or restate them for the current design (approval is the organization field; GitHub label and comment events are described as historical observations). Keep line 60 (APPROVER-RULE, approvers file only) and the recorded event observations as they are.

Acceptance criteria:
T7.AC1: Each listed line is corrected or explicitly dated as historical.
T7.AC2: Line 60 is unchanged and the recorded observations are still present; `uv run pytest tests/issue_pipeline/test_release_docs.py -q` passes.

Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: 5ae9cf3a9aa27fc7423a71e7a621c8533551d639
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/docs/designs/issue-pipeline-fu1.md b/docs/designs/issue-pipeline-fu1.md
index 9bc206f66..64e022b3e 100644
--- a/docs/designs/issue-pipeline-fu1.md
+++ b/docs/designs/issue-pipeline-fu1.md
@@ -6,10 +6,10 @@ This test is the claim-handoff part of FU-1, the first live test of `docs/design
 
 ## 1. What B does, in four lines
 
-1. The watcher claims the issue with `--pipeline none`: comments, `issue-summary.md` and `next-steps.md`, and no agent.
+1. At the time of this test (design B) the watcher claimed the issue with `--pipeline none` (it now selects the Pipeline level per issue; `none` is one level): comments, `issue-summary.md` and `next-steps.md`, and no agent.
 2. The coordinator runs the existing `orca_worktree.py worktree` step (a worktree `issue-<N>` with no agent for a moment, accepted by the owner on 2026-11-14), then starts the worker with `orca orchestration worker-start --worktree path:<that worktree>`.
 3. The worker writes the plan and asks the coordinator for approval through `ask`; the coordinator answers with `reply`.
-4. An approval can also arrive as a label or as an `approved` comment on GitHub; both map to one record, so the stage never starts twice.
+4. An approval can also arrive as the organization issue field `Approved` (a label at the time of this test; the code still carries it as a pseudo label) or as an `approved` comment on GitHub; both map to one record, so the stage never starts twice.
 
 ## 2. Written acceptance the owner must give before the test
 
@@ -29,7 +29,7 @@ The test issue text is written by the owner. No other issue runs through this fl
 
 ## 4. Risk stated once (Decision 4, accepted)
 
-The worker also holds the one GitHub login on this host, so it can apply the approval label or post the approval comment as that same login, and nothing tells the two apart. GitHub approvals (the label and the `approved` comment) stay accepted inputs; the code checks order, author type, edits and the plan hash, not who typed. The guard loss of section 2 means nothing blocks the worker from doing so.
+The worker also holds the one GitHub login on this host, so it can set the approval (a label at the time of this test, now the `Approved` issue field) or post the approval comment as that same login, and nothing tells the two apart. GitHub approvals (the label or field, and the `approved` comment) stay accepted inputs; the code checks order, author type, edits and the plan hash, not who typed. The guard loss of section 2 means nothing blocks the worker from doing so.
 
 ### Release protection (issue 698)
 
@@ -59,7 +59,7 @@ The only real closure is owner-run work outside this repository (option c of iss
 
 APPROVER-RULE: approvers file only
 
-Only a numeric account id in the approvers file approves a plan, on both the label channel and the comment channel. Being the issue's assignee no longer counts. The assignee set was read when the check ran, so an old comment became valid once its author was later assigned. The pipeline also subtracts the watcher's `approval_excluded_ids` from the approvers set, so both use the same approver set: an id that is in the file and excluded approves on neither channel.
+Only a numeric account id in the approvers file approves a plan, on both the label channel (the `Approved` issue field now; a label when this rule was written) and the comment channel. Being the issue's assignee no longer counts. The assignee set was read when the check ran, so an old comment became valid once its author was later assigned. The pipeline also subtracts the watcher's `approval_excluded_ids` from the approvers set, so both use the same approver set: an id that is in the file and excluded approves on neither channel.
 
 A later option, not built: check who was assigned at the time of the approval. It needs the events read in `src/superclaude/cli/issue_watch/github.py` (`EVENTS_JQ`, which drops the assignee) widened, a new parser field, a call-budget check and tests.
 
@@ -135,8 +135,8 @@ Run them in this order. For each: the step, the value to record, and what a fail
 
 ### j. GitHub stage facts
 
-- Step: read-only GETs on the throwaway issue: `gh api --method GET repos/IronbellyOrg/IronClaude/issues/<N>/timeline` and the comments call the plan's Task 5 builds. Then move the issue's Project Status by hand and add and remove the approval label by hand, reading the timeline after each.
-- Record: the label event field names, who the actor is shown as, and whether a Project Status move shows as an event or only in the project item.
+- Step: read-only GETs on the throwaway issue: `gh api --method GET repos/IronbellyOrg/IronClaude/issues/<N>/timeline` and the comments call the plan's Task 5 builds. Then move the issue's Project Status by hand and add and remove the approval label (the approval at the time of this test; now the `Approved` issue field) by hand, reading the timeline after each.
+- Record (kept as written for the test of that time): the label event field names, who the actor is shown as, and whether a Project Status move shows as an event or only in the project item.
 - Failure means: if a Status move is not readable, it stays the "visible sign only" the plan already assumes; if label events lack the actor, the label channel cannot check who approved and Plan B Task 12 must refuse it.
 
 ### k. Web-editor comment round trip and edit time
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
