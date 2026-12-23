Full suite: not run locally. It runs in CI, authorized by the coordinator 2026-12-23 ("From now on the full
suite runs in CI (about 6 minutes, 7 parallel jobs); I accept that as the full-suite part of the regression
gate."). Local parts, with output beside this file: the tests this change touches, ruff, make lint,
make sync-dev, make verify-sync, and the two src/superclaude checks.
