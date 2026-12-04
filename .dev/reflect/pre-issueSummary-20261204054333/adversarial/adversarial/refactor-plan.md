# Refactoring Plan

## Overview
- Base: Variant 1 (`variant-1-original.md`, reviewer 1)
- Incorporated: Variant 2 (`variant-2-original.md`), debate outcomes, invariant probe
- Planned changes: 9; changes not made: 3; overall risk: Low (card text only, no code)
- Output: `merged-card.yaml` in this folder, in the same card shape as the inputs, with the verdict set from the merged grades

## Planned Changes

| # | Change | Source | Target | Rationale | Risk |
|---|--------|--------|--------|-----------|------|
| 1 | Raise A5 (Task 13 staging) from Medium to Blocking (Decision); fold in Q3: the plan line 171 path list must also admit `.dev/tasks/` and the package is untracked and written to during the run | Variant 2 Q3, debate C-002 and X-001 | A5 | Both advocates agree after Round 2 (Variant 1 conceded); the fix changes a required action and an acceptance check | Low |
| 2 | Add Q2 as a Blocking (Decision) finding: Tasks 10 and 11 claim a six-round execution case fails if the cap stays 5, but only the parser reads the cap (`fsm.py:136`) and `run_skill` gates on `config.max_rounds` (`fsm.py:1136`); Task 9 is the parser-cap check | Variant 2 Q2, debate C-005 and X-003 | new finding after A3 | 97 percent agreement, verified by the judge by re-reading fsm.py:1099-1141 | Low |
| 3 | Lower A1 from Blocking (Missing) to Medium; remedy: one hand-off line saying who submits the feature PR after the plan, plus a coverage row for `source.md:11`'s sentence (Variant 2's X-002) | debate C-001, X-002 | A1 | the launch prompt assigns commit, push and `/sc:pr-submit` after the plan (`launch-prompt.md:13-20`) | Low |
| 4 | Keep A2 at Blocking (Missing), keep `inferred: true` for the precedence step; add the narrowing both advocates accepted: the check must establish which copy the session loads before the run | Variant 1 A2, debate C-003 | A2 | 90 percent agreement | Low |
| 5 | Keep A3 at Blocking (Decision) with Variant 2's wording: require four attributable landed records marked `kind: fix`, `round_counter == 4`, no budget override, clean or default-budget end, else blocked | Variant 1 A3, debate C-004 | A3 | 88 percent agreement | Low |
| 6 | Lower A4 from Medium to Note (fixture has 3 cycles; Task 10 says "where it fits"); add the fault-finder's count: at least 4 residual re-reviews | debate C-006, INV-004 | A4 | both advocates agree on Note | Low |
| 7 | Add INV-008 as a Medium finding: the session output style caps a review loop at 2 fix cycles unless the protocol states its own severity model; the pr-submit skill does not say so, so a live run under that style may stop at two rounds | invariant probe | new finding | independent fault-finder, evidence `pragmatic.md:243-245` | Low |
| 8 | Add INV-009 as a Medium finding: Task 14 must require staged findings to be in the diff and Medium or above after re-grading, or the run can end report-only and be marked blocked | invariant probe | new finding | `severity_router.py` and `fsm.py:485` | Low |
| 9 | Add INV-002 as a Note (run log does not store `max_rounds`, so a resumed run takes the new default) | invariant probe | new Note | Low severity | Low |

## Changes NOT Being Made

| Diff point | Non-base approach | Rationale |
|---|---|---|
| S-001 | Variant 2's three-finding shape as the base | The cards are complementary; Variant 1 is the base because it carries five of six merged findings (base-selection.md) |
| C-002 | Keep A5 at Medium | Conceded by Variant 1 in Round 2; Blocking (Decision) is the rubric grade |
| C-001 | Keep A1 / Q1 at Blocking (Missing) | Both advocates settled on Medium after reading the launch files |

## Review Status
Auto-approved (non-interactive run).
