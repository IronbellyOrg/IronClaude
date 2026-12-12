# Post-merge validation (script merge/validate.py)

File: `merged-output.md`

| Check | Result | Detail |
|---|---|---|
| heading levels never skip | PASS | [] |
| sections 1 to 13 in order | PASS | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13] |
| internal section references resolve | PASS | [] |
| no 'Change N' reference to the plan in spec text | PASS | [] |
| no em or en dash | PASS | lines [] |
| no comment line inside a table | PASS | [] |
| provenance header present | PASS |  |
| provenance tags present | PASS | 155 tags |
| 12.3 lists the rule 4 codes exactly once each | PASS | 12.3 has 35, rule 4 has 35; missing []; extra [] |
| every code mentioned anywhere is in 12.3 | PASS | not in 12.3: [] |
| names the plan removed are not in use (a line that says the name is gone is allowed) | PASS | mentions (review each is a 'gone' statement): {'review-extra': [902], 'allowed_owners': [195, 245], 'people[].push': [195], 'RECORD.md': [1038]} |
| MAP-1 to MAP-24 all present | PASS | [] |
| HND-1 to HND-15 all present | PASS | [] |
| gates G1 to G14 present | PASS | [] |
| no G15 | PASS |  |
| verbs of rule 3 appear in 7.5 | PASS | [] |
| contains 'Will Do' | PASS |  |
| contains 'Will Not Do' | PASS |  |
| contains 'Ends when' | PASS |  |
| contains 'DECISION NEEDED:' | PASS |  |
| merged size recorded | PASS | 1132 lines, 212510 bytes |

Result: PASS
