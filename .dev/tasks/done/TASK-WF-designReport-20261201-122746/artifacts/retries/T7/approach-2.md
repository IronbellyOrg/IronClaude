0b62d5f94e937519c4f6ee8e40abf331139113b2
Implementer claims (not evidence):
- Built: the runbook edits of Task 7 in docs/designs/issue-watcher-setup.md (sections 7, 10.4, 12 and the FU-4 row), with a runnable W6 snippet that I ran against temporary data.
- Fix pass of A2: reworded the killed-child sentence (F1.1, resolved); ran `make sync-dev` and reran the failing tests; wrote t7b-checks.log.
- Believed met: T7.AC1 to T7.AC4 by the text edits and the Grep checks in t7-checks.log.
- AC5 (`make test`, `make lint`, `ruff format --check src/ tests/` pass after the whole plan): cannot be met by any edit inside this task. After `make sync-dev` the remaining failures are 3 tests that need `ruff` as a module in the venv or a real `claude` CLI, and 6 Markdown files under src/ that `ruff format` would change; none is a file this plan touches (git diff against the start is empty for them).
- Why this approach: fixing those would mean editing 6 unrelated source Markdown files and the environment, outside the plan's scope (Constraints: scope is issue 816 W8, the reader and W6 with their documentation).
