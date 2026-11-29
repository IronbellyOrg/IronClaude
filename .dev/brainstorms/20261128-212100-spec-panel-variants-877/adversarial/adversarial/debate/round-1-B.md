# Round 1: Variant B advocate (refactorer lens)

## Position summary

Variant B is the spec least likely to leave the repository half-promoted or hard to revert: it gives a rule for choosing between outcomes (P-1 to P-6), puts a number on the debt each outcome adds (FR-12), and makes every gate checkable by a command or a hash (FR-1, FR-10, FR-15). It has two internal contradictions (X-004, X-005) and a port list that cannot hold an iterate outcome (X-006). Each has a small fix, and on the iterate test (C-007) and the approval states (C-005) Variant A is better.

## Steelman

### Variant A

A is built for the record's whole life, not just the first draft. Its section 8 rules ("One place per fact", "Append-only after approval", "The manifest is the hand-off", "Guards travel with promoted files") mean a later revisit appends to a record instead of rewriting it, and the rubric gets a sha256-pinning test that outlives its author. Its iterate test (FR-11) is the most complete of the three: the corpus excludes "the variant's own fixtures", parity covers "model tier", the metric "counts real findings lost as well as false findings removed", and "unparseable output counts as a failed run". Its approval record has a "rejected" state and names "the commit approved". FR-6's field map from the ledger schema to `review-ledger/1` is the evidence the ledger decision actually needs. A's three evidence grades, with UNDECIDABLE-BY-EVIDENCE, match the research's own Q-38 verdict.

### Variant C

C treats a false clean verdict as the top risk ("the highest-priority risk is a false clean verdict that permits unattended work on the wrong plan"), and it is right. Its FR-8 matrix (a valid report, plus rejection cases for a changed plan, an inconsistent count, a missing sentinel, a failed check and a non-PASS verdict) is the only requirement that tests what #733 actually reads. Its three-list handoff (port, excluded, undecided; FR-16) and its component-level keep/merge/drop handle mixed outcomes that A and B cannot. "An unavailable checker is a reported verification gap, not a recorded pass" (FR-18) and "A test plan is not a test result" stop reports from being inflated. Its template line "whether the match is prose, executable enforcement, or both" is the best single guard against folding a script's contract into weaker prose.

## Strengths claimed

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

## Weaknesses identified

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

## Concessions

- **Variant A's iterate test** (C-007) should replace B's FR-9 items 3, 4 and 6. B's item 9 (an iterate never ends in another iterate) should stay.
- **Variant A's approval states and approved commit** (C-005), its ledger field map (C-009), its three evidence grades (X-007) and its append-only revision log should all be adopted.
- **Variant C's** consumer compatibility matrix and adversarial case table (U-012, U-013), its three-list handoff (X-006), its component-level dispositions (X-005), its handling of both #878 merge orders with "an unavailable checker is a gap" (C-010), and its practice of gating OQ-1 instead of answering it in advance (X-004) are each better than B's version.

## Shared assumptions

| Point | Answer | Reason |
|---|---|---|
| A-001 | QUALIFY | Plausible for the four builds, but nobody checks it. Before approval, the findings should confirm that every `product-paths.txt` entry exists in the archive with its hash, instead of finding a gap when the files are copied. |
| A-002 | ACCEPT | All three state it. Treating the archives as authoritative and disclosing what cannot be checked is the only workable basis (B's OQ-5, A's FR-2, C's FR-7). |
| A-003 | REJECT | False as stated. Comparing section start lines in the armb base text and today's `spec-panel.md` shows Usage one line longer, Behavioral Flow one line longer and Review Heuristics two lines shorter, besides the 4-line hard gate and the 12-line unattended section. The comparison needs a full diff. |
| A-004 | QUALIFY | Holds only if the variant is rebased onto the comparator commit before the test. Otherwise the result mixes the contract's effect with the missing 16 lines. |
| A-005 | QUALIFY | Copying the script and rubric byte-identical keeps the algorithm fixed. The five fields #733 reads must still be re-checked with C's FR-8 matrix after any edit to the command text, including #734's. |
| A-006 | REJECT | False for parsing, verdict and sealing contracts (c3, the computed verdict, the sealed ledger), where prose enforces less than a script. It is acceptable for contracts that only document behaviour. Each fold must say whether it is prose or executable. |
| A-007 | ACCEPT | #549's contract list is still open. A's "known to port ... the sealed ledger" settles OQ-2 before the ledger decision is made. |

## Per-point positions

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
