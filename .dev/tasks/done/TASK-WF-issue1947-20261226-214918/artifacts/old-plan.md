---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issue1947-20261226-213419
version: "1"
priority: High
created_date: "2026-12-26"
---

# Session reader: refuse a mixed-quoted heredoc tag, and make the check against real session files end cleanly (issue 1947)

Source: ./source.md
Goal: The cost record session reader in `.dev/eval-workspaces/exp-cost-recording/` never counts the body of a heredoc whose tag it cannot read (the package is rejected instead of given a wrong task time), and its check against real saved session files ends on its own with a count or a clean named error, with the cause of the earlier crash (exit code 139) named with evidence or stated as not found.

## Constraints

- Only files under `.dev/eval-workspaces/exp-cost-recording/` and this package change. No installed command, skill, agent or hook changes.
- Nothing may turn a package that is rejected today into one that is accepted without an error. A shell form the reader cannot follow ends in a rejected package.
- The reader makes no model call and no network call, and `expcost/sessions.py`, `expcost/record.py`, `expcost/survey.py` and `expcost/realcheck.py` import the standard library and `expcost` only (`tests/test_incomplete_privacy.py` and `tests/test_realcheck.py` check this).
- Saved session files are private. No message text and no command text of a real session may be printed, written into an evidence file, the README, a test or a commit; counts, file names, error names, function names of this tool and running times only. No saved session file is copied into git.
- Evidence of a command is written with `uv run superclaude evidence capture`; a generated file of more than 1000 lines stays out of git.
- The rule that `expcost.realcheck` stops after the first package it reads (`rows: ok`) or after `--max` packages is planned behaviour of part 01 and stays. The count it reports is its last line (`tried=`, `ok=`, `rejected=` and the rest).
- Each of the two halves gets a test that is written first and fails on the code before its fix.
- The part tests are run with `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q`. A full repository test run is not part of this plan.

## Phase 1: A heredoc tag the reader cannot read is never counted

## Task 1: Treat a heredoc opener whose tag does not end at a blank, an operator or the line end as unreadable

Change `_OPENER` and `_executed` in `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py` (source: first acceptance criterion and the first "What was tried" bullet). Today `_OPENER` reads `<<'E'OF` as the tag `E`: the pattern stops at the closing quote and ignores the `OF` that still belongs to the tag. When the stored body then holds a line that is only `E`, `_executed` takes that line as the closing line and reads the rest of the body as executed, so a record append in it is counted without an error.

The new rule: a tag is readable only when the character after it is a blank, a tab, one of the shell operator characters `; & | < > ( )`, or the line end. Any other opener is unreadable and is handled as `_executed` already handles an unreadable opener: every line after the opener's line is blanked, so nothing after it counts as an executed record write. A record line such a command did write then has no call, and `record.rows` rejects the package with `UnmatchedRecord`. No new tag form is accepted by this task.

`_OPENER` is used only by `_executed`, and `_executed` only by `_derive` in the same file. Add the tests to `.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py`, beside `test_a_stored_heredoc_is_never_a_record_write_whatever_its_tag`, and one package-level test to `.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py`, beside `test_a_script_created_by_a_shell_heredoc_and_run_later_rejects_the_package`. Update the sentence on heredoc tags in the "Record writes" rule of `.dev/eval-workspaces/exp-cost-recording/README.md` so that it names this rule.

Acceptance criteria:
- New test cases, written first, for a command that stores a script with `cat > /tmp/w.sh` behind each of the openers `<<'E'OF`, `<<"E"OF` and `<<E'OF'`, whose body holds a line that is only the short tag the old pattern read (`E`) followed by a record append, and that closes with `EOF`: each gives `record_path` None and no record line. They fail on the code before the change (the summary of that failing run is `./artifacts/t1-fails-first.md`) and pass after it.
- A package-level test in `tests/test_rows.py`: a package whose record line was really written by a script stored behind such an opener and run by a later command is rejected with `UnmatchedRecord`, not given a row.
- The same three openers in front of a heredoc fed to `bash` give no record write either (unreadable means not counted), pinned by a test case.
- Every heredoc test that exists today passes unchanged: the quoted, escaped and punctuated tags, `<<-` with leading tabs, the here-string `<<<`, the stored body that gives no line to a write beside it, and the three run forms.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` passes with no test removed or weakened; its summary is `./artifacts/t1-tests.md`. `uv run ruff check .dev/eval-workspaces/exp-cost-recording/` passes.
- The README sentence on heredoc tags says that a tag must be followed by a blank, a shell operator or the line end, and that any other opener is unreadable and leads to a rejected package.

## Phase 2: The check against real session files ends cleanly

## Task 2: Find the cause of the crash of the real-file check, fix it, and bound the check

Depends on: Task 1

Work on `.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py` and, where the cause lies there, `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py` (source: third and fourth acceptance criteria, second to fourth "What was tried" bullets). The last run of `python -m expcost.realcheck` on real files ran into a 38-minute limit and ended with exit code 139 and no count. The cause is not known. Two suspicions to test, neither verified: `_raw_calls` in `sessions.py` calls `_uses` for every file the session wrote, for every shell call, and `_uses` builds its patterns anew on each call; and `candidates` in `realcheck.py` reads every session file and helper file of every matching projects folder into memory at once.

First reproduce and measure, from the folder `.dev/eval-workspaces/exp-cost-recording/`, with the interpreter's fault handler switched on and under a time limit, on the 5 newest finished packages: `uv run python -X faulthandler -m expcost.realcheck <repository root>/.dev/tasks/done ~/.claude/projects --max 5`. Use the standard library profiler or timers around the steps of `main` to find where the time and the memory go. Write what was found into `./artifacts/t2-cause.md`: the exit code and running time of the reproducing run, which function the time is spent in or the crash happens in, the sizes involved as counts (number of session files, of helper files, of shell calls, of written files), and the conclusion: the cause named with this evidence, or "not found" with each thing that was tried. Counts, function names of this tool, file names and times only.

Then fix what the evidence shows, with the smallest change. The outcome of a fix must be the same rows and the same rejections as before for every input the tests hold; a fix changes how long the reading takes or how much memory it uses, never which call writes which record line. Then make the check end cleanly in every case: `realcheck.main` ends with its count line and exit code 0 or 1 as today, or, when it cannot finish within a limit it enforces itself, with one line that names the limit and its value and a distinct non-zero exit code; it never ends by a crash of the interpreter. If a limit option is added to the command line, document it in the README's `main(argv)` entry and the module docstring.

`realcheck.main` and `realcheck.candidates` are called by `.dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py`; `_uses` is called by `_executed` and `_raw_calls`. Add the tests to `tests/test_realcheck.py` (for the check) and `tests/test_totals_calls.py` (for a change in `sessions.py`).

Acceptance criteria:
- `./artifacts/t2-cause.md` exists and names the cause of the exit code 139 with the evidence listed above, or states that it was not found and lists what was tried. It holds no message text and no command text of a real session.
- A test, written first, that fails on the code before the fix and passes after it, and that asserts a count or a result and not a wall-clock time (for example the number of patterns built or of files read for a made-up session with many written files and many shell calls, or the clean limit line and exit code of `main` when its limit is reached on made-up folders). The summary of the failing run is `./artifacts/t2-fails-first.md`.
- When the check stops at a limit, its output is one line that names the limit and its value, and its exit code differs from 0 and 1; a test pins the line and the code on made-up folders.
- Every existing test of `tests/test_realcheck.py` passes unchanged, including the exact output lines and counts of `test_one_ok_one_rejected_one_without_session_files_and_the_counts`, and `test_readme_names_only_functions_the_code_has` passes with any new function named in the README.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` passes with no test removed or weakened; its summary is `./artifacts/t2-tests.md`. `uv run ruff check .dev/eval-workspaces/exp-cost-recording/` passes.
- `expcost/realcheck.py` and `expcost/sessions.py` still import the standard library and `expcost` only, and make no network call.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:1

## Task 3: Run the check on the 5 newest real packages to its end and write what is confirmed into the README

Depends on: Task 2

Run the fixed check from the folder `.dev/eval-workspaces/exp-cost-recording/` on the 5 newest finished packages and capture its output and running time: `uv run superclaude evidence capture --kind command --out <this package folder>/artifacts/t3-real-check.md --owner TASK-WF-issue1947-20261226-213419 -- uv run python -X faulthandler -m expcost.realcheck <repository root>/.dev/tasks/done ~/.claude/projects --max 5`, timed with the shell's `time` or two `date` calls around it (source: third and fifth acceptance criteria). The output of `realcheck` holds package names, counts and error names only.

Then rewrite the entry on the real-file check in the "Known limits" section of `.dev/eval-workspaces/exp-cost-recording/README.md` (today it says the check "is not confirmed on the current code" and names a suspected cause) so that it says what is true after the fix: the date of the run, how many packages were tried, how many were read (`ok=`), the rejections per error name, the measured running time, the limit the check enforces if it has one, and the cause of the earlier crash as `./artifacts/t2-cause.md` states it (named, or not found). Correct any other entry of "Known limits" that this plan made untrue (the entry on an opener that cannot be read, and the entry that the four newest real packages were rejected for script-built record lines if the new run shows another count or reason). Claim nothing that the run did not show.

Acceptance criteria:
- `./artifacts/t3-real-check.md` holds the captured run: it ended on its own, with the count line of `realcheck` or with its clean limit line, and its exit code is not 139 and not a signal. If the run ends in a crash, this task is not done and the work returns to Task 2.
- The README "Known limits" section names the date, the tried and read counts, the rejections per error name and the measured running time of that run, and these equal the values in `./artifacts/t3-real-check.md`.
- The README no longer says the check is "not confirmed on the current code", and no sentence says the reader works on most real packages or states a count the run did not show.
- The README states the cause of the earlier exit code 139 as `./artifacts/t2-cause.md` does: named with its evidence in one sentence, or not found.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` passes (the README tests in `tests/test_realcheck.py` included); its summary is `./artifacts/t3-tests.md`.
- No saved session file and no text of a real session is in any file this task writes.
