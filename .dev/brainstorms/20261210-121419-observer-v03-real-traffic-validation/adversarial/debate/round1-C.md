# Round 1 — Variant C, QA advocate

## Position summary

Variant C is the strongest safety and measurement base because it distinguishes confirmed loss from missing evidence, requires the scheduled integration check that iteration 4 actually specifies, and prevents the sweep itself from creating a prohibited question-text copy (C FR-002, D4, NFR-002; Authority, iteration 4). It needs concrete improvements from A's production sampling and isolation guards and B's exact-boundary control, independent source recheck and smaller publication shape; those are real coverage gains, not reasons to weaken C's completion gates.

Citation key, with all input files read in full:

- **A**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/blind/variant-A.md`.
- **B**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/blind/variant-B.md`.
- **C**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/blind/variant-C.md`.
- **Diff**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/diff-analysis.md`.
- **Seed**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/seed-brief.md`.
- **Authority**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/1172/issue-summary.md`, especially “Decided for this work (iteration 4)”.

Section and requirement references below use these aliases. No fresh Codegraph envelope was supplied, so I used Read and Glob rather than Codegraph. I independently read the relevant export, question-store, question-view and sweep-report source excerpts and the historical T17 sample; I ran no live command, test, Orca or GitHub operation.

## Steelman

### Variant A

A's strongest argument is that a validation should leave a repeatable trail, not a collection of impressions: its four-part architecture separates instruments, the isolated Run, evidence and publication (A §3), and its actor tags make responsibilities explicit (A §5). Its sustained 60-minute sampling, failed-read counts and interval peaks give substantially better ordinary-traffic coverage than C's minimum of one ordinary read (A FR-004 versus C FR-001). A also protects the live coordinator from accidental rebinding by requiring a separate terminal and stopping if none is available (A FR-003), and explicitly runs the fresh-question test before the production loop (A §9).

Those are valuable safeguards. In particular, A is right to distinguish a below-cap control from an overloaded burst (A OQ 2, FR-010), and it correctly cites historical evidence for creating and binding a test Run and sending question-type messages (A K-23; Diff X-002). These strengths survive even though its output-safety claim, loss arithmetic and schedule fallback need correction, as discussed below.

### Variant B

B's strongest argument is to remove machinery that does not improve the answer: reuse the existing identity-only question snapshot, keep a canonical record and a small extract, and use issue comments as pointers (B §1, FR-002, FR-007). It is the most concrete about discarding question-bearing stdout (B FR-002), and its 60/100/130 controls directly test both sides of the window boundary, including exactly 100 returned rows with no confirmed loss (B OQ-2, FR-004, §8).

B also gets an important distinction right: separate one-shot processes can test whether the source still returns an identity without relying on the observer's in-memory retention (B FR-005). Its third source-side check is stronger evidence of non-consumption than a retained screen row alone. Its split of session classification, worktree removability and safe-to-close fields is more explicit than either competitor's treatment (B FR-013). These are substantive QA contributions, even though one-shot source checks cannot replace the required live dashboard exercise or scheduled sweep.

## Strengths claimed

1. **C defines a defensible loss calculation, including failures of the measuring instrument.** C FR-002 counts read identities as the intersection of accepted sender identities and observed identities, keeps unmatched observations separate, and says “A send without an accepted identity is unresolved.” This prevents a successful-looking command, a duplicate observation or an unrelated old question from changing the loss count. The accepted-sent = read + lost equality applies only after complete reconciliation, not to uncertain sends. C §6 preserves an identity ledger for independent recounting; that is stronger than checking whether two summary fields agree.

2. **C does not turn a warning flag into a delivery guarantee.** C FR-002 requires an independent sender-side identity count before claiming ordinary-traffic sent or lost values, and C FR-003 says a full window is possible truncation, not proof of loss. Its checked reference S7 describes the exact-100 equality used for the warning. This handles both a full window with no loss and an incomplete experiment that never observed a full window. Neither case licenses a zero-loss claim without a denominator.

3. **C exercises the running observer rather than only a source query.** C D2 keeps the observer running, brackets the burst with successful reads, includes two drain reads and marks a burst incomplete when the sends cannot fit between reads. C FR-001 requires actual successful intervals, rather than assuming the configured interval was achieved. C NFR-003 treats restarts as new retention epochs. These requirements separate loss under the measured live polling conditions from loss induced by withholding all reads until sending finishes.

4. **C preserves the binding schedule requirement.** Authority, iteration 4, explicitly says “The owner does the V-8 check and one scheduled sweep in the same session as the real-traffic run.” C D4 accepts a manual sweep for diagnosis but not as a substitute, and records missing scheduling as an operational blocker rather than silently installing a job. This is an acceptance dependency, not a preference for more infrastructure.

5. **C catches a cross-component privacy failure that a clean observer snapshot does not prevent.** C NFR-002 and references S21/S22 distinguish the sweep writer from the observer reader: dropping the asks list when reading does not undo its earlier persistence. The independently read sweep-report module describes its JSON question field as “sanitized, never cut” and puts the blocked question in the waiting-on-person table; these are the behaviors cited in C S21 and Diff X-012. C's gate covers report history, backups and schedule logs before execution. Gitignored output and deletion after capture do not establish that no prohibited copy was created (Seed, Constraints; C NFR-002).

6. **C tests what the person can actually see.** C D3 and FR-004 require a witnessed, identity-linked first display and display after another successful read, without retaining screenshots or wording. That addresses Authority's “A person uses the observer dashboard” and REQ-1172001's “shown before and after a read,” which a machine-readable identity extract alone cannot demonstrate. This is a visibility test; it still needs B's independent after-read source check to prove non-consumption, as conceded below.

7. **C makes a live join failure explainable rather than merely countable.** C FR-007 compares exact dispatch identities after the literal prefix and records conflicting identities, time skew and Run-scope differences. It also requires at least one shared live identity to join. A table with no common identities is therefore not a vacuous V-8 pass. C FR-008 separately checks whether the observer displays the sweep's class and coverage limitations, rather than assuming identity equality proves correct presentation.

8. **C separates a successful validation from a successful product.** C §1 allows completion with evidenced defects; C §6 distinguishes completed, completed with filed defects and blocked, and says “Filing a blocker does not fabricate a missing live measurement or scheduled run.” C FR-009 requires expected versus observed behavior, a concrete regression expectation and whether the observation repeated. This prevents either a defect from invalidating sound evidence or a filed blocker from standing in for evidence that was never obtained.

## Weaknesses identified in other variants

1. **A's capture premise is unsafe for subjects, not just payload bodies.** A §2 calls the no-width record “no question text,” and A K-8 generalizes screen-only handling to the record. B FR-002 and C S12 correctly identify the distinction: the record writes each question line's text, and that text includes the subject. Diff X-001 gives the checked source chain, which I independently read. B's explicit stdout disposal is the better concrete capture instruction; avoiding width alone does not make A's output text-free.

2. **A overstates ordinary-traffic completeness.** A FR-005 publishes lost = 0 whenever no read reports a full window, while A K-22 still calls non-consuming behavior unverified. C FR-002 correctly labels loss unknown without sender-side identities. B §3 at least admits its bound comes from the same source command, but agreement between two reads of that source is not an independent count of questions that were sent. Diff X-005 documents the extra assumptions A needs; they should be checked, not hidden inside zero.

3. **A can calculate apparent loss without proving which messages were accepted.** A FR-006 uses sends exiting successfully as sent and only optionally matches returned message identities. In contrast, C FR-002 requires confirmed accepted identities and explicitly records unresolved sends. Example of the resulting test risk: if one accepted question lacks a recoverable sender identity and an unrelated old identity appears in a snapshot, aggregate subtraction cannot establish which test question was delivered. C's intersection and unmatched-identity categories prevent that ambiguity; B's sender-id sets are also better than A's exit-code denominator (B §3).

4. **A's disappearance check proves a symptom, not its claimed root cause.** A FR-008 says that if an identity is missing after the later read below 100 questions, “the read consumed it.” That conclusion skips other gates: unsuccessful source reads, parse/identity failures and display limits. C NFR-003 already treats unsuccessful reads and missing identities as incomplete; B FR-005 adds an independent source-side check. A's test-first ordering guard is good, but its issue should initially describe disappearance, not assert consumption without source evidence.

5. **Both A and B replace a decided scheduled check with a convenient manual check.** A OQ 4 allows a manual fallback; B OQ-4 says “Manual” and treats the scheduled requirement as something the owner could confirm away. Authority's final sentence in the #706 iteration-4 note explicitly requires one scheduled sweep. No new ruling is supplied here. C D4 is therefore correct, while both competitors are right that this validation must not install the missing schedule itself.

6. **Both sweep recipes lack a before-write privacy gate.** A FR-014 writes to the default report directory; B FR-012 calls the report writes local and notes that the directory is gitignored. Neither addresses the question-bearing report fields identified in C NFR-002, C S21 and Diff X-012. The safe outcome is not “run and keep the report uncommitted”; it is prove a safe existing scope or route first, otherwise block that step and file the gap. This does not authorize modifying the sweep, cancelling an existing host schedule or implementing #727.

7. **B's smaller measurement is not equivalent to the required live exercise.** B OQ-3 and FR-006 make the human screen check optional; B FR-005 explicitly limits its claim to source non-consumption, not retention. That is useful evidence but leaves Authority's person-run dashboard requirement and the fresh visible-question requirement untested. C D3/FR-004 and A FR-007/FR-017 preserve those acceptance checks.

8. **B's deferred read can create a different experiment.** B R-4 counts a slow post-burst one-shot as the worst case even when the live observer could have read part of the burst in the meantime. A §9 similarly permits deferring the read when sending exceeds the configured interval. C D2/FR-001/FR-003 require bracketing actual successful reads and recording partial attempts. A send duration above 15 seconds is not automatically invalid if it still lies between actual live reads; deliberately preventing those reads is the difference. A manual cap probe can be recorded separately, but cannot be silently substituted for observed live-loop loss.

9. **B discards part of its claimed recounting evidence.** B §3 derives loss from sender identities, but B FR-007 excludes the sender-id log while committing observer question extracts. Those extracts alone cannot independently reconstruct the set of accepted identities that never appeared. C FR-002 and §6 correctly retain a text-free identity ledger supporting the set differences. A's acceptance check that each record number equals its evidence-file field (A §8) is likewise weaker than independently recomputing those numbers.

10. **B has an avoidable Run-count conflict.** B FR-001 authorizes creating one Run, while B FR-004 prefers a fresh Run per burst. That affects both the approved write set and which phases share retention. C D2's single continuing test Run is internally clearer. B's boundary sizes remain valuable; choose one declared Run strategy before execution and reconcile each phase by identity, not by cumulative row counts.

11. **B's no-loss branch skips a required owner decision.** B FR-008 automatically records “accept, not reproduced.” Authority REQ-1172002 requires an owner decision, and iteration 4 supplies a conditional decision for recurring loss, not an automatic acceptance rule for its absence. C FR-005 records the bounded observation and obtains the owner's acceptance; A FR-012 also retains owner confirmation.

## Concessions

1. **C underspecifies ordinary-traffic sampling.** C FR-001's one ordinary read during an initial 30-minute window is insufficient to estimate a live peak between reads. A FR-004's continuous sampling, successful/failed-read counts and extension when quiet are better. I would adopt that sampling shape, conditional on non-disruptive terminal access, while retaining C's unknown sent/lost values when no independent denominator exists. B FR-003's peak from up to 100 historical rows is a peak of the observed sample, not evidence that the complete Run history or a fresh observation window was covered.

2. **C's repeated overloaded burst is not the best marginal test.** C D2 already says one valid loss triggers filing. B OQ-2/FR-004's below-boundary, exact-boundary and over-boundary probes reveal more distinct failures than a mandatory second 130 burst. Prefer that boundary coverage using C's live bracketing and drain rules; make a second over-cap reproduction optional. B's exact-100 flag is a conservative warning, not necessarily an erroneous product alarm (C S7; B §8).

3. **C does not independently prove source non-consumption after the read.** C FR-004 checks source existence and unanswered state before observation, then screen visibility after a later read. C S5/S6 says the store retains questions missing from later source reads, so cached visibility could mask source consumption. B FR-005's after-read source identity check should be required alongside the witnessed display. A's separate one-shot reads also provide source-return evidence, although its specific consumption diagnosis is too strong.

4. **C should not require the owner to type every setup operation.** C D2 assigns creation and sending to the owner; that is safer than unauthorised setup but not required by Seed's test-Run-only boundary. B FR-001's explicit, bounded approval followed by delegated setup is a better division of work, provided A FR-003's separate-terminal guard is retained and the story owner performs the binding same-session checks (Authority, iteration 4). Approval of this document itself is not assumed to exist.

5. **A has genuine historical sender evidence.** The independently read `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/done/TASK-WF-release2OfTheOrc-20261111-203306/artifacts/t17-sample.md`, sections “What was run” and “Measured,” records creation/binding, question-type sends and stable identities on two reads. A K-23 is therefore stronger than B's blanket U1/U3 uncertainty. C should keep that historical result and perform a current smoke check, not treat the historical interface as wholly unknown. It remains a five-question synthetic sample, not proof of today's production completeness, as its own limitations section says.

6. **C's mandatory “not applicable” wording is not intrinsically more accurate.** C D6 argues that absence cannot test a future figure. The actual criterion is a prohibition on present presentation, not a demand to validate future features (Authority, “What the issue asks for”; Seed, Success Criteria). A OQ 6 and B OQ-6 correctly observe that verified absence can satisfy that current prohibition. I favor B's explicit per-subclaim evidence with wording such as “met on checked surfaces because no such figure is presented,” while retaining C FR-006's rule that unchecked surfaces are UNVERIFIED and no future behavior is guaranteed. Absence alone is not a defect under any variant.

7. **C should name a smaller concrete publication shape.** C §6 describes logical contents but not file boundaries. B FR-007's narrative plus structured extract is simpler than A's additional reusable runbook/schema scaffolding. Use two files if they can hold C's accepted and observed identity sets, completeness states, witness, decisions and defect index; B's omission of the accepted sender set must not carry over. A's publication table and B's field-by-field acceptance table are easier to audit than C's prose alone (A §7; B §7).

8. **C's risk list and cleanup story are incomplete.** A §9 and B §9 attach a mitigation to each risk; C §7 mainly ranks them. No variant fully resolves post-test Run noise, safe terminal co-use, publication sensitivity of host/Run metadata or proof of the actually executed package revision (Diff A-001.c, A-002.b, A-003.b, A-008.a). Those are explicit preflight conditions and final accounting requirements, not reasons to add a cleanup service, new automation or unapproved production writes.

## Shared-assumption responses

- **A-001 — QUALIFY.** Accept test-Run-only writes (Seed, Constraints; C NFR-001), with A K-23's historical sender evidence plus C D2's current smoke check; verify returned ordering/selection rather than assume newest-100, and record test-Run effects and final disposition without silently authorizing cleanup or claiming production views are unaffected (Diff A-001.b/c; C FR-002/FR-007).
- **A-002 — QUALIFY.** Fencing and non-consuming behavior require the current isolated test checks (A K-22, B FR-005, C FR-004); do not run a repeated loop in the live coordinator's terminal until safe concurrent use is established. Existing Run binding is necessary but does not prove terminal co-use is harmless (Diff A-002.b; A FR-003).
- **A-003 — QUALIFY.** Accept the narrow identity/time/count snapshot projection (C S11/NFR-002; B FR-002), reject subcondition c that default record text is question-free (A §2 is contradicted by B FR-002, C S12 and Diff X-001), and review publication sensitivity of ids/host/schedule metadata for the actual audience before committing. Prefer B FR-003's production-data minimization; counts-only does not itself authorize every identifier.
- **A-004 — QUALIFY.** Accept the single-read/no-paging observation and filing rather than building (A K-3; C NFR-004), but treat cap mechanism, server selection and recurring historical loss as hypotheses to measure, not predetermined 30-loss outcomes. If the measured live interval cannot contain the burst, preserve it as incomplete rather than declaring the same experiment passed (C D2, FR-003; B §11 U7/U9).
- **A-005 — QUALIFY.** Require the scheduled sweep, overlapping scope, correct checkout/report route, same-session V-8, current #954 status and #706 publication (Authority, iteration 4; C D4/FR-007/FR-008); first prove the text-free route. Gitignore is not a privacy gate and a blocked sweep is not completed evidence (C NFR-002, §6).
- **A-006 — QUALIFY.** Accept one linked issue per distinct high/medium finding and leaving 1.105 to #727 (Authority, iteration 4; C FR-009/D5), but no execution or publication approval is inferred from this debate. Use only the approved plan's write scope and the fork explicitly; new or unapproved writes require the applicable approval, not assumptions about plan consent (Diff A-006.a; B FR-001/NFR-004).
- **A-007 — ACCEPT.** Keep session classification separate from removal/safe-to-close uncertainty and use a new sweep rather than assert an unavailable historical output was reproduced (A §2 correction, B FR-013, C FR-008). B's three-field breakdown is the clearest implementation; a fresh result still must not be presented as the original run's proven cause (C FR-008).
- **A-008 — QUALIFY.** A worktree SHA and version label are necessary but do not prove which package the production terminal executed (Diff A-008.a; A FR-001; B FR-007; C FR-001). Record the actual invocation and establish its package/revision provenance in each terminal and the scheduled job without changing production configuration; otherwise mark that revision attribution unverified.
- **A-009 — QUALIFY.** Use (Run id, message id), confirm sender acceptance/identity and stability, retain duplicate/unresolved categories, and verify filter/cap placement for the current probe rather than generalize the five-message historical sample (C FR-002; B FR-010; A K-23). Without sender identities, completeness is unknown, not loss inferred from row counts.

## Per-point verdicts

A winner identifies the best approach to that point only, not approval of every requirement in that variant. A tie means no substantive superiority or that the winning result needs equally important complementary pieces. Citations refer to the absolute-path key above.

| Point | Superior approach (A, B, C or tie) | One-line reason |
|---|---|---|
| S-001 | tie | Front matter versus prose has no material acceptance advantage; all disclose preparation context (A header; B introduction; C §1). |
| S-002 | C | Up-front absolute references and explicit historical/current boundaries make evidence easier to audit (C §2). |
| S-003 | tie | Tables and decision subsections both identify all six questions and reasons (A §4; B §2; C D1–D6). |
| S-004 | C | Each requirement couples parent mapping with its own observable acceptance condition (C FR-001–FR-009). |
| S-005 | C | Safety requirements include their own acceptance gates rather than only policy statements (C NFR-001–NFR-004). |
| S-006 | B | The per-FR/per-NFR table gives the clearest checklist for detecting omissions, subject to correcting its test content (B §7). |
| S-007 | A | The committed/posted/never-kept table most clearly exposes every publication surface (A §7). |
| S-008 | B | E1/E2/E3 explicitly separate natural traffic, controlled writes and fresh-question evidence (B §3). |
| S-009 | C | Ranked failure risks and explicit unchecked claims support honest completion boundaries (C §7). |
| S-010 | tie | Parent-to-FR tables and local mappings both give usable requirement traceability (A §12; B §12; C §6). |
| S-011 | A | Risk/effect/mitigation rows plus the isolated-test-before-production ordering guard are stronger than C's prose list (A §9). |
| C-001 | B | A canonical narrative and structured extract are the smallest concrete file shape; retain C's sender sets in that shape (B FR-007; C FR-002). |
| C-002 | B | Excluding ordinary-Run identities from publication minimizes unnecessary disclosure; test identities still support reconciliation (B FR-003/FR-007). |
| C-003 | B | Explicitly discarding question-bearing stdout is more actionable than A's false safe-record premise or C's general projection rule (B FR-002; C S12). |
| C-004 | B | Bounded approval and confirmed test-terminal ownership permit delegation without requiring the owner to type all setup operations (B FR-001). |
| C-005 | B | Neutral controlled content plus both leak scanning and field allowlisting give complementary publication checks (B FR-004/NFR-002). |
| C-006 | A | Continuous ordinary-traffic samples reveal actual intervals and failures better than two snapshots or one minimum read (A FR-004). |
| C-007 | C | An independent sender denominator is required before sent or lost can be measured (C FR-002). |
| C-008 | C | Successful reads between accepted steady sends establish the intended steady condition instead of assuming fixed sleeps suffice (C FR-003). |
| C-009 | C | A running observer with successful bracketing and drain reads tests the live retention/delivery path (C D2/FR-003). |
| C-010 | C | Bursts that do not fit between actual live reads remain incomplete rather than being converted into deferred-read experiments (C D2/FR-001). |
| C-011 | C | Accepted-id intersection, unresolved sends, unmatched identities and complete-phase arithmetic prevent false loss (C FR-002). |
| C-012 | C | Witnessed identity-linked visibility is required; supplement it with B's independent after-read source check (C FR-004; B FR-005). |
| C-013 | C | The binding iteration-4 text explicitly requires one scheduled sweep, not a manual fallback (Authority, iteration 4; C D4). |
| C-014 | C | Question-bearing sweep output must be gated before persistence, not merely excluded from a commit (C NFR-002). |
| C-015 | C | Exact identity equality, conflicts, time/scope limits and at least one real join prevent misleading V-8 passes (C FR-007). |
| C-016 | B | Explicitly separating all three uncertainty fields and providing outcome-specific disposition improves diagnostic coverage (B FR-013). |
| C-017 | tie | All provide #706 evidence and #954 linkage; C additionally makes the #1172-to-#706 chain explicit (A FR-016; B FR-012; C FR-008). |
| C-018 | C | No-loss observations stay rate-bounded and acceptance still requires the owner's decision (C FR-005). |
| C-019 | tie | B's rate/backoff context helps prioritization; C's read-only invariant protects the remedy's safety (B FR-008; C FR-005). |
| C-020 | tie | B and C explicitly notify both issues; one person owning both does not erase either tracking surface (B FR-008; C FR-005). |
| C-021 | B | Verified absence can meet the present prohibition; C's argument about future figures adds an unnecessary wording constraint (B OQ-6; C D6). |
| C-022 | C | Live ledger, question, detail and age surfaces are checked rather than deriving a blanket verdict from source search alone (C FR-006). |
| C-023 | C | Historical/current evidence states plus partial-read and denominator checks make unsupported coverage explicit (C FR-007). |
| C-024 | C | Evidence/documentation only and filing product gaps best preserve the validation and #727 boundary (C NFR-004; Authority, iteration 4). |
| C-025 | C | Defect records include expected/observed results, revision/time, repetition and a regression expectation (C FR-009). |
| C-026 | A | Required timed interactive use with named checks, including the fixture distinction, is more concrete than C's general attendance (A FR-017). |
| C-027 | C | Parent criteria may be ticked only from completed linked evidence, not merely a done-record assertion (C §6). |
| C-028 | B | Listing replaceable validation steps gives #727 useful input without building its tests or a reusable framework (B OQ-5). |
| C-029 | B | Reuse the existing snapshot; a versioned evidence interface and parameterized runbook are not required to validate this release (B §1; A FR-021/FR-022). |
| C-030 | C | Restart epochs and per-table completeness preserve partial-state meaning as well as interruption evidence (C NFR-003). |
| C-031 | B | An explicit total load cap and one observer process bound test impact more directly than staying below retention capacity (B NFR-007). |
| C-032 | C | The action ledger separates read/local/issue/test writes and stops on an unexpected production write without retaining body-bearing argv (C NFR-001/NFR-004). |
| C-033 | C | Completed, completed-with-defects and blocked accurately distinguish evidence status; repository PR rules still apply separately (C §6). |
| X-001 | tie | B and C correctly identify subject text in the record; A's no-width recipe is not text-free (B FR-002; C S12; Diff X-001). |
| X-002 | A | Historical test-Run creation/binding and question sends are documented; only their applicability today needs a fresh check (A K-23; Diff X-002). |
| X-003 | C | The final scheduled-sweep clause is binding, so neither manual interpretation satisfies it (Authority, iteration 4; C D4). |
| X-004 | B | Present verified absence satisfies a prohibition; retain explicit scope and do not predeclare unchecked live results (B OQ-6; C FR-006). |
| X-005 | C | Neither a non-full flag nor comparison with the same source supplies an independent sent denominator (C FR-002; A FR-005; B §3). |
| X-006 | tie | A and C require a person to witness visibility before and after a read; B makes required dashboard evidence optional (A FR-007; C FR-004; B FR-006). |
| X-007 | C | Actual live bracketing, not artificially deferred reads, determines whether the burst validates the live-loop claim (C D2/FR-001). |
| X-008 | C | Keep retention continuity for the live dashboard test, while separately using B's source check for non-consumption (C D2/NFR-003; B FR-005). |
| X-009 | B | Below-cap/exact-cap/over-cap probes expose more distinct boundaries than repeating 130; one valid loss already triggers filing (B OQ-2; C D2). |
| X-010 | C | Iteration 4 predecides the loss branch, not owner acceptance of a no-loss observation (C FR-005; Authority REQ-1172002). |
| X-011 | tie | A and C keep this validation evidence/documentation-only; B's test-assertion exception risks crossing the separate automation boundary (A NFR-007; C NFR-004; Authority, iteration 4). |
| X-012 | C | Sweep JSON and Markdown can persist questions even though the observer discards asks; check safety before allowing the step (C NFR-002/S21/S22). |
| X-013 | tie | B and C explicitly leave a notice on each downstream issue, preserving both consumers' tracking (B FR-008; C FR-005). |
| X-014 | B | Approved agent setup in an isolated confirmed terminal is sufficient; owner-only typing is not the underlying safety invariant (B FR-001; A FR-003; Seed, Constraints). |
| A-001 | tie | All isolate writes, but none resolves server selection order or post-test Run effects without additional preflight conditions (Diff A-001; C D2). |
| A-002 | tie | All recognize fencing, but none establishes harmless repeated use of the production coordinator terminal (Diff A-002; A FR-004; B FR-003; C NFR-001). |
| A-003 | B | Production-data minimization and explicit stdout disposal best narrow disclosure, though metadata publication still needs review (B FR-002/FR-003; Diff A-003). |
| A-004 | C | Actual live intervals, unresolved measurements and incomplete-burst handling avoid treating the assumed cap mechanism as a result (C D2/FR-002/FR-003). |
| A-005 | C | C preserves both the binding scheduled check and the independent report-privacy gate (C D4/NFR-002; Authority, iteration 4). |
| A-006 | tie | All follow the fork/defect/#727 direction, but no draft or debate itself establishes approval for the planned writes (A NFR-004; B NFR-004; C FR-009; Diff A-006). |
| A-007 | B | B's three-field outcome table most clearly avoids confusing uncertainty in different sweep fields (B FR-013). |
| A-008 | tie | All record a revision, but none proves that the production terminal and scheduled job execute that exact package (Diff A-008). |
| A-009 | C | Run/message keys, unresolved identities and accepted-set intersections make identity uncertainty explicit rather than forcing row-count arithmetic (C FR-002). |

Scope not checked: no live UI, sender, schedule, GitHub state or performance result was tested in this round. Residual risk: safe scheduled-sweep publication and execution provenance remain preflight blockers unless established during execution (C NFR-002, §7; Diff A-008).
