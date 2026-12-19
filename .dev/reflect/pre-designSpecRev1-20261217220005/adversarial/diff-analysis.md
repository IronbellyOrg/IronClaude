# Diff Analysis: Reviewer Card Comparison (reflect pre-review of the regenerated issue 989 workflow plan)

## Metadata
- Generated: 2026-12-17
- Variants compared: 3 (Variant A = reviewer-1 card, analyzer; Variant B = reviewer-2 card, qa; Variant C = reviewer-3 card, refactorer). Mapping: A = `variant-1-original.md`, B = `variant-2-original.md`, C = `variant-3-original.md`. Not blind.
- Subject judged: the plan `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md` against `source.md` (same folder; section 14 is Revision 1). It replaces a plan whose review (`.dev/reflect/pre-designSpec-20261217205647/adversarial/merged-output.md`) had 8 blocking findings. All three cards found the 17 earlier fixes present.
- Total differences found: 25 (20 convergence diff points plus 5 unique contributions)
- Categories: structural (2), content (14), contradictions (3), unique (5), promoted shared assumptions (1)
- Taxonomy levels across S, C, X, A: L1 4, L2 12, L3 4
- Checks made while writing this file (read-only): plan lines 43, 48, 57, 217, 231, 244, 249, 251, 287, 294; source.md lines 173, 204, 333; merged-requirements.md lines 402 to 409.
- Focus areas passed: correctness, coverage, deviation-classification.

## Structural Differences
Level key: L1 surface, L2 structural, L3 state-mechanics.

| # | Area | Variant A | Variant B | Variant C | Severity | Level |
|---|------|-----------|-----------|-----------|----------|-------|
| S-001 | Card organization | `deviations` list plus a `fixes_checked` section (one line per earlier blocking finding) | `gaps` rows (delivered or gap) plus `acceptance_issues` | `deviations` list only | Medium | L2 |
| S-002 | Classification vocabulary | Drift, Necessary deviation | none; status gap or delivered | Drift for every item | Low | L1 |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Variant C Approach | Severity | Level |
|---|-------|--------------------|--------------------|--------------------|----------|-------|
| C-001 | Task 17 calls `retire_copy` but no task creates it (plan:244, plan:217; source.md:121 lists it) | Medium (R1-2); also says copy_mirror's `mirror_pending` skip would make retire-copy exit 2 forever | Not raised | Medium (R3-1) | High | L2 |
| C-002 | `--annotate` runs after the removal, when the worktree source is gone (plan:244; Task 3 says a gone source with a mirror is missing evidence) | Medium (R1-3): annotate must read from the mirror | Not raised | Medium (R3-2): split into two calls, state what a confirmed removal is | Medium | L3 |
| C-003 | The retire-copy hook sits before `remove_worktree`, whose save, terminal-close and re-check steps run later; a tick can append in that window (scripts/worktree_cleanup.py:4143-4220, 4370-4379) | Not raised | Not raised | Medium (R3-3): move into `remove_worktree` or run twice | Medium | L3 |
| C-004 | The `repair` acceptance line "runs and exits 0, 2 or 3" (plan:251) against Revision 1 "checks exit 0, 2 and 3" (source.md:333) | Medium (R1-4) | Blocking, Decision (A02) | Not raised | Medium | L2 |
| C-005 | No check shows `mirror_pending` and `mirror_diverged` reach `reason` and `ledger_reasons` (Task 15 produces them, Task 12 cannot test them) | Medium (R1-5) | Not raised | Medium (R3-5) | Medium | L3 |
| C-006 | Task 15 says the reserve is 'a constant stated in the task' but states no value | Note (R1-7) | Not raised | Medium (R3-4) | Low | L1 |
| C-007 | Task 20 acceptance says 'no Orca call, no git call' (plan:294) while the task requires `coordinator_checkout()`, which runs `git worktree list` (plan:287, 57) | Blocking, Decision (R1-1) | Not raised | Not raised | High | L2 |
| C-008 | No acceptance line checks that `not_coordinator_transcript` is listed in the help and in `docs/reference/decision-ledger.md` (plan:287, 292-296) | Medium (R1-6) | Not raised | Not raised | Medium | L2 |
| C-009 | Task 14 makes `relay.send` call a lookup in `decision_ingest.py`, which itself reuses `relay.own_project_asks`: an import cycle (plan:201, 137) | Not raised | Not raised | Medium (R3-6) | Medium | L2 |
| C-010 | Task 3 names test_callsite_static.py lines 101-111 but not the `misfits` branch at lines 61-62 | Not raised | Not raised | Note (R3-7) | Low | L2 |
| C-011 | Task 17 bundles a new CLI module, two commands, two pins, a docs table, a script hook and a subprocess test | Not raised | Not raised | Note (R3-8): split into 17a and 17b | Low | L2 |
| C-012 | source.md:173 says the coordinator sends any waiting Dispatch reply after recording and the answer never waits for Decide, scoring or mirroring; no task carries the coordinator-side step | Not raised | Blocking, Missing (C13) | Not raised | Medium | L2 |
| C-013 | Revision 1 says every task that follows from it carries the finding id in its text; several omit their labels | Not raised | Note (C25) | Not raised | Low | L1 |
| C-014 | Task 2 acceptance requires 'a torn first, interior and final line each produce the `torn_tail` flag'; the requirements and the task body limit that handling to a final fragment (merged-requirements.md:402-409; plan:43; source.md:204) | Not raised | Blocking, Decision (A01) | Not raised | High | L3 |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact | Level |
|---|-------------------|--------------------|--------------------|--------------------|--------|-------|
| X-001 | Grade of the loose `repair` exit acceptance | Medium; notes a strict reading would be Blocking (Missing) | Blocking (Decision) | Not raised | Medium | L2 |
| X-002 | Grade of the unstated mirror reserve | Note | Not raised | Medium | Low | L1 |
| X-003 | Is source.md:173 (send the waiting Dispatch reply) work the plan must carry, or coordinator behaviour that belongs to the held WORKER-CONTRACT edits of Task 25? | Not raised | Plan gap, Blocking | Not raised | Medium | L2 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | A | C-007: the 'no git call' acceptance contradicts Task 20's own checkout lookup | High |
| U-002 | C | C-003: the hook window before the removal | Medium |
| U-003 | C | C-009: the import cycle | Medium |
| U-004 | B | C-014: the torn-tail acceptance clause | High |
| U-005 | B | C-012: Dispatch reply sequence | Medium |

## Shared Assumptions

| # | Assumption | Source Agreement | Impact | Status | Level |
|---|------------|------------------|--------|--------|-------|
| A-001 | A defect carried unchanged from the superseded plan is in scope of this review (C-007 and C-014 were already in the old plan and were not found by the first review). | All three cards audit the whole plan, not only the changed lines | Decides whether carried-over defects count toward the blocking total | Promoted | L2 |
| (stated) | The first review's 17 fixes are present and the executor runs tasks in document order and ignores Depends-on lines (SKILL.md of sc-implement-protocol, lines 89, 97, 115). All three cards state it. | All three | Low | Not promoted (STATED) | L1 |

## Summary
- Total structural differences: 2
- Total content differences: 14
- Total contradictions: 3
- Total unique contributions: 5
- Total shared assumptions surfaced: 2 (UNSTATED: 1, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-007, C-014
