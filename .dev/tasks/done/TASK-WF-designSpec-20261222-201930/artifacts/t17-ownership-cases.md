# Task 17: ownership cases the coordinator ordered, with observed outputs

Plain summary. Two gaps the coordinator named were real, and so were four more that the new tests
found. Each is fixed in `src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh`
(disclosed edits, listed below) and each has regression tests in
`tests/skills/test_skill_creator_script.py` that fail when the fix is taken out (section 3).
Nothing here touches a real GitHub repository: every case runs in a temporary repository
under `/tmp` with a local bare `origin`, the fake `gh` and the fake `uv` of the test harness.

## 1. The cases, and whether a guard already covered each

| # | Case | Covered before? | Result now | Test |
|---|---|---|---|---|
| A1 | A planned root-level file (`CHANGELOG.md`, no slash in its name) changed between planning and the first build | No. `planned_targets` skipped every backticked name without a slash, so `build-check` printed `ok` (observed in section 2, before) | `build-check: refused E-SKC-OWNERSHIP before_build CHANGELOG.md`; no `before-build.txt`, no implement call, index, HEAD and file bytes unchanged. Direct start, rerun and coordinator takeover all stop | `test_person_edit_before_the_build_is_told_apart[direct|interrupted|transfer]` |
| A2 | The same root-level file changed during an interruption (resume after a stopped build) | No (same cause) | `refused E-SKC-OWNERSHIP between_attempts CHANGELOG.md`; after the person restores it the same line resumes and task 3 changes the file itself | `test_root_level_planned_file_edited_during_the_interruption_stops` |
| B1 | The run's plan or source copy edited after a stopped or cut-off build, package not staged | No. The package folder is left out of the ownership walk, so `build-check` printed `ok` | `refused E-SKC-OWNERSHIP between_attempts <path>` (stopped build) or `unexplained` (cut-off attempt) | `test_package_file_edited_after_an_interrupted_build_stops[plan\|source-stop\|cutoff-False]` |
| B2 | The same edit with the package staged (as attended implement leaves it) | Yes, by an existing guard: the edit makes the path staged in part, so `stage-guard --at start` of wave 0 refuses `E-SKC-PARTIAL-STAGE <path> (during the run)` before `build-check` runs (observed in sections 2, before and after) | unchanged: the same stop; the path is untouched | the `-True` cases of the same test |
| B3 | The plan or source edited after the build finished, before publication | No. `stage-plan` listed the plan in the stage list and printed `stage-plan: ok stage=8` (it would have been committed under the run's name) | `stage-plan: refused E-SKC-OWNERSHIP after_build <path>`, `conflict.md` written, nothing staged or committed; `build-check` says the same | `test_package_file_edited_after_the_build_stops_before_publication[plan\|source]` |
| C | A file of a completed task edited while the stand-in was cut off in task 3 (note F1.2) | No. It printed `unexplained` with no tree | `refused E-SKC-OWNERSHIP completed_task_changed <path>`; `conflict.md` cites task 3's start tree and the read-only `git diff <tree> -- <path>` line | `test_person_edit_to_a_completed_tasks_file_stops` |
| D | A commit made on the branch during the interruption (note F1.4) | The stop was covered (`head_moved`); its recovery lines printed nothing (`git status --short -- HEAD`) | same stop; the recovery lines now read the commits since the baseline (`git log --oneline <base>..HEAD`, `git diff --stat <base> HEAD`) | `test_commit_made_during_the_run_stops` |

Two more defects the new tests found, both in the ownership walk, both fixed:

* E. A new file that only a folder entry of a `files=` field covers (no task names it) is reported
  `unexplained` (the design row `test_person_edit_to_a_path_no_task_names_stops`); it was reported as `between_attempts`.
* F. `attempt_trees` handed the start trees of later attempts to an earlier attempt, so a run that
  stopped after task 1, was cut off in task 3 of its second attempt and then resumed with no edit at all was
  refused at wave 6 with `completed_task_changed` for task 2's files (output F below).

The Recovery line of a stop is printed by the session from `## Result` of `SKILL.md` (the script prints the stop line and writes
`conflict.md`); `test_person_edit_to_an_approved_file_during_the_interruption_stops` checks that
sentence is in the skill.

## 2. Observed outputs

Harness: `/tmp/impl/cases.py` (it builds the same temporary repository and stand-ins as the tests and prints each command with
what it printed). Run twice: `uv run python /tmp/impl/cases.py` (the script of this checkout) and
`SKC_CREATOR_SCRIPT=/tmp/impl/before/all.sh uv run python /tmp/impl/cases.py` (the script with the six
fixes of this task taken out, made by `/tmp/impl/mk_before.py`). `<run>` is `.dev/skill-creator/<key>`.

### After (the script of this checkout)

```text

=== A1. a planned ROOT-LEVEL file (CHANGELOG.md) changed between planning and the first build
$ creator.sh build-check --run <run>
  build-check: refused E-SKC-OWNERSHIP before_build CHANGELOG.md
  [exit 1]
$ cat <run>/conflict.md
  Skill creator ownership conflict
  wave: 5
  paths:
  - CHANGELOG.md	before_build	baseline.txt
  recovery:
  git status --short -- CHANGELOG.md
  git diff -- CHANGELOG.md
before-build.txt written:  False | implement stand-in called: None

=== A2. the same file changed while the run was interrupted after a stopped build (resume)
$ creator.sh build-check --run <run>
  build-check: refused E-SKC-OWNERSHIP between_attempts CHANGELOG.md
  [exit 1]
$ cat <run>/conflict.md
  Skill creator ownership conflict
  wave: 5
  paths:
  - CHANGELOG.md	between_attempts	build-1-end.txt
  recovery:
  git status --short -- CHANGELOG.md
  git diff -- CHANGELOG.md

=== B1. the run's plan edited after a stopped build, package not staged
$ creator.sh build-check --run <run>
  build-check: refused E-SKC-OWNERSHIP between_attempts .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md
  [exit 1]
$ cat <run>/conflict.md
  Skill creator ownership conflict
  wave: 5
  paths:
  - .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md	between_attempts	build-1-end.txt
  recovery:
  git status --short -- .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md
  git diff -- .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md

=== B2. the run's plan edited after a stopped build, package staged (as attended implement leaves it)
$ creator.sh stage-guard --run <run> --at start   (wave 0 of the rerun, before build-check)
  stage-guard: refused E-SKC-PARTIAL-STAGE .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md (during the run)  [exit 1]

=== B3. the run's source copy edited after a stopped build, package not staged
$ creator.sh build-check --run <run>
  build-check: refused E-SKC-OWNERSHIP between_attempts .dev/tasks/to-do/TASK-WF-sample-20261201-000000/source.md
  [exit 1]

=== B4. the run's plan edited after the build finished (archived, after-build.txt written), before publication
$ creator.sh stage-plan --run <run> --plan-id <id> --key <key>
  stage-plan: refused E-SKC-OWNERSHIP after_build .dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md  [exit 1]
$ cat <run>/conflict.md
  Skill creator ownership conflict
  wave: 6
  paths:
  - .dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md	after_build	after-build.txt
  recovery:
  git status --short -- .dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md
  git diff -- .dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md

=== C. a completed task's file edited after the stand-in was cut off in task 3 (F1.2)
$ creator.sh build-check --run <run>
  build-check: refused E-SKC-OWNERSHIP completed_task_changed src/superclaude/skills/sc-sample-protocol/refs/work.md
  [exit 1]
$ cat <run>/conflict.md
  Skill creator ownership conflict
  wave: 5
  paths:
  - src/superclaude/skills/sc-sample-protocol/refs/work.md	completed_task_changed	tree 70249fc05388ca44041a562c35e37125cf8aa780
  recovery:
  git status --short -- src/superclaude/skills/sc-sample-protocol/refs/work.md
  git diff -- src/superclaude/skills/sc-sample-protocol/refs/work.md
  git diff 70249fc05388ca44041a562c35e37125cf8aa780 -- src/superclaude/skills/sc-sample-protocol/refs/work.md
task 3 start tree in the ledger: 70249fc05388ca44041a562c35e37125cf8aa780

=== D. a commit made on the branch during the interruption (head_moved recovery lines)
$ creator.sh build-check --run <run>
  build-check: refused E-SKC-OWNERSHIP head_moved HEAD
  [exit 1]
$ cat <run>/conflict.md
  Skill creator ownership conflict
  wave: 5
  paths:
  - HEAD	head_moved	baseline 434b88e6788052f6d61ebfd593e9aace5490652f, now 8f148b202909722523de92a23bddbd267ef28cef
  recovery:
  git log --oneline 434b88e6788052f6d61ebfd593e9aace5490652f..HEAD
  git diff --stat 434b88e6788052f6d61ebfd593e9aace5490652f HEAD

=== E. a new file under a folder entry that no task names (stretch label)
$ creator.sh build-check --run <run>
  build-check: refused E-SKC-OWNERSHIP unexplained src/superclaude/skills/sc-sample-protocol/refs/mine.md
  [exit 1]

=== F. the same edits seen by the second attempt only: attempt 1 stops after task 1, attempt 2 is cut off in task 3, no edit
$ wave 6 (stage-plan) after the third attempt: stage-plan ... ok, wave 6 completed
exit 0
```

### Before (the six fixes taken out)

```text

=== A1. a planned ROOT-LEVEL file (CHANGELOG.md) changed between planning and the first build
$ creator.sh build-check --run <run>
  build-check: ok checked=6
  [exit 0]
$ cat <run>/conflict.md   (no file)
before-build.txt written:  False | implement stand-in called: None

=== A2. the same file changed while the run was interrupted after a stopped build (resume)
$ creator.sh build-check --run <run>
  build-check: ok checked=6
  [exit 0]
$ cat <run>/conflict.md   (no file)

=== B1. the run's plan edited after a stopped build, package not staged
$ creator.sh build-check --run <run>
  build-check: ok checked=5
  [exit 0]
$ cat <run>/conflict.md   (no file)

=== B2. the run's plan edited after a stopped build, package staged (as attended implement leaves it)
$ creator.sh stage-guard --run <run> --at start   (wave 0 of the rerun, before build-check)
  stage-guard: refused E-SKC-PARTIAL-STAGE .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md (during the run)  [exit 1]

=== B3. the run's source copy edited after a stopped build, package not staged
$ creator.sh build-check --run <run>
  build-check: ok checked=5
  [exit 0]

=== B4. the run's plan edited after the build finished (archived, after-build.txt written), before publication
$ creator.sh stage-plan --run <run> --plan-id <id> --key <key>
  stage-plan: ok stage=8 left_out=0  [exit 0]
$ cat <run>/conflict.md   (no file)

=== C. a completed task's file edited after the stand-in was cut off in task 3 (F1.2)
$ creator.sh build-check --run <run>
  build-check: refused E-SKC-OWNERSHIP unexplained src/superclaude/skills/sc-sample-protocol/refs/work.md
  [exit 1]
$ cat <run>/conflict.md
  Skill creator ownership conflict
  wave: 5
  paths:
  - src/superclaude/skills/sc-sample-protocol/refs/work.md	unexplained	attempt 1 has no end record and no matching FINAL digest covers it
  recovery:
  git status --short -- src/superclaude/skills/sc-sample-protocol/refs/work.md
  git diff -- src/superclaude/skills/sc-sample-protocol/refs/work.md
task 3 start tree in the ledger: 07a337db798751a14f078488e19a667584911a01

=== D. a commit made on the branch during the interruption (head_moved recovery lines)
$ creator.sh build-check --run <run>
  build-check: refused E-SKC-OWNERSHIP head_moved HEAD
  [exit 1]
$ cat <run>/conflict.md
  Skill creator ownership conflict
  wave: 5
  paths:
  - HEAD	head_moved	baseline 4548376096f91f8681b28975d250b5ef92a8de8e, now 47128c76e77578263e30900f8a95080d35b2ea92
  recovery:
  git status --short -- HEAD
  git diff -- HEAD

=== E. a new file under a folder entry that no task names (stretch label)
$ creator.sh build-check --run <run>
  build-check: refused E-SKC-OWNERSHIP between_attempts src/superclaude/skills/sc-sample-protocol/refs/mine.md
  [exit 1]

=== F. the same edits seen by the second attempt only: attempt 1 stops after task 1, attempt 2 is cut off in task 3, no edit
$ wave 6 (stage-plan) after the third attempt: stage-plan: refused E-SKC-OWNERSHIP completed_task_changed src/superclaude/skills/sc-sample-protocol/SKILL.md src/superclaude/skills/sc-sample-protocol/refs/work.md
exit 0
```

## 3. Regression coverage: the tests fail when a fix is taken out

One copy of `creator.sh` per fix (`SKC_CREATOR_SCRIPT=/tmp/impl/before/<fix>.sh`, made by `/tmp/impl/mk_before.py`),
run through `/tmp/impl/run_mut.sh`. Every listed test passes with the checkout script.

```text
################ f13: creator.sh without the fix (f13.sh); tests: told_apart or root_level_planned
FAILED tests/skills/test_skill_creator_script.py::test_person_edit_before_the_build_is_told_apart[direct]
FAILED tests/skills/test_skill_creator_script.py::test_person_edit_before_the_build_is_told_apart[interrupted]
FAILED tests/skills/test_skill_creator_script.py::test_person_edit_before_the_build_is_told_apart[transfer]
FAILED tests/skills/test_skill_creator_script.py::test_root_level_planned_file_edited_during_the_interruption_stops
================ 4 failed, 138 deselected, 1 warning in 28.48s =================

################ f11: creator.sh without the fix (f11.sh); tests: package_file_edited
FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_an_interrupted_build_stops[plan-stop-False]
FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_an_interrupted_build_stops[plan-cutoff-False]
FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_an_interrupted_build_stops[source-stop-False]
FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_an_interrupted_build_stops[source-cutoff-False]
FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_the_build_stops_before_publication[plan]
FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_the_build_stops_before_publication[source]
=========== 6 failed, 4 passed, 132 deselected, 1 warning in 44.83s ============

################ f12: creator.sh without the fix (f12.sh); tests: completed_tasks_file or approved_file_during or running_attempt or unproven
FAILED tests/skills/test_skill_creator_script.py::test_cutoff_with_unproven_task_changes
FAILED tests/skills/test_skill_creator_script.py::test_person_edit_to_an_approved_file_during_the_interruption_stops[cutoff]
FAILED tests/skills/test_skill_creator_script.py::test_person_edit_to_a_completed_tasks_file_stops
=========== 3 failed, 2 passed, 137 deselected, 1 warning in 14.68s ============

################ trees: creator.sh without the fix (trees.sh); tests: second_interruption
FAILED tests/skills/test_skill_creator_script.py::test_second_interruption_is_checked_against_the_latest_attempt
================ 1 failed, 141 deselected, 1 warning in 10.69s =================

################ between: creator.sh without the fix (between.sh); tests: no_task_names
FAILED tests/skills/test_skill_creator_script.py::test_person_edit_to_a_path_no_task_names_stops
================= 1 failed, 141 deselected, 1 warning in 5.43s =================

################ head: creator.sh without the fix (head.sh); tests: commit_made
FAILED tests/skills/test_skill_creator_script.py::test_commit_made_during_the_run_stops
================= 1 failed, 141 deselected, 1 warning in 4.62s =================
```

Fix names: `f13` planned targets with no slash; `f11` package guard (`pkg_guard`); `f12` completed task's file and the start-tree evidence of a cut-off attempt;
`trees` start trees bounded by the attempt; `between` the `unexplained` label of a path only a folder covers; `head` recovery lines of `head_moved`.

## 4. Disclosed edits of creator.sh (all in `src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh`)

1. `planned_targets`: a backticked name with a dot in its last part counts as a planned target even without a slash (note F1.3).
2. New `pkg_guard`, called by `build-check` and `stage-plan`: the plan `<id>.md` and `source.md` of this run's package must hold the content `before-build.txt` records
   (stretch `between_attempts`, `after_build`, or `unexplained` for a cut-off attempt) (note F1.1; design text: check the run's package between attempts and after the build).
3. `walk_attempt`, last stretch of a cut-off attempt: a path another task completed is `completed_task_changed` and the evidence is the last start tree read (`tree <id>`, so `conflict.md` holds the `git diff <tree> -- <path>` line); a path the running task or nobody names stays `unexplained`;
   an unreadable start tree stays `unexplained` (note F1.2).
4. `attempt_trees`: start records are taken only up to the attempt's end record (or the next attempt's start record).
5. New `files_exact` and `between_stretch`: a change between attempts to a path only a folder entry covers is `unexplained`, else `between_attempts`.
6. `conflict_stop`: the `HEAD` row of `head_moved` is no file; its recovery lines are `git log --oneline <base>..HEAD` and `git diff --stat <base> HEAD` (note F1.4).

## 5. Re-runs after the edits

* `bash -n creator.sh`: exit 0. Protected-name search (`grep -nwE 'master|main|integration|staging'`): only the two role-key reads and the header comment. Typed-name test: `uv run pytest tests/identity/test_no_typed_names.py`: passes.
* Smokes (`/tmp/impl/t4-smoke.sh`, `/tmp/t5/smoke.sh`, `/tmp/impl/t6-smoke.sh`, `/tmp/impl/t7-smoke.sh`, `/tmp/impl/t7-rerun.sh`) run again: after normalising temp folders, run keys, times and commit ids the output is the same as the stored `t4`, `t6`, `t7` logs in this folder,
  with exactly these differences: t4 none; t7 none beyond the one line the stored log's own re-run section already documents (a log found only in a default folder); t6 case "cut-off attempt, path no task names": the evidence is now `tree <id>` and one more recovery line `git diff <id> -- src/foo.py`; t5 two lines (waves 6 and 0 are answered by the Task 7 verbs now, not by Task 5's "not available"; a difference that came with Task 7, not with this task).
