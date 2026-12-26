2a0812031bcd23bb4f83f827dd5714b8650a21d9
Review one task for spec compliance.

Task brief: Task 8 of the plan, lines 166 to 185 of /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/TASK-WF-issue1673Part02O-20261226-003555.md (read them: the task text and its eleven acceptance criteria, ids T8.AC1 to T8.AC11 in the order written). The two test logs the last criterion names are /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/t8-red.log and t8-green.log in the same folder. The rules documents the task names are in the repository root /home/coder/workspaces/worktrees/IronClaude/issue-1673; the frozen plan is .dev/eval-workspaces/exp-claim-preflight/plan.md there.
Global constraints: the `## Constraints` section of the plan, lines 17 to 31 of /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/TASK-WF-issue1673Part02O-20261226-003555.md (read them)
Start sha: 2a0812031bcd23bb4f83f827dd5714b8650a21d9
Diff against the start snapshot: saved as /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/t8-diff.patch (read it; it holds what Task 8 added to the two delivery files, which earlier tasks created). For line numbers read the files themselves: /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/collect.py and test_collect.py in the same folder. Task 8 also added a section to a third file that this diff does not show: /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/plan-faults.md (read its last section, marked M11; it is the file the plan's Constraints name for faults found in the frozen plan). Dependents outside the touched files: none (codegraph index fresh at 2026-12-26T00:47:40Z; nothing in the repository imports either file).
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
