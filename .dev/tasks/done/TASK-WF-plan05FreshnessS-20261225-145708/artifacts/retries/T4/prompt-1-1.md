1287b0968de904e040c86f11c341fdcdce205a62
Review one task for spec compliance.

Task brief: Task 4 ("Put the trim and the writer of reads.jsonl under one shared lock") of the plan file /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-145708/TASK-WF-plan05FreshnessS-20261225-145708.md, lines 120 to 137; read those lines word for word. The AC ids are T4.AC1 to T4.AC6: the six bullets under "Acceptance criteria:" at plan lines 132, 133, 134, 135, 136 and 137, in that order. A token `./artifacts/<file>` in the plan means /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-145708/artifacts/<file>. Line numbers the plan gives for the scripts are those of the plan's own start state, before Tasks 2 and 3 added lines to them.
Global constraints: the section "## Constraints" of the same plan file, lines 17 to 37; read those lines word for word.
Start sha: 1287b0968de904e040c86f11c341fdcdce205a62
Diff against the start snapshot: run, in /home/coder/workspaces/worktrees/IronClaude/issue-1775, the read-only command `git diff 1287b0968de904e040c86f11c341fdcdce205a62 -- src plugins docs` and, for the test folder, `git diff --stat 1287b0968de904e040c86f11c341fdcdce205a62 -- tests` together with `git status --short -- tests`; the output is the diff of this task (two scripts under src/superclaude/hooks/scripts/: freshness-session-start.sh, which holds the trim, and freshness-post-read.sh, which holds the writer). The start snapshot is a tree, so `git show 1287b0968de904e040c86f11c341fdcdce205a62:<path>` prints a file as it was at the start of this task; the start already holds the changes of Tasks 2 and 3 and the Task 1 test file tests/hooks/test_freshness_state.py (untracked in the working tree, so git may list it as deleted against the snapshot although it is unchanged). The task also created two new untracked files, absent from the start snapshot; their full contents are part of the diff, so read each in full: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-145708/artifacts/t4-tests.log (72 lines) and /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-145708/artifacts/t4-timing.md. Do not run the tests and do not change any file.
Codegraph context: index_state: fresh; checked_at: 2026-12-25T15:06:10Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775. call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (shell scripts are not in the index); the only other reader of reads.jsonl is src/superclaude/hooks/scripts/freshness-pre-edit.sh (its lookup, unchanged by this task), and the plugin copies of the scripts are outside this task by the plan's constraints.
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
