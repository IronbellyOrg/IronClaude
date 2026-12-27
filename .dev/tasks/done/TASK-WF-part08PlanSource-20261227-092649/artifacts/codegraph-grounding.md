# Codegraph grounding

## Run state

index_state: unknown (the status could not measure changes earlier in this session); access: mcp; checked_at: 2026-12-27T09:26Z; graph:stale; this run used Grep and Read.

## Resolved symbols

- `apply_settings_defaults`: src/superclaude/cli/install_user_setup.py:238-302
- `install_user_setup`: src/superclaude/cli/install_user_setup.py:699-710
- default: src/superclaude/cli/user_settings_defaults.json:9
- guide row: docs/getting-started/installation.md (table of defaults, the `skipDangerousModePermissionPrompt` row)

## Dependents

- `apply_settings_defaults`: one product caller, `install_user_setup` (line 705); tests in tests/cli/test_install_user_setup.py. tests/cli/test_settings_write_safety.py exercises the settings writer.

## Pre-check

Both tasks name existing files and symbols; listed dependents are real; no unnamed dependent of the touched symbol was found by Grep.
