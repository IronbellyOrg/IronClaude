# Plan review (pre-execution): TASK-WF-designSpec-20261224-022248

## In plain words

Background: the second independent check of the plan for issue 1728, after the first plan was replaced.
What each answer does: No answer needed.
Risks: as written, a finished trial could end with no report, or count a held-back issue as a miss.

Verdict: FAIL. 2 blocking, 3 medium, 2 notes. All six blocking faults of the replaced plan are gone. Full merged record: `adversarial/merged-verdict.yaml`.

## Findings

| Id | Grade | Task | Defect | Smallest fix |
|---|---|---|---|---|
| F1 | Blocking (Missing) | 4 | Nothing requires `comparison.md` to be written when the 20th record finishes after sending (merged-requirements.md:73; plan lines 98, 101, 127) | Task 4 criterion: the sender that finishes the 20th record leaves `comparison.md` with no further command; if it is due but missing (also after a killed sender passes 600 s), `report` and any later `start` write it |
| F2 | Blocking (Missing) | 5 | Withheld issue numbers are never required to reach the record (merged-requirements.md:66; source.md:96-99; plan lines 48, 74, 120) | Task 5 criterion: an issue line with secret-like text is in no request, its number is in the record's `withheld` list after `start` (ok and not_run), and all other issues are sent |
| F3 | Medium | 3 | A non-integer token count is not required to be rejected (merged-requirements.md:65) | Task 3 criterion: a non-integer input or output token count gives `not_run: bad_reply` |
| F4 | Medium | 4 | Coverage is not said to count only filings where Jev ran; usable count, not-run counts by reason, median, smallest and largest are not named (source.md:99; merged-requirements.md:96,100) | Name them in Task 4 and put a `not_run` filing with a Duplicate ruling in the fixture |
| F5 | Medium | 5 | Position, planned and sent request counts and estimated tokens have no criterion (source.md:89-96) | Task 5 criterion: every field of source.md section 5 is present, `unavailable` where unknown |
| F6 | Note | 6 | Exit codes for a first-call refusal and a pending check are not tested (source.md:51-52) | none required |
| F7 | Note | 5 | With real limits probably only the 28,000 limit can be exceeded alone (hand estimate) | none required |

## Reviser brief

F1, F2
