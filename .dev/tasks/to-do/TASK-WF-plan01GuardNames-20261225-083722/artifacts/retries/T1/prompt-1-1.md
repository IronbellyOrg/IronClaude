52048c2691867540b875b9f16c1dd7ee78c38779
Review one task for spec compliance.

Task brief: Task T1 is the section "## Task 1: Write every new and changed test expectation and save one failing run" of the plan file /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-083722/TASK-WF-plan01GuardNames-20261225-083722.md (lines 42 to 85; read it in full). Its AC ids are T1.AC1 to T1.AC4, the four bullets under "Acceptance criteria:" in source order (lines 82, 83, 84 and 85). In that plan `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-083722/artifacts/.
Global constraints: the section "## Constraints" of the same plan file (lines 17 to 38; read it in full).
Start sha: 52048c2691867540b875b9f16c1dd7ee78c38779
Diff against the start snapshot: the output of `git diff 52048c2691867540b875b9f16c1dd7ee78c38779 -- tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_require_orca_worktree_agent.py tests/skills/test_issue_orca_worktree.py`, saved byte for byte at /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-083722/artifacts/t1-diff.patch (625 lines; read it in full). The touched set also holds two new untracked files, to be read in full: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-083722/artifacts/t1-red.log and /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan01GuardNames-20261225-083722/artifacts/t1-red.md. The four changed test files are under /home/coder/workspaces/worktrees/IronClaude/issue-1775/.
Codegraph context
index_state: fresh
checked_at: 2026-12-25T08:48:29Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
call codegraph only when index_state: fresh, never to widen scope
Q2b: the diff changes no existing definition, signature or behaviour (it adds names and lifts five inline parameter lists to module-level names), so there is no dependent outside the diff to list.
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
