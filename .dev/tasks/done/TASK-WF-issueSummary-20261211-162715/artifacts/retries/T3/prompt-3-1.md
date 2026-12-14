b882faed5e8a3802d65d502adff1bffbb3858edc
Review one task for spec compliance.

Task brief: Task 3: Generate and keep the helper asset in the source tree. Run `uv run python src/superclaude/cli/pragmatic_helper.py --write` to create `src/superclaude/output-styles/pragmatic-helper.md` and keep it in the working tree. If the generator rejects the result as over 9,000 characters, fix the marker choice in `src/superclaude/output-styles/pragmatic.md` as Task 1 describes and generate again; never hand-edit the helper file. Because `install_output_styles` (`src/superclaude/cli/install_user_setup.py:205`) copies the whole `output-styles/` tree and `pyproject.toml:85-86` force-includes all of `src` in the wheel, the file installs and ships with no change to either.
AC ids:
- T3.AC1: `src/superclaude/output-styles/pragmatic-helper.md` exists and its full text is at most 9,000 characters (checked with Python `len()` on the decoded text).
- T3.AC2: It contains the contents of `./artifacts/tested-paragraph.txt` exactly once, the headings `### Subagent and delegation discipline` and `### Artifact-based execution and handoffs`, and the sentence `WRITE YOUR OUTPUT, THEN STOP.`.
- T3.AC3: It does not contain the text `REQUIRED RESPONSE STYLE. MANDATORY` (the heading of the Communication section's rules), because the helper carries work rules, not the communication rules.
- T3.AC4: `uv run python src/superclaude/cli/pragmatic_helper.py --check` exits 0.
Notes for the reviewer: `./artifacts/tested-paragraph.txt` is /home/coder/workspaces/worktrees/IronClaude/issue-1273/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-162715/artifacts/tested-paragraph.txt. The helper file was first created while the previous task (Task 2) ran the generator for its own acceptance check, so it is already present in the start snapshot and this task's diff is empty; the task re-ran `--write` and the output was byte-identical (sha256 9169d32d21b6be8623b9fdc4e8c7b0005e4e458d9ad3130886eeb7ba5ba36816). An empty diff whose acceptance criteria are all met by a cited live-source `path:line` is compliant, so judge each AC from the live file and by running the read-only checks yourself (Python `len()`, `grep -c`, and `uv run python src/superclaude/cli/pragmatic_helper.py --check` with PYTHONDONTWRITEBYTECODE=1). The implementer's saved check run is /home/coder/workspaces/worktrees/IronClaude/issue-1273/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-162715/artifacts/t3-check.log; verify rather than trust it. Do not run `--write`.
Global constraints: Constraints of the plan: Out of scope: stripping Claude Code's note with CLAUDE_CODE_REMOVE_PROMPT_STRINGS, and renaming existing report files. The tested paragraph is stored byte-exact in `./artifacts/tested-paragraph.txt` (706 characters); every check compares the exact text from that file, never a length. Sizes are counted in characters (`len()` of the decoded text), not bytes. The cap applies to the whole generated file. Generation runs at development time, not at install time, so `_copy_tree` in `src/superclaude/cli/install_user_setup.py` needs no change. Edit only under `src/`, `tests/`, `docs/` and `Makefile`; `.claude/output-styles/` is a gitignored mirror, never staged. Do not change wording of `pragmatic.md` other than adding the paragraph and the marker lines.
Start sha: b882faed5e8a3802d65d502adff1bffbb3858edc
Diff against the start snapshot: Run `git diff b882faed5e8a3802d65d502adff1bffbb3858edc -- src/` in /home/coder/workspaces/worktrees/IronClaude/issue-1273 (read-only; the snapshot is a git tree object). The expected result is empty: no file under `src/` changed since the snapshot. The deliverable is the live file `src/superclaude/output-styles/pragmatic-helper.md` (7,734 characters, untracked), which you read with the Read tool. Codegraph context: index_state: fresh, checked_at: 2026-12-11T16:39:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1273, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1273. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: none (a generated Markdown file defines no code symbols).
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
