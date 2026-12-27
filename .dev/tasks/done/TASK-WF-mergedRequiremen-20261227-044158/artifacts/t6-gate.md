# T6: regression gate (issue 1668, part 01)

## The full local test run is replaced

The plan asks for `make test`. It was not run. The coordinator replaced it on 2026-12-27 (message msg_f4d3f513b89d), saying the owner ordered approvals decided by /sc:decide (run 20261227T080304Z-hosted-gate-1789-1854): "do NOT run the local full suite (make test). Instead run the tests for what you changed, plus lint, verify-sync and tests/cli/test_verify_sync_hooks.py (the one file the hosted checks skip), then commit, push and open your pull request with /sc:pr-submit --monitor 3; the hosted checks are the full test gate and must be green before any merge." This is the coordinator's instruction, not words of the owner quoted to this session.

## What ran

| Check | Result | Summary file |
|---|---|---|
| The experiment's tests | pass, 52 passed | t6-experiment-2.md |
| tests/cli/test_verify_sync_hooks.py | pass, 8 passed | t6-hooks.md |
| make lint | pass | t6-lint-2.md |
| make verify-sync | pass | t6-verify-sync-2.md |

`manifest.py check` exits zero after these runs and `freeze.json` lists `plan.md`.
