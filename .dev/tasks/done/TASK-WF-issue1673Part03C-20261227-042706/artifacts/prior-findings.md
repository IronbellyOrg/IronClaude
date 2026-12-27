```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.80
citations_total: 16
citations_revalidated: 16
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Plan review: regenerated plan of the collector repair

## In plain words

Background: the first repair plan failed review and was replaced; this reviews the replacement. Verdict: FAIL, 2 blocking, 5 medium, 3 notes.
What each answer does: No answer needed. The two blocking points are repaired on a copy and reviewed again.
Risks: carried out as written, one family of saved replies would never be replayed, and the counts record would not say which reader files lost their line.

Short names: TL = `.dev/tasks/to-do/TASK-WF-issue1673Part03C-20261227-041929/TASK-WF-issue1673Part03C-20261227-041929.md`; SRC = `source.md` beside it; CODE = `.dev/eval-workspaces/exp-claim-preflight/collect.py`; PLAN = `.dev/eval-workspaces/exp-claim-preflight/plan.md`.

## Blocking

- M1. Blocking (Missing): the request asks for a replay over "the saved timelines under raw/" (SRC:13) and for the key check of the other event types "against the saved replies" (SRC:29), but `replay.py` reads only the `issue-<N>-timeline` and `blocker-<N>-timeline` folders (TL:42, TL:135, TL:143) and the change list says the `merged` kind is not checked (TL:88). The pull request timelines `raw/pr-<N>-timeline` hold 561 `merged` events; a local run of 2026-12-27 found no refused event in them. Fix: the replay and both checks cover the `pr-<N>-timeline` folders, and the change list reports 561 `merged` events checked, none refused.
- M2. Blocking (Missing): the request says the reader-file lines the rerun removes are stated in the counts record (SRC:44), and Task 6 asks only for their number (TL:137). Fix: the counts record names the claim numbers that have no line.

## Medium

- D1. Medium: the plan also accepts a `blocked_by` whose repository is named only by `repository_url` (TL:20, CODE:372-381), wider than "number and its repository object" (SRC:9). Fix: the request for approval names that case.
- D2. Medium: no task records that the reading of "neither form" reached the coordinator before the first edit (TL:20). Fix: Task 1 starts only after the coordinator's approval of this plan is recorded with its message id.
- D3. Medium: the new wording of `plan.md` says the Task 3 record in `progress.md` cites the fingerprint file (TL:71), and no check of Task 3 asks for it (TL:90-93).
- D4. Medium: the change list repeats the counts per event kind (TL:88), and no task runs or saves that check inside the package. Fix: the replay script also counts the keys per kind and its output is what the change list quotes.
- D5. Medium: if the coordinator answers a leftover flag with another run, Task 6 closes with old counts (TL:139-145). Fix: after such a decision Tasks 5 and 6 records are taken again.

## Notes

- N1. Note: checks that compare with the last commit cannot be repeated after Task 4's commit; the saved diffs keep the evidence.
- N2. Note: the last row of the coverage matrix cuts its requirement off.
- N3. Note: the message that asks approval of the plan is outside the plan's tasks.

## Recommendations

Repair M1 and M2 on a copy of the plan and review it again; then the Medium pass for D1 to D5.

## Inferred-claim audit

- `citations_inferred: 0`

## Limits of this review

No test, hash or collection was run by a reviewer. The 561 `merged` events come from one local run of the orchestrator (`/tmp/ic1673/p8/prkeys.py`).
