pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a (both cite review-2.md:8 once)
## Task 12: Update the release-testing documents and sync the installed copies

Acceptance criteria:
- A search of `docs/testing/release/` finds no `install-net`, `--reuse-session`, `session_model` or the key `installed` in the `net-status` step, and finds `engine_module` and `legacy_job` in it.
- `make verify-sync` passes, and `uv run pytest tests/skills tests/recommend tests/docs tests/commands tests/cli -q` passes except the two known `ruff` module failures of `tests/cli/eval/test_claude_process_adapter.py`.
- `uv run ruff check src tests`, `uv run ruff format --check src tests` and `make lint-architecture` pass, and `uv run pytest tests/asks tests/engine tests/lifecycle tests/sweep tests/paid -q` passes.

Steps:
1. Run `make install` in `/home/coder/workspaces/worktrees/IronClaude/issue-1399`. It runs `uv pip install -e ".[dev]"`. No repository file is edited.
2. Run `uv run ruff --version` and record the output at the top of `/home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/tasks/to-do/TASK-WF-revision5EngineM-20261216-020553/artifacts/t12-format.log`. It must print `ruff 0.15.20`. If it prints anything else, stop: a PATH ruff is still winning over the environment's ruff.
3. Rerun `uv run ruff check src tests`, `uv run ruff format --check src tests` and `make lint-architecture`. Write the full output to `t12-format.log` and `t12-lint.log`, replacing the attempt-2 content.
4. Rerun `uv run pytest tests/asks tests/engine tests/lifecycle tests/sweep tests/paid -q` and the T12.AC2 pytest command. Record the output in `t12-test.log`.
5. Run `git diff --stat HEAD` on the six Markdown files and confirm it is still empty. This proves nothing outside the task was touched or reformatted.
6. If the format check with the pinned 0.15.20 still lists the six Markdown files, this approach has failed. Do not reformat them. Record the output, and the result becomes a dispute on F2.1 (review-2.md:8), for the reason the reviewer gave.
differs-by: run the clause with the project's pinned ruff 0.15.20, installed from the dev extra, instead of whatever ruff `uv run` found on PATH. The six Markdown files and the plan text stay as they are.
