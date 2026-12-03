# Codegraph grounding (slice 4 of issue 769)

## Run state
- index_state: fresh (codegraph_status: 4946 files, 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-03T14:52:12Z)
- access: mcp
- checked_at: 2026-12-03T14:53Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-769-trim
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-769-trim
- tokens: none

## Resolved symbols
- apply_settings_defaults: src/superclaude/cli/install_user_setup.py:230 (codegraph_node file read, then Read). Adds a top-level key only when `key not in settings`, fills nested maps entry by entry, backs up through `_write_settings` (copy to settings.json.bak.<time> when the file exists) and writes through `_atomic_write_json`; returns (True, "already present") and writes nothing when no key was added.
- install_user_setup: src/superclaude/cli/install_user_setup.py:639, calls apply_settings_defaults() once per install run.
- _write_settings, _load_settings: src/superclaude/cli/install_user_setup.py:160 and :148; `_load_settings` refuses a malformed or non-object file ("left untouched").
- _atomic_write_json, _backup_path: src/superclaude/cli/install_hooks.py:518 and :537, imported by install_user_setup.py:37. install_hooks.py has its own separate hook merge (`_merge_settings`, :309) that is not touched.
- user_settings_defaults.json: src/superclaude/cli/user_settings_defaults.json, the data apply_settings_defaults reads (top-level keys outputStyle, model, effortLevel, alwaysThinkingEnabled, verbose, teammateMode, agentPushNotifEnabled, skipDangerousModePermissionPrompt, env, modelSettings, enabledPlugins, extraKnownMarketplaces, ironclaudeMarketplace). Only one tracked copy; no plugins/ mirror (find plugins -name 'user_settings_defaults*' printed nothing).

## Dependents
- apply_settings_defaults callers: install_user_setup (install_user_setup.py:645) and tests/cli/test_install_user_setup.py (test_settings_defaults_fill_only_missing_values :77, test_settings_defaults_refuse_malformed_file :300, ponytail and playwright cases).
- Readers of user_settings_defaults.json: install_user_setup.apply_settings_defaults, install_user_setup.install_plugins (reads enabledPlugins and ironclaudeMarketplace only), tests/cli/test_install_user_setup.py (_defaults() :105), tests/unit/test_cli_install.py:90 (file ownership list entry), docs/getting-started/installation.md:450 (pin instructions), PROJECT_INDEX.md:83.
- No test counts or pins the full key set of the defaults file (grep of agentPushNotifEnabled, teammateMode, skipDangerousModePermissionPrompt found only the JSON itself).
- Doc place: docs/getting-started/installation.md table row at line 351 ("Hook registrations and settings defaults (only keys you have not set) ... settings.json.bak.<timestamp>") and the "Conversation retention" paragraph at lines 360 to 372, which already describes a settings key the installer writes.

## Deviation from the source text
- The source names src/superclaude/cli/install_hooks.py and tests/cli/test_install_hooks.py. The code already has the additive, key-absent-only, backed-up, atomic, malformed-refusing merge for plain settings keys in install_user_setup.apply_settings_defaults, fed by user_settings_defaults.json. install_hooks.py's own merge is for hook registrations only. So the change is two entries in the defaults file; the tests go in tests/cli/test_install_user_setup.py next to the existing apply_settings_defaults tests. No second merge routine is written, which is the source's real requirement.
- "One install run makes one backup and one write": the defaults step makes one backup and one write for all keys it adds in a run (not one per key); the hook merge in install_hooks is a separate step with its own backup, as today.

## Pre-check
Checked 2026-12-03 (no new readiness check, Grep and Read): every file a task names exists (src/superclaude/cli/user_settings_defaults.json, tests/cli/test_install_user_setup.py, docs/getting-started/installation.md, tests/cli/test_install_hooks.py, tests/unit/test_cli_install.py). apply_settings_defaults is at install_user_setup.py:230 and its plain-key branch `key not in settings` appears once. test_settings_defaults_refuse_malformed_file is at test_install_user_setup.py:300. The "Conversation retention" paragraph is at installation.md:360 to 372. tests/unit/test_cli_install.py:90 lists user_settings_defaults.json as an owned file. Dependents of the touched data that no task names: none found (install_plugins reads two other keys; tests/cli/test_install_keep.py imports the module only). Note: pytest-xdist is not installed in this venv, so Task 3 says "with -n auto when installed". 4 tasks, 4 phases.
