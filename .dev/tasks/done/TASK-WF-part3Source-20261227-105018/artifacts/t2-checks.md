# Task 2 checks (2026-12-27)

- `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'`: pass, 2039 passed, 9424 deselected (captured in `t2-test-1.md`).
- `make lint`: pass.
- `make sync-dev && make verify-sync` in this worktree: **fails**, one line `DIFFERS: sc-coordinator-protocol`, the ignored leftover `.claude/skills/sc-coordinator-protocol/templates/entry.md`. This branch changes nothing under `src/`. The file was left in place.
- The same two targets on a fresh copy of `Makefile`, `src/` and `scripts/`: pass (captured in `t2-test-2.md`). This is the run the plan's criterion allows for that single difference.
