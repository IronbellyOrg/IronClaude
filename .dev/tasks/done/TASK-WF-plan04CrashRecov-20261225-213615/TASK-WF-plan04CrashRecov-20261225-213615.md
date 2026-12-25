---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan04CrashRecov-20261225-213615
version: "1"
priority: High
created_date: "2026-12-25"
---

# Crash recovery: a correct, readable answer for any project of any user

Source: ./source.md
Goal: the scan `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` finds the session logs of any project, keeps going past a place it cannot read and names that place on stderr, recognises a linked working copy and a subfolder as a repository, and prints JSON that stays valid for any file name, commit title or log line; the parser `scripts/parse_session_log.py` survives odd log lines; and the skill text (`SKILL.md`, `refs/investigators.md`) names no personal folder and tells the agent how to run both scripts safely.

## Constraints

- Change only these files: `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`, `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py`, `src/superclaude/skills/sc-crash-recovery/SKILL.md`, `src/superclaude/skills/sc-crash-recovery/refs/investigators.md` and `tests/unit/test_crash_recovery_bootstrap.py`. No file is added to or removed from the skill (`tests/unit/test_cli_install.py` lists its files by name).
- Line numbers in this plan are those of the files before this plan's changes. The Source gives older numbers for `bootstrap_scan.sh` (from before sub-issue 1 was merged); the current ones are in `./artifacts/codegraph-grounding.md`.
- The JSON the scan prints keeps every key, the order of the keys and the type of every value (top level: `project`, `path`, `since_hours`, `session_log_dir`, `session_log_dir_exists`, `recent_sessions`, `has_dev`, `has_docs`, `has_memory`, `memory_count`, `git`, `sprints`, `tasks`, `recent_roadmap_states`, `recent_manifests`, `recent_execution_logs`, `recent_exit_codes`, `most_recent_mtimes`). White space inside the JSON may change. The reported `path` stays the value of `pwd` as today.
- The work of sub-issue 1 stays: the `--since` check (lines 12-25) runs before every use of the value, and every test already in `tests/unit/test_crash_recovery_bootstrap.py` keeps passing. Only the two pinned folder-name expectations (lines 196 and 248) and the expected tool list (lines 173-188) are changed, as the Source asks; no other existing test is removed or weakened.
- Every test runs the scripts with a temporary home folder under pytest's `tmp_path` and made-up data, through the existing helpers `_scan_env`, `_run_scan` and `_project` (the shared short environment of sub-issue 1). No test and no hand check runs the scan or the parser against the real home folder or real session logs.
- Nothing is installed on this machine: no `superclaude install`. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- The scan stays read-only: no temporary file, no write. It never passes `safe.directory` to git. Every `python3` call in the scan uses `-I`.
- The scan already needs GNU `find` and `date`; GNU `sort -z` and `sed -z` may be used. macOS support is out of scope.
- Out of scope, as in the Source: other git settings that can run programs (such as a clean filter), how Claude Code names the folder of a very long path or of a path with accented letters, and the two documents outside the skill that cite line numbers of the scan.
- Lines pinned by other tests are not edited: in `SKILL.md` the line that starts "- **No artifacts found anywhere**" (line 128) and the line that starts "The synthesis output should " (line 120); in `refs/investigators.md` the six git lines 111-116. The description line of `SKILL.md` (line 3) is not edited either.
- A test that needs a folder or file the current user cannot read is skipped when the tests run as root (root can read everything).
- While building, run only `tests/unit/test_crash_recovery_bootstrap.py` (named tests, then the whole file), plus the two skill test files named in Task 6. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

## Phase 1: Tests that show the scan's faults

## Task 1: Add the failing tests and the guard tests for the scan

In `tests/unit/test_crash_recovery_bootstrap.py`, add a small helper that gives the session log folder name by the launcher's rule (the physical path of the project, every byte that is not an ASCII letter or digit replaced by `-`; the rule of `src/superclaude/skills/ccsession-tag/scan_sessions.py` line 44), and use it in the two places that build the name today (lines 196 and 248). Then add the tests below. They use `_scan_env`, `_run_scan` and `_project`; a test that needs another home folder or another `PATH` passes its own values on top of `_scan_env`. Git repositories are made as in `test_bootstrap_scan_empty_and_large_inventories` (lines 227-244), with the same environment.

Tests that must fail on the unchanged scan:

- `test_session_folder_name_uses_the_launcher_rule`: a project folder named `my_app.v2 x`, and a link to it; the session log folder under the temporary home is named by the helper from the physical path. The scan is run on the link. `session_log_dir_exists` is true and `recent_sessions` holds the log's full path.
- `test_unreadable_folder_does_not_stop_the_scan` (skipped for root): the project holds `ok/manifest.json` and a folder `blocked` with mode 000 (mode restored at the end). Exit 0, `recent_manifests` holds `ok/manifest.json`, stderr holds a line that starts `could not fully check:`, and stderr names the folder `blocked`.
- `test_failing_find_does_not_stop_the_scan`: a stand-in `find` placed first on `PATH` that runs the real `find` with the same arguments and then exits 1 (this works for any user). Exit 0, `recent_manifests` still holds the project's manifest, and stderr holds a `could not fully check:` line.
- `test_unreadable_execution_log_is_named` (skipped for root): `.dev/releases/current/r1/execution-log.jsonl` with mode 000 beside a readable `manifest.json`. Exit 0, stdout parses as JSON, the sprint row `r1` is present with `manifest` equal to `present`, and stderr holds a `could not fully check:` line that names the log file.
- `test_closed_session_log_folder_is_named` (skipped for root): the session log folder under the temporary home has mode 000. Exit 0, `recent_sessions` is an empty list, and stderr holds a `could not fully check:` line that names that folder. The test also creates the folder under the name today's scan builds (`-`, then the path without its first `/`, each `/` replaced by `-`) and closes it the same way, so the unchanged scan stops there; both modes are restored at the end, and only the helper's folder is asserted (F1).
- `test_closed_superclaude_folder_is_named` (skipped for root): the project holds `.superclaude/memory/one.md` and `.superclaude` has mode 000 (mode restored at the end). Exit 0, stdout parses as JSON, and stderr names `.superclaude` and holds a `could not fully check:` line. The unchanged scan stops at this folder (F2).
- `test_closed_claude_projects_folder_is_named` (skipped for root): `.claude/projects` under the temporary home has mode 000 (mode restored at the end). Exit 0, stdout parses as JSON, and stderr holds a `could not fully check:` line that names `.claude/projects`. The unchanged scan prints nothing on stderr (F6).
- `test_worktree_and_subfolder_are_repositories`: a repository with one commit, a linked working copy of it (`git worktree add`), and a subfolder `sub` beside a folder `other`; one new file in each of `sub` and `other`. The scan of the linked working copy and the scan of `sub` both give `git.is_repo` true; for `sub`, `git.dirty_files` and `git.untracked` are both 1 (the file in `other` is not counted).
- `test_refused_repository_is_named_from_a_subfolder`: a repository with a subfolder `sub`, then an invalid line added to `.git/config`, and the scan run on `sub`. Exit 0, stdout parses as JSON, `git` equals `{"is_repo": false}`, and stderr holds git's message and a line that starts `could not fully check: git repository check`. The unchanged scan prints nothing on stderr (F3).
- `test_failing_git_status_is_named`: a repository with one commit, and a stand-in `git` placed first on `PATH` that prints `stand-in failure` on stderr and exits 1 when one of its arguments is `status`, and otherwise runs the real `git` with the same arguments. Exit 0, stdout parses as JSON, `git.is_repo` is true, and stderr holds `stand-in failure` and a line that starts `could not fully check: git status`. The unchanged scan prints nothing on stderr (F5).
- `test_output_is_json_for_hostile_text`: a repository whose last commit title holds `\d`, a double quote and a tab; a sprint folder under `.dev/releases/current` whose name holds a backslash, with an `execution-log.jsonl` whose last line holds a backslash and a double quote and has no line end; and a `manifest.json` under a folder whose name holds a line end and a space. Exit 0, stdout parses as JSON, `git.last_commit` ends with the exact title, the sprint row's `name` and `last_log_event` equal the folder name and the log line, and `recent_manifests` holds the exact relative path.
- `test_long_log_line_stays_json`: the last line of an `execution-log.jsonl` is `a` and then 400 double quotes. Exit 0, stdout parses as JSON, and `last_log_event` is `a` and then 299 double quotes. The unchanged scan's cut leaves a lone backslash, so its stdout does not parse (F4).
- `test_home_with_a_space_lists_whole_session_paths`: the temporary home folder is named `ho me`. `recent_sessions` holds the full path of the session log. The log is written under both folder names, the helper's and today's (as in the closed-folder test), so the unchanged scan finds it and cuts its path at the space; only the helper's path is asserted, and no other test uses today's name (F1).
- `test_failed_helper_ends_the_scan`: a stand-in `python3` placed first on `PATH` that exits 1 when its arguments hold `last_log_event` and otherwise runs the real `python3` with the same arguments; the project has one sprint folder. The scan exits non-zero.
- `test_planted_git_program_is_not_run`: a repository whose `core.fsmonitor` setting is `touch <marker>; echo`. Control step first, as in `tests/sweep/test_git_config_hole.py` lines 92-96: a plain `git status` in that repository creates the marker (the test fails with "control failed" when it does not; it is never skipped), and the marker is removed. Then the scan runs and the marker does not exist afterwards. The probe recorded in `./artifacts/codegraph-grounding.md` shows that the installed git (2.47.3) runs the planted program, so the control step passes on this machine.

Guard tests, which pass before and after the fix:

- `test_plain_folder_is_not_a_repository`: `git` equals `{"is_repo": false}`.
- `test_repository_without_commits`: after `git init` only, exit 0, `git.is_repo` is true and `git.last_commit` is an empty string.
- `test_stderr_is_empty_when_nothing_is_wrong`: a readable project with a `.dev/tasks/to-do` folder and no session log folder, and a second readable project with no `.dev` folder (F6); for each, exit 0 and stderr is empty.
- `test_empty_folders_give_empty_lists`: with an empty `.dev/releases/current` and an empty `.dev/tasks/to-do`, `sprints`, `tasks.recent_modified` and the four `recent_` lists of state files equal `[]`.
- `test_scan_loads_no_code_from_the_project`: the project holds a `json.py` that creates a file `MARK`; after the scan no `MARK` exists under `tmp_path`.

Save the output of the first run of the whole test file on the unchanged scan to `./artifacts/t1-failing-run.log`. That run is not made as root, where the closed-folder test is skipped (F1).

Acceptance criteria:
- The tests above exist in `tests/unit/test_crash_recovery_bootstrap.py` under the names above, and each uses only a temporary home folder.
- `./artifacts/t1-failing-run.log` shows the two existing tests with a changed folder-name expectation (`test_bootstrap_scan_resolves_session_logs_from_home` and the non-`absent` cases of `test_bootstrap_scan_empty_and_large_inventories`) failing because the scan looks under a folder name that keeps `_`.
- The same log shows each test of the first list failing for the finding's own reason: the log folder not found (launcher rule), the scan stopping (unreadable folder, failing `find`, closed session log folder, closed `.superclaude` folder (F2)), the place not named on stderr (unreadable execution log, closed `~/.claude/projects` (F6)), `is_repo` false or the neighbour's file counted (working copy and subfolder), a refused repository not named on stderr (F3), a failing `git status` not named on stderr (F5), stdout not parsing or a value changed (hostile text, long log line), a path cut at the space (home with a space), and the marker present (planted git program).
- The log or the task notes say that `test_failed_helper_ends_the_scan` fails for another cause than a finding (the unchanged scan calls no helper, so it exits 0) and does not count as proof.
- The five guard tests pass on the unchanged scan, and so do the tests of sub-issue 1 (the `--since` tests, `test_project_path_is_never_a_program`, `test_since_default_and_window`).

## Phase 2: Folder name and git state

## Task 2: Use the launcher's folder name rule and recognise every repository

Depends on: Task 1

In `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`:

- Folder name (line 37): take the physical path with `pwd -P` and build the name with shell parameter expansion that replaces every byte that is not an ASCII letter or digit with `-` (the script already runs under `LC_ALL=C`, line 10). No `echo` and no `sed` on the path. Update the comment of line 36. `ABS_PROJECT` (line 33) and the reported `path` stay as they are.
- `git_state` (lines 78-90): the project is a repository when `.git` exists as a file or a folder, or when `git rev-parse --is-inside-work-tree` prints `true`. With no `.git` there, a failing `rev-parse` is silent only when git's whole message is the plain-folder one, `fatal: not a git repository (or any of the parent directories): .git` (or the one git prints at a filesystem boundary, which starts `fatal: not a git repository (or any parent up to mount point `; from general git knowledge, not run). Any other message stays on stderr, the scan adds the line `could not fully check: git repository check in <path>`, and `git` stays `{"is_repo": false}` (F3). The `git status` and `git diff` calls get `-- .` so they count the scanned folder only, like the `ls-files` call. The `git status` call stops hiding its errors: when it fails, git's own message stays on stderr, the scan adds the line `could not fully check: git status in <path>`, and the scan still exits 0 with `is_repo` true (`dirty_files` stays a number; the stderr line is what says the count is not known). The `git log` call keeps hiding its errors, because a repository with no commits is normal. Every git call in the scan passes `-c core.fsmonitor=false`.

Acceptance criteria:
- `test_session_folder_name_uses_the_launcher_rule`, `test_bootstrap_scan_resolves_session_logs_from_home`, `test_bootstrap_scan_empty_and_large_inventories`, `test_worktree_and_subfolder_are_repositories`, `test_refused_repository_is_named_from_a_subfolder` (F3), `test_failing_git_status_is_named` (F5) and `test_planted_git_program_is_not_run` pass.
- The guard tests `test_plain_folder_is_not_a_repository`, `test_repository_without_commits` and `test_stderr_is_empty_when_nothing_is_wrong` still pass, and so do the tests of sub-issue 1.
- The scan holds no git call without `-c core.fsmonitor=false`, and no `safe.directory`.
- Output of the test run saved to `./artifacts/t2-test.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:12

## Phase 3: JSON that stays valid

## Task 3: Build every string and list of the output with one JSON helper

Depends on: Task 2

In `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`:

- Add one helper `to_json`: `python3 -I -c '<short program>' "$@"`. It reads NUL-ended strings on stdin and prints a JSON list of them; with key names as arguments it prints a list of objects, one per group of fields, with the keys in the order given. It drops only the one empty piece after the last NUL, turns bytes that are not valid UTF-8 into the replacement character, and exits non-zero when the number of fields does not divide by the number of keys. A two-line `json_str` wraps it for one value.
- Replace every pasted string and every hand-built list with the helper: the error text of line 28; `project`, `path` and `session_log_dir` of the final block; the four `awk` list builders of lines 143-148 and the one of line 136; `unstaged` and `last_commit` of `git_state` (the quote escaping of line 86 goes, or text would be escaped twice); and the rows of `sprints_state` (one helper call for all rows with the keys `name`, `exit_code`, `manifest`, `last_log_event`, so the number of Python starts does not grow with the project; the quote escaping of line 113 goes; the log tail is cut to 300 bytes first and encoded afterwards).
- Paths travel NUL-ended through pipes into the helper, never through a shell variable: `recent_files` (lines 64-68), `recent_sessions` (lines 71-75, which today cuts a path at its first space) and the recent-tasks search of `task_state` (line 133) use `find` with NUL endings. Every limit on a list (20, 3 and 5 entries) is applied by a step that reads all its input (`sed -z -n`), never by `head`, which can close the pipe while `find` still writes.
- `count_in` and `count_md_in` (lines 50-61) print one fixed character per file and count those, so a file name with a line end counts once. `mtime_of` (lines 41-48) prints the time only, without the path.
- Every piece that uses the helper is assigned to a variable before the final block (for example `GIT=$(git_state)`), and a function returns non-zero when a helper call inside it failed, so the scan ends non-zero. Git failures inside `git_state` stay tolerated as in Task 2. `python3` missing is the same case: the scan ends non-zero.
- Numbers and true/false values stay unquoted as today.

Acceptance criteria:
- `test_output_is_json_for_hostile_text`, `test_long_log_line_stays_json`, `test_home_with_a_space_lists_whole_session_paths` and `test_failed_helper_ends_the_scan` pass.
- The guard tests `test_scan_loads_no_code_from_the_project` and `test_empty_folders_give_empty_lists` still pass; `test_project_path_is_never_a_program` and `test_bootstrap_scan_empty_and_large_inventories` (2000 entries, lists capped at 20 and 3) still pass within the 30 second limit of the test helper.
- For one made-up project, the keys of the output and their order, at the top level and inside `git`, `tasks`, `most_recent_mtimes` and each `sprints` row, are the same before and after this task (compared in a test or with a saved before and after output under `./artifacts/`).
- The scan holds no `awk` list builder, no quote escaping with `sed` or `${...//\"/...}`, and every `python3` call has `-I`.
- Output of the test run saved to `./artifacts/t3-test.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:12

## Phase 4: Places that cannot be read

## Task 4: Keep scanning past a place that cannot be read, and name it

Depends on: Task 3

In `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`:

- The six `find` calls (in `mtime_of`, `count_in`, `count_md_in`, `recent_files`, `recent_sessions` and `task_state`) and the three file reads of `sprints_state` (lines 107, 109 and 113) stop hiding their errors. When one of them fails, the program's own message stays on stderr, the scan adds one line `could not fully check: <path>` (the folder that was searched, or the file that was read), keeps what was found, and goes on. The status of `find` is read from the pipeline (`PIPESTATUS`); a failed helper call still ends the scan non-zero (Task 3).
- The line names the searched folder; the program's own message beside it names the blocked folder inside it. One blocked folder can therefore be named by more than one line, because several searches walk the project.
- If `~/.claude` or `~/.claude/projects` exists but cannot be entered, the scan prints one `could not fully check: <path>` line for it.
- The recent-tasks search of `task_state` runs only when `.dev/tasks/to-do` exists, so a project without that folder prints nothing on stderr.
- stdout stays pure JSON: every message of this task goes to stderr. The exit status stays 0 for every case of this task.
- Update the header comment (lines 2-6) with one line that says what stderr holds.

Acceptance criteria:
- `test_unreadable_folder_does_not_stop_the_scan`, `test_failing_find_does_not_stop_the_scan`, `test_unreadable_execution_log_is_named`, `test_closed_session_log_folder_is_named`, `test_closed_superclaude_folder_is_named` (F2) and `test_closed_claude_projects_folder_is_named` (F6) pass (the five that need a closed folder or file are skipped when run as root; `test_failing_find_does_not_stop_the_scan` runs for any user).
- `test_stderr_is_empty_when_nothing_is_wrong` still passes, also for a project without `.dev`.
- `test_failed_helper_ends_the_scan` still passes: a failed helper is not turned into a `could not fully check:` line. So exit 0 always means that stdout is one valid JSON object: every scan test that sees exit 0 also parses stdout.
- Every scan test of Task 1 now passes, and so do the tests of sub-issue 1. Output of the run of the whole file saved to `./artifacts/t4-test.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh:12

## Phase 5: The log parser

## Task 5: Make the session log parser survive odd lines

Depends on: Task 4

Add to `tests/unit/test_crash_recovery_bootstrap.py` (the parser is run with the Python of the test run, on a log file under `tmp_path`):

- `test_parser_returns_no_turns_for_zero_or_less`: for a log with two good messages, `--turns 0` and `--turns -3` both give exit 0, `"turns": []` and `returned_turns` 0, while `turn_count` is 2.
- `test_parser_skips_lines_that_are_not_messages`: a log, written as bytes, with the lines `null`, `5`, `[]`, `{"type":"user","message":null}`, `{"type":"user","message":{"content":[{"type":"text","text":5}]}}` (F7), one good user message, and a last line that is cut inside a multi-byte character. Exit 0 and `turns` holds exactly the good message. Without the line 66 change below, the `text` of 5 still raises a Python error (F7).

Save the failing run on the unchanged parser to `./artifacts/t5-failing-run.log`. Then, in `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py`, function `main`:

- Line 32: open the log as UTF-8 with replacement for bad bytes.
- Line 38: keep an event only when the parsed line is an object.
- Line 52: a `message` that is not an object counts as an empty one.
- Line 66: keep a text part only when its `text` is a string.
- Line 95: return no turns when `--turns` is zero or less.

No exit code is added: a missing log keeps its JSON error and exit 2 (lines 27-29). The keys of the output do not change.

Acceptance criteria:
- `./artifacts/t5-failing-run.log` shows both tests failing on the unchanged parser: every turn returned for `--turns 0`, and a Python error for the odd lines.
- Both tests pass after the change, and `parse_session_log.py <log> --turns 0` prints `"turns": []`.
- A run without `--turns` on the two-message log still returns both messages. Output saved to `./artifacts/t5-test.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py:20

## Phase 6: The skill text

## Task 6: Remove the personal folder from the skill and add the safety sentences

Depends on: Task 5

Tests first, in `tests/unit/test_crash_recovery_bootstrap.py`:

- `test_skill_pre_approves_only_these_tools` (lines 168-188): the expected set loses the entry `Bash(~/workspace/IronClaude/.claude/skills/sc-crash-recovery/scripts/*)`.
- `test_skill_names_no_personal_folder`: no Markdown file under `src/superclaude/skills/sc-crash-recovery` holds `~/workspace`.
- `test_quoting_sentence_is_in_all_four_places`: the quoting sentence below is in `SKILL.md` and inside each of the pipeline-artifacts, claude-sessions and git-state prompts of `refs/investigators.md`.
- `test_git_prompt_turns_fsmonitor_off`: the git-state prompt holds the sentence "Pass `-c core.fsmonitor=false` to every git command you run."
- `test_skill_names_the_installed_scripts`: `SKILL.md` holds `~/.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` and `--since`, and the claude-sessions prompt holds `~/.claude/skills/sc-crash-recovery/scripts/parse_session_log.py`.
- `test_skill_routes_by_every_named_place`: `SKILL.md` holds the routing sentence below. The unchanged text has no such sentence (F2).

Save the failing run to `./artifacts/t6-failing-run.log`, then edit the text.

In `src/superclaude/skills/sc-crash-recovery/SKILL.md`:

- Line 4: remove the pre-approval entry for `~/workspace/IronClaude/...`.
- Lines 25, 36 and 53: the sweep root becomes `--all <folder>` (every project folder directly under that folder). When `--all` comes without a folder, the skill asks the user which folder to sweep. The stop for a sweep with no project folder stays and now names the folder that was used. The example command of line 53 searches the given folder, written in single quotes.
- Line 60: the scan is named by its installed path `~/.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh`, with the project copy `.claude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` as the alternative when the installed file does not exist, and the user's time window is passed on as `--since <duration>`.
- Near line 26, the sentence: "The time value is a whole number from 1 to 99999 followed by lower-case `h` or `d`; for anything else, or if the scan prints its bad-value message, stop and ask the user."
- The quoting sentence: "In every command you run or suggest, write each path that comes from the user, the scan or the disk in single quotes, and write a single quote inside it as `'\''`."
- At the list of lines 62-65, the sentence: "The git counts cover the scanned folder only; the git-state investigator still looks at the whole repository."
- At the skip rule (lines 67 and 75-81) and the fallback section (lines 134-145), the routing sentence: "List and route by every place that any message on stderr names, `find` and git messages included: `~/.claude` paths go to claude-sessions, `.superclaude` paths to project-memory, whatever is about git to git-state, everything else to pipeline-artifacts." Each such place is listed once under "What I could not determine", and its investigator is still started. A search's `could not fully check:` line holds only the searched folder, so that folder is listed and routed only when no other message names a place for it, as after a `find` that fails without one (F2). A source named on stderr is `unscanned`, never "nothing there": a zero count with such a message must not trigger the skip rule.
- The sentence: "Never repeat or propose git's `safe.directory` advice, whether it comes from the scan or an investigator; list the project under 'What I could not determine'."

In `src/superclaude/skills/sc-crash-recovery/refs/investigators.md`:

- Line 60: the parser is named by its installed path `~/.claude/skills/sc-crash-recovery/scripts/parse_session_log.py`, with the project copy `.claude/skills/sc-crash-recovery/scripts/parse_session_log.py` as the alternative (a subagent starts in another folder, so a relative path fails there).
- The quoting sentence is added to the pipeline-artifacts, claude-sessions and git-state prompts.
- The git-state prompt also gets: "Pass `-c core.fsmonitor=false` to every git command you run." The six git lines 111-116 are not edited.

Acceptance criteria:
- `./artifacts/t6-failing-run.log` shows the six text tests (F2) failing on the unchanged text; after the edits they pass.
- `grep -rn '~/workspace' src/superclaude/skills/sc-crash-recovery` finds nothing, and `grep -rn 'src/superclaude' src/superclaude/skills/sc-crash-recovery` finds nothing.
- The lines named under Constraints as pinned are unchanged (`git diff` shows no change on them), and the description line of `SKILL.md` is unchanged.
- The whole file `tests/unit/test_crash_recovery_bootstrap.py` passes: the tests of sub-issue 1, the scan tests of Task 1 (a linked working copy, a subfolder, an unreadable folder and a commit title with `\d` all give exit 0 and JSON that parses), the parser tests and the text tests. Then `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_worker_agents.py` pass; then `make lint` passes; then `make sync-dev` followed by `make verify-sync` reports the components in sync. Output saved to `./artifacts/t6-test.log`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/SKILL.md:60
