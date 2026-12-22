# Round 2 advocate for Variant 2 (rebuttal, final positions)

"plan" = `.dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md`; "source" = `source.md` beside it; "gate" = `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`. Every line cited was opened this round unless marked. I accept the opponent's moves on D1, D2, D3 and D5.

## E1. `--limit 300`, one call, no paging is not a complete fix as worded

`gh pr list --help` (run, no network): `-L, --limit int  Maximum number of items to fetch (default 30)`. No cap and no page flag are stated, so a limit above 100 is not forbidden by the help. How gh fetches above 100 is UNVERIFIED here.
Other places that expect pages (grep of plan and source for `page`, `--limit`, `100`):
- source:119 (`--limit 100`) and source:121 ("At most 3 pages of 100 and a per-call deadline"); the plan copies both (plan:181, :195).
- plan:94 and source:183 name a test "a partial-page-never-row_gone case"; rename it "partial read".
- source:187 lists "paging (reordered, missing pages)" as a test row; plan:198 repeats it.
A hole in the exact-300 rule: if gh silently stopped at 100, 100 rows would not equal 300 and would read as complete, giving a false `pr_gone`. So the fix needs a recorded check (one read-only call by the coordinator) that gh returns more than 100 rows for `--limit 300`.
Final: complete only when the fix edits source:119-121, :183, :187 and plan:94, :181, :195, :198, adds the exact-limit "unscanned" rule, and marks the above-100 behaviour unverified until that check runs. C-002 stays Blocking (Decision).

## E2. C-009 / Q8: a defect of the review's matrix, not of the plan

I concede. My Q8 lists spans "that tasks deliver" (source:105, :140, :157, :165-171, :181-196, :219-225), so by its own words no plan task is missing. The object is `.dev/reflect/pre-designSpec-20261221200802/artifacts/coverage-matrix.json` (`coverage_pct_union` 0.6875), the review's own file.
- As a plan finding: none (Note at most, no plan change, not counted in the verdict).
- As a report coverage note: Medium. The 0.6875 is measured over an incomplete row set, and two REQ rows cite :141-142 where the criteria are at :281-282. Fix: re-run the extraction over sections 3.3, 4, 5, 6 and 8 and correct those two citations.
Position: report coverage notes, not the merged plan verdict.

## E3. Q9: I agree with the opponent's split

- Q-D1 runbook row, Medium: source:239 ends "Record this in the runbook"; plan:22 states the default, but Task 15 (plan:260-268) has no Q-D1 row and Task 14 none.
- I5 second half, Medium: source:223 "never reset to turn health green"; only plan:142 ("`watch.json`, which stays absent") is near it, and no test row exists.
- Start-up sentence, Note: source:134 says `asks` is NOT excluded; Task 13 (plan:233) reads `superclaude engine status` once with no module filter, so `asks` is included. Wording gap only.
- Read-only D-1 run, Note: source:166 says "any agent, read-only, no go"; plan:17 hands L0-L6 to the coordinator and Task 15 defaults the row to "not run". A recorded scope choice.
Round 1 correction kept: the Q-D1 default is at source:239, not :217.

## E4. Which tasks need a Start state bullet

Gate:32 (clause a): "adds or changes a CLI command or flag, an automation or its prompt, a hook, or a rule an agent reads at session start". The bullet exists only at plan:173 (Task 9) and plan:241 (Task 13).
- Tasks 3, 4, 5, 6, 7, 11: logic inside the existing tick. No command or flag, no change to how the automation is launched or its prompt, no hook, no session-start rule; Task 7 sends through the existing template (plan:142). Not needed; adding opt-outs there would add false statements.
- Tasks 10 and 14: an allowlist and docs only. Not needed.
- Task 2: needed (plan:50, hand tick in an Orca terminal against cron; it changes the environment the tick gives its worker). Blocking (Missing).
- Task 8: needed (changes `status_command` output; Task 9 in the same function has the bullet). Blocking (Missing).
- Task 12, new: its blocked branch edits `engine/cli.py` to show a `blocked` line in `engine status` (plan:202-216). Same kind of change as Task 8 on one branch only. Medium; add a bullet. The gate does not read branches, so the merge may list it beside Task 8.
So 2 and 8 are the firm pair; the opponent's side note does not extend to Tasks 3-7 and 11.

## E5. Withdrawn, regraded, final grades

- Withdrawn: the `test_changes.py:650` pin in Q1 (the pin at :651 asserts four names; a fifth constant fails nothing); Q5's Task 10 "passes before" sub-point.
- Regraded: Q2 to Medium (mechanism narrowed to a hold written in the same tick as a wake, or while a send slot retries; from my Round 1 reading of `changes.py:246-247` and `pending.py:349-358`, not reopened now). Q8 leaves the plan verdict. Q9 split. Q4 gains Task 12.

| Id | Final grade |
|---|---|
| Q1 / A1 (grace hold breaks old tests) | Blocking (Decision) |
| Q2 (hold record placement) | Medium |
| Q3 (origin read not allowed in the sweep) | Blocking (Decision) |
| Q4 (Start state bullets) | Blocking (Missing): Tasks 2, 8; Medium: Task 12 |
| Q5 (fail-before records, Tasks 2-12, 15) | Medium |
| Q6 (sweep-local runner, check not named) | Medium |
| Q7 (discover uses the unfiltered runner; read, not run) | Medium |
| Q8 (coverage matrix) | no plan finding; report coverage note, Medium |
| Q9 | Q-D1 row Medium; I5 Medium; start-up sentence Note; D-1 run Note |
| Q10 (one pull request) | Medium |
| Q11, Q12 | Note, Note |
| A2 (gh paging) | Blocking (Decision) |

