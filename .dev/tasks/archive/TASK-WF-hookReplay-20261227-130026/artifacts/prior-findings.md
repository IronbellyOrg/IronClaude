review: 1 of 4

Pre-execution review of TASK-WF-hookReplay-20261227-125733 by one reflect-reviewer (Sonnet). Verdict: FAIL.
finding_counts: blocking 3, label_high 0, medium 3, note 4

## Findings

F1 Blocking (Decision): removing `skills get` gives four flags, not one, because every guard refusal names its level (launch-level-guard.sh:134-138) and the plan groups by message after removing only command text and paths. The plan also never says each replayed command runs at all four levels. Affects Task 2 grouping and Task 3's control. Fix: run every command of the guard and job-identity hooks at all four levels, each with a fresh temporary home; compare old and new at the same level; strip the level wording from the message before grouping; list the affected levels in the flag's evidence.

F2 Blocking (Decision): a launch record written as `_bind` writes it has default permissions, and launch-job-identity.sh:209-212,246,261,276 rejects any group or other access and exits 2, so `ls` reads refused and every job-hook case is left out. The job hook also starts Python through `uv` (:723), and the plan does not list the programs of the box. No planned test runs the controls against the five real hooks. Affects Task 1 and Task 2. Fix: copy the record layout with every folder from the home down to `sessions` at 0700 and record files at 0600 (tests/hooks/test_launch_job_identity.py:34-50); list the box programs `bash cat sed tr mkdir mv ln rm jq awk uv python3`; add a test that runs the controls against all five current hooks at every level.

F3 Blocking (Decision): block-detached-background.sh:118-120 exits 0 unless `tool_input.run_in_background` is true, which the plan's payload lacks, so its must-refuse control always fails and any command list reads allowed. Affects Task 1 and Task 2. Fix: for this hook send `run_in_background: true` with every command and use `sleep 5 &` as the must-refuse command.

F4 Medium: `replay(case, commands, box)` cannot be pointed at a temporary repository; `git_show` binds `common.REPO` at definition time (common.py:109). Fix: a `repo=common.REPO` argument.

F5 Medium: the nothing-changes test runs only `ls`. Fix: also one refused command per hook, and set `TMPDIR` inside the box.

F7 Medium: a plain text match marks short commands such as `ls` as declared. Fix: match whole quoted command strings.

F6 Note: say that `git`, `curl`, `gh` and `orca` are kept out of the box's program folder.
F8 Note: say the running line total is reported.
F9 Note: the rule file leaves out values of the requirements' section 7 that later parts add.
F10 Note: tests/test_proof.py:34 only checks that `weaker_tests` is not loaded.
