# Task 6 timing of `superclaude evidence check`

Measured on 2026-12-23 (Linux, 28 processors) by `test_check_is_fast_enough` in
`tests/evidence/test_check.py`, run three times. Each time covers one whole command,
Python start-up included, on a generated temporary repository.

| Case | Bound | Run A | Run B | Run C |
|---|---|---|---|---|
| `check --staged`, 200 staged files in the index | under 2 s | 0.57 s | 0.55 s | 0.54 s |
| `check --range`, 50 commits of 4 files each | under 15 s | 0.52 s | 0.58 s | 0.57 s |

Both bounds hold. Neither was loosened.
