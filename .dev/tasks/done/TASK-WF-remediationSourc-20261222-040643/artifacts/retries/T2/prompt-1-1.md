9a662c638900a9c07be26453d746932cd7d8d558
Review one task for spec compliance.

Task brief: Task 2 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-040643/TASK-WF-remediationSourc-20261222-040643.md, lines 47-65 (read them in full). Its eight acceptance criteria are T2.AC1 to T2.AC8, in order, the bullets under "Acceptance criteria:" (lines 58-65). The plan source is /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-040643/source.md. The evidence file the task owns is /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-040643/artifacts/t2-negative-witness.log (cited in the plan as ./artifacts/t2-negative-witness.log).
Global constraints: the plan's "## Constraints" section, lines 17-25 of the same plan file (read them in full).
Start sha: 9a662c638900a9c07be26453d746932cd7d8d558
Diff against the start snapshot: the complete unified diff of this task is the file /home/coder/workspaces/worktrees/IronClaude/issue-1558/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-040643/artifacts/review-diffs/T2-r2-1.patch (142 lines; read it in full). It touches src/superclaude/cli/asks/decision_commands.py and tests/asks/test_decision_view.py. The live files are in /home/coder/workspaces/worktrees/IronClaude/issue-1558. Codegraph context: index_state=fresh checked_at=2026-12-22T15:25:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1558 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1558; call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: Q2b found the three callers of _read_world (_build, _answer, _decided in decision_commands.py), all unchanged; _damage was not changed.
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
