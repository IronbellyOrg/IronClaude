# Refactoring Plan (Step 4, second review)

## Overview

- Base variant: variant-2-original.md (Reviewer 2, qa, opus class)
- Incorporated: variant-1-original.md, debate Round 2 outcomes, invariant probe INV-001 to INV-009
- Output: `reflect/adversarial/merged-output.md`; ids M2-01 onward (the first review used M-01 to M-26; this review uses M2- so the two never collide)
- Counts to produce: 6 Blocking, 9 Medium, 5 Note
- Approval: auto-approved (non-interactive); risk low (cards review disjoint slices)

## Planned Changes

| # | Change | Source | Final grade |
|---|---|---|---|
| 1 | M2-01: R1-01, Task 6 pairing of the JSON name with the report name (suffix-only `_publish` change cannot keep the pair after a failed JSON publish and a same-second run) | V1 R1-01, advocate 2 | Blocking (Decision) |
| 2 | M2-02: N2, the ask-relay line sits under Q5 and Q7 in Task 15 but the design ties it to the item-7 answer Q6 | V2 N2 | Blocking (Decision) |
| 3 | M2-03: N3, Task 11 criterion "not configured" cannot pass in Task 11; add INV-001: if the check moves to Task 13 it ships only in the held pull request, so fix together with M2-06 | V2 N3, probe INV-001 | Blocking (Decision) |
| 4 | M2-04: N4, Task 16 re-runs Task 17's tests before they exist (Task 14's forward reference is minor); add INV-003: keep a re-run of the existing `tests/observe/test_height_budget.py` after Task 16 adds its line | V2 N4, probe INV-003 | Blocking (Decision) |
| 5 | M2-05: N5, the failed-read criteria of Tasks 12 and 17 omit the note "no age limit set" required by `source.md:216` | V2 N5 | Blocking |
| 6 | M2-06: N10, the V-8 merge hold covers all of Task 13 and downstream work; the design limits V-8 to the join and ships with nothing joined if V-8 fails (`source.md:188,249`); no failure path in the plan | V2 N10, probe INV-001 | Blocking (Decision) |
| 7 | Medium M2-07 N6 (skewed read as last good), M2-08 N7 ("current scope root" has no source), M2-09 N8 (grep exception dropped), M2-10 N9 (Task 18 over-reaching dependency), M2-11 INV-002 (Task 7: config bytes do not reach `_worktree_state`; filter-blocked worktree has no branch or origin), M2-12 INV-004 (Task 13 exact-lines test fails after Tasks 15 and 16), M2-13 INV-005 (valid version-1 file whose rows lack `detail`, `dimensions`, `policy`, `safe_to_close`), M2-14 INV-006 (`scandir` entry count unbounded), M2-15 INV-008 (skipped read when the file is deleted or replaced) | V2, probe | Medium |
| 8 | Note M2-16 N1 (the `_meta` pointer in Task 15 is wrong; no leak follows), M2-17 N11 (no `observed_at` shape test), M2-18 N12 (Task 16 lacks the deliberate-wait statement), M2-19 INV-007 (Task 4 cites `test_fixtures.py` for `make_rows`; it is defined in `tests/observe/conftest.py:179`), M2-20 advisory (fixture mode may read the real `.dev/sweeps`) | V2, probe | Note |
| 9 | Prior-findings table: M-01, M-06, M-07, M-08 resolved (V1); M-02, M-03, M-04, M-05, M-09 resolved (V2); M-12 reported open by V2 and downgraded by the debate to the Note M2-16 | both cards, debate | |

## Changes NOT Being Made

| Diff point | Rejected approach | Why |
|---|---|---|
| N1 as Blocking | Variant 2's Round 1 grade | Advocate 2 conceded: a new `SnapshotMeta` field is never exported by itself; no acceptance check changes |
| R1-01 as Medium | Advocate 1's Round 1 grade | Advocate 1 conceded: a check the plan names (same-second matching pair) fails after a failed JSON publish |
| INV-001 and INV-002 as Blocking | Probe severity HIGH | Orchestrator grade by the rule: INV-001 is fix guidance for M2-03 and M2-06; INV-002 names no check or decision the plan rests on; both stay in `unaddressed_invariants` |

## Review Status

auto-approved (non-interactive)
