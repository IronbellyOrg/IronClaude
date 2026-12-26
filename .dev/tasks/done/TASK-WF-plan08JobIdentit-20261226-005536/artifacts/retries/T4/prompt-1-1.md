85151c908c1ad38783cb31671b4700c7f4789091
Review one task for spec compliance.

Task brief: Task 4 of the plan file /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/TASK-WF-plan08JobIdentit-20261226-005536.md: the whole section that starts at the heading '## Task 4:' and runs to the end of the task (the last bullet under 'Acceptance criteria:'). Read it in full. Its AC ids are T4.AC1 to T4.AC6, the six bullets under 'Acceptance criteria:' in order. Paths in the task that start with ./artifacts/ are relative to the package folder /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536 (the retries folder inside it stays forbidden). The checkout root is /home/coder/workspaces/worktrees/IronClaude/issue-1775. Explicit task instructions added after the plan: the coordinator's orders in /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/t2-coordinator-order.md (read it in full, the section 'Later orders' included). They matter for this task in three ways: (a) the coordinator allowed one extra file, tests/hooks/test_launch_job_identity_stdin.py, so the changed files of the whole plan are the three files of the Constraints plus that file; (b) the worker's launch guard refuses the two test commands of tests/cli/test_install_hooks.py, so the coordinator ran them and ./artifacts/t4-run-note.md holds the coordinator's result as relayed, which you cannot rerun through the worker's guard but may rerun yourself if your session allows it; (c) the coordinator asked that the exit statuses of the three full-size timed events are compared before and after, and that the report says what the fast path costs.
Global constraints: The section '## Constraints' of the same plan file. Read it in full.
Start sha: 85151c908c1ad38783cb31671b4700c7f4789091
Diff against the start snapshot: The start snapshot is the tree named by the start sha (taken after Task 3 was complete). The complete output of git diff of that tree against the working file for the one product file of this task, plugins/superclaude/hooks/scripts/launch-job-identity.sh, is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/t4-diff.patch (read it in full). Untracked files this task wrote, in the package folder: ./artifacts/t4-sync.log, ./artifacts/t4-acceptance.log (the acceptance set, the speed test, then the extra test file with its lint), ./artifacts/t4-run-note.md, ./artifacts/t4-timing.md, ./artifacts/t4-status.txt (git status, the cmp of the two script files, their modes) and ./artifacts/t4-coordinator-commands.md. The script before this plan is the one at HEAD: git show HEAD:src/superclaude/hooks/scripts/launch-job-identity.sh.
Codegraph context: index_state=fresh checked_at=2026-12-26T01:03:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1775 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1775. call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (a shell script has no graph symbols): dependents of the plugin copy outside the diff are the plugin equality test in tests/cli/test_install_hooks.py (test_launch_identity_script_is_packaged_listed_executable_and_mirrored) and the plugin's hook list; neither is changed.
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
