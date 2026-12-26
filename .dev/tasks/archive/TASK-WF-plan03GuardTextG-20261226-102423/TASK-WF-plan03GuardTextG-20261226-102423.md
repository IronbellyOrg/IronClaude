---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan03GuardTextG-20261226-102423
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# The launch guard closes two text gaps (issue 1775, part 03)

Source: ./source.md
Goal: The launch guard refuses a merge or GitHub write address also when the word `gh` is added to the command, and refuses a change into a `.git` folder as tampering; nothing the guard refuses today becomes allowed; the guard version moves from 7 to 8 together with the constant, the pinned tests, the plugin copy and the documents the source names.

## Constraints

- Hard limit: no change may make the guard refuse less. Every command the guard refuses today must be refused afterwards. A task that finds a case where the new script would refuse less stops and reports it with the evidence before any further code; the guard is never weakened or worked around.
- Tests come first: Tasks 1 to 3 change only test files and must leave the new tests failing; Tasks 4 to 6 make them pass. A failing new test at the end of Tasks 1 to 3 is the expected result, not a defect. Each new test is run and seen to fail before its fix, and that run is recorded.
- No existing test is deleted, loosened or skipped. An existing allowed case whose verdict would change is a stop-and-report case, not a test to edit.
- Only these files may change: `src/superclaude/hooks/scripts/launch-level-guard.sh`, its byte copy `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (the one constant), `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/skills/test_issue_orca_worktree.py`, `docs/designs/sc-issue-launch-level-hook.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. Evidence goes under `./artifacts/` of this package. Any other file needs the coordinator's word first.
- The flag to narrow is `LL_SGH` (set at the gh word, read where rule H5 is applied). The flag `LL_GH` (set from the lower-case text, read by rule H2) is not changed: narrowing it would make rule H2 fire less.
- The pre-push hook stamp (`src/superclaude/hooks/scripts/launch-level-pre-push.sh` line 2 and its constant in `orca_worktree.py`) is a different stamp and stays as it is. No search and replace of the text "version: 7": change each named place by hand.
- The guard keeps exactly one `sed` call and four `tr` calls; a test counts them.
- Existing test names stay as they are, including `test_the_guard_and_its_mirror_carry_stamp_six_and_agree`.
- Tests start the guard only with a temporary home folder and made-up input. No installed hook and no real settings file is touched. Nothing under `.claude/` is staged; `.dev/tasks` is staged as usual.
- Python runs through `uv run` only.
- Out of scope, recorded as written limits and not changed here: a folder held in a variable, wildcards, a quoted folder name with a space, other ways into the folder (`env -C`, `find -execdir`), `git rev-parse --git-dir`, scripts, and an address held in a variable for the gh word rule.

## Phase 1: Failing tests that describe the wanted behaviour

## Task 1: Add tests for the gh word rule (finding C-0700)

Change only `tests/hooks/test_launch_level_guard.py`. In the table `GH_NAMED` add one new named row list (for example `test_gh_word_outside_command_position`) with these rows, built with the constants `MERGE`, `GHWRITE` and `NONE4` that the file already defines, so each row runs at all four levels through `test_gh_named_cases`:

- `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` expects the merge message (`MERGE`).
- `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` expects the GitHub write message (`GHWRITE`).
- `gh api repos/o/r/pulls/5` expects no refusal (`NONE4`).
- `flock /tmp/l gh mm 5` expects no refusal (`NONE4`); this is the accepted case C-0699 and already has a row elsewhere, which stays.

Acceptance criteria:
- The two refusal rows fail at all four levels against the unchanged guard (the guard allows them today), and the two allowed rows pass. The run is recorded in `./artifacts/t1-red.md` with the test ids and the pass and fail counts.
- No existing row or test of the file is changed or removed; the diff of the file only adds lines.
- `uv run ruff check tests/hooks/test_launch_level_guard.py` and `uv run ruff format --check tests/hooks/test_launch_level_guard.py` end with status 0.

## Task 2: Add tests for the change into a .git folder (finding C-0701)

Change only `tests/hooks/test_launch_level_guard_l2_tokens.py`. Add a new list (for example `CD_GIT_TAMPER`) and a test over it that uses the file's `_check` helper with `"LL-TAMPER"` at every level of `LEVEL_ORDER`, and a second list of commands that must stay allowed, checked with message id `None`.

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
- `git clone /tmp/r.git`
- `cd src && ls`

Acceptance criteria:
- Each refused row fails at all four levels against the unchanged guard, except a row the guard already refuses for another reason; such a row is named in `./artifacts/t2-red.md` with the message it gets today. The three allowed rows pass. The run is recorded in `./artifacts/t2-red.md` with the test ids and counts.
- The first four refused rows and the first two allowed rows are the ones the source names, word for word.
- No existing test or list entry of the file is changed or removed.
- `uv run ruff check` and `uv run ruff format --check` on the file end with status 0.

## Task 3: Move the version pins in the tests to 8

Change only `tests/hooks/test_launch_level_guard.py` and `tests/skills/test_issue_orca_worktree.py`.

- `tests/hooks/test_launch_level_guard.py`: in `test_script_is_executable_with_version_line` the expected line becomes `# launch-level-guard-version: 8`. In `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` the expected line becomes version 8 and `"7"` joins the tuple of old versions that must not be present. The test names stay.
- `tests/skills/test_issue_orca_worktree.py`: the guard text written near line 1491 becomes version 8; in `IR4_CASES` each of the six stale-version rows expects `launch-level-guard-version: 8` in the refusal, and one new row `wrong-version-line-seven` writes a guard with version 7 and expects the same refusal texts; the assertion near line 2502 expects version 8.

Acceptance criteria:
- Against the unchanged guard and constant, the changed pins fail and every other test of the two files gives the result it gave before. The run is recorded in `./artifacts/t3-red.md` with the failing test ids.
- No test is removed or skipped; the pre-push stamp tests are untouched.
- `uv run ruff check` and `uv run ruff format --check` on both files end with status 0.

## Phase 2: The guard rules

## Task 4: Count a gh word for rule H5 only in command position

Depends on: Task 1

Change `src/superclaude/hooks/scripts/launch-level-guard.sh` and copy it byte for byte over `plugins/superclaude/hooks/scripts/launch-level-guard.sh`.

Today the block that starts with `if [ "$b" = gh ]; then` sets `LL_SGH=1` for a gh word at any position of the segment, and the line `[ "$LL_SGH" = 1 ] || LL_CLASSES+=$LL_H5` then drops the H5 classes (a merge address, a GitHub API host) for the whole segment. Set `LL_SGH=1` only when that gh word is the command-position word of the segment (`[ "$LL_CP" = "$i" ]`). Nothing else in the block changes: the group and action table (H1, H3), the repo operand check (H4) and `LL_GH` with rule H2 stay as they are. Add a one-line comment that says why.

Acceptance criteria:
- The Task 1 rows pass at all four levels; the whole of `tests/hooks/test_launch_level_guard.py` passes except the version pins moved in Task 3. Recorded in `./artifacts/t4-test.md`.
- No test that passed before this task fails now. If an existing allowed case is refused now, the task stops and reports the case; no test is edited to fit.
- `cmp` of the source guard and the plugin copy gives status 0.
- The diff of the guard changes only the `LL_SGH` assignment and its comment.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:67

## Task 5: Refuse a change into a .git folder as tampering

Depends on: Task 2, Task 4

Change `src/superclaude/hooks/scripts/launch-level-guard.sh` and copy it byte for byte over the plugin copy.

In the loop over the words of each segment that already adds the TAMPER class for a word ending `.claude` (the loop that starts `for seg in "${segs[@]}"` after the `LL_GLOB` line), add: when the word is exactly `cd` or `pushd`, take the first later word of the same segment that does not start with `-`; put it in lower case; if it is `.git`, starts with `.git/`, ends with `/.git` or holds `/.git/`, add the class TAMPER. Use bash pattern matching only (no new process, no `sed`, no `tr`). The words come from the text with quotes removed, so `cd ".git"` is covered. Add a short comment that names the rule and its limit (text only: a folder in a variable, a wildcard or another way into the folder is not seen).

Acceptance criteria:
- The Task 2 refused rows get the tamper message at all four levels and its allowed rows stay allowed; `tests/hooks/test_launch_level_guard_l2_tokens.py` passes in full and `tests/hooks/test_launch_level_guard.py` passes except the version pins. Recorded in `./artifacts/t5-test.md`.
- No test that passed before this task fails now, the timing tests and the count of `sed` and `tr` calls included. If an existing allowed case is refused now, the task stops and reports it.
- `cmp` of the source guard and the plugin copy gives status 0.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:67

## Phase 3: The version and the proof that no refusal was lost

## Task 6: Raise the guard version to 8 and compare old against new

Depends on: Task 3, Task 5

- `src/superclaude/hooks/scripts/launch-level-guard.sh` line 10 becomes `# launch-level-guard-version: 8`; copy the file byte for byte over the plugin copy.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: `GUARD_VERSION_LINE` becomes `"# launch-level-guard-version: 8"`. Nothing else in the file changes.
- Comparison of old against new on recorded inputs: take the guard of commit 71565a9fd (before this plan) as the old script and the changed guard as the new one. Run the two guard test files once with a recording copy of the guard so that every hook input the tests send is stored; add the Task 1 and Task 2 commands. Replay every stored input through the old and the new script with a temporary home folder at each of the four levels and compare status and message id. The helper script and the stored inputs live outside this package under `.dev/eval-runs/issue-1775/plan03/` (not in git); the summary is `./artifacts/t6-old-new.md`.

Acceptance criteria:
- `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py` and `tests/skills/test_issue_orca_worktree.py` pass in full, the Task 3 pins included. Recorded in `./artifacts/t6-test.md`.
- `./artifacts/t6-old-new.md` gives the number of inputs replayed, the number of differences, and every differing input with its old and new verdict. Every difference is "allowed before, refused now" and is explained by one of the two rules. A single input that was refused before and is allowed now fails this task: stop and report.
- `cmp` of the source guard and the plugin copy gives status 0; `make sync-dev`, `make verify-sync` and `make lint` end with status 0.
- The pre-push stamp is unchanged in the script, the constant and the tests.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1170

## Phase 4: Documents and the pull request notes

## Task 7: Record the rules, their limits and the version in the documents

Depends on: Task 6

- `docs/designs/sc-issue-launch-level-hook.md`, section 5.1, rule H5: say that only a gh word in command position of the segment sets the rule aside. Section 5.1, Tamper: add the rule for the first word after `cd` or `pushd` that does not start with `-` and has `.git` as a whole path part, compared in lower case. Section 16 (residual risks): add the written limits of the source: the guard does not see a folder held in a variable, wildcards, a quoted folder name with a space, other ways into the folder (`env -C`, `find -execdir`), `git rev-parse --git-dir`, scripts, or an address held in a variable for the gh word rule; and a message or commit text that holds the words `cd .git` is refused too (an accepted over-block).
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, the row "Launch-level guard version": add version 8 and what it changed, keeping what the row says about versions 6 and 7.
- `./artifacts/t7-pr-notes.md`: the notes for the pull request text: one outcome per finding number (C-0700, C-0701), the tests run with before and after results, every verdict that changed (from `./artifacts/t6-old-new.md`), and the sentence that the new version line stops governed launches on a machine until a person reinstalls.

Acceptance criteria:
- The design document names every limit listed above and both rules; the technical reference row names version 8. Each statement about the guard matches the changed script (checked by reading the script lines).
- Any test that reads these two documents still passes (`uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_l2_tokens.py -q`), recorded in `./artifacts/t7-test.md`.
- `./artifacts/t7-pr-notes.md` holds the four parts named above and names no file outside the list in Constraints as changed.
