# Base selection

## Quantitative scoring (50% weight)

The source requirements are the nine items a card had to rule on or report (four earlier
blockers, three card findings, verdict, confidence). The cards are YAML with no H2
headings, so section coverage counts top-level keys.

| Metric | Weight | Variant 1 | Variant 2 | How computed |
|--------|--------|-----------|-----------|--------------|
| Requirement coverage | 0.30 | 1.00 | 1.00 | 9 of 9 items present in each |
| Internal consistency | 0.25 | 1.00 | 1.00 | no contradiction found inside either card |
| Specificity | 0.15 | 1.00 | 1.00 | no listed vague phrase in either card |
| Dependency completeness | 0.15 | 1.00 | 1.00 | every internal finding id resolves |
| Section coverage | 0.15 | 1.00 | 1.00 | 6 of 6 top-level keys |

## Position-bias mitigation

Two separate agents scored in opposite card order, neither seeing the other. 60 of 60
criterion verdicts agreed: 0 disagreements, 0 reconciliations.

<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | variant-1-analyzer-haiku verdict | variant-1-analyzer-haiku claim | variant-1-analyzer-haiku evidence | variant-2-qa-opus verdict | variant-2-qa-opus claim | variant-2-qa-opus evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | NOT MET | Covers all explicit source requirements. | No evidence found: no ruling on the retry --attempt item, the login-token item, or F5-F8 and Q2. | NOT MET | Covers all explicit source requirements. | No evidence found: no ruling on the retry --attempt item (Task 3) or F5-F8 and Q2. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | Addresses edge cases and failures. | N1: "add an oversized damaged-summary case." | MET | Addresses edge cases and failures. | N1: "say what to do with raw output that only quotes a header." |
| COMP-3 | Includes dependencies and prerequisites | MET | Includes dependencies and prerequisites. | N3: "test_implement_commit_rules.py:732-734 pins the edited wording and Task 2 does not run it". | MET | Includes dependencies and prerequisites. | N3: "test_implement_commit_rules.py:732 pins the edited bullet but plan:70 omits it." |
| COMP-4 | Defines success/completion criteria | NOT MET | Defines success or completion criteria. | No evidence found: fix fields list actions, with no pass or done condition. | MET | Defines success or completion criteria. | QA1 fix: "show the named re-run leaves it broken and the unnamed one passes." |
| COMP-5 | Specifies what is explicitly out of scope | NOT MET | Specifies what is out of scope. | No evidence found: no field states anything excluded. | NOT MET | Specifies what is out of scope. | No evidence found: no field states anything excluded from the work or review. |
| Subtotal |  | 2/5 |  |  | 3/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | variant-1-analyzer-haiku verdict | variant-1-analyzer-haiku claim | variant-1-analyzer-haiku evidence | variant-2-qa-opus verdict | variant-2-qa-opus claim | variant-2-qa-opus evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | MET | No factual errors or invented claims. | Spot check holds: vcs_evidence.py:144-155, refs/evidence.md:5, test_implement_commit_rules.py:732-734, plan:61 match. | MET | No factual errors or invented claims. | Spot check holds: commit-step.md:149-150, test_implement_commit_rules.py:732, sc-git-protocol/SKILL.md:62, plan:97 and 105-106. |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | Approaches are feasible within constraints. | N2 fix: "Cited check before the repair; if cited, keep the file and report it." | MET | Approaches are feasible within constraints. | N2 fix: "Re-run only when the file is uncited and proven new; otherwise leave and report". |
| CORR-3 | Terminology used consistently and accurately throughout | MET | Terminology is consistent and accurate. | "header refusal", "size refusal", "damaged summary" used consistently in N1. | MET | Terminology is consistent and accurate. | N1 uses "H1", "E1" and "oversized damaged" consistently with the code's rule names. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | No internal contradictions. | "verdict: FAIL" agrees with two findings graded Blocking. | MET | No internal contradictions. | "verdict: PASS" agrees with findings graded only Medium or Note. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | Claims are supported by evidence. | Each finding cites lines, e.g. N2 "(plan:61; cli.py:270-290; refs/evidence.md:5)". | MET | Claims are supported by evidence. | Findings cite lines, e.g. N2 "(refs/evidence.md:23-29)", "(refs/commit-step.md:150)". |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | variant-1-analyzer-haiku verdict | variant-1-analyzer-haiku claim | variant-1-analyzer-haiku evidence | variant-2-qa-opus verdict | variant-2-qa-opus claim | variant-2-qa-opus evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | Logical ordering. | verdict and prior precede findings; Blocking N1, N2 precede Medium N3. | MET | Logical ordering. | verdict and prior precede findings; N1-N3, then new QA1-QA4, Note last. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | Consistent hierarchy depth. | Every finding has the same fields: id, ruling, grade, claim, fix. | MET | Consistent hierarchy depth. | Every finding has the same fields: id, ruling, grade, claim, fix. |
| STR-3 | Clear separation of concerns between sections | MET | Clear separation of concerns. | "prior:" rulings are separate from "findings:"; claim separate from fix. | MET | Clear separation of concerns. | "prior:" separate from "findings:"; ruling "holds" versus "new"; claim versus fix. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | Navigation aids present. | Finding ids N1-N3 and cross-references such as "plan:30-38". | MET | Navigation aids present. | Finding ids N1-QA4 and cross-references such as "plan:105-106". |
| STR-5 | Follows conventions of the artifact type | MET | Follows review card conventions. | Fields persona, verdict, confidence_self, prior and graded findings. | MET | Follows review card conventions. | Fields persona, verdict, confidence_self, prior and graded findings. |
| Subtotal |  | 5/5 |  |  | 5/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | variant-1-analyzer-haiku verdict | variant-1-analyzer-haiku claim | variant-1-analyzer-haiku evidence | variant-2-qa-opus verdict | variant-2-qa-opus claim | variant-2-qa-opus evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | MET | Unambiguous language. | N1 fix: "Header check before the size check and before the generated-file early return"; no hedges. | MET | Unambiguous language. | QA2 fix: "Exempt the no-dots case; require failure by leaked part or wrong count."; no hedges. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | Concrete rather than abstract. | N3 fix: "Add it to Task 2's checks." | MET | Concrete rather than abstract. | QA3 fix: "Small-window case with sk- plus 20 characters running into a login token." |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | Each section summarizable in one sentence. | Each finding holds one issue, e.g. N3 about one unrun pinning test. | MET | Each section summarizable in one sentence. | Each finding has one main issue, e.g. QA3: "has no test (plan:97)." |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | Terms defined on first use. | No evidence found: "no-wrap exception", "Cited check" and F1, Q1 are never defined. | NOT MET | Terms defined on first use. | No evidence found: "H1/E1", "Q1b", "Q6b" and "F3" are never defined. |
| CLR-5 | Actionable next steps or decision points clearly identified | MET | Actionable next steps identified. | Every finding has a "fix:" field, e.g. "Add it to Task 2's checks." | MET | Actionable next steps identified. | Every finding has a "fix:" field, e.g. "State H1 before E1". |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | variant-1-analyzer-haiku verdict | variant-1-analyzer-haiku claim | variant-1-analyzer-haiku evidence | variant-2-qa-opus verdict | variant-2-qa-opus claim | variant-2-qa-opus evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | Three risks with probability and impact. | No evidence found: grades give severity only; no probability for any finding. | NOT MET | Three risks with probability and impact. | No evidence found: grades give severity only; no probability for any finding. |
| RISK-2 | Provides mitigation strategy for each identified risk | MET | Mitigation for each risk. | N1, N2 and N3 each carry a "fix:" field. | MET | Mitigation for each risk. | All seven findings carry a "fix:" field. |
| RISK-3 | Addresses failure modes and recovery procedures | MET | Failure modes and recovery. | N2: re-run "can replace evidence" already cited; fix "if cited, keep the file and report it." | MET | Failure modes and recovery. | N2 fix: "otherwise leave and report; state the legacy case." |
| RISK-4 | Considers external dependencies and their failure scenarios | NOT MET | External dependencies and their failures. | No evidence found: only repository files and tests are discussed. | NOT MET | External dependencies and their failures. | No evidence found: only repository files and tests are discussed. |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | Validation mechanism detects risks. | N1: "add an oversized damaged-summary case." | MET | Validation mechanism detects risks. | QA1 fix: "Damage a named attempt-2.md keeping raw:" and show the outcome. |
| Subtotal |  | 3/5 |  |  | 3/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | variant-1-analyzer-haiku verdict | variant-1-analyzer-haiku claim | variant-1-analyzer-haiku evidence | variant-2-qa-opus verdict | variant-2-qa-opus claim | variant-2-qa-opus evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | MET | Boundary conditions for size or emptiness. | N1: "size-first sends an oversized damaged summary to the move/copy repair". | MET | Boundary conditions for size or emptiness. | N1 fix: "add one oversized damaged attempt-&lt;k&gt;.md row". |
| INV-2 | Handles state variable interactions across component boundaries | MET | State interactions across components. | N2: re-running replaces evidence "a brief, review or ledger already cites". | MET | State interactions across components. | N2: re-run "skips the cited check on the Q1b, Q6b and retry routes". |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | Identifies guard gaps. | N2 fix: "Cited check before the repair", a missing guard. | MET | Identifies guard gaps. | N2: missing "cited check" and "this-task-created-it proof" before re-running. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | NOT MET | Count divergence or range errors. | No evidence found: no off-by-one, range or count scenario. | NOT MET | Count divergence or range errors. | No evidence found: QA2 "wrong count" is a test assertion, not an off-by-one or range scenario. |
| INV-5 | Considers interaction effects when features or components combine | MET | Interaction effects between features. | N1: size refusal ordering bypasses "the no-wrap exception" for damaged summaries. | MET | Interaction effects between features. | QA3: "another pattern's match does not cover a candidate has no test". |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| variant-1-analyzer-haiku | 23 | 30 | 0.76666666666666672 | 1 | 0.8833333333333333 |
| variant-2-qa-opus | 24 | 30 | 0.80000000000000004 | 1 | 0.90000000000000002 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| variant-1-analyzer-haiku | 4/5 | true |
| variant-2-qa-opus | 4/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

variant-2-qa-opus
<!-- END VALIDATED SCORING -->

## Margin and tiebreaker

Variant 2 scores 0.9000, Variant 1 0.8833. The margin (0.0167) is under 0.05, so the
debate tiebreaker applies: Variant 2 won 4 points, Variant 1 won 2. Tiebreaker level 1.

## Selected base: variant-2-qa-opus

- Why: it wins the tiebreak, and its findings and fixes survived the debate except the
  grade of N2.
- Keep: N1 at Medium, N3, QA1 to QA4, the "uncited and proven new" repair fix.
- Take from Variant 1: N2 graded Blocking and the FAIL verdict.
