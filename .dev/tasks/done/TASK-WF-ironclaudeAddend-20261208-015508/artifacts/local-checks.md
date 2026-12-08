# Local checks (Task 9)

All commands ran from the repo root `/home/coder/workspaces/worktrees/IronClaude/issue-1223` through `/tmp/ironclaude-t9-run.sh`, which saves the command, the output and the real exit status in `./artifacts/`. Earlier per-task logs: `t4-severity-static.log`, `t7-confirmation-channels.log`, `t8-targeted.log`, `t8-mutation-check.log`.

## Passed

| # | Command | Exit | Result | Log line |
|---|---|---|---|---|
| 1 | `make sync-dev` | 0 | pass | `./t9-1-sync-dev.log` last line `rc=0` |
| 2 | `make verify-sync` | 0 | pass ("All components in sync.") | `./t9-2-verify-sync.log` |
| 3 | `uv run pytest tests/skills/test_confirmation_channels.py tests/skills/test_worker_contract.py tests/skills/test_implement_severity_static.py tests/skills/test_task_workspace_lifecycle.py -q -p no:cacheprovider` | 0 | pass, 1345 passed | `./t9-3-targeted-pytest.log` ("1345 passed in 4.11s") |
| 4 | `make lint` | 0 | pass ("All checks passed!"; includes lint-architecture) | `./t9-4-lint.log` |
| 5 | `make lint-architecture` | 0 | pass (5 warnings, policy compliant) | `./t9-6-lint-architecture.log` |
| 6 | `make test` | 0 | pass, 34587 passed, 70 skipped, 2 xfailed in 32m50s | `./t9-7-make-test.log` ("34587 passed, 70 skipped, 2 xfailed") |

## Failed

| # | Command | Exit | Result | Log line |
|---|---|---|---|---|
| 7 | `make verify-deps` | 2 | FAIL | `./t9-5-verify-deps.log`: "FAIL: new top-level dependencies detected outside AC3 allow-list: + py-cpuinfo2" |

This failure is negative evidence. It is not waived, not skipped and not a pass.

Cause: the checkout `.venv` now holds the dev dependencies. `make install` (the earlier release-sync job, with the coordinator's go, recorded in `../../../done/TASK-WF-resolveTheInProg-20261207-232448/artifacts/t2-make-install.log`) installed `pytest-benchmark`, which requires `py-cpuinfo2` (`uv.lock:1185`), while `scripts/dependency_baseline.txt:49` lists `py-cpuinfo`. The earlier run of the same check, before that install (27 packages installed), passed: `.dev/tasks/done/TASK-WF-resolveTheInProg-20261207-232448/artifacts/t2-make-verify-deps.log` ("PASS ... EXIT=0"); this run sees 39 installed packages.

Evidence that separates it from this change: this change touches no dependency file (`git diff 9f048cc63 --name-only` lists none of `pyproject.toml`, `uv.lock`, `scripts/` or requirements files; `git status` shows none of them modified), and the check reads installed packages, not the edited Markdown or tests. The pull request's CI runs this check in a clean environment and is the authoritative run (coordinator instruction, 2026-12-08); the checkout `.venv` was not uninstalled and no dependency file was edited. Updating `scripts/dependency_baseline.txt` is outside this addendum's scope and was not done; it needs a separate decision.

## Not run, with the reason

| Check | Reason |
|---|---|
| shared install or `update.sh` | Not authorized; the plan forbids shared installs. |
| live dashboard and Orca checks | Not applicable: no code changed, and the plan forbids Orca calls and Run binding. |
| release, tag and promotion | Not authorized; no release is part of this change. |
| commit, push and PR | Separate top-level operations after the final review; not performed by this task. |
| `uv build` | Not in this plan's Task 9 list (the earlier merge job ran it). |
