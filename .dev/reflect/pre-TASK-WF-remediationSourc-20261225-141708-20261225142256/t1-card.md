# Tier 1 reflection card (UC-1, plan review before execution)

- mode: pre
- spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md (159 lines)
- tasklist: .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md (7 tasks, 4 phases)
- card author: the session that also wrote the plan (model class fable). This is the self-review the protocol distrusts; the reviewers below are the independent read.

## Coverage

- Parsed requirement ids (Pass 1): 10 (REQ-1853001 to REQ-1853010). All 10 are on a `Covers:` line of a task: coverage_pct 1.0000.
- Inferred requirement rows (Pass 2): 48, each with a quote and a line of the spec (artifacts/coverage-matrix.md). 38 match a task by word containment at 0.6 or more.
- Union: 48 of 58 matched, coverage_pct_union 0.8276, S_dev_density 0.1724.
- coverage_degraded: parsed-sparse (48 inferred rows against 10 parsed), so no Tier 1 stop is allowed.
- The 10 unmatched rows, read one by one:
  - INF-001 (spec line 17, the owner's hard limit): stated in the plan's Constraints, first bullet (plan line 19). Covered by a Constraint, not by a task.
  - INF-004 (spec line 24, do not use `LL_SI`): plan Constraints (plan line 25) and Task 4 acceptance (plan line 136). Covered.
  - INF-010 (spec line 33, refusal text stays): plan Constraints (plan line 24), Task 2 acceptance (plan line 94), Task 5 acceptance (plan line 157). Covered.
  - INF-014 (spec line 42, test names stay): plan Constraints (plan line 27), Task 3 body and acceptance (plan lines 105 and 112). Covered.
  - INF-019 (spec line 50, tests first, failing run saved): plan Constraints (plan line 21) and the fail-first logs of Tasks 1, 2 and 3 (plan lines 72, 95, 111). Covered.
  - INF-032 (spec line 75, the not-pinned rows): plan Constraints (plan line 28), Task 1 acceptance (plan line 71), Task 2 acceptance (plan line 96). Covered.
  - INF-037 (spec line 106, old against new comparison saved): Task 5 body and acceptance (plan lines 151 and 155). Covered; the matcher missed it because the plan uses other words.
  - INF-046 (spec line 119, names that stay unseen): plan Constraints (plan line 29) and Task 7 (plan lines 184 and 191). Covered.
  - INF-047 and INF-048 (spec lines 155 and 156, the hardening verdict lines): plan Constraints (plan lines 31 and 32). Covered.
- No requirement of the spec is dropped in substance.

## Findings

- T1-F1 (candidate Blocking, an acceptance line that cannot be met as written). Task 1 lists "the swapped rows of the lists named above" under "rows that must fail today" (plan line 50), and the lists include the timing list `test_a_command_with_very_many_orca_words_is_blocked_inside_the_time_limit` (plan line 44). Every command of that list starts with `git push origin x; ` (tests/hooks/test_launch_level_guard_worker.py:93-96), so it is refused today whatever program word follows. The acceptance line "every must-fail-today row fails with exit code 0 where 2 was expected" (plan line 72) cannot hold for those rows. The same applies to the extra timing row of plan line 68 if a reader files it under "must fail today". Repair: say that swapped rows already refused today for another reason pass before and after, and that the fail-first log shows a failure for every swapped row whose `orca` form is refused only because of the Orca call.
- T1-F2 (Medium, discovery left to the executor). Task 1 says to re-run "the rows of `tests/hooks/test_launch_level_guard.py` whose command starts a call of `orca` and whose expected result is a refusal" (plan line 44) without naming the lists. The spec asks for the `orca-ide` form of every call the existing lists refuse (spec line 54). The executor has to find the lists; two executors could pick different sets.
- T1-F3 (Note). Task 5 demands a compared count "above 300" (plan line 155); the spec gives no number (spec line 106). The number is the planner's; the load-bearing check is the zero on `refused-today-now-allowed`.
- T1-F4 (Note). Tasks 1 to 3 end with failing tests by design. A per-task reviewer that only sees one task could read that as a defect; the Constraints say it is expected (plan line 21).
- T1-F5 (Note). Task 3's fail-first command uses a `-k` filter by words (plan line 111); if a pin test has none of those words in its name the log will not show it. The pin tests are named `test_script_is_executable_with_version_line` and `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` (tests/hooks/test_launch_level_guard.py:263 and :4927), which the words `version` and `stamp` select.

## Risks checked

- A command that names the guard source file is allowed in this supervised session: `bash -n` and `diff` on `src/superclaude/hooks/scripts/launch-level-guard.sh` ran (exit 0) during this review, so Tasks 4 and 5 are executable here.
- The staging parity tests use a temporary hooks folder fixture (tests/identity/test_staging_parity.py:408-432), so the installed version 6 guard of this machine does not fail them after the source moves to 7.
- The version constant has two production dependents, both in the same file (src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1169-1170).
- [INFERRED] `make test` may show failures unrelated to this change; the plan records them against the base commit (plan line 199).

## Best-practice grade

4 of 5: tests first with saved failing runs, a mechanical no-refusal-lost comparison, byte equality of plugin copies, opt-out start-state bullets with file and line. One acceptance line is not passable as written (T1-F1).

## Self-reported confidence

0.80 (the calibrated value replaces this).
