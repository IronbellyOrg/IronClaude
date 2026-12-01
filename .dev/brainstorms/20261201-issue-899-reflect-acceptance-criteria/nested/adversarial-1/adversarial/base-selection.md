# Base Selection

## Quantitative Scoring (50% weight)
Computed by `quant_score.py` (output in `quant-score.txt`), deterministic and run once.

| Metric | Weight | V1 | V2 | V3 |
|---|---|---|---|---|
| Requirement coverage (questions 1 to 8 answered) | 0.30 | 1.00 | 1.00 | 1.00 |
| Internal consistency (1 minus contradictions per cited claim) | 0.25 | 0.98 | 1.00 | 1.00 |
| Specificity ratio | 0.15 | 1.00 | 1.00 | 1.00 |
| Dependency completeness | 0.15 | 0.86 | 1.00 | 1.00 |
| Section coverage | 0.15 | 0.90 | 1.00 | 1.00 |
| **quant_score** | | **0.959** | **1.000** | **1.000** |

Limit recorded: the layer saturates (three of five metrics sit at 1.00 for every variant), so it barely separates them. The regexes count surface features, not design quality.

## Qualitative Scoring (50% weight): 30-criterion binary rubric
Two independent passes (forward V1, V2, V3 in `scoring-pass-1.md`; reverse V3, V2, V1 in `scoring-pass-2.md`), both by a sonnet evaluator that did not see the debate.

| Variant | Pass 1 | Pass 2 | Disagreements | Orchestrator reconciliation |
|---|---|---|---|---|
| V1 | 30 | 30 | none | R4 (no internal contradiction) set to NOT MET: both passes missed that V1's Position says the flag "stops firing falsely" while its own Q3 and section 6 say it still fires (diff point X-001, conceded by the V1 advocate). Final 29 |
| V2 | 28 | 28 | E1 (Pass 1 NOT MET), L4 (Pass 2 NOT MET) | E1 NOT MET (only the empty case is covered, no single-item or maximum); L4 NOT MET ("T1 card", "FR-1", "FR-4" used without definition); K2 NOT MET in both. Final 27 |
| V3 | 29 | 30 | L1 (Pass 1 NOT MET, Pass 2 MET) | L1 NOT MET: dense hedging ("proposed", "do not claim") and vague "carry only the relevant matching behavior changes" leave steps ambiguous. Final 29 |

Position-bias check: 2 of 90 verdicts differed between passes after reading both (V2 E1/L4 are one each; V3 L1 one), and the orchestrator adjudicated each against the text. The evaluator for each pass was lenient; the rubric measures document quality, not whether the design is the right one.

qual_score: V1 29/30 = 0.967, V2 27/30 = 0.900, V3 29/30 = 0.967.

### Edge Case Floor Check
All three variants score at least 1 of 5 on Invariant and Edge Case Coverage (V1 5, V2 4, V3 5). All eligible.

## Position-Bias Mitigation
Dual pass done as above; 3 verdict disagreements were found and resolved by the orchestrator against the cited text.

## Combined Scoring
variant_score = 0.50 x quant + 0.50 x qual

| Variant | Quant | Qual | Combined |
|---|---|---|---|
| V1 | 0.959 | 0.967 | 0.963 |
| V2 | 1.000 | 0.900 | 0.950 |
| V3 | 1.000 | 0.967 | 0.983 |

Margin of the top two (V3 over V1): 2.0%, inside the 5% tiebreak band. All three variants sit within 3.3% of each other.

### Tiebreaker (level 1: points won in the debate scoring matrix)
Points won outright after Round 2 (`debate-transcript.md`): V3 5 (C-003, C-004, C-007, X-002, A-008), V2 6 (S-001, S-002, C-006, C-011, C-014, X-001), V1 2 (C-002, C-009). Between the top two by score, V3 (5) beats V1 (2).

## Selected Base: Variant 3 (haiku:backend)
- **Selection rationale:** highest combined score (0.983) and it won the tiebreak against V1. The base supplies the part the whole debate converged on: criteria become ordinary parsed requirement rows through IDs the existing `ID_REGEX` already reads, so the parser, "parsed", `coverage_pct` and the sparse rule keep their meaning.
- **Caveat the orchestrator records:** the score rewards documentation completeness. V3 is also the variant the debate changed most: its whole-body JSON block, the revision stop, the receipt field, the contract bump and the carry edits in four skills were all rejected by all three advocates. The merge therefore keeps V3's ID form, its idempotence and verification discipline, and its failure-mode list, and replaces the block format and the claim behaviour with what the debate agreed.
- **Strengths to preserve (from V3):** `REQ-<issue><3 digits>` IDs; "declared does not mean complete, Pass 2 stays"; same-body replay is byte-stable; a checked handoff stops or is shown as unchecked; the failure-mode table; the eval case list (ID-only deceptive task, below-threshold containment miss, escalation despite valid criteria).
- **Strengths to incorporate (from other variants):** V2's root-cause analysis and counterfactual table, the 193-run baseline method, the watcher `--depth standard` consumer, and "the matcher pin is a separate issue"; V1's heading list (including bare "Acceptance" and bold lines), the items hash, the plan-template citation rule, `--output` on the design rows and the E-lite smaller option; the advocates' agreed drops list.
