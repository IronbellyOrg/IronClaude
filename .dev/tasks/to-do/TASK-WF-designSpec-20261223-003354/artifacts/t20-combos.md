# Task 20: how many past panels are citable

Date: 2026-12-23. Source of every row: `.dev/eval-workspaces/tasklist-review-panel/20261111-a1/COMBO-REPORT.md` (model ids as run: `combos/SPEC.md` beside it; muse-ember rows ran `muse-ember-1.0`).

**Result: 15 distinct-model past panels are citable, so there is no shortfall.** No derived arm is used and no other report was needed.

## From the MR section 7.4 table: 11

| Arm | Row | Report line |
|---|---|---|
| P02 | c2-haiku-grok | 38 |
| P03 | c3-luna-grok-src | 120 |
| P05 | c5-glm-haiku | 41 |
| P07 | n2-muse-haiku-grok | 19 |
| P08 | n3-muse-luna-grok-src | 127 |
| P09 | n4-muse-glm-haiku | 18 |
| P11 | b4-terra-muse-haiku | 118 |
| P12 | b4-terra-luna-muse | 119 |
| P13 | e1-grok-ember-luna | 181 |
| P14 | e5-haiku-ember-luna | 184 |
| P15 | haiku + ember + terra | 216 |

## Added from later tables of the same report, all run with the source document: 4

| Arm | Row | Report line | Models |
|---|---|---|---|
| P16 | ember + luna (1x baseline) | 209 | ember, luna |
| P17 | ember + terra | 213 | ember, terra |
| P18 | terra-luna-muse-ember | 158 | terra, luna, ember |
| P19 | n5-muse-luna-src | 126 | muse-wonder, luna |

## MR rows that are not citable: 4

P01 (c1-haiku-luna, line 42), P04 (c4-haiku-luna-grok, line 40), P06 (n1-muse-haiku-luna, line 37) and P10 (n5-muse-glm-luna, line 20). In each, luna ran without the source document; the report (line 107) says only the later `-src` luna runs may be cited, and it has no `-src` row for these four.

## Notes

- P03 and P08 also hold luna: the table cites their `-src` rows, not the rows MR names.
- Repeat arm X4 (r4-haiku-luna2-grok, line 43) has no `-src` row either. It stays because the design names it, with a note in the data that only its composition is cited.
- Not added, available if wanted: four more rows without luna and without the source document (n2-terra line 28, n2-sol line 29, n4-terra line 31, n4-sol line 32).
