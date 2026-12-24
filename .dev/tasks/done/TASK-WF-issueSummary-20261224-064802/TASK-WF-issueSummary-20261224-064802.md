---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-064802
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Install the official skill-creator plugin by default

Source: ./source.md
Goal: `superclaude install` turns on and installs `skill-creator@claude-plugins-official` for everyone who has not switched it off, and the tests and documents that list or count the default plugins agree.

## Constraints

- The coordinator's scope comment on issue 1739 (2026-12-24) says: "the line about the evaluation-folder rule \"in a project without our repository's own settings\" is dropped. The owner asked only that the plugin is installed by default; the guard that sends evaluation folders to `.dev/eval-workspaces/` stays active in this repository only, as today. The pull request says in one sentence that in other projects the plugin puts those folders beside the skill." This replaces the source's text about making the guard work in other projects.
- No hook change: `src/superclaude/hooks/`, `plugins/superclaude/hooks/`, `.claude/settings.json` and `src/superclaude/cli/install_hooks.py` stay as they are.
- No change to `src/superclaude/cli/install_user_setup.py`: its existing merge already adds a missing `enabledPlugins` name, keeps a `false` value and skips installing a plugin that is off.
- Never run `superclaude install` or the plugin step against this machine's real home folder; a trial run uses a temporary home folder only.
- While building, run only the affected test files. The full test run happens once, right before the commit, and is owned by the launch prompt's regression gate.

## Phase 1: Add the default

## Task 1: Enable skill-creator in the shipped defaults and test it

Add `"skill-creator@claude-plugins-official": true` under `enabledPlugins` in `src/superclaude/cli/user_settings_defaults.json`. Its marketplace, `claude-plugins-official`, is already listed under `extraKnownMarketplaces` in the same file. In `tests/cli/test_install_user_setup.py`, add a test that runs `setup.apply_settings_defaults` and then `setup.install_plugins` (with `shutil.which` and `subprocess.run` faked, as `test_plugins_install_missing_enabled_defaults` does) for three starting states: an empty home folder, a settings file whose `enabledPlugins` has other names but not this one, and a settings file that sets this name to `false`.

Covers: REQ-1739001, REQ-1739002

Acceptance criteria:
- The shipped `enabledPlugins` list holds `skill-creator@claude-plugins-official` with the value `true`.
- A fresh home folder and an existing setup with no choice for the plugin each end with it set to `true` and with a `claude plugin install skill-creator@claude-plugins-official --scope user` request.
- An existing `false` choice stays `false` and no install request is made for the plugin.
- `uv run pytest tests/cli/test_install_user_setup.py` passes, including the existing tests that walk every default plugin (`test_settings_defaults_add_ponytail_for_existing_users`, `test_plugins_install_missing_enabled_defaults`).
- The shipped plugin step is tried once for real against a new temporary home folder (`setup.apply_settings_defaults(home=<tmp>)` then `setup.install_plugins(home=<tmp>)`, never the real home), and the command and its printed result, including any plugin that failed or timed out, are saved to `./artifacts/t1-temp-home-install.log`.

## Phase 2: Document it

## Task 2: Update the documents and record the name check

Depends on: Task 1

In `docs/getting-started/installation.md`, section "Settings the installer fills in": add a table row for `enabledPlugins.skill-creator@claude-plugins-official` with value `true`, and correct the clean-home count sentence so it matches `src/superclaude/cli/user_settings_defaults.json` after Task 1 (10 top-level keys, 3 `env` names, 5 `modelSettings` models, 9 plugins, 2 marketplaces: 29 entries; the sentence's model count of 4 is already out of date). Add a short paragraph about the plugin near the other plugin paragraphs: what it is, how to switch it off (`false` under `enabledPlugins`), that no IronClaude skill or command has the same name (checked over `src/superclaude/` and `plugins/` on 2026-12-24; other people's plugins were not checked), and that the plugin puts its evaluation folders beside the skill, because the guard that redirects them is active only in the IronClaude repository. Add one entry under `[Unreleased]` in `CHANGELOG.md`.

Covers: REQ-1739003, REQ-1739004, REQ-1739005

Acceptance criteria:
- The table in `docs/getting-started/installation.md` has one row per default plugin in the shipped list, and the count sentence totals match the defaults file.
- A search of tracked files under `src/superclaude/` and `plugins/` finds no skill or command named `skill-creator`, and the paragraph states that result and its limit.
- The paragraph says that in other projects the plugin puts its evaluation folders beside the skill, and no file under `src/superclaude/hooks/`, `plugins/superclaude/hooks/` or `.claude/settings.json` is changed.
- `CHANGELOG.md` has one `[Unreleased]` entry naming the plugin, the switch-off setting and issue 1739.
