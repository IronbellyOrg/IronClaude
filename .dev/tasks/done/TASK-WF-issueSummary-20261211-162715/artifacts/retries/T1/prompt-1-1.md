72cab6b4ad9ded584de59c059f67c5aed6cb8e8a
Review one task for spec compliance.

Task brief: Task 1: Add the tested paragraph and the helper markers to pragmatic.md. Edit `src/superclaude/output-styles/pragmatic.md` (the one authored style). Insert the text of `./artifacts/tested-paragraph.txt` unchanged (title line, blank line, body line) inside the `### Artifact-based execution and handoffs` section, directly after its intro sentence and before `#### General artifact rules`. Then add `<!-- helper:begin -->` and `<!-- helper:end -->` lines, each on its own line with a blank line on both sides, around the blocks that go into the helper: the whole `### Artifact-based execution and handoffs` section (it ends before the `### Completion, testing, and quality gates` heading, and so carries the paragraph), the `### Subagent and delegation discipline` section, the `### Scope, authorization, and destructive actions` section and the `### Source truth, evidence, and uncertainty` section, so the helper keeps the save-to-files, evidence, scope and handoff rules. Do not place a marker inside a bullet or a block that an existing test pins: tests/commands/test_pragmatic_plain_english.py, tests/commands/test_sweep_command.py, tests/skills/test_review_prompt_overrides.py, tests/skills/test_review_severity_mapping.py and tests/skills/test_review_severity_rule.py. (`./artifacts/tested-paragraph.txt` is at /home/coder/workspaces/worktrees/IronClaude/issue-1273/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-162715/artifacts/tested-paragraph.txt.)
AC ids:
- T1.AC1: The contents of `./artifacts/tested-paragraph.txt` appear in `src/superclaude/output-styles/pragmatic.md` exactly once as one contiguous string.
- T1.AC2: The file has the same number of `<!-- helper:begin -->` and `<!-- helper:end -->` lines, strictly alternating (begin, end, begin, end), none nested.
- T1.AC3: `git diff` of `src/superclaude/output-styles/pragmatic.md` shows only added lines (the paragraph and the marker lines); no existing line is changed or removed.
- T1.AC4: `uv run pytest tests/commands/test_pragmatic_plain_english.py tests/commands/test_sweep_command.py tests/skills/test_review_prompt_overrides.py tests/skills/test_review_severity_mapping.py tests/skills/test_review_severity_rule.py tests/cli/test_install_keep.py tests/cli/test_install_user_setup.py -v` passes. (The implementer's saved run is at /home/coder/workspaces/worktrees/IronClaude/issue-1273/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-162715/artifacts/t1-test.log; you may re-run it with PYTHONDONTWRITEBYTECODE=1 and `-p no:cacheprovider`.)
Global constraints: Constraints of the plan: Out of scope: stripping Claude Code's note with CLAUDE_CODE_REMOVE_PROMPT_STRINGS, and renaming existing report files. Marker syntax: a line `<!-- helper:begin -->` and a line `<!-- helper:end -->`, never nested. The tested paragraph is stored byte-exact in `./artifacts/tested-paragraph.txt` (706 characters, title line, blank line, body line, no trailing newline); every check compares the exact text from that file, never a length. Edit only under `src/`, `tests/`, `docs/` and `Makefile`; `.claude/output-styles/` is a gitignored mirror, never staged. Do not change wording of `pragmatic.md` other than adding the paragraph and the marker lines; tests pin its communication wording, wrap-up headings and review-severity bullets.
Start sha: 72cab6b4ad9ded584de59c059f67c5aed6cb8e8a
Diff against the start snapshot: Run `git diff 72cab6b4ad9ded584de59c059f67c5aed6cb8e8a -- src/superclaude/output-styles/pragmatic.md` in /home/coder/workspaces/worktrees/IronClaude/issue-1273 (a read-only command; the snapshot is a git tree object). The task touched exactly one file, `src/superclaude/output-styles/pragmatic.md`, and the diff holds 16 added lines and no removed line: six marker lines each with blank lines around them, and the 3-line paragraph with surrounding blank lines inserted between the section intro sentence and `#### General artifact rules`. Codegraph context: index_state: fresh, checked_at: 2026-12-11T16:39:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1273, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1273. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: none (a Markdown style file defines no code symbols).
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
