Issue 1671, part 10, change 3 of 4: under `.dev/eval-workspaces/exp-find-then-disprove/` only, test-first, build the commands that run the pilot and the scored run over saved cases with the existing call layer and row builders, tested with a made-up process, proxy and clock and no paid call.

## Sources

- The part: @.dev/issues/1671/sub-issues/10-runner.md (deliverables 1, 4, 6 and 7, and deliverables 3 and 10 as far as they concern a run).
- Rules: FR-20, FR-23 to FR-28, FR-34, FR-35, FR-38, FR-39 and the check record and repeat row formats of section 4 of @.dev/eval-workspaces/exp-find-then-disprove/SPEC.md (wins over DESIGN.md); run sequences @.dev/eval-workspaces/exp-find-then-disprove/DESIGN.md.
- The split of part 10 (plan of change 1, P1): change 3 is the pilot and scored-run commands: resume, order, forecast, freeze checks, check records, end-to-end PASS and FAIL. Change 4 is the label sheet, the size report and the list of generated files over 1,000 lines.
- What exists: `ftd/calls.py` (`run_step`, `call_deps`), `ftd/rows.py` (`review_row`, `disprove_row`, `Case`, `Study`), `ftd/freeze.py` (`check_start`, `verify`), `ftd/casecheck.py`, `ftd/formats.py`, `score_study.py`, and the known limits in @.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md.

## Must be handled

- A model program that fails to start: today the attempt stays open in the runner supervisor's state and that step stays failed for good under that study name. A run must handle it: say what the run does when it happens, what a second run does, and how the study is not silently spoiled. SPEC.md lists it as an outside fault (FR-35).

## Fixed by earlier parts

- Part 02 and 03 logic and the rows of change 2 are used, not rebuilt.
- Each row function takes the reply identifiers already seen and returns those of its row; the run keeps that set correct across rows and across a stopped and restarted run (P10 of change 2).
- A disprove prompt that would hold an answer or a safety tag raises `DisproveError` and stops the run (P9).
- The run calls `check_start` before a scored run and `verify` before every scored call and after the last, and writes the `ftd-check/1` records. The proxy may load a newer model list from the user's cache; change 1 settles that for the calls (its P9).
- The model is a named setting with no default written into code, a plan or a frozen file. No model name in code or tests. No GLM 5.4 anywhere; no large model in two seats.

## Scope of this plan

- Only change 3. Fewer than 1,500 counted changed lines without `.dev/tasks`; estimate first. If it does not fit, split it into numbered pieces and plan only the first.
- Not in: the label sheet, the size report, the analysis plan, the pass-rule file, the arms file's real values, markers and the real freeze (part 11), real cases (parts 06 to 09), any paid or real model call, any network call, any change under `src/`.
- Existing modules change only where the plan names the reason.
- Name every point the documents leave open as a plan decision for the coordinator.
- A part is named "issue 1671, part 10". No task creates a GitHub issue. The pull request text says "Refs IronbellyOrg/IronClaude#1671 (part 10)" and uses no closing word. No follow-up issues: known limits stay as notes in the pull request text.
- Checks: the experiment folder's tests, `make lint`, `make verify-sync`, ruff on the folder. `make test` is not run locally: the coordinator said the hosted checks are the full gate (msg_ecaebc9d578e).
- Nothing under `.claude/` and nothing under `.dev/issues/` is ever staged. The plan makes no commit, push or pull request.

## Findings of the first plan review, to be fixed by the new plan

- A keyboard stop before the program writes a byte leaves an empty reply file; the next run calls the step `program_not_started`, so a run that stops on that word can never pass it again (`ftd/calls.py:179-182`).
- A failed start must not use up one of the three attempts of the step (`runner_supervisor.py:492-514`).
- A start refused for a reason other than a changed frozen file must not write a failed check record (`ftd/freeze.py:362-371`).
- A frozen file changed between two runs, and the record at the start of a run, must be criteria.
- Do not repeat: a prompt with a carriage return cannot be resumed; a settings or check file written before the study lock; an unnamed error for a failed check.

## Revision 1

- Replaces package: TASK-WF-part10C3Request-20261227-194051 (archived under .dev/tasks/archive/TASK-WF-part10C3Request-20261227-194051/)
- Review report: .dev/reflect/coordinator-part10C3Request-20261227194400/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part10C3Request-20261227-194333 (archived under .dev/tasks/archive/TASK-WF-part10C3Request-20261227-194333/)
- Review report: .dev/reflect/coordinator-part10C3Request-20261227195100/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-part10C3Request-20261227-195047 (archived under .dev/tasks/archive/TASK-WF-part10C3Request-20261227-195047/)
- Review report: .dev/reflect/coordinator-part10C3Request-20261227195500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
