# Refactoring Plan (Step 4)

## Overview

- Base variant: variant-2-original.md (Reviewer 2, qa, opus class)
- Incorporated: variant-1-original.md (Reviewer 1, analyzer, haiku class), debate Round 2 outcomes, Round 2.5 invariant probe findings (INV-001 to INV-011)
- Output: `merged-output.md` in the folder above this one (`reflect/adversarial/merged-output.md`), a single merged findings list with final grades
- Risk: low (additive; the cards review disjoint slices, so there are no competing statements to overwrite)
- Approval: auto-approved (non-interactive)

## Planned Changes

| # | Change | Source | Target in base | Rationale (debate evidence) | Risk |
|---|---|---|---|---|---|
| 1 | Add R1-1 (Q3 gate) and merge it with R2-F6 first half; keep R2-F6's claim that line 116 is false; add INV-001: with Q3 = No the lifecycle word has no producer, so Tasks 10 to 16 that export or show it need the Q3 gate or a fallback. Final grade Blocking | V1 R1-1, V2 F6, probe INV-001 | after R2-F6 | Round 1 and 2: both advocates 99 and 95 confidence; probe found the downstream condition | Low |
| 2 | Narrow R2-F6: keep only the Q3 half as Blocking; the Q4 half becomes the Note on plan line 26 wording | Round 2: advocate 2 conceded; advocate 1 final Note | R2-F6 | Both advocates agree | Low |
| 3 | Add R1-2 (branch header is the whole header, `probes.py:608-649`); Blocking (Missing); verified by orchestrator and both advocates | V1 R1-2 | new finding | verified in code | Low |
| 4 | Add R1-3 narrowed: null applies to worktree-dependent facts (path, branch, origin, issue link) only; dimensions, summary and source tags stay; Blocking (Decision) | V1 R1-3 | new finding | advocate 1 conceded the summary half | Low |
| 5 | Add R1-4: no test feeds new JSON through the relay's successful read path (design V-15); `tests/sweep/test_asks.py` tests transcript extraction; Blocking (Missing) | V1 R1-4 | new finding | verified by the calibrator and advocate 2 | Low |
| 6 | Keep R2-F1, F2, F3, F4, F5 as Blocking; add the skew-edge refinements from the probe (INV-003 skew read is not a good read; INV-004 recompute age on every cycle when the read is skipped) to F1 | V2, probe | R2-F1 | Round 1 agreement; probe | Low |
| 7 | Make the Q7 gate (Tasks 13 and 14) a Blocking (Missing) finding; remove "Q7 half weak" argument; keep the unrecorded owner answers (plan 24, 28, 116, 198) as Medium with the INV-011 rule: a conflict between recorded answers means stop | V2 F7, V1 advocate Round 2, probe INV-011 | R2-F7 | Round 2 both advocates final | Low |
| 8 | Set R2-F8 to Medium and change the proposed fix to "Task 16 depends on Task 14 only"; add the reason (Task 15 can end as a stop report, INV-002) | V2 F8, probe INV-002 | R2-F8 | probe, plan lines 28, 213, 217 | Low |
| 9 | R2-F9 to Note; F13 Medium; F16 Medium (advocate 2: `bad_rows` is an interface field); keep F11 Medium; F12 Medium; F10 Medium; F14 and F15 Note | V2, Round 1 concessions | grades | Round 1 | Low |
| 10 | Add probe findings INV-005 to INV-008 and INV-006 as Medium (scope-match wording on a failed read; export forbidden-list must also name `policy`, `safe_to_close.reason`, `summary`, `branch`, links; size limit fixture must include person rows, asks and `detail`; handling of `row_id` values that do not start with `orca:`) | probe | new Medium findings | probe, UNADDRESSED in the plan | Low |
| 11 | Add INV-009 (Task 12 numbered before Task 13 while depending on it) and INV-010 (Tasks 9 and 14 unread by both cards; Task 13 does not depend on Task 9 though V-13 limits the "same facts" claim) as Note | probe | Notes | probe | Low |

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base approach stands |
|---|---|---|
| C-011 (Q4 gate on Tasks 11, 13, 16) | Variant 2's Round 1 Blocking grade | Advocate 2 conceded: the design builds the limit path before Q4 is answered (design 228 to 229) |
| C-010 first half grade | Advocate 1: unrecorded owner answers Blocking | Advocate 1 could not verify the owner history; plan line 24 already flags the conflict; Medium stands |
| R1 table label "MEDIUM" next to "Blocking" | Reviewer 1's reply table | The reviewer's own text grades each finding Blocking by a named test; the saved card has no MEDIUM label |
| INV-001 as a separate finding | probe | Merged into change 1 (same cause as the Q3 gate) |

## Risk Summary

Additive merge of two disjoint-slice cards. Rollback: the two variant files and this plan are kept; the merge can be redone from them.

## Review Status

auto-approved (non-interactive)
