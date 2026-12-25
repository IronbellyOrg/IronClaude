e3e680f2e24a4b0bd75477ad2f4affc19e41fa5b
Review one task for spec compliance.

Task brief: Task 2 ("Make the reminder accept either server, fix the count and show the memory description") of the plan file /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-145708/TASK-WF-plan05FreshnessS-20261225-145708.md, lines 77 to 93; read those lines word for word. The AC ids are T2.AC1 to T2.AC5: the five bullets under "Acceptance criteria:" at plan lines 89, 90, 91, 92 and 93, in that order. A token `./artifacts/<file>` in the plan means /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-145708/artifacts/<file>. Line numbers the plan gives for the two scripts are those of the start snapshot.
Global constraints: the section "## Constraints" of the same plan file, lines 17 to 37; read those lines word for word.
Start sha: e3e680f2e24a4b0bd75477ad2f4affc19e41fa5b
Diff against the start snapshot: run, in /home/coder/workspaces/worktrees/IronClaude/issue-1775, the read-only command `git diff e3e680f2e24a4b0bd75477ad2f4affc19e41fa5b -- src plugins tests docs`; its output is the diff of tracked and earlier files (two scripts under src/superclaude/hooks/scripts/: freshness-user-prompt.sh and freshness-session-start.sh). The start snapshot is a tree, so `git show e3e680f2e24a4b0bd75477ad2f4affc19e41fa5b:<path>` prints a file as it was at the start. The task also created one new untracked file, absent from the start snapshot; its full content is part of the diff, so read it in full: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan05FreshnessS-20261225-145708/artifacts/t2-tests.log (332 lines; it holds the run of tests/hooks/test_freshness_state.py and then the run of tests/skills/test_mcp_proxy_names.py). The test file /home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_freshness_state.py was written by Task 1 and is unchanged by this task; tests of Tasks 3 and 4 are expected to fail in this log. Do not run the tests and do not change any file.
Codegraph context: index_state: fresh; checked_at: 2026-12-25T15:06:10Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775. call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (shell scripts are not in the index); the changed lines define no function or name that another file calls, and the plugin copies of the two scripts are outside this task by the plan's constraints.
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
