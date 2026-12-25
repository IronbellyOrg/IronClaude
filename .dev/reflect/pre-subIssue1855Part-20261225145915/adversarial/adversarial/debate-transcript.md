# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2, plus round 2.5 (invariant probe) and one follow-up round on the probe
- Convergence achieved: 100% of the 10 diff points
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (advocate 1 for variant 1 on sonnet, advocate 2 for variant 2 on haiku)

The full statements are in `debate/`: `round1-advocate-1.md`, `round1-advocate-2.md`, `round2-advocate-1.md`, `round2-advocate-2.md`, `invariant-probe-raw.md`, `round3-probe-advocate-1.md`, `round3-probe-advocate-2.md`. This file summarises them and does not replace them.

## Round 1: Advocate Statements

### Variant 1 Advocate (sonnet:analyzer)
**Position**: Variant 1 covers all seven acceptance checks with line evidence and finds both blocking defects that matter: the missing result-file layout and the reader case file without the claim moment.

**Steelman of Variant 2**: It is short, opens in plain words, names files by full path and gives a fix for every finding; its coverage-table finding is a real weakness of the review record.

**Key strengths claimed**:
1. Ten findings, each with line references (variant-1-original.md:11-34).
2. It alone found the reader case file gap (variant-1-original.md:18-23).

**Weaknesses identified in Variant 2**:
1. Its second blocking finding (the repeated "one quarter") rests on a reading of "stated once" that the plan defines otherwise (PLAN:22).
2. It clears "the remaining acceptance areas" without evidence (variant-2-original.md:49).

**Concessions**: the cutoff finding is wrong in part (REQ:159 and DESIGN:134 give the date); the card uses short names defined only in its brief.

### Variant 2 Advocate (haiku:qa)
**Position**: Variant 2 states the shared blocking defect most clearly and adds a medium finding on the review's own coverage table.

**Steelman of Variant 1**: It is the more complete card and its reader case file finding is correct and blocking.

**Key strengths claimed**:
1. Clear consequence statement for the missing layout (variant-2-original.md:20).
2. Mitigation given for each finding (variant-2-original.md:31, 41, 54).

**Weaknesses identified in Variant 1**: the cutoff item overstates; several items are form only.

**Concessions**: missed the reader case file gap; "the remaining acceptance areas have corresponding tasks" was too broad.

Agreement after round 1: 7 of 10 points.

## Round 2: Rebuttals

### Variant 1 Rebuttal
Drops the cutoff item (U-003). Keeps the stale "point 4 is open" sentence as medium and the count and wording items as notes. Accepts variant 2's wording for S-001 and its better instance for C-001.

### Variant 2 Rebuttal
Withdraws the blocking grade of the repeated "one quarter": "I cannot name a changed decision, required behaviour, acceptance outcome or quoted numerical value" (round2-advocate-2.md:11). The item stays as a note. Accepts the reader case file finding as blocking.

Agreement after round 2: 10 of 10 points.

## Round 2.5 and follow-up: Invariant probe

The probe (sonnet, fresh context) raised 13 entries; see `invariant-probe.md` for each entry, both answers and the ruling. INV-001 was HIGH and unaddressed, so both advocates answered every entry in a follow-up round. They agreed on 5 entries and differed on 8, which the orchestrator ruled on with the reason recorded. Result: INV-001, 004 and 009 widen B2; INV-011 details B1; INV-008 with INV-007 is a third blocking finding B3; INV-010 and INV-013 are medium; INV-002, 003, 005, 006 and 012 are notes. Both advocates say the verdict stays FAIL.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | variant-2 | 80% | Plain-words opening and full paths; conceded by advocate 1 in round 2. |
| S-002 | L2 | both equal | 75% | Same section order and findings block form. |
| C-001 | L3 | variant-2 | 70% | Better statement of the shared defect's consequence (variant-2-original.md:20). |
| C-002 | L2 | variant-1 | 90% | Line evidence for every acceptance check (variant-1-original.md:38-46). |
| C-003 | L2 | both equal | 70% | Both grade the missing layout as blocking. |
| C-004 | L2 | variant-1 | 85% | Ten findings against three; nine of nine topics covered. |
| X-001 | L3 | variant-1 | 90% | The repeated "one quarter" is not blocking (PLAN:22); conceded at round2-advocate-2.md:11. |
| X-002 | L2 | variant-1 | 85% | The reader case file gap is real and blocking; conceded at round1-advocate-2.md:25. |
| A-001 | L2 | ACCEPT by both | 80% | Shared assumption holds: the design file is the source of the layouts (SUB:23). |
| A-002 | L3 | QUALIFY by both | 75% | Shared assumption "the plan's checks catch a missed copy" holds only where a check names the part. |

Unique items, agreed outcome: U-001 keep, blocking (B2); U-002 note; U-003 dropped; U-004 note; U-005 medium; U-006 notes; U-007 note; U-008 medium weakness of the review record, not of the plan; U-009 context for the approver.

## Convergence Assessment
- Points resolved: 10 of 10
- Alignment: 100%
- Threshold: 80%
- Status: CONVERGED
- Unresolved points: none among the diff points
- Taxonomy coverage: L1, L2 and L3 each debated
- Invariant gate: no HIGH entry left unaddressed. Eight of the 13 probe entries were settled by the orchestrator's ruling, not by agreement of the advocates; they are listed in `invariant-probe.md`.
