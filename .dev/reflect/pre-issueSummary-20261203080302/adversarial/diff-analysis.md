# Diff Analysis: plan-review card comparison

## Metadata
- Generated: 2026-12-03 (debate-orchestrator)
- Variants compared: 3
  - Variant 1 = reviewer-1 card (analyzer, sonnet class, calibrated confidence 0.77)
  - Variant 2 = reviewer-2 card (qa, haiku class, calibrated confidence 0.79, model identity unverified)
  - Variant 3 = reviewer-3 card (refactorer, opus class, calibrated confidence 0.84)
- Reviewed plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-075553/TASK-WF-issueSummary-20261203-075553.md ("plan:NN")
- Spec: source.md in the same folder ("source.md:NN")
- Earlier review: .dev/reflect/pre-issueSummary-20261203072554/merged-review-card.md (blockers M1 to M6)
- Focus: correctness, coverage, deviation-classification
- Total differences found: 19
- Categories: structural (2), content (11), contradictions (4), unique (see U table, informative only), shared assumptions (2)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Finding count and spread | 6 findings (3 Medium, 3 Note), no Blocking | 2 findings, both Blocking | 10 findings (2 Blocking, 5 Medium, 3 Note) | Medium |
| S-002 | Blocking reason labels | none (no Blocking) | "Blocking (Decision)", "Blocking (Missing)" | "Blocking (Decision)", "Blocking (Safety, loses paid-run evidence)" | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | Task 1 case-fold acceptance claim untested (plan:36) | F1 Medium | not raised (M3 resolved) | F10 Note | Medium |
| C-002 | Task 7 overrides left exported break the default budget tests (test_budget.py) | F3 Medium | lead L3 rejected ("call-time overrides fit the callers") | F6 Medium | Medium |
| C-003 | Task 6 acceptance names a test of `delivered_within_limit`'s failure text that no task lists (plan:101,105) | F5 Note (feasibility: needs a stub suite) | not raised | F7 Medium | Medium |
| C-004 | Task 2 boundary rule rejects `timeout 600 sleep 540` (plan:44; source.md:44 names a `timeout` wrapper) | not raised (Task 2 boundary rule checked sound) | not raised (card raises no Task 2 defect) | F4 Medium | High |
| C-005 | No bound on paid reruns / no escalation (plan:123) | not raised | not raised | F5 Medium | Medium |
| C-006 | Task 2 acceptance "same arguments" vs Task 3 new needle (plan:50 vs plan:60) | F4 Note | not raised | not raised | Low |
| C-007 | Task 3 size | F6 Note, consequence none | L1 rejected | L1 rejected | Low |
| C-008 | Results row: final result vs first attempt (plan:126) | not raised | not raised | F8 Note | Low |
| C-009 | `BudgetStop` messages print module constants under overrides (budget.py:147,156,160) | not raised | not raised | F9 Note | Low |
| C-010 | M6 status detail | resolved | resolved | resolved, with wording ambiguity and a missing attempt bound (F5, F8) | Low |
| C-011 | Requirement coverage statement | coverage complete | matrix lacks explicit rows for preservation requirements (source.md:31), supplied by phase structure | coverage not challenged | Low |

## Contradictions

| # | Point of Conflict | Variant 1 | Variant 2 | Variant 3 | Impact |
|---|-------------------|-----------|-----------|-----------|--------|
| X-001 | Earlier blocker M2 (sleep sizing: plan:60 "540 (longer than 300 s plus the worker lag plus the 120 s margin)" against 300 + 231 + 120 = 651) | M2 resolved; F2 Medium: typical lag passes 60-90 percent, a lag over about 100 s fails by chance; ask whether a margin-only C5 FAIL is rerun | M2 OPEN; F1 Blocking (Decision): the numerical justification is false, 651 exceeds the 600 s Bash timeout; switch to the spec's alternative (start the sleep after the marker ask) or a valid bounded schedule | M2 resolved; F3 Medium: the reasoning is false and omits the automation delay, but 540 cannot grow much (600 s delivery limit), so the decision stays; Task 8 should classify a margin FAIL as a design limit | High |
| X-002 | Where the two-condition busy judgment lives (plan:62,64,67) | M1 resolved; Task 3 checked sound | M1 resolved | F1 Blocking (Decision): the judgment is inline in a paid-only test (pytestmark paid_real), so the five free unit tests cannot report "not busy"; make it a pure helper in timing.py | High |
| X-003 | Rerun overwrites earlier paid-run evidence at fixed names (plan:123; harness.py:280,553,561) | not raised; lead L4 rejected on another ground (plan path known; harness.py:250 creates the folder) | not raised | F2 Blocking (Safety): following the plan loses the evidence behind an OPEN BLOCKER row and per-attempt totals | High |
| X-004 | Busy-window evidence not recorded when `delivered_within_limit` raises first (plan:62,69,127) | M1 resolved, not raised | F2 Blocking (Missing): an allowed recorded FAIL cannot meet the notes requirement | M1 resolved, not raised | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 3 | Judgment-as-helper (X-002) | High |
| U-002 | 3 | Evidence overwrite on rerun (X-003) | High |
| U-003 | 2 | Failure-path evidence (X-004) | High |
| U-004 | 3 | `timeout` wrapper rejected by the boundary rule (C-004) | Medium |
| U-005 | 3 | Rerun attempt bound (C-005) | Medium |
| U-006 | 1 | Task 2 / Task 3 "same arguments" wording (C-006) | Low |
| U-007 | 3 | BudgetStop message constants (C-009) | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | All three treat the 600000 ms Bash timeout part of M2 as done (plan:60) | The coordinator model will actually pass the 600000 ms timeout to the Bash tool when told so in the typed prompt; if it does not, the tool's default limit (not shown in the repo) can end the sleep early and C5 fails as "not busy" | UNSTATED | Yes |
| A-002 | All three accept M1's comparison of `delivered_at` with transcript times (plan:62) | `delivered_at` (relay host clock, second resolution, store.py:197, commands.py:18-19,52) and the coordinator transcript timestamps share one clock and can be compared directly; second truncation does not flip the "at or after the tool-use time" condition | UNSTATED | Yes |
| - | All three accept M4 resolved | The Task 7 overrides are exported in the pytest process of Task 8 | STATED (plan:123) | No |
| - | All three accept M5 resolved | `remove_net()` is the removal path | STATED (plan:128) | No |

Promoted shared-assumption points:

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | Coordinator passes the explicit Bash timeout | M2 timeout part treated as resolved by all | Medium (C5 false FAIL if the default limit cuts the sleep) | Open for debate |
| A-002 | Clock comparability of `delivered_at` and transcript times | M1 treated as resolved by all | Low | Open for debate |

## Summary
- Total structural differences: 2
- Total content differences: 11
- Total contradictions: 4
- Total unique contributions: 7 (informative; not in the convergence denominator)
- Total shared assumptions surfaced: 4 (UNSTATED: 2, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: X-001, X-002, X-003, X-004, C-004
- Convergence denominator: S 2 + C 11 + X 4 + A 2 = 19
- Similarity check: differences are well above 10 percent; the debate runs.
- Taxonomy tags: L3 (state/guard/boundary/timing): X-001, X-002, X-004, C-004, A-001, A-002; L2 (structure, procedure, tests): X-003, C-001, C-002, C-003, C-005, C-006, C-010, C-011, S-001; L1 (wording/form): C-007, C-008, C-009, S-002. All three levels are covered.
