265f98132fe3683d8866a94ddbc3da5cc3253974
Review one task for spec compliance.

Task brief:
## Task 12: Replace the pending choices in E1-ryan.md

Edit `.dev/iterations/iteration-3/epics/E1-ryan.md` at lines 178, 223 and 388-389: replace the pending approver choice with "approvers file only"; at line 223 state that the coordinator asks the person first and runs closeout and cleanup only after a yes; at line 388 remove the hourly restart limit and the unanswered backlog-record choice and use the owner answer (positive Orca proof, five restarts per worker counted across the lineage). Describe the overlap with issue 772 as delivered and split by PR 1130, not as an open owner question.

Acceptance criteria:
T12.AC1: None of the three places keeps "at most once an hour" or an open question that the owner has since answered.
T12.AC2: The edit changes only lines 178, 223, 388-389 and, if that file describes the overlap with issue 772 elsewhere, the one sentence that describes it.

Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: 265f98132fe3683d8866a94ddbc3da5cc3253974
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/.dev/iterations/iteration-3/epics/E1-ryan.md b/.dev/iterations/iteration-3/epics/E1-ryan.md
index af5b5de6a..7834cf610 100644
--- a/.dev/iterations/iteration-3/epics/E1-ryan.md
+++ b/.dev/iterations/iteration-3/epics/E1-ryan.md
@@ -175,7 +175,7 @@ Why the claim runs with `--pipeline none`: the launch gate is open since 25 Nov
 - **Plan approval:** yes: complex, so the owner approves the plan before `/sc:implement` runs.
 - **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane. It also unblocks #773 (a later iteration), #775 (conditional) (a later iteration).
 - **Decided for this work:**
-  - **Question:** Which protection for release-worker: (a) the guard also catches the Python and Click routes, (b) release-worker refuses without an approval record, (c) the approval store is not writable by the worker's account, or (d) record that the guard is only a seatbelt? And the approver rule in done-when item 2? **Decided:** The issue owner (Ryan) chooses the protection at the start of the work; the approver rule follows #753 (every maintainer and admin), and Ryan also decides whether the assignee shortcut stays (done-when item 2) and records both choices in issue-pipeline-fu1.md. This part needs Ryan's answer at the start of the story: ask, then record the answer here and in the pull request.
+  - **Question:** Which protection for release-worker: (a) the guard also catches the Python and Click routes, (b) release-worker refuses without an approval record, (c) the approval store is not writable by the worker's account, or (d) record that the guard is only a seatbelt? And the approver rule in done-when item 2? **Decided:** The issue owner (Ryan) chooses the protection at the start of the work; the approver rule is the approvers file only (owner answer, 2026-12-03), and Ryan also decides whether the assignee shortcut stays (done-when item 2) and records both choices in issue-pipeline-fu1.md. The protection choice needs Ryan's answer at the start of the story: ask, then record the answer here and in the pull request.
 - **Expected route:** Feature, complex: `/sc:brainstorm --depth deep --research deep --codebase --blind`, `/sc:design` from its merged requirements, `/sc:workflow --depth deep --handoff none` on the design, then, after the owner approves the plan, `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)
 - **Story file:** `.dev/iterations/iteration-3/stories/698.md`
 
@@ -220,7 +220,7 @@ Why the claim runs with `--pipeline none`: the launch gate is open since 25 Nov
 - **Plan approval:** no: the agent runs through to the pull request.
 - **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane.
 - **Decided for this work:**
-  - **Question:** Does the worktrees schedule stay off? Does "never closes" in ruling R38 also cover issues? **Decided:** Schedule stays off (the coordinator runs closeout and cleanup after each merge); R38 covers merging only, closeout may close a finished issue.
+  - **Question:** Does the worktrees schedule stay off? Does "never closes" in ruling R38 also cover issues? **Decided:** Schedule stays off (after each merge the coordinator asks the person first, and runs closeout and cleanup only after a yes); R38 covers merging only, closeout may close a finished issue.
 - **Expected route:** Feature, medium: `/sc:brainstorm --blind` on the summary, `/sc:design` from its merged requirements, `/sc:workflow --depth standard --handoff none` on the design, then `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)
 - **Story file:** `.dev/iterations/iteration-3/stories/771.md`
 
@@ -385,8 +385,8 @@ Why the claim runs with `--pipeline none`: the launch gate is open since 25 Nov
 - **Plan approval:** no: the agent runs through to the pull request.
 - **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane.
 - **Decided for this work:**
-  - **Question:** May the coordinator restart a dead worker by itself (at most once an hour); which backlog-record choice? **Decided:** Yes, on Orca's proof that the worker exited; the issue owner picks the backlog record. This part needs Ryan's answer at the start of the story: ask, then record the answer here and in the pull request.
-  - **One scope with #772** (same owner, Ryan): settle it at the start of whichever of the two starts first. Shared ground: The wording of what Pipeline Full means (and the "one local commit" line) across `commands/issue.md`, `refs/claim.md`, `launch-prompt.md`, `docs/designs/issue-watcher-status-pipelines.md` and the test at `tests/skills/test_issue_protocol.py`; also `WORKER-CONTRACT.md` and the status-pipelines design are edited by both.
+  - **Question:** May the coordinator restart a dead worker by itself? **Decided (owner answer, 2026-12-03):** Yes, only on Orca's positive proof that the worker exited, with no hourly limit and at most five restarts per worker counted across its lineage; historical backlog rows stay with a supersession note.
+  - **One scope with #772** (same owner, Ryan): delivered and split by PR 1130, not an open owner question. Shared ground: The wording of what Pipeline Full means (and the "one local commit" line) across `commands/issue.md`, `refs/claim.md`, `launch-prompt.md`, `docs/designs/issue-watcher-status-pipelines.md` and the test at `tests/skills/test_issue_protocol.py`; also `WORKER-CONTRACT.md` and the status-pipelines design are edited by both.
 - **Expected route:** Feature, medium: `/sc:brainstorm --blind` on the summary, `/sc:design` from its merged requirements, `/sc:workflow --depth standard --handoff none` on the design, then `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)
 - **Story file:** `.dev/iterations/iteration-3/stories/774.md`
 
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
