7ca55d6a3669449a0455f0a387f3202c46fc4b3b
Review one task for spec compliance.

Task brief: Task 6 (id T6) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/TASK-WF-issueSummary-20261226-015542.md, lines 124 to 143; Read them. The AC ids T6.AC1 to T6.AC4 are the four bullets under its 'Acceptance criteria:' line (plan lines 140 to 143), in order. In the plan, './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-919/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/. 'The four labels of the What each answer does: lines' are the labels in the section '## In plain words' at the top of the delivery file.
Global constraints: The section '## Constraints' of the same plan file, lines 18 to 31; Read them.
Start sha: 7ca55d6a3669449a0455f0a387f3202c46fc4b3b
Diff against the start snapshot: The saved output of 'git diff 7ca55d6a3669449a0455f0a387f3202c46fc4b3b e76f2806c15aee33abff4060666fca42700bd6e9 -- docs .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log' (start snapshot against the tree under review) is /tmp/ic919/diff-T6-1.txt; Read it. The touched files, under /home/coder/workspaces/worktrees/IronClaude/issue-919/ : docs/designs/decide-call-sites.md (the delivery file; this task appended the section '## The question for the owner' with one ask block at the end and changed nothing else in it), .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py (new: the script that runs the six checks) and .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.log (new: its commands and output). You may Read the current files at those paths and run the script yourself from the repository root with 'uv run --no-project python .dev/tasks/to-do/TASK-WF-issueSummary-20261226-015542/artifacts/t6-checks.py' (it is read-only apart from two list files in a temp folder). Two things to know and to judge: (1) the plan's first 'nothing changed' command also names the folder of generated copies; the launch guard of this session refuses a shell call that names that folder, so the script reads the same answer from plain 'git status --short' and says so in a comment; (2) how the script decides which file a cited line number belongs to is described in a comment above that check; it is the implementer's rule and yours to test against the file. Codegraph context: index_state: fresh; checked_at: 2026-12-26T02:03:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-919; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-919; call codegraph only when index_state: fresh, never to widen scope; Q2b found no changed code symbol of the product (the task adds text to one Markdown file, and a check script and its log under the package's artifacts folder).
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
