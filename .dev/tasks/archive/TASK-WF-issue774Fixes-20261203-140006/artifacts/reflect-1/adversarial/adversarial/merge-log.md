# Merge Log

Base: variant 3. Plan: refactor-plan.md. Output: merged-verdict.md.

## Applied changes

### Change 1 (re-key to diff point IDs): applied
- Before: base findings numbered 1 to 7.
- After: 1 to C-102, 2 to C-103, 3 to C-104, 4 to C-105, 5 to C-101, 6 to C-106, 7 to C-107. Citations unchanged.
- Source: variant 3.

### Change 2 (C-101 to Blocking, record dissent): applied
- Before: base finding 5, Medium, variant 3 wording ending in an [INFERRED] safety remark.
- After: C-101 Blocking (Decision), claim and fix text from variant 1 finding 1, evidence from variant 1; dissent (advocate 3 and variant 3 graded Medium because :87 and :196 gate L4 on a person; debate 2 of 3 Blocking) recorded in the row.
- Source: variant 1 finding 1.

### Change 3 (C-105, C-106, C-107 stay Medium; second sources): applied
- Before: three Medium rows from variant 3 only.
- After: grades kept Medium; variant 1 finding 3 added to C-106 and variant 1 finding 2 to C-107 (claim wording appended, no new citations); dissent of advocate 2 (Note) recorded on all three. C-107 keeps the "consumer-unknown" qualifier.
- Source: variant 3 findings 4, 6, 7; variant 1 findings 2, 3.

### Change 4 (add Notes C-108 to C-111): applied
- Before: no Note rows.
- After: C-108 (variant 2 finding 2), C-109 (variant 2 finding 1), C-110 (all three cards confirm the prior blockers and Medium defects fixed; cites plan:19-23,31-39,45,88,171,180-182), C-111 (variant 1 finding 5 plus variant 3 verified-safe notes; cites HOW-WE-WORK.md:371,374,377, test_brief.py:388-408, test_brief.py:306-315, brief.py:121-127).
- Source: variants 1, 2, 3.

### Change 5 (Shared assumptions): applied
- Before: none.
- After: section with A-101 REJECT and A-102 QUALIFY, from diff-analysis.md and the debate.

### Change 6 (merged verdict): applied
- Before: variant 3 verdict "FAIL; findings 1 and 2 are blocking".
- After: Verdict FAIL; line `Counts: blocking=3 medium=4 note=4`; variant 2's PASS recorded as rejected by all three advocates.

## Not applied (per plan, as intended)
- Variant 3's Medium grade for C-101 (dissent recorded).
- Variant 2's Note grades for C-105 to C-107 (dissent recorded).
- Variant 1's claim that no restart-cap text exists outside WORKER-CONTRACT.md (false, see C-103; reflected as A-101 REJECT).

## Post-merge validation
- Heading structure: one H1, H2 sections Findings, Shared assumptions, Verdict; no level skips. Pass.
- Internal references: IDs C-101 to C-111 each appear once in the table and once in a Source comment; A-101 and A-102 refer to C-103, C-102, C-104, C-105, which exist. Pass.
- Citations: every file:line citation copied from the variant cards unchanged. No claims invented.
- Contradictions: grades in the table match the Counts line (3 Blocking, 4 Medium, 4 Note) and the Verdict. No new contradictions found.
- Not reproduced: variant 3's card-level "Adherence" line and variant 1's "Not verified" line; they are not findings.

## Summary
Planned changes: 6. Applied: 6. Skipped: 0. Deviations: none.
