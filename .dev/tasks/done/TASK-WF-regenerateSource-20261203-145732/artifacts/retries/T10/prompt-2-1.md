1984d4a5fd7c8fd8a13b922759b416f16685966d
Review one task for spec compliance.

Task brief: Task 10 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-145732/TASK-WF-regenerateSource-20261203-145732.md: the section "## Task 10: Document --as in the command file and the user guide", its body and its "Acceptance criteria:" bullets, numbered T10.AC1, T10.AC2 and so on in source order. Read that section of the plan file yourself.
Global constraints: the plan's "## Constraints" section in /home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-145732/TASK-WF-regenerateSource-20261203-145732.md (read it).
Start sha: 1984d4a5fd7c8fd8a13b922759b416f16685966d
Diff against the start snapshot: the file /tmp/claude-1000/impl881/T10-diff.txt (the output of `git diff 1984d4a5fd7c8fd8a13b922759b416f16685966d -- src/superclaude/commands/worktrees.md docs/user-guide/commands.md tests/commands/test_worktrees_command.py`). Codegraph context: index_state: stale, checked_at: 2026-12-03T13:42:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-881, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-881. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: dependents of the changed symbols are in the touched files or their tests unless the diff file lists otherwise.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/commands/worktrees.md:15 anchor=scripts/worktree_cleanup.py:2069-2074 chk=n,y,n,n family=overstated-rules fix=replace the words the other rules still apply with wording that says under --as rule 3 is replaced by a local-commit count that must be readable and tracked edits no longer stop rule 5; also fix the eight rules paragraph of the user guide that says a worktree is removed only when all of these hold first=start origin=new: the new opening sentence says the label stands in for the merged pull request and the other rules still apply; under a reason rule 3 (nothing was added after the pull request) is replaced by a check that the local-commit count was read, and rule 5 lets tracked edits through, so the statement is not true as written.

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
