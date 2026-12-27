# Task 2 checks

- `make lint`: exit 0, ./t2-lint.md
- `make verify-sync`: exit 0, ./t2-sync-3.md
- `tests/cli/test_verify_sync_hooks.py`: 8 passed, ./t2-hooks-3.md

The first two sync runs (./t2-sync.md, ./t2-sync-2.md) and test runs (./t2-hooks.md, ./t2-hooks-2.md) failed because this worktree's ignored `.claude/` copies were older than the source after the branch moved to the latest integration branch. `make sync-dev` refreshed them; one leftover copy of a template that the source no longer has was moved to /tmp/p08-stale-mirror/. No tracked file changed for this.
