# Diff Analysis: reviewer-card Comparison (pre-execution plan review)

## Metadata
- Generated: 2026-12-12T02:36:00Z
- Variants compared: 2 (Variant A = variant-1-original.md, reviewer 1, analyzer, haiku class; Variant B = variant-2-original.md, reviewer 2, qa, opus class)
- Total differences found: 12 (structural 2, content 7, contradictions 1, unique 5 listed separately, shared assumptions promoted 2)
- Categories: structural (2), content (7), contradictions (1), unique (5), shared assumptions (3 surfaced, 2 promoted)
- Focus areas: correctness, coverage, deviation-classification
- Subject under review: plan `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/TASK-WF-designSpec-20261212-022207.md` against spec `.dev/tasks/to-do/TASK-WF-designSpec-20261212-022207/source.md`

## Structural Differences

| # | Area | Variant A | Variant B | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Grade spread of findings | 3 findings, all graded `blocking`; no medium or note tier | 6 findings: 2 `blocking`, 3 `medium`, 1 `note` | Low |
| S-002 | Card formatting | folded `>-` scalars for claim, consequence and checked | inline double-quoted strings | Low |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Tasks 3 and 4 run `test_confirmation_channels.py` before Task 7 updates `CHANNELS[2]` (A F1, B F1) | Blocking `unpassable-check`; remedy: update the date pin alongside Task 1, or change task boundaries and checks | Blocking `unpassable-check`; names the failing test functions; remedy: move the `CHANNELS[2]` edit into Task 1, or drop the test from the criteria of Tasks 3 and 4 | Low |
| C-002 | Task 2 allows the settlement paragraph at the end of item 4, while its criterion says items 1 and 4 are unchanged (A F2, B F2) | Blocking `contradiction`; remedy: fix the placement or allow it in the criterion | Blocking `contradiction`; remedy: remove the fallback or loosen the item-4 criterion | Low |
| C-003 | Architecture reference lines 892 and 899 restate the freeze-lifting and failure routing that Task 2 changes, while Task 6 says every other line of the file is unchanged | Blocking `contradiction` (A F3): Task 6 must update those lines and its unchanged-lines criterion | Not raised; B states the architecture fragments it checked are only :719, :720, :725, :888 | Medium |
| C-004 | Verification breadth | Not raised | Medium `missing-requirement` (B F3): the spec asks for the wider `tests/skills/` run and no task runs it | Medium |
| C-005 | PR notes and the `Refs`-not-`Fixes` rule | Not raised | Medium `missing-requirement` (B F4): spec section 7 and decision (d) have no owning task or constraint | Medium |
| C-006 | Completeness of the Task 7 pins | Not raised | Medium `other` (B F5): `never counts` already appears at WC-3 line 62; the Relay limit's own exclusions and E6's sentence are unpinned | Medium |
| C-007 | Reading of the coverage matrix | Not raised | Note (B F6): REQ-1 and REQ-14 are references to an upstream document; INF-011 and INF-025 are delivered by Tasks 3, 4, 5, 7 | Low |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is the plan complete for the doc surface Task 2 changes? | A F3: the architecture reference would still require a matching ledger state before lifting a freeze (line 892) and still send the person to their own session on every failed check (line 899), contradicting the new relay route | B `checked`: the architecture fragments exist verbatim and "the issue criterion is met in substance once F1 and F2 are fixed"; B never reads lines 892 or 899 | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | A | Architecture reference lines 892 and 899 go stale after Task 2 (C-003) | Medium |
| U-002 | B | Wider `tests/skills/` run is missing from the verification (C-004) | Medium |
| U-003 | B | PR content and the `Refs #1078` rule are owned by no task (C-005) | Medium |
| U-004 | B | Task 7 pins miss the Relay limit's own exclusions and E6's sentence (C-006) | High |
| U-005 | B | Coverage-matrix reading: REQ-1 and REQ-14 are upstream references (C-007) | Low |

## Shared Assumptions

| # | Assumption | Source Agreement | Classification | Promoted |
|---|------------|------------------|----------------|----------|
| A-001 | Tasks run in numeric order and each task's acceptance criteria are checked when that task finishes; only Task 7 declares `Depends on`, so the order is implicit. If criteria were checked only at the end of the plan, C-001 would not occur. | C-001, C-002 | UNSTATED | Yes |
| A-002 | The live tree at HEAD 8ba750f63 is the baseline the edits will meet; `origin/integration` has moved on and the "replace this fragment" anchors could drift after the rebase the project rules require before the pull request. | C-001 to C-003 (both cite live lines) | UNSTATED | Yes |
| A-003 | A failed acceptance criterion stops `/sc:implement` at that task, so a criterion that cannot pass is a defect of the plan. | C-001 | STATED (B F1 consumer; A F1 consequence) | No |

## Summary
- Total structural differences: 2
- Total content differences: 7
- Total contradictions: 1
- Total unique contributions: 5
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: none High among differences; U-004 is the highest-value unique contribution
- Debate points (denominator): S 2 + C 7 + X 1 + A 2 = 12
