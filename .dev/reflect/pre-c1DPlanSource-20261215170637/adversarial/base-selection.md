# Base Selection

Method note (a deviation from the skill's full scoring, recorded here and in `merge-log.md`): the 30-criterion rubric with dual-pass position-bias mitigation was NOT run. The two variants are review cards, not documents with sections to score; the base is chosen by the two measures the debate itself produced. This is the tiebreaker of the skill (level 1: debate performance, level 2: correctness count) applied directly, so the numbers below are counts from the debate, not rubric scores.

## Quantitative measures (from the debate)

| Measure | Variant 1 (sonnet:analyzer) | Variant 2 (haiku:qa) |
|---|---|---|
| Findings in the card | 5 | 3 |
| Findings true as worded after the debate | 4 (F1, F2, F3, F4); F5 false as worded | 2 (F1, F2); F3 false as worded (row 873 is about the DELETE) |
| Findings that survive into the merged review | F1, F2, F3 (as M1, M3, M2), F4 (Note) | F1, F2 (as M1, M2) |
| Calibrated card confidence C (blind, opus) | 0.74 | 0.74 |
| Per-finding calibration of the surviving findings | 0.90, 0.70, 0.80, 0.85 | 0.90, 0.85 |
| Diff points won in the debate (scoring matrix) | C-003, C-004, C-005, C-008, X-001, INV-007 side | C-002 grade, X-002 |
| Unique true findings no other card has | page 499 "nothing written" (feeds M3); the `state.py` join through `base` (feeds M2) | first-joined-name key too coarse (feeds M2) |
| Code facts re-Read by the reviewer | many (inputs.py, state.py, iterclick.py, clickup_api.py, tests) | plan text and two design lines |

## Selected Base: Variant 1 (sonnet:analyzer)

Selection rationale: Variant 1 has the higher share of true findings (80 against 67 percent), more points won in the debate, and the only grounded evidence for the buildability of the scan and for page line 499. Calibrated confidence is equal (0.74), so the tiebreaker applies: level 1 (debate performance) favours Variant 1.

Strengths to preserve from the base: the code-fact census (retry rule at `clickup_api.py:172,186-195,216-223`; `.tmp-` filter at `inputs.py:325-332`; `state.py:771-791`), the scan buildability facts, the "checked and found true" list as the negative evidence for Tasks 1 to 6.

Strengths to incorporate from Variant 2: the first-joined-name weakness (R-2(b)), the independent grading of design line 1062 as Blocking (same as the base), the explicit statement that no acceptance check was run.

Weaknesses of the base to fix in the merge: F5 is dropped (false as worded); the table/block severity vocabulary (Medium vs MAJOR) is replaced by the debate's grading rule; its line numbers in the "checked" list are corrected (features block `return-contract.md:95-100`; `plan_hash` calls `inputs.py:350-356`; S3 hand-off `iterclick.py:2464-2465`; E-CLK-READ `steps` at `error-codes.json:164`).
