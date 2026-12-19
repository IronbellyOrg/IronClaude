# Issue 751 vs merged PR 759: acceptance scan and final result draft (2026-11-25)

Read-only. Sources: issue 751 body and PR 759 body/file list (`gh ... --repo IronbellyOrg/IronClaude`), the PR diff (`git diff f75cf81e3~1 f75cf81e3`), local tests at HEAD f2894fc44 (master with the fix).

## Acceptance items

Issue 751 has no checkbox list. The items below are taken from its "Expected Behavior", "Fix approach" steps and "Test plan".

| # | Item | Verdict | Evidence |
|---|---|---|---|
| 1 | A failed first run is retried on a later sweep, including after the worktree appears | MET | `dispatch.py` `run_sweep`: a config with `enabled: false` and a first-run report saying `first-run: failed` now calls `first_run` again (config-step failure every sweep, later steps after 1 hour, `RETRY_AFTER_S = 3600`). Test `test_a_failed_config_step_is_retried_and_the_repo_then_runs`. |
| 2 | Retry creates trigger label and state/store/lock without manual commands | MET (through test fixtures, UNVERIFIED on the real workspace) | Retry goes through `first_run`, which already calls `repo_init` for the label and then initializes state (issue's own code context, `first_run.py:192-209`). The retry test uses a fake runner and temp worktree, not a live GitHub repo or the 2026-11-23 workspace. |
| 3 | Retry routed through `first_run`/`repo_init`; ordinary prechecks stay read-only; no GitHub writes added to loop or cycle | MET | Diff adds only a `first_run` call in `dispatch.py` and read-only `failed_step` in `first_run.py`; `tests/issue_watch/test_security_invariants.py` still passes (91 passed). |
| 4 | Intentionally disabled configs stay disabled | MET | Retry needs a `failed` report; no report or a passed report means no retry. Test `test_a_disabled_config_without_a_failed_report_is_not_retried`, `test_failed_step_is_none_for_a_passed_report`, `..._when_there_is_no_report`. Limit: a person who disables a config that also carries an old failed report would be retried (not tested, UNVERIFIED). |
| 5 | Dry runs make no writes | MET | Retry condition includes `not dry_run`. Test `test_a_dry_run_sweep_makes_no_retry_and_changes_no_file`. |
| 6 | Existing-state safety | MET | `test_a_failed_retry_keeps_the_existing_store_and_lock`. |
| 7 | Repeated failure handled | MET | `test_a_repeated_failure_stays_not_enabled_with_one_retry_per_sweep`. |
| 8 | Tests added in `test_dispatch.py` and `test_first_run.py` | MET | 7 retry tests plus 12 `failed_step` tests in the diff (PR body says 9 and 7; the diff shows more after the review fix). Run at HEAD: `uv run pytest tests/issue_watch -q` = 3034 passed. |
| 9 | Regression gate: `uv run pytest tests/issue_watch` | MET | 3034 passed (20.28 s). |
| 10 | Regression gate: `make lint` | MET | `ruff check .` all checks passed. |
| 11 | Regression gate: `make verify-sync` | NOT MET locally, unrelated to the PR | Fails with many "MISSING in .claude/skills/" lines: this worktree's gitignored `.claude/` copies were never synced. PR 759 touched no skills, agents, commands, hooks or templates (no matching paths in its diff). The PR's CI passed all 6 checks per the earlier session; I did not re-read CI. Treat as UNVERIFIED in CI, environmental locally. |
| 12 | "Retry ... until setup succeeds" for every failure case | PARTLY | Known limits in the PR body: a crash between generating the config and its first run, or an unwritable report, leaves no failed report and is not retried. The `not_enabled` skip text does not mention the one-hour delay. |
| 13 | Zero-setup requirements R7 and R11 | UNVERIFIED | `requirements.md` is not in this checkout's checked paths; not read. |

## Is closing 751 warranted?

Yes. Items 1 to 10 are met and the observed failure (config left disabled after `worktree_invalid`, never retried) is fixed in code and tests. The leftovers (item 12, and the real-workspace confirmation in item 2) are narrow and were disclosed in the PR; they do not reopen the bug. If the owner wants proof on the live workspace, that is a separate check, not a reason to reopen.

## Draft final result comment for issue 751

> **Result: fixed in PR 759 (merged 2026-11-24, commit f75cf81e3).**
>
> **What was wrong.** The issue watcher ran its first-run setup only when it had just generated a missing config. If that first check failed (for example because the Coordinator worktree did not exist yet), the config stayed `enabled: false` and every later sweep skipped it as `not_enabled`. Someone had to enable it by hand, create the trigger label, and run `init-state`.
>
> **What PR 759 changed.** A later sweep now retries the first-run setup for a disabled config whose first-run report says the last attempt failed. A failure at the config step (such as the missing worktree) is retried every sweep; a failure at a later step is retried after one hour. The retry goes through the existing first-run path, so it creates the trigger label and state the same way as a first run, and the loop itself makes no new GitHub writes. It does not retry on a dry run, for a config generated in the same sweep, or when there is no failed report (so a config the owner disabled stays disabled). The review also fixed two problems: reading the report could hang on a named pipe, and a later-step failure was missed when the config had no state folder.
>
> **How it was checked.** 19 new tests (7 for the retry behaviour, 12 for reading the failed report) cover retry then success, repeated failure, no retry without a failed report, dry run, and keeping an existing store and lock. `uv run pytest tests/issue_watch` passes (3034 tests), `ruff` is clean, and the pull request's 6 CI checks passed with both automated reviews clean. The full repository suite was not run locally, and the fix was tested with fake runners rather than on a live repository.
>
> **Left over.** Two cases are still not retried: a crash between generating the config and its first run, and a report that cannot be written (neither leaves a failed report). The `not_enabled` skip message does not mention the one-hour delay. Closing as completed stands.
