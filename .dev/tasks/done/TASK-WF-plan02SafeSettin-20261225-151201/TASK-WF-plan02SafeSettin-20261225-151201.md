---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan02SafeSettin-20261225-151201
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Safe settings rewrite and hook-script copy (sub-issue 1800 of issue 1766)

Source: ./source.md
Goal: Rewriting `settings.json` never loses the original, never makes the file or its backup more readable, keeps a link a link and reports a file it cannot read; updating a linked hook script saves the old content first.

## Constraints

- Delivery files: `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/install_user_setup.py`, `src/superclaude/skills/ccsession-tag/retention.py`, `src/superclaude/cli/install_keep.py` (module comment only), `docs/getting-started/upgrading.md`, `tests/cli/test_install_hooks.py`, new `tests/cli/test_settings_write_safety.py`, and `CHANGELOG.md`. `tests/unit/test_cli_install.py` and `src/superclaude/cli/main.py` are not edited.
- Line numbers in this plan were read at head 445f042ad. The source's own numbers are from commit 62c0bbaaf.
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. `superclaude install`, `update` and `doctor` are never run by hand on this machine (M3). Every test and every by-hand run uses a temporary home and passes explicit paths inside it.
- No test uses the network, Docker or the real `claude` program.
- The file-writing helpers are not merged or moved (issue 1773 owns that). `_atomic_write_json` stays in `src/superclaude/cli/install_hooks.py`; `src/superclaude/cli/init_lite.py` and `src/superclaude/cli/recommend/cache.py`, which hold their own copies, are not touched.
- Files shared with other open work, none in the same lines (table in `./artifacts/codegraph-grounding.md`): issue 1775 may edit `src/superclaude/cli/install_hooks.py` at `:104` and `:599-600` and the script-list tests of `tests/cli/test_install_hooks.py`; issue 1773 lists `install_hooks.py:516` as one copy it will merge later. This plan edits `install_hooks.py` at its imports, `:281-297`, `:340-364` and `:516-538`, and `tests/cli/test_install_hooks.py` at `:34` and `:533-539`. A task that finds it must edit `:104` or `:599-600` stops and asks the coordinator first.
- This work goes before deliverables 3 (pinned default plugin and browser install), 10 (remove unused code) and 11 (one copy loop) of issue 1766 and never runs alongside them, because they share files (M2).
- Left out on purpose, as the source says: a lock between two installers, refusing a linked hook script, deleting old settings backups, and `ccsession-tag/install.sh`.
- After `src/superclaude/skills/ccsession-tag/retention.py` changes, run `make sync-dev`; nothing under `.claude/` is staged.
- While building, run only the affected test files. The full test run happens once, before the commit, and belongs to the executor's regression gate, not to a task. In that gate the safety tests of deliverable 1 (`tests/cli/test_install_skill_safety.py`) are run again, because this work edits a shared file writer.
- Evidence a task owns goes under `./artifacts/` in this package. `.dev/tasks/` is staged with the change.
- For whoever commits this work: take in `origin/integration` before each commit and never while a task is open. The Task 8 changelog entry is committed last.
- For whoever opens the pull request: paste the failing lines of `./artifacts/t1-failing.log`, the passing run `./artifacts/t6-passing.log` and the by-hand result `./artifacts/t6-by-hand.log`; state the two deliberate effects (a missing `settings.json` stays at mode 600 after the hook step; a linked `settings.json` is no longer replaced by a plain file, and a link to a read-only place now fails with a message); state that the `retention.py` fix reaches an existing installation only with `superclaude update` or `superclaude install --force`; name the shared files above and the deliverable 1 safety tests that were run again; and say that these places still state the general rule "hook scripts get no copy" and were not edited (M5): `README.md:68`; `docs/reference/troubleshooting.md:163`; `docs/user-guide/flags.md:358`; `docs/user-guide/how-we-work.md:3`; `docs/getting-started/installation.md:746`; `docs/developer-guide/technical-architecture.md:114`; `docs/onboarding/ironclaude-onboarding.html:510`; `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:368, 1282, 1335, 1624, 1667, 1883, 1884, 1887, 1890`; `src/superclaude/core/HOW-WE-WORK.md:3`; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:3`.

## Phase 1: Failing-first tests

## Task 1: Write the settings safety tests and record that they fail on today's code

Create `tests/cli/test_settings_write_safety.py` with the sixteen tests of the source's "Failing-first tests" table and two more (M1, M8). Run it once against the unchanged code and save the output.

Rules for every test in the file:

- An automatic fixture sets `HOME` and `CLAUDE_CONFIG_DIR` to folders under pytest's `tmp_path` with `monkeypatch.setenv`, and the modules under test (`superclaude.cli.install_hooks`, `superclaude.cli.install_user_setup`, `superclaude.cli.install_keep`) are imported after that, inside the fixture or the test. Every call passes its path explicitly (`install_hooks(<tmp settings path>)`, `install_rules(<tmp home>)`, `apply_settings_defaults(<tmp home>)`).
- The hook step gets its own small stand-in for the shipped hooks, built the way the `fake_source_hooks` fixture of `tests/cli/test_install_hooks.py:45` does (a `hooks.json` and a scripts folder under `tmp_path`, with the four source locators of `superclaude.cli.install_hooks` replaced: `_get_hooks_source`, `_get_hooks_scripts_source`, `_get_legacy_scripts_source` and `_get_hooks_source_root`; M7).
- The retention script is loaded from `src/superclaude/skills/ccsession-tag/retention.py` with `importlib.util.spec_from_file_location`, as `tests/unit/test_session_keep.py:28` loads its script, and its `write_settings` is called on a path under `tmp_path`.
- "Clock frozen" means the time source is replaced in every module that builds a backup name: `datetime` as seen by `superclaude.cli.install_hooks` (today's `_backup_path`, replaced with `raising=False` so the test still runs after Task 2 removes the import) and by `superclaude.cli.install_keep`, and `time.gmtime` as seen by the loaded retention script.
- The file never contains the text `_backup_path` (acceptance check 3 of the source).

The tests, by name:

- `test_two_writes_in_one_second_keep_both_backups`: clock frozen; `install_hooks` and then `apply_settings_defaults` on one settings file leave two backups; the first holds the original bytes and the second name ends in `-2`.
- `test_three_writes_in_one_second_number_the_backups`: clock frozen; three writes leave three backups with no suffix, `-2` and `-3`, in that order.
- `test_retention_script_does_not_overwrite_a_backup`: clock frozen and that second's backup name already taken by a file; `write_settings` of the retention script writes a new `-2` file and leaves the existing one unchanged.
- `test_backup_is_private_during_the_copy`: parametrized over the hook step, the defaults step, the retention script, and the hook step with a malformed settings file; `shutil.copy2` as seen by the writer is wrapped (the wrapper acts only when the copy's source is the settings file and passes every other call to the real function; M6), and when it starts the backup file already exists with mode 600.
- `test_failed_backup_copy_leaves_no_partial_backup`: parametrized over the same three writers; the wrapped copy (limited to the settings file as above; M6) writes some bytes to the destination and raises `OSError`; no file named like a backup is left from this run, an earlier backup placed by the test is unchanged, the settings file's bytes are unchanged, and the result is a failure (a `False` result for the two package steps, an `OSError` from `write_settings` for the script).
- `test_occupied_backup_name_is_reported`: clock frozen and the backup name held by a dangling link; parametrized over the hook step, the defaults step and the retention script (M8); for the two package steps the result is `False` and its message names the settings file, and for the script `write_settings` raises `OSError` (M8); in every case the link is still a link, nothing exists at the link's target, and the settings file is unchanged.
- `test_rewrite_keeps_the_file_mode`: parametrized over modes 600, 640 and 644, each under umask 022 and 077 (the umask is set with `os.umask` and restored in a `finally`); after `install_hooks` the mode equals the mode before.
- `test_new_settings_file_is_private`: `install_hooks` on a missing settings file creates it with mode 600.
- `test_temporary_file_is_never_more_readable`: the original has mode 644; `os.chmod` and `os.replace` as seen by `superclaude.cli.install_hooks` are wrapped. At the `chmod` of the temporary file (a name that starts with `.settings.json.tmp.`) its mode is still 600 and its content is already complete JSON; at the swap its mode is 644. The test fails when no such `chmod` was seen.
- `test_linked_settings_file_stays_a_link`: `settings.json` is a link to a file in another folder under `tmp_path`; after `install_hooks` the link is still a link and the file behind it has the new content.
- `test_settings_link_with_a_missing_target_folder`: `settings.json` is a link to a file in a folder that does not exist; after `install_hooks` the folder and the file exist, the file has mode 600 and the link is still a link.
- `test_hook_merge_reports_a_file_that_is_not_utf8`: the settings file holds bytes that are not valid UTF-8; `install_hooks` returns `False` with "refusing to write" and the backup path in the message, and the settings file's bytes are unchanged.
- `test_user_setup_reports_a_file_that_is_not_utf8`: the same file; `apply_settings_defaults` and `install_rules` each return `False` with "left untouched", and the settings file's bytes are unchanged. The test asserts nothing about rule files.
- `test_rules_step_prints_its_settings_backup`: the output of `install_rules` on a home with an existing `settings.json` holds the path of the settings backup it made.
- `test_linked_hook_script_is_saved_then_updated`: a hook script in the hooks folder is a live link to a file whose content differs from the shipped one; after `install_hooks(..., force=True)` the link is still a link, the file behind it has the shipped content, the old content is in a saved copy next to the link, the saved path is in the message, and the result is success.
- `test_dangling_hook_script_link_is_reported_as_failed`: parametrized over `force` true and false; the result is `False`, the message names that script as failed, nothing exists at the link's target, and another script is installed.
- `test_linked_hook_script_whose_save_fails_is_not_written` (M1): `hooks/freshness-pre-edit.sh` is a live link to a file under `tmp_path` with mode 644 whose content differs from the shipped one; `shutil.copy2` as seen by `superclaude.cli.install_keep` is wrapped to record the call and raise `OSError("disk full")` when the source argument is the link path, and to pass every other call to the real function; then `install_hooks(<tmp settings path>, force=True)`. The wrapper raised exactly once; the linked file's bytes and mode 644 are unchanged; the link still points to the same path; the result is `False`; the message contains `freshness-pre-edit.sh: disk full`; `hooks/freshness-post-read.sh` is installed with the shipped content.
- `test_playwright_step_warns_when_the_settings_backup_fails` (M8): on Linux only; the settings file holds a browser path that no longer exists, `_newest_chromium` is replaced to return a file under `tmp_path` (nothing is installed, no network) and the backup copy raises `OSError`; the first value of `configure_playwright_browser`'s result is `True`, the message names the settings file and the error, and the settings file's bytes are unchanged.

Acceptance criteria:
- `tests/cli/test_settings_write_safety.py` exists and holds the eighteen (M1, M8) test functions named above; no test reads or writes outside `tmp_path`, and none uses the network.
- `./artifacts/t1-failing.log` holds the output of `uv run pytest tests/cli/test_settings_write_safety.py -q` on the code before Tasks 2 to 6 and shows failures for the failing-first cases; the cases of `test_rewrite_keeps_the_file_mode` that match today's umask result may pass.
- `grep -n "_backup_path" tests/cli/test_settings_write_safety.py` prints nothing, and `tests/unit/test_cli_install.py` is unchanged (`git diff --stat` does not list it).

## Phase 2: Settings backup

## Task 2: One numbered, private backup for the two package writers

Depends on: Task 1

In `src/superclaude/cli/install_hooks.py`, delete `_backup_path` (`:535-538`) and put in its place one private function, whose name does not contain `_backup_path` (nor does any other new name in `src/` or `tests/`; B1), that makes a private copy of a settings file at a given backup path: it creates the backup with `touch(mode=0o600, exist_ok=False)`, then runs `shutil.copy2`, and when the copy raises anything it deletes the file it created (and only that file) and raises the error again. It deletes nothing when the `touch` itself fails, so a name that is already taken, also by a dangling link, is left as it is.

- Hook step (`_merge_settings`, `:342-352`): the name comes from `_backup_target` of `src/superclaude/cli/install_keep.py:32`, and the private copy is made inside the existing `try`, so every failure is reported with today's message `Could not back up existing settings.json to <path>: <error>`, no backup path is returned and the settings file is not written. The copy still happens before the content is read (`:354`), so a malformed file is backed up privately too.
- User setup (`_write_settings`, `src/superclaude/cli/install_user_setup.py:160-169`): same name rule and same private copy; the import at `:37` no longer names `_backup_path`. An `OSError` from `_write_settings` is turned into a result by each of its three callers in that caller's own convention: `install_rules` (`:196`) and `apply_settings_defaults` (`:276`) return `False` with a message that names the settings file and the error; `configure_playwright_browser` (`:634`), which reports every problem as a warning and never fails the install, returns its warning form with the same facts.
- Rules step (`install_rules`, `:196-202`): it keeps the backup path that `_write_settings` returns and adds a `💾 Backup: <path>` line to its message, in the form `configure_playwright_browser` uses at `:636`.
- `tests/cli/test_install_hooks.py`: the import at `:34` and `test_backup_path_format` (`:533-539`) are changed to import `_backup_target` from `superclaude.cli.install_keep`; the test gets the name `test_settings_backup_name_format` and the same two assertions.
- The `datetime` import of `install_hooks.py` (`:27`) is removed if nothing else in the file uses it.

Dependents that must keep working: `backup_if_differs` (`install_keep.py:50`) and its five installer callers, unchanged; the backup assertions at `tests/cli/test_install_hooks.py:454` and `:497`, `tests/cli/test_install_user_setup.py:108`, `:236` and `:349`, and `tests/cli/test_update_command.py:338`; `test_case_6_permission_denied` (`tests/cli/test_install_hooks.py:465`), which keeps passing but does not reach the backup: its read-only folder makes creating the hooks folder fail first (`install_hooks.py:195-198`), with a message that contains "could not" (M4).

Acceptance criteria:
- These tests in `tests/cli/test_settings_write_safety.py` pass: `test_two_writes_in_one_second_keep_both_backups`, `test_three_writes_in_one_second_number_the_backups`, the hook-step and defaults-step cases of `test_occupied_backup_name_is_reported` (M8), `test_playwright_step_warns_when_the_settings_backup_fails` (M8), `test_rules_step_prints_its_settings_backup`, and the hook-step and defaults-step cases of `test_backup_is_private_during_the_copy` and `test_failed_backup_copy_leaves_no_partial_backup`.
- `grep -rnI "_backup_path" src/ tests/` prints nothing. This is the source's check 3 with `-I` added, which skips compiled files: the source's command also reports stale compiled files under `__pycache__` (B1).
- `uv run pytest tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py tests/cli/test_update_command.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:230

## Task 3: The same backup rules in the retention script

Depends on: Task 1

In `write_settings` of `src/superclaude/skills/ccsession-tag/retention.py` (`:160-177`), replace the unchecked copy at `:165-166` with the script's own short version of the same rules; the script runs on its own and imports nothing from the package. The name is `settings.json.bak.<stamp>`, and while that name exists `-2`, `-3` and so on are added, as `_backup_target` does. The backup is created with mode 600 and "only if new" before `shutil.copy2` runs. When the copy raises, the file this call created is deleted and the error is raised again, before any temporary file is made, so the settings file is not written. A name held by a dangling link fails at the create: the error is reported and nothing is deleted (M8). `main` already reports an `OSError` (`:252-258`). The rest of the function is unchanged. Then run `make sync-dev`.

Dependents that must keep working: `ensure` (`retention.py:233`), the start of the script by `src/superclaude/cli/install_ccsession.py:108-121`, and the retention tests of `tests/unit/test_ccsession_tag.py:5381-5419` (one backup with the original bytes after a change, none when nothing changed).

Acceptance criteria:
- `test_retention_script_does_not_overwrite_a_backup` and the retention cases of `test_occupied_backup_name_is_reported` (M8), `test_backup_is_private_during_the_copy` and `test_failed_backup_copy_leaves_no_partial_backup` in `tests/cli/test_settings_write_safety.py` pass.
- `uv run pytest tests/unit/test_ccsession_tag.py tests/unit/test_install_ccsession.py -q` passes (a failure in `tests/unit/test_ccsession_tag.py` that depends on this session's settings is rerun with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset before it counts).
- `make verify-sync` passes, and `git status --short` lists no path under `.claude/` as staged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:222

## Phase 3: Settings permissions and unreadable files

## Task 4: Keep the mode, keep the link, and write through a private temporary file

Depends on: Task 2

Rewrite the body of `_atomic_write_json` in `src/superclaude/cli/install_hooks.py` (`:516-532`), following what `write_settings` of the retention script already does (`retention.py:160-177`); the function keeps its name, its place and its two arguments. In this order:

- Resolve the path with `os.path.realpath`, so a link stays a link and the file it points to is written.
- Create the resolved file's parent folder when it is missing.
- Remember the resolved file's permission bits when it exists; a file that does not exist gets mode 600.
- Create the temporary file with `tempfile.mkstemp` in the resolved file's folder, with the prefix `.<resolved file name>.tmp.` (for a settings file that is `.settings.json.tmp.`, the name `tests/cli/test_install_hooks.py:524` searches for).
- Write the content, then apply the remembered mode with `os.chmod`, then swap with `os.replace`.
- On any failure the original is unchanged and the temporary file is removed, as today.

The folder creation at `install_hooks.py:332` and at `install_user_setup.py:162` stays; it creates the link's own folder. No caller changes.

Stated effects, which also go in the pull request: a missing `settings.json` is created with mode 600 and stays 600 after the hook step; a linked `settings.json` is no longer replaced by a plain file, and when the link points to a read-only place the step fails with its existing message (`Atomic write to <path> failed`); the marketplace file written by `_write_catalog` (`install_user_setup.py:388`) goes through the same function, so a new one is created with mode 600 and an existing one keeps its mode. A file that an earlier install widened is not repaired.

Dependents that must keep working: `_merge_settings` (`:486`), `_write_settings` (`install_user_setup.py:168`), `_write_catalog` (`:388`), and `test_case_8_atomic_write_no_partial` (`tests/cli/test_install_hooks.py:507`), which replaces `os.replace` as seen by the module and expects the original unchanged and no leftover.

Acceptance criteria:
- These tests in `tests/cli/test_settings_write_safety.py` pass: every case of `test_rewrite_keeps_the_file_mode`, `test_new_settings_file_is_private`, `test_temporary_file_is_never_more_readable`, `test_linked_settings_file_stays_a_link` and `test_settings_link_with_a_missing_target_folder`.
- `uv run pytest tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py tests/cli/test_update_command.py tests/cli/test_install_skill_safety.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:230

## Task 5: Report a settings file that cannot be read as text

Depends on: Task 4

- `src/superclaude/cli/install_hooks.py:356`: the `except` after the read of the settings file catches `(OSError, ValueError)` instead of only broken JSON. The message keeps today's words (`refusing to write`, `Backup at <path>`) and the backup path is still returned.
- `src/superclaude/cli/install_user_setup.py:153` (`_load_settings`): the `except` catches `(OSError, ValueError)`; the message keeps `left untouched`.

A refusal means only that the settings file is unchanged; the rules step has copied its rule files (`install_user_setup.py:180`) before it reads the settings (`:183`), and that order is not changed.

Dependents that must keep working: `test_case_5_malformed_target_refused` (`tests/cli/test_install_hooks.py:447`) and `test_settings_defaults_refuse_malformed_file` (`tests/cli/test_install_user_setup.py:326`); `configure_playwright_browser` (`install_user_setup.py:609-611`), which treats an unreadable file as skipped.

Acceptance criteria:
- `test_hook_merge_reports_a_file_that_is_not_utf8`, `test_user_setup_reports_a_file_that_is_not_utf8` and the malformed-file case of `test_backup_is_private_during_the_copy` in `tests/cli/test_settings_write_safety.py` pass.
- `uv run pytest tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:230

## Phase 4: Hook-script copy

## Task 6: Save a linked hook script before it is updated, and report a dangling link

Depends on: Task 5

In the copy loop of `_copy_scripts` in `src/superclaude/cli/install_hooks.py` (`:281-297`), with `is_symlink()` tested before `exists()`:

- Destination is a dangling link, with or without `force`: nothing is written and the script goes to the failed list with a message that says it is a dangling link.
- Destination is a live link and `force` is not set: skipped, as today.
- Destination is a live link and `force` is set: inside the existing `try`, `backup_if_differs(src, dest_file)` from `src/superclaude/cli/install_keep.py:42` runs first. When it returns a path, that path is carried into the step's message next to the script's name. When it raises `OSError`, the existing `except` puts the script in the failed list and nothing is written. Then the copy and the `chmod` run as today, through the link.
- Destination is an ordinary file or missing: unchanged, overwritten with no copy.

In every case the loop goes on to the other scripts. `_copy_scripts` keeps its three return values; its only caller is `install_hooks` (`:200`).

Update the module comment of `src/superclaude/cli/install_keep.py` (`:8-9`): hook scripts are overwritten with no copy, except a hook script that is a link, whose differing file is saved first.

Then run the source's acceptance checks as restated in the acceptance criteria below (B1).

Acceptance criteria:
- `uv run pytest tests/cli/test_settings_write_safety.py tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py -q` passes in full (acceptance check 2 of the source), including `test_linked_hook_script_is_saved_then_updated`, `test_dangling_hook_script_link_is_reported_as_failed` and `test_linked_hook_script_whose_save_fails_is_not_written` (M1). The output is saved in `./artifacts/t6-passing.log`.
- `grep -rnI "_backup_path" src/ tests/` prints nothing (acceptance check 3, with `-I` as in Task 2; B1).
- By-hand check with the throwaway home of the source's "Acceptance checks" section (acceptance check 1): after `chmod 600` on the settings file under `$T`, the three steps `install_hooks`, `install_rules` and `apply_settings_defaults` run with `HOME="$T"` and explicit paths under `$T`; `stat -c %a` prints `600` and the earliest backup's content is `{"keep": 1}`. The commands and their output are saved in `./artifacts/t6-by-hand.log`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:230

## Phase 5: Documentation and release note

## Task 7: Say in the upgrade guide how backups are named and when a hook script is saved

Depends on: Task 6

In `docs/getting-started/upgrading.md`:

- `:69` (the `settings.json` row): add that a number (`-2`, `-3`) is added to the name when two backups fall in the same second.
- `:68` and `:458` (hook scripts get no copy): add the one exception, that a hook script which is a link has its differing file saved next to the link before it is updated. These two lines are not in the source's file list; they are in the same file and the change of Task 6 makes them untrue for a linked hook script.

Acceptance criteria:
- `docs/getting-started/upgrading.md` states the numbering at the `settings.json` row and the link exception at both hook-script places; no other line of the file is changed.
- `git diff --stat -- docs/` lists `docs/getting-started/upgrading.md` and no other file.

## Task 8: Add the changelog entry

Depends on: Task 7

Add one entry under `## [Unreleased]` in `CHANGELOG.md`, in the style of the entry at `:7-14` (a `###` heading that names sub-issue 1800 and issue 1766, then bullets). It states what a user will see:

- A rewritten `settings.json` keeps its permission bits; a new one is created private (mode 600).
- A linked `settings.json` stays a link, and a link to a read-only place now fails with a message.
- Settings backups are private while they are written, and a second backup in the same second gets `-2`, `-3` instead of replacing the first; a backup that cannot be made stops the write and is reported.
- A settings file that is not valid UTF-8 is reported instead of ending in a traceback.
- The rules step prints the path of its settings backup.
- A hook script that is a link has its differing file saved before `update` or `--force` updates it; a dangling link is reported as failed and nothing is written.
- Earlier installs may have left `settings.json` and its backups readable by other users of the machine; the installer does not repair this, and `chmod 600 ~/.claude/settings.json ~/.claude/settings.json.bak.*` does.
- Running the installer with `sudo` in the user's home is unsupported.
- The fix in the retention script reaches an existing installation with `superclaude update` or `superclaude install --force`, not with a plain `install`.
- Accepted limits: settings backups are never deleted, and two installers started in the same instant can pick the same backup name, in which case the second fails and can be run again.

Acceptance criteria:
- `CHANGELOG.md` has one new entry under `## [Unreleased]` that names issue 1800 and states each point above; no other entry is changed.
- The entry makes no claim beyond what Tasks 2 to 7 changed (it does not say old backups are deleted, that a widened file is repaired, or that linked hook scripts are refused).
