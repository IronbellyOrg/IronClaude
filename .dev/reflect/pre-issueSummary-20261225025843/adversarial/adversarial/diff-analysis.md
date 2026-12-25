# Diff Analysis: reviewer card comparison

## Metadata
- Generated: 2026-12-25T03:12:00Z
- Variants compared: 2 (Variant 1 = reviewer-1 card, analyzer; Variant 2 = reviewer-2 card, qa)
- Total differences found: 19
- Categories: structural (1), content (6), contradictions (3), unique (8), shared assumptions (1)
- Subject of both cards: the plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-025614/TASK-WF-issueSummary-20261225-025614.md` checked against `source.md` in the same folder. "Direction" = `.dev/issues/1368/coordinator-direction-20261225.md`.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|---|---|---|---|---|
| S-001 | Presentation of findings | One terse line per finding, grade in the line, no stated reason for each grade | One paragraph per finding with a named grade reason (Decision, Missing) and an explicit agree or disagree with each earlier Tier 1 finding | Low | L1 |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity | Level |
|---|---|---|---|---|---|
| C-001 | Plan stops where the direction says build | F1 blocking: plan lines 23-25 and 104 forbid checkout-changing commands and halt Task 5 | F2 blocking: same lines, quotes the direction sentence | Low (agree) | L2 |
| C-002 | Coverage of the two workspace requirements with no caller | F7 medium: new-workspace requirement has no task, test or handoff; Covers overstated | F1 blocking (Decision): correcting it changes whether the issue can be called delivered | Medium | L2 |
| C-003 | Forbidden-git-verb check on branch.py | F6 blocking: a word search will match the required state name not-a-checkout | F3 medium: no pattern is specified, a command-aware pattern could pass; unavoidable failure not established | Medium | L2 |
| C-004 | Fast-forward that git refuses | F5 blocking: no rule or test makes it report updated false; can exit 3 with no report | F4 blocking (Missing): untracked-file collision after the update path is chosen; no blocked result defined or tested | Low (agree) | L3 |
| C-005 | Guide test filter selects nothing | F12 note | F5 medium: no automated evidence for the guide edit | Low | L1 |
| C-006 | Two-file test restriction against Task 3's five-file run | not raised | F6 blocking (Decision): executor cannot run the named check while obeying the restriction | Medium | L2 |

## Contradictions

| # | Point of conflict | Variant 1 position | Variant 2 position | Impact |
|---|---|---|---|---|
| X-001 | Grade of the forbidden-verb check (C-003) | "blocking (unpassable check)" (F6) | "ambiguous, not inevitably impossible ... Medium" (F3) | Medium |
| X-002 | Grade of the overstated coverage (C-002) | medium (F7) | "Blocking (Decision)" (F1) | Medium |
| X-003 | Grade of the empty guide-test filter (C-005) | note (F12) | Medium (F5) | Low |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | 1 | F2 blocking (safety): a fast-forward overwrites ignored local files by default; needs the no-overwrite-ignore option | High |
| U-002 | 1 | F3 blocking: "update only when nothing is modified" blocks every update on the real checkout (8 modified files) | High |
| U-003 | 1 | F4 blocking (safety): no holding of the engine and ledger-job locks, no start check afterwards | High |
| U-004 | 1 | F8 medium: the recommended one-day wait before a merge commit is absent | Medium |
| U-005 | 1 | F9 medium: the refusal option under a "no" answer has no name, trusts the caller, has no test; F10 and F11 notes | Low |
| U-006 | 2 | F8 blocking (Decision): the status call can write index metadata, against the plan's no-index-change promise; existing suppression in src/superclaude/cli/sweep/probes.py:450-468 | High |
| U-007 | 2 | F7 note: the conditional "jobs need their own installed copy first" requirement is absent from coverage | Low |
| U-008 | 2 | Explicit rejection of the Tier 1 finding on a missing remote reference (exit 3 fallback is defined) | Low |

## Shared Assumptions

| # | Assumption | Source agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | [SHARED-ASSUMPTION] Building and testing a forward-only update command now creates no state change on the real Coordinator checkout and depends on neither unanswered owner question, because nothing calls it and tests use temporary repositories only (a guard and boundary assumption) | C-001 (both cards say build now) | High | UNSTATED, promoted, L3 |

Stated, not promoted: both cards say no command or test was run; both treat the direction file as the authority for what may be built now.

## Summary
- Total structural differences: 1
- Total content differences: 6
- Total contradictions: 3
- Total unique contributions: 8
- Total shared assumptions surfaced: 1 (UNSTATED: 1, STATED: 2 not promoted, CONTRADICTED: 0)
- Highest-severity items: U-001, U-002, U-003, U-006, A-001
- Debated diff points (denominator): S-001, C-001 to C-006, X-001 to X-003, A-001 = 11
- Similarity check: variants are not substantially identical (8 unique contributions, 3 grade contradictions); the debate runs.
