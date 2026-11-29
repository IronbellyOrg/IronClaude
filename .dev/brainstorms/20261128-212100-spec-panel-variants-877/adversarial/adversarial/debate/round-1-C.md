## Position summary

Variant C is the strongest safety and regression-testing foundation: it asks whether a retained behavior still works, not merely whether its files and headings exist. It is not approval-ready unchanged: adopt A's baseline and inventory precision and the bounded-experiment controls from A and B, while repairing C's narrower approval wording and evidence-status claim.

## Steelman

### Variant A

A's strongest argument is that repeatable decisions need a stable, auditable record. FR-6 requires a ledger field map with a counterpart or “no counterpart”; FR-13 requires file-level manifests; Section 8 makes guards travel with promoted files and makes the manifest the handoff. These are genuine protections against omitted dependencies, semantic drift, and later implementation guesswork. A also provides the best experiment operations in FR-11: frozen corpus, script-computed metrics, explicit budget parity, variance handling, and a deadline.

Its limits are substantive, not stylistic. C's FR-8 and FR-15 specify rejection and boundary cases that A's document-completeness checks do not. A's Section 8 permits an outside-model ledger as named debt, weakening the seed's unconditional shared-model constraint. A's FR-12 also calls sealing “known to port” while its ledger decision remains open.

### Variant B

B's strongest argument is that avoiding unnecessary machinery reduces the regression surface. P-5's “one variant per change set,” FR-10's inventory from `product-paths.txt`, hash checks, and FR-15's independently reversible changes are excellent operational controls. FR-12 makes maintenance cost visible rather than hiding thousands of script lines behind small command changes. P-6 correctly prevents experiments from lasting indefinitely.

However, P-3's “prose before code” cannot establish equivalent enforcement. A sealed record or computed verdict needs observable guarantees, not just stronger wording. FR-10's closed edit list also conflicts with an owner choosing to integrate the hard gate during promotion; B's own R-5 calls its absence a regression. C's FR-9 properly leaves that decision open but requires responsibility before promotion.

## Strengths claimed

1. **Tests protect the actual unattended consumer.** C FR-8 requires a valid report plus rejection of a changed plan, inconsistent count, missing sentinel, failed check, and non-PASS verdict. Its test priorities identify the highest-risk failure as a “false clean verdict” permitting work on the wrong plan. These are observable safety cases beyond merely listing the five consumer fields.

2. **Finding identity matters, not just matching totals.** C FR-12 covers duplicates, changed severity, repeated findings, and attempted post-seal edits. The regression priorities explicitly say “Matching counts with different underlying findings is not sufficient.” That catches a consolidation defect a schema map alone cannot exclude; combine it with A FR-6 rather than choosing either exclusively.

3. **Malformed evidence cannot become success.** C FR-15 distinguishes empty input from verified absence and requires condition, expected result, failure signal, and affected contract. It adds empty diffs, cross-section changes, and absent dependencies. This is the clearest general acceptance-test surface across the variants.

4. **Experiments must demonstrate benefit without hiding harm.** C FR-14 requires independent expected outcomes, regression limits, and an inconclusive rule. Its test priorities reject fewer findings or rounds as sufficient evidence and make experiments without independent expected outcomes “exploratory.” A's metrics are operationally stronger, but C better specifies the independent reference needed to judge correctness.

5. **Approval and verification remain separate states.** C FR-2 binds approval to a revision and scope; “publication, silence, or an earlier experiment” is not approval. Its findings structure separates proposed, executed, failed, and unavailable checks. FR-18 likewise says an unavailable checker is a gap, “not a recorded pass.” This prevents a test plan from being sold as test evidence.

6. **The seed's shared-model prohibition remains intact.** C FR-11 says the findings “shall not endorse a second independent review loop.” An owned unresolved mapping is a visible blocker, not permission to waive the seed. FR-16's pending handoff also prevents unresolved contracts from becoming unconditional #549 instructions.

## Weaknesses identified

1. **C's pre-approval boundary is too narrow.** FR-2 says “into distributable source,” while the seed Constraints forbid copying a variant into the repository. Tests, fixtures, and documentation must be explicitly covered, as A C-2 does. C's intended caution does not cure that literal loophole.

2. **C lacks reproducible baseline and promotion anchors.** Its definitions reference the supplied analysis rather than pinning the baseline commit. A FR-1/FR-8 and B's baseline metadata are superior here. C FR-5's inventory also omits explicit design-document treatment, full file hashes, target paths, and B's installer-name check. FR-17's general portability obligations are not substitutes for these concrete checks.

3. **C's iterate test can remain unresolved forever.** FR-14 has no required runner, deadline, default disposition, repetition count, or explicit model-tier parity. Its representative inputs are weaker than A FR-11's frozen path list excluding the candidate's own fixtures. Preserve C's independent reference and safety limits, but add A's operational fields and B FR-9's “never another iterate” default rule.

4. **C overstates evidence status.** Calling the seed and supplied documents “the verified starting record” confuses trusted task inputs with checked underlying facts. A FR-10's repository-based grades are better. C FR-6's conservative numerical screening should remain, but each inherited claim needs its own verification status.

5. **C's retirement semantics need tightening.** FR-1 permits contradictory component actions with an explanation, while its Retire definition excludes downstream contracts “unless separately approved.” Explanation alone must not authorize a merge. A's clean separation between retirement and alignment is easier to audit; C should require separate contract approval or classify the retained behavior as alignment.

6. **C's controls need more mechanical acceptance checks.** Its acceptance review is valuable but does not replace A's exact inventory checks or B's hash, test, and rollback evidence. C should also preserve the full final-three order in FR-3, not merely say “remaining records afterward,” and require explicit treatment of installer skip behavior. No claim is made here that any proposed check has run.

## Concessions

A wins on stable references, baseline pinning, complete manifests, schema-field traceability, and portable tests that preserve approval rules. B wins on independently reversible promotions, source-of-inventory discipline, and explicit maintenance cost. C wins on behavioral safety cases, independent expected outcomes, uncertainty handling, and respecting the seed's no-second-loop rule.

The best merged spec is therefore not C alone. Use C's safety acceptance criteria with A's reproducibility controls and B's bounded, reversible execution controls; reject exceptions that weaken seed constraints. No additional repository facts or experiment results were needed or checked for this round.

## Shared assumptions

| A-NNN | ACCEPT/REJECT/QUALIFY | reason |
|---|---|---|
| A-001 | QUALIFY | Archive completeness must be audited per required component; missing support blocks runnable-completeness claims under C FR-5. |
| A-002 | QUALIFY | Archives can support archive decisions, but present installed equivalence remains unverified under all three disclosures. |
| A-003 | REJECT | Naming two known gaps does not prove they are the only differences; require a full baseline comparison before alignment. |
| A-004 | REJECT | Isolated contract effects and an admissible corpus are not established; control baseline differences and establish independent expected outcomes first. |
| A-005 | REJECT | Unchanged algorithm compatibility after command integration is not proven; rerun consumer and boundary cases on the integrated candidate. |
| A-006 | REJECT | Prose presence does not establish executable enforcement of parsing, sealing, or verdict invariants. |
| A-007 | QUALIFY | #877 supplies approval-linked port decisions without waiting, but must distinguish existing downstream commitments from genuinely pending choices. |

## Per-point positions

| Point | Superior approach | Evidence in one line |
|---|---|---|
| S-001 | A | A metadata pins identity and baseline; C's testing section is useful but does not replace those anchors. |
| S-002 | A | A's FR/C/R/OQ IDs and single disposition table support more precise cross-checks than C's unnumbered risks. |
| S-003 | TIE | Case, tables, and “shall” do not themselves change safety; outcome semantics are assessed under X-001. |
| C-001 | C | FR-8, FR-12, FR-15 and acceptance review test behavior and failure, not only document presence. |
| C-002 | C | Template field 6 gives align regression checks and retire downstream checks, not just iterate tests. |
| C-003 | A | FR-8 pins per-contract yes/partial/no with baseline lines; C additionally distinguishes prose from enforcement. |
| C-004 | A | FR-4 requires written and presented order and a ledger-to-stoprule citation without imposing extra promotion sequencing. |
| C-005 | A | C-2 explicitly covers source, tests, docs, plugins; FR-14 supports scoped approval and an exact approved commit. |
| C-006 | C | FR-6 excludes figures of uncertain unaffected status; FR-7 forbids a supplied-evidence measured winner. |
| C-007 | A | FR-11 fixes corpus, computed loss-aware metrics, parity, repeats, failure handling, runner and deadline; add C's independent reference. |
| C-008 | A | FR-5/FR-13 plus Section 8 cover complete manifests and a lasting rubric-hash guard. |
| C-009 | C | FR-11 preserves the seed ban; FR-12 adds duplicate, reclassification and sealing cases to mapping work. |
| C-010 | C | FR-18 covers both merge orders and explicitly refuses to treat an unavailable checker as passed. |
| C-011 | C | FR-16 supports pending contracts and approval-linked handoffs; no unconditional instruction from an unresolved decision. |
| C-012 | C | Findings structure separates proposed/executed/failed/unavailable checks and requires requirement-to-document traceability. |
| C-013 | C | Ownership section says roles are not confirmed commitments and requires pending assignments to be escalated. |
| X-001 | B | Definitions explicitly map keep-and-commit and fold to align, resolving the seed vocabulary without ambiguity. |
| X-002 | C | FR-11 does not turn a forbidden second loop into approved “debt” or an exception. |
| X-003 | A | C-2 enumerates all four repository destinations; C's distributable-source wording misses tests and fixtures. |
| X-004 | C | FR-9 requires responsibility before promotion without B FR-10's premature restriction on owner-approved edits. |
| X-005 | A | RETIRE ports nothing; ALIGN handles retained contracts, avoiding explanation-only exceptions in C FR-1. |
| X-006 | C | FR-16's undecided category represents iterate and pending approval without inventing port permission. |
| X-007 | A | Repository-checked VERIFIED grading is stronger than C's blanket “verified starting record.” |
| A-001 | C | FR-5 says missing dependencies block runnable completeness, though archive completeness still requires explicit audit. |
| A-002 | TIE | A FR-2, B FR-13 and C FR-7 all disclose installed-state uncertainty. |
| A-003 | NONE | All name the two newer sections; none requires proof that no other baseline differences matter. |
| A-004 | C | FR-14's candidate change and independent expected outcomes are closest, but uncontrolled baseline differences remain a gap. |
| A-005 | C | FR-8 provides consumer rejection cases and FR-9 section regression checks; integrated-algorithm validation still needs explicit linkage. |
| A-006 | C | Template distinguishes “prose, executable enforcement, or both”; no variant fully requires equivalent enforcement after folding. |
| A-007 | C | FR-16 requires explicit treatment and approval status rather than declaring unresolved sealing unconditionally portable. |
