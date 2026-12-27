# The local full test run was replaced (2026-12-27)

The plan's constraints ask that `make test`, run on the coordinator's word, passes before the commit. The coordinator replaced it (message msg_4bd1080f4eaa): "The owner ordered approvals decided by /sc:decide (run 20261227T080304Z-hosted-gate-1789-1854): do NOT run the local full suite (make test). Instead run the tests for what you changed, plus lint, verify-sync and tests/cli/test_verify_sync_hooks.py (the one file the hosted checks skip), then commit, push and open your pull request". The hosted checks on the pull request are the full test gate and must be green before any merge.

Run in its place: 24 test files that touch the changed installers, including `tests/cli/test_verify_sync_hooks.py`, with a temporary HOME: 1014 passed, 2 skipped. `make lint` and `make verify-sync` ended with exit code 0. `tests/cli/test_install_hooks.py` was not run (its module is not changed, and the session guard refuses the file by name).
