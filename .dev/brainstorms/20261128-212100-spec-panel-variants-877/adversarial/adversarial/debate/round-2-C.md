## Response to criticisms

1. **Approval gate excludes tests and other non-distributable files (X-003).** A and B, both rounds; C's own Round 1. **CONCEDED.** “Into distributable source” is narrower than the seed. Replace it with the seed's repository-wide copy ban, explicitly covering tests, fixtures, designs, plugin and sync-dev mirrors, installed copies, and new commands. B's Round 2 inventory makes the exposure concrete: ten product paths are outside `src/`. Neither good intentions nor FR-17 closes the loophole.

2. **No pinned baseline; comparisons cover only two newer sections (C-003, A-003).** A and B, both rounds; C itself. **CONCEDED.** Pin the baseline commit and require a complete, separate diff for every variant, with source references and a disposition for every hunk. A's newly verified drift disproves the two-section assumption. B correctly establishes that stoprule already has its own rubric-based GAP rule; applying armb's diff mechanically would be wrong.

3. **Acceptance is reviewer judgment rather than reproducible checks (C-001).** A and B, both rounds; C itself. **CONCEDED** as an execution gap, not an absence of behavioral criteria. FR-8 and FR-15 specify observable rejection cases; they do not supply executable tests. Add named tests and recorded outcomes alongside hashes and inventory checks. I also withdraw my implication that B checks only document presence: its test and sync commands are real checks, though not substitutes for consumer-specific cases.

4. **Inventory omits designs, exact paths, hashes, installer checks and an existing routing test (C-008, A-001).** A and B, both rounds; C itself. **CONCEDED.** Start with B's product inventory, add A's manifest columns, full hashes and installer verification, and distinguish new files from edits to existing files. Never overwrite an existing file from an archived snapshot. Inventory must also cover dependencies outside that product list; see new evidence.

5. **Iterate has no runner, deadline, terminal default, repeats, model-tier parity or independently frozen corpus (C-007).** A and B, both rounds; C itself. **CONCEDED.** Combine A's operational fields with B's no-renewed-iterate default and C's independent expected outcomes, safety limits and inconclusive rule. Control each candidate's baseline differences before execution; otherwise label the comparison confounded, not proof of superiority.

6. **Seed inputs are wrongly called verified evidence (X-007).** A and B, both rounds; C itself. **CONCEDED.** They are authoritative instructions and supplied claims, not verification of every underlying fact. Adopt claim-level VERIFIED, UNVERIFIED and UNDECIDABLE-BY-EVIDENCE grades, with repository references for verified facts. Preserve C's exclusion of figures whose unaffected status cannot be established.

7. **An owned unresolved mapping permits the same #520 escape as named debt (C-009).** A Round 1, withdrawn in A Round 2. **REBUTTED.** FR-11 prohibits endorsement; FR-16 prohibits unconditional instructions from pending items; drafting readiness is explicitly distinct from promotion readiness. An unresolved mapping records a blocker, not permission. Make that consequence explicit so acceptance cannot be misread.

8. **Keeping stoprule and prohibiting a separate loop may make C impossible to complete (X-002).** B both rounds; A Round 2 acknowledges the conditional conflict. **CONCEDED** on the missing resolution procedure, **REBUTTED** on weakening the prohibition. Keeping a script does not itself prove a second independent loop, but if mapping fails, report the conflict to the owner and block incompatible promotion. The findings can finish with that blocker recorded. Owner review is not silently a waiver: any changed instruction must be explicit; this debate cannot amend the binding seed.

9. **Retirement plus an explanation can authorize retained contracts (X-005).** A both rounds, B Round 2, C itself. **CONCEDED.** An explanation is evidence, not approval. Classify retained behavior as align/fold, or cite a separate approved contract decision. Retire alone ports nothing. Preserve component-level analysis without permitting it to contradict the approved outcome.

10. **Weak maintenance: no title, metadata, constraints section, stable risk/question IDs, revision log or single source (S-001, S-002, C-002).** A and B, both rounds. **CONCEDED.** Adopt A's document anchors, append-only revisions and canonical disposition table; add stable risk/question IDs and explicit constraint references. Keep C's checks for every outcome. A template's brevity does not compensate for decisions that cannot be tracked through amendment.

11. **No findings location, numeric debt register, reversible promotion unit or separate checked-plan handoff (C-012).** A and B, both rounds. **CONCEDED.** Use A's findings location under `.dev/issues/877/` and manifest-as-input boundary; add B's numbered maintenance costs, independently reversible change sets and rollback checks as constraints on the later implementation plan. Do not create a competing unchecked plan inside the findings.

12. **FR-3 weakens the final-three order; align conflates whole-variant retention and contract folding (C-004, X-001).** A and B Round 1; C itself. **CONCEDED.** Repeat the full seed order in normative requirements, require ledger to cite stoprule, and adopt B's two explicit forms of align. Presentation wording alone is weaker than an acceptance check.

13. **C has no choosing principle or proposed defaults (C-013, U-006).** B Round 1 and A's general comparison. **CONCEDED** on missing decision guidance. Adopt least-cost *equivalent* behavior, explicit maintenance costs and bounded experiments. Defaults belong among evidence-backed recommendations, not binding requirements. C already requires unresolved owners to be marked pending; no invented personal commitment is necessary.

## Updated assessment of A and B

**A, steelman.** Its field map, approved revision, canonical table and append-only history make it the strongest document foundation. Its Round 2 concessions now accommodate behavioral tests, three-way handoffs and full baseline comparisons. I increase A's standing on template and findings structure. Its explanation that promotion needs a separately checked plan is persuasive. Remaining caution: a field map is necessary but cannot establish equivalent sealing or counting behavior; prose-only verdict enforcement cannot become seed-compliant merely through an owner-decision label.

**B, steelman.** Its inventory, post-copy hashes, maintenance accounting and reversible units expose real operational risks. Round 2's existing-file distinction prevents destructive snapshot replacement. Its stoprule GAP correction also usefully limits A's generalization from armb. I now prefer B's #890 screening: it already bars measured wins and catches derived figures. However, product-path completeness is not dependency completeness, and a whole-suite test command is not proof that the consumer boundary is covered. B's #734 argument establishes a prerequisite—availability of the promoted command—not an independently binding merge-order instruction; retain the dependency and obtain the actual approved sequencing. Calling an opt-in command's missing safety behavior a feature gap does not remove the need to test it.

Neither defense displaces C's consumer rejection matrix, independent expected outcomes, or honest distinction between unavailable checks and passes.

## New evidence

I used exactly three repository verification reads: stoprule's product list and its two archived test files. No tests were executed. Below, `R` means `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/`; test paths are relative to `R`.

1. **The archived tests actively prohibit the proposed integration.** `tests/skills/test_spec_panel_stoprule.py:193–201` asserts no unattended section, exactly one refusal of the unattended option, and equality with the old base outside specified blocks. Its drift checker rejects added or removed lines, including blank lines (`105–122`). This strengthens B's fixture suspicion into direct evidence: an owner-approved integration requires coordinated test-expectation changes, not just a command edit followed by running the old suite. Preserve frozen-rubric checks while revising only approved baseline expectations.

2. **Product inventory is not a closed test dependency list.** That same file imports cap constants from `tests.skills.test_review_severity_rule` (`14–15`); the product list does not include that module. This does not prove today's repository lacks it. It proves that “all product paths exist” alone cannot establish runnable completeness. Add a transitive dependency/collection check, without automatically promoting unrelated files. The archived test already checks installer naming (`270–277`), so reuse that test rather than inventing a duplicate.

3. **Integrity success and authorization success are different.** `tests/skills/test_stoprule_script.py:1145–1160` explicitly expects a FAIL report to pass `check` with exit zero. Conversely, `1536–1553` encodes tampering that yields a finalized PASS but must fail `check`. C's five consumer conditions must therefore be tested together at the downstream gate: neither a zero exit nor a printed PASS alone permits work. These are assertions in archived tests, not observed current results.

4. **PASS is not necessarily absence of all known debt.** The behavioral test at `1272–1308` expects a late-found claim, an owner label count of one, “PASS with known debt,” and a final PASS together. C must distinguish confirmed-blocking zero from all-finding zero; its empty-versus-clean rule cannot redefine the frozen policy. Add an explicit known-debt case with the existing contract's expected outcome, and record any downstream policy conflict rather than silently changing rubric semantics.

## Shared assumptions

| Point | Position | Why |
|---|---|---|
| A-001 | QUALIFY | Product existence is necessary; imported test dependencies and existing-target edits also need verification. |
| A-002 | QUALIFY | Archives support archive decisions, not proven present installed equivalence; unchanged. |
| A-003 | REJECT | A's full diff and B's stoprule correction require per-variant reconciliation, not two-section checking. |
| A-004 | REJECT | Baseline drift and independent outcomes must be controlled before attributing measured benefit; unchanged. |
| A-005 | REJECT | Integrated compatibility is still unproven; archived tests additionally forbid unattended integration as written. |
| A-006 | REJECT | Prose alone does not preserve executable parsing, sealing or verdict guarantees; unchanged. |
| A-007 | QUALIFY | Keep approved commitments distinct from pending choices and scope-linked #549 instructions; unchanged. |

## Per-point positions (revised)

Votes compare the submitted variants, not repairs merely promised in debate.

| Point | Superior (A, B, C, TIE or NONE) | Changed from Round 1? (yes/no) | one-line evidence |
|---|---|---|---|
| S-001 | A | no | Metadata and baseline anchors make the record identifiable. |
| S-002 | B | yes | Principles, requirements and risks have the strongest explicit cross-references. |
| S-003 | TIE | no | Surface format does not establish safety. |
| C-001 | C | no | Consumer rejection and boundary criteria specify the failures acceptance must detect. |
| C-002 | A | yes | Revision history and one canonical disposition table improve maintainability. |
| C-003 | A | no | Per-contract baseline citations beat an unpinned supplied analysis. |
| C-004 | A | no | Full decision order and ledger-to-stoprule citation match the seed. |
| C-005 | A | no | Approval states and an exact approved commit; add C's partial-scope semantics. |
| C-006 | B | yes | B already bars measured wins and screens derived figures explicitly. |
| C-007 | A | no | Runner, deadline, repeats, budget parity and terminal default are explicit. |
| C-008 | B | yes | Product-derived inventory finds omitted paths; add A's manifest columns. |
| C-009 | TIE | yes | A's field map and C's invariant tests/non-endorsement rule are complementary. |
| C-010 | C | no | Both merge orders and unavailable-check status are represented. |
| C-011 | C | no | Component analysis and pending contracts prevent premature downstream instructions. |
| C-012 | A | yes | Fixed findings home, evidence index and checked-plan handoff are stronger foundations. |
| C-013 | A | yes | Recommendations belong in owner decisions, with explicit resolve-by gates. |
| X-001 | B | no | Two forms of align resolve retention-versus-fold vocabulary. |
| X-002 | C | no | No endorsed second loop or implicit exception to the seed. |
| X-003 | B | yes | Broadest explicit approval boundary, including mirrors and installed copies. |
| X-004 | C | no | Owner choice stays open and ownership is required before promotion. |
| X-005 | A | no | Retirement carries no retained behavior by explanation alone. |
| X-006 | C | no | Undecided contracts have a legitimate handoff state. |
| X-007 | A | no | Verified facts require repository evidence rather than inherited confidence. |
| A-001 | B | yes | Product inventory is the best starting audit, but not dependency closure. |
| A-002 | B | yes | Four explicit disclosure items sharpen the common uncertainty statement. |
| A-003 | NONE | no | No submitted variant mandates a full per-variant baseline diff. |
| A-004 | NONE | yes | None controls the candidate's inherited baseline before comparing effects. |
| A-005 | C | no | Consumer matrix is closest; integrated command/test compatibility remains unproved. |
| A-006 | C | no | Prose versus executable enforcement is explicitly distinguished. |
| A-007 | C | no | Pending and retired contracts cannot become unconditional implementation instructions. |
