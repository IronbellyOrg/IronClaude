# T1 reflection card (UC-1, orchestrator single pass)

Orchestrator model class: sonnet (claude-gw-tier1b). This card is one input, not the verdict.
Plan: .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-193011/TASK-WF-resolveTheInProg-20261207-193011.md
Source: .dev/tasks/to-do/TASK-WF-resolveTheInProg-20261207-193011/source.md (one long line, line 1)

## Semantic coverage (orchestrator judgement; the lexical matcher in artifacts/coverage-matrix.md under-matches)

| id | semantically covered by | note |
|---|---|---|
| INF-001 | Constraints bullet 1 | scope restated |
| INF-002 | Constraints bullet 4 | PR 1223 not merged or closed, no promotion PR |
| INF-003 | Task 1 first paragraph ("Read the actual unmerged index stages and histories") | |
| INF-004 | Task 1 T1.AC1, T1.AC2 | both sides' key clauses named |
| INF-005 | Task 1 ("combine"), Constraints bullet 2 | |
| INF-006 | Task 1 second paragraph | inspect-then-edit-only-if-needed |
| INF-007 | Task 1 ("byte-identical to production") | |
| INF-008 | Task 2 first paragraph | |
| INF-009 | Task 2 second paragraph, T2.AC2 | |
| INF-010 | Task 2 T2.AC3 | |
| INF-011 | Constraints bullet 5, T1.AC3, T2.AC3 | |
| INF-012 | Constraints bullet 3 | |
| INF-013 | Constraints bullet 4, Task 2 | |
| INF-014 | Constraints bullet 4 | |
| INF-015 | Constraints bullet 4 | |

## Findings (orchestrator pass; severity per review rule)

1. Medium: Task 1 and Task 2 tell the executor to write merge-decisions.md and local-checks.md "using the existing task report template" without naming a template path. No template of that name was found by Glob under /home/coder/.claude/templates. Executor cannot follow an unnamed template. Evidence: plan Task 1 paragraph 2, Task 2 paragraph 2.
2. Medium: T1.AC1 "All other integration contract text is retained" is not mechanically checkable as written; a stronger check is a diff of the resolved file against origin/integration that shows only production's intended confirmation-channel hunks. Evidence: plan T1.AC1.
3. Note: the plan relies on staged auto-merge results of production's tests (tests/skills/test_confirmation_channels.py etc.) matching the combined wording; Task 2 AC requires the four test files to pass, which covers it.

## Risk surface

- Production-only safety rule: a coordinator's reply or relay never counts as a person's confirmation (worker contract WC-3 never-counts list). Task 1 names it. Whether a resolver could weaken it while "combining" is the main safety risk; T1.AC1/AC2 name the clauses but not the never-counts line explicitly for the QA paragraph.
- Plugin/source copies drifting: covered by T1.AC3.
- Shipping boundary: execution authorized after review; commit/push/PR kept at top level.

## Self-reported confidence

0.70 (not used by any gate; the calibrator re-grades).
