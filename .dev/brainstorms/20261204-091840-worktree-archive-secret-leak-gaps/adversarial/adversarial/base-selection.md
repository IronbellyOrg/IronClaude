# Base Selection

Variants are anonymized (blind mode). Key (kept in `../../blind-key.txt`, outside the advocates' reach): A = variant-1 (first agent spec), B = variant-2 (second), C = variant-3 (third). Two independent passes scored the variants as written: pass 1 in order A, B, C (`rounds/scoring-pass1.md`), pass 2 in order C, B, A (`rounds/scoring-pass2.md`). Each holds 90 Claim-Evidence-Verdict lines.

## Quantitative Scoring (50% weight)

Metric values are the two passes' estimates; the final value is their mean (the passes use counted samples, so they differ slightly). Weights: RC 0.30, IC 0.25, SR 0.15, DC 0.15, SC 0.15.

| Variant | Pass 1 quant | Pass 2 quant | Mean quant | Notes |
|---|---|---|---|---|
| A | 0.916 | 0.893 | 0.905 | IC 0.975/0.967 (two false claims found by the debate); SC 0.846; DC 1.0/0.952 |
| B | 0.951 | 0.936 | 0.944 | RC 0.90; IC 0.944/0.968 (three false claims: nested-tail "no security gain", commit 6 label, rule 7/8 wording); SC 1.0; DC 1.0 |
| C | 0.850 | 0.868 | 0.859 | RC 0.95 (highest); SR 0.70/0.818 (most vague wording); SC 0.462 (fewest sections) |

## Qualitative Scoring (50% weight): 30-criterion additive binary rubric

Both passes cited evidence for every verdict (`CRIT|` lines). 83 of 90 verdicts agreed; 7 disagreed (below). Final dimension subtotals (met of 5):

| Variant | Completeness | Correctness | Structure | Clarity | Risk | Invariant & edge case | Met / 30 | qual |
|---|---|---|---|---|---|---|---|---|
| A | 4 | 2 | 5 | 4 | 4 | 5 | 24 | 0.800 |
| B | 4 | 2 | 5 | 5 | 4 | 5 | 25 | 0.833 |
| C | 4 | 2 | 3 | 3 | 2 | 5 | 19 | 0.633 |

### Edge Case Floor Check

All three variants scored 5 of 5 on Invariant & Edge Case Coverage in both passes (floor is 1 of 5). All eligible as base.

## Position-Bias Mitigation

Disagreements between pass 1 and pass 2 (7 of 90 criterion verdicts, 7.8%) were re-evaluated against the variant text and the debate evidence; the re-evaluation verdict is final. Verdicts changed from a pass: 7 of 7 took one pass's verdict.

| Criterion | Variant | Pass 1 | Pass 2 | Final | Reason |
|---|---|---|---|---|---|
| correctness 2 (feasible with stated constraints) | A | MET | NOT MET | NOT MET | Gap 1 approach (no code change, pin tests that pass today) cannot meet the brief's "fix plus failing-first test" constraint; A conceded in Round 2 |
| correctness 3 (terminology consistent) | B | NOT MET | MET | NOT MET | Commit 6 is labelled `refactor` while its own text says it changes behaviour (variant-B.md line 157); conceded in Round 3 |
| completeness 1 (covers all explicit requirements) | C | MET | NOT MET | NOT MET | Widening `first_secret` to URLs breaks the brief's "no new false refusals" constraint (X-003); C conceded |
| correctness 3 (terminology consistent) | C | NOT MET | MET | NOT MET | "It currently passes" is used three times for tests that must fail first (variant-C.md lines 41, 61, 65) |
| risk 3 (failure modes and recovery) | C | NOT MET | MET | NOT MET | Refusals are described but no recovery step is stated (no recovery wording in the file) |
| structure 2 (consistent hierarchy, no orphans) | C | NOT MET | MET | MET | H3 headings only under "Four required leak fixes"; no orphaned subsection |
| structure 5 (follows spec conventions) | C | MET | NOT MET | MET | 15 "shall" statements; IDs are optional in a prose spec |

## Combined Scoring

| Variant | Quant (mean) | Quant x 0.50 | Qual | Qual x 0.50 | Combined |
|---|---|---|---|---|---|
| B | 0.944 | 0.472 | 0.833 | 0.417 | **0.888** |
| A | 0.905 | 0.452 | 0.800 | 0.400 | **0.852** |
| C | 0.859 | 0.430 | 0.633 | 0.317 | **0.746** |

Pass-level combined scores: pass 1 A 0.874, B 0.892, C 0.742; pass 2 A 0.846, B 0.901, C 0.767. B leads in both passes.

Margin B over A: 0.036 (4.1% of B's score), under the 5% margin, so the tiebreaker applies.

### Tiebreaker

- Level 1 (debate performance, points won in the scoring matrix `rounds/scoring-matrix.md`): B won 12 diff points outright (S-002, S-003, S-004, C-001, C-002, C-003, C-004, C-008, X-001, X-002, X-003, X-005), A 3 (C-006, C-007, X-004), C 2 (C-009, X-006); hybrids and ties elsewhere. B wins. Margin of 9 points is well outside 5%.
- Levels 2 and 3 not needed (correctness criteria: A 2, B 2, C 2).

## Selected Base: Variant B (the second agent spec)

**Selection rationale (evidence-based):**

- Highest combined score in both passes and after reconciliation (0.888 versus 0.852 and 0.746), and the most diff points won in the debate (12 of 29).
- It is the only variant whose gap 1 meets the brief's failing-first constraint without new false refusals on documented example URLs, and whose measured false-refusal inventory (F3, F7) was reproduced independently by both A and B in Round 2.
- Its mechanism for gap 2 (narrow opt-in scanner call, no widening of `first_secret`) and gap 3 (tree entries parsed from the existing batch bytes, every entry checked, directories included) were adopted by all three advocates; its fact-driven layout (F1-F9) and behaviour-preserving extraction commits were adopted for the final design.

**Strengths to preserve from the base:** verified-fact list that drives each decision; per-gap requirement IDs; behaviour-preserving extraction commits before fixes; the documentation-host idea (with the corrected regex of Round 2); self-proving red-test preconditions; the follow-up list.

**Strengths to incorporate from non-base variants (inputs to the refactoring plan):**

- From A: nested-only registration of `ls-files -z --cached` with the exact `test_runner.py` and `test_archive.py` edit list (X-004, C-006); the `\.env(\..*)?` slash correction and the no-git parity test (U-001); item 5 and item 7 `shortcut:` sentence (C-007); the cost-of-refusal quantification method (Round 2 section 3); the `_c_unquote` design recorded as a follow-up for item 8; the principle that every new rule gets a `shortcut:` comment when it has a known limit.
- From C: control-heavy test design (clean, negative, payload-present controls; no evidence write; secret absent from output; unchanged snapshot); malformed and both-width parser edge cases; the inert-callable control for the prune-spy fix; one focused guide test for item 12 (X-006); the traceability, feasibility and regression-risk tables of Round 2; exact reason strings for gaps 3 and 4.
- From the debate itself (changes to B): withdraw B's "no new git read shape" line and the false allowlist-confinement argument; replace B's exemption boundary by the Round 2 regex and its probe table; commit 6 is a fix; a separate compiled exemption pattern used only on context/removed text (INV-007); scan the text after the second `@@` of hunk headers with a truncated-tail rule (INV-001); scan old blobs of binary sections under the context rule (INV-003, A and C's policy); `--root` on `_LOCAL_PATHS_TAIL` only (INV-006); one shared per-part name helper for tree entries and index paths (INV-004); all tree-parser cases as no-git unit tests (INV-013); item 8 accepted (C-009); untracked and ignored `.dev` files stay token-only, recorded as an accepted residual with a follow-up (INV-002).
