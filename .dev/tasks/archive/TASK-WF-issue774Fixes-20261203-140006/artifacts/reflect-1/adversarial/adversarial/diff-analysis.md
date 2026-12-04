# Diff Analysis: reviewer-card comparison (regenerated issue 774 plan)

## Metadata

- Generated: 2026-12-03T14:09Z
- Variants compared: 3 (variant-1 = reviewer 1 analyzer, variant-2 = reviewer 2 qa, variant-3 = reviewer 3 refactorer)
- Mode: A (--compare), depth quick, focus correctness, coverage, deviation-classification
- Categories: structural (1), content (11), contradictions (3), unique (4), shared assumptions (2)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Card layout | Prior-blocker table plus findings | Findings plus adherence summary | Findings plus "verified safe" list | Low |

## Content Differences

B = Blocking, M = Medium, N = Note, - = not raised.

| # | Topic | V1 | V2 | V3 | Severity |
|---|-------|----|----|----|----------|
| C-101 | Task 1 keeps S3 (:159), S6 (:162) and the :199 "no worker_done" stall proof, which conflict with "an ended turn alone is never proof of death"; hunk limit forbids aligning them | B (Decision) | - | M | High |
| C-102 | Task 8's acceptance grep cannot match "always passes `--pipeline none`", so it passes with no edit | - | - | B (Decision) | High |
| C-103 | Task 5 omits the old restart cap in the architecture reference at :665, :864, :1748 | - | - | B (Decision) | High |
| C-104 | Task 16's pin range 443-447 is too wide; the :448 pin pins sentences at :199 | - | - | M | Medium |
| C-105 | Line 77 is pinned by `test_the_coordinator_section_does_not_require_a_person_opened_coordinator`; Task 2 has no keep-list | - | - | M | Medium |
| C-106 | "Positive Orca proof as the only trigger" could delete the person-directed L4 trigger (:196, :199) | M | - | M | Medium |
| C-107 | Task 1's `git diff` hunk check fails after Task 2 edits the same file | M | - | M (consumer-unknown) | Low |
| C-108 | Task 11 describes "pending questions" at requirements.md lines 105-106 that are not questions | - | N | - | Low |
| C-109 | Coverage matrix omits source.md:45 (restart boundary) | - | N | - | Low |
| C-110 | The four prior blockers and the Medium defects of the first review are fixed | N (yes) | yes | yes (15 of 15) | Low |
| C-111 | Task 3 edit points match the live text; Task 2 safe against test_brief.py | N | - | N (verified) | Low |

## Contradictions

| # | Point of conflict | V1 | V2 | V3 | Impact |
|---|-------------------|----|----|----|--------|
| X-101 | Grade of C-101 | Blocking | not raised | Medium | Medium |
| X-102 | Overall verdict | FAIL (1 blocker) | PASS with notes | FAIL (2 blockers) | High |
| X-103 | Is old restart-cap text left elsewhere? | "none outside WORKER-CONTRACT.md and .dev notes" [INFERRED] | not raised | yes, three lines in the architecture reference | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-101 | V3 | C-102 and C-103 (verified true by the orchestrator with Grep: `always passes \`--pipeline none\`` at sc-issue-claim-pipeline-flag.md:87; "1 per rolling 60 minutes and 2 per lineage" at the architecture reference :864) | High |
| U-102 | V3 | C-104 and C-105 (test pins) | Medium |
| U-103 | V1 | C-101 graded Blocking with the S3, S6 and WC-6 routing | High |
| U-104 | V2 | C-108 (Task 11 describes questions that are not there) | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-101 | The restart-cap text in WORKER-CONTRACT.md is the only place the plan needs to change for the owner's restart answer | V1 and V2 never looked outside the contract; V3 found three more lines | High: C-103 turns on it | UNSTATED, promoted (taxonomy L3: state, count) |
| A-102 | The acceptance greps and pins named in the plan match the live text they test | all three cards | High: C-102, C-104, C-105 turn on it | UNSTATED, promoted (taxonomy L3: guard conditions) |

## Summary

- Total structural differences: 1
- Total content differences: 11
- Total contradictions: 3
- Total unique contributions: 4
- Total shared assumptions surfaced: 2 (UNSTATED: 2)
- Highest-severity items: C-101, C-102, C-103
- Similarity check: the cards differ on 8 of 11 content points and on the verdict, so the debate runs.
