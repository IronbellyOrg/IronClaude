00142ee8f4320b094cae893ba350cdea56c9b178
Review one task for spec compliance.

Task brief: Task T2 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-233905/TASK-WF-remediationSourc-20261225-233905.md (heading "## Task 2: Make default_config_dir save and restore sys.modules["models"] around each test", plan lines 42-53; read the task text there). Acceptance criteria: T2.AC1 "The fixture in tests/skills/test_issue_research_runner.py matches the first code block of the source section "Change" exactly." T2.AC2 "The short selection gives 3 passed and exit code 0; its output is saved to ./artifacts/t2-short-selection-after.log." T2.AC3 "tests/skills/test_issue_research_jev.py is unchanged and still imports `default_config_dir` at line 24." T2.AC4 "`uv run ruff check tests/skills/test_issue_research_runner.py` reports no error." T2.AC5 "`git status --short` shows tests/skills/test_issue_research_runner.py as the only changed tracked file." The source is the file source.md in the package folder; its section "Change" starts at line 26. Paths starting with ./ are relative to the package folder /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-233905/.
Global constraints: The "## Constraints" section of the plan file named above (lines 17-27); read it there.
Start sha: 00142ee8f4320b094cae893ba350cdea56c9b178
Diff against the start snapshot: One tracked file differs, /home/coder/workspaces/worktrees/IronClaude/issue-1903/tests/skills/test_issue_research_runner.py: one hunk `@@ -36,6 +36,13 @@` that adds seven lines after the line `monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)` (now lines 39-45 of the file; read the file for the current text). New untracked files, whose full contents are part of the diff, all in the package folder: ./artifacts/t2-short-selection-after.log (output of the short selection plus an exit code line), ./artifacts/t2-ruff-check.log (output of the ruff check plus an exit code line), ./artifacts/t2-git-status.log (output of `git status --short` after the edit). Codegraph context: index_state: fresh; checked_at: 2026-12-25T23:55:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1903; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1903; call codegraph only when index_state: fresh, never to widen scope; dependents of the changed symbol default_config_dir not in the diff: tests/skills/test_issue_research_jev.py (imports it by name at line 24).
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
