# Regression gate for issue 772

Commands named by the repository `Makefile` and `CLAUDE.md`: `make sync-dev`, `make verify-sync`, `make lint` and `uv run pytest`.

- `make sync-dev`: exit 0.
- `make verify-sync`: exit 0 ("All components in sync").
- `make lint`: exit 0 (architecture policy PASS with 5 warnings; `ruff check` "All checks passed!").
- `uv run pytest` over the whole suite: `31006 passed, 68 skipped, 2 xfailed`, exit 0 (log: `.dev/tasks/done/TASK-WF-issueSummary-20261203-081000/artifacts/t10-pytest.log`). Two environment failures of the first run (`ruff` module missing in the new virtual environment) and two real failures caused by this change were fixed at their source before that run.
- After that run one more edit was made (the H2 sentence of `src/superclaude/core/WORKER-CONTRACT.md` and its test, found by the final review). Rerun after it: `make sync-dev`, `make verify-sync`, `make lint` exit 0, and `tests/skills tests/commands tests/core tests/issue_watch tests/issue_pipeline tests/hooks`: `14773 passed, 10 skipped, 2 xfailed`, exit 0 (log: `.dev/tasks/done/TASK-WF-issueSummary-20261203-081000/artifacts/t10-pytest-rerun.log`). The whole suite was not run a second time.
- The real-claim check (one real watcher claim per stage, each `next-steps.md` passing `steps-check`) was not run.
