# Refactoring Plan (merge of the three reviewer cards)

## Overview

- Base: variant 3. Incorporated: variants 1 and 2 and the Round 2.5 invariant findings.
- Changes planned: 10 blocking merged findings (B-1 to B-10), 10 Medium (M-1 to M-10), 8 Notes (N-1 to N-8). Full text, grades and evidence: `../merged-verdict.yaml`.
- Overall risk: Low (the merged output is a findings list; nothing is executed).

## Planned Changes

Each merged finding carries its source variant and debate evidence in `../merged-verdict.yaml` (fields `sources`, `diff_points`, `evidence`). Integration approach: append (findings are added, none replaces another); duplicates across cards were merged by diff point: C-001 (three cards) into B-1, C-002 (two cards) into B-2, C-003 into B-3, C-006 into B-6, the six HIGH invariants into B-1, B-5, B-9, B-10.

## Changes NOT Being Made

- C-007 (turn-end test wording), C-009 (empty refusal clause) and C-014 (fixture branch string) stay Notes: the debate found no named decision or required behaviour resting on them.
- C-015 (coverage-matrix omission) is not carried as a plan finding: its author withdrew it.
- C-017 stays Medium, not Blocking: the design contradicts itself on `--status` reports and the request does not list them.
- C-010 stays Blocking (Missing), not Medium: Plan:276 incorporates section 7.1 by reference but its closed list and its test list (Plan:280) omit the case, and Design:884 requires one case per rule.

## Risk Summary

- B-4 (move ruling) is the one finding whose grade depends on a ruling by a person, not on evidence; the merged verdict says so.
- B-1 and B-9 interlock (ordering and staleness); fixing one without the other leaves the review stale.

## Review Status

auto-approved (non-interactive run).
