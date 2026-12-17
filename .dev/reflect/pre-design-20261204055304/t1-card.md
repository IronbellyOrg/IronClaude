# T1 reflection card (UC-1, pre-execution)

Spec: .dev/tasks/to-do/TASK-WF-design-20261204-054924/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-design-20261204-054924/TASK-WF-design-20261204-054924.md
Hypothesis source: inline orchestrator card (Wave 1C).

## Coverage

- Pass 1 (labelled IDs): 0 rows. Pass 2 (inferred, quote-pinned): 16 rows INF-001 to INF-016, matrix at `<output>/artifacts/coverage-matrix.yaml`.
- Deterministic containment match (threshold 0.6): 11 of 16 matched, `coverage_pct_union` 0.6875, `S_dev_density` 0.3125.
- Unmatched by the string rule: INF-004 (stage text unchanged; the plan carries it as a Constraint, not a task), INF-005 (`cmd_launch` calls `start_refusal`; Task 1 body says it in other words), INF-011 (regression command; Task 9 holds the command), INF-015 (network test text assert; Task 9 holds it), INF-016 (`make sync-dev` and `make verify-sync`; Task 9 holds them). [INFERRED] four of the five are covered in substance by the tasks named, and only the wording differs.
- `coverage_degraded: parsed-sparse` (0 parsed rows, 16 inferred rows).

## Findings

| Id | Grade | Claim | Evidence |
|---|---|---|---|
| T1-F1 | Note | Task 7 also edits the comment above `_STAGE_BLOCK`; the source names only the docstring of `stage_of_prompt` for `route_floor.py`. The comment is false today ("the code writes it, never the agent"), so the edit serves the same item. | tasklist Task 7; source.md:128 |
| T1-F2 | Note | Task 9 adds `make lint` to its acceptance; the source names `make sync-dev` and `make verify-sync` only. | tasklist Task 9; source.md:137 |
| T1-F3 | Note | INF-004 (stage text of `claim.md`, `chains.md`, `templates/next-steps.md` unchanged) has no task acceptance. An existing test already guards the stage instructions, so a change would fail it. | tests/skills/test_issue_protocol.py:2385; source.md:45 |

No finding is graded Blocking: every source item 1 to 7 reaches at least one task, and no task contradicts the source.

## Risks

- `cmd_enforce` is reached by the coordinator H6 step and by seven existing tests through `run_enforce`; Task 2 widens `run_enforce` with `**env`, which keeps those callers working (tests/skills/test_issue_orca_worktree.py:2089-2094).
- Task 3 edits H2 and H6 of the worker contract, whose wording is pinned by tests/skills/test_issue_handoff_agreement.py (`adopt-create` in H6, no `full-submit` in H6, the H2 hash sentence); the task names those constraints.
- Task 4 and Task 1 both end in a pinned guarantee paragraph; the pinned phrases are kept.

## Recommendations

- Proceed to Tier 2: `coverage_degraded` is set, `S_domains` is 3 (code, docs, tests) and `S_dev_density` is above 0.20.

Self-reported confidence: 0.80.
