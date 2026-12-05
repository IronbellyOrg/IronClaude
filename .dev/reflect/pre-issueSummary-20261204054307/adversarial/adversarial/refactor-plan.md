# Refactoring Plan (Step 4)

## Overview

- Base variant: Variant 3 (opus:refactorer)
- Incorporated variants: Variant 1 (7 changes), Variant 2 (4 changes), invariant probe (9 findings)
- Review status: auto-approved (non-interactive)

## Planned Changes

| # | Source | Target in base | Rationale | Risk |
|---|--------|----------------|-----------|------|
| 1 | V1 F1 and the C-001 fixture evidence; V2 QA-2 | Merge into B1 and B2 (Task 6 findings) | Round 1 and 2 verified the 1 ms gap between the worker report and `dispatch.completedAt`; no admit time exists in any fixture | Low |
| 2 | V1 F2 (fuller fix) | Replace the C-002 text of V3 F5 with the full fix (exclude kept copies from folder, path and `under` fallbacks, and compare `kept_dispatch` in `_rule_finished`) | V3's own Round 2 plan correction 4 adopts it | Low |
| 3 | V2 QA-3 | New B4 (Task 5 parse check) replacing V3 F6 (Medium) | Three advocates held Blocking after Round 2 | Low |
| 4 | V1 F3 | Merge with V3 F7 as M1 | Same defect, same fix | Low |
| 5 | V1 F4 | M5 (guard-refused branch), graded Medium by the orchestrator | See merged-output.md grade note | Medium |
| 6 | V1 F7 | M8 | Only V1 found it; verified at report.py:177-187 | Low |
| 7 | V1 F5, F6 | M13 and N3 | Spelling of `source_path`; `.gitignore` test | Low |
| 8 | V2 QA-1 (reading of "writes no file") | M4 | Plan must state its reading; no acceptance check passes wrongly | Low |
| 9 | V2 QA-4 | N2 | Disposition of the routing line | Low |
| 10 | Probe INV-001 to INV-009 | M2, M9, M10, M11, M12, M13, M14, N4, M5 | Graded by consequence; the probe's HIGH label is information only | Medium |

## Changes NOT Being Made

| Diff point | Non-base approach | Why not |
|-----------|-------------------|---------|
| C-008 | V2 grade Blocking | Task 8's checks already allow exactly the files the sweep publishes under `.dev/sweeps/` (plan:132-136), so no acceptance check passes wrongly; the defect is wording |
| C-009 | V3 and V2 grade Blocking | The finished class in that corner comes from the existing guard-refused rule, not from the kept copy; plan:124 already names the exception; the same corner exists for originals today |
| C-010 | V2 grade Note | A child that was never admitted has no kept copy, so `--check` can never pass for it; the plan must say what to do, which is a real gap |
| S-002 | V2's "Drift" labels | Form only, not carried into the merged card |

## Risk Summary

- Highest risk: B1 (the slack value) because correcting it needs an owner value or an admit time that the repository does not hold.
- Rollback: the merged card is a review artifact; no repository file is changed by this step.

## Review Status

auto-approved
