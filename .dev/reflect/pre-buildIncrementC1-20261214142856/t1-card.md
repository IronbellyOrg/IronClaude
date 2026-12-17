# T1 card (UC-1, orchestrator grounded pass)

Run: pre-buildIncrementC1-20261214142856. Spec: `.dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-140843/source.md` (one prose paragraph, 1 line). Tasklist: `.dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-140843/TASK-WF-buildIncrementC1-20261214-140843.md` (30 tasks, 6 phases). Design the plan is built from: `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (1441 lines).

Codegraph: index_state stale (graph:stale); every lookup used Read, Grep or `test -e`. Executor class: unresolved (executor_class_source unknown). Aliases: opus, sonnet and haiku variables all set.

## Requirement extraction

Pass 1 (ID_REGEX `R-n|REQ-n|SPEC-n|T-n`): 0 parsed requirements. The spec is prose with no labeled IDs, so `coverage_undefined: true` and Step 1B.2 routes directly to Tier 2 (no Tier-1 stop is possible).

Pass 2 (inference, each row quotes the spec verbatim; citation is `source.md:1`):

| INF id | Verbatim quote | Mapped tasks (containment, manual) |
|---|---|---|
| INF-001 | "the command, `SKILL.md`, refs" | 27, 24, 25, 26 |
| INF-002 | "the verbs `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish`" | 13 to 21 |
| INF-003 | "the library modules, both input adapters, the rollover rules" | 2 to 12 |
| INF-004 | "the text worker's prompt and stub with the call to the planning skill's `worker` verb" | 11, 18 |
| INF-005 | "the two item templates and `render`" and "test_item_templates.py" | 10 |
| INF-006 | "the return contract" | 13, 21 |
| INF-007 | "the other templates and data files" | 1, 13, 19, 20, 21, 26 |
| INF-008 | "every test of section 16 that needs no write" | 1 to 23, 28 (split stated in Constraints) |
| INF-009 | "registration items 1 to 10 of section 16" | 24, 25, 26, 27, 29, 30 |
| INF-010 | "an offline replay ... giving 17 preview items" | 22 |
| INF-011 | "the Iteration 3 receipt rollover worked example" | 22 |
| INF-012 | "the fake transport recording no POST, PUT or DELETE in any C-1 verb test" | 13, 23 |
| INF-013 | "No live ClickUp call and no live GitHub write" / "CLICKUP_API_TOKEN is never printed" / "env -u ..." | Constraints, every task |
| INF-014 | "NOT in scope: the C-0 write half ... and C-2, C-3, C-4" | Constraints |
| INF-015 | "carry them into the plan as notes" (two Medium follow-ups) | Constraints (notes bullet) |
| INF-016 | "follow what it recorded about the installer copy step" | 10 (.gitignore), 30 (installer list check) |
| INF-017 | "clears the two red checks of pull request 1322" | 30 |
| INF-018 | "Do NOT open a pull request" | not a plan item (executor and coordinator step) |

Matrix result (union): 17 of 18 rows map to at least one task; INF-018 is a process instruction that belongs to the run, not a task, and is deliberately unmapped. `coverage_pct` (parsed) is null; `coverage_pct_union` about 0.94 before review.

## T1 observations (leads for the reviewers, not conclusions)

- L1. The planning skill's built `worker` verb takes `--wave` and works inside a planning run; the plan builds `worker_step` to the design's contract and records the mismatch (Constraints). The argument names it invents (`--step`, `--caller-run`, `--caller-base`, `--caller-config`, `--cleanup`) are not in the design.
- L2. Task 23 adds a table of pending read pairs so that `test_api_facts.py` stays green while `get_list` and `get_task` are UNVERIFIED; this departs from design section 16 text.
- L3. The plan splits section 16 test files into read-only cases (C-1) and write cases (C-2 and C-3); the split is the plan's own judgment.
- L4. Several tasks are large (tasks 5, 7, 15, 19, 24 each carry many behaviors in one task).
- L5. The plan has not been checked for ordering faults between tasks that edit the same file (`iterclick.py`: tasks 13 to 21; `journal.py`: 5 and 7; `rollover.py`: 8 and 9; `texts.py`: 10 and 11).
- L6. Hard-limit coverage: tasks that run verbs state E0; no task prints the token.
