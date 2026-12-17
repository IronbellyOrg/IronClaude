# Base Selection: spec comparison (issue 1183 follow-ups)

Scoring was done on the blind copies (`blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`) by three agents that did not see the debate: `quant-scores.md` (computed metrics, script included, two identical runs), `qual-pass1.md` (input order A, B, C) and `qual-pass2.md` (reverse order C, B, A). The label-to-agent map is given only at the end.

## Quantitative Scoring (50% weight)

Source: `quant-scores.md`. The 19 source requirements are the 7 items of the issue, the 6 success criteria and the 6 constraints of the seed brief (no formal IDs exist, so section-level matching was used, as the protocol allows).

| Metric | Weight | A | B | C |
|---|---|---|---|---|
| RC requirement coverage | 0.30 | 0.684 (13 of 19) | 0.579 (11 of 19) | 0.474 (9 of 19) |
| IC internal consistency | 0.25 | 1.000 | 1.000 | 1.000 |
| SR specificity ratio | 0.15 | 0.999 | 0.999 | 1.000 |
| DC dependency completeness | 0.15 | 1.000 | 1.000 | 1.000 |
| SC section coverage | 0.15 | 0.875 (7 of 8 headings) | 1.000 | 1.000 |
| **quant_score** | | **0.886** | **0.873** | **0.842** |

Reading notes (from the scorer, confirmed): RC drives the whole gap and measures how many source wordings a variant echoes, not whether the design answers the requirement (C writes absolute paths and its own headings, so it echoes fewer); IC, SR and DC saturate; A's lower SC is because its code fence broke the "Files touched" heading (see the structure finding below), so the section exists in the text but not as a heading.

## Qualitative Scoring (50% weight): additive binary rubric

Source: `qual-pass1.md` and `qual-pass2.md` (every criterion has a Claim, Evidence and Verdict; every MET cites a quotation). Totals after the disagreement resolution below:

| Dimension (5 criteria each) | A | B | C |
|---|---|---|---|
| Completeness | 5 | 5 | 5 |
| Correctness | 5 | 5 | 5 |
| Structure | 4 | 5 | 5 |
| Clarity | 4 | 4 | 4 |
| Risk Coverage | 5 | 3 | 4 |
| Invariant and Edge Case Coverage | 5 | 5 | 5 |
| **Total of 30** | **28** | **27** | **28** |
| **qual_score** | **0.933** | **0.900** | **0.933** |

Criteria not met, with the evaluators' one-line reasons:

- A: S2 (a broken code fence swallows a top-level heading: in `blind/variant-A.md` the closing fence of "Item 1 text" is followed on the same line by `## Files touched`, so that heading does not render); L4 (domain terms are not defined on first use).
- B: L4 (only path placeholders are defined); R1 (fewer than three risks state both probability and impact); R2 (several risks have no mitigation).
- C: L4 (acronyms and domain terms not defined on first use); R1 (risks have impact but no probability).

### Edge Case Floor Check

All three variants score 5 of 5 on Invariant and Edge Case Coverage in both passes (floor: at least 1 of 5). All three are eligible as base.

## Position-Bias Mitigation

Dual pass: pass 1 evaluated A, B, C; pass 2 evaluated C, B, A, each independently, 90 criterion-variant verdicts per pass.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|---|---|---|---|---|---|
| R4 (external dependencies and their failure scenarios) | A | NOT MET (searched Risks and rollback, Open questions, FR-001, FR-008) | MET (R-4: outside consumer of the header keys, mitigated by T-21) | disagree | MET |
| R4 | B | NOT MET (searched Risks and rollback, Open questions, FR-001, FR-007) | MET (R5: every known reader takes the first word of the route line) | disagree | MET |

- Disagreements found: 2 of 90 (2.2%); agreed: 88.
- Re-evaluation (explicit comparison of both passes' evidence, verdict final): both resolve to MET. Reason: the criterion asks whether external dependencies and their failure scenarios are considered. A names risk R-1 (a table that does not match the edited definitions makes every claim refuse it and fall back to the worker total) and R-4 (a tool outside the lookup reading the dropped header keys); B names R1 (the same definitions-hash fallback, with the failing-test guard) and R5 (readers that parse the route line). These are dependency failures with detection and rollback steps, at the same depth as C's material that both passes already accepted. Pass 1's search looked for a coordinator-posting failure and a missing snapshot; neither is the only way to meet the criterion.
- Verdicts changed by the re-evaluation: 2 (both from pass 1's NOT MET).

## Combined Scoring

variant_score = 0.50 x quant_score + 0.50 x qual_score.

| Variant | 0.50 x quant | 0.50 x qual | variant_score | Rank |
|---|---|---|---|---|
| A | 0.4430 | 0.4667 | **0.9097** | 1 |
| C | 0.4210 | 0.4667 | **0.8877** | 2 |
| B | 0.4365 | 0.4500 | **0.8865** | 3 |

Margin of first over second: 0.0220 (2.2 percent, below the 5 percent tie band).

### Tiebreaker (top two within 5 percent)

- Level 1, debate performance (diff points won in the scoring matrix of `debate-transcript.md`): A is the sole or shared winner on 14 of the 29 points (S-001 to S-004, C-001, C-003, C-006, C-012, C-013, C-014, X-002, X-004, X-005, X-006); C is the winner of a point only in a hybrid with B (C-005, C-007, X-001) or A (C-013). A has the higher count, so A is first. The order already matches the combined score, so the tiebreaker confirms rather than changes it.
- Level 2 and 3 not needed.
- Margin: 2.2 percent; tiebreaker applied: yes (level 1); evidence: points won in Round 1 to Round 3.

## Selected Base: Variant A (opus:architect)

Selection rationale: highest combined score (0.910), the highest computed requirement coverage (13 of 19), 28 of 30 on the rubric, full edge-case coverage, the most traceable test plan (31 numbered tests each with the assertion that fails on regression) and exact replacement wording for every edited document. It also won the structural points of the debate (identifier scheme, grouping by item, numbered tests, the placement of the route function). Two defects in A must be repaired in the merge: the broken code fence that swallows `## Files touched` (rubric S2), and the content points in which the debate overturned A (below).

Strengths to preserve from the base (variant A):

- The identifier scheme (FR, T, R, Q, NG), the per-item grouping of Decisions, the numbered test tables with the failing assertion, the "Docs that change" list with the new wording quoted in full, the explicit non-goals, and the residual-gap discipline.
- The separate pure function `_raise_route` called right after `_headline` (accepted by all three advocates).
- The pull request description as the carrier of the issue 721 comment (B and C conceded it).
- The ordering check against the Wave 8 hash, and the one-line invariant `(record["overhead"] is None) == record["thin"]` for item 7b.

Strengths to incorporate from non-base variants (each is a planned change; the debate evidence is in `debate-transcript.md`):

- From B: the raise rule (raise any first word that is not exactly `brainstorm` when this call wrote `complex`; none or two route lines left byte-equal), the exact regex and truth table, the `(the worker wrote: <value>)` tail, the shared constants-block finder in `estimate_table.py`, the header filled from the block with `schema_version` unchanged, the regeneration command with the byte-for-byte reproduction evidence and the stop-and-report rule, the stale design-document sentence at `docs/designs/issue-watcher-status-pipelines.md:77`, the correction that the existing idempotence test runs at phase 1 only, and the figure-free item 5 paragraph.
- From C: preservation of an explicit `null` and refusal before any output in the header build, the hermetic thin-class null-overhead case, the format test of the raised line (described honestly as a format test), the stale sentence in `estimator-status.md:7`, and the consumer-oriented checks in the acceptance matrix.
- From the invariant probe and Round 3 (adopted by all three advocates): the two HIGH test updates (`test_estimate_table.py:119-121` and `test_issue_estimate_apply.py:1342-1354`), the base-relative `jq` acceptance, the scope sentence of the item 2 guarantee, the corrected item 5 wording, the dated-record note for the launch comparison evidence, the CRLF-tolerant regex, and the twelve named residuals.

Content of A that the debate overturned and the merge must drop: the `spec_route` output key and its `RESULT_KEYS` change, the rename of the header keys to `stored_quantiles` and removal of two header keys, the optional `RebuildError` message change (FR-012), the claim that `_headline` is untouched (item 4 edits its class-p50 branch), and the statement that only complex classes reach the floor today.

Label map (revealed after scoring): A = `opus:architect`, B = `opus:refactorer`, C = `haiku:qa`.
