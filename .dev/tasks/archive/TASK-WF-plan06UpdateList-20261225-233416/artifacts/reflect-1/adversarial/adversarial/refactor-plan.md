# Refactoring Plan: merged verdict for the plan review of issue 1766, part 06

## Overview

- Base variant: reviewer-1-card (persona analyzer), `variant-1-original.md`
- Incorporated variant: reviewer-2-card (persona qa), `variant-2-original.md`
- Planned changes: 12. Rejected: 7. Overall risk: Low (the output is a merged list of findings; nothing is executed)
- Output: `../merged-verdict.yaml` (one level above this folder), in the shape of the merged verdict of the previous run: `.dev/tasks/archive/TASK-WF-plan03PinnedPlug-20261225-190230/artifacts/reflect-1/adversarial/merged-verdict.yaml`
- "Plan" below means `.dev/tasks/to-do/TASK-WF-plan06UpdateList-20261225-233416/TASK-WF-plan06UpdateList-20261225-233416.md`; "source" means `source.md` beside it; "doctor" means `src/superclaude/cli/doctor.py`; "main" means `src/superclaude/cli/main.py`.
- Verdict of the merged list: FAIL (three blocking findings). Convergence 1.0 (12 of 12 diff points; 6 of 6 probe items settled in Round 3).

## Planned Changes

### Change 1: keep base F1 (Task 2's test filter) as blocking, merged with reviewer-2-card F1

- Source: base F1; reviewer-2-card F1 and the first-pass card F1 are the same defect (counted once, `merged_with`).
- Grade after the debate: Blocking (Decision): the first acceptance check of Task 2 cannot pass at the end of Task 2. `blocking_flag_correct: true`.
- Rationale: C-001, both cards and all advocate statements (95%). The collect-only output shows 32 of 32 tests selected, because the word `update` matches the file name. Probe items INV-006 and INV-007 show that excluding the two tests by name is enough and that no later task's filter selects a test that is still failing.
- recommended_fix: In the first acceptance criterion of Task 2 (plan line 69) replace `-k "update or install_skill or wire"` with `-k "not test_list_reads_commands_from_the_target_folder and not test_importing_the_command_line_leaves_the_import_path_alone"`.
- Risk: Low.

### Change 2: keep base F2 (a plain doctor run hides the file name) as blocking

- Source: base F2; also extra point E-1 from the blind re-grading of the first-pass card (same defect, counted once). Not raised by reviewer-2-card.
- Grade after the debate: Blocking (Decision): Task 4's design sends the unreadable paths to the details only, which `superclaude doctor` prints only with `--verbose` (main lines 540-548); the plan's Goal (line 15), its changelog text (line 140) and source line 15 say doctor names the file. `blocking_flag_correct: true`.
- Rationale: C-003 and X-001, conceded by the Variant 2 advocate in both rounds (97%). INV-008: a `warnings` key added only when a file could not be read keeps the exact-result assertions of the existing tests and prints once.
- recommended_fix: In Task 4 (plan line 99), after "sorted and joined with `, `." insert: "The same line is also returned under a `warnings` key, added only when a file could not be read, so `superclaude doctor` prints it without `--verbose` (`src/superclaude/cli/main.py:540-548`) and the other results keep their exact shape."
- Risk: Low.

### Change 3: keep base F3 (the unreadable-file test proves too little) as blocking, merged with reviewer-2-card F2, with probe items INV-001, INV-002, INV-003 and INV-005 in the fix

- Source: base F3 and reviewer-2-card F2 (one defect). The clause is Decision (reviewer-2-card), not Missing (base card): nothing is absent, a check is too weak (X-002, 95%).
- Grade after the debate: Blocking (Decision): the test of plan line 48 and the criterion of plan line 104 accept a build that fails only on a missing skill, so an unreadable file alone would leave the check passing, against plan line 99 and source line 42. `blocking_flag_correct: true`.
- Rationale: C-002 (92%). Round 3, both advocates: the Round 2 repair (one extra call with `bad.md` alone) was not enough. The check has three returns (doctor lines 362-367, 369-374, 376-380); a test that never installs a skill never reaches the middle one (INV-001), and one that asserts `warnings` in one call only lets a build hide the name when a skill is also missing (INV-002). A second unreadable file with the exact two-path line catches a build that stops at the first unreadable file or keeps one path (INV-003, INV-005).
- recommended_fix: Replace the whole bullet of plan line 48 with: "- `test_skill_check_names_an_unreadable_command_file`, parametrized over two cases: two files `bad.md` and `worse.md` in the commands folder whose bytes are not UTF-8 (`b"\xff\xfe\x00"`), and two files of the same names that are symbolic links to a path that does not exist. Each case calls `_check_skills_installed(skills_dir=..., commands_dir=...)` three times, adding to the same folders: first with only the two unreadable files and no skill; then after installing the skill `sc-other` with `_write_skill` (`:26-32`); then after adding the command `recommend` with `_write_command` (`:18-24`), which needs the skill `sc-recommend`, which is not installed. Every call returns without raising, has `passed` `False`, has in `details` the line `Could not read command file(s): ` followed by both full paths, sorted and joined with `, `, and has `warnings` equal to a list holding only that line; the details of the third call also hold `Missing command-required skill(s): sc-recommend`, which shows that the other files are still checked."
- Risk: Low. The test count stays six and both cases still fail on today's code (the first call crashes at `src/superclaude/cli/install_skills.py:38`).

### Change 4: keep base F5 (the cross mark of install-skill) as Medium, with probe item INV-004 in the fix

- Source: base F5 (MINOR, blocking false). Grade after the debate: Medium (C-005, 90%): no check covers the failures `install_skill_command` returns itself, so a build that drops the mark at main line 510 passes every check.
- recommended_fix: In Task 2 (plan line 66) replace "the failure line prints the mark once." with "the failure line prints the mark once: it adds `❌` only when the message does not already start with it, so the failures `install_skill_command` returns itself keep the mark." In Task 1 (plan line 42) add at the end of the bullet: "Before the replacement, a first call that installs `no-such-skill` with the same `--target` gives exit code 1 and its output holds `❌` exactly once (this call passes today and is a guard)."
- Risk: Low.

### Change 5: keep base F6 (the name of the raising stand-in) as Medium

- Source: base F6 (MINOR, blocking false); the first-pass card F2 is the same defect. Grade after the debate: Medium (C-006, 90%): `_run_step` prints the name of the function it was given (main line 24); with another name the update test stays red at Task 2.
- recommended_fix: In Task 1 (plan line 41) replace "`superclaude.cli.install_core.install_core_files` is replaced by a function that records its call" with "`superclaude.cli.install_core.install_core_files` is replaced by a function named `install_core_files` that records its call".
- Risk: Low.

### Change 6: add extra point E-3 (the changelog entry as its own last commit) as Medium, with probe item INV-010 in the fix

- Source: the blind re-grading of the first-pass card; both Round 2 advocates grade it Medium; Round 3 settles the wording.
- Grade after the debate: Medium: source lines 81-82 ask for a take-in before each commit and the changelog entry as the last commit; plan lines 27 and 29 speak of one commit.
- recommended_fix: Replace plan line 29 with "- For whoever commits this work: take in `origin/integration` before each commit and never while a task is open. The Task 6 changelog entry is committed on its own, as the last commit, after taking in the newest `origin/integration`; code taken in at that point is not retested by this plan." In plan line 27 replace "The full test run happens once, before the commit," with "The full test run happens once, before the first commit,". In plan line 22 replace "The executor's full run before the commit is not changed by this." with "The executor's full run before the first commit is not changed by this."
- Risk: Low.

### Change 7: add extra point E-5a (the list test starts the real codegraph program) as Medium

- Source: the first-pass card F4 (a note there); raised to Medium by both Round 2 advocates: `src/superclaude/cli/install_codegraph.py:104-115` runs `--version` on a copy found on PATH, against "no real program" at plan line 36.
- recommended_fix: In Task 1 (plan line 43) replace "and the listings are not stubbed." with "the listings are not stubbed, and `PATH` is set to an empty folder under `tmp_path` (as `test_install_list_prints_codegraph_block_read_only` does at `:494-496`) so that no real `codegraph` runs."
- Risk: Low. INV-009: the empty PATH breaks neither that test nor the new-process import test.

### Change 8: lower base F4 (the coordinator branch tests) to a Note

- Source: base F4 (blocking true). The blocking flag is withdrawn (`blocking_flag_correct: false`; C-004, 90%): the claim "the criterion cannot fail because of this change" is false, because the same test file loads the real command line in a new process (`tests/cli/test_coordinator_standing_branch.py:621-665` through `src/superclaude/cli/__init__.py`). Plan line 126 is true; it only leaves out that the start-check tests use a stand-in package.
- Grade after the debate: Note. recommended_fix: none required. Optional wording for plan line 126: "that file tests the start check of `src/superclaude/cli/coord_standing/branch.py:196-200` with a stand-in package, and its script at `tests/cli/test_coordinator_standing_branch.py:621` loads the real command line in a new process."
- Risk: Low.

### Change 9: incorporate reviewer-2-card F3 (the review's own coverage record) as a Note

- Source: reviewer-2-card F3 (MAJOR, blocking false). Grade after the debate: Note (C-007, 90%): the omission is in a review input; no plan text rests on it. recommended_fix: none in the plan.
- Risk: Low.

### Change 10: add extra point E-2 (the full test run keeps the normal environment) as a Note

- Source: the blind re-grading of the first-pass card. Both Round 2 advocates: not a plan defect; plan line 22 follows the written order of the person who approves the plan. Whether the repository's whole test suite writes into the real home was checked by nobody.
- Grade: Note. recommended_fix: none required. Optional sentence for plan line 22 that names the departure from source line 76.
- Risk: Low.

### Change 11: add extra point E-4 (the by-hand command is written in two pieces) as a Note

- Source: the first-pass card F3. Both Round 2 advocates: plan lines 22 and 120 are enough to compose the command. Grade: Note. recommended_fix: none.
- Risk: Low.

### Change 12: add the remaining narrow gaps of Round 3 as a Note

- Source: both Round 3 advocates. After the repair of Change 3, three builds that do not fully meet plan line 99 can still pass: one that catches only some kinds of `OSError` (the "no permission" case has no test of its own, which plan line 30 already says); one that does not sort the paths, on a file system that lists them in name order; one that adds a `warnings` key to a result with every file readable (only the no-commands result is compared in full, `tests/unit/test_cli_doctor.py:66-70`).
- Grade: Note. recommended_fix: none.
- Risk: Low.

## Changes NOT Being Made

- reviewer-1-card F4 as blocking (C-004): rejected; its reason is false (see Change 8).
- reviewer-1-card F3's clause "Missing" (X-002): rejected; the grade is Blocking (Decision).
- reviewer-2-card F3 as Medium (C-007): rejected; a Note.
- The fault-finder's own fix for INV-001 (install a skill before the first call): rejected by both Round 3 advocates as not enough alone; it only moves the gap to the no-skill return. Three calls are used.
- `sorted(commands_dir.glob("*.md"))` in plan line 99 (the fault-finder's fix for INV-003): rejected by both Round 3 advocates; the test cannot prove that the code sorts its loop. Two unreadable files are used.
- A folder named `worse.md` as the second unreadable entry (second Round 3 advocate): rejected by the judge; the source names kinds of files only (no permission, not UTF-8, broken link), and plan line 30 already says the "no permission" case has no test of its own. A second file of the same kind is used (first Round 3 advocate).
- Extra point E-5b (new tests in existing files): no finding; source lines 64-70 name those files.

## Risk Summary

Every change edits the merged list of findings only. Rollback: the two cards and the transcript stay on disk.

## Review Status

Auto-approved (non-interactive), 2026-12-26.
