bf66b3085b1edc2720669907fe4b3f33398dd49b
Review one task for spec compliance.

Task brief: Task T4 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-233905/TASK-WF-remediationSourc-20261225-233905.md (heading "## Task 4: Save a run in which the guard fails without the restore, then put the restore back", plan lines 74-85; read the task text there). Acceptance criteria, in plan order (plan lines 81-85; read their exact words there): T4.AC1 .dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/guard-fails-without-restore.log exists, shows that the run fails on `test_no_runner_test_leaves_a_copy_of_models_behind`, and ends with a nonzero exit code line. T4.AC2 ./artifacts/t4-sha256-before-after.txt holds two sha256 values, before the temporary removal and after the put-back, and they are equal. T4.AC3 the fixture in tests/skills/test_issue_research_runner.py again matches the first code block of the source section "Change" exactly. T4.AC4 with the restore back, `uv run pytest -p no:cacheprovider -q tests/skills/test_issue_research_runner.py` exits 0 with 0 failed; its output is saved to ./artifacts/t4-runner-file-after.log. T4.AC5 `git status --short` shows tests/skills/test_issue_research_runner.py as the only changed tracked file. The source is the file source.md in the package folder; its section "Change" starts at line 26. Paths starting with ./ are relative to the package folder /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-233905/.
Global constraints: The "## Constraints" section of the plan file named above (lines 17-27); read it there.
Start sha: bf66b3085b1edc2720669907fe4b3f33398dd49b
Diff against the start snapshot: No tracked file differs from the start snapshot: /home/coder/workspaces/worktrees/IronClaude/issue-1903/tests/skills/test_issue_research_runner.py has the same sha256 as at the start of the task (9c4a522b6348bbc221d92dcd75cf860ccd0187448212d38c91af31b2b4b7724f), after its seven restore lines (39-45) were removed for one run and put back. New untracked files, whose full contents are part of the diff: the log the task names, /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/guard-fails-without-restore.log (20 lines); and in the package folder ./artifacts/t4-guard-fails-without-restore.log (a byte-identical copy of that log, kept in the package because this prompt forbids reading .dev/troubleshoot/), ./artifacts/t4-guard-log-sha256.txt (output of sha256sum over the log and its copy), ./artifacts/t4-sha256-before-after.txt, ./artifacts/t4-runner-file-after.log, ./artifacts/t4-git-status.log (output of `git status --short`); each command log ends with an exit code line. Codegraph context: index_state: fresh; checked_at: 2026-12-25T23:55:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1903; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1903; call codegraph only when index_state: fresh, never to widen scope; the task left no symbol changed, so there are no dependents to list.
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
