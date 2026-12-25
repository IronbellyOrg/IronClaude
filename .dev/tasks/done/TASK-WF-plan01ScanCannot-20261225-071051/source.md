# Crash-recovery scan: the time option and the project path can no longer run a command

Sub-issue 1 of 5 of issue 1779 (audit follow-up: 18 findings in the crash-recovery skill and the session launcher skill). Closes finding C-0697 (high) and one extra fault found while specifying it.

## In plain words

Background: the crash-recovery skill has a scan script, `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`. Its `--since` option (how far back to look, for example `24h`) is put into shell arithmetic without a check, so a crafted value runs a command. A second place builds a small text-replace program from the project folder's path, so a crafted folder name can do the same.
What each answer does: No answer needed. This is a work item; its plan is approved separately.
Risks: the installed copies on each machine keep the fault until the owner installs the new version. A value without a unit, such as `--since 24`, used to mean 72 hours silently and will now stop with a message.

## What it delivers

1. In `bootstrap_scan.sh` lines 12-19, the value of `--since` is matched against one pattern before any use: a whole number from 1 to 99999 (leading zeros dropped) followed by lower-case `h` or `d`. Anything else stops the scan with exit 2 and one fixed message on stderr that does not repeat the rejected value. An absent or empty value still means 72 hours.
2. A second argument that is not exactly `--since` (for example `--since=24h`) also stops with exit 2 and the same message.
3. At line 126, the search for recent task files uses a relative path (the script has already changed into the project at line 26), and the `sed` step built from the project path is removed.

It claims no more than this: it closes the two places where outside text becomes shell program text.

## Acceptance checks

- `--since 'PWD[$(touch MARK)]h'` and the same with `d` exit 2, print nothing on stdout and create no file `MARK`.
- `--since 08h` reports `"since_hours": 8`; `--since 3d` reports 72.
- The new tests were seen failing on the unfixed script for the finding's own reason, and that output is recorded with the bash version.
- `tests/unit/test_crash_recovery_bootstrap.py` passes, then `make lint`, then `make sync-dev && make verify-sync`.

## Failing-first tests

All in `tests/unit/test_crash_recovery_bootstrap.py`, with a temporary home folder, made-up data, and one shared short environment (the one at lines 84-90 of that file plus `GIT_CEILING_DIRECTORIES` set to the temporary folder).

| Test | Asserts | On the unfixed script |
|---|---|---|
| `test_since_never_runs_a_command`, for `PWD[$(touch MARK)]h` and `PWD[$(touch MARK)]d` | Exit 2, and no file `MARK` anywhere under the temporary folder (searched recursively: the two forms are evaluated in different folders). The process starts in the temporary folder. | fails |
| `test_since_accepts_leading_zeros` | `08h` gives 8, `010h` gives 10, `09d` gives 216, `99999d` gives 2399976 | fails |
| `test_since_rejects_other_values` | `0h`, `00d`, `-5h`, `24`, `1.5h`, `h`, `5H`, `100000h`, `100000d`, and `1h` followed by a newline each exit 2 | fails |
| Second-argument check | `--since=24h` exits 2 with the fixed message | fails |
| `test_project_path_is_never_a_program` | A project folder named `a\|b\|;e touch MARK #` with a recent task file leaves no `MARK`, and the task path is listed correctly | fails |
| Default and window (guard) | No option, `--since` with no value, and an empty value give 72; a file changed two hours ago is listed with `3h` and not with `1h` | passes before and after |

Note: the issue's own example value `a[$(touch MARK)]h` must not be used. It creates no file even on the unfixed script, so a test with it could never fail.

## Needs first

Nothing.

## May run in parallel with

Sub-issues 2 (name cleanup), 3 (installer) and 5 (gateway helper). Not with sub-issue 4, which changes the same script and the same test file and waits for this one to be merged.

## Size

About 1 hour of the issue's own estimate, plus the tests above. Well under 8 hours.

## Out of scope

The JSON output, the folder-name rule, unreadable folders and the git checks of the same script (sub-issue 4). Other programs that git itself can run from a scanned folder's settings (sub-issue 4 closes one of them).

## Revision 1

- Replaces package: TASK-WF-plan01ScanCannot-20261225-070051 (archived under .dev/tasks/archive/TASK-WF-plan01ScanCannot-20261225-070051/)
- Review report: .dev/reflect/pre-TASK-WF-plan01ScanCannot-20261225-070051-20261225070438/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
