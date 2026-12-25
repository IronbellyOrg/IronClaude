---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-plan03InstallerS-20261225-163140
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Hand-run launcher installer: it can no longer damage or lose the settings file

Source: ./source.md
Goal: the hook step of `src/superclaude/skills/ccsession-tag/install.sh` writes the Claude Code settings file through `write_settings` of `src/superclaude/skills/ccsession-tag/retention.py` (one-step replace, stamped backup), stops the install with a plain message when that cannot be done, and `write_settings` never overwrites an earlier backup.

## Constraints

- Change only these files: `src/superclaude/skills/ccsession-tag/install.sh`, `src/superclaude/skills/ccsession-tag/retention.py` and `tests/unit/test_ccsession_tag.py`. `tests/unit/test_install_ccsession.py` is not touched (issue 1766 is changing it). The packaged installer under `src/superclaude/cli/` is not changed; `src/superclaude/cli/install_keep.py` is only read.
- Out of scope: a lock against another program that writes the settings file between the read and the replace.
- Every test runs the installer or `retention.py` with a temporary home folder under pytest's `tmp_path` (`HOME` set to it, environment from the existing `_allowed_env()` helper). No test and no hand check runs either installer against the real home folder, and nothing under the real `~/.claude/` is read or written.
- Nothing is installed on this machine: no `superclaude install`. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- `write_settings` keeps what it does today: a linked settings file stays a link and its target is updated, the file mode is kept, the new content is written to a temporary file in the same folder and moved into place with one `os.replace`, and the temporary file is removed when anything fails. The time format `%Y%m%dT%H%M%SZ` stays.
- The hook step never falls back to writing the settings file in place. A settings file that is not valid JSON, or whose top level or `hooks` value has the wrong type, is left untouched with the warnings printed today and exit 0 of that step.
- The retention step of `install.sh` (lines 176-180) keeps its rule: warn and continue.
- No existing test in `tests/unit/test_ccsession_tag.py` is removed or weakened.
- While building, run only `tests/unit/test_ccsession_tag.py` (the named tests, then the whole file). A failure in that file counts only after a re-run with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset, because the file reads the running session's settings. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

## Phase 1: Tests that show the fault

## Task 1: Add the failing tests and the guard tests for the settings write

In `tests/unit/test_ccsession_tag.py`, beside the retention tests (after `test_install_sh_leaves_user_settings_alone_where_managed_settings_win`, near line 5561), add the tests below. They use the helpers already there: `SKILL_DIR`, `RETENTION`, `_allowed_env()`, `_user_settings(tmp_path, content)` and the way `test_install_sh_sets_retention_only_when_absent_or_lower` runs `install.sh` with `HOME` set to `tmp_path / "home"`. Tests that call `write_settings` directly load `retention.py` from `RETENTION` with `importlib.util.spec_from_file_location`.

New tests, named as in the Source section "Failing-first tests":

- `test_install_sh_keeps_the_original_settings_in_a_backup`: the temporary home holds a settings file without hooks and without `cleanupPeriodDays` (so the hook step and the retention step both write in one run) and an older file `settings.json.bak` with other bytes. After one run of `install.sh`: exactly one file matching `settings.json.bak.*` has the original bytes of the settings file, and `settings.json.bak` still has its own bytes.
- `test_install_sh_replaces_settings_in_one_step`: the settings file already holds `cleanupPeriodDays` 90 and no hooks; a second hard link to it is made with `os.link` before the run. After the run the settings file holds the hooks and the second link still holds the original bytes.
- `test_two_backups_in_one_second_are_both_kept`: `write_settings` is called twice on one settings file with the clock of the loaded module fixed (monkeypatch `time.gmtime` or `time.strftime` of that module so both calls get the same stamp). Afterwards there are two files matching `settings.json.bak.*`, the first equals the original bytes and the second equals the content after the first call.
- `test_install_sh_stops_when_the_backup_cannot_be_written`: the settings path in the temporary home is a link to a real settings file whose name is about 250 characters long in another temporary folder, so a stamped backup name beside it is too long for the file system. The run of `install.sh` exits non-zero, the target file has its original bytes, the output holds one line saying the settings were not changed, and the output does not hold "Install complete".

One more test, not in the Source list (F5), which fails on the unchanged code:

- `test_install_sh_stops_when_the_writer_cannot_be_loaded`: `install.sh` runs from a copy of the skill without `retention.py`, over a settings file without hooks. It exits non-zero, the settings bytes are unchanged, and the output holds the one line saying the settings were not changed and does not hold "Install complete".

Guard tests for behaviour that must stay (add each one that the file does not already have):

- `test_write_settings_keeps_a_linked_settings_file_a_link`: the settings path is a link; after `write_settings` it is still a link and its target holds the new content.
- `test_write_settings_keeps_the_file_mode`: a settings file with mode 0640 has mode 0640 afterwards.
- `test_write_settings_leaves_the_original_when_the_replace_fails`: with `os.replace` of the loaded module made to raise `OSError`, the call raises, the settings file has its original bytes and no file starting with `.settings-` is left in the folder.
- `test_install_sh_second_run_changes_nothing` (F2): after one run of `install.sh`, a second run leaves the settings bytes the same, adds no file matching `settings.json.bak.*` and prints "Already registered".

Save the output of the first run of the new tests on the unchanged code to `./artifacts/t1-failing-run.log`.

Acceptance criteria:
- The tests above (F2) exist in `tests/unit/test_ccsession_tag.py` under the names above, and each uses only a temporary home folder.
- On the unchanged code, `./artifacts/t1-failing-run.log` shows `test_install_sh_keeps_the_original_settings_in_a_backup` failing because `settings.json.bak` was overwritten or no stamped backup holds the original, `test_install_sh_replaces_settings_in_one_step` failing because the second link changed, and `test_two_backups_in_one_second_are_both_kept` failing because only one backup exists. These three are the failing-first proof.
- The same log shows `test_install_sh_stops_when_the_backup_cannot_be_written` failing; the log or the task notes say that this failure has another cause than the finding (the unchanged hook step uses a short fixed backup name and does not stop) and does not count as proof.
- The guard tests (F2) pass on the unchanged code.
- No existing test of the file is changed.

## Phase 2: The fix

## Task 2: Give every backup of `write_settings` a free name

Depends on: Task 1

In `src/superclaude/skills/ccsession-tag/retention.py`, function `write_settings` (lines 160-177): replace the fixed backup name of lines 164-166 with a name that is free. Start with `<name>.bak.<stamp>`; while that path exists use `<name>.bak.<stamp>-2`, then `-3`, and so on. Copy the few lines of `_backup_target` from `src/superclaude/cli/install_keep.py` lines 32-39 into `retention.py` (as a small helper or inline); do not import them, because the skill is installed without the package. Keep the stamp format `%Y%m%dT%H%M%SZ` and keep taking the time through the module's `time` so the test can fix the clock. `write_settings` returns the path of the backup it wrote, or `None` when there was no file to back up, so a caller can print the name; its one caller `ensure` (line 233) keeps ignoring the result. Update the docstring sentence at line 28 to name both forms (`settings.json.bak.<UTC stamp>`, with `-2`, `-3` added when that name is taken).

Acceptance criteria:
- `test_two_backups_in_one_second_are_both_kept` passes: two calls in one second leave two backups and the first equals the original bytes.
- The guard tests (F2) of Task 1 and the existing tests `test_retention_ensure_raises_a_low_value_and_keeps_a_high_one` (one backup equal to the original after one `ensure`) and `test_retention_ensure_leaves_a_file_it_cannot_judge_untouched` still pass.
- `retention.py` imports nothing from the `superclaude` package.
- Output of the test run saved to `./artifacts/t2-test.log`.
- Start state: none, launch path unchanged: src/superclaude/skills/ccsession-tag/retention.py:241

## Task 3: Make the hook step of `install.sh` write through `write_settings` and stop when it cannot

Depends on: Task 2

In `src/superclaude/skills/ccsession-tag/install.sh`:

- Line 96: pass the installed skill folder `$TARGET_SKILL_DIR` to the inline Python step as a third argument.
- In the inline Python step, lines 159-168: remove the `shutil.copy2` to the fixed `.bak` name and the in-place `open(settings_path, "w")` write. Instead, only when `added` is not empty (the early exit at lines 155-157 for "Already registered" stays): set `sys.dont_write_bytecode = True` first, load `retention.py` from the installed skill folder with `importlib.util.spec_from_file_location`, and call its `write_settings(Path(settings_path), data)`. Print the backup's file name when one was written (in place of the fixed text of line 162), then the "Registered ... hook" line as today.
- If the writer cannot be loaded (file missing, import error, no `write_settings`) or the call raises, print one plain line that says the hooks were not registered, why, and that the settings file was not changed, and exit the Python step with a non-zero status. Because of `set -e` (line 24) the installer then stops before "Install complete" (line 181). Nothing writes the settings file in place as a fallback.
- The earlier exits of the step for a settings file that is not valid JSON or has the wrong shape (lines 122-136) stay as they are, with exit 0.
- The header comment (lines 12-14) says the hook step replaces the file in one step and keeps a stamped backup.
- The retention step (lines 176-180) is not changed.

Acceptance criteria:
- `test_install_sh_keeps_the_original_settings_in_a_backup`, `test_install_sh_replaces_settings_in_one_step`, `test_install_sh_stops_when_the_backup_cannot_be_written` and `test_install_sh_stops_when_the_writer_cannot_be_loaded` (F5) pass.
- After a run of `install.sh` in a temporary home, started from a copy of the skill made without `__pycache__` (as at test file line 7347; F1), the installed skill folder `<home>/.claude/skills/ccsession-tag/` holds no `__pycache__` folder (asserted in one of the new install tests).
- A second run of `install.sh` over the result changes nothing and prints "Already registered": `test_install_sh_second_run_changes_nothing` (F2) passes, and so do the other tests of the file that run `install.sh` (near lines 351, 1270, 1295 and 5552).
- The whole file `tests/unit/test_ccsession_tag.py` passes (a failure counts only after a re-run with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset); then `make lint` passes; then `make sync-dev` followed by `make verify-sync` reports the components in sync. Output saved to `./artifacts/t3-test.log`.
- `install.sh` contains no `open(settings_path, "w")` and no copy to a fixed `settings.json.bak`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/install.sh:96
