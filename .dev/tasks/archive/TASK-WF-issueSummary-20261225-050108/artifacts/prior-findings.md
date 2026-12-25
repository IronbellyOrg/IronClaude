```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.74
citations_total: 29
citations_revalidated: 29
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of the plan for issue 1641 (in `mark_created`, a folder save that failed on the first call is never retried, because the function returns as soon as the creation marker file exists). Two independent reviewers read the plan against its requirements; their cards were debated, checked by a separate fault-finder and merged.
What each answer does: No answer needed. The workflow repairs the blocking fault on a copy of the plan, reviews the copy again, then repairs the three medium findings in one pass.
Risks: if the repair were skipped, the planned retry could throw away its own list of folder saves still owed, which is the fault the issue asks to remove. No test or command was run in this review.

Paths: PLAN is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-042423/TASK-WF-issueSummary-20261225-042423.md`; SPEC is `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-042423/source.md`; STORE is `src/superclaude/cli/asks/decision_store.py`; STATE is `src/superclaude/cli/engine/state.py`.

## Coverage

All 3 labelled requirements (REQ-1641001 to REQ-1641003) map to a task: coverage 1.00. Of the 7 inferred requirements, 2 matched a task by wording and 5 did not, so the combined figure is 0.50; with only 3 labelled requirements this is the "parsed-sparse" case that forces the two-reviewer tier. Both reviewers read the 5 unmatched rows and found them covered in substance (the plan's Constraints, lines 19-25, and Tasks 1 to 4). Detail: `artifacts/coverage-matrix.json`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "A change must preserve the marker's existing contents and keep marker-sync failures from failing otherwise successful ledger appends." | SPEC:13 | no wording match (covered by PLAN Constraints and Task 3 per both reviewers) |
| INF-002 | "It must not hide failures to save the ledger itself." | SPEC:13 | match (Task 3) |
| INF-003 | "Retry the folder syncs that make a creation marker survive a crash, even when the marker file already exists." | SPEC:28 | match (Task 2) |
| INF-004 | "Add a regression test that makes the first folder sync fail and proves the next marker-writing call retries the required syncs." | SPEC:28 | no wording match (covered by Task 1 per both reviewers) |
| INF-005 | "Keep ledger appends successful when only marker syncing fails, run the asks tests, and link the fix from the original review thread." | SPEC:28 | no wording match (Tasks 3 and 4; see F3) |
| INF-006 | "Inspect this behavior, but keep the repair local unless the design establishes a need to change the shared writer." | SPEC:37 | no wording match (PLAN Constraints) |
| INF-007 | "Keep this caller's existing behavior when repairing the shared marker writer." | SPEC:41 | no wording match (PLAN Constraints) |

## Findings

Verdict: FAIL. One blocking finding, three Medium, no Note finding (five limits are recorded as notes below). Merge method: adversarial debate of the two reviewer cards (base: reviewer 1, the analyzer card). All six debated points were agreed after two rounds. The independent fault-finder found no high-severity open item and added F4 and two details of F1's repair.

### F1. Blocking (Decision): an unreadable note loses the owed folder saves

- **Location:** PLAN:49 (Task 2)
- **Requirement:** REQ-1641001 (SPEC:55)
- **Evidence:** PLAN:49 says "A note that cannot be read or does not hold a list of strings falls back to the computed list." On a retry every folder already exists, so the computed list (as at STORE:310-321) is the marker folder only. The call saves that one folder and then removes the note, so the parent folders are never saved. That contradicts the plan's own Goal at PLAN:15 and SPEC:55.
- **What changes if corrected:** the required behaviour of Task 2 and one of its checks. Repair agreed in the debate: (a) a missing note computes the list as the code does today; (b) any other operating-system error from reading an existing note propagates, so the note stays for the next call and the append still succeeds, because the append path suppresses `OSError` (STORE:345-346); (c) before that error is raised an absent marker is still written, so a note without its marker cannot stop the marker from being recorded (fault-finder item INV-013); (d) one named check covers the read-error case: a retry whose note read raises leaves the note in place and a later call still saves every owed folder.
- **Source:** reviewer 1 F1 (graded Medium there), raised to Blocking by both advocates in round 2. Calibrated confidence 0.88.

### F2. Medium: no check covers a note with junk content

- **Location:** PLAN:53-58 (Task 2 acceptance criteria)
- **Requirement:** REQ-1641002 (SPEC:56), SPEC:13
- **Evidence:** parsing junk raises `ValueError`. The append path suppresses only `OSError` around the marker writer (STORE:345-346), and `append` catches only `LockTimeout` and `OSError` (STORE:400-403). Code that lets the `ValueError` out passes every named check, yet every later Coordinator append fails.
- **What changes if corrected:** one test is added that writes junk into the note and asserts that the append still succeeds. Medium because PLAN:49 already requires the fallback and no named acceptance check rests on the missing test.
- **Source:** reviewer 1 F2. Calibrated confidence 0.86.

### F3. Medium: posting the fix link on the review thread is owed but not tracked

- **Location:** PLAN:85-89 (Task 4)
- **Requirement:** REQ-1641003 (SPEC:57)
- **Evidence:** the reply text, its destination and the posting owner are present (PLAN:85 and PLAN:89), so the step is not missing in substance. All four tasks can still pass while the post is owed, and nothing tracks it after the last task. No pull request exists while the tasks run (PLAN:85 leaves its number for the coordinator, and PLAN:88 has the changes still in the working tree), so a check of the posted link cannot be a completion check of this plan.
- **What changes if corrected:** Task 4 records the coordinator's posting of the reply as an owed closeout action that outlives the plan, for example a line the worker's final result must repeat. Worker posting stays prohibited.
- **Source:** reviewer 2 F1 (graded Blocking there) and reviewer 1 F3 (graded Note there, with a plan citation to lines 111-115 that do not exist; corrected here to 85-89). Both advocates agreed on Medium in round 2. Calibrated confidence 0.62 on both cards.

### F4. Medium: the fallback for bad content also drops the owed folder saves

- **Location:** PLAN:49 (Task 2)
- **Requirement:** REQ-1641001 (SPEC:55)
- **Evidence:** for a note with bad content the plan falls back to the computed list, which on a retry is only the marker folder, and then removes the note: the same loss as F1. It needs disk damage or an outside edit, because the shared file writer saves the file's contents to disk before renaming it into place (STATE:71-76); that is why it is not Blocking.
- **What changes if corrected:** Task 2 treats as bad content anything that is not a non-empty list of strings each naming the marker folder or one of its ancestors (this also covers an empty list, a string the system cannot open and a state folder that was moved), and for bad content saves the marker folder and every ancestor of it, which always covers the owed set.
- **Source:** fault-finder items INV-014, INV-005, INV-006, INV-009 (`adversarial/adversarial/invariant-probe.md`); both advocates had noted the limit. Not calibrated (it comes from the probe, not from a reviewer card).

### Limits recorded as notes (not repaired)

- A marker left unsaved by the code before this fix has no note and is never retried (debate point A-002).
- A listed folder that exists but cannot be opened keeps the retry failing on every append, while the appends succeed; folders after it in the list are not tried (debate point A-001, INV-010).
- No named check covers two failed retries in a row, so code that deletes the note before the retry's saves would pass (INV-002).
- Folders made by other writers, or owed by another ledger's failed first call, are outside the list; this gap exists today and is outside the spec's criteria (INV-008).
- Rerunning `create-ledger` after an `io_error` reports `exists` without retrying, and the next append does the retry; the plan bars edits to that file (INV-015).

## What the reviewers confirmed

- The note file is acceptable under "no new subsystem": one side file in the same private folder, marker format unchanged.
- Task 3's failure stand-in leaves the ledger's own folder save running (both cards).
- The plan's line references to the code and the five existing tests Task 2 names are correct (reviewer 1).

## Follow-up candidates

- F2, F3 and F4 (Medium). The workflow's one Medium pass repairs them in this plan, so no separate issue is proposed.
- The fourth limit above (INV-008) exists in today's code and is outside issue 1641; it is a candidate for a separate issue.

## Inferred-claim audit

No claim in this report is tagged inferred. The statement that some systems report a folder-save error only once (fault-finder item INV-003) was marked by the probe as general knowledge, not checked, and is not used in any finding.

## Recommendations

### Recommendation R-001: Repair Task 2's fallback (F1)
Change PLAN:49 and Task 2's acceptance criteria as parts (a) to (d) of F1 state. Confidence 0.88.

### Recommendation R-002: Settle the three Medium findings in one pass (F2, F3, F4)
Add the junk-note test, the owed closeout line in Task 4, and the stricter content rule with the all-ancestors fallback.

## Run notes

- Reviewers: reviewer 1, analyzer, pinned to claude-sonnet-5-6; reviewer 2, qa, pinned to claude-haiku-5-5. Reviewer 2 reported itself as claude-fable-5-2, so its identity is not verified and no claim of verified independence is made.
- Blind calibration of the cards: 0.74 and 0.65 (first-pass card: 0.71).
- Debate: advocates on the sonnet and haiku classes, fault-finder, two scoring passes and their reconciliation on the opus class.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Task 2: if the note cannot be read on a retry, the fallback is only the marker folder; the call syncs it and removes the note, so the owed parent-folder syncs are dropped for good.","refs":["REQ-1641001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-042423/TASK-WF-issueSummary-20261225-042423.md","line_start":49,"line_end":49,"quote":"A note that cannot be read or does not hold a list of strings falls back to the computed list."},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-042423/source.md","line_start":55,"line_end":55}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"No check covers a junk note: code that misses the parse ValueError passes every named check, yet the error escapes suppress(OSError) and fails every later Coordinator append.","refs":["REQ-1641002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-042423/TASK-WF-issueSummary-20261225-042423.md","line_start":53,"line_end":58},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-042423/source.md","line_start":13,"line_end":13}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The review thread must link the fix. Task 4 names the reply, its destination and the coordinator as poster, but all four tasks can pass while the post is still owed and nothing tracks it.","refs":["REQ-1641003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-042423/TASK-WF-issueSummary-20261225-042423.md","line_start":85,"line_end":89},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-042423/source.md","line_start":57,"line_end":57}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"data-loss","lens":"reflect-pre","claim":"Task 2: for a note with bad content the fallback on a retry is only the marker folder, and the note is then removed, so the owed parent-folder syncs are dropped as in F1.","refs":["REQ-1641001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-042423/TASK-WF-issueSummary-20261225-042423.md","line_start":49,"line_end":49},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-042423/source.md","line_start":55,"line_end":55}]}
```
