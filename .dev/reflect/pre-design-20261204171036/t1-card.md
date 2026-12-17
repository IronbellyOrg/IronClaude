# T1 reflection card (UC-1, pre-execution)

Plan: .dev/tasks/to-do/TASK-WF-design-20261204-170620/TASK-WF-design-20261204-170620.md
Spec: .dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md
Orchestrator: inline T1 card (no root-cause-analyst spawn; hypothesis_source: inline-fallback)

## Coverage

- Pass 1 (labeled IDs, `R-`, `REQ-`, `SPEC-`, `T-`): 0 parsed. The source labels its requirements `DS-n`, `FR-n`, `INV-n`, which the regex does not match.
- Pass 2: 13 inferred rows (artifacts/coverage-matrix.json). Containment match: 11 of 13 (union 0.8462). Unmatched: INF-007 (source.md:26, test changes of section 8) and INF-012 (source.md:39, DS-8 unchanged files). Both are word-overlap misses, not content gaps: Tasks 4 to 6 carry the test changes and the plan Constraints plus Tasks 7 and 8 carry the unchanged-files rule.
- `coverage_degraded: parsed-sparse` (inferred 13 > parsed 0). This forbids a Tier 1 stop (SKILL.md Step 1B.2b); the run routes to Tier 2.

## Deviation and risk findings (grounded)

- F1 (Medium). source.md keeps the superseded consent text (DS-2 to DS-4 rows at lines 33 to 35, section 5, the section 6 draft, section 8 consent phrases, section 10 open decision) next to the new section 0 (lines 9 to 27) that supersedes it. The plan follows section 0 (plan Constraints, lines 14 to 22) but an executor who reads `./source.md` end to end meets two rules. The plan's Task 1 to 6 bodies restate every changed rule, so the executor does not depend on the stale text.
- F2 (Note). Task 6 adds five tests, not the six of source.md line 322 to 328: the closeout-command pin is dropped on purpose and says why (issue 1209 changes that line). This is a stated, justified deviation.
- F3 (Note). The plan uses "O9" for the new standing order. Grep of the contract shows O1 to O8 at lines 309 to 316, so O9 is the next free number; the plan task says so.
- F4 (Medium, unverified). Task 3 appends an entry to the Never bullet (contract line 457) and an exception clause to line 446. Tests pin "send a not-done instruction with issue text in it" by containment (tests/skills/test_worker_contract.py:5399), so an appended entry does not break it. Whether any other test pins the exact end of line 457 or line 446 was not found by Grep, and the plan's acceptance runs the four contract-reading test files to catch it. The remaining 12 contract-reading test files of source.md section 9 are not named by a task (gap, noted in artifacts/codegraph-grounding.md Pre-check).
- F5 (Note). Task 8 is conditional on issue 1209 landing and has a no-edit path; its acceptance covers both cases. It is the only task that can legitimately end with no diff.
- F6 (Note). The owner's word "closes" is read as the release operation; the plan's Constraints say so and say the plan must be revised if the owner meant the close command.

## Best-practice grade

4 of 5: tasks are file-specific, dependency-ordered, with observable acceptance criteria and exact test commands; weakness: Task 1 packs eight content bullets into one task, which is large but cannot be split because the sub-bullet is one contract line.

## Self-reported confidence

0.80 (the plan matches section 0; two rows unmatched by word overlap; test-pin risk F4 unresolved).
