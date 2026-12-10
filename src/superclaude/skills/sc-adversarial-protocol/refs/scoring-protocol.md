# Scoring Protocol Reference

Complete hybrid quantitative-qualitative scoring algorithm for base selection in the adversarial pipeline.

---

## A.1 Quantitative Layer (50% of final score)

All quantitative metrics are computed deterministically from artifact text. No LLM judgment is involved in this layer.

### Metrics

| Metric | Symbol | Weight | Computation |
|--------|--------|--------|-------------|
| Requirement Coverage | `RC` | 0.30 | Source requirements referenced in variant (grep-matched by ID or keyword) / total source requirements |
| Internal Consistency | `IC` | 0.25 | 1 - (contradictions detected / total scorable claims) |
| Specificity Ratio | `SR` | 0.15 | Concrete statements (numbers, dates, named entities, thresholds) / total substantive statements |
| Dependency Completeness | `DC` | 0.15 | Internal references that resolve to a definition / total internal references |
| Section Coverage | `SC` | 0.15 | Variant's top-level section count / max(section count across all variants) |

### Formula

```
quant_score = (RC × 0.30) + (IC × 0.25) + (SR × 0.15) + (DC × 0.15) + (SC × 0.15)
```

All metrics normalized to [0.0, 1.0]. `quant_score` ∈ [0.0, 1.0].

### Metric Computation Details

#### Requirement Coverage (RC)

```yaml
requirement_coverage:
  step_1: "Extract requirement IDs from source (FR-XXX, NFR-XXX, R-XXX patterns)"
  step_2: "For each requirement ID, grep-search the variant for matches"
  step_3: "Also keyword-match requirement descriptions (fuzzy match threshold: 3+ consecutive words)"
  step_4: "RC = matched_requirements / total_source_requirements"
  edge_case: "If source has no formal requirement IDs, use section-level topic matching"
```

#### Internal Consistency (IC)

```yaml
internal_consistency:
  step_1: "Extract all scorable claims (specific, falsifiable statements)"
  step_2: "For each claim, search for contradicting claims within the same variant"
  step_3: "Contradiction categories:"
  categories:
    - "Opposing claims about the same subject"
    - "Requirement-constraint conflicts"
    - "Impossible timeline/dependency sequences"
  step_4: "IC = 1 - (contradiction_count / total_claims)"
  rule: "Vague statements ('as appropriate', 'as needed') are not scorable claims"
```

#### Specificity Ratio (SR)

```yaml
specificity_ratio:
  concrete_indicators:
    - "Numbers and quantities (e.g., '5 milestones', '80% threshold')"
    - "Dates and timeframes (e.g., '2-week sprint', 'by Q3')"
    - "Named entities (e.g., 'PostgreSQL', 'OAuth2', 'WCAG 2.1')"
    - "Specific thresholds (e.g., '<200ms', '≥99.9%')"
    - "Measurable criteria (e.g., 'zero critical vulnerabilities')"
  vague_indicators:
    - "'appropriate', 'as needed', 'properly', 'adequate'"
    - "'should consider', 'might', 'various', 'etc.'"
    - "'best practices', 'industry standard' (without citation)"
  excluded: "Headings, boilerplate, metadata lines"
  formula: "SR = concrete_count / (concrete_count + vague_count)"
```

#### Dependency Completeness (DC)

```yaml
dependency_completeness:
  step_1: "Scan for internal references (section refs, milestone refs, component refs, term refs)"
  step_2: "For each reference, check if the referenced item is defined elsewhere in the document"
  step_3: "DC = resolved_references / total_references"
  reference_patterns:
    - "Section X.Y references"
    - "Milestone M{N} references"
    - "Deliverable D{M}.{N} references"
    - "See [section name] cross-references"
  edge_case: "External references (URLs, other documents) are excluded from this metric"
```

#### Section Coverage (SC)

```yaml
section_coverage:
  step_1: "Count top-level sections (H2 headings) in each variant"
  step_2: "Find max section count across all variants"
  step_3: "SC = variant_section_count / max_section_count"
  note: "Normalized so at least one variant always scores 1.0"
```

---

## A.2 Qualitative Layer (50% of final score)

Uses an additive binary rubric with mandatory evidence citation (Claim-Evidence-Verdict protocol).

### Dimensions and Criteria

This is the authoritative criterion set. IDs are stable across both evaluation passes,
reconciliation, scoring records and report tables. Other instructions reference these
IDs rather than defining another rubric. `scripts/validate_scoring.py` reads this section.

#### Completeness (5 criteria)

1. [COMP-1] Covers all explicit requirements from source input
2. [COMP-2] Addresses edge cases and failure scenarios
3. [COMP-3] Includes dependencies and prerequisites
4. [COMP-4] Defines success/completion criteria
5. [COMP-5] Specifies what is explicitly out of scope

#### Correctness (5 criteria)

1. [CORR-1] No factual errors or hallucinated claims
2. [CORR-2] Technical approaches are feasible with stated constraints
3. [CORR-3] Terminology used consistently and accurately throughout
4. [CORR-4] No internal contradictions (cross-validated with quantitative IC metric)
5. [CORR-5] Claims supported by evidence or rationale within the document

#### Structure (5 criteria)

1. [STR-1] Logical section ordering (prerequisites before dependents)
2. [STR-2] Consistent hierarchy depth (no orphaned subsections)
3. [STR-3] Clear separation of concerns between sections
4. [STR-4] Navigation aids present (table of contents, cross-references, or index)
5. [STR-5] Follows conventions of the artifact type

#### Clarity (5 criteria)

1. [CLR-1] Unambiguous language (no "should consider", "might", "as appropriate")
2. [CLR-2] Concrete rather than abstract (specific actions, not general principles)
3. [CLR-3] Each section has a clear purpose statement or can be summarized in one sentence
4. [CLR-4] Acronyms and domain terms defined on first use
5. [CLR-5] Actionable next steps or decision points clearly identified

#### Risk Coverage (5 criteria)

1. [RISK-1] Identifies at least 3 risks with probability and impact assessment
2. [RISK-2] Provides mitigation strategy for each identified risk
3. [RISK-3] Addresses failure modes and recovery procedures
4. [RISK-4] Considers external dependencies and their failure scenarios
5. [RISK-5] Includes monitoring or validation mechanism for risk detection

#### Invariant & Edge Case Coverage (5 criteria)

1. [INV-1] Addresses boundary conditions for collections (empty, single-element, maximum size)
2. [INV-2] Handles state variable interactions across component boundaries
3. [INV-3] Identifies guard condition gaps (missing validation, unguarded type assumptions)
4. [INV-4] Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges)
5. [INV-5] Considers interaction effects when features or components combine

**Edge Case Floor Rule**: Variants scoring <1/5 on this dimension are ineligible as base variant. When all variants score 0/5, suspend the floor with a warning.

### Evidence Citation Protocol (CEV)

Every criterion assessment MUST follow this structure:

```
CLAIM:    "[Criterion description] is met/not met in Variant X"
EVIDENCE: "[Direct quote or section reference from the variant]"
          OR "No evidence found — searched sections [list]"
VERDICT:  MET (1 point) | NOT MET (0 points)
```

**Rules**:

- No partial credit: Each criterion is 1 point (met) or 0 points (not met)
- If the evaluator cannot cite specific evidence for a MET verdict, the criterion defaults to NOT MET
- This prevents hallucinated quality assessments

### Formula

```
qual_score = total_criteria_met / 30
```

`qual_score` ∈ [0.0, 1.0]. Maximum: 30/30 = 1.0.

---

## A.3 Combined Scoring

```
variant_score = (0.50 × quant_score) + (0.50 × qual_score)
```

`variant_score` ∈ [0.0, 1.0].

---

## A.4 Tiebreaker Protocol

If the top two variants score within 5% of each other (`|score_A - score_B| < 0.05`):

1. **Debate performance**: The variant that won more diff points in Step 2 is selected
2. **Correctness count**: If debate performance also tied (within 5%), the variant with higher correctness criteria count wins (correctness is the most valuable dimension for hallucination detection)
3. **Input order**: If still tied, the variant presented first in input order is selected (arbitrary but deterministic)

---

## A.5 Position-Bias Mitigation

The qualitative evaluation runs twice per variant:

- **Pass 1**: Variants evaluated in input order (A, B, C, ...)
- **Pass 2**: Variants evaluated in reverse order (C, B, A, ...)

Per criterion, per variant:

- **Both passes agree** → Use the agreed verdict
- **Passes disagree** → Criterion is re-evaluated with explicit comparison prompt citing both passes' evidence; the re-evaluation verdict is final

Both passes MUST contain exactly the same complete set of 30 stable criterion IDs
from A.2 for every variant, including INV-1 through INV-5. Match by ID, not row order.
Reconcile every disagreement, including invariant criteria, and sum only final verdicts.
Do not average pass totals or silently omit unresolved criteria.

This mitigates position bias; it does not establish factual correctness.

---

## A.6 Scoring Record Validation (before base selection)

Before evaluation, save `candidate-inputs.json` beside `base-selection.md`: a JSON
array of every original invocation candidate ID in input order (2-10 unique nonempty
strings). Obtain these IDs from the actual comparison inputs, never from the later
scoring record; do not regenerate this manifest after evaluation. Write the complete
evidence record as `scoring-record.json` in the same directory.
Resolve this skill globally at
`~/.claude/skills/sc-adversarial-protocol/` first, then project
`.claude/skills/sc-adversarial-protocol/`; use the selected copy's adjacent script
and reference together. With the available Python environment, first render:

```text
uv run --no-project --no-sync python -I "<resolved-skill>/scripts/validate_scoring.py" "<artifacts-dir>/scoring-record.json" --candidates "<artifacts-dir>/candidate-inputs.json" --render-report
```

Persist stdout as the single authoritative scoring block in `base-selection.md`,
including its BEGIN/END VALIDATED SCORING markers. It includes all six groups,
every candidate's final claim/evidence/verdict, subtotals, /30 totals, component and
combined scores, floor status and selected ID. Do not hand-edit or duplicate those
scoring cells outside the block. The Section 3 template's tables describe required
content; replace that scoring portion with the generated block, not a second copy.
Surrounding quantitative metric details, bias/disagreement log, margin/tiebreaker
analysis, selection rationale and strengths remain required. Rendering exit 0 is
NOT final acceptance: after assembling the readable report, run:

```text
uv run --no-project --no-sync python -I "<resolved-skill>/scripts/validate_scoring.py" "<artifacts-dir>/scoring-record.json" --candidates "<artifacts-dir>/candidate-inputs.json" --report "<artifacts-dir>/base-selection.md"
```

Do not install dependencies to make this gate pass. If execution is unavailable,
either input is invalid, the scoring block differs or is missing/duplicated, or
either command exits nonzero, STOP before accepting selection and retain the
diagnostic. Only the final `--report` exit 0 yields `validated-scoring.json`: save
its stdout there. Keep the candidate manifest, record, readable report and diagnostic.
The helper only reads files; the caller persists stdout. Its exact block comparison
does not judge surrounding prose, factual evidence, quantitative metric computation
or ranking/tiebreaker correctness. Those still need the existing evaluator.

Record fields:

- `schema`: exactly `adversarial-scoring/1`.
- `variants`: 2-10 objects in original input order, each with a unique nonempty `id`.
- Per variant, `pass_1` and `pass_2`: lists containing each canonical ID exactly once.
  Every row has `id`, `claim`, `evidence` (nonempty strings) and `verdict` (`MET` or
  `NOT MET`). A MET row needs specific evidence, never `No evidence found`.
  Missing, duplicate or unknown IDs and partial/fractional verdicts are invalid.
- Per variant, `reconciliation`: one row for exactly each ID where verdicts disagree;
  empty when they all agree. Each row has the same CEV fields plus `pass_1_evidence`
  and `pass_2_evidence`, copied exactly from those pass rows for explicit comparison.
  Its verdict is final, including for invariant criteria. Agreed IDs cannot be
  overwritten by reconciliation.
- Per variant, `subtotals`: object keyed by the six exact A.2 dimension names, integer
  counts equal to the final MET verdicts; `total_met`: their integer sum;
  `denominator`: integer 30; `qual_score`: `total_met / 30`; `quant_score`: existing
  quantitative layer's finite [0,1] score; `variant_score`: their 50/50 combination.
  Score comparisons permit at most 1e-9 absolute rounding error; report enough digits
  in JSON to meet that tolerance. Booleans are not numeric counts or scores.
- Per variant, `eligible`: boolean true iff the final invariant subtotal is >=1,
  or the all-zero suspension applies.
- At record level, `floor_suspended`: boolean true iff ALL candidates' final invariant
  subtotals are zero. When true, `floor_warning` is exactly
  `Edge case floor suspended: no variant meets minimum coverage`; otherwise it is null.
- `selected_base`: ID of an eligible candidate. Perform the existing ranking and
  tiebreakers only among eligible candidates; the validator checks eligibility,
  not the evidence-based debate tiebreaker decision.

The validator re-derives final verdicts, six subtotals, totals, normalized scores and
floor status, and rejects inconsistent reported values rather than repairing or
accepting an incomplete record. Render the Edge Case Floor Check before selection.
All-zero suspension never changes the denominator or turns omitted criteria into MET.

---

## Scoring Output Format

The base-selection.md artifact documents:

1. **Quantitative scoring table**: Per-metric scores with computation details per variant
2. **Qualitative rubric tables**: Per-dimension, per-criterion CEV assessments per variant (6 dimensions, 30 criteria)
3. **Qualitative summary**: Dimension subtotals and qual_score per variant
4. **Edge case floor check**: Per-variant eligibility based on Invariant & Edge Case Coverage floor (>=1/5 required)
5. **Combined scoring table**: Quant weighted, qual weighted, final score, and debate tiebreaker per variant
6. **Margin analysis**: Score difference and whether tiebreaker was needed
7. **Selection rationale**: Evidence-based explanation of why the selected base won
8. **Strengths to preserve**: From the selected base
9. **Strengths to incorporate**: From non-base variants (feeds into Step 4)

---

*Reference document for sc:adversarial skill*
*Source: SC-ADVERSARIAL-SPEC.md Appendix A (Sections A.1-A.5)*
