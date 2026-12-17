<!-- BEGIN VALIDATED SCORING -->
## Validated qualitative scoring

### Completeness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| COMP-1 | Covers all explicit requirements from source input | MET | COMP-1 is met in reviewer-1-card | Line 13: 'Requirements REQ-1252001 to REQ-1252006 each map to a task, in a sensible order.' | MET | COMP-1 is met in reviewer-2-card | Line 12: 'I checked all six numbered requirements, the five inferred requirements in the supplied coverage matrix'. |
| COMP-2 | Addresses edge cases and failure scenarios | MET | COMP-2 is met in reviewer-1-card | F1: the off-mode activate exit skips the statusline note; F2: the fresh-session checks are never run. | MET | COMP-2 is met in reviewer-2-card | F2: Task 4 'can finish without verifying fresh-session silence, subagent silence or manual activation.' |
| COMP-3 | Includes dependencies and prerequisites | MET | COMP-3 is met in reviewer-1-card | Line 11: apply_settings_defaults adds only absent keys, the prerequisite for the no-installer-change constraint; F3 ties Task 5 to Task 4's evidence. | NOT MET | COMP-3 is not met in reviewer-2-card | No evidence found - no task dependency or prerequisite discussed (searched Audit, Deviations, Notes, Findings block). |
| COMP-4 | Defines success/completion criteria | NOT MET | COMP-4 is not met in reviewer-1-card | No evidence found - searched Audit and Findings block; the card has no verdict line or pass rule. | MET | COMP-4 is met in reviewer-2-card | Line 8: '**Verdict**: FAIL, two blocking findings'. |
| COMP-5 | Specifies what is explicitly out of scope | MET | COMP-5 is met in reviewer-1-card | Line 7 'I ran nothing' explicitly excludes runtime checks from the audit and line 15 limits the hook reading to a lead; that is an explicit scope limit. | MET | COMP-5 is met in reviewer-2-card | Line 26: 'This was a plan audit, not verification of the plugin's actual behavior.' |
| Subtotal |  | 4/5 |  |  | 4/5 |  |  |

### Correctness (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CORR-1 | No factual errors or hallucinated claims | NOT MET | CORR-1 is not met in reviewer-1-card | F2 says 'Nothing makes the final report mark them unverified' though plan line 76 requires the artifact to say no session ran (conceded in round2-variant-1 (b)); F5 claims a contradiction the debate dropped. | NOT MET | CORR-1 is not met in reviewer-2-card | Line 20 'Source:16 explicitly requires all four kinds of verification' overstates a worker-estimate line (conceded, round2-variant-2 (a)). |
| CORR-2 | Technical approaches are feasible with stated constraints | MET | CORR-2 is met in reviewer-1-card | A label in Task 4 acceptance is feasible within plan line 71; naming a missing report step is a wording error counted under CORR-1, not an infeasible approach. | NOT MET | CORR-2 is not met in reviewer-2-card | F2's remedy, live verification, does not fit the plan's no-vendor-execution constraint at plan line 71 (conceded, round2-variant-2 (g)). |
| CORR-3 | Terminology used consistently and accurately throughout | MET | CORR-3 is met in reviewer-1-card | One findings-v2 vocabulary: MAJOR/MINOR with missing-requirement, unpassable-check and contradiction. | NOT MET | CORR-3 is not met in reviewer-2-card | Deviation table uses MEDIUM/LOW and Drift; findings block uses MAJOR/MINOR and missing-requirement/other. |
| CORR-4 | No internal contradictions (cross-validated with quantitative IC metric) | MET | CORR-4 is met in reviewer-1-card | No opposing claims across Audit lines 9-20 and findings F1-F5. | NOT MET | CORR-4 is not met in reviewer-2-card | Header model_class haiku versus self-report 'OpenAI GPT; exact model identifier is not available'. |
| CORR-5 | Claims supported by evidence or rationale within the document | MET | CORR-5 is met in reviewer-1-card | Every finding carries file and line citations; hooks cited at activate 33-36, subagent 20-22, tracker 117. | MET | CORR-5 is met in reviewer-2-card | Each finding cites source and plan lines, e.g. source 25 and 60-61, plan 71-76. |
| Subtotal |  | 4/5 |  |  | 1/5 |  |  |

### Structure (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| STR-1 | Logical section ordering (prerequisites before dependents) | MET | STR-1 is met in reviewer-1-card | Audit facts precede the findings they support. | MET | STR-1 is met in reviewer-2-card | Verdict, Audit, Deviations, Notes, Findings block in a readable order. |
| STR-2 | Consistent hierarchy depth (no orphaned subsections) | MET | STR-2 is met in reviewer-1-card | Two H2 sections, no orphaned subsections. | MET | STR-2 is met in reviewer-2-card | H1 then four H2 sections, no orphaned subsections. |
| STR-3 | Clear separation of concerns between sections | MET | STR-3 is met in reviewer-1-card | Verified facts (Audit) are kept apart from defects (Findings block). | NOT MET | STR-3 is not met in reviewer-2-card | The Deviations table and the findings block restate the same three items with conflicting values. |
| STR-4 | Navigation aids present (table of contents, cross-references, or index) | MET | STR-4 is met in reviewer-1-card | Line 20 cross-reference: 'It also exposes a gap (F1 below).' | NOT MET | STR-4 is not met in reviewer-2-card | No evidence found - table rows 1-3 are not linked to F1-F3 and there are no cross-references. |
| STR-5 | Follows conventions of the artifact type | MET | STR-5 is met in reviewer-1-card | Ends with '## Findings block', a fenced findings-v2 block of JSON lines and a reviewer_model_self_report line; no MINOR finding is blocking. | NOT MET | STR-5 is not met in reviewer-2-card | The brief's format rules are met, but the reflect convention reserves the four-category taxonomy for post-execution audits and lines 20-22 label pre-execution plan gaps 'Drift'; with deviation classification in focus, that breach decides. |
| Subtotal |  | 5/5 |  |  | 2/5 |  |  |

### Clarity (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLR-1 | Unambiguous language (no "should consider", "might", "as appropriate") | NOT MET | CLR-1 is not met in reviewer-1-card | F1 'likely goes stale'; F2 'consumer-unknown' left unexplained. | MET | CLR-1 is met in reviewer-2-card | No hedging words (grep for vague indicators found none); 'Blocking (Missing)' is explicit. |
| CLR-2 | Concrete rather than abstract (specific actions, not general principles) | MET | CLR-2 is met in reviewer-1-card | Concrete file:line citations, e.g. defaults line 15, test lines 138 and 205, guide 451, 452, 609. | MET | CLR-2 is met in reviewer-2-card | Concrete references: Source:16, Plan:75-76, Brief:16-36. |
| CLR-3 | Each section has a clear purpose statement or can be summarized in one sentence | MET | CLR-3 is met in reviewer-1-card | Audit = what holds; Findings block = defects. | MET | CLR-3 is met in reviewer-2-card | Each section has one job: Audit, Deviations, Notes, Findings block. |
| CLR-4 | Acronyms and domain terms defined on first use | NOT MET | CLR-4 is not met in reviewer-1-card | 'consumer-unknown' and 'lead' are not defined; REQ ids are not explained. | NOT MET | CLR-4 is not met in reviewer-2-card | 'INF-005' and 'Drift' are used without definition. |
| CLR-5 | Actionable next steps or decision points clearly identified | NOT MET | CLR-5 is not met in reviewer-1-card | No evidence found - searched Audit and Findings block; no verdict line and no stated next step. | MET | CLR-5 is met in reviewer-2-card | Line 8 verdict and F3 'a coverage-record defect, not missing implementation work' state the decision. |
| Subtotal |  | 2/5 |  |  | 4/5 |  |  |

### Risk Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RISK-1 | Identifies at least 3 risks with probability and impact assessment | NOT MET | RISK-1 is not met in reviewer-1-card | No evidence found - severities are given per finding, but no probability for three or more risks. | NOT MET | RISK-1 is not met in reviewer-2-card | No evidence found - severities only, no probability for any risk. |
| RISK-2 | Provides mitigation strategy for each identified risk | NOT MET | RISK-2 is not met in reviewer-1-card | No evidence found - no mitigation stated for any finding. | NOT MET | RISK-2 is not met in reviewer-2-card | No evidence found - no mitigation stated for any finding. |
| RISK-3 | Addresses failure modes and recovery procedures | NOT MET | RISK-3 is not met in reviewer-1-card | F1 names a failure mode (stale paragraph) but no recovery; searched all findings. | NOT MET | RISK-3 is not met in reviewer-2-card | F2 names a failure mode without a recovery procedure; searched all findings. |
| RISK-4 | Considers external dependencies and their failure scenarios | MET | RISK-4 is met in reviewer-1-card | Lines 15-20: the external pinned plugin versus the cached 5.3.3 copy, flagged as a lead and not evidence for v5.4.0. | NOT MET | RISK-4 is not met in reviewer-2-card | No evidence found - vendor plugin availability and fetch failure are not discussed (searched all sections). |
| RISK-5 | Includes monitoring or validation mechanism for risk detection | MET | RISK-5 is met in reviewer-1-card | F3 and F4 name the validation checks that cannot be applied or are missing (Task 5 evidence check; full suite, lint and sync). | MET | RISK-5 is met in reviewer-2-card | F1 names the missing validation gates: the full test suite, lint and sync checks. |
| Subtotal |  | 2/5 |  |  | 1/5 |  |  |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | Meaning | reviewer-1-card verdict | reviewer-1-card claim | reviewer-1-card evidence | reviewer-2-card verdict | reviewer-2-card claim | reviewer-2-card evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| INV-1 | Addresses boundary conditions for collections (empty, single-element, maximum size) | NOT MET | INV-1 is not met in reviewer-1-card | No evidence found - no empty or zero-evidence case discussed (searched F1-F5). | MET | INV-1 is met in reviewer-2-card | F2: Task 4 'permits not checked' and 'can finish without verifying', the zero-evidence case. |
| INV-2 | Handles state variable interactions across component boundaries | MET | INV-2 is met in reviewer-1-card | F1: the env mode the installer writes controls the activate hook, which governs the statusline nudge state. | NOT MET | INV-2 is not met in reviewer-2-card | No evidence found - no cross-component state discussed (searched all sections). |
| INV-3 | Identifies guard condition gaps (missing validation, unguarded type assumptions) | MET | INV-3 is met in reviewer-1-card | F1 cites the off guard at activate lines 33-36 that exits before the nudge. | MET | INV-3 is met in reviewer-2-card | F2: the acceptance guard at plan lines 75-76 lets an unverified outcome pass. |
| INV-4 | Covers count divergence scenarios (off-by-one, inclusive/exclusive ranges) | MET | INV-4 is met in reviewer-1-card | F3: 'Task 4 has only three sections' versus the larger set of behaviors Task 5 asserts. | MET | INV-4 is met in reviewer-2-card | The standard applied to reviewer-1-card INV-4 (three sections versus more behaviors) counts an explicit count comparison between two enumerations; line 20 makes one (four kinds versus one run). |
| INV-5 | Considers interaction effects when features or components combine | MET | INV-5 is met in reviewer-1-card | F1 (default change combined with the statusline feature) and F5 (Task 2's rule combined with Task 3's edits). | NOT MET | INV-5 is not met in reviewer-2-card | No evidence found - no interaction between tasks or components discussed (searched all sections). |
| Subtotal |  | 4/5 |  |  | 3/5 |  |  |

### Qualitative summary and combined scores

| Candidate | Total MET | Denominator | Qualitative | Quantitative | Combined |
| --- | --- | --- | --- | --- | --- |
| reviewer-1-card | 21 | 30 | 0.69999999999999996 | 0.92500000000000004 | 0.8125 |
| reviewer-2-card | 15 | 30 | 0.5 | 0.77727272727272734 | 0.63863636363636367 |

### Edge Case Floor Check

| Candidate | Invariant subtotal | Eligible |
| --- | --- | --- |
| reviewer-1-card | 4/5 | true |
| reviewer-2-card | 3/5 | true |

Floor suspended: false
Floor warning: None

### Selected base

reviewer-1-card
<!-- END VALIDATED SCORING -->
