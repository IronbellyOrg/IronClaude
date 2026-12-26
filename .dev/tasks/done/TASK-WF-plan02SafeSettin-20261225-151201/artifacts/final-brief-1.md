Final review of one finished implementation package, before it is archived. You are an independent reviewer; you did not produce this work.

Do not trust the implementer's report.

Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
Package root (the `./artifacts/` tokens of the ledger resolve against it): /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201

Read these in full, from disk, as they are now:

- The plan (8 tasks, with its `## Constraints` section): /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/TASK-WF-plan02SafeSettin-20261225-151201.md
- The ledger: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/progress.md
- Every delivery file the archive helper lists for this package:
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/CHANGELOG.md (the entry for sub-issue 1800 under `## [Unreleased]`)
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/docs/getting-started/upgrading.md
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_hooks.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_keep.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_user_setup.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/skills/ccsession-tag/retention.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_hooks.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_settings_write_safety.py
- The package's evidence logs under `./artifacts/` (t1-failing.log, t2-tests.log, t3-tests.log, t3-sync.log, t4-tests.log, t5-tests.log, t6-passing.log, t6-name-search.log, t6-by-hand.log, the `pytest-t*.args` files) and `./artifacts/codegraph.md`.
- Every file in `./artifacts/retries/T1/` to `./artifacts/retries/T8/` (saved reviewer prompts `prompt-1-1.md`, the `q0-head` files, and `T2/notes.md`). There is no `superseded-prompts/` folder and no `retry` record in the ledger.

The whole change is uncommitted in the working tree: `git diff HEAD -- src tests docs CHANGELOG.md` shows the tracked files, and `tests/cli/test_settings_write_safety.py` is a new untracked file.

What to do:

1. For every task T1 to T8, verify each of its acceptance criteria against the real current files and the logs, not against the ledger's own evidence tokens. A per-task `evidence=` line number is a pointer recorded when that task was reviewed, and a later task can move it, so a moved line number alone is never `issues`. The `- Start state: ...` bullet at the end of the acceptance criteria of Tasks 2 to 6 is that task's last acceptance criterion.
2. Check every item of the plan's `## Constraints` against the end state.
3. Apply the FINAL derived test to the notes file: a notes entry whose four answers are all `no` is cited `noted` and is not an unmet criterion; a notes entry with a confirmed `yes` is `issues` even when its line labels it minor. For that test, a finding is blocking only when one of these is confirmed with an anchor you Read back in the current files: output an acceptance criterion requires is absent or contradicts its text; a claim in delivered text or code is false against live source; code or a recipe this work added writes, changes mode of or deletes tracked or production data, mutates state outside the declared outputs, or exposes a secret; or the change violates a quoted plan constraint or explicit task instruction.
4. Saved prompts: line 1 of every `prompt-1-1.md` must be that task's start sha (the `T<id>: start sha=` value in the ledger). Compare the lines after that header and outside the slots with the reviewer template in /home/coder/.claude/skills/sc-implement-protocol/refs/qa.md (section "## Subagent prompt (when not inline)", the fenced block that starts `Review one task for spec compliance.`). The slots are: the task brief, the AC ids, the global constraints, the start sha, the diff text (which here includes a note on untracked files), the codegraph context block with the dependents line, the delta diff, the earlier findings and the saved-probe line. A difference only in blank lines or trailing whitespace is a note (cite it `noted`); any changed, added, removed or reordered non-blank template line is `issues`. How the prompts were delivered: each reviewer was started with one sentence telling it to read `./artifacts/review-briefs/T<id>-r1-1.md`, a byte-for-byte copy of the saved prompt without its first line (see `./artifacts/review-briefs/README.md`); check that each copy equals its saved prompt, and report the delivery method as a note if you judge it one.
5. Return `issues` when an acceptance criterion is unmet at the end state, when no evidence for it can be found in the current files or logs, when a later change contradicts it, when a `## Constraints` item is violated, or when a log cited on a task's latest `complete` line shows a failure at its outcome line. Never mark an unmet criterion as met. Do not rewrite per-task verdicts and do not review code quality beyond the above.

You may rerun the affected tests read-only. This session's guard refuses a shell command whose text holds the word ccsession, the word claude, or the name of the hook installer module, so run tests through the saved arguments files (`uv run pytest @<absolute path of ./artifacts/pytest-t6.args>`; add `-p no:cacheprovider` is already in the file) and read files with the Read and Grep tools. Never run the installer, `install-skill`, `update` or `doctor`, never run `./artifacts/t6_by_hand.sh`, and change no file.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T15:23:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope

Your final message is the whole result, in this form:

- First line: `FINAL: pass` or `FINAL: issues`.
- Then one line per acceptance criterion of every task: `T<id>.AC<k> met|unmet <path:line>` (repository-relative paths, or `./artifacts/<file>:<line>` for a log), with one short reason for any `unmet`.
- Then one line per `## Constraints` item: kept or violated, with a `path:line`.
- Then the notes entries (`noted` or `issues`), the saved-prompt comparison result per task, and anything you could not check.
