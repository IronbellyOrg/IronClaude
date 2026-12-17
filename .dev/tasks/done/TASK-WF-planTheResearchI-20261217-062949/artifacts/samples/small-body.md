Integration has been red since PR #1407 (the upstream-monitor bot) moved the shipped Ponytail pin in `src/superclaude/cli/user_settings_defaults.json` to v5.4.0 (`4b36f09c2754e7663f93afe1ee8b79b684e59356`) without updating the tests and docs, which still named v5.3.3 (`7801d061243d7b753bad0e0b3c057cd250b11755`). `tests/cli/test_install_user_setup.py::test_defaults_ship_ponytail_pinned` and `::test_plugins_keep_ponytail_at_its_pin` fail on integration itself.

## What changed
- `tests/cli/test_install_user_setup.py`: `PONYTAIL_SHA` and the expected `ref` now name v5.4.0.
- `docs/getting-started/installation.md`: states v5.4.0 and its commit, and "the behaviour below is that of v5.4.0".
- The v5.3.2 "old" constants in the two upgrade tests stay. They model an upgrade from an older pin and only need to differ from `PONYTAIL_SHA`.

## Checked
- The documented Ponytail behaviour was rechecked against upstream v5.4.0 (environment variables, state files, band ledger path and default, lite rules text) and still holds. The `ledger` option still defaults to on and still writes `~/.config/ponytail/band/<project>.csv`.
- Both tags resolve to the commits named above.
- `tests/cli/test_install_user_setup.py`: 68 passed. `ruff check` and `ruff format --check` clean. `make lint` passes.
- `make verify-sync` reports drift in this fresh worktree because its gitignored `.claude/` copy was never populated; this change touches no synced files.

## Generator-Constraint Considered
This PR changes no gate or validator file; it edits one test file and one docs page only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
