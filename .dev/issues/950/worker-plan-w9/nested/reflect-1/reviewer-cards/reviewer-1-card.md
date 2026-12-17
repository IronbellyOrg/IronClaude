# Reviewer 1 card (analyzer)
reviewer_model_self_report: claude-gw-tier1b
persona: analyzer
model_class: sonnet
(orchestrator note: the reply of the reflect-reviewer agent, persisted verbatim except for this header block)

## Findings

### F1 Medium: Task 2 states the stated deviation from addendum 3.2 inconsistently with where Task 1/3 pin it, and the "git diff" acceptance lines are cumulative
claim: Tasks 1 and 2 give per-task `git diff -U0` acceptance lines ("one added line for this task", "exactly one modified line"). The plan commits nothing and both tasks edit the same file. After Task 2 the diff against HEAD also contains Task 1's added line, so Task 2's "no other line" criterion cannot be met as written. Only the increment since Task 1 can satisfy it.
evidence: the plan at line 40, "shows one added line for this task and no deleted line"; line 55, "this task shows exactly one modified line (the WC-16 paragraph) ... and no other line".
consequence: nothing named rests on it, because the executor can read it as the increment. It is a real wording defect in an acceptance check.
fix: reword Task 2's check to "the diff gains exactly one modified line, the WC-16 paragraph, on top of Task 1's added line". Apply the same cumulative wording to Task 1's check.

### F2 Medium: Tasks 4 to 6 name no test functions, so their `-k` selectors depend on the executor's naming
claim: The acceptance criteria select tests with `-k s13_placement`, `-k cap_sentence` and `-k s13_read_only`. The tasks describe "two tests" and a helper but give no function names. A test named another way would select 0 tests, and pytest then exits 5, which fails the check.
evidence: the plan at line 100, "`-k s13_placement` selects the positive test and the negative test"; lines 111 and 124 do the same for the other two selectors. The helper names (`_check_s13_placement` and so on) are given, but test functions are not.
consequence: no acceptance check changes. The executor only needs the names fixed.
fix: name the tests. For example, `test_s13_placement_ok`, `test_s13_placement_rejects_bad_copies`, `test_cap_sentence_in_wc16_ok`, `test_cap_sentence_in_wc16_rejects_bad_copies`, `test_s13_read_only_ok` and `test_s13_read_only_rejects_bad_copies`. Each name contains its selector substring.

### F3 Note: the S13 row names `cap_reached` rules that no code prints yet
claim: The plan's Constraints state this and flag it for the owner, so the plan is honest about it. The contract text is inert until W8 lands.
evidence: addendum line 290, the W8 row, "rule `cap_reached` (2.5)"; plan line 23.
consequence: none. It is the stated W9 ordering, and the addendum line 290 allows W9 to land with or before W8.
fix: none needed.

## Checked, no defect
- Task 1's S13 row is verbatim identical to the addendum 3.1 row at design-addendum-answer4.md:178. 3 cells, 4 pipes, no stray `|` inside a cell.
- WORKER-CONTRACT.md:133 is the S12 row, :134 is blank, :135 is `**Answers and acks.**`. The insertion point is correct; the table header sits at :119.
- WORKER-CONTRACT.md:307 is one line holding "anything else it cannot prove is could not determine. A missing heartbeat is absence, never death." and `` `/sc:sweep` recommends nothing ``; heading at :305.
- Task 2's sentence differs from addendum 3.2 (addendum:184) only by "one L1 probe" and the repeated 15-minute rule; the plan states this at line 22.
- RULE_PHRASES shape is `(ident|None, [phrases])` (test:25); `_check_rule` (test:856-867) needs `ident` and `phrases[0]` on one line; Task 3's ident and first phrase are both `| S13 hook cap reached |`; the sentence phrase is a substring of the Task 2 text.
- `test_contract_states_rule` (test:1012) and `test_rule_check_fails_when_rule_removed` (test:1241) are parametrized over `sorted(RULE_PHRASES)`, so `-k liveness-cap-row` selects exactly two tests; the other uses of RULE_PHRASES (:921, :1180, :1196) are unaffected.
- `_patched_copy` (test:1172) matches the usage in Tasks 4 to 6; keys `WC-7` (:144), `wc7-skill-invocation` (:456), `messages-carry-no-to` (:554) exist.
- Task 6's forbidden-word list does not occur in the S13 Response cell (`worker-stop` appears only in the Trigger cell).
- A grep of the tests for contract readers shows five files; no test counts S rows or checks the pipe width of liveness rows.

## Self-confidence
0.8. I read every cited range and the real test helpers. I did not read the whole 3,800-line test module, so an unrelated test that scans contract text could still exist.
