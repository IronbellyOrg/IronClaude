# Tier 1 reflection card (UC-1, pre-execution)

- Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-025614/source.md`
- Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-025614/TASK-WF-issueSummary-20261225-025614.md` (cited as `plan:<line>`)
- Coverage matrix: `.dev/reflect/pre-issueSummary-20261225025843/artifacts/coverage-matrix.md`
- parsed_count 3, inferred_count 4, coverage_pct 1.00 (parsed), coverage_pct_union 0.71, coverage_degraded: parsed-sparse (4 inferred rows against 3 parsed)
- S_scope 6 tasks, S_domains 3 (code, tests, docs), S_dev_density 2 of 7 = 0.29

## Coverage and acceptance findings

- T1-F1, Blocking (Decision). The `Covers:` lines at plan:76, plan:108 and plan:133 claim the requirement at source.md:43 (a new workspace gets an up-to-date branch) and the "each existing workspace" half of source.md:42, but no task makes anything call the command when a workspace is created or on a schedule; plan:19 forbids the only script that could. After all six tasks a command exists and nothing runs it. The claim decides whether the pull request may say the issue is delivered, so it must be narrowed to what is delivered (a command and a report on demand) and the missing caller named as separate work in the other repository.
- T1-F2, Blocking (Decision). The plan gates the fast-forward update (Task 5, plan:102-104) on the owner's answer to question B. The coordinator's direction of 2026-12-25 (`.dev/issues/1368/coordinator-direction-20261225.md` lines 5-8) says to plan and build the update command with tests now, not switched on and with no merge commit, while both questions wait for the owner. Task 5's gate and its "if no / if yes" branch (plan:106) no longer match the instruction the plan is executed under; the merge-commit part (Task 6, plan:127) stays gated.
- T1-F3, Blocking (Decision, unpassable check). plan:113 asks for a test that greps `branch.py` for the git verbs "reset, rebase, stash, checkout, push" and finds none, while plan:38 and plan:56 require the state name `not-a-checkout` in the same file. The check fails by construction.
- T1-F4, Medium. "Dirty" is narrower than the spec: source.md:21 says keep "uncommitted files"; plan:56 uses `--untracked-files=no`. An untracked file that the incoming commits would overwrite reads as clean; git refuses that fast-forward itself, so nothing is lost, but the plan does not say what the command reports when `git merge --ff-only` fails.
- T1-F5, Medium. plan:96 selects no test (`-k "cli_groups or cli_group"` matches nothing under `tests/`); pytest then exits 5. The plan allows "say so in the task report", so the check proves nothing.
- T1-F6, Medium. plan:27 lists two test files as the only ones to run while building; plan:82 runs five.
- T1-F7, Medium. With `--no-fetch` and no `origin/<target>` reference, none of the six states at plan:38 applies; the result is unstated.

## Structural findings

- T1-F8, Medium. The plan's reading of a "no" to question B (a refusal switch, plan:106) differs from the spec's ("those jobs need their own installed copy first", source.md:12).
- T1-F9, Note. source.md:7 routes the issue to a brainstorm; the plan is an implementation plan and does not say why it departs.
- T1-F10, Note. plan:65, plan:95, plan:111 and plan:136 are reading judgements with no named check.

## Risk surface

- The update would change code that two scheduled jobs execute (source.md:13, source.md:34); the plan keeps all checkout-changing code behind stop points, and every test on temporary repositories (plan:20).
- A rebase or reset is excluded by plan:21; the only automated check of that rule is the broken one in T1-F3.

## Recommendation

Do not execute this plan as written. Regenerate it once: narrow the `Covers:` claims (T1-F1), ungate the forward-only update as the coordinator directed and keep only the merge-commit behaviour and the default target behind the owner's answers (T1-F2), replace the grep check with one that matches git argument lists (T1-F3), and repair T1-F4 to T1-F8 in the same pass.
