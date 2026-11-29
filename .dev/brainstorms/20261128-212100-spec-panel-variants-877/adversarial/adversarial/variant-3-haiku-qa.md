## Purpose and scope

This specification defines the owner-reviewed decision work for five spec-panel variants: **stoprule, ledger, diffgate, ponytail, and armb**. The deliverable is a findings document that lets the owner approve or amend each disposition with its supporting evidence, dependencies, risks, and proposed verification. It is not authorization to promote files, change commands, or claim an experimental winner.

The work shall explain each variant, compare it with today's spec-panel, distinguish reusable contracts from implementation machinery, and identify what the #549 plan may port. The required review order is stoprule first, ledger second, then diffgate, ponytail, and armb. This work does not wait for #549.

Non-goals are implementing the decisions, rerunning the entire experiment archive, reconstructing missing measurements, repairing unrelated mirror drift, redesigning the shared review system, or determining the current state of unavailable installed files. Proposed tests are requirements for later authorized work, not tests reported as already passed.

## Definitions and evidence baseline

- **Today's spec-panel:** the distributable baseline identified in the supplied analysis, including `Review-loop prompts (hard gate)` and `Unattended mode`. Archived variants predate both sections.
- **Archive:** repository-held experimental material. Existence in an archive does not mean a component is distributable, installed, tested now, or approved.
- **Contract:** observable behavior or an invariant, such as a round cap, sealed evidence, fail-closed parsing, or recorded reviewer provenance. A contract is distinct from the script implementing it.
- **Align:** retain useful behavior by reconciling it with the current baseline. This may merge a contract rather than preserve a separate variant.
- **Retire:** do not promote the variant; preserve historical evidence and explicitly exclude retired contracts from downstream plans unless separately approved.
- **Iterate:** propose a bounded improvement experiment with a stated test against today's baseline. It is not a statement of demonstrated superiority.
- **Keep, merge, drop:** component-level actions accompanying the variant-level disposition. Keeping a contract does not automatically keep its command, script, or schema.
- **Blocking finding:** a finding classified under the applicable existing rules. This specification does not invent a replacement severity rubric.
- **Computed verdict:** a verdict derived and checked by the stoprule script, rather than merely written by a reviewer.

The seed brief and the two supplied evidence documents are the verified starting record. They establish archived copies, missing installed-state access, divergent ledger shapes, dependent issues, and inconclusive measured value. Their archive references may locate evidence; they do not establish that inaccessible installed files still match it.

## Functional requirements

**FR-1 — Produce five complete decision records.** The findings shall contain exactly one primary record for each named variant, with a disposition of align, retire, or iterate and component-level keep, merge, or drop actions. Unresolved implementation details shall remain visible rather than masquerading as completed decisions.

**Acceptance criterion:** A completeness check finds all five names, one disposition per record, and no component action that contradicts that disposition without an explicit explanation.

**FR-2 — Enforce the owner approval gate.** The findings shall be presented for owner approval before any variant is copied into distributable source or any command is changed. Approval shall identify the reviewed document revision, approved scope, conditions, and unresolved exclusions. Partial approval authorizes only its stated scope.

**Acceptance criterion:** The document labels itself pending approval, provides an approval-record location, and distinguishes proposed work from authorized work. No statement treats publication, silence, or an earlier experiment as approval.

**FR-3 — Preserve decision order.** Stoprule shall be addressed first, ledger second, and the remaining records afterward. The stoprule record shall carry the instructed wording **“keep and commit”**, explicitly subject to the approval gate, with the command, protocol skill, `stoprule.py`, frozen rubric, canaries, and grading agent listed. Associated tests and fixtures shall appear in its promotion inventory.

**Acceptance criterion:** The decision sequence is visible, the required stoprule inventory is complete, and “commit” is not represented as permission to commit before approval.

**FR-4 — Explain baseline differences.** Every record shall state what the variant changes and whether the current baseline already expresses that behavior. It shall address both newer baseline sections, separating missing behavior from different wording.

**Acceptance criterion:** Each comparison names both sections and assigns each a proposed treatment or an owned open question. No archived command is described as current merely because most text matches.

**FR-5 — Inventory the complete dependency surface.** The findings shall distinguish command-only armb from the four variants requiring supporting skills and scripts. They shall identify tests, fixtures, agents, rubric or canary data, and external dependencies where applicable. Ponytail's external review-skill dependency shall not be presented as repository-contained.

**Acceptance criterion:** Every proposed retained capability has its required components and availability listed; missing dependencies block a claim of runnable completeness.

**FR-6 — Restrict evidence to admissible claims.** Decision support shall use repository-verifiable evidence and only numerical figures that #890 does not touch. Each material claim shall identify its source, what it supports, and its limitations. A figure whose unaffected status cannot be established shall be excluded from comparative support.

**Acceptance criterion:** An evidence audit can trace each decision-bearing claim. Every included figure has an explicit unaffected basis; uncertain or affected figures appear only in an exclusion register, not as proof.

**FR-7 — Preserve uncertainty and negative evidence.** The findings shall retain “Convergence not proven; no validated winner,” the six absent control measurement files, and the lack of installed-state verification. Historical hash matches shall not be stretched into present installation claims. Dependency necessity shall not be mislabeled as experimental superiority.

**Acceptance criterion:** These limitations appear beside the conclusions they constrain, and no record declares a measured winner from the supplied evidence.

**FR-8 — Protect stoprule consumers.** The stoprule record shall explain the impact on #733, #734, and #731, including why an ordinary reviewer-written verdict is not a substitute. It shall specify compatibility checks for a PASS verdict, `review=N/3`, zero confirmed blocking findings, matching plan hash, and successful `stoprule.py check` exit status.

**Acceptance criterion:** The proposed test matrix includes a valid report and rejection cases for a changed plan, inconsistent count, missing sentinel, failed check, and non-PASS verdict. Unknown consumer details are labeled, not invented.

**FR-9 — Reconcile unattended behavior explicitly.** The findings shall distinguish the archived stoprule command's lack of unattended support from #734's proposed addition and today's baseline behavior. Ownership of the hard-gate merge and the unattended addition shall be recorded before promotion.

**Acceptance criterion:** A dependency table assigns an owner or an explicitly pending assignment to both changes and includes a regression check that neither section is silently lost during alignment.

**FR-10 — Preserve the frozen rubric.** Any proposed stoprule promotion shall require a byte-identical rubric copy. Adjusting thresholds, wording, encoding, or line endings shall not be treated as harmless cleanup; rubric evolution requires a separately identified version decision.

**Acceptance criterion:** The promotion checklist requires byte comparison with the archived reference. Any mismatch blocks claims of frozen-rubric compliance and is reported for owner resolution.

**FR-11 — Respect the shared finding model.** Every retained variant shall describe how its behavior fits #520's shared review panel and finding model. The findings shall not endorse a second independent review loop. Ledger's archived schema and the existing `review-ledger/1` shape shall be distinguished rather than equated by name.

**Acceptance criterion:** Each retained contract has a shared-model destination or an owned unresolved mapping. Ledger's record covers identity, severity, blocking status, counts, sealing, and round limits; unverified equivalence is marked unknown.

**FR-12 — Make ledger the second substantive decision.** Its record shall assess the sealed-ledger and owner-counting-rule contracts separately from preserving a variant command or script. It shall identify whether consolidation is feasible, unsupported by present evidence, or requires an experiment.

**Acceptance criterion:** The record includes duplicate findings, changed severity, repeated findings across rounds, and attempted changes after sealing as proposed verification cases. It does not claim these cases already pass.

**FR-13 — Evaluate the remaining variants without assuming survival.** Diffgate shall address computed changed-surface review, held-count disclosure, and per-hunk fix mapping. Ponytail shall address fix necessity, severity auditing, invalid-zero handling, and its external dependency. Armb shall be treated as the control with a naming-only difference, not presumed new capability.

**Acceptance criterion:** Each record distinguishes incremental behavior from baseline prose and explains whether each component merits retention, consolidation, or archival retirement.

**FR-14 — State a falsifiable iterate test.** Every iterate disposition shall include a hypothesis, frozen baseline revision, candidate change, representative inputs, independent expected outcomes, equal comparison conditions, metrics, success threshold, regression limits, and an inconclusive outcome rule. The threshold shall be fixed before observing results.

**Acceptance criterion:** A reviewer can determine pass, fail, or inconclusive from the proposed procedure without inventing a threshold. The procedure uses no #890-affected figures and includes both benefit and safety measurements.

**FR-15 — Include adversarial and boundary cases.** Proposed tests shall cover relevant missing, malformed, stale, duplicated, contradictory, and out-of-order evidence. Empty input shall be distinguished from a verified absence of findings. Unsupported output or failed validation shall never count as a clean pass.

**Acceptance criterion:** A case table states input condition, expected observable result, failure signal, and affected contract. It includes no-change and cross-section-change cases for changed-surface review, and absent-dependency cases where relevant.

**FR-16 — Define the #549 handoff.** The findings shall list contracts proposed for porting, contracts excluded because their variants are retired, and undecided contracts. Stoprule's cap and ledger's sealing shall receive explicit treatment without assuming either entire script must transfer.

**Acceptance criterion:** Every contract in the handoff links to a decision record and approval status. Pending or retired items cannot appear as unconditional implementation instructions.

**FR-17 — Record promotion constraints without implementing them.** Approved future work shall use canonical distributable sources, then `make sync-dev` and `make verify-sync`. It shall obey the prohibition on staging generated local mirrors, installed-path portability and dual-surface lookup rules, and applicable command mirror obligations. Tests and fixtures shall accompany retained behavior.

**Acceptance criterion:** The findings include these checks as future obligations and identify the responsible implementer. They neither copy archived primitives nor change commands as part of decision drafting.

**FR-18 — Coordinate front matter with #878.** Whichever of #877 and #878 merges second shall apply the front-matter check to the other change's command files. Required opening and closing delimiters shall be included in promotion verification.

**Acceptance criterion:** Both merge-order scenarios have a named responsibility and expected check result. An unavailable checker is a reported verification gap, not a recorded pass.

## Required per-variant decision template

Each record shall use the following fields in this order:

1. **Identity and state:** name, archived source reference, available dependencies, and installed-state uncertainty.
2. **What it does:** observable behavior, intended failure prevention, and component inventory.
3. **Comparison with today's spec-panel:** unique behavior, existing equivalent prose, missing newer sections, and compatibility concerns.
4. **Evidence assessment:** supported claims, excluded figures, missing observations, and the difference between incident evidence and a hypothesis.
5. **Proposed disposition:** align, retire, or iterate; then a component table stating keep, merge, or drop and why. Stoprule includes the required instructed record without bypassing approval.
6. **The stated test:** for iterate, the full FR-14 comparison; for align, compatibility and regression checks; for retire, checks that dependencies and downstream plans do not silently retain the retired path. Retire checks do not require deleting historical archives.
7. **Integration and downstream impact:** shared finding model, #549 handoff, affected consumers, and front-matter responsibilities.
8. **Approval and unresolved matters:** owner response, conditions, question owners, and remaining verification gaps.

A heading or claim alone is not a completed field. “Already in the baseline” requires an evidence reference and identification of whether the match is prose, executable enforcement, or both.

## Findings-document structure and acceptance review

The findings document shall contain, in order:

1. Executive summary with proposed dispositions and a prominent pending-approval notice.
2. Scope, baseline identity, terminology, and known limitations.
3. Evidence register and excluded-evidence register, including #890 screening.
4. Five decision records in the required order.
5. Cross-variant contract map and #549 port/exclude/pending list.
6. Test and regression matrix, separating proposed, executed, failed, and unavailable checks.
7. Dependency and merge-order responsibilities for #520, #733, #734, #731, and #878.
8. Risks, owned open questions, and revision-specific approval record.

The author shall perform a traceability review against FR-1 through FR-18. An acceptance reviewer shall check completeness, evidence admissibility, internal consistency, and whether each proposed test has an observable result. The owner remains the disposition authority; quality review does not replace owner approval.

Drafting is complete when every requirement maps to a document location, unsupported claims are removed or labeled, and all unresolved matters have owners. Approval readiness does not mean promotion readiness. A test plan is not a test result, and a passing document check does not demonstrate a variant's performance.

## Test surface and regression priorities

The highest-priority risk is a false clean verdict that permits unattended work on the wrong plan. Stoprule verification shall therefore emphasize stale hashes, malformed reports, missing evidence, check failures, and cap boundaries. Cases at the cap and beyond it shall have distinct expected outcomes under the existing contract; this specification does not redefine that contract.

Next are finding-accounting regressions: duplicate identity, reclassification, unresolved blocking findings hidden by aggregation, and sealed records changed after acceptance. Tests shall examine meaning as well as totals. Matching counts with different underlying findings is not sufficient evidence of compatibility.

Changed-surface review shall test omitted context, edits spanning section boundaries, empty diffs, and incorrect fix mappings. Fix auditing shall test an invalid zero result, missing external dependency, and disagreement between a proposed fix's stated necessity and its observed effect. Baseline alignment shall check that hard-gate and unattended behavior survive rather than merely retaining headings.

Any proposed comparative experiment shall record missed blocking defects, false positives, completion behavior, and review effort or budget. Fewer findings or fewer rounds alone shall not constitute a win. Where independent expected outcomes cannot be established, the experiment shall be described as exploratory and cannot settle superiority.

## Risks and controls

| Risk | Required control |
|---|---|
| Older commands overwrite newer safety behavior | Explicit section reconciliation and regression cases before promotion. |
| Script-computed verdict loses integrity | Consumer compatibility matrix, stale-plan rejection, and failed-check rejection. |
| Different ledgers appear compatible by name | Field and invariant mapping with unknowns preserved. |
| Disputed measurements bias retention | Claim-level #890 screening and exclusion of uncertain figures. |
| Archive identity becomes an installation claim | Separate archive provenance from inaccessible installed state. |
| Small command change hides a large dependency surface | Complete component inventory, including tests and external dependencies. |
| Experimental comparison rewards silence | Independent expected outcomes and missed-defect limits alongside effort measures. |
| Approval expands during implementation | Revision-specific scope and explicit conditions for partial approval. |

## Open questions and ownership

- **Owner and #734 implementer:** Does stoprule require today's hard-gate text unchanged, and who integrates it alongside the unattended addition? Resolve before command promotion.
- **Shared-panel maintainer and owner:** Can ledger sealing and counting fit the shared finding model without a second loop? Establish the mapping before endorsing consolidation.
- **Owner:** For diffgate, ponytail, and armb, is archival retirement sufficient, or should incident-backed parsing and provenance contracts move into the baseline? Decide per contract, not by variant name alone.
- **QA lead, with owner approval:** Which representative specification set, independently adjudicated outcomes, and success thresholds will make an iterate comparison meaningful? Freeze these before execution.
- **Evidence custodian and owner:** Who can supply readable installed files, and what comparison is needed to establish their relationship to repository archives? Until supplied, installed-state claims remain unverified.
- **#549 plan owner:** Which approved contracts can be ported immediately, and which must wait? Consume the decision handoff without delaying this review.
- **#877 and #878 implementers:** Who owns the cross-change front-matter run under the actual merge order? Record responsibility when the order becomes known.

Assignments describe required responsibilities, not confirmed personal commitments. Unassigned roles shall be marked pending and escalated to the owner; they shall never be silently treated as resolved.
