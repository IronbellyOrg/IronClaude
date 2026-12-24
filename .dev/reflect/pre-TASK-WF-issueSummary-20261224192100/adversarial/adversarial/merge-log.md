# Merge log

Base: `variant-2-original.md` (card B). Other card: `variant-1-original.md` (card A). Plan: `refactor-plan.md`. Output: `../merged-review.md`.

| change | before (in base) | after (in merged card) | source | applied |
|---|---|---|---|---|
| Table columns: id, grade, claim, evidence, fix | id, severity, grade, claim, evidence, fix | five columns, severity dropped | plan | yes |
| R-01 | F1 Blocking (Decision) | same grade; read-error and placeholder rule added | B-F1, A#2, INV-001 | yes |
| R-02 | F4 Medium, name the limit | Blocking (Missing), fix the split | A#1, B-F4, X-001, INV-003 | yes |
| R-03 | not in base | added, Blocking (Decision); fix wording from A#3 | A#3 | yes |
| R-04 | F3 Medium | Blocking (Decision) | B-F3 | yes |
| R-05 | F5 Medium | Blocking (Decision) | B-F5 | yes |
| R-06 | F6 Medium (LOW) | Blocking (Missing) | B-F6 | yes |
| R-07 | F2 Medium | Medium, cutoff stated | B-F2 | yes |
| R-08 | not in base | added, Medium | INV-004 | yes |
| R-09 | not in base | added, Medium, marked unverified; fix wording from the probe | INV-005 | yes |
| R-10 | not in base | added, Medium | INV-006 | yes |
| R-11 | not in base | added, Medium follow-up candidate | INV-002 | yes |
| Verdict | FAIL, one blocking | FAIL, 6 Blocking, 4 Medium, 1 follow-up | plan | yes |
| Narrower fix of card A for R-01 (limit shell commands only) | not in base | left out: a partial read passes it | A#2 | no (rejected by the plan) |
| "Checked and found sound" | five bullets | kept, F4 and F6 renumbered to R-02 and R-06 | base | yes |
| Base "Not verified", self-reported and calibrated confidence | present | left out: the task's card layout has no place for them | base | no |

## Validation

- Structure: one findings table, ids R-01 to R-11 in order, grade counts match the verdict line.
- References: line ranges in `sweep/asks.py`, `decision_ingest.py`, the task plan and `source.md` were read for the main cited rules. `tests/sweep/test_asks.py:462`, `sweep/asks.py:692` and `probes.py:1110` are carried from the cards; no tests were run.
- Contradiction re-scan: the Task 2 "sound" bullet covers the same-read case only; R-02 covers separate reads. No conflict.

## For the orchestrator (applied as planned, not changed)

- INV-002 was rated HIGH and unaddressed by the probe, and the debate transcript lists it as blocking convergence. The plan files it as a Medium follow-up (R-11).
- INV-003 also asked to keep the "question could not be read exactly" flag on pending entries. The plan text for R-02 says only "same copy rule", so the flag is not spelled out in the card.
- Card B's open point is not in the card: if `ask --wait` prints its send receipt above the answer in the same file, the receipt rule would keep an answered question open. It remains unverified.
