ebef222d4cea271114f2f690e0b078108b3605ed

# Family probe for review r1-1 of T2

Scope of every search: `.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md` (the record, the one file of the diff) and `.dev/reviews/pr-1723-20261226015603/audit.log` (the run's log, which the record cites).

## family skipped-impact-step (F1.1)

- Defect form: the record or the log says the impact lookups were not run, reports `graph:absent` without a blocked or failed impact status, or says the run followed the project copies only while a step was left out.
- Search: `grep -n -E "lookups were not run|graph:absent|follows the two project copies" .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md .dev/reviews/pr-1723-20261226015603/audit.log`
- before: record line 37, record line 77, audit.log line 24, audit.log line 108.
- Coupled sites: the sentence of the record that tells Task 6 to repeat the departure (record line 75); the output folder gains `inputs/impact/` once the step is run.

## family baseline-read-prior-run (F1.2)

- Defect form: the record does not say that the lead read the output of an earlier review of the same pull request before its own passes.
- Search: `grep -n -E "earlier review|pr-1723-20261225130930" .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md .dev/reviews/pr-1723-20261226015603/audit.log`
- before: no hit (the statement is missing).
- Coupled sites: none; the departures list of the record is where the statement belongs.

## family merge-arithmetic (F1.3)

- Defect form: a count sentence whose numbers do not add up.
- Search: `grep -n -E "pairs were merged" .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t2-before-run.md .dev/reviews/pr-1723-20261226015603/audit.log`
- before: record line 68.
- Coupled sites: none; the counts by severity and the total of 21 were checked by the reviewer and are right.

## after the fix (same three searches)

- skipped-impact-step after: record line 77 only (the departure entry that says the step was run late); audit.log no hit.
- baseline-read-prior-run after: record line 78 (the departure entry that states the read).
- merge-arithmetic after: no hit.
