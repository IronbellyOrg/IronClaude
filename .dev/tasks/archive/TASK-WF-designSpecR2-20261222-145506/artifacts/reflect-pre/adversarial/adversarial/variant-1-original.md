persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5

# Reviewer card 1 (analyzer lens). Returned text of the reflect-reviewer agent, saved unchanged by the orchestrator.

**Reviewer 1 card (reflect-pre, plan against its source and the real code)**

I read the plan, `source.md` and the real files. I ran nothing. Almost every name, line and quoted sentence the plan relies on exists exactly as quoted. Two defects in the plan's own acceptance checks do not hold up.

**What I checked and found true**
- **`tests/skills/test_issue_protocol.py`:**
  - The comment at lines 44-45 and `PLAN_SECTIONS` at line 46.
  - `BUG_SIMPLE`, `BUG_COMPLEX`, `FEATURE_SIMPLE` and `FEATURE_COMPLEX`.
  - `plan_section_problems` and its final "last three headings" check at lines 909-910.
  - The "emptied" test, whose slice stops at `## Fix approach` and needs the change Task 7 describes.
  - `plan_block`, which starts at `## Priority`.
  - `PLAN_SECTIONS_SENTENCE` at line 2887.
- **`refs/create.md`:** line 86 holds the "last three headings" sentence and line 88 holds the pinned sentence. They are separate lines, and `PROPOSED_SENTENCE` survives if the sentence tail is kept.
- **`SKILL.md`:** the four rows at lines 57-60 and the `Will Not` line at 239.
- **Template structure:** the create templates and the four core templates have the structure Tasks 5 to 11 describe. The Priority block is four lines in each create template. Line 96 of `ISSUE-FULL.md` holds the `Read order` text Task 11 quotes. Line 5 of `ISSUE-STANDARD.md` is the TL;DR and line 13 holds the "Only Owner answer" sentence.
- **`tests/cli/test_issue_body_templates.py`:** lines 21, 40, 88, 126, 137 and 180 are the spots Task 13 names, and the new section in `ISSUE-TIERS.md` breaks none of its guards.
- **`issue_prepare.py`:** every symbol Task 16 names exists, and `parse_args` is at line 350. Exit 0 on a partial result is real, because `main` returns 0 whenever the issue was read.
- **Doc and comment spots:** the `ask_format.py` comment at line 32, and the three places in `G01-routing-help.md` (lines 33, 268 and 270, with the prompt at 252 left alone).
- **Single-reader change:** no other code reads Priority out of an issue body.

**Findings**

- **F1 (blocking, unpassable check).** Task 16 requires `tests/skills/test_issue_prepare.py` to "still pass" before Task 17. Task 17 and the Constraints forbid changing an existing test or removing an assertion line. Several existing tests run `--priority high` and assert the exact output list:
  - `test_both_fields_go_in_one_post_and_are_read_back_by_option_name` (lines 1025-1033).
  - `test_a_second_run_finds_the_values_in_place_and_posts_nothing` (lines 1052-1062).
  - `test_a_field_the_organization_lacks_is_reported_and_the_other_is_still_set` (lines 1079-1089).
  - `test_a_closed_issue_gets_no_field_read_or_write` (lines 1152-1159).
  - After Task 16, every `--priority` run adds a `Project Priority` row and a `Priority check` row, and a closed issue gets a `Project Priority` closed row. Before Task 17, the fake World has no `priorityField`, so the extra row is `not set ... field not found` and the last line becomes `prepare: partial`.
  - Even after Task 17 extends the World, the exact lists no longer match. Task 16's acceptance check cannot pass, and Task 17 cannot fix it as written.
  - Fixing this changes the Task 16 acceptance check and the Task 17 rule. Those tests' expected lists must be updated, and the plan must say that is allowed. Alternatively, the new rows must be made opt-in.

- **F2 (blocking, acceptance check cannot be shown).** Task 1 says the mutation items of Task 3 show every `layout_problems` message except two: `Priority value line lacks the level phrase` and `Acceptance Criteria is not before the closing headings`. None of the eight mutations, in the plan or at `source.md:78`, produces `Acceptance Criteria is not after Priority` (L4b of `source.md:76`).
  - Mutation 2 moves a heading above Priority. Mutation 7 turns `## Priority` into `### Priority`, which gives a Priority count of 0 and no after-or-before comparison.
  - A `layout_problems` that never emits L4b would pass all 28 items, so a required message is unproven.
  - Correcting this changes the Task 1 acceptance sentence. L4b either joins the in-memory exceptions or gets a mutation, which would change the 28-item count.

- **F3 (minor).** The fallback in Task 1 cites `issue_criteria.py` "lines 74 to 76" for the two heading regexes. Line 74 is `_FENCE`; the heading regexes are `_ATX` (line 75) and `_BOLD_LINE` (line 76). The statement is true, but the line number is off.

- **F4 (minor).** `sc-closeout-protocol/refs/done-check.md:15` still says "any 'Done when' list". That is harmless because the reader accepts both names, but it is not in the Task 20 lead list.

- **Not verified.** The Task 3 prediction of exactly 9 failed and 19 passed (already raised in the T1 card F2) rests on nothing being run. Whether `## Acceptance Criteria` stays before character 20,000 of `ISSUE-FULL.md` after the Task 11 edits is also unmeasured. Both are stop-rule risks, not wrong edits.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 16 needs test_issue_prepare.py to still pass, but existing --priority tests assert exact output lists that gain Project Priority and Priority check rows; Task 17 forbids changing existing tests.","refs":["REQ-1301004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":243,"line_end":244,"quote":"uv run pytest tests/skills/test_issue_prepare.py -q` still passes before the new tests of Task 17"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":253,"line_end":258,"quote":"change or remove no existing test"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":55,"line_end":55,"quote":"No existing assertion is deleted or loosened."},{"role":"spec","path":"tests/skills/test_issue_prepare.py","line_start":1025,"line_end":1033,"quote":"\"prepared: field Priority High\",\n        \"prepare: complete\","},{"role":"spec","path":"tests/skills/test_issue_prepare.py","line_start":1152,"line_end":1159}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 1 says the 8 mutations show every layout message except two, but none produces 'Acceptance Criteria is not after Priority' (L4b); a layout_problems that never emits it passes all 28 items.","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":76,"line_end":76,"quote":"show all of them except `Priority value line lacks the level phrase` and `Acceptance Criteria is not before the closing headings`"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":97,"line_end":97},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/source.md","line_start":76,"line_end":78,"quote":"\"Acceptance Criteria is not after Priority\" (L4b)"}]}
{"id":"F3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 1 cites issue_criteria.py lines 74 to 76 for the two heading regexes; line 74 is _FENCE and the heading regexes are lines 75 and 76.","refs":["REQ-1301003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":69,"line_end":69,"quote":"issue_criteria.py` lines 74 to 76"},{"role":"spec","path":"src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py","line_start":74,"line_end":76}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The closeout done-check ref still names a 'Done when' list; harmless since the reader accepts both names, but it is not among the Task 20 reader leads.","refs":["REQ-1301002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md","line_start":290,"line_end":290},{"role":"spec","path":"src/superclaude/skills/sc-closeout-protocol/refs/done-check.md","line_start":15,"line_end":15}]}
```

reviewer_model_self_report: claude-gw-tier1b (Claude, run through the gateway tier1b alias)

## Blind calibration (confidence-calibrator, attached by the orchestrator)

calibration:
  calibrator_diversity: full
  card_score_C: 0.77
  dimensions: {citation_grounding: 0.72, coverage_completeness: 0.80, deviation_classification_clarity: 0.75, risk_surface_coverage: 0.80, recommendation_actionability: 0.80}
  per_finding: {F1: 0.90, F2: 0.70, F3: 0.85, F4: 0.15}
  calibrator_notes: "F4 wrong (Task 20 names done-check.md); plan line numbers in F1, F2, F3 citations are off (55, 76, 97, 69); F1 verified; F2 real but L4b behaviour under mutations 1 and 7 is unspecified"

