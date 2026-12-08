# Calibration report (sc:reflect rubric, five dimensions) - reviewer-1 card

Persisted by the orchestrator main session from the calibrate-r1 agent's returned text (two messages because the first was truncated; the agent wrote no file). Card: reviewer-1-card.md. Calibrator class: sonnet (disjoint from reviewer classes opus and haiku; same class as the orchestrator/executor, so the three-way partition is degraded). Read-only tool: Read only.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.90 | Nearly every cited file:line verifies; one load-bearing claim in finding 2(c) does not verify as written; findings 3 and 5 rest partly on unchecked content |
| Coverage completeness | 0.90 | All 15 INF items mapped; three partial with the gap named; both WORKER-CONTRACT.md hunks, both QA copies and the test files examined |
| Deviation-classification clarity | 0.93 | One grade per finding with reason; Blocking (Decision) on finding 2 defensible even after the correction |
| Risk surface coverage | 0.85 | Finds the silent whole-side take on hunk 2, acceptance checks that cannot fail, unstaged test edits; does not look at side effects of validation targets |
| Recommendation actionability | 0.88 | Findings 1, 2, 4 name concrete fixes; finding 3 no fix; finding 5 only in passing |

**C = (0.90 + 0.90 + 0.93 + 0.85 + 0.88) / 5 = 0.89.** Self-reported 0.88. Delta +0.01.

## Evidence that did not verify

1. Finding 2(c), partial. The card says the existing test at tests/skills/test_confirmation_channels.py:96 is met by WC-17 alone. Production's WC-17 (WORKER-CONTRACT.md:70) says "the coordinator's own word is never the approval", a different string; the exact phrase "never the coordinator's own word" is in the hunk-2 Plan approval bullet (:478). ORCHESTRATOR VERIFICATION (Grep, this session): that exact phrase occurs only at :478, so the existing test would fail if hunk 2's Plan-approval sentence were dropped. This weakens (c) only; (a) and (b) are unaffected; the Never-bullet grant-row clause (:481) is covered by no assert at :93-96.
2. Finding 3: Glob not re-run by the calibrator (Read only); plan text naming no path verifies.
3. "Claims correct" list: only verify-sync at Makefile:166 (:166-204 read) and gates G5/G6 at release-procedure.md:125-126 were checked; Makefile :13, :48, :109, :356, :362 not checked by the calibrator; .pre-commit-config.yaml:32 check-merge-conflict cite verifies.
4. Finding 5: the rest of verify-sync was not read, so "never with plugins/" is only partly confirmed; the tests/skills/test_worker_contract.py:4674-4683 byte-compare cite verifies.

## Per-finding table

| # | Grade (as written) | Cited evidence verifies | Notes |
|---|---|---|---|
| 1 | Blocking (Missing) | Yes | Markers at :67/:69/:71 and :438/:477/:482; production's hunk-2 additions at :478 and :481 match production-intent.diff:37 and :41; integration side :439-476 is the large rewrite; worker-base.txt:300 and :303 are the unchanged base Plan approval and Never bullets; production's Completion bullet (:480) is base text so integration's wins; source.md:1 requires "non-approval of coordinator words" and "never take an entire side"; PLAN:29 names only the worker plan-approval paragraph and the QA paragraph |
| 2 | Blocking (Decision) | Partial | (a) T1.AC1 (PLAN:34) does not require production's hunk-2 clauses, verified; (b) T1.AC3 (PLAN:36) passes by staging even with markers, no step greps for markers, only check is .pre-commit-config.yaml:32 at commit time, verified; (c) PLAN:44/:49 assert only WC-17 and QA, comment at test_confirmation_channels.py:93 says "WC-17 and the issue-pipeline bullet", verified; claim that WC-17 alone satisfies :96 not verified (see above). Grade holds on (a) and (b) |
| 3 | Medium | Partial | PLAN:31 and :46 name no path, verified; Glob result unchecked; required content listed so no AC depends on the template; no fix offered |
| 4 | Medium | Yes | PLAN:23 "commits the merge"; PLAN:31 stages only the three resolved files and .dev/tasks; PLAN:44 and :51 add assertions in two test files that nothing stages; a merge commit without -a omits them |
| 5 | Note | Partial | PLAN:36 names no pair check, verified; test_worker_contract.py:4674-4683 byte-compares the HOW-WE-WORK.md pair and Task 2 runs that file, so the routing-guide pair is covered; qa.md, SKILL.md and ledger.md pairs are not |

Other claims found correct and verified: G5/G6 match the plan's local checks and G7 is excluded; test_the_older_rules_carry_the_standing_order_reconciliations at tests/skills/test_worker_contract.py:4654 with O1 and six-step asserts at :4660-4664; QA conflict identical in source and plugin copies (original-conflicts.diff:1-13 and :108-120). Not checked by the calibrator: Makefile :13, :48, :109, :356, :362 and existence of the four plugin mirror files.
