# Tier 1 reflection card (UC-1, pre-execution)

Spec: .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md
Run: .dev/reflect/pre-designSpec-20261217205647
Grounding: codegraph index_state fresh (checked 2026-12-17T20:41:19Z); 14 of 14 `file:line` citations in the tasklist re-read and confirmed.

## Coverage / acceptance

- Parsed requirements: 6 (REQ-989001 to REQ-989006), 6 matched by their `Covers:` lines, `coverage_pct` 1.00.
- Inferred requirements (Pass 2): 120 rows read, 115 valid after the quote check, 77 matched a task at containment 0.6 or more, 38 unmatched. `coverage_pct_union` 0.686, `S_dev_density` 0.314, `coverage_degraded: parsed-sparse` (inferred rows outnumber parsed rows).
- Most unmatched rows are design prose whose words sit across several tasks (section 1 module split, section 5.x flow wording, section 12 verification map). Four are real gaps or weak spots:
  - INF-065 (source.md:215): the forward reader and the mirror copy must check the time left and stop with `cursor_behind` or `mirror_pending`. Task 11 (plan lines 159 to 166) covers `cursor_behind` and `budget_s`. Task 15 (plan lines 211 to 218) names no time check and no `mirror_pending` token.
  - INF-091 (source.md:256): `asks answer` exits 3 only when damage hides the ask. Task 20 (plan lines 278 to 285) lists exit 3 as "failure" and has no test for a damaged-source case.
  - INF-099 (source.md:268): tests use temporary worktrees and private state directories and never real owner approvals. No task or acceptance criterion states it.
  - INF-100 and INF-102 to INF-106 (source.md:272 to 275): work-package lists that restate Tasks 1 to 17 in another grouping; they match no single task by words but each module named is created by a task.

## Root cause / deviation

| # | Finding | Class | Citation |
|---|---|---|---|
| D1 | Task 19 registers "the commands of Tasks 17, 20 and 21" but depends only on Task 18, and Tasks 20 and 21 depend on Task 19. A forward reference: when Task 19 runs, `answer` and `decided` do not exist. Task 17 says its `asks repair` wrapper "is registered in Task 19", yet Task 19 does not depend on Task 17. | Necessary deviation to fix (ordering) | plan:237, plan:265, plan:276, plan:289 |
| D2 | The pinned test `test_the_asks_group_has_the_relay_retire_and_status_commands_only` (tests/asks/test_asks.py:747) is updated in Task 19 only. If Tasks 20 and 21 add their own command, the list changes three times. | Drift risk | plan:265 |
| D3 | Task 15 omits the time check and the `mirror_pending` token that design section 12 requires. | Drift | plan:211, source.md:215 |
| D4 | Task 8 builds the static "allowed site" test before `decision_ingest.py` and `decision_commands.py` exist, so the list starts empty and two later tasks add to it. The plan says so openly. | Authorized expansion | plan:118 |

## Risk surface

- Blast radius: Task 12 edits `AsksRelayModule.output` (asks/module.py:108 to 148), the one relay path for every ask. A fault there delays or drops an owner notice. The plan guards it with decision D-2 (a failed append never blocks the relay) and a test (plan:176 to 179).
- Task 13 changes `store.observe` (one production caller, relay.py:391) and many tests call it directly. Plan names the existing tests that must keep passing.
- Task 5 renames two sweep detector names (`detect_asks` reaches 36 symbols); aliases keep behavior.
- UNVERIFIED items the plan marks itself: the Orca notice header text (Task 6), the `AskUserQuestion` result shape (Task 10), the sweep join field (Task 9), the read cap value (Task 11), the engine folder name (Task 11). Each has a "read first" instruction.
- Held, not delivered: WORKER-CONTRACT.md edits, live checks of requirements section 14.4, release flags (all stay False). The plan states this and prepares a patch artifact only (Task 25).
- No regression candidates (UC-1: no completed work).

## Structural / tech debt

- 26 tasks in 7 phases; Depends-on lines point only to lower task numbers except the implicit D1 case.
- Three test files carry tests for several tasks (`test_decision_store.py`, `test_decision_cursor.py`, `test_decision_rollup.py`); this is explicit in each task.
- `make lint` runs `lint-architecture` first; Task 4 and Task 24 add documents under the markdown lint.
- Touches code (src/superclaude/cli), tests (tests/), docs (docs/) and the distributable output style under src/superclaude/output-styles, so three domains.

## Recommendations

1. Fix D1 by moving the command registration into each owning task (Task 17 registers `repair`, Task 19 `outstanding`, Task 20 `answer`, Task 21 `decided`), and give each of those tasks the update of the pinned command-list test; edit plan lines 237 and 265.
2. Add a time-budget check and the `mirror_pending` token to Task 15 with one acceptance line (plan line 211).
3. Add one acceptance line to Task 20 for a damaged source hiding the ask (exit 3), and one line to Task 2 or the Constraints that tests never touch real owner approvals.

## Structural signals

S_scope 26 tasks. S_domains 3 (code, tests, docs). S_dev_density 0.314 (union). coverage_pct 1.00. coverage_pct_union 0.686. coverage_degraded parsed-sparse.

## Self-assessed confidence (before blind calibration)

Citation grounding 0.85, coverage 0.70, classification clarity 0.80, risk surface 0.80, actionability 0.85.
