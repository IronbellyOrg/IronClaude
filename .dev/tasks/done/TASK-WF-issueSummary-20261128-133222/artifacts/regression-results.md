# Regression results (Task 7, issue 766)

Run on branch `ironbelly/issue-766-impl` after Tasks 1 to 6 (checkout of `origin/integration` at merge commit f41efd293 plus the working-tree changes of Tasks 1, 4, 5 and 6).

| Command | Outcome | Log |
|---|---|---|
| `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/sweep tests/run_ledger -q -p no:cacheprovider` | 831 passed, rc=0 | `./artifacts/t7-sweep-ledger.log` (last lines: `831 passed in 6.15s`, `rc=0`) |
| `make lint` (`lint-architecture`, then `uv run ruff check .`) | All checks passed, rc=0 | `./artifacts/t7-make-lint.log` |
| `make sync-dev` | rc=0. The worktree's gitignored `.claude/` mirror was empty; this only fills the gitignored copy and changes no tracked file | `./artifacts/t7-sync-dev.log` |
| `make verify-sync` | After `make sync-dev`: `All components in sync.`, rc=0. (Before `sync-dev` it reported the empty `.claude/skills/` mirror of this fresh worktree as drift; this change touches no skill, agent or command.) | `./artifacts/t7-verify-sync.log` |
| `make test` (`uv run pytest`, full suite) | `27030 passed, 58 skipped, 2 xfailed, 9 warnings in 1601.19s`, rc=0 | `./artifacts/t7-make-test.log` (last lines: the summary and `rc=0`) |
| `uv run ruff format --check src tests` (ruff 0.15.20, the version `pyproject.toml` pins) | 1084 files already formatted | not logged |

## First `make test` run (kept for the record)

The first full run, before ruff was installed in this worktree's virtual environment, ended `2 failed, 27028 passed`. Both failures were in `tests/cli/eval/test_claude_process_adapter.py` (`test_ruff_flags_synthetic_anthropic_import_under_cli_eval`, `test_ruff_passes_on_real_adapter_module`): they run `python -m ruff`, and the venv's Python printed `No module named ruff`. No file they cover is touched by this change. After `uv pip install ruff==0.15.20` (the pinned version; an environment fix, no tracked file changed) those tests pass and the second full run is green. The failing run's log is `./artifacts/t7-make-test-run1-2-failed.log`.

## No write call added to the collector path

`git diff origin/integration -- src/superclaude/cli/sweep`, added lines searched for `open(`, `write`, `.replace(` on paths, `os.rename/remove/unlink/mkdir/makedirs`, `shutil`, `flock`, `fcntl`, `touch(`, `chmod`: one hit, the module docstring sentence "Nothing here writes a file, takes a file lock or uses the network" (text, not a call). `tests/sweep/test_readonly.py` passes (inside the 831 above). `_publish` in `src/superclaude/cli/sweep/commands.py` is untouched.

## Entry-point checks inside the 831

`tests/sweep/test_cli_contract.py`, `test_ledger_input.py`, `test_report.py`, `test_readonly.py` and `test_git_config_hole.py` pass, so explicit and bound Run precedence, saved-ledger fallback, missing-ledger errors, report headers, coverage output and the git hole checks are unchanged. `tests/run_ledger/` passes.
