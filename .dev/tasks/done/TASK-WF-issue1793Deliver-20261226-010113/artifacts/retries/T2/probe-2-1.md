ebef222d4cea271114f2f690e0b078108b3605ed

# Family probe for review r2-1 of T2

Written after the run of brief 3, not before it (the protocol asks for it before; nothing was edited in place, the review run was done again and the record was filled in anew after the revert). The before-output is the same search over the attempt 2 copy that the revert moved to `.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/retries/T2/artifacts-2/t2-before-run.md`; the after-output is over the new record `.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md`.

## family unlisted-departure (F2.1)

- Defect form: a sentence says the list of departures holds each place where the run left the project texts, while a place is missing from the list.
- Search: `grep -n -E "the list says so|says so" <record>`
- before: lines 37
- Coupled sites: the step table `.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-step-table.md` (new in attempt 3), whose LATE and DEPARTURE cells the list repeats.
- after: lines  (empty means no hit); the sentence that replaces it is at line 106
