Issue 1671, part 10, change 3, second piece: under `.dev/eval-workspaces/exp-find-then-disprove/` only, test-first, build the pilot command and the forecast it prints, which the scored run also prints before its first call. Tested with a made-up process, proxy and clock and no paid call.

## Sources

- Rules: FR-27, FR-28, FR-38, NFR-06, decision 6 (the token limit) and the accepted conditions of deliverables 10 and 11 of @.dev/eval-workspaces/exp-find-then-disprove/SPEC.md (wins over DESIGN.md); section 6 "Pilot" of @.dev/eval-workspaces/exp-find-then-disprove/DESIGN.md.
- The first piece of change 3, merged by pull request 2049: `ftd/run.py`, `run_study.py`, and its known limits in @.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md. Its plan decision P1 names this second piece.
- What exists: `ftd/run.py`, `ftd/calls.py`, `ftd/rows.py`, `ftd/casecheck.py`, `ftd/formats.py` (case `use` values `pilot` and `spare-pilot`), `ftd/catch.py`, `ftd/passrule.py`, `ftd/freeze.py`, `ftd/protect.py`.

## Must be handled

- The pilot runs before any freeze (part 11), writes under its own study name, never the scored study's, and its rows are unscored and kept apart.
- The 8 planned calls, and the spare case when no disprove call happened (at most 3 more); the repeated identical prompt that must give two different reply identifiers, or the pilot stops.
- The report: the token ratio, the share of replies that parsed (at the first try), the share of findings that were protected, the fixed cost of a call, and a forecast of the tokens and time of the scored run.
- A stopped pilot run again makes only the missing calls (FR-27); the guards of the first piece that apply (lost calls, a program that does not start, one model and effort per study) hold here too.
- What the scored run prints as its forecast and where it reads it from.

## State on 2026-12-27

- No pilot case exists yet (part 06 waits for the second reader) and no model has been chosen for the study. So no paid pilot can be started from this piece. The model stays a required setting with no default.

## Scope of this plan

- Only this piece. Fewer than 1,500 counted changed lines without `.dev/tasks`; estimate first. If it does not fit, split it and plan only the first.
- Not in: the size report and the label sheet (change 4), the analysis plan, the pass-rule file, the arms file, markers, the real freeze (part 11), real cases, any real model call, any network call, any change under `src/`.
- Existing modules change only where the plan names the reason.
- Name every point the documents leave open as a plan decision for the coordinator.
- A part is named "issue 1671, part 10". No task creates a GitHub issue. The pull request text says "Refs IronbellyOrg/IronClaude#1671 (part 10)" and uses no closing word. No follow-up issues: known limits stay as notes in the pull request text.
- Checks: the experiment folder's tests, `make lint`, `make verify-sync`, ruff on the folder. `make test` is not run locally: the coordinator said the hosted checks are the full gate (msg_ecaebc9d578e).
- No GLM 5.4; no large model in two seats. Nothing under `.claude/` and nothing under `.dev/issues/` is ever staged. The plan makes no commit, push or pull request.

## Revision 1

- Replaces package: TASK-WF-part10C3Pilot-20261227-215936 (archived under .dev/tasks/archive/TASK-WF-part10C3Pilot-20261227-215936/)
- Review report: .dev/reflect/coordinator-part10C3Pilot-20261227220300/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part10C3Pilot-20261227-220237 (archived under .dev/tasks/archive/TASK-WF-part10C3Pilot-20261227-220237/)
- Review report: .dev/reflect/rereview-part10C3Pilot-20261227220600/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-part10C3Pilot-20261227-220637 (archived under .dev/tasks/archive/TASK-WF-part10C3Pilot-20261227-220637/)
- Review report: .dev/reflect/coordinator-change-part10C3Pilot-20261227221300/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
