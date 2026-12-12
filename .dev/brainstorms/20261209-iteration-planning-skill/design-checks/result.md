# design-spec.md against merged-requirements.md (check_design_vs_requirements.py)

| Check | Result | Detail |
|---|---|---|
| sections 1 to 19 in order | PASS | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19] |
| waves: same numbers and names | PASS | REQ 15 design 15; differ: [] |
| verbs of REQ 7.5 plus added all named in design section 8 | PASS | 33 verbs; missing [] |
| templates of REQ 8.2 plus added minus removed all named in design section 9; no removed one is a row there | PASS | REQ 25; added ['fixmap.md', 'owner.md']; removed ['epic.md']; expected 26; missing []; removed but still a row []; removed but not in REQ [] |
| gates G1 to G14: same ids and names | PASS | REQ 14 design 14; differ [] |
| error codes: REQ 12.3 (35) plus added equal design section 12, 37 in all | PASS | REQ 35 added 2 design 37; only expected []; only design [] |
| every code named anywhere in the design is one of the 37 | PASS | unknown [] |
| config fields of REQ 4.2 plus added all named in design section 6 | PASS | 48 fields; missing [] |
| highest HND id in the design equals REQ 7.7 plus added | PASS | REQ plus added max 17; design max 17 |
| added data files listed in design section 9 | PASS | missing [] |
| every name of added-by-design.json appears in the design | PASS | missing [] |
| every [REQ n.n] pointer is a heading of REQ | PASS | [] |
| every line with the word epic also names D22, DV9, superseded, published, Iteration 3, Iteration 4 or REQ | PASS | offending [] |
| no em or en dash | PASS |  |
| no placeholder marker or incomplete status | PASS |  |
| Grounding line present | PASS |  |

Result: PASS
