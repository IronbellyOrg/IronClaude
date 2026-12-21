# PR review round 1 (PR 1565): setup save step and test teardown

Three Augment findings, each confirmed by reading the code. Fixes in `live-session.sh` and its test file:
- A setup block runs with `set -e`, so a failing command ends the block before the save step (`LIVE refuse ssh_failed`).
- The save step answers `__RT_SAVE_FAILED <what>` when a write of the env file, its json or the settings file fails, instead of `__RT_SAVED`.
- The test fixture removes only the folders of its own test (a per-test prefix).
Rerun on `clay/rt-staging-1478` after the change: every real setup block (G01 Step 13, G06 Tier C, G06 Step 5, A5 Part 2, A5 Part 3 with `--source`) still ends `LIVE setup folder=... env=...`.
