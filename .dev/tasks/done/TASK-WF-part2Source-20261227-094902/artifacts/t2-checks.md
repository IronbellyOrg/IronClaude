# Task 2 checks (2026-12-27)

- `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'`: pass, 2039 passed, 9421 deselected (captured in `t2-test-1.md`).
- `make lint`: pass ("All checks passed!").
- `make sync-dev && make verify-sync` in this worktree: **fails**, one line `DIFFERS: sc-coordinator-protocol`. The ignored local copy `.claude/skills/sc-coordinator-protocol/` holds `templates/entry.md`, which `src/superclaude/skills/sc-coordinator-protocol/templates/` does not. `sync-dev` does not remove it. This branch changes nothing under `src/`. The file was left in place.
- The same two targets on a fresh copy of `Makefile`, `src/` and `scripts/` in a temporary folder: pass ("All components in sync.").
- Coordinator answer (msg_92746889c932, 2026-12-27): "B: the fresh-copy run meets the criterion. Delete nothing." The fresh-copy sync check is captured in `t2-test-2.md`.
