# Diff Analysis: reviewer-card comparison (UC-1 plan review, issue 821 stage 2)

## Metadata

- Generated: 2026-12-22T18:57:00Z
- Variants compared: 2 (variant-1 = reviewer 1, haiku class, analyzer lens, calibrated C 0.84; variant-2 = reviewer 2, opus class, qa lens, calibrated C 0.76)
- Total differences found: 17
- Categories: structural (3), content (9), contradictions (3), unique (5), shared assumptions (3)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Findings count and grades | 5 findings, all Blocking (Decision, Safety, Safety, Missing, Decision) | 3 findings: 1 Blocking (Decision), 1 Medium, 1 Note | Medium |
| S-002 | Rulings on the Tier 1 card | Rules on 8 of 15 card findings (F-01, 03, 04, 05, 08, 10, 11, 14) | Rules on 8 of 15 card findings (F-02, 06, 07, 09, 12, 13, 15 and, through R2-F1, F-01) | Low |
| S-003 | Report form | verdict FAIL, sections Findings, Checked and sound, Disagreements | verdict FAIL, same sections, plus a note about the blocked message tool and a status table | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | Task 6 acceptance line "PR 1611 tests unchanged" cannot pass (card F-01) | R1-F1 Blocking (Decision) | R2-F1 Blocking (Decision) | Low (both agree) |
| C-002 | Order of Tasks 6 and 7: compaction is saved before the code that turns a row back (card F-03) | R1-F2 Blocking (Safety): a returning issue can start a second session between the two tasks | Silent; says "The Depends on chains are correct" | High |
| C-003 | Eviction clock counts from the old entry's `updated_at` (card F-04) | R1-F3 Blocking (Safety): a 400-day-old entry is compacted and evicted in one commit | Silent (cites plan:68, :85 only for R2-F2) | High |
| C-004 | Compacted claimed entry leaves the coordinator's list (card F-05) | R1-F4 Blocking (Missing): contradicts "coordinator can still find claimed work" | Silent | High |
| C-005 | Task 2 acceptance line 54 names `mark_retry_closed` on an issue that has only a row (new in variant 1) | R1-F5 Blocking (Decision): `mark_retry_closed` requires an `unknown` entry, so a row-only issue is refused (`record.py:787`) | Silent | Medium |
| C-006 | Schema pins that the bump to schema 4 breaks and Task 1 does not name (card F-02) | Silent | Confirms Medium, lists test_record.py lines | Medium |
| C-007 | Task 8 claimed tests may pass with no row (card F-06) | Silent | Confirms Medium | Medium |
| C-008 | Gate logs that Task 12 cites are produced by no task (card F-07) | Silent | Confirms Medium | Medium |
| C-009 | Task 10 "report row" holds only without a kept prompt line (card F-08) | Rejects: the named test covers an entry without evidence, a kept prompt is a different case | Silent | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is the Task 6 / Task 7 order a defect? | Blocking (Safety): "Task 6 starts saving compact rows before Task 7 teaches the launch check to read them" | "The `Depends on:` chains are correct." (plan:127 says Task 7 depends on Task 6) | High |
| X-002 | Does Task 11 / the design lines leave the old "only reset removes abandoned/unknown" rule standing (D-14)? | Not examined | R2-F2 Medium: the plan never says D-14 is replaced and Task 11 forbids editing the lines that state it; the calibrator found the label "D-14" absent from `issue-watcher.md:486` and `:125` and Task 11 extends the T-13 row | Medium |
| X-003 | Grade of the unowned-decision finding (card F-15) | Silent | Regrade to Medium: where the completion record lives is the owner's decision (`source.md:20`) | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | R1-F5: acceptance line of Task 2 asks for a transition the code refuses | High |
| U-002 | 1 | Launch-safety reading of F-03 and F-04 (second session between tasks, or after a short absence) | High |
| U-003 | 2 | R2-F3: Task 1's pytest list names `dispatch.py` but not `tests/issue_watch/test_dispatch.py` (Note) | Low |
| U-004 | 2 | R2-F2: D-14 / design-doc replacement gap and the check of the coverage matrix against the spec body | Medium |
| U-005 | 2 | Verified that the other PR 1611 cycle tests stay green and that `StoreDoc` keyword constructions in `test_discover.py:61` and `test_slo_helper.py:119` survive a defaulted field | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | Both reviewers assume the plan is judged against the design of the plan itself (compaction, rows, schema 4), and take the owner-reviewable defaults (30 days, 365 days, finished-evidence rule) as given | Both treat constants as the plan's design, neither asks whether the owner's decision already exists | A defect that depends on the constants (F-04, F-05) is graded under that assumption | UNSTATED |
| A-002 | Neither ran a test; every "fails" or "passes" claim comes from reading the code path against the test | Both end with "no commands ran" | Runtime claims (R1-F1, R2-F1) stay unverified until implement runs | STATED |
| A-003 | "Launch safety" (no second session for a claimed or exhausted issue) is the one property that outranks the other findings | Variant 1 names it, variant 2 grades Blocking only the unchangeable-test finding | Decides whether F-03 and F-04 are Blocking (Safety) or Medium | UNSTATED |

## Summary

- Total structural differences: 3
- Total content differences: 9
- Total contradictions: 3
- Total unique contributions: 5
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-002, C-003, C-004, X-001
