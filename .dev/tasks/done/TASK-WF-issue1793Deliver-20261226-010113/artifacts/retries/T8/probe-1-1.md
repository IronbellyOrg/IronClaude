eface8b61fbe844d01ca51a0ae15c45e47027e09

# Family probe for review r1-1 of T8

One search over the delivered text for the five families:
`grep -n -o -i -E 'passed on|ran on|stays the same|nothing carr[a-z]*|no step carried out|no wave carries out|done in part|not from the task records|coordinator-decisions\.md|^## .*' .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/pr-body.md`

- before (file as reviewed in r1-1; path prefix left out):
  1:## In plain words
  3:stays the same
  9:## What changed
  12:no step carried out
  17:passed on
  21:## The Ponytail list (23 items)
  30:nothing carries
  51:## Frozen behaviours and their tests
  78:## Deletion inventory
  128:## Line counts
  142:## Test results
  158:## Two live reviews, before and after the cuts
  176:## Mode checks after the cuts
  188:## Not covered
  196:not from the task records
  198:## Follow-up list (not part of this change)
- after:
  1:## In plain words
  9:## What changed
  17:ran on
  21:## The Ponytail list (23 items)
  30:no wave carries out
  30:coordinator-decisions.md
  51:## Frozen behaviours and their tests
  78:## Deletion inventory
  128:## Test results
  144:## Two live reviews, before and after the cuts
  162:done in part
  164:## Mode checks after the cuts
  178:## Line counts
  192:## Not covered
  200:ran on
  200:coordinator-decisions.md
  202:## Follow-up list (not part of this change)

## family full-run-passed (F1.1)

- Defect form: the text says a run passed where the record shows a failed test.
- Hits: line 17 only ("passed on"). The test-results table already gave `1 failed ... exit 1`. Line 17 now says the run "ran on" that state and names the failed timing test.

## family behaviour-same (F1.2)

- Defect form: the text says the command's behaviour is unchanged, or that nothing acted on the deleted warning, where the two live runs show one changed report line.
- Hits: line 3 ("stays the same"), line 12 ("no step carried out"), line 30 ("nothing carries"). All three rewritten: line 3 names the one visible difference; line 12 says the run before the cuts did add the note; line 30 reports the review record's claim as a claim and says it was too strong. One sentence was added under the comparison table ("a small change of what the command prints").
- Coupled site outside the text: the review record's item 4 holds the same too-strong claim; it is a record outside git and is left as written. The coordinator is told before the first commit (`./artifacts/coordinator-decisions.md`, section 5).

## family line-check-omitted (F1.3)

- Defect form: a check that a record says was skipped, shortened or made late is not named in the text.
- Sites checked: the comparison section (departure 14 of `./artifacts/t6-after-run.md`) and the mode-check section (the 12 departures of `./artifacts/t7-modes.md`). Added: a paragraph under the comparison table on the 8 of 21 findings, with the counts of departures of both deep runs (21 and 14), and a paragraph under the mode-check table on the shortened dependents step, the late `audit.log` and the partly read worker rules file.

## family unrecorded-claims (F1.4)

- Defect form: a statement of the text has no record in the package.
- Hits: line 30 (the coordinator's acceptance of item 4 in part), the "Not covered" bullets on the coordinator's acceptance of the timing test (held by `./artifacts/t4-full-run.md`) and on the plan review. A record was written, `./artifacts/coordinator-decisions.md`, with the coordinator's messages word for word and the worker's own report of the plan-review facts; lines 30 and 200 cite it. The owner's words on line 3 are quoted from the same record (minor finding F1.6).

## family section-order (F1.5)

- Defect form: a part stands out of the order of the task body.
- The headings before and after are in the two lists above. "Line counts" moved from before "Test results" to after "Mode checks after the cuts". Order now: what changed, the list, frozen behaviours, inventory, test results, comparison, mode checks, line counts, then "Not covered" and the follow-up list, the Refs line and the closing line.

## Minor findings corrected in the same pass

- F1.7: the bullet on stop wordings now names the stops with wordings no test holds and says which stop has no named test.
- F1.8: a blank line stands before the Refs line.
- Not asked by a finding: the count of departures of the run before the cuts is given as 21 (the record's list has 21 items).
