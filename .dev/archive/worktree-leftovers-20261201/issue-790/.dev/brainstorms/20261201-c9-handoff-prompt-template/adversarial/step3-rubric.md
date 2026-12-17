# Step 3 scoring inputs (shared by the scoring agents)

## Source requirements (R1-R10), taken from the seed brief success criteria and the issue 790 "Done when" lines

- R1: the template carries the Fixes/Refs rule (`Fixes <repo>#<N>` only when the PR fully delivers the issue, `Refs` otherwise) and golden tests render a part-done case (asserts `Refs`) and a full-scope case (asserts `Fixes`).
- R2: the section headings appear in a fixed order pinned by a golden test (the issue says nine sections).
- R3: a round-2 prompt shows the round number, the earlier PR numbers and the remaining list; a round-1 prompt has no such block; both pinned by golden tests.
- R4: the template tells the worker never to print or commit secrets, and a test checks the text.
- R5: the template names the repo's regression gate command; the worker runs it and reports the result in `worker_done`.
- R6: closeout reports `already_closed` when GitHub closed the issue at merge.
- R7: a post-merge audit flags a `Fixes` line on a PR whose issue still has remaining items.
- R8: the skill states that no script checks the Fixes/Refs choice.
- R9: no GitHub issue text reaches a prompt (SEC-16).
- R10: the five fixed lines of `worker-brief.txt` stay equal to `WORKER-CONTRACT.md` section 5 and existing tests keep passing or are edited on purpose.

## Quantitative metrics (deterministic; show the counts)

RC requirement coverage (weight 0.30) = requirements R1-R10 that the variant addresses in substance (a shipped design or a named, justified deferral that still states the design counts as half; a bare deferral counts 0; silence 0) / 10.
IC internal consistency (0.25) = 1 - contradictions / total claims, using the contradictions of diff-analysis.md rows X-NNN that name that variant plus any you find.
SR specificity ratio (0.15) = concrete statements / (concrete + vague). Concrete: numbers, named files with line numbers, exact sentences, named tests. Vague: "as appropriate", "should consider", "etc.".
DC dependency completeness (0.15) = resolved internal references / total internal references (section refs, test IDs T-n, rulings R-n).
SC section coverage (0.15) = variant H2 sections / max H2 sections over the three variants.
quant_score = 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC.

## Qualitative rubric: 30 binary criteria (MET = 1 only with a quoted or cited piece of evidence from the variant; no evidence = NOT MET)

Completeness: C1 covers all explicit requirements R1-R10; C2 addresses edge cases and failure scenarios; C3 includes dependencies and prerequisites; C4 defines success or completion criteria; C5 states what is out of scope.
Correctness: K1 no factual errors or hallucinated claims (spot-check at least three file:line citations by opening the file); K2 technical approaches are feasible with the stated constraints; K3 terminology is consistent; K4 no internal contradictions; K5 claims are supported by evidence or rationale in the document.
Structure: T1 logical section order; T2 consistent hierarchy depth; T3 clear separation of concerns; T4 navigation aids (table of contents, cross-references or index); T5 follows the conventions of a requirements spec.
Clarity: L1 unambiguous language; L2 concrete rather than abstract; L3 each section has a clear purpose; L4 terms defined on first use; L5 actionable next steps or decision points are clear.
Risk coverage: Q1 at least 3 risks with probability and impact; Q2 a mitigation for each risk; Q3 failure modes and recovery; Q4 external dependencies and their failure; Q5 a monitoring or validation mechanism.
Invariant and edge case coverage: E1 boundary conditions for collections (empty, single, maximum); E2 state interactions across component boundaries; E3 guard condition gaps (missing validation); E4 count divergence (off by one, inclusive or exclusive); E5 interaction effects when components combine.

Edge-case floor: a variant that meets fewer than 1 of E1-E5 is ineligible as base.
qual_score = criteria met / 30.

## Output format for a qualitative pass

One table per variant: | Criterion | Verdict (MET or NOT MET) | Evidence (quote or file:line, or "No evidence found, searched sections ...") |, 30 rows, then dimension subtotals and the total.
