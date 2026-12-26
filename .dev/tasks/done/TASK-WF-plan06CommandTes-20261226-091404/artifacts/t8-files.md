# Files changed by this plan

## Tracked files that changed (`t8-diff-names.md`)

- `tests/cli/eval/conftest.py`
- `tests/cli/eval/test_exit_codes.py`
- `tests/cli/eval/test_no_mcp_skip.py`
- `tests/cli/eval/test_no_pty_exclusion.py`
- `tests/cli/eval/test_retention_policy.py`
- `tests/cli/eval/test_single_command.py`

Nothing under `src/` or `docs/`. `t8-tasks-diff.txt` is empty: no tracked file under `.dev/tasks` changed.

## New untracked lines

Found with `grep -vxFf <the '^?? ' lines of t1-untracked.txt> t8-untracked.txt` (the same comparison, done on a listing taken again after the first review of this task). Besides the 6 ` M` lines of the tracked files above it gives these 82 lines:

```
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T1/notes.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T1/prompt-1-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T2/notes.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T2/prompt-1-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T2/q0-head
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T3/prompt-1-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T3/q0-head
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T4/notes.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T4/prompt-1-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T4/q0-head
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/notes.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/probe-1-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/prompt-1-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/prompt-2-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/q0-head
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T5/review-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T6/notes.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T6/prompt-1-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T6/q0-head
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/probe-1-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/prompt-1-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/prompt-2-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/q0-head
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T7/review-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T8/prompt-1-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T8/q0-head
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/retries/T8/review-1.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t1-baseline.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t1-format.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t1-green.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t1-home.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t1-ruff.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t1-uv-cache.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t1-uv-under-temp-home.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t2-format.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t2-green.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t2-red.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t2-ruff.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t2-src-restored.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t3-dependents.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t3-format.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t3-green.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t3-red.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t3-ruff.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t3-src-restored.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t4-format.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t4-green.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t4-red.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t4-ruff.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t4-src-restored.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t5-format.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t5-green.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t5-no-guard-text.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t5-red.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t5-ruff.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t6-format.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t6-green.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t6-no-guard-text.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t6-no-new-folder.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t6-red.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t6-ruff.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t7-bad-flag.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t7-clean.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t7-format.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t7-row-errored.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t7-ruff.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t7-unexpected-pass.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t7-xfail-final.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t7-xfail.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-diff-names.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-eval-tests.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-files.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-format.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-lint.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-no-guard.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-no-new-folder.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-no-skips.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-pr-notes.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-sync.md
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-tasks-diff.txt
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-untracked.txt
?? .dev/tasks/to-do/TASK-WF-plan06CommandTes-20261226-091404/artifacts/t8-verify-sync.md
```

Every one of them is in this package's folder and was written by this run: the evidence files `t1-*` to `t8-*` written after the first listing, and the files under `artifacts/retries/T1` to `T8` (saved reviewer prompts, notes, review and probe files, `q0-head`).

New lines outside this package's folder: 0. So there is no path written by someone else to report.

Written after this listing, in this package's folder, and so not in the list: `artifacts/retries/T8/probe-1-1.md`, `artifacts/retries/T8/prompt-2-1.md` (the prompt of the second review of this task) and, if that review leaves notes, `artifacts/retries/T8/notes.md`.

## Limits of this check

- An edit to a file that was already untracked at the first listing (for example `progress.md` of this package, or a file under `.dev/issues/`) is not seen.
- Paths that git ignores (for example `.dev/evidence/`, where the raw copies of the evidence files are, and the copies that `make sync-dev` writes into the project's Claude folder) are not seen.
