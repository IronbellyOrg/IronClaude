review: 4 of 3

Reviewer: reflect-reviewer agent (sonnet class, fresh context, read-only). An extra review authorised by the coordinator beyond the usual cap of 3 (the prompt's numbering gives "4 of 3"). Candidate: .dev/tasks/to-do/TASK-WF-runuseSource-20261202-020043/TASK-WF-runuseSource-20261202-020043.md (sha256 be5bceecd40221eadaabc82d165816e0812f1023c6cf8e7a5cdd8f650bcb5522). Baseline: .dev/tasks/archive/TASK-WF-runuseSource-20261202-002517/TASK-WF-runuseSource-20261202-002517.md (sha256 f9a0023162341a2b90f2f37a19cdb917c66865e9a68571c8539edb95f5ca61e7). Transcribed verbatim from the reviewer's message by the coordinator (the message arrived complete, not truncated).

## Evidence
Plan lines are from the candidate file the reviewer Read.
BEFORE (baseline): `...put a live Run id on a line without `must not appear`; move the first `run-create` command line of `## Steps` above the `## Guard` section (F1).`
AFTER (candidate, plan:82): `...put a live Run id on a line without `must not appear`; swap the `## Guard` and `## Steps` sections so that `## Steps` comes first (F2).`
The coordinator's diff shows this as the only change besides the slug. The reviewer did not re-run the diff.

## Prior blockers
- F2: resolved. In a document written as Task 1 says (plan:34, plan:35, plan:41), the swap is possible. It puts both guard commands after every `## Steps` line. Condition (c) at plan:60 requires both commands before the first `run-create`/`run-use` line of `## Steps`, so the checker raises `AssertionError`.
- The swap isolates (c).
  - Condition (a) at plan:60 requires the commands inside `## Guard`, and they are still there.
  - Condition (b), the live ids on `must not appear` lines, is unchanged by the swap.
  - All seven headings are present, the `env -i` and reset rules are unchanged, and the required strings are unchanged.
- M-B1: no regression. The mutations "remove a guard command from `## Guard`" and "live id without `must not appear`" still map to (a) and (b) at plan:60.
- F1: no regression. The prose exclusion in plan:60 is untouched, and the swap needs no prose-only reading.

## Mutation walk
- Remove one heading (seven cases): fails the seven-heading rule, plan:60. Removing `## Guard` also fails (a).
- Remove `env -i` from a mutating line: fails the `env -i` line rule.
- Add `orca orchestration reset --all` without `never`: fails the reset rule.
- Remove one live Run id from the procedure: fails (b), since each id needs its own `must not appear` line.
- Result `PASS` with empty or equal runtime ids: fails `_check_result`, plan:71.
- Result with verdict `MAYBE`: fails the verdict-value rule, plan:71.
- Live Run id added to the result file: fails the "none of the four ids" rule, plan:71.
- Delete the `a disposable test showed` clause from the contract copy: fails `_check_contract_link`, plan:71.
- Remove a guard command from `## Guard`: fails (a).
- Live id on a line without `must not appear`: fails (b).
- Swap `## Guard` and `## Steps`: fails (c) only.

## New findings
| id | location | grade | claim |
|---|---|---|---|
| F3 | plan:60, plan:35 | Medium | Plan:60 says "both guard commands in document order before the first [run-create/run-use] line of `## Steps`". It never says the commands must be counted only inside `## Guard`. Step 0 (plan:35) proves isolation and could legitimately repeat `orca status --json` or `run-list --json`. On one reading, such a repeat in Step 0 would satisfy (c) after the swap, so the swap case would raise nothing. This is a missing requirement, not a contradiction, and no acceptance criterion forces it. |

## Checked
- All Task 3 conditions at plan:60 against a Task 1 document.
- All Task 4 conditions at plan:71.
- Each Task 5 mutation at plan:82.
- The acceptance criteria at plan:85 to plan:87.
- Contradictions between Tasks 1, 3, 4 and 5: none found.
- The reviewer did not re-read `source.md`.

## Verdict
PASS (0 Blocking open or new; F3 is Medium and is recorded only).

## Findings block
```findings-v1
{"id":"F3","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"both guard commands in document order before the first line of the `## Steps` section that contains `run-create` or `run-use`","refs":["plan:60","plan:35"],"claim":"The plan does not say (c) counts only the guard commands inside `## Guard`, so a repeat of a guard command in Step 0 could make the swap case raise nothing under one reading."}
{"prior":"F2","status":"resolved"}
```

Counts of this card: blocking 0, label_high 0 (severity MAJOR, not CRITICAL), medium 1 (F3), note 0.
Coordinator's note: the card's own "Checked" section says it did not re-read source.md. Scope was changed lines plus prior blockers, plus a walk of the Task 3, 4 and 5 checks.
