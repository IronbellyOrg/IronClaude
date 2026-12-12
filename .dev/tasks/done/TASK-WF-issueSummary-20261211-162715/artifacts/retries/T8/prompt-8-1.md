2a8fa28e63a008bd79ff64aaf88e10f931cd5b91
Review one task for spec compliance.

Task brief: Task 8: Extend the install and keep tests for the helper file. Edit three test files. In `tests/cli/test_install_user_setup.py`, next to `test_output_style_installs` (line 69), add a test that `install_output_styles(home=tmp_path)` installs `~/.claude/output-styles/pragmatic-helper.md` byte-identical to `src/superclaude/output-styles/pragmatic-helper.md` (the file's `PKG` constant already points at the source package). In `tests/unit/test_cli_install.py`, add `pragmatic-helper.md` to the `output-styles` names in `_PACKAGE_RESOURCES` (the `_names("""pragmatic.md""")` block near lines 141-144) so the baseline-resources parametrised tests (lines 1006-1015) and the missing-source test (lines 1052-1058) cover it. In `tests/cli/test_install_keep.py`, in the output-styles section (lines 108-166), add a test that an edited installed `pragmatic-helper.md` is kept without force and named in the `differ from this version` message, and saved aside and replaced with force, so the keep and backup semantics hold for the new file as for `pragmatic.md`.
AC ids:
- T8.AC1: `uv run pytest tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py tests/unit/test_cli_install.py -v` passes.
- T8.AC2: `tests/cli/test_install_keep.py` has a case whose edited-helper file is untouched after a no-force install and has exactly one backup after a forced install.
Notes for the reviewer: Get the diff with `git diff 2a8fa28e63a008bd79ff64aaf88e10f931cd5b91 -- tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py tests/unit/test_cli_install.py` (these three tracked files are the only ones this task changed; a whole-`tests/` diff shows spurious "deletions" of the untracked new test files from earlier tasks, which are in the snapshot, so ignore those). Run the AC1 command yourself with `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`; the implementer's saved run is /home/coder/workspaces/worktrees/IronClaude/issue-1273/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-162715/artifacts/t8-check.log (verify rather than trust it). Do not modify any file. To judge whether `_PACKAGE_RESOURCES` now covers the helper in the baseline-resources parametrised tests and the missing-source test, read how those tests use `_PACKAGE_RESOURCES` in `tests/unit/test_cli_install.py` (around the lines named in the brief; the line numbers have since moved by a few lines).
Global constraints: Constraints of the plan: Out of scope: stripping Claude Code's note with CLAUDE_CODE_REMOVE_PROMPT_STRINGS, and renaming existing report files. Edit only under `src/`, `tests/`, `docs/` and `Makefile`. `_copy_tree` in `src/superclaude/cli/install_user_setup.py` needs no change. Do not change wording of `pragmatic.md`.
Start sha: 2a8fa28e63a008bd79ff64aaf88e10f931cd5b91
Diff against the start snapshot: see the notes above: three tracked test files changed (additions: one test in `test_install_user_setup.py`; one name in `_PACKAGE_RESOURCES` in `test_cli_install.py`; a `HELPER_STYLE` constant and two tests in `test_install_keep.py`). Codegraph context: index_state: fresh, checked_at: 2026-12-11T16:39:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1273, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1273. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: none (test-only additions).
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
