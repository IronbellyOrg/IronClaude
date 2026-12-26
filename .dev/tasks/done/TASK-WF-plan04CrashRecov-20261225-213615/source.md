# Crash recovery: a correct, readable answer for any project of any user

Sub-issue 4 of 5 of issue 1779 (audit follow-up: 18 findings in the crash-recovery skill and the session launcher skill). Closes findings C-0715, C-0716, C-0717, C-0718 (all medium), C-0790 and C-0941 (both low).

## In plain words

Background: the crash-recovery skill scans a project and reports unfinished work as JSON (a structured text format programs read). Today the scan looks for session logs under a wrongly built folder name, stops entirely when one folder cannot be read, does not recognise a linked working copy or a subfolder as a repository, and pastes file names and commit titles into its JSON unescaped, so one backslash makes the whole report unreadable. Its log parser fails on odd lines, and the skill text names one user's own folder layout.
What each answer does: No answer needed. This is a work item; its plan is approved separately.
Risks: this is the largest of the five. The JSON rewrite must not change any key, order or type that the skill's text relies on. If its plan proves too large to review, split it there: scan script first, then parser and skill text.

## What it delivers

In `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`:

1. **Folder name (line 31).** The session log folder name is the physical project path with every byte that is not an ASCII letter or digit replaced by `-`, the launcher's rule (`ccsession-tag/scan_sessions.py` line 44). It is built with shell parameter expansion, never by piping the path through `echo`.
2. **Places that cannot be read (lines 37-69, 99-107, 126).** A failing `find` or file read no longer ends the scan. The rest is reported with exit 0, and the scan prints `could not fully check: <path>` on stderr for each such place. Output on stdout stays pure JSON. Limits on a list are applied after all input is read.
3. **Git state (lines 72-84).** A project is a repository when `.git` exists as a file or folder, or when git says the folder is inside a working copy. The counts cover the scanned folder only. `git status` stops hiding its errors, so a repository git refuses to read is named on stderr and never shown as clean. Every git call passes `-c core.fsmonitor=false`, so a program named in the scanned folder's git settings is not run by that route.
4. **JSON.** One small helper (`to_json`, Python run with `-I` so it never loads a `json.py` from the scanned project) replaces every pasted string and every hand-built list. Paths travel NUL-ended, so a path with a space or a newline stays whole. The keys, their order and their types do not change. A failed helper call ends the scan with a non-zero exit.

Elsewhere in the skill:

5. `scripts/parse_session_log.py`: skips a line that is not an object, treats a message that is not an object as empty, keeps only text parts that are strings, reads with replacement for bad bytes, and returns no turns for `--turns 0` or less.
6. `SKILL.md`: the pre-approval of `~/workspace/IronClaude/...` is removed (line 4); the sweep root becomes `--all <folder>` and the skill asks when it is missing; the script is named by its installed path `~/.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` with the project's `.claude/` copy as the alternative; the user's time window is passed on as `--since`. New sentences: the allowed form of the time value; every path in a command is written in single quotes; the git counts cover the scanned folder only; a place named on stderr is listed under "What I could not determine" and is never read as "nothing there"; git's `safe.directory` advice is never repeated or proposed.
7. `refs/investigators.md`: the same installed-path fix for the parser (line 60); the quoting sentence in three prompts; the git prompt also says to pass `-c core.fsmonitor=false`. The six git lines at 111-116 are not edited, because another test pins one of them.

## Acceptance checks

- In a linked working copy, a subfolder, and a project with one unreadable folder and a commit title containing `\d`, the scan exits 0 and its output parses as JSON.
- `grep -rn '~/workspace' src/superclaude/skills/sc-crash-recovery` finds nothing.
- `parse_session_log.py <log> --turns 0` returns `"turns": []`.
- Exit 0 always means stdout is one valid JSON object.
- The tests of sub-issue 1 still pass: the time check stays before every use of the value.
- The new tests were seen failing on the unfixed code for the finding's own reason. `tests/unit/test_crash_recovery_bootstrap.py`, `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_worker_agents.py` pass, then `make lint`, then `make sync-dev && make verify-sync`.

## Failing-first tests

All in `tests/unit/test_crash_recovery_bootstrap.py`, with a temporary home folder, made-up data and the shared short environment of sub-issue 1.

| Test | Asserts | On the unfixed code |
|---|---|---|
| The two pinned folder-name expectations (lines 53 and 112) | Changed to the new rule | fails |
| `test_session_folder_name_uses_the_launcher_rule` | A project named `my_app.v2 x`, reached through a link: its log is found | fails |
| `test_unreadable_folder_does_not_stop_the_scan` (skipped for root) | Exit 0, a file list from a readable folder is kept, stderr names the blocked folder | fails |
| Stand-in `find` that runs the real one and then exits 1 | Exit 0, lists kept, the `could not fully check:` line printed | fails |
| Unreadable execution log; closed session log folder | Other results kept, valid JSON, the place named on stderr | fails |
| `test_worktree_and_subfolder_are_repositories` | Both are repositories; a change in a neighbouring folder is not counted for the subfolder | fails |
| `test_output_is_json_for_hostile_text` | A commit title with `\d`, a quote and a tab; a folder name with a backslash; a log line with a backslash; a path with a newline and a space: each value comes back exactly | fails |
| Log line of more than 300 quotes | Valid JSON | fails |
| `test_home_with_a_space_lists_whole_session_paths` | The full path is listed | fails |
| Stand-in `python3` that fails on one call | The scan exits non-zero | fails |
| Git settings: a program planted through the folder's `core.fsmonitor` setting | The test first proves with a plain `git status` that the planted program runs, then that the scan leaves no marker. If the installed git does not run it, the control step fails and the plan must say so; it is not skipped | fails |
| Skill text tests | The pre-approved tool list loses the machine-specific entry; no `~/workspace` in the skill's Markdown; the quoting sentence is in all four places; the git prompt holds the `core.fsmonitor` sentence | fails |
| Parser | `--turns 0` and `--turns -3` return none; a log with the lines `null`, `5`, `[]`, a message that is null, one good message and a last line cut inside a character returns the good one | fails |
| Guards | A plain folder is not a repository; a repository with no commits is one, with exit 0; stderr is empty when nothing is wrong; empty folders give empty lists; a `json.py` planted in the project is not run | pass before and after |

## Needs first

Sub-issue 1 merged. Both change `bootstrap_scan.sh` and `tests/unit/test_crash_recovery_bootstrap.py`.

## May run in parallel with

Sub-issues 2, 3 and 5. Not with sub-issue 1.

## Size

About 3 hours of the issue's own estimate. The tests added while specifying are not sized; with them this is the largest item, still expected under 8 hours.

## Out of scope

macOS support in the scan (it already needs GNU `find` and `date`). Other git settings of a scanned folder that can run programs, such as a clean filter. Whether Claude Code shortens the folder name of a very long path, or treats accented letters the same way (not checked; follow-up). Two documents outside the skill that cite line numbers of this script (`docs/developer-guide/session-memory.md` line 80, `docs/reference/complexity-consumer-inventory.md` line 699; follow-up).

## Revision 1

- Replaces package: TASK-WF-plan04CrashRecov-20261225-204206 (archived under .dev/tasks/archive/TASK-WF-plan04CrashRecov-20261225-204206/)
- Review report: .dev/reflect/pre-TASK-WF-plan04CrashRecov-20261225-204206-20261225205200/review-1-findings.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan04CrashRecov-20261225-213011 (archived under .dev/tasks/archive/TASK-WF-plan04CrashRecov-20261225-213011/)
- Review report: .dev/reflect/pre-TASK-WF-plan04CrashRecov-20261225-213011-review2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
