# Hand-run launcher installer: it can no longer damage or lose the settings file

Sub-issue 3 of 5 of issue 1779 (audit follow-up: 18 findings in the crash-recovery skill and the session launcher skill). Closes finding C-0710 (medium).

## In plain words

Background: the session launcher skill has a hand-run installer, `src/superclaude/skills/ccsession-tag/install.sh`. To add its start-up hook it copies the Claude Code settings file to one fixed backup name and then rewrites the settings file in place (lines 159-167). A crash in the middle leaves a broken settings file that every session reads, and a second run overwrites the only backup. The same skill already has a safe writer (`write_settings` in `retention.py`, lines 160-177) that replaces the file in one step.
What each answer does: No answer needed. This is a work item; its plan is approved separately.
Risks: the backup-name change also reaches the main installer, which uses the same writer; it only adds backups. Nobody may run either installer against the real home folder while building this.

## What it delivers

1. `install.sh` (line 96 and lines 159-168) passes the installed skill folder to its Python step, loads `write_settings` from the installed `retention.py`, and uses it in place of the fixed `.bak` copy and the in-place write. Writing of Python cache files is turned off first, so no cache folder appears in the skill.
2. `write_settings` is called only when a hook was really added. If the writer cannot be loaded or the write fails, the hook step prints one plain message that the settings are untouched, and the run stops with a non-zero exit and no "Install complete". Nothing falls back to writing in place. The later retention step keeps its documented rule: warn and continue. A settings file that is not valid JSON is left untouched, as today.
3. `retention.py` lines 164-166 pick a backup name that is free: `settings.json.bak.<time>`, then `settings.json.bak.<time>-2`, `-3`, and so on. The few lines are copied from `src/superclaude/cli/install_keep.py` lines 32-39, not imported, because the skill is installed without the package. The time format stays, and the printed line names the new form.

## Acceptance checks

- After an install over an existing settings file, one `settings.json.bak.<time>` is byte for byte the original.
- An older `settings.json.bak` is unchanged.
- If the final replace fails, the original file is intact and no temporary file remains.
- At every moment the settings path holds a complete old file or a complete new one.
- The new tests were seen failing on the unfixed code for the finding's own reason. `tests/unit/test_ccsession_tag.py` passes, then `make lint`, then `make sync-dev && make verify-sync`. A failure in that file counts only after a re-run with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset, because the file reads the running session's settings.

## Failing-first tests

All in `tests/unit/test_ccsession_tag.py`, beside the retention tests, with a temporary home folder.

| Test | Asserts | On the unfixed code |
|---|---|---|
| `test_install_sh_keeps_the_original_settings_in_a_backup` | With settings that make both writes happen in one run: one stamped backup equals the original bytes, and an existing `settings.json.bak` is unchanged | fails |
| `test_install_sh_replaces_settings_in_one_step` | A second hard link to the original file still holds the original bytes afterwards, so the file was replaced, not rewritten in place | fails |
| `test_two_backups_in_one_second_are_both_kept` | `write_settings` twice with a fixed clock: two backups, and the first equals the original | fails |
| `test_install_sh_stops_when_the_backup_cannot_be_written` | The settings path is a link to a file with a name of about 250 characters, so the backup name is too long: unchanged bytes, non-zero exit, one plain message, no "Install complete" | fails, but for another reason than the finding; it does not count as the failing-first proof |
| Existing behaviour (guard) | A linked settings file stays a link and its target is updated; file mode 0640 is kept; a failing replace leaves the original bytes and no temporary file; a second install run changes nothing | passes before and after |

## Needs first

Nothing in code. Sub-issue 1 is merged first by policy.

## May run in parallel with

All four other sub-issues. `tests/unit/test_install_ccsession.py` is not touched, because issue 1766 is changing it.

## Size

About 1.5 hours of the issue's own estimate, plus the tests above. Well under 8 hours.

## Out of scope

The packaged installer under `src/superclaude/cli/`. A lock against another program that writes the settings file between the read and the replace (that loss is possible today and needs a lock both programs honour).

## Revision 1

- Replaces package: TASK-WF-plan03InstallerS-20261225-162108 (archived under .dev/tasks/archive/TASK-WF-plan03InstallerS-20261225-162108/)
- Review report: .dev/reflect/pre-TASK-WF-plan03InstallerS-20261225-162108-20261225162504/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
