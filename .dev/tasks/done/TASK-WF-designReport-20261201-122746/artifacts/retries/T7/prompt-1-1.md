0b62d5f94e937519c4f6ee8e40abf331139113b2
Review one task for spec compliance.

Task brief: Task 7 "Update the runbook for alerting, the shadow check and the exit list" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-122746/TASK-WF-designReport-20261201-122746.md, plan lines 121 to 132 (read them in full: the task text is line 125, the acceptance criteria are lines 128 to 132). AC ids by plan line: T7.AC1 = line 128, T7.AC2 = line 129, T7.AC3 = line 130, T7.AC4 = line 131, T7.AC5 = line 132. The task text points to the documentation list of section 10 of /home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-122746/source.md, and to FR-9, FR-12, FR-14, FR-17 and FR-19 and Appendix A of /home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/issues/816/worker-spec/merged-requirements.md. The documented behaviour and the snippet must agree with the code of Tasks 1 to 5 in /home/coder/workspaces/worktrees/IronClaude/issue-816/src/superclaude/cli/issue_watch/ (audit.py, cycle.py, cli.py, dispatch.py).
Global constraints: the plan's "## Constraints" section, plan lines 17 to 27 of the same plan file (read them in full).
Start sha: 0b62d5f94e937519c4f6ee8e40abf331139113b2
Diff against the start snapshot: the diff of the one touched file docs/designs/issue-watcher-setup.md is in /home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-122746/artifacts/review-diffs/T7-r1-1.diff (read it in full; the live file is under /home/coder/workspaces/worktrees/IronClaude/issue-816). There is no untracked file. This is a read-only review: do not edit any file. The result of `make test` and `make lint` is in /home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-122746/artifacts/t7-checks.log (the implementer's own log: check it against a run of your own only if you can).
Codegraph context: index_state: fresh; checked_at: 2026-12-01T13:39:10Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-816; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-816. Call codegraph only when index_state: fresh, never to widen scope. This task changes documentation only: no symbol changed and there are no dependents.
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
