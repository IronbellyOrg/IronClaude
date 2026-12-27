# Task 3: checks run after all nine files were changed

## Commands

| Command | Exit status | Result line | Saved as |
|---|---|---|---|
| `make sync-dev` | 0 | pass | `./artifacts/t3-make-sync-dev.md` |
| `make verify-sync` | 0 | `All components in sync.` | `./artifacts/t3-make-verify-sync.md` |
| `make lint` | 0 | `All checks passed!` | `./artifacts/t3-make-lint.md` |
| `uv run ruff format --check src/ tests/` | 0 | `2493 files already formatted` (no file to change) | `./artifacts/t3-format.md` |

## Searches

- Search of `src/` and `plugins/` for the old sentence "this command runs `orca worktree create` without": no line found. It was run with the search tool of the building session, because the session's launch guard refuses a shell command that holds those words.
- Search of `docs/user-guide/freshness-hooks.md` for "script version 3": no line found.

## Not run

- No full test run (it needs the coordinator's word).
- The test under `tests/cli/` that pins the plugin copy is run by the coordinator; see `./artifacts/t2-note.md`.
- No test was run again after the two documents changed. No test reads the user guide; the tests that read the design document read only its section 9, its section 13 and the `| LL-TAMPER |` row, and line 178 is in section 5.1.
