- p1 | config | 0.25 hours | src/superclaude/cli/user_settings_defaults.json | Set the shipped Ponytail mode to off while retaining the enabled plugin and leaving installer merge behavior unchanged.
- p2 | tests | 0.5 hours | tests/cli/test_install_user_setup.py | Update both default-mode assertions and add explicit preservation of an existing lite choice, retaining coverage for other user choices.
- p3 | docs | 0.5 hours | docs/getting-started/installation.md | Explain the off default, manual activation, retained manual skills, existing-user preservation, and optional backed-up migration without changing other modes.
- p4 | docs | 0.25 hours | CHANGELOG.md | Add an Unreleased entry describing the default change, manual access, and existing-user behavior without rewriting the historical default.
- p5 | verification | 0.75 hours |  | Run the requested installer tests, full suite, lint and sync checks; verify fresh-session and subagent silence, manual activation, and existing-lite preservation. Assume the pinned plugin already supports off mode as described and exclude the explicitly optional coding-task comparison because its pass margin is unset.
- Total: 2.25 hours
Path verification: repository-root Glob calls were blocked; narrower folder searches and a direct changelog read confirmed all predicted paths.
