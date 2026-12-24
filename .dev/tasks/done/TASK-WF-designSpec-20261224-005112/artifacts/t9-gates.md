# Regression gates for Task 9 (all changes of the plan in place)

| Gate | Result | Log |
|---|---|---|
| `uv run pytest` (whole suite) | 51310 passed, 93 skipped, 10 expected failures, 10 failed | `t9-full.log` |
| The 10 failures, rerun | 808 passed (the three files that held them) | `t9-rerun.log` |
| `make lint` | passed | `t9-lint.log` |
| `make verify-sync` | passed after `make sync-dev` | `t9-sync.log` |

Why the 10 failed in the whole-suite run:

- 1 (`tests/cli/test_verify_sync_hooks.py`): the local `.claude/` copies were older than the branch after it was brought up to date with `integration`; `make sync-dev` refreshed them.
- 9 (`tests/unit/test_ccsession_tag.py`, `tests/unit/test_ccsession_tiers.py`): they pass with the session's own model and gateway variables removed from the environment (`env -i` with HOME, PATH and LANG). No file of this plan is read by them.
