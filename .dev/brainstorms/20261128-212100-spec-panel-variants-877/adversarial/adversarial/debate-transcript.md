# Adversarial Debate Transcript

## Metadata

- Depth: deep
- Rounds completed: 3 (Round 1 statements, Round 2 rebuttals, Round 3 final arguments) plus Round 2.5 invariant probe
- Convergence achieved: 83.3% strict (25 of 30 points have a majority naming one winning variant); 100.0% counting a majority "tie" or "none" as agreed
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (Variant A architect, Variant B refactorer, Variant C qa; blind, so no model names appear)
- Diff points: 30 (S 3, C 13, X 7, A 7); taxonomy L1 1, L2 8, L3 21
- Invariant probe: 15 findings; 12 UNADDRESSED at Round 2.5 (6 HIGH, 6 MEDIUM) blocked convergence; all 12 got an amendment from all three advocates in Round 3, so the gate is lifted. See `../invariant-probe.md` and `round-3-A.md`, `round-3-B.md`, `round-3-C.md`.
- Position changes after Round 2: C-008 (advocate A moved from A to B in Round 3).
- Source files of this transcript: `debate/round-1-{A,B,C}.md`, `debate/round-2-{A,B,C}.md`, `debate/round-3-{A,B,C}.md`, `debate/convergence-tracking.md`. Their text is reproduced below with headings demoted one level.
- Omissions: none recorded; every advocate answered all seven shared assumptions (A-001 to A-007) in Rounds 1 and 2.

## Round 1: Advocate Statements

### Variant A Advocate (architect)

# Round 1: advocate for Variant A (architect lens: maintainability and extension scaffolding)

#### Position summary

Variant A is the strongest base for a document the owner will approve, amend and revisit. It is the only variant with explicit maintenance rules (section 8), a single source for dispositions, an append-only revision log and a per-file manifest that a later plan consumes unchanged. It has three real defects the merge must fix: KEEP sits outside the seed's three outcomes (X-001), C-5 lets a second loop through as "named debt" (X-002), and FR-12 commits #549 to the sealed ledger before the ledger is decided (A-007).

#### Steelman

### Variant B

Strongest case: B is the most enforceable spec. Its principles make every outcome carry a stated rule ("Each decision names the principle it relied on"), so the owner can reject a reason, not only a verdict. Its acceptance runs in the repository: `make verify-sync`, `uv run pytest`, sha256 equality "After the copy", a package-root path search (FR-10, FR-15). It takes the file list "from the build's `product-paths.txt`, not written from memory"; I checked, and `builds/stoprule/product-paths.txt` exists. Its debt register puts a number on keeping scripts (7,589 lines). "Keep-and-commit and fold are the two forms of the issue's 'align'" honours the seed's three values better than A does. One variant per change set, revertible alone (P-5), is sound engineering.

Critique: B pre-decides owner questions. FR-10 allows "Only three kinds" of post-copy edit, which forbids merging the hard gate during promotion while OQ-1 is still open, and B's own R-5 calls the result "a regression" (X-004). FR-14 ("applying every retire decision changes no file") contradicts its OQ-3 default ("Retire all three. Fold c3 and c4") (X-005). FR-11's two lists, each contract "in exactly one", have no place for an iterate contract (X-006). C-9's "#877 merges before #734" is a sequencing decision the seed did not make. B has no revision rule, so a revisit rewrites a record in place.

### Variant C

Strongest case: C has the best verification design. It alone gives #733's gate a compatibility matrix with rejection cases ("a changed plan, inconsistent count, missing sentinel, failed check, and non-PASS verdict", FR-8), a boundary-case table ("Empty input shall be distinguished from a verified absence of findings", FR-15) and a check for every outcome, not only iterate (template field 6). Its approval rules are the most precise: "Partial approval authorizes only its stated scope", and no "publication, silence, or an earlier experiment" counts. Its iterate test demands "independent expected outcomes" and an inconclusive rule. Its #520 line, "shall not endorse a second independent review loop", is closest to the seed, and its three-list handoff with "undecided contracts" is the only partition that survives an iterate outcome.

Critique: C is hard to check and hard to maintain. It does not pin the baseline ("the distributable baseline identified in the supplied analysis"), so FR-4 compares against nothing fixed. Acceptance is reviewer judgment ("A completeness check finds", "A reviewer can determine"). Risks and open questions carry no IDs, so nothing can cite or close them. Its gate covers "distributable source", which literally leaves `tests/` open (X-003). It calls the seed brief "the verified starting record" (X-007). Its iterate test has no runner, deadline or default outcome, so an iterate can stay open forever. Its strict #520 sentence is softened by its own acceptance: "a shared-model destination or an owned unresolved mapping" is the same escape as A's named debt.

#### Strengths claimed

1. **Maintenance rules no other variant has** (section 8, U-001): "Append-only after approval", "One place per fact", "The template is the extension point", and "Guards travel with promoted files" (rubric sha256 test, #878 check and installer name check become tests). These keep the findings usable after the first approval.
2. **A template built for revisits** (section 6): field 12 says "a later revisit appends and never rewrites earlier fields"; field 5 points to the cross-variant table instead of repeating it; "A field that does not apply says 'n/a' and why."
3. **The manifest is the hand-off** (FR-13): per file, full sha256, target, tests, plugin-mirror target, lookups to rewrite, installer check and #878 check; "the manifest is that plan's input, not work done now"; "A file the manifest lacks means amending and re-approving." This keeps the approval gate and the written-plan rule together.
4. **The most complete iterate test** (FR-11, U-004): ten fields, a metric that "counts real findings lost as well as false findings removed", parity on "reviewer count, round cap and model tier", a corpus excluding "the variant's own fixtures", a fail-closed rule, a default outcome, a runner and deadline, and "threshold and corpus dated before the first run".
5. **A ledger field map** (FR-6, U-003): each variant field mapped to `review-ledger/1` or "no counterpart", and "A KEEP outcome must state why the shared model cannot carry its contracts." It is the only concrete tool for the seed's #520 ledger question.
6. **Strict evidence grades** (FR-10, U-002): VERIFIED needs "path and line"; UNDECIDABLE-BY-EVIDENCE matches research row Q-38; any superiority claim must cite `FINAL-REPORT.md:42` and Q-38 and say why it still holds.
7. **Seed open questions stay open**: OQ-1 remains an owner call, "Needed by: Stoprule manifest approval"; the author's recommendations go into the findings document ("Decisions asked of the owner", section 7 item 2), not into binding requirements.
8. **Enumerated contract coverage** (FR-9): at least 12 named contracts, "no pair missing or doubled", so a disposition cannot be skipped silently.

#### Weaknesses identified

1. **Fourth outcome (X-001).** KEEP is outside the seed's "align, retire, or iterate"; a record written to A's FR-3 fails C's completeness check.
2. **#520 escape (X-002).** C-5 opens with the seed's ban, then allows "records the gap as named debt with an owner"; section 8 repeats the escape. The two sentences cannot both bind a kept stoprule with its own report.
3. **Premature port list (A-007, X-006).** FR-12's "known to port: the stoprule cap and the sealed ledger" fixes the ledger contract while OQ-2 is open, and "port" or "do not port" has no "undecided" value.
4. **No consumer or boundary tests.** FR-5 lists #733's five gate fields but never requires a check that they still come out (C's U-012, U-013).
5. **File list written from memory.** FR-5 names the files; B's `product-paths.txt` is safer. I verified the stoprule tests, fixtures and designs sit under `builds/stoprule/repo-files/`, not `source/`, which A does not say.
6. **Narrow #890 definition (C-006).** Two named folders miss figures "derived from one" elsewhere, which B covers.
7. **No promotion unit or debt numbers.** No one-variant change set or revert step (B's U-009) and no numeric debt register (U-007).
8. **Thinner approval semantics and copy ban.** No "silence is never approval" (C); C-2 omits the sync-dev output, installed copies and new `spec-panel-*` commands (B's C-2).

#### Concessions

- B's mapping of keep-and-commit and fold onto "align" should replace A's four-value set; A's ALIGN becomes "fold".
- C's #520 wording, three-list handoff, consumer matrix, boundary cases and approval semantics should be merged in.
- B's `product-paths.txt` source, post-copy hash check, one-variant change sets, debt numbers and wider copy ban beat A's.
- C's "independent expected outcomes" and inconclusive rule should join A's FR-11.
- A's #890 definition should add B's "or any number derived from one".

#### Shared assumptions

| Point | Position | Reason |
|---|---|---|
| A-001 | QUALIFY | Holds for stoprule (`source/` has command, skill, script, rubric, canaries, grader; `repo-files/` has tests, src, docs; `product-paths.txt` exists); unchecked for the other three, so each manifest row must prove its archive file exists or be graded UNVERIFIED. |
| A-002 | ACCEPT | All three state it; A's per-record line plus B's four-item disclosure list covers it. |
| A-003 | REJECT | Diffing the armb archive (base text plus `name:`) against today's `spec-panel.md` shows hunks at lines 6, 22, 36-38, 311, 326-328 and 399-400 besides the review-loop and unattended blocks; the comparison must be a full diff. |
| A-004 | QUALIFY | The test must also fix the variant arm's base text (rebased onto the comparator commit, or the missing sections declared a confound); add it to A's FR-11 parity field. |
| A-005 | QUALIFY | Plausible but untested; promotion must rerun stoprule's tests, canaries and C's five-field matrix after any hard-gate or #734 edit. |
| A-006 | QUALIFY | True for descriptive contracts, false for verdict-type ones (computed verdict, sealing, fail-closed parsing), which need executable enforcement; record "prose, executable or both" as C does. |
| A-007 | ACCEPT | The precondition holds; A's FR-12 "known to port" sentence breaks it and must become "placed explicitly" (B) with an undecided list (C). |

#### Per-point positions

| Point | Superior approach | Evidence |
|---|---|---|
| S-001 | TIE | A and B both have a title, baseline commit, numbered sections and a constraints section; C has none of these. |
| S-002 | B | B's FRs cite principles and its risks cite FR, P and OQ IDs; C's risks and questions carry no IDs. |
| S-003 | B | Hyphenated "keep-and-commit" cannot be confused with the disposition "keep"; A's KEEP and keep differ only by case. |
| C-001 | B | B's acceptance runs in the repository (`make verify-sync`, `uv run pytest`, post-copy sha256); C's is reviewer judgment. |
| C-002 | A | Twelve fields with a revision log, "n/a" with reason, and pointers to one table; B's starting-facts table should be merged. |
| C-003 | TIE | A and B pin `44e877319` with section line numbers; C pins nothing. |
| C-004 | A | "The ledger record cites the stoprule record" and relates the two ledgers, which the #520 question needs. |
| C-005 | A | Four states including rejected, the exact commit approved, promotion "only for the records it covers", explicit folder list. |
| C-006 | B | B covers numbers "derived from one" and makes each folder citation justify itself; A's two-folder rule misses derived figures. |
| C-007 | A | Ten fields including lost real findings, model-tier parity, own-fixture exclusion, default and deadline; C lacks runner and default. |
| C-008 | A | Per-file manifest with full sha256, mirror, lookups, installer and #878 checks, plus a rubric pinning test. |
| C-009 | A | Only variant with a field-by-field map to `review-ledger/1`; C's "owned unresolved mapping" is the same escape as A's debt. |
| C-010 | C | Both merge orders get a named owner, and "an unavailable checker is a reported verification gap". |
| C-011 | A | FR-9 enumerates at least 12 contracts in one table, "no pair missing or doubled". |
| C-012 | A | Fixed location under `.dev/issues/877/`, a "Decisions asked of the owner" section and an evidence index; C names no location. |
| C-013 | A | Owners plus a "Needed by" gate without pre-deciding; B's defaults leak into its binding FR-10. |
| X-001 | B | "Keep-and-commit and fold are the two forms of the issue's 'align'" fits the seed's three values and its "keep and commit" wording. |
| X-002 | C | "shall not endorse a second independent review loop" matches the seed's "must not"; A and B add exception paths. |
| X-003 | B | B's C-2 also covers installed copies, the mirror and new `spec-panel-*` commands; C leaves `tests/` open. |
| X-004 | C | Keeps OQ-1 open, records ownership before promotion and adds a regression check; B's FR-10 forecloses it. |
| X-005 | A | Retire-plus-merged-contract is named ALIGN, so outcome and dispositions never conflict; B contradicts itself, C needs an escape clause. |
| X-006 | C | A third "undecided" list survives an iterate outcome; A's "known to port" is premature. |
| X-007 | A | VERIFIED requires a repository path and line; C treats the seed brief as verified. |
| A-001 | NONE | No variant requires archives to hold every supporting file; I verified it only for stoprule. |
| A-002 | B | Four named unverified items (byte match, 17-of-17, post-2026-11-08 changes, six control files) are the most specific. |
| A-003 | NONE | All three assume only two sections differ; the armb-to-today diff shows six more hunks. |
| A-004 | NONE | No variant fixes the variant arm's base text before an iterate run. |
| A-005 | C | FR-8's compatibility matrix is the only check that #733's five fields still come out. |
| A-006 | C | Asking whether a match is "prose, executable enforcement, or both" is the only test of whether a fold keeps enforcement. |
| A-007 | C | Three lists, and "Pending or retired items cannot appear as unconditional implementation instructions"; A contradicts it. |

### Variant B Advocate (refactorer)

# Round 1: Variant B advocate (refactorer lens)

#### Position summary

Variant B is the spec least likely to leave the repository half-promoted or hard to revert: it gives a rule for choosing between outcomes (P-1 to P-6), puts a number on the debt each outcome adds (FR-12), and makes every gate checkable by a command or a hash (FR-1, FR-10, FR-15). It has two internal contradictions (X-004, X-005) and a port list that cannot hold an iterate outcome (X-006). Each has a small fix, and on the iterate test (C-007) and the approval states (C-005) Variant A is better.

#### Steelman

### Variant A

A is built for the record's whole life, not just the first draft. Its section 8 rules ("One place per fact", "Append-only after approval", "The manifest is the hand-off", "Guards travel with promoted files") mean a later revisit appends to a record instead of rewriting it, and the rubric gets a sha256-pinning test that outlives its author. Its iterate test (FR-11) is the most complete of the three: the corpus excludes "the variant's own fixtures", parity covers "model tier", the metric "counts real findings lost as well as false findings removed", and "unparseable output counts as a failed run". Its approval record has a "rejected" state and names "the commit approved". FR-6's field map from the ledger schema to `review-ledger/1` is the evidence the ledger decision actually needs. A's three evidence grades, with UNDECIDABLE-BY-EVIDENCE, match the research's own Q-38 verdict.

### Variant C

C treats a false clean verdict as the top risk ("the highest-priority risk is a false clean verdict that permits unattended work on the wrong plan"), and it is right. Its FR-8 matrix (a valid report, plus rejection cases for a changed plan, an inconsistent count, a missing sentinel, a failed check and a non-PASS verdict) is the only requirement that tests what #733 actually reads. Its three-list handoff (port, excluded, undecided; FR-16) and its component-level keep/merge/drop handle mixed outcomes that A and B cannot. "An unavailable checker is a reported verification gap, not a recorded pass" (FR-18) and "A test plan is not a test result" stop reports from being inflated. Its template line "whether the match is prose, executable enforcement, or both" is the best single guard against folding a script's contract into weaker prose.

#### Strengths claimed

1. **A rule for choosing, not only a template.** The lens line: "a decision that adds code must show why one that adds none would fail." P-1 to P-6 settle ties, and template field 7 requires "the principle (P-1 to P-6) it rests on". Neither A nor C says how to choose when two outcomes are both possible (U-006).
2. **Debt is counted.** FR-12 acceptance: each keep or fold "adds at least one row with a number in it". Section 7: "the four scripts add up to 7,589 lines of standard-library code. They share no code, schema or grammar with `cli/review`." Findings section 10 shows totals before and after, so the owner sees what a keep costs (U-007).
3. **Promotion is mechanical and revertible.** FR-10 takes the file list "from the build's `product-paths.txt`, not written from memory", marks each row byte-identical or not, and checks that "each byte-identical target's sha256 equals its source's". FR-15 promotes "one variant per change set", with `make verify-sync` and `uv run pytest`: "Reverting the change set leaves the baseline byte-identical." Neither A nor C defines how a promotion is reverted (U-008, U-009).
4. **The tightest pre-approval gate.** FR-1 acceptance covers the package root, `tests/`, `docs/`, `plugins/`, the sync-dev output and the installed command folder. C-2 adds installed copies and "any new `spec-panel-*` command". FR-2: "every commit that touches the package root comes after the commit that fills in the record" (X-003).
5. **Uses the seed's three outcomes without losing the distinction.** "Keep-and-commit and fold are the two forms of the issue's 'align'" (X-001). A adds a fourth value, KEEP, which the seed does not have. C uses one word for promoting a whole variant and for folding one of its contracts.
6. **States the #520 conflict openly.** FR-8: "If stoprule's report forms a separate loop, it is recorded as a declared exception tied to #520 or #549, not as compliant." The seed orders stoprule kept with its script and also bans a second loop. B names that conflict, while C's FR-11 makes it impossible to resolve (see weakness 7).
7. **Retiring is free and checkable.** P-2 and FR-14: "applying every retire decision changes no file outside the findings document." This is the lowest-risk default for the three variants whose consumers are "none found" (section 7 table).
8. **No iterate is left open forever.** P-6 and FR-9: the default outcome is "retire or fold, never another iterate".
9. **The #890 rule can be checked by search.** FR-5: "each citation of `.dev/eval-workspaces/tasklist-review-panel/` says which #890 claim it falls outside, or it is removed." Unlike A's two-folder definition, this also catches figures derived from the disputed ones.
10. **Less work for the owner.** Every open question carries a proposed default (U-010), and FR-13 lists four specific claims that cannot be checked here (U-011).

#### Weaknesses identified

**In Variant A**

1. **An outcome the seed does not have** (X-001). "**ALIGN**: retire the variant as a command": under A, stoprule cannot be align, so A invents KEEP.
2. **A split rule on #520** (X-002). C-5 says a kept variant "must not become a second review loop", then allows "or records the gap as named debt". Both cannot bind the same record.
3. **Decides the #549 port list too early** (A-007). FR-12 says "the contracts #549 is known to port: the stoprule cap and the sealed ledger" while OQ-2 still leaves ledger's outcome open.
4. **Leaves the riskiest step undefined.** FR-13 hands promotion to "a written implementation plan". There is no promotion order, no one-variant-per-change-set rule and no way to revert. Its #890 rule (two named folders) misses figures derived from them.

**In Variant C**

5. **Looser than the seed** (X-003). FR-2 bans copying "into distributable source", and `tests/` is not distributable source.
6. **Cannot be reproduced.** The baseline is "the distributable baseline identified in the supplied analysis", with no commit and no line numbers (C-003). Its acceptance checks are reviewer judgment ("a completeness check finds", "an evidence audit can trace"; C-001), and it treats the seed brief as "verified" (X-007).
7. **Cannot pass two of its own rules together** (X-002). FR-3 keeps stoprule and `stoprule.py`, and FR-11 says the findings "shall not endorse a second independent review loop". If stoprule's report is a separate loop, both cannot pass, and C does not say which rule gives way.
8. **An iterate can go on forever** (C-007). The test has no runner, no deadline and no default outcome. Risks and open questions carry no IDs (S-002), so nothing can cite them.

**In Variant B (own)**

9. **X-004 is a real contradiction.** FR-10 allows only three post-copy edits, R-5 calls the missing hard gate "a regression", and the OQ-1 default ships it anyway. Today's `spec-panel.md` has `## Review-loop prompts (hard gate)` at lines 266 to 269, which is four lines. Fix: add a fourth allowed edit, "insert the baseline hard-gate section verbatim if the owner's OQ-1 answer says so". It costs four lines and closes the regression window that C-9 opens by merging #877 before #734.
10. **X-005 is a real contradiction.** FR-14 says retiring changes nothing, yet the OQ-3 default says "Retire all three. Fold c3 and c4". Fix: under B's own definitions, a variant whose contracts are folded is a "fold", so the default should say fold for those variants. Alternatively, adopt C's component-level merge.
11. **The two lists cannot hold an iterate outcome** (X-006). Fix: add C's "undecided" list.
12. **P-3 ("prose before code") rests on an unstated assumption** (A-006), and the OQ-2 default drops `review_ledger.py` without A's FR-6 field map to show that prose can carry sealing. Fix: require C's "prose, executable enforcement, or both" field and A's field map before applying P-3.
13. **FR-6 compares only two sections** (A-003; see the shared-assumptions table).
14. **Weaker approval states than A** (C-005). There is no "rejected" state, no approved commit and no rule for partial approval. Template field 13 repeats FR-11, which goes against A's "one place per fact".

#### Concessions

- **Variant A's iterate test** (C-007) should replace B's FR-9 items 3, 4 and 6. B's item 9 (an iterate never ends in another iterate) should stay.
- **Variant A's approval states and approved commit** (C-005), its ledger field map (C-009), its three evidence grades (X-007) and its append-only revision log should all be adopted.
- **Variant C's** consumer compatibility matrix and adversarial case table (U-012, U-013), its three-list handoff (X-006), its component-level dispositions (X-005), its handling of both #878 merge orders with "an unavailable checker is a gap" (C-010), and its practice of gating OQ-1 instead of answering it in advance (X-004) are each better than B's version.

#### Shared assumptions

| Point | Answer | Reason |
|---|---|---|
| A-001 | QUALIFY | Plausible for the four builds, but nobody checks it. Before approval, the findings should confirm that every `product-paths.txt` entry exists in the archive with its hash, instead of finding a gap when the files are copied. |
| A-002 | ACCEPT | All three state it. Treating the archives as authoritative and disclosing what cannot be checked is the only workable basis (B's OQ-5, A's FR-2, C's FR-7). |
| A-003 | REJECT | False as stated. Comparing section start lines in the armb base text and today's `spec-panel.md` shows Usage one line longer, Behavioral Flow one line longer and Review Heuristics two lines shorter, besides the 4-line hard gate and the 12-line unattended section. The comparison needs a full diff. |
| A-004 | QUALIFY | Holds only if the variant is rebased onto the comparator commit before the test. Otherwise the result mixes the contract's effect with the missing 16 lines. |
| A-005 | QUALIFY | Copying the script and rubric byte-identical keeps the algorithm fixed. The five fields #733 reads must still be re-checked with C's FR-8 matrix after any edit to the command text, including #734's. |
| A-006 | REJECT | False for parsing, verdict and sealing contracts (c3, the computed verdict, the sealed ledger), where prose enforces less than a script. It is acceptable for contracts that only document behaviour. Each fold must say whether it is prose or executable. |
| A-007 | ACCEPT | #549's contract list is still open. A's "known to port ... the sealed ledger" settles OQ-2 before the ledger decision is made. |

#### Per-point positions

| Point | Superior approach | Evidence |
|---|---|---|
| S-001 | B | The principles come before the requirements that cite them. C has no constraints section and no metadata. |
| S-002 | B | The densest cross-references: FRs cite principles, template field 7 cites a principle, risks cite FR, P and OQ IDs. C's risks have no IDs. |
| S-003 | TIE | Wording only. B's "keep-and-commit" matches the seed's wording, and A's `<pkg>` notation is equally clear. |
| C-001 | B | Acceptance can be checked in the repository: `make verify-sync`, `uv run pytest`, sha256 and the order of commits. C relies on reviewer judgment. |
| C-002 | A | "One place per fact" and the revision log. B's field 13 repeats FR-11. |
| C-003 | TIE | A and B pin `44e877319` with line numbers. C pins nothing. |
| C-004 | B | Only B also sets the order of promotions, one variant per change set (FR-15, P-5). |
| C-005 | A | A's states include "rejected", it names "the commit approved", and no promotion commit may predate approval. B lacks the rejected state. |
| C-006 | B | FR-5 is checkable by search and catches derived figures. A's two-folder definition misses them. |
| C-007 | A | Ten fields, including own-fixture exclusion, model-tier parity, real findings lost and fail-closed handling. |
| C-008 | B | The list comes from `product-paths.txt`, each row has a byte-identical flag, and sha256 is checked after the copy. A's sha256-pinning test should be added. |
| C-009 | A | The FR-6 field map is the evidence the ledger decision needs. B's OQ-2 default skips it. |
| C-010 | C | Both merge orders are covered, and "an unavailable checker is a reported verification gap". |
| C-011 | C | Component-level dispositions and three lists handle iterate and mixed outcomes. B's rule that no script is merged (P-1) is worth keeping. |
| C-012 | B | The debt register shows totals before and after, and the promotion plan includes revert steps. |
| C-013 | B | Proposed defaults reduce the owner's work, although the OQ-1 and OQ-3 defaults need the fixes in weaknesses 9 and 10. |
| X-001 | B | Two forms of align keep the seed's three outcomes. A's KEEP is outside the seed. |
| X-002 | B | A labelled "declared exception, ... not as compliant" can be met. C's unconditional ban conflicts with its own FR-3. |
| X-003 | B | B's gate is the widest: package root, `tests/`, `docs/`, `plugins/`, sync-dev output, installed copies. C's is narrower than the seed. |
| X-004 | C | FR-9 records who owns the hard-gate merge before promotion without deciding it in advance. B's FR-10 contradicts its own R-5. |
| X-005 | C | Retire with an explained component merge is coherent. B's FR-14 contradicts its own OQ-3 default. |
| X-006 | C | The port, excluded and undecided lists can hold an iterate outcome. B's two lists cannot. |
| X-007 | A | VERIFIED requires a repository path and line, and the UNDECIDABLE grade matches Q-38. C treats the seed brief as verified. |
| A-001 | B | Only B names a source list (`product-paths.txt`) that a completeness check can run against. |
| A-002 | B | FR-13 lists four specific claims that cannot be checked, including the six missing control files. |
| A-003 | NONE | All three check only two sections. The headings show three other sections changed. |
| A-004 | NONE | No variant requires the variant to be rebased onto the comparator before an iterate test. |
| A-005 | C | The FR-8 consumer matrix comes closest to re-checking what #733 reads. |
| A-006 | C | "Prose, executable enforcement, or both" is the only guard against a weak fold. B's P-3 is the most exposed. |
| A-007 | TIE | B and C both leave the cap and the sealed ledger to be placed by the decisions. A decides them early. |

### Variant C Advocate (qa)

#### Position summary

Variant C is the strongest safety and regression-testing foundation: it asks whether a retained behavior still works, not merely whether its files and headings exist. It is not approval-ready unchanged: adopt A's baseline and inventory precision and the bounded-experiment controls from A and B, while repairing C's narrower approval wording and evidence-status claim.

#### Steelman

### Variant A

A's strongest argument is that repeatable decisions need a stable, auditable record. FR-6 requires a ledger field map with a counterpart or “no counterpart”; FR-13 requires file-level manifests; Section 8 makes guards travel with promoted files and makes the manifest the handoff. These are genuine protections against omitted dependencies, semantic drift, and later implementation guesswork. A also provides the best experiment operations in FR-11: frozen corpus, script-computed metrics, explicit budget parity, variance handling, and a deadline.

Its limits are substantive, not stylistic. C's FR-8 and FR-15 specify rejection and boundary cases that A's document-completeness checks do not. A's Section 8 permits an outside-model ledger as named debt, weakening the seed's unconditional shared-model constraint. A's FR-12 also calls sealing “known to port” while its ledger decision remains open.

### Variant B

B's strongest argument is that avoiding unnecessary machinery reduces the regression surface. P-5's “one variant per change set,” FR-10's inventory from `product-paths.txt`, hash checks, and FR-15's independently reversible changes are excellent operational controls. FR-12 makes maintenance cost visible rather than hiding thousands of script lines behind small command changes. P-6 correctly prevents experiments from lasting indefinitely.

However, P-3's “prose before code” cannot establish equivalent enforcement. A sealed record or computed verdict needs observable guarantees, not just stronger wording. FR-10's closed edit list also conflicts with an owner choosing to integrate the hard gate during promotion; B's own R-5 calls its absence a regression. C's FR-9 properly leaves that decision open but requires responsibility before promotion.

#### Strengths claimed

1. **Tests protect the actual unattended consumer.** C FR-8 requires a valid report plus rejection of a changed plan, inconsistent count, missing sentinel, failed check, and non-PASS verdict. Its test priorities identify the highest-risk failure as a “false clean verdict” permitting work on the wrong plan. These are observable safety cases beyond merely listing the five consumer fields.

2. **Finding identity matters, not just matching totals.** C FR-12 covers duplicates, changed severity, repeated findings, and attempted post-seal edits. The regression priorities explicitly say “Matching counts with different underlying findings is not sufficient.” That catches a consolidation defect a schema map alone cannot exclude; combine it with A FR-6 rather than choosing either exclusively.

3. **Malformed evidence cannot become success.** C FR-15 distinguishes empty input from verified absence and requires condition, expected result, failure signal, and affected contract. It adds empty diffs, cross-section changes, and absent dependencies. This is the clearest general acceptance-test surface across the variants.

4. **Experiments must demonstrate benefit without hiding harm.** C FR-14 requires independent expected outcomes, regression limits, and an inconclusive rule. Its test priorities reject fewer findings or rounds as sufficient evidence and make experiments without independent expected outcomes “exploratory.” A's metrics are operationally stronger, but C better specifies the independent reference needed to judge correctness.

5. **Approval and verification remain separate states.** C FR-2 binds approval to a revision and scope; “publication, silence, or an earlier experiment” is not approval. Its findings structure separates proposed, executed, failed, and unavailable checks. FR-18 likewise says an unavailable checker is a gap, “not a recorded pass.” This prevents a test plan from being sold as test evidence.

6. **The seed's shared-model prohibition remains intact.** C FR-11 says the findings “shall not endorse a second independent review loop.” An owned unresolved mapping is a visible blocker, not permission to waive the seed. FR-16's pending handoff also prevents unresolved contracts from becoming unconditional #549 instructions.

#### Weaknesses identified

1. **C's pre-approval boundary is too narrow.** FR-2 says “into distributable source,” while the seed Constraints forbid copying a variant into the repository. Tests, fixtures, and documentation must be explicitly covered, as A C-2 does. C's intended caution does not cure that literal loophole.

2. **C lacks reproducible baseline and promotion anchors.** Its definitions reference the supplied analysis rather than pinning the baseline commit. A FR-1/FR-8 and B's baseline metadata are superior here. C FR-5's inventory also omits explicit design-document treatment, full file hashes, target paths, and B's installer-name check. FR-17's general portability obligations are not substitutes for these concrete checks.

3. **C's iterate test can remain unresolved forever.** FR-14 has no required runner, deadline, default disposition, repetition count, or explicit model-tier parity. Its representative inputs are weaker than A FR-11's frozen path list excluding the candidate's own fixtures. Preserve C's independent reference and safety limits, but add A's operational fields and B FR-9's “never another iterate” default rule.

4. **C overstates evidence status.** Calling the seed and supplied documents “the verified starting record” confuses trusted task inputs with checked underlying facts. A FR-10's repository-based grades are better. C FR-6's conservative numerical screening should remain, but each inherited claim needs its own verification status.

5. **C's retirement semantics need tightening.** FR-1 permits contradictory component actions with an explanation, while its Retire definition excludes downstream contracts “unless separately approved.” Explanation alone must not authorize a merge. A's clean separation between retirement and alignment is easier to audit; C should require separate contract approval or classify the retained behavior as alignment.

6. **C's controls need more mechanical acceptance checks.** Its acceptance review is valuable but does not replace A's exact inventory checks or B's hash, test, and rollback evidence. C should also preserve the full final-three order in FR-3, not merely say “remaining records afterward,” and require explicit treatment of installer skip behavior. No claim is made here that any proposed check has run.

#### Concessions

A wins on stable references, baseline pinning, complete manifests, schema-field traceability, and portable tests that preserve approval rules. B wins on independently reversible promotions, source-of-inventory discipline, and explicit maintenance cost. C wins on behavioral safety cases, independent expected outcomes, uncertainty handling, and respecting the seed's no-second-loop rule.

The best merged spec is therefore not C alone. Use C's safety acceptance criteria with A's reproducibility controls and B's bounded, reversible execution controls; reject exceptions that weaken seed constraints. No additional repository facts or experiment results were needed or checked for this round.

#### Shared assumptions

| A-NNN | ACCEPT/REJECT/QUALIFY | reason |
|---|---|---|
| A-001 | QUALIFY | Archive completeness must be audited per required component; missing support blocks runnable-completeness claims under C FR-5. |
| A-002 | QUALIFY | Archives can support archive decisions, but present installed equivalence remains unverified under all three disclosures. |
| A-003 | REJECT | Naming two known gaps does not prove they are the only differences; require a full baseline comparison before alignment. |
| A-004 | REJECT | Isolated contract effects and an admissible corpus are not established; control baseline differences and establish independent expected outcomes first. |
| A-005 | REJECT | Unchanged algorithm compatibility after command integration is not proven; rerun consumer and boundary cases on the integrated candidate. |
| A-006 | REJECT | Prose presence does not establish executable enforcement of parsing, sealing, or verdict invariants. |
| A-007 | QUALIFY | #877 supplies approval-linked port decisions without waiting, but must distinguish existing downstream commitments from genuinely pending choices. |

#### Per-point positions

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

## Round 2: Rebuttals

### Variant A Advocate (architect)

# Round 2: advocate for Variant A (architect lens), rebuttals

#### Response to criticisms

1. **KEEP is a fourth outcome outside the seed's "align, retire, or iterate" (X-001).** Raised by B (weakness 1), C (X-001 vote), A (Round 1). **CONCEDED.** Fix: the outcomes are align (in two forms, keep-and-commit and fold, as B defines them), retire and iterate. A's KEEP becomes keep-and-commit and A's ALIGN becomes fold.

2. **C-5 states the #520 ban, then allows "named debt"; section 8 repeats it (X-002).** Raised by B (2), C (steelman), A (Round 1). **CONCEDED.** B objects that C's strict rule cannot pass while stoprule keeps its own ledger. The answer is to send the conflict to the owner: the findings author cannot waive a seed constraint, but the owner can. Fix: delete "or records the gap as named debt" from C-5 and the "Debt is named" bullet from section 8. An unmapped kept ledger goes under "Decisions asked of the owner" as a #520 conflict. It is never called compliant (B) and never endorsed (C). A's owner and end condition are recorded only if the owner accepts the conflict.

3. **FR-12's "known to port: the stoprule cap and the sealed ledger" settles OQ-2 early, and "port or do not port" has no place for an iterate outcome (A-007, X-006).** Raised by B (3), C, A. **CONCEDED.** Fix: the table "places the stoprule cap and the sealed ledger explicitly" and gains a third value, "undecided". Adopt C's rule that a pending item is never an unconditional instruction.

4a. **Promotion has no order, change-set unit or revert step (C-004, U-009).** Raised by B (4). On where this belongs: **REBUTTED.** The repository's hard limit sends any change to more than one source file through a written level-3 plan, and stoprule's promotion touches the command, skill, script, agent and tests. A promotion plan inside the findings document (B's section 11) would be a second plan that nobody checks. A's "the manifest is that plan's input, not work done now" draws the right line.

4b. **Same criticism, on content.** **CONCEDED.** The manifest binds that plan to two rules: one variant per change set, in decision order, and reverting a change set leaves the baseline byte-identical (B's P-5 and FR-15).

5. **The file list is written from memory and no hash is checked after the copy (C-008, A-001).** Raised by B, A (which also noted that tests and fixtures sit under `repo-files/`). **CONCEDED.** Fix: FR-5 takes its rows from `product-paths.txt`, gives each row its archive path under `source/` or `repo-files/` and a byte-identical flag, and checks sha256 after the copy. A's manifest columns stay, because B's rows lack them: mirror target, lookups to rewrite, the installer check, the #878 check, and the rubric pinning test.

6. **The #890 rule misses derived figures, and A allows superiority claims that carry citations (C-006).** Raised by B (9), C. **CONCEDED.** Fix: add "or any number derived from one" and B's rule that every citation of the folder must justify itself. Replace A's permission with C's "no record declares a measured winner from the supplied evidence". The three evidence grades stay.

7. **Acceptance checks only that documents exist, and #733's five gate fields are listed as facts with no check (C-001, A-005, U-012, U-013).** Raised by C, A. **CONCEDED.** Fix: add C's FR-8 matrix (one valid report and five rejection cases) and C's FR-15 boundary table. Each case names a test path that fails on that case.

8. **The stated test covers ITERATE only (C-002).** Raised by C. Kept files already get guard tests in section 8; align and retire get nothing. **CONCEDED.** Fix: field 9 becomes "Checks": FR-11 for iterate, compatibility and regression checks for align, downstream-retention checks for retire.

9. **A field map cannot rule out matching counts that hide different findings (C-009).** Raised by C. **CONCEDED.** Add C's ledger cases (duplicates, changed severity, repeats, an edit after sealing) to FR-6's acceptance. The map stays: it is the only artifact that shows which fields have no counterpart.

10. **The iterate test has no independent expected outcomes and no inconclusive rule, and it leaves the variant arm's base text unfixed (C-007, A-004).** Raised by C, B. **CONCEDED.** Add C's expected outcomes, regression limits and inconclusive rule, and B's "never another iterate". Add an eleventh field: the variant arm is rebased onto the comparator commit, or each base-text difference is declared a confound (see new evidence item 3).

11. **FR-8 does not ask whether a script enforces the contract (A-006, C-003).** Raised by B (12), C. **CONCEDED.** Each FR-8 row records "prose, executable or both". A verdict-type contract folded as prose alone becomes an owner decision.

12. **The comparison assumes only two sections differ (A-003).** Raised by B, C, A. **CONCEDED** and verified (new evidence item 1). FR-8 diffs each variant against today's command in full and classifies every hunk.

13. **The #878 check assumes the checker exists (C-010).** Raised by C. **CONCEDED.** Add "an unavailable checker is a reported verification gap, not a pass".

14. **The copy ban misses the sync-dev output, installed copies and new `spec-panel-*` commands, and there is no "silence is never approval" rule (X-003, C-005).** Raised by B, C, A. **CONCEDED** for both additions. A's approval states stay as the base: "the commit approved" is C's document revision, "only for the records it covers" is C's partial scope, and "rejected" is a state B lacks.

15. **Open questions have no proposed defaults, so the owner does more work (C-013).** Raised by B. **REBUTTED.** A's findings section 2 gives "each owner call with options and the author's recommendation". The recommendation follows the evidence and never binds the spec. B's X-004 shows the cost of the alternative: its OQ-1 default leaked into the binding FR-10.

16. **Owners are named as if they had agreed (C-013).** Raised by C. A's owners are roles ("#549 plan owner", "Issue author"), except Clay, whom the seed names. **REBUTTED.** Add one rule from C: unassigned roles are marked pending and escalated.

17. **There is no rule for choosing between two possible outcomes (U-006).** Raised by B. **CONCEDED.** Adopt P-1, P-2, P-5 and P-6. Adopt P-3 only together with item 11's field.

18. **There is no numbered debt register and no table that separates proposed, executed, failed and unavailable checks (C-012).** Raised by B, C. **CONCEDED.** Both become findings sections. A's fixed location, owner-decisions section and evidence index stay as the base.

#### Updated assessment of B and C

**B, steelman first.** B's defense was the most self-critical: it conceded X-004, X-005 and X-006 with a small fix for each. I now rate B's closed list of edits allowed after the copy higher than before. That list is exactly what each row of A's manifest needs, and "copy, then hash" best protects the frozen rubric. B's point against C (FR-3 and FR-11 cannot both pass if stoprule's report forms a separate loop) is real; item 2 answers it. **Critique, revised.** B's X-004 fix adds one allowed edit, the hard gate. Seven hunks differ outside the two sections (new evidence item 1), so the promoted command would still run the superseded boundary-table rule. The list should hold the three mechanical edits plus each base-text hunk the owner's OQ-1 answer adopts. B's advocate did not defend C-9 ("#877 merges before #734"), and B's own weakness 9 says it opens a regression window. I have not checked the 7,589-line figure.

**C, steelman first.** C answered my Round 1 claim that its "owned unresolved mapping" is the same escape as A's debt: it is "a visible blocker, not permission to waive the seed". Read with FR-11's non-endorsement sentence, it is stricter than A's rule, and I withdraw the claim. C's advocate conceded every reproducibility gap I raised. **Critique, revised.** C's advocate says "Explanation alone must not authorize a merge", which supports A on X-005, against B's vote for C. C's FR-4 and FR-9 cover only the two newer sections, so the A-003 gap applies to C too. C still names no location and no baseline commit.

#### New evidence

I read three repository files: the armb archive (`.../instruments/commands/sc/spec-panel-armb.md`, which is the base text plus `name:`), `src/superclaude/commands/spec-panel.md`, and `.../builds/stoprule/source/spec-panel-stoprule.md`.

1. **A-003 is false.** Diffing the armb archive against today's command gives these hunks:
   - `2c2`: `name:`.
   - `6c6`: front matter, where `mcp-servers: [context7]` becomes `[litellm, context7]`.
   - `22a23`: a Usage line that adds `--target-release`, `--unattended`, `--report-dir` and `--improve`.
   - `36c37,38` and `38c40`: a new `--target-release` rule in Behavioral Flow.
   - `256,262c258,268`: the hard gate.
   - `311c317`: the boundary-table rule changes from "minimum 6 input condition rows per guard" to "the menu, not a quota".
   - `326,328c332,334`: GAP changes from "automatically generates a finding with **MAJOR** severity minimum" to "blocking when it names a concrete wrong outcome".
   - `399,400d404`: two `sc:roadmap` rows deleted.
   - `447a452,463`: `## Unattended mode`.
2. **Why the assumption looked true.** The net change is +4 +12 +1 +1 −2 = +16, which is exactly 488 − 472. The two named sections fit the count only because the other changes cancel out.
3. **The drift changes grading, not only wording.** Under the base text every GAP cell is at least MAJOR; under today's text it is blocking only under a condition. A finding-count difference from an iterate arm built on the base text could therefore come from the grading rule rather than the contract. This makes the A-004 confound concrete.
4. **Stoprule carries base-text markers.** Its line 6 reads `mcp-servers: [context7]`, line 18 says its "base is the 472-line Arm B `spec-panel.md`", and line 320 keeps "minimum 6 input condition rows per guard". A byte-identical promotion (B's OQ-1 default) would ship the superseded rule. My search found no match for the old GAP-to-MAJOR sentence in stoprule, so whether stoprule still grades the old way is UNVERIFIED. The answer decides whether the "confirmed 0" that #733 reads means the same thing under both commands (A-005).
5. **The repository's level-3 hard limit** supports A's FR-13 split (item 4a).

#### Shared assumptions

| Point | Position | Changed? | Why |
|---|---|---|---|
| A-001 | QUALIFY | no | It holds for stoprule (its command is under `source/` and `product-paths.txt` exists) and is unchecked for the others. A hash per row exposes any gap. |
| A-002 | ACCEPT | no | All three disclose that the installed state is unverified. The archives are the only workable basis. |
| A-003 | REJECT | no | Verified: seven of the nine hunks lie outside the two named sections. |
| A-004 | REJECT | yes (was QUALIFY) | The base text grades GAP cells differently from today's text (item 3). |
| A-005 | QUALIFY | no | Stoprule keeps base-text rules. C's FR-8 matrix must be rerun on the integrated command. |
| A-006 | QUALIFY | no | True for descriptive contracts, false for verdict-type ones. |
| A-007 | ACCEPT | no | #549's list is open. A's FR-12 sentence breaks this and is fixed in item 3. |

#### Per-point positions (revised)

| Point | Superior | Changed from Round 1? | Evidence |
|---|---|---|---|
| S-001 | TIE | no | A and B both have metadata, a baseline commit and constraints; C has none. |
| S-002 | B | no | B's FRs cite principles and its risks cite IDs; C's risks have no IDs. |
| S-003 | B | no | "keep-and-commit" cannot be confused with the disposition "keep". |
| C-001 | B | no | Acceptance runs in the repository; C's behaviour cases should join it in that form. |
| C-002 | A | no | Revision log and "n/a" with a reason; add C's checks for every outcome. |
| C-003 | TIE | no | A and B pin `44e877319`; all three under-scope the diff. |
| C-004 | A | no | The ledger record cites stoprule's; promotion order belongs to the plan the manifest constrains. |
| C-005 | A | no | A rejected state, the approved commit, and scope limited to covered records. |
| C-006 | B | no | It catches derived figures and can be checked by search. |
| C-007 | A | no | Ten operational fields; add C's expected outcomes and a rebase field. |
| C-008 | A | no | Mirror, lookup, installer and #878 columns; merge B's source list and post-copy hash. |
| C-009 | TIE | yes (was A) | A's field map is unique; C's non-endorsement rule and ledger cases control #520 better than A's debt rule. |
| C-010 | C | no | "An unavailable checker is a reported verification gap". |
| C-011 | C | yes (was A) | Three lists, and no pending item becomes an instruction; merge A's 12-contract list. |
| C-012 | A | no | A fixed location, an owner-decisions section and an evidence index; C names no location. |
| C-013 | A | no | Role owners and "Needed by", with no defaults leaking into requirements. |
| X-001 | B | no | Two forms of align keep the seed's three values. |
| X-002 | C | no | The author cannot waive "must not"; escalating to the owner answers B's objection. |
| X-003 | B | no | The widest gate: sync-dev output, installed copies, new commands. |
| X-004 | C | no | OQ-1 stays open but gated; B's closed list forbids the owner's answer. |
| X-005 | A | no | Retire ports nothing; C's own advocate rejects merges authorized by an explanation alone. |
| X-006 | C | no | The "undecided" list survives an iterate outcome. |
| X-007 | A | no | VERIFIED needs a path and line; C calls the seed brief verified. |
| A-001 | B | yes (was NONE) | `product-paths.txt` plus a hash per row turns a missing archive file into a row that cannot be filled. |
| A-002 | B | no | Four named claims that cannot be checked. |
| A-003 | NONE | no | Seven hunks outside the two sections; no variant requires a full diff. |
| A-004 | NONE | no | No variant fixes the variant arm's base text. |
| A-005 | C | no | The FR-8 matrix is the only check on #733's fields. |
| A-006 | C | no | Only C asks "prose, executable enforcement, or both". |
| A-007 | C | no | Three lists; no pending item becomes an unconditional instruction. |

### Variant B Advocate (refactorer)

# Round 2: Variant B advocate (refactorer lens), rebuttals

#### Response to criticisms

1. **FR-10 allows only three edits after the copy. That forbids an OQ-1 answer that merges the hard gate, and R-5 calls the result a regression (X-004).** Raised by A (R1), C (R1), B itself (R1 #9). **CONCEDED**, with one correction on severity. Fix: FR-10's allowed edits become the three mechanical edits plus any change the owner's approved OQ-1 answer adopts, each tied to a named diff hunk. Severity: the promoted command is new and opt-in, and `spec-panel.md` keeps its hard gate, so R-5 should say "feature gap in the new command", not "regression".

2. **B's fix adds one edit (the hard gate), but seven hunks differ outside the two sections, so stoprule would still run the old boundary-table rule.** Raised by A (R2). **CONCEDED in part, REBUTTED in part.** I confirmed that stoprule's command line 320 still says "minimum 6 input condition rows per guard". The GAP hunk, however, does not apply to stoprule. Its line 335 already says a GAP "is blocking only under rubric B1-B3 of the Review Loop, otherwise minor", and its `SKILL.md:46` says "never an automatic MAJOR". So the hunk list has to be built separately for each variant. A hunk that would change a rule the frozen rubric controls is excluded (C-7).

3. **FR-14 says retiring changes nothing, yet the OQ-3 default retires all three and folds c3 and c4 (X-005).** Raised by A (R1) and B itself; C voted A. **CONCEDED.** Under B's own definitions, a variant whose contract is merged into the baseline is a *fold*. Fix: each variant whose c3 or c4 contract is merged is recorded as fold, and the rest are retired. That is A's ALIGN, so I now vote A.

4. **The two port lists cannot hold an iterate outcome (X-006).** Raised by A, C, B itself. **CONCEDED.** Adopt C's "undecided" list, and C's rule that a pending item is never an unconditional instruction.

5. **C-9's "#877 merges before #734" is a sequencing decision the seed did not make.** Raised by A (R1); A (R2) notes that it went undefended. **REBUTTED.** The seed says "#734 adds an `## Unattended mode` to the stoprule command", and the enrichment says `src/` has no `spec-panel-*` command. #734 cannot edit a file that only #877's promotion brings in, unless #734 promotes it itself, which contradicts the seed's keep-and-commit record in #877. Concession: C-9 should show this reasoning, and my R1 "regression window" overstated the cost (item 1).

6. **There is no revision rule, so a revisit rewrites a record in place.** Raised by A (R1). **CONCEDED.** Adopt A's append-only revision log and "one place per fact".

7. **"Prose before code" (P-3) cannot show that a fold keeps enforcement (A-006).** Raised by C (R1) and B itself; A (R2) adopts P-3 only with that guard. **CONCEDED**, with one clarification. The OQ-2 default does not claim that prose carries sealing. It sends sealing to `review-ledger/1`, which is code. Whether `review-ledger/1` can seal is UNVERIFIED here, and A's FR-6 field map is what would show it. Fix: P-3 applies only to contracts that describe behaviour. Each contract records "prose, executable or both". Folding a verdict-type contract as prose alone becomes an owner decision.

8. **Defaults leak into binding requirements, and owners are named as if they had agreed (C-013).** Raised by A (R1, R2 #15) and C (R1). **CONCEDED on the leak**: FR-10's closed list builds in the OQ-1 default. **REBUTTED on defaults as such**: A's "author's recommendation" is the same device in another place. B's OQ-7 already marks its owners "not yet confirmed", and the other owner named is Clay, whom the seed names. Fix: the defaults move to the findings document's "Decisions asked of the owner" as recommendations, no FR may assume one, and C's rule applies (an unconfirmed role is marked pending and escalated).

9. **A promotion plan inside the findings document (section 11, FR-15) is a second plan that nobody checks, and it imposes promotion sequencing (C-004, C-012).** Raised by A (R2 4a) and C (R1). **CONCEDED.** The repository's hard limit sends any change to more than one source file through a written level-3 plan, and stoprule lists 16 paths. Fix: section 11 becomes "Constraints on the promotion plan": one variant per change set in decision order, FR-15's checks, and a byte-identical baseline after a revert. A has already adopted this content (R2 4b).

10. **A "declared exception" turns a forbidden second loop into a permitted one (X-002).** Raised by C (R1) and A (R2 #2). **CONCEDED on who decides; REBUTTED on the substance.** The author cannot waive the seed's "must not". B's point still stands: the seed both keeps stoprule with its script and bans a second loop, so C's FR-11 on its own could leave the findings impossible to finish. A's R2 fix resolves this, and I adopt it. FR-8's "declared exception" becomes "#520 conflict, decision asked of the owner". It is never recorded as compliant and never endorsed.

11. **B's approval states are weak: no rejected state, no approved commit, no rule for partial approval (C-005).** Raised by A, C and B itself. **CONCEDED.** Adopt A's four states and A's approved commit, plus C's partial scope and "silence is never approval".

12. **FR-6 compares only the two named sections (A-003).** Raised by A, C and B itself. **CONCEDED.** A's diff shows nine hunks. Fix: FR-6 adds a full diff per variant, with each hunk classified as adopt, decline, or rubric-bound (meaning it stays as is).

13. **Template field 13 repeats FR-11.** Raised by B itself and A (C-002). **CONCEDED.** Field 13 becomes a pointer to the port list.

14. **Acceptance checks only that documents are present, not how the system behaves (C-001).** Raised by C (R1). **REBUTTED in part.** B's acceptance checks are commands that run (`uv run pytest`, `make verify-sync`, sha256 equality), not checks for documents. **CONCEDED in part**: B has no rejection cases for #733's five fields. Fix: add C's FR-8 matrix and FR-15 boundary table as named pytest cases, so they run the same way as B's other checks.

15. **B gives no per-contract line in today's command (C-003).** Raised by C (R1). **CONCEDED.** Adopt A's rule: every contract marked yes or partial cites a line in today's command.

16. **C's #890 rule beats B's (C-006).** Raised by C (R1). **REBUTTED.** B's C-4 already says decisions rest "on structure and dependencies, not on measured wins", which is C's "no measured winner". FR-5's rule (each citation of the folder names the #890 claim it falls outside, or is removed) also reverses the burden of proof, and it can be checked by search.

17. **The 7,589-line figure was not checked.** Raised by A (R2). **REBUTTED.** `wc -l` on the four archived scripts gives 1,740 + 2,668 + 1,131 + 2,050 = 7,589. The figure is now VERIFIED.

18. **Self-found: FR-10's byte-identical copy from `product-paths.txt` would overwrite files that already exist, and FR-15 forbids `docs/` while that list contains two design documents.** Raised by B itself (new evidence 2 and 3). **CONCEDED.** Fix: each row is flagged as a new file or an existing one. A new file is copied and its hash checked. An existing file is never copied: its archive diff is applied again as a reviewed edit. Design documents go wherever the owner's answer to A's OQ-8 puts them.

#### Updated assessment of A and C

**A, steelman first.** A conceded KEEP, the named-debt escape and "known to port", and it checked the base-text assumption with a real diff. Its 4a point about the level-3 hard limit is correct. A is now the best base *document* (fixed location, approval states, manifest columns, revision log); merge in B's principles, debt register, source list and runnable checks, and C's safety cases. **Critique.** A's FR-5 is written from memory. It lists "two tests, fixtures, two design documents" and misses `tests/recommend/test_routing_refresh.py`, which stoprule's build changed. A's suggested repair (allow "each base-text hunk the owner's OQ-1 answer adopts") needs one limit: a hunk that would change a rubric-bound rule is excluded. A's UNVERIFIED point about how stoprule grades GAP cells is now settled: stoprule does not use the old automatic-MAJOR rule.

**C, steelman first.** C's FR-8 matrix, its boundary table and its undecided list are still the best safety content of the three variants. With A's route to the owner added, C's strict #520 sentence becomes something the findings can actually pass. **Critique, sharpened.** The X-003 loophole is larger than it looked: 10 of stoprule's 16 product paths (two design documents and eight test and fixture files) lie outside `src/`. C's "distributable source" gate leaves all 10 free to copy before approval. C still pins no baseline commit and names no location. C's advocate wrote "Explanation alone must not authorize a merge", which argues against C's own FR-1 on X-005.

#### New evidence

The task allowed three reads. I used them on: stoprule's `product-paths.txt`, one `wc -l` over the four scripts, and one search of stoprule's `source/` folder. File listings were also used. `...` = `.dev/experiments/346-validation/phase5/final-bundle/builds/`.

1. **The debt figure is verified.** The scripts run 1,740 (diffgate), 2,668 (ledger), 1,131 (ponytail) and 2,050 (stoprule) lines, a total of 7,589.
2. **A-001 holds for stoprule.** `.../stoprule/product-paths.txt` lists 16 paths, and the listing shows all 16 under `.../stoprule/repo-files/`. `product-paths.txt` also exists for diffgate, ledger and ponytail (and for a `minfix` build outside the five), so FR-10's source is available for every candidate.
3. **Two of the 16 paths already exist in today's repository:** `docs/designs/spec-panel-review-loop.md` and `tests/recommend/test_routing_refresh.py`. A byte-identical copy would overwrite them. Whether they differ from today's files is UNVERIFIED (the read budget ran out). Only a list built from `product-paths.txt` surfaces the routing-test change at all; lists written from memory (A's FR-5, C's FR-3) leave it out.
4. **Stoprule's GAP rule is its own and is tied to the rubric.** Command line 335 says a GAP is "blocking only under rubric B1-B3 of the Review Loop, otherwise minor"; `SKILL.md:46` says "never an automatic MAJOR"; `refs/rubric.md:14` names GAP rows as candidates that must meet B1-B3. Line 320 keeps the old quota, "minimum 6 input condition rows per guard". So the GAP hunk from today's text must not be applied to stoprule (C-7), while the quota hunk is a real choice for the owner.
5. **The fixture `tests/skills/fixtures/stoprule/spec-panel-armb-base.md` ships with stoprule's tests.** This suggests the tests compare against the base text. Whether adopting hunks breaks them is UNVERIFIED, and the FR-15 `uv run pytest` run is the check that would show it.
6. **C-9 follows from the seed** (item 5): #734 edits a command that only #877 brings into the repository.

#### Shared assumptions

| Point | Position | Why |
|---|---|---|
| A-001 | QUALIFY (reason revised) | It holds for stoprule (16 of 16 paths under `repo-files/`) and is unchecked for the other three. Two of the 16 paths already exist in the repository, so "copy from the archive" must become "copy new files, apply edits again to existing ones". |
| A-002 | ACCEPT | All three variants disclose that the installed state is unverified; the archives are the only workable basis. |
| A-003 | REJECT | A's diff shows nine hunks; seven lie outside the two named sections. |
| A-004 | REJECT (was QUALIFY) | armb is the base text plus `name:`, so it carries the old GAP-to-MAJOR rule (A's hunk 326-328). An iterate arm built on it would measure the grading rule, not the contract. |
| A-005 | QUALIFY | The GAP change does not touch stoprule (line 335), but the line-320 quota does. Rerun C's FR-8 matrix after any hunk is adopted. |
| A-006 | REJECT | False for verdict-type contracts; each fold records "prose, executable or both". |
| A-007 | ACCEPT | #549's list is still open; the undecided list keeps it open honestly. |

#### Per-point positions (revised)

| Point | Superior | Changed from Round 1? | Evidence |
|---|---|---|---|
| S-001 | TIE | yes | A and B both have metadata, a baseline pin and constraints; B's principles are content (U-006), not structure. |
| S-002 | B | no | FRs cite principles and risks cite FR, P and OQ IDs; C's risks have no IDs. |
| S-003 | TIE | no | Wording only; the KEEP-versus-keep question is settled under X-001. |
| C-001 | B | no | Acceptance runs as commands; C's behaviour cases should join as pytest cases. |
| C-002 | A | no | Revision log, "n/a" with a reason, pointers instead of repeats; B's field 13 repeats FR-11. |
| C-003 | A | yes | A requires a line in today's command for every yes or partial; B's FR-7 gives none. |
| C-004 | TIE | yes | A's rule that the ledger record cites stoprule's and B's promotion order are both needed; the order belongs in the plan constraints. |
| C-005 | A | no | A rejected state and the approved commit; add C's partial scope and silence rule. |
| C-006 | B | no | Checkable by search, catches derived figures; C-4 already bars measured wins. |
| C-007 | A | no | Ten fields; add C's expected outcomes, B's "never another iterate" and A's rebase field. |
| C-008 | B | no | Only `product-paths.txt` surfaces `tests/recommend/test_routing_refresh.py`; add a new-or-existing flag and A's columns. |
| C-009 | TIE | yes | A's field map plus C's ledger cases and non-endorsement rule. |
| C-010 | C | no | "An unavailable checker is a reported verification gap". |
| C-011 | C | no | Component-level dispositions and three lists; keep B's P-1 (no script is merged in part). |
| C-012 | A | yes | Fixed location, owner-decisions section, evidence index; B's section 11 is a second, unchecked plan. |
| C-013 | A | yes | Recommendations stay in the findings, never in FRs; B's OQ-1 default leaked into FR-10. |
| X-001 | B | no | Two forms of align keep the seed's three outcomes. |
| X-002 | C | yes | The author cannot waive "must not"; the conflict goes to the owner (A's R2 fix). |
| X-003 | B | no | 10 of 16 stoprule paths lie outside `src/`; B's gate covers them, C's wording does not. |
| X-004 | C | no | OQ-1 stays open but gated; B's closed list forbids the owner's answer. |
| X-005 | A | yes | B's own "fold" equals A's ALIGN; an explanation alone must not authorize a merge. |
| X-006 | C | no | The undecided list survives an iterate outcome. |
| X-007 | A | no | VERIFIED needs a path and a line; C calls the seed brief verified. |
| A-001 | B | no | All 16 product paths exist under `repo-files/`; the list makes any gap visible. |
| A-002 | B | no | Four named claims that cannot be checked. |
| A-003 | NONE | no | Nine hunks; no variant requires a full diff. |
| A-004 | NONE | no | No variant fixes the base text of the variant arm. |
| A-005 | C | no | The FR-8 matrix is the only check on #733's fields; stoprule's line-320 quota still needs it. |
| A-006 | C | no | Only C asks "prose, executable enforcement, or both". |
| A-007 | C | yes | Three lists; no pending item becomes an instruction. |

### Variant C Advocate (qa)

#### Response to criticisms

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

#### Updated assessment of A and B

**A, steelman.** Its field map, approved revision, canonical table and append-only history make it the strongest document foundation. Its Round 2 concessions now accommodate behavioral tests, three-way handoffs and full baseline comparisons. I increase A's standing on template and findings structure. Its explanation that promotion needs a separately checked plan is persuasive. Remaining caution: a field map is necessary but cannot establish equivalent sealing or counting behavior; prose-only verdict enforcement cannot become seed-compliant merely through an owner-decision label.

**B, steelman.** Its inventory, post-copy hashes, maintenance accounting and reversible units expose real operational risks. Round 2's existing-file distinction prevents destructive snapshot replacement. Its stoprule GAP correction also usefully limits A's generalization from armb. I now prefer B's #890 screening: it already bars measured wins and catches derived figures. However, product-path completeness is not dependency completeness, and a whole-suite test command is not proof that the consumer boundary is covered. B's #734 argument establishes a prerequisite—availability of the promoted command—not an independently binding merge-order instruction; retain the dependency and obtain the actual approved sequencing. Calling an opt-in command's missing safety behavior a feature gap does not remove the need to test it.

Neither defense displaces C's consumer rejection matrix, independent expected outcomes, or honest distinction between unavailable checks and passes.

#### New evidence

I used exactly three repository verification reads: stoprule's product list and its two archived test files. No tests were executed. Below, `R` means `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/`; test paths are relative to `R`.

1. **The archived tests actively prohibit the proposed integration.** `tests/skills/test_spec_panel_stoprule.py:193–201` asserts no unattended section, exactly one refusal of the unattended option, and equality with the old base outside specified blocks. Its drift checker rejects added or removed lines, including blank lines (`105–122`). This strengthens B's fixture suspicion into direct evidence: an owner-approved integration requires coordinated test-expectation changes, not just a command edit followed by running the old suite. Preserve frozen-rubric checks while revising only approved baseline expectations.

2. **Product inventory is not a closed test dependency list.** That same file imports cap constants from `tests.skills.test_review_severity_rule` (`14–15`); the product list does not include that module. This does not prove today's repository lacks it. It proves that “all product paths exist” alone cannot establish runnable completeness. Add a transitive dependency/collection check, without automatically promoting unrelated files. The archived test already checks installer naming (`270–277`), so reuse that test rather than inventing a duplicate.

3. **Integrity success and authorization success are different.** `tests/skills/test_stoprule_script.py:1145–1160` explicitly expects a FAIL report to pass `check` with exit zero. Conversely, `1536–1553` encodes tampering that yields a finalized PASS but must fail `check`. C's five consumer conditions must therefore be tested together at the downstream gate: neither a zero exit nor a printed PASS alone permits work. These are assertions in archived tests, not observed current results.

4. **PASS is not necessarily absence of all known debt.** The behavioral test at `1272–1308` expects a late-found claim, an owner label count of one, “PASS with known debt,” and a final PASS together. C must distinguish confirmed-blocking zero from all-finding zero; its empty-versus-clean rule cannot redefine the frozen policy. Add an explicit known-debt case with the existing contract's expected outcome, and record any downstream policy conflict rather than silently changing rubric semantics.

#### Shared assumptions

| Point | Position | Why |
|---|---|---|
| A-001 | QUALIFY | Product existence is necessary; imported test dependencies and existing-target edits also need verification. |
| A-002 | QUALIFY | Archives support archive decisions, not proven present installed equivalence; unchanged. |
| A-003 | REJECT | A's full diff and B's stoprule correction require per-variant reconciliation, not two-section checking. |
| A-004 | REJECT | Baseline drift and independent outcomes must be controlled before attributing measured benefit; unchanged. |
| A-005 | REJECT | Integrated compatibility is still unproven; archived tests additionally forbid unattended integration as written. |
| A-006 | REJECT | Prose alone does not preserve executable parsing, sealing or verdict guarantees; unchanged. |
| A-007 | QUALIFY | Keep approved commitments distinct from pending choices and scope-linked #549 instructions; unchanged. |

#### Per-point positions (revised)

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

## Round 2.5: Invariant Probe

Fault-finder output is in invariant-probe.md (15 findings: 3 ADDRESSED, 12 UNADDRESSED; UNADDRESSED HIGH 6, MEDIUM 6). Status after the probe: BLOCKED_BY_INVARIANTS. Round 3 was run to resolve the findings.

## Round 3: Final Arguments (invariant-probe resolution)

### Variant A Advocate (architect)

# Round 3: advocate for Variant A (architect lens), final arguments

#### Final position

The merged spec should take the 30 Round 2 winners and carry the twelve amendments below as explicit text, because a merge of the winners alone fails INV-015. All twelve findings are ADDRESS; eight use repairs that all three advocates accepted in Round 2, and the rest only guard gates the seed already sets. Six of the twelve come from my own Variant A (INV-001, 003, 005, 006, 009, 013), and I give the fix for each instead of defending the text.

#### Disposition of each unaddressed finding

Round 2 references: "A 14" means round-2-A item 14, and so on. Repository reads this round: archived `test_spec_panel_stoprule.py` (import lines and lines 100-204) and today's `tests/skills/test_review_severity_rule.py`.

| INV | Disposition | Exact amendment text or reason | Diff point amended | Agreed in Round 2? |
|---|---|---|---|---|
| INV-001 | ADDRESS | Add to FR-14: "The findings document is committed before it is presented. The approval record names that commit and the full sha256 of every manifest row as recorded there. Any later change to the document, a manifest row, an archived source or today's `spec-panel.md` returns the affected records to pending until the owner approves the new commit. A revision-log entry never carries approval forward." Add to the post-copy hash check: "Before the copy, each source's sha256 is compared with the approved manifest value, not only with the target after it." Source: A's FR-14 named a commit but no re-approval rule. | C-005 (A); C-008 (B) | no (the approved-commit field itself: yes, A 14, B 11) |
| INV-002 | ADDRESS | Add to the inventory rule: "Each manifest row is flagged NEW (no file at the target path at the baseline commit) or EXISTING. A NEW row is copied byte-identical and its hash checked. An EXISTING row is never copied: the archive's change to that file is applied again as a reviewed edit and recorded on the row. `docs/designs/spec-panel-review-loop.md` and `tests/recommend/test_routing_refresh.py` are EXISTING. Design-document rows go where the owner's OQ-8 answer puts them, and the promotion plan's edit scope names `docs/` for those rows only." | C-008 (B) | yes (B 18, C 4; A accepts) |
| INV-003 | ADDRESS | Add to FR-14: "Status becomes approved, approved with amendments or rejected only with a link to Clay's own act, such as his comment, review or commit on `IronbellyOrg/IronClaude` or a quoted, dated message with its source, that names the findings commit. The findings author never sets that status alone. Publication, silence, a passed deadline or an earlier experiment is never approval." Source: A's FR-14 had no proof of who approved. | C-005 (A) | no (silence rule: yes, A 14, B 11) |
| INV-005 | ADDRESS | Add FR-11 field 11: "Variant-arm base: the variant arm is rebased onto the comparator commit, or every base-text hunk outside the variant's own contracts (for example the GAP grading rule, base lines 326-328 against today's 332-334) is declared a confound. A result with an undeclared base difference is reported as confounded, never as a win." Source: A's FR-11 fixed only the comparator. | C-007 (A); closes A-004 | yes (A 10, B C-007 row, C 5) |
| INV-006 | ADDRESS | Change FR-11 field 9 to: "Default outcome on failure, an inconclusive result or a missed deadline: RETIRE, never another ITERATE." Add to FR-14: "Approving an ITERATE record authorizes only its stated test. The test runs from the `.dev/` archive or a temporary checkout and places nothing under `src/`, `tests/`, `docs/` or `plugins/` (C-2). A passing test changes the outcome through a revision-log entry, and the revised record needs a new approval before any promotion." Source: A's "normally RETIRE". | C-007 (A); C-005 (A) | yes for the default (A 10, B C-007 row, C 5); no for the second approval |
| INV-008 | ADDRESS | Add to the stoprule record: "The record reconciles the seed's six decided items with the 16 rows of `product-paths.txt`, tagging each row as one of the six, a test or fixture of one, a design document, or an edit to an existing file. Approval covers manifest rows by path, and an unlisted row is not promoted. The manifest lists every module the copied tests import from outside the 16 rows, with its state at the baseline commit, and does not promote it. An installed-file hash match vouches for installed files only. A variant with no `product-paths.txt` (armb) lists its one command file as its whole inventory." New evidence: the archived test's line 15 imports `AT_CAP_CLAUSES` and `CANONICAL_CAP_TEXT`, both defined today at `tests/skills/test_review_severity_rule.py:237-238`, and line 167 asserts the command contains them. A change to either value at HEAD would therefore fail the copied test. Whether the values still match is UNVERIFIED, because no test was run. | C-008 (B); C-005 (A) | no (dependency check: C 4 only) |
| INV-009 | ADDRESS | Replace A's glossary entry (variant-A.md:40) with: "#890-affected evidence: any figure in `.dev/eval-workspaces/tasklist-review-panel/`, or any figure derived from one. The same definition governs the evidence rule and FR-11 field 3. Because #890 has no record in the repository, a claim that a figure falls outside #890 is graded UNVERIFIED and supports no outcome." The owner must be told that the named yardstick contributes nothing until #890 is recorded. That is tolerable because C-4 rests decisions on structure, not on measured wins. Source: A's two-folder definition. | C-006 (B); C-007 (A) | no (derived-figure rule: yes, A 6) |
| INV-010 | ADDRESS | Add to the #733 matrix: "Empty or missing input is rejected and never reported as PASS with confirmed 0 (C's FR-15: 'Empty input shall be distinguished from a verified absence of findings'). A 'PASS with known debt' report is tested against its archived expected outcome (`test_stoprule_script.py:1272-1308`). Whether #733's gate accepts such a report is a decision asked of the owner, and the frozen rubric is not changed." | A-005 (C) | yes for FR-15 (A 7, B 14); the known-debt case is from C's new evidence 4 |
| INV-012 | ADDRESS | Replace the closed edit list with: "Allowed edits after the copy are the three mechanical ones (#878 front matter, package-root path rewrites, `name:`) plus each base-text hunk that the owner's OQ-1 answer adopts, named by hunk, excluding any hunk that changes a rule the frozen rubric controls (C-7). Each allowed command edit ships in the same change set as the matching edit to the copied test expectations (`test_spec_panel_stoprule.py:193-201`, the no-unattended and no-drift assertions), named on the manifest. Tests that pin the rubric hash are never edited. #734 owns `## Unattended mode` and its test edits." I verified the conflict: `drift()` (lines 105-122) rejects "any added, removed or changed line", line 201 requires `drift(...) == []`, and lines 193-197 forbid an unattended section. | C-008 (B); X-004 (C) | yes (B 1-2, C new evidence 1, A's Round 2 critique of B) |
| INV-013 | ADDRESS | Delete "or records the gap as named debt with an owner" from C-5, and delete the "Debt is named" bullet. Add: "A kept or aligned variant whose ledger or report does not map to `review-ledger/1` and `review-panel-resolution/1` is listed under 'Decisions asked of the owner' as a '#520 conflict, decision asked of the owner'. It is never called compliant and never endorsed, and its promotion is blocked until the owner gives an explicit instruction, proved as in INV-003. The findings are complete with the blocker recorded. If he accepts the conflict, the record names an owner and an end condition." Source: A's C-5. | X-002 (C); C-009 (TIE) | yes (A 2, B 10, C 8) |
| INV-014 | ADDRESS | Replace "without an explicit explanation" in C's disposition check with: "A RETIRE record marks no component keep or merge. A contract that must survive moves the variant to align (fold), or the record cites a separately approved contract decision. An explanation is evidence, not approval." | C-011 (C); X-005 (A) | yes (C 9, B 3, A's X-005 row) |
| INV-015 | ADDRESS | For G4, add to FR-8: "Each record carries a full diff of the variant's command against today's `spec-panel.md` at the baseline commit, built separately for each variant. Every hunk is classified adopt, decline or rubric-bound, with lines cited on both sides. For stoprule this includes line 320's 'minimum 6 input condition rows per guard' (an owner choice) and its own GAP rule at line 335 (rubric-bound). A record with an unclassified hunk cannot be approved." G5, G6 and G7 close through INV-005, INV-013 and INV-003. G3's #890 weakness is disclosed under INV-009. | C-003 (A); closes A-003 | yes (A 12, B 12, C 2) |

#### Remaining disagreements

1. **Proof of approver and re-approval (INV-001, INV-003, INV-006).** These go further than Round 2 agreed, and B or C may call them new scope. My answer is that they only enforce the seed's "before he approves". Without them, an archive edited after approval or a line typed by the author saying "approved" passes the gate.
2. **What approval covers (INV-008).** A's FR-14 approves records. I now propose that it approves the manifest rows inside each record. Approving a record alone does not say which of the 16 paths the seed's six-item decision covers.
3. **C-9, "#877 merges before #734".** B says this follows from the seed. C says it is a prerequisite, not a merge order. It is not a probe finding, so it stays an owner decision under C-013.
4. **Whether the copied tests pass today.** Under INV-008 and INV-012 this stays UNVERIFIED until the promotion plan runs `uv run pytest`. No advocate ran the tests.

#### Final concessions

- Variant A is the source of six findings: INV-001 and INV-003 (FR-14 has no re-approval rule and no proof of approver), INV-005 (FR-11 field 2 fixes only the comparator), INV-006 (field 9 says "normally RETIRE"), INV-009 (line 40's two-folder definition) and INV-013 (C-5's debt escape). I accept each fix above.
- A's FR-5 file list was written from memory and missed `tests/recommend/test_routing_refresh.py`. B's inventory built from `product-paths.txt` is the only one that can carry the NEW and EXISTING flags, so it wins C-008 outright.
- C's Round 2 rule ("Votes compare the submitted variants, not repairs merely promised in debate") is right, which is why the amendments must be carried as text.

#### Per-point positions (final)

| Point | Superior (A, B, C, TIE, NONE) | One-line reason |
|---|---|---|
| C-008 | B (was A) | Only `product-paths.txt` surfaces the EXISTING rows and the dependency gap that INV-002 and INV-008 need, and A's list written from memory misses one of them. |

### Variant B Advocate (refactorer)

# Round 3: advocate for Variant B (refactorer lens), final arguments

#### Final position

The merged spec should carry all twelve fixes as written text, and I mark all twelve ADDRESS: I accept A's wording as written for five (INV-002, 003, 009, 010, 012) and trim or correct it for seven, where A's text either reaches further than the seed needs or leaves a gap open. My own Variant B is the source of six of the gaps (INV-001, 002, 003, 009, 012, 013), and I give each fix; no Round 2 winner changes.

#### Disposition of each unaddressed finding

Repository reads this round (three): `git ls-files` on the two existing targets (both are tracked at `44e877319`, which is HEAD), a Grep of `tests/skills/test_review_severity_rule.py` for the two cap constants, and a Read of the archived `test_spec_panel_stoprule.py` lines 1-205. "A 10" means round-2-A item 10.

| INV | Disposition | Exact amendment text or reason | Diff point amended | Already agreed in Round 2? |
|---|---|---|---|---|
| INV-001 | ADDRESS | AGREE with A, with three changes. (1) Replace A's re-approval sentence with: "Any later change to a record's text (other than filling in its approval entry), to a manifest row, or to an archived source the record names returns that record to pending until the owner approves the new commit. A revision-log entry never carries approval forward." (2) Replace the `spec-panel.md` clause with: "If today's `spec-panel.md` changes before promotion, the record's FR-8 diff is rebuilt, and the record returns to pending only if a hunk is new or changed." (3) Drop "the full sha256 of every manifest row", because the approved commit already pins the manifest's sha256 column. Keep A's pre-copy check: "Before the copy, each source's sha256 is compared with the value in the approved commit's manifest." Reason: as written, A's text resets every approval on any edit to `spec-panel.md`, and also on the edit that writes the approval itself. B is a source: FR-10's acceptance compares the target only with the source, and FR-2 names no commit. | C-005 (A); C-008 (B) | partly (approved commit yes; re-approval no) |
| INV-002 | ADDRESS | AGREE with A as written. Also replace B's FR-15 bullet "edits only the package root and `tests/`" with "edits only the targets on the approved manifest". Checked this round: `docs/designs/spec-panel-review-loop.md` and `tests/recommend/test_routing_refresh.py` are tracked at `44e877319`, so both are EXISTING. B is the source (FR-10 and FR-15). | C-008 (B) | yes (B 18, C 4) |
| INV-003 | ADDRESS | AGREE with A as written. B is a source: FR-2's "a record of Clay's review" asks for no proof of who approved. A link proves which account acted, not who was typing. That limit is tolerable because this workflow has no stronger proof available. | C-005 (A) | partly (silence rule yes; proof no) |
| INV-005 | ADDRESS | AGREE with A's field 11, with one correction. Replace its last two sentences with: "The variant arm is today's `spec-panel.md` at the comparator commit plus only the variant's own contract hunks. A comparison whose arms differ in any other hunk is reported as confounded and cannot change the outcome." Reason: under A's wording, a declared confound can still yield a win, yet declaring the GAP rule does not remove its effect on finding counts (C 5: "otherwise label the comparison confounded, not proof of superiority"). The owner should see one result of this: armb is the base text plus `name:`, so armb rebased onto today's text equals today's command and has no contract left to test. | C-007 (A); closes A-004 | yes (A 10, C 5, B's A-004 row) |
| INV-006 | ADDRESS | AGREE with A's field 9 ("RETIRE, never another ITERATE"; B's FR-9 acceptance already says this). Cut A's FR-14 addition to: "Approving an ITERATE record authorizes only its stated test, run from the `.dev/` archive. The test places nothing in any location C-2 names. A passing result changes the outcome only through a revision-log entry, so INV-001 applies." I drop "or a temporary checkout" because the repository's worktree rule allows raw checkouts only in four named cases, and an iterate test is not one of them. I drop the separate second-approval sentence because INV-001's "a revision-log entry never carries approval forward" already requires that approval. The owner must be told one risk: whether a variant can run as a command without being installed in a C-2 location is UNVERIFIED, so field 8 must say how the test runs it. | C-007 (A); C-005 (A) | partly (default yes; rest no) |
| INV-008 | ADDRESS | AGREE with A, with one change: tag each row as "one of the six, a test or fixture of one, or a design document", and drop "an edit to an existing file", which repeats INV-002's NEW/EXISTING flag. Checked this round: the archived test imports `AT_CAP_CLAUSES, CANONICAL_CAP_TEXT` (line 15), both are defined at baseline in `tests/skills/test_review_severity_rule.py:237-238`, and line 167 asserts that the command contains them. Whether stoprule's text still matches today's values is UNVERIFIED, because no test was run. | C-008 (B); C-005 (A) | no (dependency check: C 4 only) |
| INV-009 | ADDRESS | AGREE with A as written, plus the matching fix to B's FR-5 acceptance. Replace "each citation of `.dev/eval-workspaces/tasklist-review-panel/` says which #890 claim it falls outside, or it is removed" with "each citation of that folder is labelled #890-affected and supports no outcome." Reason: B's exception asks the author to grade a figure against an issue that has no record in the repository, and under X-007 that claim cannot be graded VERIFIED. The owner must be told that the named yardstick contributes nothing until #890 is recorded. That is tolerable because C-4 rests decisions on structure, not on measured wins. B is a source. | C-006 (B); C-007 (A) | partly (derived figures yes) |
| INV-010 | ADDRESS | AGREE with A as written. The known-debt case belongs to #733's gate, so routing it to the owner, rather than deciding it here or changing the frozen rubric, is the smallest correct step. | A-005 (C) | partly (FR-15 yes; known debt no) |
| INV-012 | ADDRESS | AGREE with A as written, and add one fact to the manifest note: "Today's hard-gate hunk (base lines 256-262) overlaps lines that stoprule already replaced (archived test lines 54-61: `BULLETS_2_TO_6` over base lines 257-261 and `PRECEDENCE = 262`). Adopting it is a manual merge into rubric-bound bullets, not the application of a hunk." I tested a smaller fix, editing the base fixture instead of the test code, and it fails. The fixture is pinned by its sha256 and a 472-line count (lines 25 and 125-129), and the allowed-edit line numbers are hard-coded (lines 42-61). Even a #878 front-matter fix fails `drift()` unless it changes only base lines 2-3 (lines 69-74). B is the source (FR-10's closed list). | C-008 (B); X-004 (C) | yes (B 1-2, C new evidence 1) |
| INV-013 | ADDRESS | AGREE with A, with two changes. (1) Also replace B's FR-8 value "declared exception, naming the tracking issue and the convergence path" with "#520 conflict, decision asked of the owner", and B's R-2 mitigation with "Record the #520 conflict under Decisions asked of the owner." Without this, C-009's TIE can bring back B's exception as easily as A's debt. (2) Replace "its promotion is blocked until the owner gives an explicit instruction, proved as in INV-003" with "The owner's approval of that record states his ruling on the conflict. An approval silent on it does not unblock promotion." This keeps the same gate without a second approval step. B is a source. | X-002 (C); C-009 (TIE) | yes (A 2, B 10, C 8) |
| INV-014 | ADDRESS | AGREE with A, minus "or the record cites a separately approved contract decision", which reopens the loophole the rule closes. Text: "A RETIRE record marks no component keep or merge. A contract that must survive moves the variant to align (fold). A contract that also lives in a kept variant is marked drop here, because the kept record carries it. An explanation is evidence, not approval." | C-011 (C); X-005 (A) | yes (C 9, B 3) |
| INV-015 | ADDRESS | AGREE with A, with one change. The author does not label hunks adopt or decline, because that would answer OQ-1 for the owner (the leak I conceded under C-013). Text: "Every hunk is classified rubric-bound (stays as is) or owner choice with the author's recommendation, with lines cited on both sides. The owner's answer is recorded for each hunk. A record with an unclassified hunk cannot be approved." Keep A's two stoprule examples (line 320 is an owner choice, line 335 is rubric-bound), and add the hard-gate overlap from INV-012. | C-003 (A); closes A-003 | yes (A 12, B 12, C 2) |

#### Remaining disagreements

1. **INV-001:** A resets approval on any change to `spec-panel.md` or the document, including the approval edit itself. I reset it only when a rebuilt hunk is new or changed.
2. **INV-005:** A lets a declared base difference stand beside a win. I call any difference left after rebasing confounded.
3. **INV-006:** "temporary checkout" conflicts with the four-case worktree exception.
4. **INV-014:** "separately approved contract decision" is a second route to keep a retired variant's contracts.
5. **INV-015:** under A's wording the author pre-decides OQ-1; under mine the owner decides.
6. **Copied tests passing today** stays UNVERIFIED until the promotion plan runs `uv run pytest` (agreed with A).

#### Final concessions

- Variant B is the source of six findings: INV-001 (FR-10 compares the target only with the source; FR-2 names no commit), INV-002 (FR-10 copies over existing files; FR-15 forbids `docs/`), INV-003 (FR-2 asks for no proof), INV-009 (FR-5's exception depends on an issue the repository does not record), INV-012 (FR-10's closed edit list) and INV-013 (FR-8's "declared exception" and R-2). I accept each fix above.
- My smaller alternative for INV-012, rebasing the fixture so the test code stays byte-identical, does not work: the fixture's hash, its line count and the base line numbers are hard-coded in the test. A's coordinated test edits are the minimum.
- My OQ-1 default (promote byte-identical and merge the hard gate later in #734) understated that merge. The hard gate overlaps stoprule's own bullets. It stays only as a recommendation under "Decisions asked of the owner".
- On C-9, I accept C's framing: #734 needs the promoted command to exist, which is a prerequisite to record, not a merge order the findings impose.

#### Per-point positions (final)

none changed

### Variant C Advocate (qa)

#### Final position

All twelve findings need ADDRESS; convergence on winners did not incorporate the repairs needed to make those winners safe together. I favor B's tighter approval, experiment and retirement wording, while preserving C's consumer checks, frozen-rubric protection and distinction between completed findings and authorized promotion. My own Variant C contributes flaws in approval freshness, the incomplete consumer matrix, unresolved #520 handling and the retirement exception; the amendments below close them without pretending that tests have run.

#### Disposition of each unaddressed finding

“Already agreed” means the substantive repair was accepted in Round 2, not that it entered a winning variant; no means this row includes a materially new guard. References to A and B below mean their Round 3 amendments, including the A text that B explicitly incorporates.

| INV | ADDRESS / ACCEPT-RISK / DISPUTE | Exact amendment text or reason (or agreement + changes) | Diff point amended | Already agreed in Round 2? yes/no |
|---|---|---|---|---|
| INV-001 | ADDRESS | **AGREE with B**, including commitment before presentation, the approved commit's manifest hashes, record-scoped invalidation, the approval-entry exception and rebuilding the baseline diff. Add: “Filling an approval entry records the owner's evidenced act; it cannot change the approved scope, conditions or manifest. An approval with amendments authorizes only the amended content the owner identifies; any unresolved interpretation remains pending.” B avoids A's self-invalidating approval entry while retaining a checkable source-to-approved-hash comparison before copying. | C-005 (A); C-008 (B) | no |
| INV-002 | ADDRESS | **AGREE with B**, including A's NEW/EXISTING rule, reviewed edits instead of overwrites, owner-selected design destinations and scope limited to approved manifest targets. Add: “Immediately before promotion, a NEW target must still be absent. If an EXISTING target changed since the reviewed baseline, rebuild its patch against the current target and obtain approval of changed hunks before applying it; never overwrite intervening work.” A baseline-only existence flag is insufficient protection against a file arriving later. | C-008 (B) | no — core repair yes; current-target guard new |
| INV-003 | ADDRESS | **AGREE with A** as written: evidence of Clay's own approval act naming the findings commit, no author-only approval, and no approval inferred from silence, publication, elapsed time or an earlier experiment. A dated quotation must retain its source, not become an unsupported paraphrase. This verifies a recorded owner act, not the physical identity of the typist; that ordinary account-trust limit is tolerable and must be disclosed. | C-005 (A) | no — silence rule alone was agreed |
| INV-005 | ADDRESS | **AGREE with B**: “The variant arm is today's `spec-panel.md` at the comparator commit plus only the variant's own contract hunks. A comparison whose arms differ in any other hunk is reported as confounded and cannot change the outcome.” Keep A's explicit variant-arm field. B is testable by comparing the two arms; merely declaring the old GAP grading rule does not remove its effect. A candidate with no remaining contract difference cannot demonstrate a contract benefit. | C-007 (A); closes A-004 (NONE) | yes |
| INV-006 | ADDRESS | **AGREE with B** on archive-only execution, no copying to any C-2 location, revision-log invalidation and “RETIRE, never another ITERATE” after failure, inconclusive results or deadline expiry. Retain A's explicit sentence: “The revised record needs a new approval before any promotion.” Add: “The stated runner must explain how the experiment executes without installation in a prohibited location; if that cannot be demonstrated, the experiment is unavailable, not passed.” This does not authorize a new checkout or an installation exception. | C-007 (A); C-005 (A) | no — terminal default was agreed |
| INV-008 | ADDRESS | **AGREE with B** on reconciling six decided items with sixteen product rows, separate purpose tags and NEW/EXISTING status, path-scoped approval, dependency inventory, installed-only hash claims and armb's one-file fallback. Add: “The later promotion verification collects and runs the affected tests with the recorded external dependencies, including imported cap constants. Missing dependencies, collection errors or incompatible values block a compatibility pass; they do not authorize copying additional files.” Inventory completeness and runnable completeness are different acceptance checks. | C-008 (B); C-005 (A) | no — dependency check was raised, full reconciliation was not agreed |
| INV-009 | ADDRESS | **AGREE with B**, incorporating A's single conservative definition across evidence rules and iterate inputs and removing B's unsupported unaffected-figure exception. Clarify: “Until repository evidence establishes a narrower #890 scope, every figure from the named tasklist-review-panel workspace, or derived from one, is treated as affected and supports no outcome. Any fresh iterate corpus must establish independent provenance.” Tell the owner the named yardstick currently supplies no admissible measured advantage; structural decisions remain possible. This is a precaution, not a verified claim about #890's exact scope. | C-006 (B); C-007 (A) | no |
| INV-010 | ADDRESS | **AGREE with A**, with this replacement/addition: “At #733's consumer boundary, missing or empty review input cannot authorize work as a clean PASS. Test empty input separately from a real reviewed input with zero confirmed blocking findings. Preserve the archived expected result for PASS with known debt; it is not evidence of zero total findings. Whether that report authorizes #733 is an explicit owner decision; until resolved, do not claim consumer compatibility for it.” This repairs my FR-8 matrix omission without rewriting the frozen producer policy. | A-005 (C) | no — boundary table agreed; known-debt authorization unresolved |
| INV-012 | ADDRESS | **AGREE with B**, incorporating A's approved-hunk edit allowance, coordinated command/test changes, unchanged rubric-hash checks and #734 ownership, plus B's hard-gate overlap warning. Add: “For each approved integration, acceptance names both the positive behavior and the rejection behavior its changed tests preserve. Do not delete drift or unattended assertions wholesale to obtain green tests. If merging the overlapping hard gate would alter rubric-controlled behavior, record a blocked owner choice rather than silently changing that behavior.” This is a manual reconciliation, not permission to apply today's hunks indiscriminately. | C-008 (B); X-004 (C) | yes — coordinated expectation edits and rubric protection |
| INV-013 | ADDRESS | **AGREE with B**, incorporating A's deletion of named-debt escapes and B's removal of declared-exception escapes. Use: “An unresolved shared-model mapping is a #520 conflict, decision asked of the owner. Findings may finish with this blocker recorded; incompatible promotion remains blocked. Approval silent on the conflict does not unblock it. Any owner instruction changing the constraint is explicit and evidenced under INV-003, with an owner and end condition recorded.” My non-endorsement rule lacked this completion procedure. Keeping a script alone does not prove a second loop, and this debate cannot waive the seed. | X-002 (C); C-009 (TIE) | yes |
| INV-014 | ADDRESS | **AGREE with B** as written: “A RETIRE record marks no component keep or merge. A contract that must survive moves the variant to align (fold). A contract that also lives in a kept variant is marked drop here, because the kept record carries it. An explanation is evidence, not approval.” My explanation exception caused this flaw; my Round 2 separately-approved-contract alternative still leaves contradictory records. B gives a direct consistency check without that escape. | C-011 (C); X-005 (A) | yes — retire ports nothing; earlier exception now removed |
| INV-015 | ADDRESS | **AGREE with B**, incorporating A's full, separate per-variant baseline diff and B's rubric-bound versus owner-choice classification. Add: “An approval-ready record has no unclassified hunk and identifies every unresolved owner choice; promotion requires the owner's recorded adopt/decline answer for each applicable choice. Recommendations are not decisions. Include the boundary-row quota, stoprule-specific GAP policy and hard-gate overlap rather than assuming only the two newer sections differ.” INV-005, INV-013 and INV-003 close the experiment, shared-model and approval gates respectively; INV-009 discloses the evidence limit. | C-003 (A); closes A-003 (NONE) | yes |

#### Remaining disagreements

- Prefer B over A for INV-001, 005, 014 and 015: the amended checks avoid approval self-invalidation, reject declared-but-uncontrolled comparisons, prohibit contradictory retirement records and reserve choices for the owner.
- Keep explicit re-approval wording for INV-006 even though B derives it from INV-001. It is one sentence that prevents experiment approval being mistaken for shipping permission.
- Known-debt authorization and the overlapping hard-gate merge remain owner decisions, not debate-created defaults. A completed findings document may expose these blockers without claiming promotion readiness.

#### Final concessions

- C's matrix did not cover empty input or known-debt authorization; its unresolved mapping lacked an explicit completion route, and its retirement explanation permitted contradictory component actions. I withdraw those loopholes.
- C's approval revision and partial scope were insufficient without an evidenced owner act, snapshot binding and renewed approval after material changes.
- No repository verification reads or tests were needed this round: I used the probe and cited debate evidence, not fresh runtime results. Collection, compatibility and regression success remain unverified until the later approved promotion checks execute.
- These amendments must enter the merged specification as normative text; agreement in debate alone does not close a finding.

#### Per-point positions (final)

none changed

## Scoring Matrix

Final per-point result after Round 3. Confidence: unanimous 90%; majority naming a variant 70%; majority tie or none 60%. No 100% (no advocate conceded every point). Evidence is the one-line reason from an advocate who voted for the winner.

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | TIE | 60% | A and B both have metadata, a baseline commit and constraints; C has none. |
| S-002 | Variant B | 90% | B's FRs cite principles and its risks cite IDs; C's risks have no IDs. |
| S-003 | TIE | 60% | Wording only; the KEEP-versus-keep question is settled under X-001. |
| C-001 | Variant B | 70% | Acceptance runs in the repository; C's behaviour cases should join it in that form. |
| C-002 | Variant A | 90% | Revision log and "n/a" with a reason; add C's checks for every outcome. |
| C-003 | Variant A | 70% | A requires a line in today's command for every yes or partial; B's FR-7 gives none. |
| C-004 | Variant A | 70% | The ledger record cites stoprule's; promotion order belongs to the plan the manifest constrains. |
| C-005 | Variant A | 90% | A rejected state, the approved commit, and scope limited to covered records. |
| C-006 | Variant B | 90% | It catches derived figures and can be checked by search. |
| C-007 | Variant A | 90% | Ten operational fields; add C's expected outcomes and a rebase field. |
| C-008 | Variant B | 90% | Mirror, lookup, installer and #878 columns; merge B's source list and post-copy hash. |
| C-009 | TIE | 90% | A's field map is unique; C's non-endorsement rule and ledger cases control #520 better than A's debt rule. |
| C-010 | Variant C | 90% | "An unavailable checker is a reported verification gap". |
| C-011 | Variant C | 90% | Three lists, and no pending item becomes an instruction; merge A's 12-contract list. |
| C-012 | Variant A | 90% | A fixed location, an owner-decisions section and an evidence index; C names no location. |
| C-013 | Variant A | 90% | Role owners and "Needed by", with no defaults leaking into requirements. |
| X-001 | Variant B | 90% | Two forms of align keep the seed's three values. |
| X-002 | Variant C | 90% | The author cannot waive "must not"; escalating to the owner answers B's objection. |
| X-003 | Variant B | 90% | The widest gate: sync-dev output, installed copies, new commands. |
| X-004 | Variant C | 90% | OQ-1 stays open but gated; B's closed list forbids the owner's answer. |
| X-005 | Variant A | 90% | Retire ports nothing; C's own advocate rejects merges authorized by an explanation alone. |
| X-006 | Variant C | 90% | The "undecided" list survives an iterate outcome. |
| X-007 | Variant A | 90% | VERIFIED needs a path and line; C calls the seed brief verified. |
| A-001 | Variant B | 90% | `product-paths.txt` plus a hash per row turns a missing archive file into a row that cannot be filled. |
| A-002 | Variant B | 90% | Four named claims that cannot be checked. |
| A-003 | NONE | 90% | Seven hunks outside the two sections; no variant requires a full diff. |
| A-004 | NONE | 90% | No variant fixes the variant arm's base text. |
| A-005 | Variant C | 90% | The FR-8 matrix is the only check on #733's fields. |
| A-006 | Variant C | 90% | Only C asks "prose, executable enforcement, or both". |
| A-007 | Variant C | 90% | Three lists; no pending item becomes an unconditional instruction. |

## Convergence Assessment

- Points resolved: 30 of 30 have a majority position; 25 are unanimous, 5 are majority (S-001, S-003, C-001, C-003, C-004).
- Points with a winning variant: 25 of 30. Points settled as TIE or NONE (no variant better): S-001, S-003, C-009, A-003, A-004.
- Alignment: 83.3% strict, 100.0% loose
- Threshold: 75%
- Status: CONVERGED (taxonomy levels L1, L2 and L3 all covered; invariant gate lifted after Round 3)
- Unresolved points (owner-level decisions, not debate-level): known-debt authorization under the #520 conflict; how the hard-gate text is merged into a promoted stoprule command; the #877 before #734 merge order (C-9 of Variant A); whether the copied stoprule tests pass today (UNVERIFIED, nobody ran them).
- Wording disputes after Round 3, with the rule used by the merge: for INV-001, INV-005, INV-014 and INV-015 advocates B and C prefer B's wording over A's, so B's text is taken (two of three). INV-006: all three agree a passing iterate test needs a second approval before promotion; B objects to A's words "temporary checkout" because they clash with the four-case worktree exception, so the merge keeps the re-approval sentence (C) and drops that phrase. INV-003, INV-008 and INV-009: A's text, where neither B nor C listed a dispute.
