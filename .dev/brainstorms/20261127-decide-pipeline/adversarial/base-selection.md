# Base selection (step 3 of the adversarial protocol)

Inputs: `scoring-pass1.md` (order V1, V2, V3, V4; includes the numeric measures) and `scoring-pass2.md` (order V4, V3, V2, V1; qualitative only), both written by sonnet-alias scorer agents that did not see each other. Variants: V1 scribe, V2 analyzer, V3 architect, V4 qa, in `adversarial/adversarial/`. Debate: `debate/`. Orchestrator reconciled the passes; the evidence checked is quoted below.

## Quantitative (50% weight; pass 1, counts by grep and wc)
| Metric | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| RC requirements answered under own heading | 11/11 | 11/11 | 11/11 | 11/11 |
| IC internal consistency | 0.95 | 1.00 | 0.95 | 0.95 |
| SR concrete share | 0.995 | 0.87 | 1.00 | 0.82 |
| DC resolved internal references | 1.00 | 1.00 (0/0 refs) | 0.93 | 1.00 (0/0 refs) |
| SC H2 sections / 15 | 0.867 | 0.733 | 1.00 | 0.733 |
| quant | 0.967 | 0.941 | 0.977 | 0.921 |
Sensitivity: if V2 and V4 DC were 0.5 (no cross-references at all), quant drops 0.075 for each (V2 0.866, V4 0.846). The measures are single-pass and approximate (IC, SR counts were estimated); they do not change the ranking logic below.

## Qualitative (50% weight; 30 binary criteria), position-bias reconciliation
Pass totals: pass 1 V1 27, V2 23, V3 24, V4 25; pass 2 V1 25, V2 28, V3 24, V4 27. Passes disagreed on 17 criterion cells. Resolution by evidence (final verdict in brackets):
- Correctness 1, V1: pass 1 MET, pass 2 NOT. V1 uses `--owner-login` as if it existed (verified false, R-017) and names only `~/.claude` paths. [0]
- Correctness 4 and 5, V3: "4 to 6 times the old process" contradicts its own 57 calls versus 5; stages 6 and 7 never defined. [K4 0, K5 0]
- Correctness 5, V1: its stated 55 haiku / 31 sonnet split contradicts its own table (about 65 / 26). [0]
- Structure 4 navigation, V2 and V4: no table of contents and zero cross-references (grep). Numbered sections alone do not meet "table of contents, cross-references or index". [0, 0]
- Clarity 1, V2 and V4: vague phrases ("reasonably", "materially", "where needed", "where supported"; 6 each versus 0 to 1 in V1 and V3). [0, 0]
- Clarity 2, V2 and V4: both state concrete actions and numbers (named "Decide Verifier", "Decide Judge", `decide-blind-reader`, "forty claims require forty results", seven numbered assertions); the criterion asks for specific actions, not file names. [1, 1]
- Clarity 3, V2 and V4: the last section lumps skill, agents, scripts, tests, budget and weakness together (checked in both files). [0, 0]
- Clarity 4, V4: "ninth and seventeenth questions" never explained (appears again in its tests). [0]
- Clarity 5, V2: ends with a named weakness and cheapest control. [1]
- Invariants 1, V4: explicit empty-input result and fully-decided-input rule. [1]. V2: only "forty claims" and five-card batches, no boundary rule. [0]
- Invariants 2, V3: no resume and no owner-answer re-entry (also stated by the fault-finder: resume with digests is V4 only). [0]
- Invariants 3, V3: rejects an invented legend line (one explicit guard). [1]

Final qualitative: V1 25/30 = 0.833, V2 25/30 = 0.833, V3 23/30 = 0.767, V4 25/30 = 0.833. Dimension subtotals (completeness, correctness, structure, clarity, risk, invariants): V1 5,2,5,5,4,4; V2 5,5,4,3,4,4; V3 5,2,5,4,4,3; V4 5,5,4,2,4,5. Edge-case floor (invariants under 1 of 5): none ineligible. Shared misses (all four): no risk has probability and impact; no variant handles 0, 1 and 40 decisions as boundary rules (V4 only the empty case).

## Combined (0.5 quant + 0.5 qual)
| | quant | qual | combined |
|---|---|---|---|
| V1 | 0.967 | 0.833 | 0.900 |
| V2 | 0.941 | 0.833 | 0.887 |
| V4 | 0.921 | 0.833 | 0.877 |
| V3 | 0.977 | 0.767 | 0.872 |

All four are within 0.028 of each other; the top two (V1, V2) are 0.013 apart, inside the 5% tiebreak band.

## Tiebreaker (top two: V1 vs V2)
Level 1, debate performance (points a variant plurality-won across the 55 contradiction and content votes after Round 2; the rest went to a synthesis): V2 7, V1 0 (V4 13, V3 0). V2 wins level 1. Level 2 (correctness criteria met): V2 5, V1 2, which agrees.

## Selected base: V2 (haiku-alias analyzer variant)
Honest limits: the margin is small and the base choice is not decisive. Neither V1 nor V3 won any debate point outright; the debate itself produced a synthesis (35 of 55 plurality votes), so the merged spec draws from all four. V2 was chosen under the protocol's tiebreaker and because it is the only variant with no checkable repo error and no internal contradiction.
Strengths to preserve from V2: independent legend and authority mapping, full claim inventory including uncited claims, named defender per feasible option, correction propagation to dependents, "not found there" negative-evidence rule, separation of pack approval from recording authority, the evidence-validator gap.
Strengths to incorporate: from V4 (empty-input result, resume by digest, stale-approval invalidation, tool-free reader, forged-authority and mutation tests, interacting-condition sensitivity, duplicate ids as aliases); from V1 (glossary of plain terms, section cross-references, named scripts and fixtures, quote re-fetch, searched-sources rule); from V3 (stage table as data, directory layout with `decide_check.py` subcommands, `edges`/`models` run files, legend cache by digest, one-subject-one-action answer check, gate between stages).
Weaknesses of V2 to repair: no cross-references or contents list; vague phrases; last section lumps seven topics; no named scripts or agent files; no boundary rules (0, 1, 40); no risk probability and impact; no resume or re-entry detail; plus the nine Round 3 amendments (`debate/round3-amendments.md`) and the reuse audit (`debate/reuse-audit.md`).
