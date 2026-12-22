# T18 final suites (after all hook, pin, documentation and test edits)

Taken 2026-12-22 on branch ironbelly/issue-1169. Each entry ran once, alone and one after another, with `uv run pytest <entry> -q -p no:cacheprovider`. Only the pytest summary line is kept; no entry failed.

| Entry | Summary line | Baseline (t1-baseline.md) |
|---|---|---|
| tests/hooks/test_launch_level_pre_push.py | 361 passed, 1 skipped in 486.81s (0:08:06) | 267 passed, 1 skipped |
| tests/hooks/test_launch_level_pre_push_probes.py | 20 passed in 1.40s | new module |
| tests/hooks/test_launch_level_pre_push_records.py | 29 passed in 3.10s | 28 passed |
| tests/hooks/test_launch_level_guard.py | 4422 passed in 402.63s (0:06:42) | 4422 passed |
| tests/hooks/test_launch_level_guard_l2_tokens.py | 139 passed in 3.00s | 139 passed |
| tests/skills/test_issue_l2_install.py | 56 passed, 2 skipped in 10.56s | 56 passed, 2 skipped |
| tests/cli (folder) | 2731 passed, 5 skipped, 5 warnings in 100.66s (0:01:40) | 2731 passed, 5 skipped (after the environment fix) |
| tests/identity/test_staging_parity.py | 51 passed in 8.99s earlier, 51 passed in 7.01s now | 51 passed |
| tests/skills/test_worker_contract.py | 1564 passed in 4.33s | 1562 passed |

No new failure against the baseline, so no pre-existing failure needs a clean-checkout comparison. The one skip of the hook test file is the baseline's own skip; the seam smoke test is no longer skipped because the hook now holds the `L2_GIT=` line.

The guard's forced-add grid rows (`tests/hooks/test_launch_level_guard.py` lines 2403-2411, the stdin-feeder refusals) pass unchanged: the whole guard file is 4422 passed, and the file was not edited.

Other checks, same run: `make verify-sync` prints `All components in sync.`; `make lint` prints `All checks passed!`; the hook is 25,551 bytes, under the 64 KiB limit (L2_PACKAGED_MAX 65,536).
