# Task 3 outcome: the comment above the hook script list

## Audit statement

- C-1404: the comment is corrected and the name is kept. The comment above `_FRESHNESS_SCRIPTS` in `src/superclaude/cli/install_hooks.py` now says that the list holds every shipped hook script under `src/superclaude/hooks/scripts/` that the installer copies to `~/.claude/hooks/`, that the name is historical (the list began with the freshness scripts), and that `make verify-sync` requires every script under `src/superclaude/hooks/scripts/` to be listed. The name stays because the `Makefile`, an evaluation suite (`src/superclaude/cli/eval/suites/installer_sync_drift.yaml`), tests and documents use it (65 lines in 14 files, `./artifacts/t3-refs-before.md`). The session id check, which was the helper used only by a test, is removed by Task 1.

## What changed

- Only comment lines above the list: the first paragraph (three lines) is replaced by six lines. No list entry is added, removed or reordered. The NOTE paragraph on `freshness-file-changed.sh` is unchanged. The fact that `session-init.sh` comes from `src/superclaude/scripts/` stays in the comment.
- The new comment says "This list" and does not spell the list's name, so the search finds the same 14 files with the same number of lines each (65 lines) before and after: `./artifacts/t3-refs-after.md`. Only the two line numbers inside the changed file moved (45 to 48, 276 to 279).

## Expected later difference (note F1 of the plan's final review)

Task 4 adds a changelog entry that spells the list's name. A search run after Task 4 therefore also lists `CHANGELOG.md`. That is expected; the comparison of this task was saved before Task 4.

## Checks

- `make verify-sync`: `./artifacts/t3-verify-sync.md` (exit code 0, "All components in sync", the list matches the scripts folder).

## Not changed, by the plan

- Documents under `docs/` that quote line numbers of this file (for example `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1020` and `:1273`) are out of scope and may now be off by a few lines.
