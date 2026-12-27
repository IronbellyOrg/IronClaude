# Clean-copy checks of c9c88e8b7e (2026-12-27, model free, this machine, load about 24 to 30)

| Preparation | make test | make lint |
|---|---|---|
| none (as the baseline runs today) | exit 2 in 895 s: 16 failed, 11 errors; serial part 3 failed | exit 0 |
| make sync-dev | exit 2 in 898 s: 2 failed, 57,107 passed; serial part 114 passed | exit 0 |
| make sync-dev, two environment tests left out | exit 0 in 964 s: 57,107 passed; serial part 114 passed | exit 0 |

Method: a clone made by baseline._Clone, the same as arm A's clean copy; the two tests left out through PYTEST_ADDOPTS.
