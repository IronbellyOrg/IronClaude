```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.78
citations_total: 38
citations_revalidated: 38
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: the plan to stop one worker question showing twice, or staying open after it was answered, was reviewed before any code was written.
What each answer does: No answer needed.
Risks: as written, the plan could close a question that nobody answered. It failed on six points, which are repaired before building.

## Verdict: FAIL (6 blocking, 4 medium, 0 note)

Findings R-01 to R-09 and R-11, with evidence and fixes: `adversarial/merged-review.md` in this folder. R-10 (tests may not match real record shapes) was dropped: its cited lines do not support it.

| Id | Grade | Finding |
|---|---|---|
| R-01 | Blocking (Decision) | A partial read of an output file can count a send receipt as an answer |
| R-02 | Blocking (Missing) | One question read in two passes is still recorded twice |
| R-03 | Blocking (Decision) | Empty output after cleanup counts as an answer |
| R-04 | Blocking (Decision) | A notice still drops a question file written before it |
| R-05 | Blocking (Decision) | A plain answer such as `1` can be rejected |
| R-06 | Blocking (Missing) | No combined check with issue 1685 |
| R-07 | Medium | No rule for a late check reply when no completion notice is seen |
| R-08 | Medium | A check-then-ask command's late text is not split at the receipt |
| R-09 | Medium | A resumed reply might close a second question later (unverified) |
| R-11 | Medium | Outside this issue: a later notice already drops a printed question today |

## Coverage

Numbered requirements: 2 of 2 covered. With the seven requirements read from the prose: 4 of 9 by word matching; by reading, all have a task or a constraint apart from the gaps R-02 and R-06.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | Keep one recorded question when a background task notice separates an Orca question from its printed copy. | source.md:31 | Task 2 |
| INF-002 | Join a matching question file with the earlier announcement that names it, even when the notice comes between them. | source.md:31 | none by matching (Task 1 by reading) |
| INF-003 | Recognize a real answer collected from a background check's output file or a resumed question, without treating receipts, failures or automated notices as answers. | source.md:31 | none by matching (Tasks 3 and 4 by reading) |
| INF-004 | Add a test for each reported case that fails before the fix and passes after it, and retain the tests from pull request 1690 | source.md:31 | Task 4 |
| INF-005 | The distinction between finding a worker's reply and recording the owner's approval must stay intact. | source.md:33 | none (plan constraint) |
| INF-006 | This issue does not authorize changing that policy or the delivery rules being handled in issue 1685. | source.md:33 | none (plan constraint) |
| INF-007 | Assumption: the repair stays within question recognition and matching, without changing the saved question format or adding a new source of answers. | source.md:35 | none (plan constraint) |

## Grounding Gaps

### Gap G-1
Finding R-10, "the planned tests may not match the record shapes real session transcripts use", cited `src/superclaude/cli/sweep/asks.py:72-78`, which does not show that. Dropped.

## How this was reviewed

Two read-only reviewers on different model classes (the author's class left out), each card re-scored blind, then a two-round debate, a fault-finding pass, a merge and a citation check. The newer panel engine was not used because the models run through a gateway. The code index was not current, so files were read directly. Round 2 of the debate used fresh helpers because messaging a running helper is blocked here.
