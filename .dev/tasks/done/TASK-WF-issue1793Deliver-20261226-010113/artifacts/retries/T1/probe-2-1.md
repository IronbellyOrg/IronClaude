e210267b719b45a74bf27e7665af92068b1fe69f

# Family probe for review r2-1 of T1

Written after the run of brief 3, not before it (the protocol asks for it before; nothing was edited in place, the record was rebuilt from nothing after the revert). The before-output is the same search over the attempt 2 copy that the revert moved to `.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T1/artifacts-2/t1-frozen-behaviours.md`; the after-output is over the rebuilt record `.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t1-frozen-behaviours.md`.

## family overstated-coverage (F2.1)

- Defect form: a row says the named test checks more than it asserts.
- Search: `grep -n -F "with their fixed forms" <record>`
- before: lines 49
- Coupled sites: every cell of the column "What the tests check" (the whole column is gone in the rebuilt record; coverage is shown by quoted test lines only).
- after: lines  (empty means no hit)

## family false-cut-claim (F2.2)

- Defect form: a sentence says no cut of the plan touches lines that a cut does touch.
- Search: `grep -n -F "No cut of this plan touches" <record>`
- before: lines 41
- Coupled sites: none in other files.
- after: lines  (empty means no hit)

## family partial-row (F2.3)

- Defect form: a row whose named tests cover only part of its behaviour, with nothing said about the rest.
- Search: `grep -n -E "^\| (2|3|10) \|" <record>`
- before: lines 41,42,49
- Coupled sites: the sections "Row 2" and "Row 10" of the rebuilt record.
- after: lines 53,54,61
