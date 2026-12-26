---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan03GuardTextG-20261226-120816
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# The launch guard closes two text gaps (issue 1775, part 03)

Source: ./source.md
Goal: The launch guard applies the two rules of the source: a `gh` word sets rule H5 (a merge address or a GitHub API host) aside only when it is the program of its command part, and the first word after `cd` or `pushd` that does not start with `-` and has `.git` as a whole path part is refused as tampering. The forms these two rules do not catch are written down as limits. Nothing the guard refuses today becomes allowed. The guard version moves from 7 to 8 together with the constant, the pinned tests, the plugin copy and the documents the source names.

## Constraints

- Hard limit: no change may make the guard refuse less. Every command the guard refuses today must be refused afterwards. A task that finds a case where the new script would refuse less stops and reports it with the evidence before any further code; the guard is never weakened or worked around.
- Departure from the source on one row: the source says `git clone /tmp/r.git` stays allowed. The guard refuses it today at all four levels with its unknown-command message (source, section "Regeneration 1", first fact). This plan tests that row as "keeps today's refusal" and never adds `clone` to the guard's list of allowed git subcommands. The pull request notes name this departure.
- Tests come first: Tasks 1 to 3 change only test files and must leave the new tests of new behaviour failing; Tasks 4 to 6 make them pass. A failing new test at the end of Tasks 1 to 3 is the expected result, not a defect. Each new test of new behaviour is run and seen to fail before its fix, and that run is recorded.
- No existing test is deleted, loosened or skipped. An existing allowed case whose verdict would change is a stop-and-report case, not a test to edit.
- "The guard test set" in this plan means these eight files: `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/hooks/test_launch_level_guard_registration.py`, `tests/hooks/test_launch_level_guard_speed.py`, `tests/hooks/test_launch_level_guard_with_identity.py`, `tests/hooks/test_launch_level_guard_worker.py`, `tests/skills/test_issue_orca_worktree.py` and `tests/skills/test_confirmation_channels.py`. It is run with `uv run pytest <the eight files> -q`. The speed test depends on machine load: a speed test that fails in the run before the change is recorded and is not a stop; one that passed before and fails after is run once more alone, and a second failure is a stop-and-report case.
- Every other test that reads or installs the guard is covered by the one full test run (`make test`) that the submit steps make before the commit, on a tree that holds commit 704c96b49. That run is not a task of this plan.
- Only these files may change: `src/superclaude/hooks/scripts/launch-level-guard.sh`, its byte copy `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (the one constant), `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/skills/test_issue_orca_worktree.py`, `docs/designs/sc-issue-launch-level-hook.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. Evidence goes under `./artifacts/` of this package. Any other file needs the coordinator's word first, and the file is then written into the part text under "Extra files" before it is changed.
- Three guides outside that list say the guard is at version 7: `docs/developer-guide/branch-protection.md` line 133, `docs/developer-guide/release-pipeline.md` line 56 and `docs/user-guide/freshness-hooks.md` line 62. They change only if the coordinator's approval message for this plan names them as extra files (Task 7).
- The flag to narrow is `LL_SGH` (set at the gh word, read where rule H5 is applied). The flag `LL_GH` (set from the lower-case text, read by rule H2) is not changed: narrowing it would make rule H2 fire less.
- The pre-push hook stamp (`src/superclaude/hooks/scripts/launch-level-pre-push.sh` line 2 and its constant in `orca_worktree.py`) is a different stamp and stays as it is. No search and replace of the text "version: 7": change each named place by hand.
- The guard keeps exactly one `sed` call and four `tr` calls; a test counts them.
- Existing test names stay as they are, including `test_the_guard_and_its_mirror_carry_stamp_six_and_agree`.
- Tests start the guard only with a temporary home folder and made-up input. No installed hook and no real settings file is touched. Nothing under `.claude/` is staged; `.dev/tasks` is staged as usual.
- Python runs through `uv run` only.
- Out of scope, recorded as written limits and not changed here. For the `cd` rule: a folder held in a variable, wildcards, a quoted folder name with a space, other ways into the folder (`env -C`, `find -execdir`), `git rev-parse --git-dir`, scripts, a redirection between `cd` or `pushd` and the folder name (for example `cd 2>/dev/null .git`), a line continuation between them, and a path that holds, before `.git`, any character the guard cuts or blanks, for example a comma, an accented letter, `$(...)` or `${...}` (`cd /tmp/a,b/.git && echo x >> config`, `cd /home/josé/p/.git && echo x >> config`, `cd "$(pwd)/.git" && echo x >> config`, `cd ${HOME}/repo/.git && echo x >> config`; review finding M4). For the gh word rule: an address held in a variable, a `gh` word that is a redirection target placed before the program (for example `>gh curl ...`), a `gh` word that is the value of a wrapper option (for example `sudo -u gh curl ...`), a `gh` word from a quoted variable value placed before the program (`X="a gh" curl -o view -X PUT https://api.github.com/repos/o/r/pulls/1/merge`), and a `gh` word read inside a quoted text after a separator, because the guard removes quotes before it cuts the text at `;` (`curl -H "x: a;gh pr view" -X PUT https://api.github.com/repos/o/r/pulls/1/merge`; review finding M4). Today's guard allows the following forms and they stay allowed: for `cd`, the redirection, the line continuation and the cut or blanked character; for the `gh` word, the redirection target, the wrapper option value, the quoted variable value and the quoted text. The pull request notes report them.

## Phase 1: Failing tests that describe the wanted behaviour

## Task 1: Record the state before the change and add tests for the gh word rule (finding C-0700)

First, before any file is changed, run the guard test set and record the result in `./artifacts/t1-before.md`: the command, the pass and fail counts, and the id of every failing test. A failing test in this run that is not a speed test is a stop-and-report case.

Then change only `tests/hooks/test_launch_level_guard.py`. In the table `GH_NAMED` add one new named row list (for example `test_gh_word_outside_command_position`) with these rows, built with the constants `MERGE`, `GHWRITE` and `NONE4` that the file already defines, so each row runs at all four levels through `test_gh_named_cases`:

- `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` expects the merge message (`MERGE`).
- `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` expects the GitHub write message (`GHWRITE`).
- `gh api repos/o/r/pulls/5` expects no refusal (`NONE4`).
- `flock /tmp/l gh mm 5` expects no refusal (`NONE4`); this is the accepted case C-0699 and already has a row elsewhere, which stays.
- `gh pr view 1; echo gh pr merge 5` expects the merge message (`MERGE`); it holds two gh words and guards the resets named in Task 4.

Acceptance criteria:
- `./artifacts/t1-before.md` exists and was written before the first change to any file of the list in Constraints.
- The two rows with the trailing `gh` word fail at all four levels against the unchanged guard (the guard allows them today), and the other three rows pass. The run is recorded in `./artifacts/t1-red.md` with the test ids and the pass and fail counts.
- No existing row or test of the file is changed or removed; the diff of the file only adds lines.
- `uv run ruff check tests/hooks/test_launch_level_guard.py` and `uv run ruff format --check tests/hooks/test_launch_level_guard.py` end with status 0.

## Task 2: Add tests for the change into a .git folder (finding C-0701)

Change only `tests/hooks/test_launch_level_guard_l2_tokens.py`. Add three new lists and one test over each, all through the file's `_check` helper at every level of `LEVEL_ORDER`: a list of commands that must be refused with `"LL-TAMPER"` (for example `CD_GIT_TAMPER`), a list that must stay allowed (message id `None`), and a list that keeps today's refusal with `"LL-UNKNOWN"`.

Refused (tamper message):
- `cd .git && echo x >> config`
- `cd /repo/.git && mv hooks old`
- `pushd .git; cp /tmp/x hooks/`
- `cd .git && ls`
- `cd -P .git && ls` (the first word after `cd` that does not start with `-`)
- `cd .GIT && ls` (compared in lower case)
- `cd sub/.git/info && ls` (`.git` as a whole path part in the middle)

Stay allowed:
- `cd .github && cat config.yml`
- `cd src && ls`
- `cd`
- `cd -`
- `pushd`

Keeps today's refusal (unknown-command message, before and after):
- `git clone /tmp/r.git`

Acceptance criteria:
- Each refused row fails at all four levels against the unchanged guard, except a row the guard already refuses for another reason; such a row is named in `./artifacts/t2-red.md` with the message it gets today. The five allowed rows and the one row that keeps today's refusal pass. The run is recorded in `./artifacts/t2-red.md` with the test ids and counts.
- The first four refused rows and the first allowed row are the ones the source names, word for word; the clone row is the source's command with the verdict the guard gives today.
- No existing test or list entry of the file is changed or removed.
- `uv run ruff check` and `uv run ruff format --check` on the file end with status 0.

## Task 3: Move the version pins in the tests to 8

Change only `tests/hooks/test_launch_level_guard.py` and `tests/skills/test_issue_orca_worktree.py`.

- `tests/hooks/test_launch_level_guard.py`: in `test_script_is_executable_with_version_line` the expected line becomes `# launch-level-guard-version: 8`. In `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` the expected line becomes version 8 and `"7"` joins the tuple of old versions that must not be present. The test names stay.
- `tests/skills/test_issue_orca_worktree.py`: in `IR4_CASES` each of the six stale-version rows expects `launch-level-guard-version: 8` in the refusal, and one new row `wrong-version-line-seven` writes a guard with version 7 and expects the same refusal texts; the assertion near line 2502 expects version 8.

Acceptance criteria:
- Against the unchanged guard and constant, the changed pins and the new row `wrong-version-line-seven` fail (that row because the launch succeeds; review finding M1) and every other test of the two files gives the result it gave in `./artifacts/t1-before.md`, apart from the new rows of Task 1. The run is recorded in `./artifacts/t3-red.md` with the failing test ids.
- No test is removed or skipped; the pre-push stamp tests are untouched.
- `uv run ruff check` and `uv run ruff format --check` on both files end with status 0.

## Phase 2: The guard rules

## Task 4: Count a gh word for rule H5 only in command position

Depends on: Task 1

Change `src/superclaude/hooks/scripts/launch-level-guard.sh` and copy it byte for byte over `plugins/superclaude/hooks/scripts/launch-level-guard.sh`.

Today the block that starts with `if [ "$b" = gh ]; then` holds one line, `LL_SGH=1 LL_GG= LL_GA= LL_HV=0`, which runs for a gh word at any position of the segment, and the line `[ "$LL_SGH" = 1 ] || LL_CLASSES+=$LL_H5` then drops the H5 classes (a merge address, a GitHub API host) for the whole segment. Change only the value given to `LL_SGH`: it is set to 1 only when that gh word is the command-position word of the segment (`[ "$LL_CP" = "$i" ]`). The three resets `LL_GG= LL_GA= LL_HV=0` stay as they are and run for every gh word, whatever its position. Nothing else in the block changes: the group and action table (H1, H3), the repo operand check (H4) and `LL_GH` with rule H2 stay as they are. Add a one-line comment that says why.

Acceptance criteria:
- The Task 1 rows pass at all four levels, the row with two gh words included; the whole of `tests/hooks/test_launch_level_guard.py` passes except the version pins moved in Task 3. Recorded in `./artifacts/t4-test.md`.
- No test of the guard test set that passed in `./artifacts/t1-before.md` fails now, apart from the Task 2 and Task 3 tests that wait for Tasks 5 and 6 (the speed rule of Constraints applies). If an existing allowed case is refused now, the task stops and reports the case; no test is edited to fit.
- `cmp` of the source guard and the plugin copy gives status 0.
- The diff of the guard shows the three resets still run without a condition, and changes only how `LL_SGH` gets its value, plus the comment.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:67

## Task 5: Refuse a change into a .git folder as tampering

Depends on: Task 2, Task 4

Change `src/superclaude/hooks/scripts/launch-level-guard.sh` and copy it byte for byte over the plugin copy.

In the loop over the words of each segment that already adds the TAMPER class for a word ending `.claude` (the loop that starts `for seg in "${segs[@]}"` after the `LL_GLOB` line), add: when the word is exactly `cd` or `pushd`, look for the first later word of the same segment that does not start with `-`. When the segment has no such word, add nothing. Otherwise put that word in lower case; if it is `.git`, starts with `.git/`, ends with `/.git` or holds `/.git/`, add the class TAMPER. The guard treats an unset variable as an error, so the code never reads past the last word of the segment. Use bash pattern matching only (no new process, no `sed`, no `tr`). The words come from the text with quotes removed, so `cd ".git"` is covered. Add a short comment that names the rule and its limit (text only: a folder in a variable, a wildcard, a redirection before the folder name or another way into the folder is not seen).

Acceptance criteria:
- The Task 2 refused rows get the tamper message at all four levels, its allowed rows stay allowed (`cd`, `cd -` and `pushd` alone included) and the clone row keeps the unknown-command message; `tests/hooks/test_launch_level_guard_l2_tokens.py` passes in full and `tests/hooks/test_launch_level_guard.py` passes except the version pins.
- The guard test set is run; no test that passed in `./artifacts/t1-before.md` fails now, apart from the Task 3 pins that wait for Task 6 (the speed rule of Constraints applies), the timing tests and the count of `sed` and `tr` calls included. If an existing allowed case is refused now, the task stops and reports it. Recorded in `./artifacts/t5-test.md`.
- `cmp` of the source guard and the plugin copy gives status 0.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:67

## Phase 3: The version and the proof that no refusal was lost

## Task 6: Raise the guard version to 8 and compare old against new

Depends on: Task 3, Task 5

- `src/superclaude/hooks/scripts/launch-level-guard.sh` line 10 becomes `# launch-level-guard-version: 8`; copy the file byte for byte over the plugin copy.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: `GUARD_VERSION_LINE` becomes `"# launch-level-guard-version: 8"`. Nothing else in the file changes.
- `tests/skills/test_issue_orca_worktree.py`: the guard text that `launch_scene` writes (near line 1491) becomes version 8, in the same step as the constant (review finding M1).
- Comparison of old against new on recorded inputs. The old script is the guard of commit 71565a9fd (before this plan); the new script is the changed guard. Recording: run `tests/hooks/test_launch_level_guard.py` and `tests/hooks/test_launch_level_guard_l2_tokens.py` once with a small pytest plugin, kept under `.dev/eval-runs/issue-1775/plan03/` and loaded from the command line, that wraps the helper `_run` in both test modules and stores every hook input sent through `_run` (review finding M3); no repository file is changed for this. The commands of Tasks 1 and 2 are among the stored inputs because their tests are in those files. Replay: for every distinct stored input and each of the four levels, make a fresh temporary home, write a launch record at that level for the session id the input carries, and start the old and the new script with that input; compare the exit status and the message, with the temporary folder path replaced by a fixed word. An input whose session id the guard would not accept (the rule of `ll_valid_sid`), a missing id included, is replayed with no record and counted separately (review finding M3). The summary states that inputs sent in ways other than `_run` are not replayed. The replay also holds one control input known to be refused (`gh pr merge 5`). The plugin, the replay script and the stored inputs live outside this package under `.dev/eval-runs/issue-1775/plan03/` (not in git); the summary is `./artifacts/t6-old-new.md`.

Acceptance criteria:
- The guard test set passes in full, the Task 3 pins included (the speed rule of Constraints applies). Recorded in `./artifacts/t6-test.md` beside the counts of `./artifacts/t1-before.md`.
- `./artifacts/t6-old-new.md` gives the number of distinct inputs replayed, the number replayed with no record, the number of refused results for the old script and for the new script (both above zero, and the control input refused by both), the number of differences, and every differing input with its level and its old and new result.
- Every difference is of one of two kinds and is explained by one of the two rules: "allowed before, refused now", or "refused before and now, with a different message". A single result that was refused before and is allowed now fails this task: stop and report.
- The summary lists each of the nine newly refused commands of Tasks 1 and 2 as "allowed before, refused now" at each of the four levels, 36 results in all: the `curl` row with the trailing `gh` word with the merge message, the `wget` row with the trailing `gh` word with the GitHub write message, and the seven refused `cd` and `pushd` rows with the tamper message. The control input `gh pr merge 5` gets the merge message from both scripts at all four levels. No other row of those two tasks is required to differ (review finding M2).
- `cmp` of the source guard and the plugin copy gives status 0; `make sync-dev`, `make verify-sync` and `make lint` end with status 0.
- The pre-push stamp is unchanged in the script, the constant and the tests.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1170

## Phase 4: Documents and the pull request notes

## Task 7: Record the rules, their limits and the version in the documents

Depends on: Task 6

- `docs/designs/sc-issue-launch-level-hook.md`, section 5.1, rule H5: say that only a gh word in command position of the segment sets the rule aside. Section 5.1, Tamper: add the rule for the first word after `cd` or `pushd` that does not start with `-` and has `.git` as a whole path part, compared in lower case. Section 16 (residual risks): add every written limit of the last bullet of Constraints, for both rules, and that a message or commit text that holds the words `cd .git` is refused too (an accepted over-block). Add one more over-block (review finding M4, traced by reading): `timeout -s KILL 60 gh pr create --repo o/r --body "uses api.github.com"` is refused today at levels W, WA and F and allowed at FS; where the guard takes the option's value for the program, it is expected to be refused after Task 4 at FS too, as a direct GitHub API call.
- `docs/designs/sc-issue-launch-level-hook.md`, the paragraph "Current L1 freshness requirement" (line 36 today): add that the guard and the claim preflight now require `# launch-level-guard-version: 8`, with version 6, version 7 and version 8 named as the steps after version 5 and what each changed. The history already in the paragraph stays.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, the row "Launch-level guard version" that names versions 6 and 7 (line 230 today; the row of the same name at line 208 is a historical record and stays as it is; review finding M5): add version 8 and what it changed, and change the sentence on what the claim script's preflight requires so that it names the version 8 line. What the row says about the history of versions 6 and 7 stays.
- The three guides named in Constraints: if the coordinator's approval message for this plan names them as extra files, change in each the statement "version 7" for this guard to version 8 with one clause on what version 8 changed, and record the message id in `./artifacts/t7-pr-notes.md`. If it does not, change none of them and list them in the notes as a follow-up.
- `./artifacts/t7-pr-notes.md`: the notes for the pull request text, in five parts: (1) one outcome per finding number (C-0700, C-0701); (2) the tests run with before and after results (from `./artifacts/t1-before.md` and `./artifacts/t6-test.md`), with the sentence that the full test run has an after result only; (3) every verdict that changed (from `./artifacts/t6-old-new.md`), the departure from the source on the clone row, and every form that the last bullet of Constraints marks as allowed by today's guard (review finding M4); (4) the sentence that the new version line stops governed launches on a machine until a person reinstalls; (5) the line `Refs IronbellyOrg/IronClaude#1775 (part 03)`, and no closing word (Fixes, Closes, Resolves) anywhere in the notes.

Acceptance criteria:
- The design document names every limit of the last bullet of Constraints and both rules, and its paragraph "Current L1 freshness requirement" names version 8 as the required line; the technical reference row that names versions 6 and 7 (review finding M5) names version 8 as the line the preflight requires.
- Each statement that this task writes or changes, and the version that paragraph and that row give as required, matches the changed script (checked by reading the script lines). Other statements of the two documents are outside this task.
- The tests that read the two documents pass: `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_l2_tokens.py tests/hooks/test_launch_level_guard_registration.py tests/skills/test_confirmation_channels.py -q`, recorded in `./artifacts/t7-test.md`.
- `./artifacts/t7-pr-notes.md` holds the five parts named above, holds no closing word, and names no file as changed that is outside the list in Constraints, apart from the three guides when the coordinator named them.
