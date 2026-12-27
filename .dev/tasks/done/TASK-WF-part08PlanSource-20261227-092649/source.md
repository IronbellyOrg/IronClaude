# Part 08 of issue 1766: keep the dangerous-mode prompt default and say so, with the undo step

## The decision

Made by `/sc:decide` on the owner's order (run 20261227T062024Z-1766-owner-queue), relayed by the coordinator on 2026-12-27: "Part 08: keep the permission default, add a plain warning with the undo step to the install output." The decision file adds: "An undo must set the key to false, since a deleted key is added back on the next run."

## Checked against today's code

`src/superclaude/cli/user_settings_defaults.json` line 9 holds `"skipDangerousModePermissionPrompt": true`. `apply_settings_defaults` in `src/superclaude/cli/install_user_setup.py` (from line 238) adds it when the key is absent and names it only inside the list of added keys; no sentence says what it does. It runs on `superclaude install` and `superclaude update` through `install_user_setup`. The guide's table row (`docs/getting-started/installation.md`, the `skipDangerousModePermissionPrompt` row) has an empty Notes cell.

## What to build

- When a run adds `skipDangerousModePermissionPrompt`, the report of `apply_settings_defaults` also holds a plain warning on its own line: the installer has switched off the safety question Claude Code asks before the mode that skips permission prompts; to get it back, set `"skipDangerousModePermissionPrompt": false` in the settings file (give its full path); deleting the key does not work, because the next install or update adds it again.
- No warning when the run does not add the key (the user already has `true` or `false`), and none when the settings file could not be written.
- The default itself is unchanged.
- The guide's table row gets a note saying the same undo step.
- `CHANGELOG.md` gets one entry under Unreleased.

## Tests

Failing first, in `tests/cli/test_install_user_setup.py`, with a temporary HOME: a fresh home's report holds the warning with the undo step and the settings file path; a home whose settings hold `true` or `false` gets no warning and keeps its value; a failed write reports no warning.

## Limits

Never run `superclaude install`, `update` or `doctor`; nothing is installed on this machine. No full local test run: the hosted checks on the pull request are the full gate (decision 20261227T080304Z-hosted-gate-1789-1854); run the tests of the changed files, lint, verify-sync and `tests/cli/test_verify_sync_hooks.py`. No new GitHub issue. The pull request says "Refs IronbellyOrg/IronClaude#1766 (part 08)", with no closing word. Nothing is built before the coordinator approves the plan.
