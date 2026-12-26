Final review of one finished implementation package, before it is archived. You are an independent reviewer; you did not produce this work.

Do not trust the implementer's report.

Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
Package root (the `./artifacts/` tokens of the ledger resolve against it): /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735

Read these in full, from disk, as they are now:

- The plan (8 tasks, with its `## Constraints` section): /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/TASK-WF-plan03PinnedPlug-20261225-195735.md
- The ledger: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/progress.md
- Every delivery file the archive helper lists for this package:
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/CHANGELOG.md (the entry for sub-issue 1801 under `## [Unreleased]`)
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/docs/getting-started/installation.md
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_user_setup.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/issue_watch/launch.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/user_settings_defaults.json
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/test_install_user_setup.py
  - /home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/issue_watch/test_find_orca_parity.py
- The package's evidence files under `./artifacts/` (t1-plugin-review.md, t1-fetch.log, t1-git-status.log, t2-failing.log, t3-tests.log, t3-tests-without-task4.log, t4-tests.log, t5-tests.log, t6-passing.log, t6-parity.log, t6-by-hand.log, t7-checks.log, the helper files t1_fetch.sh, t6_run.sh, t6_by_hand.py) and `./artifacts/codegraph.md`.
- Every file in `./artifacts/retries/T1/` to `./artifacts/retries/T8/`: the saved reviewer prompts (`prompt-1-1.md` for every task; `prompt-2-1.md` and `prompt-2-2.md` for Tasks 6 and 7; `prompt-2-1.md` for Task 8), the `q0-head` files, the notes files (`T1/notes.md`, `T4/notes.md`, `T7/notes.md`), and for Tasks 6, 7 and 8 the review files (`review-1.md`, `review-2.md`), the probe files and the repair files (`repair-2-1.md` in T6 and T7). There is no `superseded-prompts/` folder and no `retry` record in the ledger: Tasks 6, 7 and 8 each had one in-place fix pass after their first review, and Tasks 6 and 7 one in-place repair after their second review; nothing was reverted. Judge what was changed in those passes against the plan like any other delivered text.

The whole change is uncommitted in the working tree: `git diff HEAD -- src tests docs CHANGELOG.md` shows the tracked files; no product file is new.

What to do:

1. For every task T1 to T8, verify each of its acceptance criteria against the real current files and the logs, not against the ledger's own evidence tokens. A per-task `evidence=` line number is a pointer recorded when that task was reviewed, and a later task can move it, so a moved line number alone is never `issues`. The `- Start state: ...` bullet at the end of the acceptance criteria of Tasks 3 to 6 is that task's last acceptance criterion. Task 2's criteria ask for a run that fails on the unchanged code (`./artifacts/t2-failing.log`); that log shows failures on purpose. Task 3 allows one named test to fail until Task 4 (`./artifacts/t3-tests.log`); the ledger cites `./artifacts/t3-tests-without-task4.log` for the same selection without that test.
2. Check every item of the plan's `## Constraints` against the end state. The items that start "For whoever commits this work" and "For whoever opens the pull request" describe later steps that have not happened yet; mark them `not yet due`, not violated.
3. Apply the FINAL derived test to the notes files: a notes entry whose four answers are all `no` is cited `noted` and is not an unmet criterion; a notes entry with a confirmed `yes` is `issues` even when its line labels it minor. For that test, a finding is blocking only when one of these is confirmed with an anchor you Read back in the current files: output an acceptance criterion requires is absent or contradicts its text; a claim in delivered text or code is false against live source; code or a recipe this work added writes, changes mode of or deletes tracked or production data, mutates state outside the declared outputs, or exposes a secret; or the change violates a quoted plan constraint or explicit task instruction.
4. Saved prompts: line 1 of every `prompt-<k>-<j>.md` must be that task's start sha (the `T<id>: start sha=` value in the ledger). Compare the lines after that header and outside the slots with the reviewer template in /home/coder/.claude/skills/sc-implement-protocol/refs/qa.md (section "## Subagent prompt (when not inline)", the fenced block that starts `Review one task for spec compliance.`). The slots are: the task brief, the AC ids, the global constraints, the start sha, the diff text (which here includes a note on untracked files), the codegraph context block with the dependents line, the delta diff, the earlier findings and the saved-probe line. A difference only in blank lines or trailing whitespace is a note (cite it `noted`); any changed, added, removed or reordered non-blank template line is `issues`. How the prompts were delivered: each reviewer was started with one sentence telling it to read `./artifacts/review-briefs/T<id>-r<k>-<j>.md`, a byte-for-byte copy of the saved prompt without its first line (see `./artifacts/review-briefs/README.md`); check that each copy equals its saved prompt, and report the delivery method as a note if you judge it one.
5. Return `issues` when an acceptance criterion is unmet at the end state, when no evidence for it can be found in the current files or logs, when a later change contradicts it, when a `## Constraints` item is violated, or when a log cited on a task's latest `complete` line shows a failure at its outcome line. Never mark an unmet criterion as met. Do not rewrite per-task verdicts and do not review code quality beyond the above.

You may rerun the affected tests read-only, only in this form, from the repository root: `PYTHONDONTWRITEBYTECODE=1 uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest tests/cli/test_install_user_setup.py tests/issue_watch/test_find_orca_parity.py tests/observe/test_adapter.py -q -p no:cacheprovider`. Read files with the Read and Grep tools. Never run the installer, `install-skill`, `update` or `doctor`, never run `./artifacts/t6_run.sh`, `./artifacts/t6_by_hand.py` or `./artifacts/t1_fetch.sh`, use no network, and change no file.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T20:12:04Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope

Your final message is the whole result, in this form:

- First line: `FINAL: pass` or `FINAL: issues`.
- Then one line per acceptance criterion of every task: `T<id>.AC<k> met|unmet <path:line>` (repository-relative paths, or `./artifacts/<file>:<line>` for a log), with one short reason for any `unmet`.
- Then one line per `## Constraints` item: kept, violated or not yet due, with a `path:line`.
- Then the notes entries (`noted` or `issues`), the saved-prompt comparison result per task, and anything you could not check.
