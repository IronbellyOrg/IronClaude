verdict: FAIL
<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant V1 (reviewer 1 card, analyzer) -->
<!-- Merge date: 2026-12-22 -->
<!-- Source: Variant V2 opening verdict line, merged per Change #1 (3 blocking findings: MF-1, MF-2, MF-3) -->

# Merged review card (reflect-pre, run 2)

Citation key: PLAN = `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md`; SPEC = `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md`. Every other path is repository-relative as written. Nothing was run by either reviewer or by this merge; the result is the verdict above with 3 blocking, 3 Medium and 3 Note findings.

## What was checked and found true
<!-- Source: Base (original, modified) - V1's list condensed; V2's checked items added per Change #9 -->

- `tests/skills/test_issue_protocol.py`: the comment at lines 44-45 and `PLAN_SECTIONS` at line 46; `BUG_SIMPLE`, `BUG_COMPLEX`, `FEATURE_SIMPLE`, `FEATURE_COMPLEX`; `plan_section_problems` and its final "last three headings" check at lines 909-910; the "emptied" test whose slice stops at `## Fix approach` (it needs the change Task 7 describes); `plan_block`, which starts at `## Priority`; `PLAN_SECTIONS_SENTENCE` at line 2887.
- `refs/create.md`: line 86 holds the "last three headings" sentence and line 88 holds the pinned sentence. They are separate lines, and `PROPOSED_SENTENCE` survives if the sentence tail is kept.
- `SKILL.md`: the four rows at lines 57-60 and the `Will Not` line at 239.
- Template structure: the create templates and the four core templates have the structure Tasks 5 to 11 describe. The Priority block is four lines in each create template. Line 96 of `ISSUE-FULL.md` holds the `Read order` text Task 11 quotes. Line 5 of `ISSUE-STANDARD.md` is the TL;DR and line 13 holds the "Only Owner answer" sentence.
- `tests/cli/test_issue_body_templates.py`: lines 21, 40, 88, 126, 137 and 180 are the spots Task 13 names, and the new section in `ISSUE-TIERS.md` breaks none of its guards.
- `issue_prepare.py`: every symbol Task 16 names exists, and `parse_args` is at line 350. Exit 0 on a partial result is real, because `main` returns 0 whenever the issue was read.
- Doc and comment spots: the `ask_format.py` comment at line 32, and the three places in `G01-routing-help.md` (lines 33, 268 and 270, with the prompt at 252 left alone).
- Single-reader change: no other code reads Priority out of an issue body.
- Second reviewer's checks (test counts, acceptance checks, task dependencies, coverage rows, all against the specification body): the defects found are MF-1, MF-4 and MF-7, and MF-5 as corrected; the corrected coverage-matrix reading is in MF-7 and MF-5.

## Merged findings
<!-- Source: Base (original, modified) - V1 findings with V2 additions and probe refinements; section assembled per Changes #2 to #8 -->

1. **MF-1** (Blocking: yes; severity BLOCKING; category unpassable-check). Raised by: V1 F1, V2 F1. Deviation: Drift (the plan's stricter rule "change or remove no existing test" goes beyond SPEC:46 and SPEC:106).
   <!-- Source: Base (original, modified) - V1 F1 with V2 F1 gate timing, advocate budget-test finding and probe INV-002, Change #2 -->
   Claim: PLAN:243 requires `uv run pytest tests/skills/test_issue_prepare.py -q` to still pass before Task 17, but PLAN:253 and PLAN:258 forbid changing an existing test or removing an assertion line, and Task 16 (PLAN:240) makes every `--priority` run print a `Project Priority` row and a `Priority check` row. Four tests assert whole output lists with neither row (`tests/skills/test_issue_prepare.py:1025-1033`, `1052-1062`, `1079-1089`, `1152-1159`) and stay wrong after Task 17 extends the fake World; `test_a_run_with_every_item_stays_inside_the_call_budget` (`1180-1189`) fails only between Task 16 and Task 17 (no `priorityField` before Task 17).
   Repair: reword PLAN:253 to allow inserting the new rows into those lists (insertion-only, so PLAN:258 and PLAN:24 still hold), give each list its own rows (the closed-issue list gets only the `Project Priority` row because `prepare` returns after `mark_closed`, `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1236-1238`; the org-lacks and second-run lists differ), and move the gate of PLAN:243 after Task 17 or name the five tests as expected to change. This is a plan edit and needs no owner ruling (SPEC:46 asks only for new cases).
   Citations: PLAN:24, 240, 243, 253, 258; the test lines above; `issue_prepare.py:1236-1238`; SPEC:46, 106.

2. **MF-2** (Blocking: yes; severity BLOCKING; category unpassable-check). Raised by: V1 F2. Deviation: Drift (mild).
   <!-- Source: Base (original, modified) - V1 F2 with probe INV-005 and INV-006, Change #3; plan line ranges corrected -->
   Claim: PLAN:40 says the eight Task 3 mutation items show every `layout_problems` message except two; `Acceptance Criteria is not after Priority` (L4b, SPEC:63 and SPEC:76) is named by none (PLAN:61 gives each mutation one asserted message; SPEC:78: each asserts only its named message), so a `layout_problems` that never emits it passes all 28 items.
   Repair: add L4b to the exceptions with an in-memory call that a task defines (no task creates such calls today; PLAN:40 is the only mention) or add a ninth mutation (then 29 items and 20 passed on the red run; sites PLAN:40, 66, 67, 196, 309; PLAN:53 is unchanged).
   Citations: PLAN:40, 61, 66, 67, 196, 309; SPEC:63, 76, 78.

3. **MF-3** (Blocking: yes; severity BLOCKING; category scope-gap). Raised by: invariant probe INV-004 (no card); verified by the executor on static reading, not run. Deviation: none (a gap inherited from the spec: SPEC:29 lists the tests that pin changed wording and omits this one; the repair is an authorized expansion that needs a yes).
   <!-- Source: invariant probe INV-004, Change #4 -->
   Claim: `tests/skills/test_worker_contract.py` classifies every write-verb line of the installed primitives by exact stripped line text and requires no unclassified line and no stale entry (`tests/skills/test_worker_contract.py:5244-5253`, scan at 3222-3232); it pins the `gh api` lines of `src/superclaude/skills/sc-issue-protocol/SKILL.md` (the orchestrator-writes sentence at 4644-4646 and the "Wave 5, post" step at 4652-4654) and entries for `refs/create.md` and `refs/labels.md` (4628-4724). Tasks 18 and 19 rewrite those sentences (PLAN:266, 278), so both tests fail; the file is outside the Scope (PLAN:22), in no focused run (PLAN:303), not named anywhere in the plan, and PLAN:310 allows no edit outside Scope, so Task 21's full `make test` cannot go green.
   Repair: add the file to Scope with the owner's or coordinator's yes (like decisions 2a and 3), add a task that updates the classification keys, and add it to the focused run of Task 19 and Task 21.
   Citations: the test lines above; PLAN:22, 266, 278, 303, 310; SPEC:29.

4. **MF-4** (Blocking: no; severity MEDIUM; category contradiction). Raised by: V2 F2 (extended to Task 13 by the V2 advocate). Deviation: none (a gap inside the plan).
   <!-- Source: Variant V2 F2 with its advocate's extension to Task 13, merged per Change #5 -->
   Claim: Task 12 says `Depends on: Task 11, Task 7` (PLAN:188) but its acceptance needs all 28 items green (PLAN:196), including the cases of the HANDOFF, BACKLOG and STANDARD templates edited by Tasks 8, 9, 10 (PLAN:132-160), which depend only on Task 3 or Task 8 (PLAN:134, 147, 160); Task 13 (PLAN:201, 208, "against the edited templates of Tasks 8 to 11") has the same gap. Numeric order hides it; correcting it changes only the Depends on lines.
   Citations: PLAN:132-160, 173, 188, 196, 201, 208.

5. **MF-5** (Blocking: no; severity MEDIUM; category missing-requirement). Raised by: V2 F3 (the claim "Tasks 16-17 carry them" is false for this item). Deviation: Drift (the plan drops an explicit clause of the spec).
   <!-- Source: Variant V2 F3 (corrected) with probe INV-003, merged per Change #6 -->
   Claim: SPEC:118 requires the Project option "whose name equals the level (case-insensitive)"; PLAN:240 says only "a value missing from its options gives `option not found`", the helper's Project path matches exactly (`src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1175`) while its issue-field path casefolds (`issue_prepare.py:790`). It fails safe (a `not set` line, nothing written) and the live option names were never read (SPEC:112), so Medium. Probe refinement INV-003: a casefold match alone is not enough, because the `already` test, the read-back and the agreement check compare exact strings, so a differently cased option would be written again on every run.
   Repair: one clause in Task 16 plus Task 17 cases for the casefold match, `already` and the read-back.
   Citations: PLAN:240; SPEC:112, 118; `issue_prepare.py:790, 1175`.

6. **MF-6** (Blocking: no; severity MEDIUM; category ordering). Raised by: V2 advocate (Round 2) and probe INV-007; no card. Deviation: none.
   <!-- Source: Variant V2 advocate Round 2 and invariant probe INV-007, merged per Change #7 -->
   Claim: PLAN:246 requires the worst-case call count (not above 30) to be recorded at Task 16, but the fake World that can count the Project Priority write and its read-back is extended in Task 17 (PLAN:253), so a count taken at Task 16 can omit those calls; PLAN:240 says report the count rather than raise the constant while PLAN:246 says it must not exceed 30. The budget test (`tests/skills/test_issue_prepare.py:1180-1189`, `MAX_CALLS = 30` at `issue_prepare.py:104`) is the real bound; the probe's estimate of about 25 calls was not run.
   Repair: take the count after Task 17 and define the worst case as that run.
   Citations: PLAN:240, 246, 253; `tests/skills/test_issue_prepare.py:1180-1189`; `issue_prepare.py:104`.

7. **MF-7** (Blocking: no; severity NOTE; category other). Raised by: V2 F3 (matrix half). Deviation: not classified (Note).
   <!-- Source: Variant V2 F3 (matrix half), merged per Change #8 -->
   Claim: the coverage matrix rows for SPEC:118-119 are INF-031 to INF-035 only, so read-back, the agreement format and mismatch-to-partial have no row, although PLAN:240 carries all three. This is reflect evidence, not a plan deliverable.
   Citations: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/artifacts/reflect-pre/artifacts/coverage-matrix.json` (rows INF-031 to INF-035); SPEC:118-119; PLAN:240.

8. **MF-8** (Blocking: no; severity NOTE; category other). Raised by: V1 F3. Deviation: not classified (Note).
   <!-- Source: Base (original) - V1 F3, Change #8 -->
   Claim: PLAN:34 cites `issue_criteria.py` "lines 74 to 76" for the two heading regexes; the statement is true but one line wide (74 `_FENCE`, 75 `_ATX`, 76 `_BOLD_LINE`).
   Citations: PLAN:34; `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:74-76`.

9. **MF-9** (Blocking: no; severity NOTE; category other). Raised by: invariant probe INV-008, INV-009 (LOW). Deviation: not classified (Note).
   <!-- Source: invariant probe INV-008 and INV-009, Change #8 -->
   Claim: Task 16 leaves two small behaviours unspecified: `sync_project_priority` runs independently of `sync_project`, so with `--status`, `--level` or `--iteration` plus `--priority` the Project is resolved twice, and it is not said whether it prints `note: watcher config: not found` (printed only inside `sync_project`, `issue_prepare.py:1134-1140`), on which the repaired expected lists depend; and the check's labels slot with two matching labels or label case is untested (Task 17 covers no label and `priority: low` only).
   Citations: PLAN:240, 253; `issue_prepare.py:1134-1140, 1243-1246`.

## Rejected and withdrawn findings
<!-- Source: Base (original, modified) - V1 F4 withdrawn; listing per Change #9 -->

- V1 F4 (the closeout done-check ref and Task 20): rejected as false. PLAN:290 names `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md` as a lead; `done-check.md:15` says `any "Done when" list`, harmless because the reader accepts both names. Withdrawn by its own advocate (calibrated 0.15).
- Not made: V2's non-blocking label of MAJOR (the merged block uses BLOCKING, MEDIUM and NOTE only); V2's line-range-only citations (V1's quote fields are kept only where the quote is verbatim, and wrong plan ranges are corrected, not copied); either card's header and self-report lines (the merged card carries no model header).

## Not verified
<!-- Source: Base (original, modified) - V1 and V2 statements merged into one paragraph per Change #9 -->

Carried from both cards: nothing was run by either card or by this merge. The 9 failed and 19 passed prediction (PLAN:67), the character-20,000 position of `## Acceptance Criteria` in `ISSUE-FULL.md` (PLAN:181), the live Project Priority field and option names (SPEC:112), and the probe's call-count estimate remain unverified; MF-3 rests on static reading.

## Unaddressed invariants
<!-- Source: invariant probe INV-004, Change #4 -->

INV-004 (HIGH, sufficiency_challenge) is MF-3. MEDIUM warnings INV-002, INV-003, INV-005 and INV-007 are folded into MF-1, MF-5, MF-2 and MF-6.

## Findings block
<!-- Source: Base (original, modified) - V1 findings-v2 form, one object per merged finding, severity words BLOCKING, MEDIUM, NOTE; per Change #9 -->

```findings-v2
{"id":"MF-1","severity":"BLOCKING","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 16 requires test_issue_prepare.py to still pass before Task 17, but the plan forbids changing an existing test or removing an assertion line, and Task 16 adds a Project Priority row and a Priority check row to every --priority run. Four existing tests assert whole output lists without those rows and stay wrong after Task 17; the budget test fails between Task 16 and Task 17. Repair: allow insertion-only edits of the lists, give each list its own rows, move the gate after Task 17 or name the five tests as expected to change. Deviation: Drift.","refs":["REQ-1301004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":24,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":240,"line_end":240},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":243,"line_end":243},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":253,"line_end":253},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":258,"line_end":258},{"role":"spec","path":"tests/skills/test_issue_prepare.py","line_start":1025,"line_end":1033},{"role":"spec","path":"tests/skills/test_issue_prepare.py","line_start":1052,"line_end":1062},{"role":"spec","path":"tests/skills/test_issue_prepare.py","line_start":1079,"line_end":1089},{"role":"spec","path":"tests/skills/test_issue_prepare.py","line_start":1152,"line_end":1159},{"role":"spec","path":"tests/skills/test_issue_prepare.py","line_start":1180,"line_end":1189},{"role":"spec","path":"src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py","line_start":1236,"line_end":1238},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md","line_start":46,"line_end":46},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md","line_start":106,"line_end":106}]}
{"id":"MF-2","severity":"BLOCKING","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"The plan says the eight Task 3 mutation items show every layout_problems message except two, but none produces 'Acceptance Criteria is not after Priority' (L4b), so a layout_problems that never emits it passes all 28 items. Repair: add L4b to the exceptions with an in-memory call that a task defines, or add a ninth mutation (then 29 items and 20 passed on the red run). Deviation: Drift (mild).","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":40,"line_end":40},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":61,"line_end":61},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":66,"line_end":67},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":196,"line_end":196},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":309,"line_end":309},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md","line_start":63,"line_end":63},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md","line_start":76,"line_end":78}]}
{"id":"MF-3","severity":"BLOCKING","blocking":true,"category":"scope-gap","lens":"reflect-pre","claim":"tests/skills/test_worker_contract.py classifies every write-verb line of the installed primitives by exact line text and pins the gh api lines of the sc-issue-protocol SKILL.md and entries for refs/create.md and refs/labels.md. Tasks 18 and 19 rewrite those sentences so the tests fail; the file is outside the Scope, in no focused run, and not named in the plan, so Task 21's full make test cannot go green. Verified on static reading, not run. Repair: add the file to Scope with the owner's or coordinator's yes, add a task for the classification keys, add it to the focused runs of Task 19 and Task 21. Deviation: none.","refs":[],"citations":[{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":5244,"line_end":5253},{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":3222,"line_end":3232},{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":4644,"line_end":4646},{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":4652,"line_end":4654},{"role":"spec","path":"tests/skills/test_worker_contract.py","line_start":4628,"line_end":4724},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":22,"line_end":22},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":266,"line_end":266},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":278,"line_end":278},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":303,"line_end":303},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":310,"line_end":310},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md","line_start":29,"line_end":29}]}
{"id":"MF-4","severity":"MEDIUM","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 12 says Depends on Task 11, Task 7 but its acceptance needs all 28 items green, including the cases of the HANDOFF, BACKLOG and STANDARD templates edited by Tasks 8, 9, 10, which depend only on Task 3 or Task 8; Task 13 has the same gap. Numeric order hides it; correcting it changes only the Depends on lines. Deviation: none.","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":132,"line_end":160},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":173,"line_end":173},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":188,"line_end":188},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":196,"line_end":196},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":201,"line_end":201},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":208,"line_end":208}]}
{"id":"MF-5","severity":"MEDIUM","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The spec requires the Project option whose name equals the level (case-insensitive); Task 16 says only that a value missing from its options gives option not found, and the helper's Project path matches exactly while its issue-field path casefolds. It fails safe and the live option names were never read, so Medium. A casefold match alone is not enough because the already test, the read-back and the agreement check compare exact strings. Repair: one clause in Task 16 plus Task 17 cases for the casefold match, already and the read-back. Deviation: Drift.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":240,"line_end":240},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md","line_start":112,"line_end":112},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md","line_start":118,"line_end":118},{"role":"spec","path":"src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py","line_start":790,"line_end":790},{"role":"spec","path":"src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py","line_start":1175,"line_end":1175}]}
{"id":"MF-6","severity":"MEDIUM","blocking":false,"category":"ordering","lens":"reflect-pre","claim":"Task 16 requires the worst-case call count (not above 30) to be recorded, but the fake World that can count the Project Priority write and its read-back is extended in Task 17, so a count taken at Task 16 can omit those calls; the plan also says both to report the count rather than raise the constant and that it must not exceed 30. Repair: take the count after Task 17 and define the worst case as that run. Deviation: none.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":240,"line_end":240},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":246,"line_end":246},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":253,"line_end":253},{"role":"spec","path":"tests/skills/test_issue_prepare.py","line_start":1180,"line_end":1189},{"role":"spec","path":"src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py","line_start":104,"line_end":104}]}
{"id":"MF-7","severity":"NOTE","blocking":false,"category":"other","lens":"reflect-pre","claim":"The coverage matrix rows for the spec lines 118-119 are INF-031 to INF-035 only, so read-back, the agreement format and mismatch-to-partial have no row, although Task 16 carries all three. This is reflect evidence, not a plan deliverable.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/artifacts/reflect-pre/artifacts/coverage-matrix.json","line_start":540,"line_end":595},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md","line_start":118,"line_end":119},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":240,"line_end":240}]}
{"id":"MF-8","severity":"NOTE","blocking":false,"category":"other","lens":"reflect-pre","claim":"The plan cites issue_criteria.py lines 74 to 76 for the two heading regexes; the statement is true but one line wide (74 _FENCE, 75 _ATX, 76 _BOLD_LINE).","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":34,"line_end":34},{"role":"spec","path":"src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py","line_start":74,"line_end":76}]}
{"id":"MF-9","severity":"NOTE","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 16 leaves two small behaviours unspecified: sync_project_priority runs independently of sync_project, so the Project is resolved twice with --status, --level or --iteration plus --priority, and it is not said whether it prints the watcher-config note that the repaired expected lists depend on; and the check's labels slot with two matching labels or label case is untested.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":240,"line_end":240},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":253,"line_end":253},{"role":"spec","path":"src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py","line_start":1134,"line_end":1140},{"role":"spec","path":"src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py","line_start":1243,"line_end":1246}]}
```

## Provenance
<!-- Source: Base (original, modified) - provenance table per Change #9 -->

| Finding | Source (variant or probe) | Refactoring plan change |
|---|---|---|
| Verdict line | V2 opening line (S-003) | Change 1 |
| MF-1 | V1 F1 (base), V2 F1 gate timing, V2 advocate budget-test finding, probe INV-002 | Change 2 |
| MF-2 | V1 F2 (base), probe INV-005, INV-006 | Change 3 |
| MF-3 | Invariant probe INV-004 (no card; static reading, not run) | Change 4 |
| MF-4 | V2 F2, extended to Task 13 by the V2 advocate | Change 5 |
| MF-5 | V2 F3 (corrected), probe INV-003 | Change 6 |
| MF-6 | V2 advocate Round 2, probe INV-007 | Change 7 |
| MF-7 | V2 F3 (coverage-matrix half) | Change 8 |
| MF-8 | V1 F3 | Change 8 |
| MF-9 | Probe INV-008, INV-009 | Change 8 |
| Withdrawn V1 F4 | Rejected as false, listed under withdrawn findings only | Change 9 |

## Blind calibration (copied unchanged from the two cards)
<!-- Source: Base (original) and Variant V2, copied unchanged per the merge instruction -->

Card 1 (reviewer 1, base):

calibration:
  calibrator_diversity: full
  card_score_C: 0.77
  dimensions: {citation_grounding: 0.72, coverage_completeness: 0.80, deviation_classification_clarity: 0.75, risk_surface_coverage: 0.80, recommendation_actionability: 0.80}
  per_finding: {F1: 0.90, F2: 0.70, F3: 0.85, F4: 0.15}
  calibrator_notes: "F4 wrong (Task 20 names done-check.md); plan line numbers in F1, F2, F3 citations are off (55, 76, 97, 69); F1 verified; F2 real but L4b behaviour under mutations 1 and 7 is unspecified"

Card 2 (reviewer 2):

calibration:
  calibrator_diversity: full
  card_score_C: 0.72
  dimensions: {citation_grounding: 0.90, coverage_completeness: 0.75, deviation_classification_clarity: 0.70, risk_surface_coverage: 0.60, recommendation_actionability: 0.65}
  per_finding: {F1: 0.85, F2: 0.80, F3: 0.70}
  calibrator_notes: "F1 holds (plan lines 243, 253, 258; test lines 1029-1033, 1058-1062); F2 holds, severity label mismatch only; F3 mostly holds, case-insensitive option matching is not stated for Task 16"
