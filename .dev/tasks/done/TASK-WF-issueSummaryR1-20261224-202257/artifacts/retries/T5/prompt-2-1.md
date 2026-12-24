a02e4a170682701ef62573418f08f6acd2dcb78a
Review one task for spec compliance.

Task brief: ## Task 5: Show a live worker whose turn ended as live but silent at once

Depends on: Task 4

In `src/superclaude/cli/sweep/classify.py`, carry the value to `SessionRow` (`models.py`) and let `_rule_silent` match without the 45 minute wait when the turn ended, no helper log is newer than that time, and the row is either a live worker whose Dispatch is not settled, or meets the existing `resumed` condition unchanged (reply more than 60 seconds after the close and inside the window). The evidence says the turn ended and when. The class stays `live but silent`, so the change watcher announces it after its usual confirmation.

Covers: REQ-1699001

T5.AC1: Tests in `tests/sweep/test_classify.py`: a live `in_progress` worker that replied a minute ago and ended its turn is `live but silent`; with a newer helper log or no ended turn it stays `working`; a settled worker whose turn ended 5 seconds after the close is classed as before; a row with no Orca row is classed as before. The first case fails before the change.
T5.AC2: `test_which_settled_rows_are_silent` passes unchanged: a quiet worker with a live terminal and a settled Dispatch is told apart from an old finished session in the report.
T5.AC3: `progress_of` gives `quiet` for the row. `docs/user-guide/orchestrator-mode.md`, `docs/user-guide/commands.md` and `src/superclaude/commands/sweep.md` state the new rule beside the 45 minute rule, and `make sync-dev` has been run.
T5.AC4: The closing note of the pull request says that a settled worker with no reply after the close stays `could not determine`.
T5.AC5: Start state: none, launch path unchanged: src/superclaude/commands/sweep.md:16
Global constraints: ## Constraints

- Do item 7 (Tasks 1 and 2) first. It must be merged before the next release.
- Add no new sweep class.
- A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended. When the log cannot show that nothing is pending, today's 45 minute rule applies.
- Run only the affected test files while building; run the full suite once, right before the commit.
- No paid or live model tests. Do not run `superclaude install` and copy nothing into `~/.claude`.
- Edit under `src/` only, never `.claude/`.
Start sha: a02e4a170682701ef62573418f08f6acd2dcb78a
Diff against the start snapshot: the full diff is in the file /tmp/impl-1699/T5.diff (244 lines); read all of it. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1699.
Codegraph context
index_state: fresh; checked_at: 2026-12-24T20:30:16Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1699; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1699
call codegraph only when index_state: fresh, never to widen scope
Q2b found no dependent outside the diff that the change breaks.
Delta diff from the previous reviewed tree (empty on the first review): the delta diff is in the file /tmp/impl-1699/T5.delta1.diff; read all of it.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T5.AC4 at=.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/pr-closing-note.md:3 anchor=src/superclaude/cli/sweep/classify.py:444 chk=n,y,n,n family=closing-note-overclaim fix=Narrow the sentence to say that such a worker stays could not determine unless another rule applies covers="a settled worker with no reply after the close stays `could not determine`" first=A1 origin=new: The closing note says every such worker stays `could not determine`, but the code reports a quiet, unfinished one with a live terminal as `live but silent` (test case settled-live-unfinished).
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-issueSummaryR1-20261224-202257/artifacts/pr-closing-note.md:3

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
