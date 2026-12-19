# Diff Analysis: Reviewer Card Comparison (reflect pre-review of the issue 989 workflow plan)

## Metadata
- Generated: 2026-12-17
- Variants compared: 3 (Variant A = reviewer-1 card, analyzer; Variant B = reviewer-2 card, qa; Variant C = reviewer-3 card, refactorer). Mapping to files: A = `variant-1-original.md`, B = `variant-2-original.md`, C = `variant-3-original.md`. Not blind: each card names the model it was launched on.
- Subject being judged: the plan `.dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md` against its spec `source.md` (same folder). The cards judge the plan; the debate judges which card's finding, grade and fix is right.
- Total differences found: 30 (22 convergence diff points plus 8 unique contributions)
- Categories: structural (2), content (14), contradictions (4), unique (8), promoted shared assumptions (2)
- Taxonomy levels across S, C, X, A: L1 4, L2 14, L3 4
- Checks made while writing this file (read-only, plan and spec): plan lines 20 to 23, 55, 144, 211, 224, 237, 244, 265, 276 to 278, 289, 306, 341 to 346; source.md lines 96, 145, 215, 224, 242, 256, 268, 277, 281.
- Focus areas passed: correctness, coverage, deviation-classification.

## Structural Differences
Level key: L1 surface (wording, naming, layout), L2 structural (component and interface shape), L3 state-mechanics (state, guard, boundary, invariant, concurrency, validation rule, transition).

| # | Area | Variant A | Variant B | Variant C | Severity | Level |
|---|------|-----------|-----------|-----------|----------|-------|
| S-001 | Card organization | `deviations` list only, each item with task, classification, grade, claim, citation, evidence, fix | `gaps` (one row per assigned unmatched requirement, status delivered or gap) plus `acceptance_issues` plus an `extraction_note` | `deviations` list only, same item fields as A | Medium | L2 |
| S-002 | Classification vocabulary | Necessary deviation, Drift | No classification field; status `gap` or `delivered` | Drift for every item (including the ones graded Missing) | Low | L1 |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Variant C Approach | Severity | Level |
|---|-------|--------------------|--------------------|--------------------|----------|-------|
| C-001 | Task 19 registers commands of Tasks 17, 20, 21 that do not exist yet (plan:265, 276, 289) | Blocking (F1); fix: split registration per owning task | Not raised; INF-019 marked delivered by Tasks 19, 20, 21 | Blocking (R3-1); same fix as A; cites `tests/asks/test_asks.py:748` | High | L2 |
| C-002 | No task creates the `asks repair` Click command (source.md:96, 145; plan:237) | Blocking, Missing (F2) | Not raised (INF-106 repair delivered by Task 17) | Not raised; R3-1 only says Task 17 lies outside Task 19's chain | High | L2 |
| C-003 | Task 15 has no remaining-time check and no `mirror_pending` token (source.md:215; plan:211) | Blocking, Missing (F3) | Blocking, Missing (INF-065) | Not raised | High | L3 |
| C-004 | Missing Depends-on lines and shared-file serialization (Tasks 10, 14, 17, 20, 21; source.md:281) | Medium (F4): Tasks 10, 20 need Task 8; Task 17 needs Task 15 | Blocking, Missing (INF-115): Tasks 20 and 21 both edit `decision_commands.py` | Medium (R3-5): adds Tasks 14, 21 | Medium | L2 |
| C-005 | Task 22 runs `make verify-sync` without `make sync-dev`; plan line 23 forbids touching `.claude/` | Not raised | Blocking, Missing (ACCEPTANCE-01) | Blocking, Missing (R3-4); cites `Makefile:328` | High | L2 |
| C-006 | Task 16 has `scripts/worktree_cleanup.py` call package code (`decision_store.retire_copy`); the script is standard-library only and runs under `uv run --no-project` | Not raised | Not raised | Blocking, Decision (R3-2); cites script lines 32, 37-56, tests conftest.py:27 | High | L2 |
| C-007 | Task 3 adds a git template but names only two of the engine pin tests; needs `-C <root>` form | Not raised | Not raised | Blocking, Missing (R3-3); cites `test_callsite_static.py:101-111`, `test_registry_modules.py:56-59`, `policy.py:24-26` | High | L3 |
| C-008 | Task 20: what an owner answer does when unrelated ledger damage exists (source.md:256) | Not raised | Blocking, Missing (INF-091) | Not raised | Medium | L3 |
| C-009 | Regression gate: design says after every package and at the end (source.md:268); plan line 20 says whole change | Not raised | Blocking, Decision (INF-098) | Not raised | Medium | L2 |
| C-010 | Test-isolation rule (temporary worktrees, private state, no real owner approvals; source.md:268) absent from the plan | Not raised | Blocking, Missing (INF-099) | Not raised | Medium | L3 |
| C-011 | Task 25 writes `./artifacts/worker-contract-patch.md` in the package; plan line 23 limits edits to `src/superclaude/`, `tests/`, `docs/`, `scripts/` | Not raised | Blocking, Decision (ACCEPTANCE-02) | Not raised | Medium | L2 |
| C-012 | Task 23 has no Depends-on line; design orders it after the outstanding command (source.md:277) | Not raised | Not raised | Medium (R3-6) | Medium | L2 |
| C-013 | Task 26 read-first list omits `observe/questions.py` and `observe/adapter.py`; risk of a second question-row model | Not raised | Not raised | Medium (R3-7), judgment call | Medium | L2 |
| C-014 | Wrong line range for Policy objects in Task 3 (`policy.py:22-36` should reach 70) | Not raised | Not raised | Note (R3-8) | Low | L1 |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact | Level |
|---|-------------------|--------------------|--------------------|--------------------|--------|-------|
| X-001 | Is the registration of the four commands in Task 19 a defect or delivered work? | Defect: forward reference (F1: "register ... the commands of Tasks 17, 20 and 21" with Task 19 depending only on Task 18) | Delivered: INF-019 "Register the four new commands on the existing asks group", evidence is the same sentence, tasks [19, 20, 21] | Defect (R3-1) | High | L2 |
| X-002 | Grade of the same topic: Tasks that edit one file without an order (shared-file serialization) | Medium (F4) | Blocking (INF-115) | Medium (R3-5) | Medium | L2 |
| X-003 | Intra-B: the card's own severity column says MEDIUM for findings whose text says Blocking (raw output rows 1, 2, 3, 5, 6, 7); the reviewer gave two different grades for one finding | n/a | Intra-B | n/a | Medium | L1 |
| X-004 | Intra-C: R3-4 and R3-6 cite `source.md:117` for facts that are at `source.md:277` (calibrator found it; fixed in the card file) | n/a | n/a | Intra-C | Low | L1 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | A | F2: the `asks repair` Click command has no owner task | High |
| U-002 | C | R3-2: Task 16 cannot import package code from a standard-library-only script | High |
| U-003 | C | R3-3: three engine pin tests and the `-C <root>` template are missing from Task 3 | High |
| U-004 | B | INF-091: owner answer must still work with unrelated damage | Medium |
| U-005 | B | INF-098 and INF-099: per-package regression gate and the test-isolation rule | Medium |
| U-006 | B | ACCEPTANCE-02: scope line versus Task 25's artifact | Medium |
| U-007 | B | Eight spans missing or dropped from the coverage extraction, each checked as delivered by the plan | Medium |
| U-008 | C | R3-7 and R3-8: Task 26 read list, Task 3 line range | Low |

## Shared Assumptions

| # | Assumption | Source Agreement | Impact | Status | Level |
|---|------------|------------------|--------|--------|-------|
| A-001 | `/sc:implement` honours the Depends-on lines and the task numbers as the only ordering (it is not known whether it runs strictly in numbered order or by dependency). R3 lists it as "not checked". | All three cards grade missing Depends-on lines as defects or ignore them, none read the executor | Decides whether F4, R3-5, R3-6, INF-115 can fail at run time or are only latent | Promoted | L2 |
| A-002 | A defect in the plan that the design (source.md) itself shares is a defect to fix in the plan only. The design's own WP5 and section 7 list the registration of all four commands in one place (source.md:96, 224, 276), so the plan inherited the structure. | A and C fix the plan; B treats the plan as delivering the design | Decides the fix target for C-001 and C-002 (plan edit or design edit) | Promoted | L2 |
| (stated) | The cards' line citations in the plan and design are current (no file changed during the review). Stated by C's `checked` list and re-verified by the calibrators. | All three | Low | Not promoted (STATED) | L1 |

## Summary
- Total structural differences: 2
- Total content differences: 14
- Total contradictions: 4
- Total unique contributions: 8
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, C-005, C-006, C-007, X-001
