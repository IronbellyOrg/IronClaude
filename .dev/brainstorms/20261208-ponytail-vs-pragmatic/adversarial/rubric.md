# Qualitative rubric (30 binary criteria, 6 dimensions) for Step 3

Apply each criterion to the variant document as a decision paper about whether to keep, turn off or refactor the two style layers. The source requirements are R-1..R-5 in facts.md. Verdict is MET (1) or NOT MET (0). No partial credit. A MET verdict needs a direct quote or section reference from the variant. If you cannot cite evidence, the verdict is NOT MET.

## Completeness
1. Covers all explicit requirements from the source input (R-1..R-5).
2. Addresses edge cases and failure scenarios.
3. Includes dependencies and prerequisites.
4. Defines success or completion criteria (how you would know the change worked).
5. Specifies what is explicitly out of scope.

## Correctness
1. No factual errors or hallucinated claims (check against facts.md and the diff-analysis contradictions X-001..X-021 that touch this variant).
2. Technical approaches are feasible with the stated constraints.
3. Terminology is used consistently and accurately throughout.
4. No internal contradictions.
5. Claims are supported by evidence or rationale within the document.

## Structure
1. Logical section ordering (prerequisites before dependents).
2. Consistent hierarchy depth (no orphaned subsections).
3. Clear separation of concerns between sections.
4. Navigation aids present (cross-references, F-numbers or R-numbers that resolve).
5. Follows the conventions of the artifact type (decision paper with position, evidence, cost, risk, rollout).

## Clarity
1. Unambiguous language (no "should consider", "might", "as appropriate").
2. Concrete rather than abstract (specific actions, not general principles).
3. Each section has a clear purpose or can be summarised in one sentence.
4. Acronyms and domain terms defined on first use.
5. Actionable next steps or decision points clearly identified.

## Risk coverage
1. Identifies at least 3 risks with probability and impact assessment.
2. Provides a mitigation strategy for each identified risk.
3. Addresses failure modes and recovery procedures.
4. Considers external dependencies and their failure scenarios.
5. Includes a monitoring or validation mechanism for risk detection.

## Invariant and edge case coverage
1. Addresses boundary conditions for collections (empty, single element, maximum size), here: users with no Ponytail, a single subagent, many subagents.
2. Handles state variable interactions across component boundaries (settings file, hook, plugin, output style).
3. Identifies guard condition gaps (missing validation, unguarded assumptions).
4. Covers count divergence scenarios (token estimates versus real tokens, counts of files or lines).
5. Considers interaction effects when features or components combine.

Floor rule: a variant scoring below 1 of 5 on the last dimension is ineligible as the base variant.

## Output format (one row per criterion per variant)

| Dimension | # | Variant | Verdict | Evidence (quote or section, or "none found: searched ...") |
