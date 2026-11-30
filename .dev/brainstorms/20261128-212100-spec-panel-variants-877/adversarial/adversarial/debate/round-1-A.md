# Round 1: advocate for Variant A (architect lens: maintainability and extension scaffolding)

## Position summary

Variant A is the strongest base for a document the owner will approve, amend and revisit. It is the only variant with explicit maintenance rules (section 8), a single source for dispositions, an append-only revision log and a per-file manifest that a later plan consumes unchanged. It has three real defects the merge must fix: KEEP sits outside the seed's three outcomes (X-001), C-5 lets a second loop through as "named debt" (X-002), and FR-12 commits #549 to the sealed ledger before the ledger is decided (A-007).

## Steelman

### Variant B

Strongest case: B is the most enforceable spec. Its principles make every outcome carry a stated rule ("Each decision names the principle it relied on"), so the owner can reject a reason, not only a verdict. Its acceptance runs in the repository: `make verify-sync`, `uv run pytest`, sha256 equality "After the copy", a package-root path search (FR-10, FR-15). It takes the file list "from the build's `product-paths.txt`, not written from memory"; I checked, and `builds/stoprule/product-paths.txt` exists. Its debt register puts a number on keeping scripts (7,589 lines). "Keep-and-commit and fold are the two forms of the issue's 'align'" honours the seed's three values better than A does. One variant per change set, revertible alone (P-5), is sound engineering.

Critique: B pre-decides owner questions. FR-10 allows "Only three kinds" of post-copy edit, which forbids merging the hard gate during promotion while OQ-1 is still open, and B's own R-5 calls the result "a regression" (X-004). FR-14 ("applying every retire decision changes no file") contradicts its OQ-3 default ("Retire all three. Fold c3 and c4") (X-005). FR-11's two lists, each contract "in exactly one", have no place for an iterate contract (X-006). C-9's "#877 merges before #734" is a sequencing decision the seed did not make. B has no revision rule, so a revisit rewrites a record in place.

### Variant C

Strongest case: C has the best verification design. It alone gives #733's gate a compatibility matrix with rejection cases ("a changed plan, inconsistent count, missing sentinel, failed check, and non-PASS verdict", FR-8), a boundary-case table ("Empty input shall be distinguished from a verified absence of findings", FR-15) and a check for every outcome, not only iterate (template field 6). Its approval rules are the most precise: "Partial approval authorizes only its stated scope", and no "publication, silence, or an earlier experiment" counts. Its iterate test demands "independent expected outcomes" and an inconclusive rule. Its #520 line, "shall not endorse a second independent review loop", is closest to the seed, and its three-list handoff with "undecided contracts" is the only partition that survives an iterate outcome.

Critique: C is hard to check and hard to maintain. It does not pin the baseline ("the distributable baseline identified in the supplied analysis"), so FR-4 compares against nothing fixed. Acceptance is reviewer judgment ("A completeness check finds", "A reviewer can determine"). Risks and open questions carry no IDs, so nothing can cite or close them. Its gate covers "distributable source", which literally leaves `tests/` open (X-003). It calls the seed brief "the verified starting record" (X-007). Its iterate test has no runner, deadline or default outcome, so an iterate can stay open forever. Its strict #520 sentence is softened by its own acceptance: "a shared-model destination or an owned unresolved mapping" is the same escape as A's named debt.

## Strengths claimed

1. **Maintenance rules no other variant has** (section 8, U-001): "Append-only after approval", "One place per fact", "The template is the extension point", and "Guards travel with promoted files" (rubric sha256 test, #878 check and installer name check become tests). These keep the findings usable after the first approval.
2. **A template built for revisits** (section 6): field 12 says "a later revisit appends and never rewrites earlier fields"; field 5 points to the cross-variant table instead of repeating it; "A field that does not apply says 'n/a' and why."
3. **The manifest is the hand-off** (FR-13): per file, full sha256, target, tests, plugin-mirror target, lookups to rewrite, installer check and #878 check; "the manifest is that plan's input, not work done now"; "A file the manifest lacks means amending and re-approving." This keeps the approval gate and the written-plan rule together.
4. **The most complete iterate test** (FR-11, U-004): ten fields, a metric that "counts real findings lost as well as false findings removed", parity on "reviewer count, round cap and model tier", a corpus excluding "the variant's own fixtures", a fail-closed rule, a default outcome, a runner and deadline, and "threshold and corpus dated before the first run".
5. **A ledger field map** (FR-6, U-003): each variant field mapped to `review-ledger/1` or "no counterpart", and "A KEEP outcome must state why the shared model cannot carry its contracts." It is the only concrete tool for the seed's #520 ledger question.
6. **Strict evidence grades** (FR-10, U-002): VERIFIED needs "path and line"; UNDECIDABLE-BY-EVIDENCE matches research row Q-38; any superiority claim must cite `FINAL-REPORT.md:42` and Q-38 and say why it still holds.
7. **Seed open questions stay open**: OQ-1 remains an owner call, "Needed by: Stoprule manifest approval"; the author's recommendations go into the findings document ("Decisions asked of the owner", section 7 item 2), not into binding requirements.
8. **Enumerated contract coverage** (FR-9): at least 12 named contracts, "no pair missing or doubled", so a disposition cannot be skipped silently.

## Weaknesses identified

1. **Fourth outcome (X-001).** KEEP is outside the seed's "align, retire, or iterate"; a record written to A's FR-3 fails C's completeness check.
2. **#520 escape (X-002).** C-5 opens with the seed's ban, then allows "records the gap as named debt with an owner"; section 8 repeats the escape. The two sentences cannot both bind a kept stoprule with its own report.
3. **Premature port list (A-007, X-006).** FR-12's "known to port: the stoprule cap and the sealed ledger" fixes the ledger contract while OQ-2 is open, and "port" or "do not port" has no "undecided" value.
4. **No consumer or boundary tests.** FR-5 lists #733's five gate fields but never requires a check that they still come out (C's U-012, U-013).
5. **File list written from memory.** FR-5 names the files; B's `product-paths.txt` is safer. I verified the stoprule tests, fixtures and designs sit under `builds/stoprule/repo-files/`, not `source/`, which A does not say.
6. **Narrow #890 definition (C-006).** Two named folders miss figures "derived from one" elsewhere, which B covers.
7. **No promotion unit or debt numbers.** No one-variant change set or revert step (B's U-009) and no numeric debt register (U-007).
8. **Thinner approval semantics and copy ban.** No "silence is never approval" (C); C-2 omits the sync-dev output, installed copies and new `spec-panel-*` commands (B's C-2).

## Concessions

- B's mapping of keep-and-commit and fold onto "align" should replace A's four-value set; A's ALIGN becomes "fold".
- C's #520 wording, three-list handoff, consumer matrix, boundary cases and approval semantics should be merged in.
- B's `product-paths.txt` source, post-copy hash check, one-variant change sets, debt numbers and wider copy ban beat A's.
- C's "independent expected outcomes" and inconclusive rule should join A's FR-11.
- A's #890 definition should add B's "or any number derived from one".

## Shared assumptions

| Point | Position | Reason |
|---|---|---|
| A-001 | QUALIFY | Holds for stoprule (`source/` has command, skill, script, rubric, canaries, grader; `repo-files/` has tests, src, docs; `product-paths.txt` exists); unchecked for the other three, so each manifest row must prove its archive file exists or be graded UNVERIFIED. |
| A-002 | ACCEPT | All three state it; A's per-record line plus B's four-item disclosure list covers it. |
| A-003 | REJECT | Diffing the armb archive (base text plus `name:`) against today's `spec-panel.md` shows hunks at lines 6, 22, 36-38, 311, 326-328 and 399-400 besides the review-loop and unattended blocks; the comparison must be a full diff. |
| A-004 | QUALIFY | The test must also fix the variant arm's base text (rebased onto the comparator commit, or the missing sections declared a confound); add it to A's FR-11 parity field. |
| A-005 | QUALIFY | Plausible but untested; promotion must rerun stoprule's tests, canaries and C's five-field matrix after any hard-gate or #734 edit. |
| A-006 | QUALIFY | True for descriptive contracts, false for verdict-type ones (computed verdict, sealing, fail-closed parsing), which need executable enforcement; record "prose, executable or both" as C does. |
| A-007 | ACCEPT | The precondition holds; A's FR-12 "known to port" sentence breaks it and must become "placed explicitly" (B) with an undecided list (C). |

## Per-point positions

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
