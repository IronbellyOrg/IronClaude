persona: analyzer
model_class: opus
model: claude-gw-tier1a (opus alias)

(Persisted by the orchestrator from the reflect-reviewer agent's returned card. Paths shortened to repo-relative: PLAN = .dev/tasks/to-do/TASK-WF-design-20261204-170620/TASK-WF-design-20261204-170620.md, SPEC = .dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md, CONTRACT = src/superclaude/core/WORKER-CONTRACT.md, TESTS = tests/skills/test_worker_contract.py.)

## Verdict
FAIL. Three blocking defects: Task 3's own pytest check cannot pass because no task adds O9 to the test's fixed list of standing orders; Task 6's closed-vocabulary test fails on the `waiting-on-person` token that Task 1 requires; a standalone test named in the spec is dropped without being mentioned.

## Findings

B1. Blocking (Decision, broken plan check). Affected action: Task 3's acceptance run of `uv run pytest tests/skills/test_worker_contract.py ...`.
- Claim: Task 3 adds a ninth bullet `2026-12-04 (O9): ...` to "Owner standing orders". The test helper `_check_standing_orders` asserts the bullet count equals `len(STANDING_ORDERS)` (8, message "eight order bullets") and zips the bullets against that tuple with `strict=True`. Adding O9 fails `test_the_standing_orders_list_pins_each_order_with_its_date_and_key_phrase` and makes the parametrized `test_deleting_one_key_phrase_fails_only_its_order` and `test_deleting_one_limit_fails_only_its_order` raise the wrong message. No task adds an O9 row (date, key phrase, limits) to `STANDING_ORDERS`; Task 1's acceptance requires existing tests unchanged.
- Citations: TESTS:4485-4568 (tuple); TESTS:4583-4588 (count and zip); TESTS:4601-4618 (parametrized tests); PLAN:63 and PLAN:68.
- If corrected: Task 3 or Task 6 adds an `("O9", "2026-12-04", <key phrase>, (<limits, incl. the line 446 clause>))` row and changes the "eight order bullets" message. The T1 card's F4 search missed this pin.

B2. Blocking (Decision, broken plan check). Affected action: Task 6 acceptance "pass with the wording of Tasks 1 to 3".
- Claim: `test_settlement_vocabulary_is_closed` requires the backticked hyphenated tokens of the two sub-bullets to be exactly the three marks, the codes and `by-dispatch`. Task 1 requires the backticked state token `waiting-on-person` twice. It is neither a mark, a code nor `by-dispatch`, so the test fails on text Task 1 requires.
- Citations: PLAN:35, PLAN:96; SPEC:195, SPEC:325.
- If corrected: add `waiting-on-person` to the allowed set or state the token pattern explicitly.

B3. Blocking (Missing). Affected action: Task 6's test set and "five tests exist" acceptance.
- Claim: the spec's six standalone tests include `test_closeout_design_records_terminal_settlement` (design document has a "Terminal settlement" section 9). Section 0 supersedes only the consent tests. The plan drops it without a word; its only stated drop is the closeout.md pin. Task 7 checks section 9 by hand but nothing pins it.
- Citations: SPEC:13, :26, :328; PLAN:96, :111.
- If corrected: Task 6 lists six tests, or states why this one is dropped. The T1 card's F2 misdescribes which test is missing.

M1. Medium. Task 1 says "`terminal-retained` carries exactly one of the eight codes" then lists six, "with `other-run` and `shared-handle` as the two waiting reasons". Read literally a retained mark could carry those two, contradicting DS-9 and the spec's code table (they belong only on `terminal-pending`, state `waiting-on-person`). Citations: PLAN:35; SPEC:83-94. If corrected: "one of the six codes" for retained marks.

M2. Medium. Line 446 has two consent clauses ("never removes anything without the person's own yes in chat" and, after the colon, "every step below that writes to GitHub or removes something waits for that yes"). Task 3 adds the exception to the first only; the second still appears to forbid a release without a yes. Citations: CONTRACT:446; PLAN:63. If corrected: the exception covers both clauses.

M3. Medium. `test_closure_clause_text_is_unchanged` asserts the Post-merge block "does not contain the close command". Task 1 requires the block to say "never ends a terminal by stop, abandon or terminal close"; an assertion on `terminal close` would fail, only `orca terminal close` (the real command, CONTRACT:439) passes. The plan does not name the string. Citations: PLAN:33, :96; CONTRACT:439.

N1. Note. T1 card F4 answered: Grep finds no test pinning the end of line 446 or the Never bullet (TESTS:5148-5150, 5396-5400); the only count-sensitive pin is B1.
N2. Note. Task 4's `settlement_standing_order` key includes "the dated order", but the O9 bullet sits in "Owner standing orders", outside `_post_merge_block()`; the phrase must be the in-block wording ("standing order of 2026-12-04") or Task 4's acceptance fails. Citations: PLAN:76, :79; CONTRACT:305-318.
N3. Note. The plan and spec refer to a "closeout-side sentence of the contract" saying closeout never releases a worker; no such sentence exists (only CONTRACT:116 "releases or reuses the worker"). Harmless. Citation: PLAN:21; CONTRACT:116.
N4. Note. Task 7's update paragraph "D1 to D4 are implemented" sits under pinned line 3 which says "Nothing here is implemented"; correct fix, inconsistent reading. Citation: docs/designs/issue-closeout-coordinator-route.md:3.

Checks that held: the plan never edits closeout.md or the closeout skill (Task 8 only reads line 76); the plan's line numbers are right (`_PM_ORDER` 5239, `_PM_PHRASES` 5248, `_PM_MUTATIONS` 5413, `_PM_WALKTHROUGH` 5475, F12 test 4666-4679, contract 446/451/457); task order is sound.

## Coverage assessment
Every section 0 rule is covered (three conditions and "without asking", tell the owner afterwards, keep on other results, drop `asked`, failure reported once, reopen on the person's own order, notice line, release before cleanup question, O9 naming the line 446 clause, Never entry, boundary with 1209 with Task 8). Slice rows INF-001 to INF-007 are covered; INF-001's test change breaks an existing pin (B1); INF-007 is carried by Tasks 4 to 6 except for B2 and B3. Best-practice grade: 3 of 5.

## What I checked
Read in full: the brief, the plan, the spec. Read ranges: CONTRACT 300-329 and 436-460; TESTS 4470-4684, 5140-5164, 5220-5530; tests/skills/test_coordinator_protocol.py 525-614; docs/designs/issue-closeout-coordinator-route.md 1-6 plus headings and the F12 row. Grep: tests for pins on line 446, the Never bullet and the standing-orders list; src for O8 enumerations; the contract for S14 and release sentences; closeout.md and SKILL.md "Release, stop, abandon ..." lines. Not run: any test (B1 and B2 come from reading code).

reviewer_model_self_report: claude-gw-tier1a (Claude Opus-class model served through the gateway tier1a alias)
