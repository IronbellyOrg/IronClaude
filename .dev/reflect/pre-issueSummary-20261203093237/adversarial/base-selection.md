# Base Selection

## Quantitative Scoring (50% weight)

Not computed numerically. The two variants are reviewer cards (lists of graded findings), not specification documents, so requirement coverage, internal consistency, specificity ratio, dependency completeness and section coverage do not apply as defined. This is a recorded deviation from the scoring protocol; the selection below rests on the debate evidence (the protocol's own tiebreaker level 1) and on the rubric dimensions that do apply.

## Qualitative Scoring (50% weight) - dimensions that apply to a findings card

| Dimension | Variant 1 (analyzer) | Variant 2 (qa) | Evidence |
|-----------|----------------------|----------------|----------|
| Correctness (findings verified against code) | 12 of 13 findings verified by both advocates; D5 withdrawn after the issue body was read; D2 mechanism narrowed | 3 of 6 stand at their grade (QA-01, QA-02, QA-04 partly); QA-03, QA-05, QA-06 conceded as overgraded | round-1 and round-2 files |
| Completeness | found the three data-loss and leak paths (D1, D2, D3/D4) and ordering and exit-code defects | found the staged-version loss (QA-01), the outside-repo gap and the `rm` wording | diff-analysis.md |
| Risk coverage | safety and missing-behaviour findings with affected actions named | staged loss, process-check hole | both |
| Invariant and edge-case coverage (floor 1/5) | 5 of 5 categories touched (state, guards, collections, interaction, sufficiency partly) | 2 of 5 (state via QA-01, guards via QA-02) | floor met by both |
| Position bias | not run as a dual pass (cards were compared by named point, not ranked by one judge) | | |

## Combined Scoring
Debate performance (tiebreaker level 1, points won in the scoring matrix): variant 1 wins C-003, C-004, C-005, C-006, C-010 and X-002 before the issue body (5 clear wins, plus the larger share of C-001 mechanism); variant 2 wins X-001 and the QA-01 grade, C-008 (weak). Margin is wide, so no tiebreaker beyond level 1 is needed.

## Selected Base: Variant 1 (analyzer card, claude-gw-tier1a slot)

- Selection rationale: more findings that both advocates verified, and the three most serious data-loss and leak paths exist only in this card.
- Strengths to preserve: D1, D2, D3, D4, D6, D7, D8, D9, D10, D12, D13 with their file:line evidence.
- Strengths to incorporate from variant 2: QA-01 (staged version), QA-02 grade (Blocking decision on the Task 2 test), QA-04 and X-003 (outside repo deliverable, graded Medium), QA-06 as a wording fix, QA-03 as Medium (add `first_secret` to Task 6's helper list), the `./artifacts/` path note.
- Additions from Round 2.5 (invariant probe): INV-001, INV-002, INV-003, INV-004, INV-005, INV-007, INV-008, INV-011 (see refactor-plan.md).
