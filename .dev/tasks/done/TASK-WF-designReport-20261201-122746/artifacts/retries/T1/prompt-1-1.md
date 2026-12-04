dee011120e15f63bcb826b46ae90541b3448ab55
Review one task for spec compliance.

Task brief: Task 1 "Add the bounded tail reader to audit.py" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-122746/TASK-WF-designReport-20261201-122746.md, plan lines 31 to 44 (read them in full: the task text is line 33, the acceptance criteria are lines 36 to 44). AC ids by plan line: T1.AC1 = line 36, T1.AC2 = line 37, T1.AC3 = line 38, T1.AC4 = line 39, T1.AC5 = line 40, T1.AC6 = line 41, T1.AC7 = line 42, T1.AC8 = line 43, T1.AC9 = line 44. The behaviour the task text points to is section 5 of /home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-122746/source.md (5.1 to 5.5).
Global constraints: the plan's "## Constraints" section, plan lines 17 to 27 of the same plan file (read them in full).
Start sha: dee011120e15f63bcb826b46ae90541b3448ab55
Diff against the start snapshot: the diff for tracked files and the full contents of the one new untracked file (tests/issue_watch/test_audit_reader.py) are in /home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-122746/artifacts/review-diffs/T1-r1-1.diff (read it in full; the live files are under /home/coder/workspaces/worktrees/IronClaude/issue-816). This is a read-only review: do not edit any file.
Codegraph context: index_state: fresh; checked_at: 2026-12-01T13:39:10Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-816; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-816. Call codegraph only when index_state: fresh, never to widen scope. Dependents of AuditLog outside the touched files (all only instantiate it; the change only adds names): build_deps, reset_command and status_command in src/superclaude/cli/issue_watch/cli.py, make_deps in tests/issue_watch/conftest.py, factory in tests/issue_watch/test_first_run.py, the tests in tests/issue_watch/test_audit.py.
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
