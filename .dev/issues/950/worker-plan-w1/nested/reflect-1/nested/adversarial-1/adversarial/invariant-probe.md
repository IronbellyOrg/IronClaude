# Round 2.5 invariant probe (orchestrator, read-only)

| Invariant | Check | Result |
|---|---|---|
| The fixture is the only other fake script list | grep for `fake_source_hooks` in tests: 22 uses, all in `tests/cli/test_install_hooks.py`; `_get_hooks_scripts_source` is patched only by that fixture | ADDRESSED: one list to edit |
| `tests/unit/test_cli_install.py` follows the real package resources | `_install_hooks` (line 963) reads `_PACKAGE_RESOURCES["hooks"]`, so the new script is picked up with no edit | ADDRESSED, but the plan does not run that file: Medium follow-up for the repair to name it |
| Plan lines 41, 51, 59 contradiction sites | grep: line 41 has "does not exist afterwards"; line 51 has `env_session_id`; line 59 has "no environment variable value" | confirmed |
No HIGH-severity UNADDRESSED invariant. `unaddressed_invariants: []`.
