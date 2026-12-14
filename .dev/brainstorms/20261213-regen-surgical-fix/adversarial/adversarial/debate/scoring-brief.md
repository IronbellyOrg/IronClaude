# Scoring brief (Step 3: hybrid scoring; blind mode)

You are an independent evaluator. Score the three variant specs (A, B, C in `blind/`) with the protocol below. Paths are relative to the repository root; the folder is `.dev/brainstorms/20261213-regen-surgical-fix/adversarial/adversarial/`. You are read-only on the repository: the ONLY file you may create is your output file named in your prompt. Never guess which model wrote a variant.

Inputs: `blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md` (score the specs as generated, not as later amended), `diff-analysis.md`, the debate transcripts `debate/round-1-*.md`, `debate/round-2-*.md`, `debate/round-3-*.md` and `invariant-probe.md` (use their VERIFIED facts as evidence: for example a claim one advocate showed false against `file:line` counts against the variant that made it), and the source `.dev/brainstorms/20261213-regen-surgical-fix/seed-brief.md`. Check a fact against the real repository when your verdict hangs on it.

## Qualitative layer (50 percent): 30 binary criteria, Claim-Evidence-Verdict (CEV)

For every criterion and every variant write one CEV line: `CLAIM` (criterion met or not in Variant X), `EVIDENCE` (a direct quote or section reference from the variant, or `No evidence found, searched sections ...`), `VERDICT` MET (1) or NOT MET (0). No partial credit. A MET verdict without a specific evidence citation defaults to NOT MET. `qual_score = criteria met / 30`.

1. Completeness: (1) covers all explicit requirements of the seed brief; (2) addresses edge cases and failure scenarios; (3) includes dependencies and prerequisites; (4) defines success or completion criteria; (5) specifies what is explicitly out of scope.
2. Correctness: (1) no factual errors or hallucinated claims about the repository; (2) technical approaches are feasible with the stated constraints; (3) terminology used consistently and accurately; (4) no internal contradictions; (5) claims supported by evidence or rationale in the document.
3. Structure: (1) logical section ordering; (2) consistent hierarchy depth; (3) clear separation of concerns; (4) navigation aids (tables, cross-references); (5) follows the conventions of the artifact type (a design spec).
4. Clarity: (1) unambiguous language; (2) concrete rather than abstract; (3) each section has a clear purpose; (4) terms defined on first use; (5) actionable next steps or decision points identified.
5. Risk coverage: (1) identifies at least 3 risks with consequence; (2) gives a mitigation for each; (3) addresses failure modes and recovery; (4) considers external dependencies and their failure; (5) includes a monitoring or validation mechanism.
6. Invariant and edge-case coverage: (1) collection boundaries (empty, single, maximum); (2) state interactions across component boundaries; (3) guard-condition gaps (missing validation, unguarded assumptions); (4) count divergence (off-by-one, inclusive/exclusive); (5) interaction effects when components combine. Floor rule: a variant scoring below 1 of 5 here is ineligible as base; if all score 0, suspend the floor with a warning.

## Quantitative layer (50 percent): five deterministic metrics, computed from text

`RC` requirement coverage (weight 0.30): the source has no formal requirement ids, so use section-level topic matching: take the 4 numbered items of the seed brief's Problem Statement, its 3 Success Criteria bullets and its 8 open questions OQ-1 to OQ-8 (15 topics); a topic counts as covered when the variant has a section, row or sentence that settles it (cite it). `RC = covered / 15`.
`IC` internal consistency (0.25): extract the variant's scorable, falsifiable claims (not vague statements), count contradictions inside the variant, `IC = 1 - contradictions / claims`; report both counts.
`SR` specificity ratio (0.15): `concrete / (concrete + vague)` using these indicators. Concrete: numbers, dates, named entities, file:line, exact thresholds, exact flag or key names, measurable criteria. Vague: "appropriate", "as needed", "properly", "adequate", "should consider", "might", "various", "etc.", "best practices" without citation. Skip headings and boilerplate. Count with `grep -c` or similar and show the two counts.
`DC` dependency completeness (0.15): internal references (section numbers, row ids such as R1, K4, Q2, OQ-3) that resolve inside the same document divided by all internal references; external references excluded.
`SC` section coverage (0.15): the variant's number of H2 headings divided by the maximum across the three variants.
`quant_score = 0.30*RC + 0.25*IC + 0.15*SR + 0.15*DC + 0.15*SC`. The quantitative layer must be reproducible: show the counts, and run the counts with the shell where a count is mechanical.

## Output

Write your file with these sections: `## Quantitative scoring` (a table per variant with the counts and the five metric values and `quant_score`), `## Qualitative scoring` (per dimension a table with one row per criterion and one column per variant holding `MET` or `NOT MET`, each followed by CEV lines in a second block per dimension; keep CEV lines to one line each), `## Dimension subtotals`, `## Edge case floor check`, `## Combined` (`variant_score = 0.5*quant + 0.5*qual` per variant; ranking). At most 260 lines. When done, reply with only the output file path, the number of lines and the three combined scores.
