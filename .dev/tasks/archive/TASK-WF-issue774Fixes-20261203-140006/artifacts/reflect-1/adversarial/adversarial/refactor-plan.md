# Refactor Plan (merge of the three reviewer cards onto the base variant 3)

## Overview

- Base: variant 3 (`variant-3-original.md`)
- Incorporated variants: variant 1, variant 2
- Output to write: `merged-verdict.md` in this directory (the orchestrator writes `merged-verdict.yaml` from it)
- Approval: auto-approved (non-interactive)

## Planned Changes

Change 1. Re-key the base's findings to the diff point IDs of this debate: base finding 1 is C-102 (Blocking), base finding 2 is C-103 (Blocking), base finding 3 is C-104 (Medium), base finding 4 is C-105 (Medium), base finding 5 is C-101, base finding 6 is C-106 (Medium), base finding 7 is C-107 (Medium).

Change 2. Replace the grade of the base's finding 5 (C-101, Medium) with Blocking (Decision), taken from variant 1 finding 1 (claim and fix text), and record the dissent: advocate 3 and variant 3 graded it Medium because :87 and :196 gate L4 on a person. Debate 2 of 3 Blocking.

Change 3. Keep C-105, C-106 and C-107 at Medium (debate 2 of 3 Medium; advocate 2 graded them Note); add variant 1 finding 2 and finding 3 as the second source of C-107 and C-106.

Change 4. Add the Notes C-108 and C-109 (variant 2 findings 2 and 1), C-110 (all three cards confirm that the four prior blockers and the first review's Medium defects are fixed) and C-111 (variant 1 finding 5 and variant 3's "verified safe" notes, Task 2 and Task 3).

Change 5. Add a "Shared assumptions" section: A-101 REJECT, A-102 QUALIFY, from the debate transcript.

Change 6. Replace the base verdict with the merged verdict: FAIL; 3 Blocking (C-101, C-102, C-103), 4 Medium, 4 Note. Record that variant 2's PASS was rejected by all three advocates.

## Changes NOT Being Made

- Variant 3's Medium grade for C-101 is not adopted (dissent recorded).
- Variant 2's Note grades for C-105, C-106 and C-107 are not adopted (dissent recorded).
- Variant 1's claim that no restart-cap text exists outside WORKER-CONTRACT.md is not carried over; it is false (C-103).

## Risk Summary

Text edits to a findings list only.

## Review Status

Auto-approved.
