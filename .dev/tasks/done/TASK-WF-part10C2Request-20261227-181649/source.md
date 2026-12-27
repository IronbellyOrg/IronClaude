Issue 1671, part 10, change 2 of 4: under `.dev/eval-workspaces/exp-find-then-disprove/` only, test-first, turn a saved case and its recorded model calls into the repeat rows of both review methods, tested with a made-up process and proxy and no paid call.

## Sources

- The part: @.dev/issues/1671/sub-issues/10-runner.md (deliverables 2 to 5 and 10, as far as they concern one repeat row).
- Rules: FR-14, FR-20, FR-24 to FR-28, FR-34 to FR-36, FR-38, FR-39 and NFR-06 of @.dev/eval-workspaces/exp-find-then-disprove/SPEC.md (wins over DESIGN.md); layout @.dev/eval-workspaces/exp-find-then-disprove/DESIGN.md.
- The split of part 10, from the plan of change 1 (`.dev/tasks/done/TASK-WF-part10Request-20261227-163514/`), P1: change 2 is "the rows of both arms from a case and its calls, including what a row does with two findings of one id and saving each finding's claim and fix text under `private/`: about 800". Change 3 is the pilot and scored-run commands (resume, order, forecast, freeze checks, check records, end-to-end PASS and FAIL). Change 4 is the label sheet, the size report and the list of generated files over 1,000 lines.
- Call layer of change 1: `ftd/calls.py` (`run_step`, `call_deps`, `REASONS`), and its known limits in @.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md.

## Fixed by earlier parts

- Record formats are `ftd/formats.py`. The approved plan of part 04, D4: "the scorer sums every entry of a row's `calls`. Tokens of outside-fault attempts are in `invalid_attempt_tokens` and are not added (the runner of part 10 keeps to this)." SPEC.md section 5.1 says the same. The request of change 1 said instead that every failed attempt is listed among the calls; D4 and SPEC.md win, and the plan names which attempts a row lists.
- Part 02 and 03 logic is used, not rebuilt: prompts, reply readers, protection check, disprove step, grading. "Cites an added line" uses the same a/ and b/ path lookup as the diff reader.
- Two finding lines with the same id are both kept in the reply; this change decides what a repeat row does with them.
- The caller of `run_step` passes as `seen` only the reply identifiers of calls made before the step; this change keeps that set correct across the steps of a study.
- A program that does not start stays permanent for that step under that study name (a second run does not launch it again). Say what the row records; what a run does about it belongs to change 3.
- The model is a named setting with no default written into code, a plan or a frozen file. No model name in code or tests. No GLM 5.4 anywhere; no large model in two seats.

## Scope of this plan

- Only change 2. Fewer than 1,500 counted changed lines without `.dev/tasks`; estimate first, and if it does not fit, split and plan only the first piece.
- Not in: commands, resume or order of a run, freeze checks, the label sheet, the size report, any paid or real model call, any network call, real cases, any change under `src/`.
- Existing modules under `ftd/` change only where the plan names the reason.
- Name every point the documents leave open as a plan decision for the coordinator.
- A part is named "issue 1671, part 10". No task creates a GitHub issue. The pull request text says "Refs IronbellyOrg/IronClaude#1671 (part 10)" and uses no closing word. No follow-up issues: known limits stay as notes in the pull request text.
- Checks: the experiment folder's tests, `make lint`, `make verify-sync`, ruff on the folder. `make test` is not run locally: the coordinator said the hosted checks are the full gate (msg_ecaebc9d578e).
- Nothing under `.claude/` and nothing under `.dev/issues/` is ever staged. The plan makes no commit, push or pull request.

## Revision 1

- Replaces package: TASK-WF-part10C2Request-20261227-174412 (archived under .dev/tasks/archive/TASK-WF-part10C2Request-20261227-174412/)
- Review report: .dev/reflect/coordinator-part10C2Request-20261227174700/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part10C2Request-20261227-174810 (archived under .dev/tasks/archive/TASK-WF-part10C2Request-20261227-174810/)
- Review report: .dev/reflect/coordinator-part10C2Request-20261227174700/rereview-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-part10C2Request-20261227-174955 (archived under .dev/tasks/archive/TASK-WF-part10C2Request-20261227-174955/)
- Review report: .dev/reflect/coordinator-part10C2Request-20261227175900/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-part10C2Request-20261227-175935 (archived under .dev/tasks/archive/TASK-WF-part10C2Request-20261227-175935/)
- Review report: .dev/reflect/coordinator-part10C2Request-20261227175900/rereview-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-part10C2Request-20261227-180206 (archived under .dev/tasks/archive/TASK-WF-part10C2Request-20261227-180206/)
- Review report: .dev/reflect/coordinator-part10C2Request-20261227181700/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
