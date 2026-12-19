---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261217-150558
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Turn Ponytail off by default, keep it available for manual use

Source: ./source.md
Goal: A new install ships Ponytail's default mode as `off` with the `ponytail@ironclaude` plugin still enabled, existing users keep the mode they chose (including `lite`), and the installer tests, installation guide and Unreleased changelog describe that behavior.

## Constraints

- Leave the Pragmatic output style and helper, the Ponytail pin (v5.4.0, commit `4b36f09c2754e7663f93afe1ee8b79b684e59356`) and every other Ponytail feature unchanged.
- Add no migration code and no change to `src/superclaude/cli/install_user_setup.py`: it already adds only absent keys and keeps a user's value. Any migration is a documented, optional, user-run edit.
- Do not edit or stage anything under `.claude/`, and do not edit the historical Ponytail installation entry in `CHANGELOG.md` or the transcripts under `docs/testing/`.
- Run tests with `uv run pytest`, never `python -m` or bare `pip`.

## Phase 1: Shipped default and installer tests

## Task 1: Set the shipped Ponytail default mode to off

Covers: REQ-1252001

In `src/superclaude/cli/user_settings_defaults.json`, change `env.PONYTAIL_DEFAULT_MODE` from `"lite"` to `"off"` (line 15 at the time of planning). Leave `enabledPlugins."ponytail@ironclaude": true`, the `ironclaudeMarketplace` pin and every other key untouched. The merge in `apply_settings_defaults` (`src/superclaude/cli/install_user_setup.py`) reads this file, so no other source file changes.

Acceptance criteria:
- `src/superclaude/cli/user_settings_defaults.json` is valid JSON with `env.PONYTAIL_DEFAULT_MODE` equal to `"off"` and `enabledPlugins."ponytail@ironclaude"` still `true`.
- The Ponytail pin entry (`ref` v5.4.0, `sha` 4b36f09c2754e7663f93afe1ee8b79b684e59356) is byte-for-byte unchanged in `git diff`.
- `git diff` of this task touches only the one mode line of that file.

## Task 2: Update the two default-mode test expectations

Covers: REQ-1252002

Depends on: Task 1

In `tests/cli/test_install_user_setup.py`, change the two assertions that still expect `lite`: in `test_defaults_ship_ponytail_pinned` (`defaults["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"`, line 138) and in `test_settings_defaults_add_ponytail_for_existing_users` (`settings["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"`, line 205) so both expect `"off"`. Keep `test_settings_defaults_keep_user_ponytail_choices` (existing `full` mode and `false` plugin value) and the pin and opt-out tests as they are.

Acceptance criteria:
- Both assertions expect `"off"`; no other assertion in the file changes.
- `uv run pytest tests/cli/test_install_user_setup.py -v` passes, including `test_defaults_ship_ponytail_pinned`, `test_settings_defaults_add_ponytail_for_existing_users` and `test_settings_defaults_keep_user_ponytail_choices`, which still preserve the user's choices.
- `uv run pytest tests/unit/test_cli_install.py -v` passes, because it exercises the same installer through the install command.

## Task 3: Add a test that an existing lite choice is kept

Covers: REQ-1252002, REQ-1252006

Depends on: Task 2

In `tests/cli/test_install_user_setup.py`, next to `test_settings_defaults_keep_user_ponytail_choices`, add `test_settings_defaults_keep_existing_ponytail_lite`. It writes a `~/.claude/settings.json` under `tmp_path` whose `env` holds `"PONYTAIL_DEFAULT_MODE": "lite"` (the value earlier releases wrote) and whose `enabledPlugins` holds `"ponytail@ironclaude": true`, runs `setup.apply_settings_defaults(home=tmp_path)`, and reads the result with the file's `_settings` helper. Use the same helpers and style as the neighbouring test.

Acceptance criteria:
- After the run `settings["env"]["PONYTAIL_DEFAULT_MODE"]` is still `"lite"` and `settings["enabledPlugins"]["ponytail@ironclaude"]` is still `True`: installing over an existing user's `lite` value does not overwrite it.
- The test fails when the merge is changed to overwrite an existing `env.PONYTAIL_DEFAULT_MODE` (it cannot pass by reading the shipped default alone).
- `uv run pytest tests/cli/test_install_user_setup.py -v` passes with the new test included.

## Phase 2: Pinned-hook evidence

## Task 4: Record what the pinned Ponytail hooks do when the mode is off

Covers: REQ-1252004, REQ-1252005

Depends on: Task 1

Write `./artifacts/t4-pinned-hooks.md`, the evidence that Task 5's documentation text may rely on. Read, without running them, the Ponytail hook files at the pinned commit `4b36f09c2754e7663f93afe1ee8b79b684e59356` (the session-start activation hook, the subagent hook and the mode-tracker hook that the pinned plugin's hooks manifest registers; the older cached v5.3.3 copy under `~/.claude/plugins/cache/ironclaude/ponytail/` names them `hooks/ponytail-activate.js`, `hooks/ponytail-subagent.js` and `hooks/ponytail-mode-tracker.js` and is only a lead, not evidence for v5.4.0). Read the files from the pinned commit's source tree with a read-only fetch; do not install, update or execute any vendor code. Cite each finding as file and line range at that commit.

Acceptance criteria:
- The artifact has one section per behavior: a session start with `PONYTAIL_DEFAULT_MODE` set to `off` emits no `PONYTAIL MODE ACTIVE` context; a subagent start with that default injects no Ponytail rules; typing `/ponytail lite` turns Ponytail on for the session.
- Each section quotes the deciding lines with file and line range at the pinned commit, or states `not checked` with the reason (for example the source was unreachable) when it could not read that file; each section ends with `supported` or `unsupported`, and the first two sections are the evidence for the session-start and subagent requirement while the third is the evidence for the manual-activation requirement.
- A requirement whose sections are all `unsupported` stays unmet: the artifact says so, Task 4 stops with that requirement open, and Tasks 5 and 6 state no behavior that only that requirement's sections would support.
- The artifact says plainly that no fresh Claude session was started, so the fresh-session behavior is read from source only, and it lists any behavior that differs from the 5.3.3 lead.
- No file outside `./artifacts/` is written by this task.

## Phase 3: Installation guide

## Task 5: Rewrite the Ponytail section of the installation guide

Covers: REQ-1252003

Depends on: Task 4

In `docs/getting-started/installation.md`, update the Ponytail text (about lines 448 to 565) and the defaults table row for `env.PONYTAIL_DEFAULT_MODE` (about line 609, value `lite` becomes `off`). Say only what `./artifacts/t4-pinned-hooks.md` supports; where that file says `not checked`, word the sentence as not verified instead of asserting it. The changes:

- The opening paragraph (about lines 451 to 453): replace "runs in its always-on `lite` mode" with: the plugin stays installed and enabled, and the installer sets `PONYTAIL_DEFAULT_MODE` to `off` under `env` unless the user already set it.
- The "In `lite`, every session start" list and the "Every subagent gets the same rules" paragraph (about lines 504 to 515): make clear they describe a session whose mode is `lite`, `full` or `ultra`; with the default `off` a session start and a subagent start get no Ponytail rules.
- The mode paragraph (about lines 537 to 547): add manual activation (`/ponytail lite`, `/ponytail full`, `/ponytail ultra` turn it on for the session; bare `/ponytail` switches on at `full` when the default is `off`), and keep the `PONYTAIL_DEFAULT_MODE` override text.
- Add a short paragraph on existing users: the installer adds the key only when it is absent, so a workspace that already has `lite` (or any other value) keeps it; to move to the new default the user edits `PONYTAIL_DEFAULT_MODE` to `off` in `~/.claude/settings.json` after copying that file to a backup. No script does this for them.
- Add one or two sentences separating the two switches: `PONYTAIL_DEFAULT_MODE` only sets what a new session starts in, while `"ponytail@ironclaude": false` (the existing opt-out paragraph, unchanged) disables the whole plugin including its skills and `/ponytail` command.
- Keep the band and ledger paragraph (about lines 526 to 535) as it is, since the band module runs in every mode, and state in this task's wording that the band and ledger are not part of the default change.

Acceptance criteria:
- The guide no longer calls Ponytail "always-on" or says the installer sets `PONYTAIL_DEFAULT_MODE` to `lite`; a search of the file for those phrases finds none.
- The defaults table row for `env.PONYTAIL_DEFAULT_MODE` shows `off` and still points at the Ponytail paragraph.
- The guide states the new default, manual activation with `/ponytail lite`, that an existing user's value (including `lite`) is kept, the optional backed-up edit to move to `off`, and the difference between the default mode and disabling the plugin.
- No sentence about session or subagent behavior is stronger than the evidence in `./artifacts/t4-pinned-hooks.md`.
- The opt-out, pin-moving, unpinned-migration and band/ledger paragraphs are otherwise unchanged in `git diff`.

## Phase 4: Changelog

## Task 6: Add the Unreleased changelog entry

Covers: REQ-1252003

Depends on: Task 5

In `CHANGELOG.md`, under the existing empty `## [Unreleased]` heading (line 5), add a `### Changed: Ponytail is off by default (issue 1252)` entry with plain bullets. Do not touch the historical Ponytail installation entry further down, which records the old `lite` default as history.

Acceptance criteria:
- The entry sits under `## [Unreleased]` and before `## [6.4.1] - 2026-12-16`.
- It states the new default (`PONYTAIL_DEFAULT_MODE` is `off`, plugin still enabled), manual activation (`/ponytail lite`) and that existing users keep their current value, naming the guide section for the optional move to `off`.
- The old entry that mentions `PONYTAIL_DEFAULT_MODE=lite` is unchanged in `git diff`.
- The entry's wording on session and subagent behavior is no stronger than `./artifacts/t4-pinned-hooks.md`.
