# design-spec.md against brainstorm/merged-requirements.md (check_design_vs_requirements.py)

| Check | Result | Detail |
|---|---|---|
| sections 1 to 19 in order | PASS | ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19'] |
| first line is Status: complete | PASS |  |
| codes: every REQ name is in the design and the design adds none unlisted | PASS | REQ 31 design 32; missing []; unlisted additions [] |
| lib_modules: every REQ name is in the design and the design adds none unlisted | PASS | REQ 11 design 12; missing []; unlisted additions [] |
| test_files: every REQ name is in the design and the design adds none unlisted | PASS | REQ 29 design 44; removed on purpose ['test_worker_preflight_parity']; missing []; unlisted additions [] |
| removed test files: each is a REQ name and none is still a row of section 16's test table | PASS | removed ['test_worker_preflight_parity']; section 16 rows 26; not in REQ []; still a row [] |
| added templates are rows of section 4's template table | PASS | section 4 template rows 12; added ['item-parent.md', 'item-subtask.md', 'probe-results.md']; missing [] |
| data_files: every REQ name is in the design and the design adds none unlisted | PASS | REQ 4 design 4; missing []; unlisted additions [] |
| flags: every REQ name is in the design and the design adds none unlisted | PASS | REQ 14 design 14; missing []; unlisted additions [] |
| steps S0 to S9 all named | PASS |  |
| names 1dfj1yrxh1d | PASS |  |
| names 1dfj1yrxh1e | PASS |  |
| names 1dfj1yrxh1f | PASS |  |
| names 901715162567 | PASS |  |
| names CLICKUP_API_TOKEN | PASS |  |
| names clickup_skill | PASS |  |
| names state_root | PASS |  |
| names E-CLK-UNMAPPED-MATCH | PASS |  |
| names test_inv001_fresh_state_root | PASS |  |
| every name of added-by-design.json appears in the design | PASS | [] |
| no em or en dash | PASS |  |
| no placeholder marker | PASS |  |
| Grounding line present | PASS |  |
| departures section has rows | PASS |  |

Result: PASS
