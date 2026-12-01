# Refactoring Plan

## Overview

- Base variant: Variant 2 (`variant-2-original.md`, reviewer 2 card, qa persona, opus class); score 0.8970 against 0.7622
- Incorporated variants: Variant 1 (`variant-1-original.md`) for C-004, the overall verdict, the grade labels, the withdrawn and not-required findings, and the docs-write note; the debate record (`round1-advocate-*.md`, `round2-advocate-*.md`, `consensus-after-round2.md`); the invariant probe (`invariant-probe.md`)
- Planned changes: 9
- Overall risk: Low to Medium. Every change rewrites a grade label, adds a row copied from a source card, or adds a section; no change adds a new claim or a new citation. The executor must not invent evidence.
- Output: the merged review card for the reflect run, `../merged-output.md` (one folder above this one), plus `merge-log.md` here.

## Planned Changes

### Change #1: Re-grade the settled rows of the base table
- Source: `consensus-after-round2.md` (final grades) and debate files
- Target: base `## Findings` rows 1, 5, 6, 13, 14
- Approach: replace
- Rationale: C-001 final Blocking (Decision) (R1 and V1 label; round 1 and round 2 agreement, confidence 90 to 99); X-001 final Blocking (Missing) (both advocates, round 2); C-003 stays Blocking (Missing) narrowed to the missing proposal version and the missing place where Clay records approval, and the row must add that plan line 19 already says "approval recorded" (`round2-advocate-1.md`, C-003); C-016 (row 13) Medium to Blocking (Missing) (both advocates, round 2); C-017 (row 14) Medium to Blocking (Decision) (both advocates, round 2)
- Risk: Low

### Change #2: Remove the withdrawn finding
- Source: `round2-advocate-2.md` (C-014 withdrawn at 75 percent confidence), `round1-advocate-1.md`
- Target: base row 11 (edit history fetched, unused)
- Approach: remove from the findings table; list it in a `## Withdrawn or not required` section with the reason (R:169 requires paging through edits; R:159 says the last edit holds the hours text)
- Risk: Low

### Change #3: Add the clock-start finding from Variant 1
- Source: Variant 1 finding 8 (C-004), with the probe's sufficiency note INV-004
- Target: a new Blocking (Missing) row in `## Findings`
- Approach: insert (copy V1's wording, location and evidence cells; keep its evidence quotes exactly; add one sentence from INV-004 that the fix must move start resolution after Task 7 and recompute `elapsed_hours` and `pre-claim`)
- Risk: Low

### Change #4: Add the test-location finding at its settled grade
- Source: Variant 1 finding 5 and the base card's confirmed T1 F6, settled as X-002 Medium
- Target: a new Medium row in `## Findings`
- Approach: insert (location `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:20`; evidence S:201 "`tests/estimate/` fixtures" against P:21 "`make test` does not collect them" and the base card's note that `uv run pytest .dev/estimation/tools -q` collects the tests; fix: list the departure as a decision for Clay)
- Risk: Low

### Change #5: Add the docs-write note
- Source: Variant 1 confirmed T1 F8 (C-018, Note) and probe finding INV-001 (b)
- Target: a new Note row
- Approach: insert (state that reflect's Wave 5 write to a tracked `docs/memory/reflect/` file is a tracked-file change that a list of untracked files cannot cover, so the Task 14 check needs an explicit allowance or the file must be kept out of the diff)
- Risk: Low

### Change #6: Add an overall verdict and the final grade table
- Source: Variant 1's verdict section (S-002) and `consensus-after-round2.md`
- Target: a new first section `## Verdict` and a section `## Debate outcome`
- Approach: insert (verdict FAIL; 9 Blocking, 9 Medium, 1 Note; the table of the 27 debated points with the agreed grade; the convergence status BLOCKED_BY_INVARIANTS)
- Risk: Low

### Change #7: Add the unaddressed invariant findings as a separate section
- Source: `invariant-probe.md`
- Target: a new section `## Invariant probe findings (not debated)`
- Approach: insert (one row per INV-001 to INV-015, with category, severity, status and evidence copied from `invariant-probe.md`; INV-016 listed as the one ADDRESSED entry; state that these were not debated and that the orchestrator verified the premises of INV-002, INV-012 and INV-013)
- Risk: Medium (long rows; copy, do not paraphrase the evidence)

### Change #8: Update the confirmed-findings section
- Source: base card section `## Confirmed T1 findings` and the consensus
- Target: that section
- Approach: replace with final dispositions of T1 F1 to F8: F1 Blocking (Decision); F2 Blocking (Missing); F3 Medium; F4 Medium; F5 not a defect (resume is not required by R:169 or R:541); F6 Medium; F7 Medium; F8 Note
- Risk: Low

### Change #9: Keep the base coverage verdict and notes, correct the matrix section
- Source: base `## Coverage verdict` and `## Notes`, Variant 1's coverage verdict (agrees on INF-009, 013, 035, 053, 054, 055)
- Target: those sections
- Approach: keep as is; change the INF-037 line to say the table rebuild-twice test is absent (Blocking, M-02); change the INF-003 and INF-038 lines to say the missing items are the proposal version and the place where approval is recorded
- Risk: Low

## Changes NOT Being Made

| Diff point | Non-base approach | Why not |
|---|---|---|
| C-014 | Base row 11 (edit history unused) kept as Medium | withdrawn in round 2 by its own advocate |
| X-002 | Variant 1's Blocking (Missing) for the test location | withdrawn by its advocate: the tests exist and are collected; Medium |
| X-003 | Base card's resume finding (confirmed T1 F5 as Medium) | settled as not a defect: R:169 and R:541 require bounded retries and abort only |
| C-019 | Variant 1's note on a fuller matrix walk | settled as not a defect |
| S-001 | Any change to the number of findings | descriptive only |

## Risk Summary

| Change | Risk | Impact | Rollback |
|---|---|---|---|
| #1 to #6, #8, #9 | Low | grade labels and text move; no citation is new | restore from `variant-2-original.md` |
| #7 | Medium | a long section; a paraphrase could break a quote that the evidence validator re-reads | copy cells from `invariant-probe.md` verbatim |

## Review Status

Auto-approved (non-interactive run), 2026-11-29T00:15:00Z.
