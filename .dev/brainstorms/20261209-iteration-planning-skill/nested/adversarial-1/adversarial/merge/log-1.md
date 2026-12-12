Status: complete

# Merge log, part 1 (front matter and sections 1 to 4)

Base: `variant-1-opus-architect.md` lines 1 to 170. Plan: `refactor-plan.md` (82 changes; this worker owns Changes 1 to 16 and the parts of Changes 23, 30, 36, 41, 56, 59, 62, 63, 64, 66, 67, 70, 78, 80 and 82 that land in sections 1 to 4). Output: `merge/part-1.md`.

## Change log

| Change # | Part | Status (applied/adjusted/skipped) | Where in part-1 (section and sub-section) | Provenance tag | Note |
|---|---|---|---|---|---|
| Provenance | header | applied | top of file, after the title | (the three header comments) | Provenance, Base and Merge date comments added after the title |
| 1 | Design stance: founding finding | applied | front matter, Design stance paragraph | Variant 2 (sonnet:analyzer), Section front matter (founding finding) - Change #1 | sentence appended word for word |
| 2 | citation key (V1 line 7) | applied | front matter, source key line | Variant 2 (sonnet:analyzer), Section front matter (citation key) - Change #2 | `M<n>`, `PA` and `PB` added; rest of the line equals the plan text |
| 3 | numbering of section 1 | applied | 1.1 Identity table, 1.2 Will Do and Will Not Do | Base (original, modified) | H3 headings per consistency rule 1 |
| 4 | section 1 row "Waits" | applied | 1.1, row Waits | Base (original, modified) - Change #4 | Requirement cell replaced word for word; Source cell kept |
| 5 | Will Not list (V1 line 30) | applied | 1.2 Will Do and Will Not Do | Variant 2 (sonnet:analyzer), Section 1; Variant 3 (haiku:backend), Section 6 rule 2 - Change #5 | inserted before the final period, word for word |
| 41 | section 1 row "Who may run it" | applied | 1.1, row Who may run it | Variant 2 (sonnet:analyzer), Section 9 - Change #41 | sentence appended to the Requirement cell |
| 63 | section 1 rows Resume and Usage stops | applied | 1.1, rows Resume and Usage stops | Base (original, modified) - Change #63 | Resume: sentence appended; Usage stops: `--take-over` without `--resume` placed inside the row's list of stop cases (same content as the plan's append) |
| 64 | section 1 row Usage stops | applied | 1.1, row Usage stops | Base (original, modified) - Change #64 | `--amend-config` without `--resume` placed inside the row's list of stop cases |
| 64 | section 1 row Resume | adjusted | 1.1, row Resume | Base (original, modified) - Change #64 | the plan targets the Resume row ("append") but gives no text for it; the appended sentence is built from Change 64's own section 4 text ("A person who wants the edited file runs `--resume <run-id> --amend-config`") and points to section 4 |
| 2 | per-row gap trace, section 2 | applied | 2.1 Levels, row Story | Base (original, modified) - Change #2 | `; answers M1` appended; the gap for each row was taken from the base's own section 11.1 "Where" column (M1 lists section 2); rows with no gap in that column were left unchanged |
| 3 | numbering of section 2 | applied | 2.1 to 2.4 | Base (original, modified) | bold labels turned into H3 headings per consistency rule 1 |
| 6 | identity paragraph (V1 line 44) | applied | 2.2 Identity of an issue across repositories | Variant 3 (haiku:backend), Section 2 - Change #6 | replaced word for word; the bold run-in label became the 2.2 heading (Change 3) |
| 7 | end of the section 2 identity paragraph | adjusted | 2.2, last sentence | Variant 2 (sonnet:analyzer), Section 2 - Change #7 | appended word for word with its first letter capitalized; the base citation "(H R52, R68; PR 9 M25)" that Change 6's replacement dropped is kept at the end of this sentence so the requirement keeps its source; the 7.4 `lib/render.py` part belongs to worker 2 |
| 8 | input issue types | applied | 2.4 Input issue types | Variant 3 (haiku:backend), Section 2 - Change #8 | inserted after 2.3 as its own sub-section (consistency rule 1); bold label became the heading |
| 3 | numbering of section 3 | applied | 3.1 to 3.4 | Base (original, modified) | the paragraph before the wave table stays the unnumbered section 3 opening paragraph (the plan calls it "section 3 opening paragraph", Change 82); bold labels of 3.2 to 3.4 turned into headings; 3.2's run-in citation now opens the paragraph as "Per PR 4 rows ..."; 3.4 heading is "Dropped from P" (rule 1) |
| 3 | cross references in sections 1 to 3 | applied | section 3 opening ("section 7.1"), 2.1 Umbrella row ("section 11.2, contradiction 1") | Base (original, modified) | "section 7.5" form where the target sub-section is certain; references to whole sections that resolve were left as they are |
| 82 | section 3 opening "Quiet" sentence | applied | section 3 opening paragraph | Base (original, modified) - Change #82 | replaced word for word |
| 78 | wave 0 "Ends when" | adjusted | 3.1, wave 0 | Base (original, modified) - Change #78 | the plan's Text is a full paragraph written for the `intake` row; the table cell gets it as one end condition (check that changes nothing, `project_write: yes`, `no` or `unknown` in `facts.json`, neither counted as a pass); the full paragraph belongs to worker 2 (7.5 `intake`) |
| 10 | wave 0 "Ends when" (consistency) | adjusted | 3.1, wave 0 | Base (original, modified) | "under an allowed owner" rewritten "owned by `organization`" because `allowed_owners` is gone (consistency rule 10, Change 10) |
| 9 | wave 4 "Ends when" | applied | 3.1, wave 4 | Variant 2 (sonnet:analyzer), Section 13 item 5 - Change #9 | replaced word for word |
| 11 | wave 6 "Ends when" (push wording) | applied | 3.1, wave 6 | Base (original, modified) | "who can push to" became "with write access to" (Change 11: every other push wording that means this field) |
| 73 | wave 7 "Ends when" (consistency) | adjusted | 3.1, wave 7 | Base (original, modified) | not listed for worker 1; the cell restated the old lane rule ("of the selected set"), which Change 73 replaces in section 5.5; rewritten "of each owner's selected stories (section 5.5)" so the two sections agree |
| 42, 58 | wave 9 "Ends when" (consistency) | adjusted | 3.1, wave 9 | Base (original, modified) | not a planned edit; the base cell said the open findings simply "go to wave 10", which contradicts consistency rules 7 and 8; rewritten with the rule 8 wording and pointers to sections 9.5 and 9.5a |
| 56 | wave 10 Commands | applied | 3.1, wave 10 | Base (original, modified) - Change #56 | replaced word for word (`live`, `plan-writes`, `brief`, `ruling approve`, rule 2 order) |
| 41, 55 | wave 10 "Ends when" (consistency) | adjusted | 3.1, wave 10 | Base (original, modified) | not a planned edit; "the owner's own words and time are recorded with the plan hash" rewritten "the approver's approval line (section 9.6) is recorded in `approvals.tsv` with its time and the plan hash" (consistency rules 15 and 17: the approval is not a ruling and lives in `approvals.tsv`, the line grammar is cited, not restated) |
| 67 | wave 11 "Ends when" | applied | 3.1, wave 11 | Base (original, modified) - Change #67 | clause replaced word for word |
| 62 | wave R Commands | applied | 3.1, wave R | Base (original, modified) - Change #62 | replaced word for word; Template cell left as the base (the plan names no template change for it) |
| 62 | requirement text in section 3.3 | applied | 3.3 Order change against P, second paragraph | Base (original, modified) - Change #62 | requirement paragraph appended word for word |
| 36 | 3.4 Dropped row "Step 9" | applied | 3.4, row Step 9 | Variant 2 (sonnet:analyzer), Section 8.2 - Change #36 | last sentence of the Why cell replaced with the plan's words |
| 64 | section 4 opening paragraph | applied | section 4 opening paragraph (unnumbered) | Base (original, modified) - Change #64 | resume sentences replaced word for word; the old "(section 1 makes `--resume` with `--config` a usage stop)" parenthetical went with them |
| 3 | numbering of section 4 | applied | 4.1 to 4.7 | Base (original, modified) | bold labels turned into headings; the shape-example lead sentence opens 4.5; "Not in the config on purpose" stays in 4.2; cross references narrowed: `people[].role` to section 9.6, 4.4 test to section 12.1, 4.1 Branch names to sections 4.6 and 7.4 |
| 11 | 4.1 People row (push wording) | applied | 4.1, row People | Base (original, modified) - Change #11 | "push access" became "write access" |
| 14 | 4.1 row Branch names | adjusted | 4.1, row Branch names | Variant 2 (sonnet:analyzer), Section 4 - Change #14 | the plan says "replace third cell", but its text replaces the "Owned and edited by" cell (the second), which held "else read live"; replacing the third ("Why") cell would have left "else read live", against consistency rule 19. The second cell got the plan text; the Why cell was kept, with its reference narrowed to "section 4.6; section 7.4 `lib/branches.py`" |
| 10 | 4.2 `organization` row and `allowed_owners` row | applied | 4.2, rows `organization` (replaced), `allowed_owners` (deleted) | Variant 3 (haiku:backend), Section 4 - Change #10 | Rule cell replaced word for word; the deleted row's source (PR 12 item 6; CLAUDE.md fork rule) is gone with it, as the plan says |
| 10 | 4.2 `repositories[].repo` Rule cell | applied | 4.2, row `repositories[].repo` | Variant 3 (haiku:backend), Section 4 - Change #10 | "owner equals `organization`" |
| 6 | 4.2 `repositories[].key` (consistency) | adjusted | 4.2, row `repositories[].key` | Base (original, modified) | "prefix of every issue key" became "prefix of every display key ... (section 2.2)" so the row matches Change 6 and consistency rule 20 (display keys are aliases, identity is canonical) |
| 2 | per-row gap trace, section 4 | applied | 4.2, rows `repositories[].key`, `repositories[].repo`, `people[].login`, `people[].capabilities`, `capability_tags[]` | Base (original, modified) - Change #2 | `answers M1` (key, repo) and `answers M2` (login, capabilities, capability tags), using the base's own section 11.1 mapping (M1: section 4 `repositories[]`; M2: section 4 people fields); rows that already name a gap, or that no gap of section 11.1 points to, were left unchanged; section 1 rows: none of the 34 gaps points to section 1 and the two rows that answer one (Refresh M22, Status M24) already name it |
| 14 | 4.2 row `repositories[].branches` | applied | 4.2, after `repositories[].handoff_home` | Variant 2 (sonnet:analyzer), Section 4 - Change #14 | position from consistency rule 10 (field order) |
| 23 | 4.2 `people[].status` Rule cell | applied | 4.2, row `people[].status` | Variant 3 (haiku:backend), Section 6 rule 6 - Change #23 | replaced word for word |
| 11 | 4.2 `people[].push` row | applied | 4.2, row `people[].access` | Variant 2 (sonnet:analyzer), Section 4 - Change #11 | row replaced word for word |
| 12 | 4.2 new `writer` row | applied | 4.2, after `people[].capabilities` | Variant 2 (sonnet:analyzer), Section 4 - Change #12 | inserted word for word |
| 13 | 4.2 `light_profile` row | applied | 4.2, row `light_profile` | Variant 2 (sonnet:analyzer), Section 4 - Change #13 | replaced word for word; the 6.6 part belongs to worker 2 |
| 66 | 4.2 `handoff` Rule clause | applied | 4.2, row `handoff` | Base (original, modified) - Change #66 | "(the board title, lower case, spaces as hyphens)" became "(the board title through `slug()`, section 7.4)" |
| 30 | 4.2 new `writes` row | applied | 4.2, after `handoff` | Variant 2 (sonnet:analyzer), Section 4 - Change #30 | inserted word for word |
| 16 | "Not in the config on purpose" | applied | 4.2, closing paragraph | Variant 2 (sonnet:analyzer), Section 8.1 T5 - Change #16 | replaced word for word; the pair threshold of 6 is gone (consistency rule 11) |
| 11 | 4.3 Validation, `push` clause | applied | 4.3 | Variant 2 (sonnet:analyzer), Section 4 - Change #11 | clause replaced word for word |
| 12 | 4.3 Validation, last sentence | applied | 4.3 | Variant 2 (sonnet:analyzer), Section 4 - Change #12 | clause replaced word for word |
| 10 | 4.3 Validation, owner clause (consistency) | adjusted | 4.3 | Base (original, modified) | "its owner allowed" became "its owner is `organization`" (consistency rule 10: `allowed_owners` is gone) |
| 70 | 4.3 Validation | applied | 4.3, appended sentences | Base (original, modified) - Change #70 | appended word for word |
| 14 | 4.4 branch-name sentence | applied | 4.4, after "They use config fields, keys and branch roles." | Variant 2 (sonnet:analyzer), Section 4 - Change #14 | inserted word for word |
| 10 | JSON example `allowed_owners` line | applied | 4.5 | Base (original, modified) - Change #10 | line deleted |
| 11 | JSON example `push` values | applied | 4.5 | Base (original, modified) - Change #11 | both replaced with the plan's `access` maps |
| 12 | JSON example `writer` | applied | 4.5, after the `people` array | Base (original, modified) - Change #12 | `"writer": "ana",` placed by the field order of consistency rule 10 |
| 13 | JSON example `light_profile` | applied | 4.5 | Base (original, modified) - Change #13 | the two booleans replaced with the plan's `exclude` list |
| 15 | example-file paragraph | applied | 4.5, after the JSON block | Variant 2 (sonnet:analyzer), Section 4 and 8.2 - Change #15 | appended word for word |
| 14 | new 4.6 | applied | 4.6 Branch roles and the identity file | Variant 2 (sonnet:analyzer), Section 4 - Change #14 | inserted word for word |
| 59 | 4.6 requirement text | applied | 4.6, closing paragraph | Base (original, modified) - Change #59 | Change 59's target is 4.6, in this range, though the Overview row for worker 1 does not list it; its text is appended word for word. Its first clause repeats Change 14's "never used" sentence; the new content is "even when its default branch is readable" and "the approval brief show both". The `test_branches.py` part belongs to worker 3 |
| 80 | new 4.7 | applied | 4.7 Reading the identity file | Base (original, modified) - Change #80 | inserted word for word |

## Summary

- Changes with a part in this range: 31 (Changes 1 to 16, and the section 1 to 4 parts of Changes 23, 30, 36, 41, 56, 59, 62, 63, 64, 66, 67, 70, 78, 80 and 82).
- Planned change parts: 52. Applied: 48. Adjusted: 4 (Change 64 Resume row, Change 7 citation, Change 78 wave 0 cell, Change 14 4.1 cell). Skipped: 0.
- Consistency-rule rewrites that no change names (rules 10, 15, 17, 20, 7 and 8, and Change 73's lane rule): 6, all logged as adjusted (wave 0 owner clause, wave 7, wave 9, wave 10 Ends when, `repositories[].key` Rule cell, 4.3 owner clause).
- Log rows: 58 (48 applied, 10 adjusted, 0 skipped), plus the provenance header row.

Points for the orchestrator (no edit made beyond the plan text):

1. The Overview row for worker 1 does not list Change 59, but its target is section 4.6; it was applied here (see its row). Worker 3 owns its `test_branches.py` part.
2. Change 14's 4.6 text says "generated files use role words only", while its 4.4 sentence says "Branch names appear only in the external config, in identity files and in generated files", and the 2.1 Story row (base) says a story carries its "resolved base branch". Both sentences are the plan's own words and were kept; the 4.6 sentence probably means the skill's own text uses role words and generated files carry resolved names.
3. Change 13's JSON example puts `design-shaping` in `exclude`, but the example's `capability_tags` do not declare it, which Change 13's section 6.6 text says a team using that tag must do (worker 2's range). Kept as the plan wrote it.
4. Plan text kept word for word carries references to the plan's own change numbers ("(Change 7)", "(Change 76)", "(Change 80)"); they do not resolve inside the specification.

## Validation

Checks run on `merge/part-1.md` after the last edit:

- Heading hierarchy: one H1 (the title), H2 sections 1 to 4 in order, H3 sub-sections 1.1, 1.2, 2.1 to 2.4, 3.1 to 3.4, 4.1 to 4.7, exactly the list of consistency rule 1, no gaps. Section 3 and section 4 each keep one unnumbered opening paragraph. PASS.
- Em and en dashes: Grep for U+2014 and U+2013 found none. PASS.
- Removed names: Grep for `allowed_owners`, `allowed owner`, `push`, `allow_dependencies`, `allow_shared_scope`, `E-ITER-BRANCH-UNRESOLVED`, `review-extra`, `map.md`, `handoff.prev`, `archive-closed`, `RECORD.md`, B's codes (`E-ITER-QA-OPEN-BLOCKING`, `E-ITER-PLAN-CHANGED`, `E-ITER-READBACK-MISMATCH`, `E-ITER-LOCK`), `<PREFIX>`, "pair threshold", "else read live" and "issue key". Remaining hits: "push" in the Will Not list (the git verb, not the config field), `refs/map.md` (the wave 7 ref, not `plan/map.md`), and the provenance comments that record the removals. No live reference to a removed name. PASS.
- Error codes: every code in the part (`E-ITER-NOT-A-PERSON-SESSION`, `E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID`, `E-ITER-REPO-REFUSED`, `E-ITER-WRITER`, `E-ITER-REPO-RENAMED`, `E-ITER-ROLE-UNRESOLVED`) is in consistency rule 4. PASS.
- Internal section references: 2, 2.2, 4, 4.6, 4.7, 5, 5.5, 6, 6.7, 7.1, 7.2, 7.4, 7.8, 7.10, 9.5, 9.5a, 9.6, 11.2 and 12.1 all exist in consistency rule 1. Other "section N" hits are citations of outside sources (P, PR, IC, dA). PASS.
- Time (rule 9): "Central" only in the spec header line, `America/Chicago` only in the JSON example. PASS.
- Waits (rule 7): the Waits row names the four kinds exactly; waves 4 and 9 point to the review-cap wait of section 9.5. PASS.
- Wave 10 commands (rule 2): `live`, `plan-writes`, `brief`, `ruling approve` in that order. PASS.
- Config fields (rule 10): the 4.2 table holds every field the rule lists, in its order (`since` sits in the `people[].status` row, as in the base), and none of the gone fields; the JSON example uses `access`, `writer` and `exclude`. PASS.
- Tables and comments: every provenance comment sits on its own line after a blank line, outside any table; no table row was split. PASS.
