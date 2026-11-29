# Refactoring Plan: Merge into Base (Variant A)

## Overview

- Base: Variant A, selected in `base-selection.md` (combined score 0.939 against Variant B 0.9375 and Variant C 0.821; tiebreaker ended at Level 3, input order; the other reading of Level 1 also picks Variant A).
- Incorporating strengths from: Variant B (8 debate points) and Variant C (8 debate points), plus the 12 Round 3 invariant amendments and the 4 owner-level items left open by the debate.
- Planned changes: 29. Changes 1 to 8 take the debate points Variant B won; Changes 9 to 16 take the points Variant C won; Changes 17 to 28 apply invariant amendments INV-001, 002, 003, 005, 006, 008, 009, 010, 012, 013, 014 and 015; Change 29 adds the owner's open questions.
- Risk level: Medium overall. Most changes add or replace whole sentences inside one requirement. The riskier ones are the global outcome rename (Change 1), the section renumbering (Change 8), and the four requirements that several changes extend (FR-5, FR-8, FR-13, FR-14). Each of those gets fixed slots so no two changes edit the same sentence.

### Rules for the merge executor

1. Apply the changes in numbered order. Change 1 runs first because every later inserted text already uses the renamed outcome values (keep-and-commit, fold, retire, iterate).
2. Locations are given as "A §N (Heading)", where N is Variant A's original section number, plus a requirement ID or a `variant-A.md` line number. Change 8 inserts a new section 4 and moves old sections 4 to 10 down one number, so locate targets by heading text, not by number.
3. Never renumber an existing FR, C, R or OQ ID. New IDs: P-1 to P-6 (Change 8), FR-16 and FR-17 (Change 3), OQ-9 to OQ-12 (Change 29).
4. Text in a blockquote is inserted exactly as shown, without the `>` marker. For an invariant amendment, the quoted text is `base-selection.md`'s wording; the only differences are the Change 1 rename and the pointer retargets that the change names.
5. "Replace" quotes the base text being replaced. If the quoted base text is not found exactly, stop and report it; do not improvise a substitute.
6. Add provenance comments per `artifact-templates.md` Section 6, naming the source variant (Variant A, B or C only) and the change number.

## Planned Changes

### Change 1: The seed's three outcomes, with keep-and-commit and fold as the two forms of align (from Variant B)

- **Debate point**: X-001.
- **Source**: Variant B §3 Definitions, rows "Outcome", "Keep-and-commit", "Fold", "Retire", "Iterate" (`variant-B.md:32-36`).
- **Target**: Base A §3 (Definitions), the "Outcome" bullet and its four sub-bullets (`variant-A.md:34-38`) (replace); then a token rename across the base (restructure).
- **Rationale**: X-001 went to Variant B at 90%, unanimous (Scoring Matrix: "Two forms of align keep the seed's three values"). The seed's success criterion asks for "align, retire, or iterate"; Variant A's KEEP sat outside that set, and a record written to A's FR-3 fails a three-value completeness check (diff-analysis X-001). It also settles S-003 (TIE, wording only).
- **Integration point**:
  (a) Replace `variant-A.md:34-38` (from "- **Outcome**: one value from a closed set:" through the ITERATE sub-bullet) with:

  > - **Outcome**: one value from the seed's closed set of three: align, retire or iterate. Keep-and-commit and fold are the two forms of the issue's "align", so each record names exactly one of keep-and-commit, fold, retire or iterate:
  >   - **keep-and-commit** (align): commit the variant as its own primitives (command plus its skill, script, agent and tests).
  >   - **fold** (align): the variant is not promoted as a command; named contracts fold into today's spec-panel or the shared review stack.
  >   - **retire**: port nothing; the `.dev/` archive is the record.
  >   - **iterate**: stays out of `src/` until a stated test shows it beats today's spec-panel; the record names the outcome that applies if the test fails or is not run by its deadline.
  > - **Kept, folded, aligned**: describe a variant or record whose outcome is keep-and-commit, fold, or either of those two, respectively.

  The fold line rewords A's "retire the variant as a command and fold ..." so that "retire" is used only as the outcome name.

  (b) Rename these tokens where no later change rewrites the sentence:
  - FR-5 (`variant-A.md:60`): `The outcome is KEEP ("keep and commit").` becomes `The outcome is keep-and-commit.`
  - FR-6 (`:63`): `A KEEP outcome must state` becomes `A keep-and-commit outcome must state`; acceptance (`:64`): `a KEEP carries its reason` becomes `a keep-and-commit outcome carries its reason`.
  - FR-7 (`:66`): `KEEP or ITERATE must say how it runs` becomes `keep-and-commit or iterate must say how it runs`; `KEEP must say what it adds` becomes `keep-and-commit must say what it adds`.
  - FR-11 heading and lead (`:78`): `Stated test for ITERATE.** Every ITERATE record` becomes `Stated test for iterate.** Every iterate record`.
  - C-3 (`:108`): `recorded as KEEP` becomes `recorded as keep-and-commit`.
  - Template field 9 (`:128`): `for ITERATE` becomes `for iterate`; field 10 (`:129`): `for KEEP or ALIGN` becomes `for keep-and-commit or fold`.
  - A §8 "Append-only after approval" (`:154`): `A failed or expired ITERATE test` becomes `A failed or expired iterate test`.
  - R-8 (`:171`): `FR-7 condition on KEEP or ITERATE.` becomes `FR-7 condition on keep-and-commit or iterate.`
  - R-10 risk cell (`:173`): `ITERATE tests never run.` becomes `Iterate tests never run.`
  - OQ-3 (`:181`): `is RETIRE enough` becomes `is retire enough`; `justify ALIGN into the core?` becomes `justify fold into the core?`
  - OQ-4 (`:182`): `Any ITERATE approval` becomes `Any iterate approval`.

  (c) Left to other changes, whose texts already carry the new values: FR-11 fields 9 and 10 (Change 21), FR-12 (Changes 10, 13, 16), FR-13 (Change 5), the "Debt is named" bullet (deleted by Change 26), the Promotion definition (Change 18). The words "kept" and "kept or aligned" in C-5, the guards bullet and the amendment texts stay as written; the new "Kept, folded, aligned" definition gives them one meaning.
  (d) After all changes, the merged spec has no upper-case KEEP, ALIGN, RETIRE or ITERATE used as an outcome value.
- **Risk**: Medium. Thirteen places change; a missed token would leave two names for one outcome. Check (d) catches that.

### Change 2: The pre-approval copy ban covers every copy location (from Variant B)

- **Debate point**: X-003.
- **Source**: Variant B §6 C-2 (`variant-B.md:146`) and FR-1 acceptance (`variant-B.md:57`).
- **Target**: Base A §5 (Constraints), C-2 (`variant-A.md:107`) (replace).
- **Rationale**: X-003 went to Variant B at 90% ("The widest gate: sync-dev output, installed copies, new commands"). The invariant probe records it as the guard that closes Variant C's "distributable source" loophole (INV-004, ADDRESSED).
- **Integration point**: Replace the whole C-2 bullet with:

  > - **C-2. No copy or command change before approval.** Nothing is copied and no command is changed until FR-14 shows approval. This covers `src/`, `tests/`, `docs/` and `plugins/`; today's `spec-panel.md` and its plugin mirror; the installed copies; any new `spec-panel-*` command; the sync-dev output folder; and the installed command folder. Writing the findings document under `.dev/` is allowed.

- **Risk**: Low. One bullet, stricter than before, matching the seed's "copy no variant into the repository and change no command before he approves".

### Change 3: Acceptance checks that run in the repository: promotion change sets (FR-16) and behaviour cases (FR-17) (from Variant B, with Variant C's cases)

- **Debate point**: C-001.
- **Source**: Variant B FR-1 acceptance (`variant-B.md:57`) and FR-15 (`variant-B.md:135-141`); Variant C FR-15 (`variant-C.md:81-83`) and "Test surface and regression priorities" (`variant-C.md:129-137`), rewritten as checks of Variant B's kind.
- **Target**: Base FR-13 acceptance (one clause, placed by Change 5); new FR-16 and FR-17 inserted after FR-15 at the end of A §4 (Functional requirements) (insert).
- **Rationale**: C-001 went to Variant B at 70%, majority ("Acceptance runs in the repository; C's behaviour cases should join it in that form"). `base-selection.md` item 2.
- **Integration point**:
  (a) FR-13 acceptance clause (Change 5 writes the full acceptance line and includes this sentence in place of A's `git status` clause):

  > The commit that adds the findings document changes nothing under `src/`, `tests/`, `docs/` or `plugins/`, and nothing in the sync-dev output folder or the installed command folder.

  (b) Insert after FR-15:

  > **FR-16. Promotion change sets.** The written implementation plan of FR-13 promotes each approved record as its own change set, one variant per change set (P-5). Each change set:
  > - edits only the targets on the approved manifest;
  > - runs `make sync-dev`, then `make verify-sync` (C-8);
  > - adds the variant's tests, including the FR-5 consumer cases and the FR-17 cases;
  > - runs the #878 front-matter check under C-6.
  >
  > *Acceptance*: `make verify-sync` passes, the variant's tests pass under `uv run pytest`, and nothing in the sync-dev output folder is staged. Reverting the change set restores every file it touched byte-identical to its state before the change set.

  Edits to Variant B's FR-15, and why: B's "Promotions run in the FR-3 order" is left out, because C-004 went to Variant A ("promotion order belongs to the plan the manifest constrains"); the first bullet already carries INV-002's consequential wording (Change 18); B's "if #878 has merged" becomes "under C-6", because Change 9 makes an unavailable checker a reported gap, not a pass; B's "leaves the baseline byte-identical" is reworded because Variant A uses "baseline" only for the commit `44e877319`.

  (c) Insert after FR-16:

  > **FR-17. Proposed behaviour cases.** Each keep-and-commit or fold record lists the behaviour cases its promotion must add as tests, in a case table with four columns: input condition, expected observable result, failure signal, and affected contract. Where they apply, the cases cover missing, malformed, stale, duplicated, contradictory and out-of-order evidence. Empty input shall be distinguished from a verified absence of findings. For the variants below, a keep-and-commit or fold record includes at least these rows:
  > - changed-surface review (diffgate): no change, an empty diff, omitted context, an edit spanning a section boundary, and an incorrect fix mapping;
  > - fix auditing (ponytail): an invalid zero result, a missing outside dependency, and a fix whose stated necessity disagrees with its observed effect;
  > - finding accounting (ledger): duplicate identity, changed severity, a finding repeated across rounds, an unresolved blocking finding hidden by aggregation, and a sealed record changed after acceptance; equal counts with different underlying findings do not show compatibility;
  > - a fold into today's spec-panel: its hard-gate and unattended behaviour survive, not only their headings. For a keep-and-commit command, these cases follow the owner's OQ-1 answer.
  >
  > Stoprule's consumer cases are in FR-5. The cases are requirements for the promotion plan: none is written as a test or run before approval (C-2), and the findings document marks each one proposed, never passed.
  > *Acceptance*: every row names its input, expected result, failure signal and contract, and maps to a test that the FR-16 change set adds and runs under `uv run pytest`; the findings document reports no case as passed.

  The sentence "Empty input shall be distinguished from a verified absence of findings." is Variant C's exact wording and must stay verbatim, because Change 24 quotes it.
- **Risk**: Medium. Two new requirements; FR-17 condenses Variant C's prose. The "proposed, never passed" sentence must stay, because it keeps C-2 and the seed's gate intact.

### Change 4: The #890 search check in the evidence acceptance (from Variant B)

- **Debate point**: C-006 (the definition half is merged by Change 23).
- **Source**: Variant B FR-5 acceptance (`variant-B.md:69`), as amended by INV-009 (round-3-B, INV-009 row).
- **Target**: Base FR-10 acceptance (`variant-A.md:76`) (append).
- **Rationale**: C-006 went to Variant B at 90% ("It catches derived figures and can be checked by search").
- **Integration point**: Append to FR-10's acceptance, after "every superiority claim carries both citations.":

  > Each citation of `.dev/eval-workspaces/tasklist-review-panel/` is labelled #890-affected and supports no outcome. A reviewer can open every cited path at `44e877319` or later.

  Variant B's original wording, "says which #890 claim it falls outside, or it is removed", is not used (INV-009's consequential edit). Variant B's FR-5 citation rule ("Every factual claim cites a repository path ..., an issue or PR number, or a hash") is not imported, because X-007 went to Variant A (VERIFIED needs a path and line).
- **Risk**: Low.

### Change 5: Manifest rows from `product-paths.txt` with source hash, byte-identical flag and post-copy check (from Variant B)

- **Debate point**: C-008.
- **Source**: Variant B FR-10 (`variant-B.md:102-109`).
- **Target**: Base FR-13 (`variant-A.md:95-96`) (restructure: replace the first sentence and the acceptance line; keep the second sentence; fix the slot order).
- **Rationale**: C-008 went to Variant B at 90%. In Round 3 Variant A's advocate moved to B: "Only `product-paths.txt` surfaces the EXISTING rows and the dependency gap that INV-002 and INV-008 need, and A's list written from memory misses one of them." The Scoring Matrix keeps Variant A's columns: "Mirror, lookup, installer and #878 columns; merge B's source list and post-copy hash." B's closed allowed-edit list is replaced by INV-012 (Change 25), and INV-002's flag is added by Change 18.
- **Integration point**:
  (a) Replace FR-13's first sentence ("**FR-13. Promotion manifest.** Each KEEP or ALIGN record has a manifest giving, per file: ... and the #878 front-matter check.") with:

  > **FR-13. Promotion manifest.** Each keep-and-commit or fold record has a manifest (P-4). A keep-and-commit manifest's rows are taken from the build's `product-paths.txt`, not written from memory. Each row gives: archive source path, full source sha256, target path, whether the copy must be byte-identical, the edits allowed after the copy (the allowed-edit rule below), tests to add, plugin mirror target, primitive lookups to rewrite to installed paths, the installer skill-name check, and the #878 front-matter check.

  (b) Keep A's second sentence unchanged: "It states that promotion runs through a written implementation plan, since it touches more than one source file; the manifest is that plan's input, not work done now."
  (c) After (b), the body takes these later inserts, in this order: slot 1, Change 6 (missing archive file); slot 2, Change 18 (NEW and EXISTING); slot 3, Change 25 (allowed edits); slot 4, Change 22 (approval by path, installed hash, armb).
  (d) Replace the acceptance line with:

  > *Acceptance*: A manifest exists for every keep-and-commit or fold record. The commit that adds the findings document changes nothing under `src/`, `tests/`, `docs/` or `plugins/`, and nothing in the sync-dev output folder or the installed command folder. The stoprule rubric and every NEW row with no allowed edits are marked byte-identical. [acceptance slot: Change 17] After the copy, each byte-identical target's sha256 equals its source's.

  The second sentence is Change 3's clause. "Every row with no allowed edits" in Variant B becomes "every NEW row with no allowed edits", because INV-002 (Change 18) says an EXISTING row is never copied. The executor removes the bracketed slot marker when Change 17 fills it.
- **Risk**: Medium. FR-13 takes six changes; the fixed slot order in (c) and (d) prevents conflicting edits.

### Change 6: A missing archive file shows as a row that cannot be filled in (from Variant B)

- **Debate point**: A-001.
- **Source**: Variant B FR-10 (`variant-B.md:102-105`: the list comes from `product-paths.txt` with a source sha256 per row).
- **Target**: Base FR-13, body slot 1 (insert).
- **Rationale**: A-001 went to Variant B at 90% ("`product-paths.txt` plus a hash per row turns a missing archive file into a row that cannot be filled"). All three variants presumed, without saying so, that the archives hold every supporting file; this makes a gap visible.
- **Integration point**: Insert:

  > A row whose archive source file is missing stays on the manifest with its source sha256 marked "missing", so the gap is visible to the owner; such a row cannot be filled in and is not promoted.

- **Risk**: Low.

### Change 7: Four named unverified claims in the installed-state disclosure (from Variant B)

- **Debate point**: A-002.
- **Source**: Variant B FR-13 (`variant-B.md:124-130`).
- **Target**: Base FR-2 (`variant-A.md:51-52`) (append to body and acceptance).
- **Rationale**: A-002 went to Variant B at 90% ("Four named claims that cannot be checked").
- **Integration point**:
  (a) Append to FR-2's body, after "...is UNVERIFIED.":

  > The findings document also lists, as UNVERIFIED: that the installed files and the issue's archive match the repository archives byte for byte; the 17-of-17 match with the install hashes; any change made to the installed files after 2026-11-08; and the six missing control measurement files.

  (b) Append to FR-2's acceptance, after "no installed-state claim is graded VERIFIED": "; the findings document lists at least these four UNVERIFIED items".
- **Risk**: Low.

### Change 8: Transformation principles P-1 to P-6, cited by decisions (from Variant B)

- **Debate point**: S-002.
- **Source**: Variant B §4 Transformation principles (`variant-B.md:43-52`) and template field 7 ("Exactly one outcome, and the principle (P-1 to P-6) it rests on", `variant-B.md:170`).
- **Target**: New base section 4, "Transformation principles", between A §3 (Definitions) and A §4 (Functional requirements) (insert, then renumber); template field 8; FR-9; R-10.
- **Rationale**: S-002 went to Variant B at 90% ("B's FRs cite principles and its risks cite IDs"). In Round 2 Variant A's advocate conceded: "Adopt P-1, P-2, P-5 and P-6. Adopt P-3 only together with item 11's field" (item 11's field is "prose, executable enforcement, or both", added by Change 15). `base-selection.md` item 1 requires P-4 to point at the INV-012 rule.
- **Integration point**:
  (a) Insert after the Definitions section:

  > ## 4. Transformation principles
  >
  > When two outcomes are both possible, these principles decide between them. Each decision names the principle it relied on.
  >
  > - **P-1. Contracts move; scripts are kept whole or dropped.** The research says the pieces that can transfer are "contracts and invariants, not scripts" (report line 2934). A script is never cut down or merged in part.
  > - **P-2. Retire is free.** The archives already exist twice (`final-bundle/builds/` and the `exp346/` mirror), so retiring a variant needs no code and no deletion.
  > - **P-3. Prose before code.** If today's spec-panel already states a contract in prose, folding it means tightening that prose, not adding a script; FR-8 records whether a match is prose, executable enforcement, or both.
  > - **P-4. Copy, then check the hash; never retype.** Promoted NEW files are copied from the archive and their sha256 is checked; EXISTING files take a reviewed edit (FR-13). Only the edits that FR-13's allowed-edit rule names are made after the copy.
  > - **P-5. One variant per change set.** Each promotion can be reverted on its own and includes no unrelated clean-up.
  > - **P-6. Every iterate decision has an end.** It names a date and the outcome that applies if its test fails or is not run by then.

  Edits to Variant B's text, and why: "the baseline" becomes "today's spec-panel" (Variant A's defined term). P-3's last sentence, "The research places all six named values at baseline lines 256 to 264, by its own line numbering.", is dropped: "six named values" is defined nowhere in the base, and a line claim made under another document's numbering cannot meet X-007's path-and-line rule. It is replaced by the pointer to FR-8's enforcement field, which was Variant A's Round 2 condition for adopting P-3. P-4's last sentence points at the INV-012 rule instead of B's closed FR-10 list (`base-selection.md` item 1), and its first sentence separates NEW and EXISTING rows (INV-002).

  (b) Renumber: old §4 Functional requirements becomes §5, §5 Constraints §6, §6 Per-variant decision template §7, §7 Findings document structure §8, §8 Maintainability and extension rules §9, §9 Risks §10, §10 Open questions and owners §11. Update the six internal references (a search for "section" in `variant-A.md` finds exactly these): C-1 (`:106`) "Nothing in section 4 authorizes promotion." becomes "section 5"; the FR preamble (`:46`) "decision record of section 6" becomes "section 7"; findings item 5 (`:141`) "(section 6 template)" becomes "(section 7 template)"; findings item 9 (`:145`) "section 9 below" becomes "section 10 below"; findings item 10 (`:146`) "section 10 below" becomes "section 11 below"; R-9 (`:172`) "sha256 pinning test (section 8)" becomes "(section 9)". The 1-to-12 list inside the findings document structure is not section numbering; leave it.
  (c) Template field 8 (`:127`): replace "one outcome; a reason of at most three sentences citing field 7." with "one outcome and the principle (P-1 to P-6) it rests on; a reason of at most three sentences citing field 7."
  (d) FR-9 body: after the sentence ending "computed verdict, fix audit." insert "No script has the disposition merge (P-1), and a merge into today's spec-panel follows P-3." (Change 27 appends its paragraph after this sentence.)
  (e) R-10 mitigation cell (`:173`): "FR-11 deadline and default outcome." becomes "FR-11 deadline and default outcome (P-6)."
  (f) FR-13 (Change 5) and FR-16 (Change 3) already cite P-4 and P-5 in their inserted text.
- **Risk**: Medium. Seven headings move; the reference list in (b) is complete for Variant A's text.

### Change 9: An unavailable checker is a gap, not a pass (from Variant C)

- **Debate point**: C-010.
- **Source**: Variant C FR-18 acceptance (`variant-C.md:95`) and FR-15 (`variant-C.md:81`).
- **Target**: Base C-6 (`variant-A.md:111`) (append); A §8 "Guards travel with promoted files" bullet (`:157`) (append).
- **Rationale**: C-010 went to Variant C at 90% ("An unavailable checker is a reported verification gap").
- **Integration point**:
  (a) Append to C-6:

  > An unavailable checker is a reported verification gap, not a recorded pass. Unsupported output or failed validation never counts as a clean pass.

  (b) Append to the guards bullet, after "so the rules outlive their authors.":

  > The C-6 rule on unavailable checkers and failed validation applies to each of these guards.

- **Risk**: Low.

### Change 10: The #549 handoff as three lists, and a disposition check (from Variant C)

- **Debate point**: C-011.
- **Source**: Variant C FR-16 (`variant-C.md:85-87`) and FR-1 acceptance (`variant-C.md:27`).
- **Target**: Base FR-12, first two sentences (`variant-A.md:92`) (replace); FR-9 acceptance (`:73`) (append).
- **Rationale**: C-011 went to Variant C at 90% ("Three lists, and no pending item becomes an instruction; merge A's 12-contract list"). The retire rule of X-005 (won by Variant A) stays, reworded for the lists.
- **Integration point**:
  (a) Replace FR-12's first two sentences ("**FR-12. Port list for #549.** One table gives each contract, ... unless a KEEP or ALIGN record carries it.") with:

  > **FR-12. Port list for #549.** The port list sorts every FR-9 contract into three lists: contracts proposed for porting, contracts excluded because their variants are retired, and undecided contracts. Each entry names the contract, its source variant and that variant's outcome. A contract from a retired variant is in the excluded list unless a keep-and-commit or fold record carries it.

  (b) FR-12's third sentence is replaced by Change 13; its acceptance by Change 16.
  (c) FR-9 acceptance: replace "no pair missing or doubled; every merge names its destination." with "no pair missing or doubled; every merge names its destination; no component action contradicts its variant's outcome." Variant C's exception "without an explicit explanation" is not carried; Change 27 (INV-014) states the retire rule in its place.
- **Risk**: Medium. FR-12 is rewritten by three changes (10, 13 and 16), each owning a different sentence.

### Change 11: The findings do not endorse a second review loop (from Variant C)

- **Debate point**: X-002.
- **Source**: Variant C FR-11 (`variant-C.md:65`).
- **Target**: Base C-5 (`variant-A.md:110`) (insert after its first sentence).
- **Rationale**: X-002 went to Variant C at 90% ("The author cannot waive 'must not'; escalating to the owner answers B's objection"). Change 26 (INV-013) removes the debt escape and adds the route to the owner.
- **Integration point**: After "A kept variant must not become a second review loop outside the shared model." insert:

  > The findings must not endorse a second independent review loop.

- **Risk**: Low.

### Change 12: The hard-gate merge stays an owner question, and stoprule's promotion waits for the answer (from Variant C)

- **Debate point**: X-004.
- **Source**: Variant C FR-9 (`variant-C.md:57-59`).
- **Target**: Base C-9 (`variant-A.md:114`) (append).
- **Rationale**: X-004 went to Variant C at 90% ("OQ-1 stays open but gated; B's closed list forbids the owner's answer"). Variant B's closed three-kind edit list is not imported; Change 25 (INV-012) gives an allowed-edit rule that admits the owner's OQ-1 answer.
- **Integration point**: Append to C-9:

  > Stoprule is not promoted until the owner has answered OQ-1. Ownership of the hard-gate merge and of the unattended addition is recorded before promotion.

- **Risk**: Low.

### Change 13: No contract is "known to port" before its record is decided (from Variant C)

- **Debate point**: X-006.
- **Source**: Variant C FR-16 (`variant-C.md:85`: "Stoprule's cap and ledger's sealing shall receive explicit treatment without assuming either entire script must transfer").
- **Target**: Base FR-12, third sentence (`variant-A.md:92`) (replace).
- **Rationale**: X-006 went to Variant C at 90% ("The 'undecided' list survives an iterate outcome"). A's sentence was an unconditional instruction while ledger's outcome was still open (OQ-2), which diff-analysis A-007 marks CONTRADICTED.
- **Integration point**: Replace "The table names the contracts #549 is known to port: the stoprule cap and the sealed ledger." with:

  > The stoprule cap and ledger's sealed ledger are each placed explicitly in one of the three lists, without assuming either whole script transfers. A contract from an iterate record is in the undecided list.

- **Risk**: Low.

### Change 14: Stoprule consumer matrix with cap-boundary cases (from Variant C)

- **Debate point**: A-005.
- **Source**: Variant C FR-8 (`variant-C.md:53-55`) and "Test surface and regression priorities" (`variant-C.md:131`).
- **Target**: Base FR-5 (`variant-A.md:60-61`): body slot 1 (append after the last body sentence); acceptance (append).
- **Rationale**: A-005 went to Variant C at 90% ("The FR-8 matrix is the only check on #733's fields"). The cap-boundary rule closes Variant A's count-divergence gap (Invariant criterion 4, NOT MET for A in `base-selection.md`). INV-007 (ADDRESSED) depends on the non-PASS rejection case, because a FAIL report also exits 0 on `stoprule.py check`.
- **Integration point**:
  (a) FR-5 body slot 1 (Change 24 fills slot 2, Change 22 slot 3):

  > The record explains the effect on #733, #734 and #731, including why an ordinary reviewer-written verdict is not a substitute, and specifies compatibility checks for each gate field: verdict PASS, sentinel `review=N/3`, confirmed 0, matching plan hash and `stoprule.py check` exit 0. Cases at the cap and beyond it have distinct expected outcomes under the existing contract; this specification does not redefine that contract. Unknown consumer details are labelled, not invented.

  (b) Append to FR-5's acceptance, after "the five gate fields and the exception are stated":

  > ; the proposed test matrix includes a valid report and rejection cases for a changed plan, inconsistent count, missing sentinel, failed check, and non-PASS verdict, and cases at the cap and beyond it

- **Risk**: Low. Additive; the cases stay proposed under FR-17's rule.

### Change 15: "Already in today's command" needs evidence and the kind of match (from Variant C)

- **Debate point**: A-006.
- **Source**: Variant C template note (`variant-C.md:110`).
- **Target**: Base FR-8 (`variant-A.md:69-70`): one phrase in the body (replace); acceptance (append).
- **Rationale**: A-006 went to Variant C at 90% ("Only C asks 'prose, executable enforcement, or both'"). It is also Variant A's Round 2 condition for adopting P-3 (Change 8).
- **Integration point**:
  (a) In FR-8's body, replace "whether today's command already carries it as prose." with "whether today's command already carries it, and whether as prose, executable enforcement, or both."
  (b) Append to FR-8's acceptance:

  > Each yes or partial ("already in today's command") requires an evidence reference and identification of whether the match is prose, executable enforcement, or both.

  (c) The matching update of template field 4 is made once, by Change 28.
- **Risk**: Low.

### Change 16: Every handoff entry links to its record and approval status (from Variant C)

- **Debate point**: A-007.
- **Source**: Variant C FR-16 acceptance (`variant-C.md:87`).
- **Target**: Base FR-12 acceptance (`variant-A.md:93`) (replace).
- **Rationale**: A-007 went to Variant C at 90% ("Three lists; no pending item becomes an unconditional instruction"). A's FR-12 broke the shared precondition that #549's contract list is still open.
- **Integration point**: Replace "*Acceptance*: every FR-9 contract appears once; no retired-only contract is marked "port"." with:

  > *Acceptance*: every FR-9 contract appears in exactly one of the three lists; no contract from a retired variant is in the proposed list unless a keep-and-commit or fold record carries it. Every contract in the handoff links to a decision record and approval status. Pending or retired items cannot appear as unconditional implementation instructions.

- **Risk**: Low.

### Change 17: INV-001, approval binds a committed snapshot (Variant B's wording)

- **Source**: `base-selection.md` amendment 1; round-3-B, INV-001 row.
- **Target**: Base FR-14 (`variant-A.md:98`), body slot 1 (append); FR-13 acceptance slot (insert).
- **Merge rule**: Variant B's wording (advocates B and C prefer it). Dropped from Variant A's draft: "the full sha256 of every manifest row as recorded there" (the approved commit already pins the manifest's sha256 column) and the reset on any edit to `spec-panel.md`. Variant C's two extra sentences on approval entries are not taken.
- **Rationale**: INV-001 (MEDIUM). A's FR-14 named an approved commit but had no re-approval rule, and B's post-copy check compared the target only with the source, so an archive edited after approval still passed.
- **Integration point**:
  (a) Append to FR-14's body, after "Promotion starts only on approval, and only for the records it covers.":

  > The findings document is committed before it is presented. The approval record names that commit. Any later change to a record's text (other than filling in its approval entry), to a manifest row, or to an archived source the record names returns that record to pending until the owner approves the new commit. A revision-log entry never carries approval forward. If today's `spec-panel.md` changes before promotion, the record's FR-8 diff is rebuilt, and the record returns to pending only if a hunk is new or changed.

  (b) FR-13 acceptance slot (between "...are marked byte-identical." and "After the copy, ..."):

  > Before the copy, each source's sha256 is compared with the value in the approved commit's manifest.

- **Risk**: Low. Adds checks; no existing sentence changes.

### Change 18: INV-002, NEW and EXISTING manifest rows (text all three agreed)

- **Source**: `base-selection.md` amendment 2 (Variant A's Round 3 row; Variant B "AGREE with A as written").
- **Target**: Base FR-13, body slot 2 (insert); FR-16 first bullet (check only); A §3 Definitions, "Promotion" bullet (`variant-A.md:42`) (replace) and a new "Baseline commit" bullet (insert).
- **Merge rule**: the agreed text. Variant C's Round 3 current-target guard was new in Round 3 and is not taken.
- **Rationale**: INV-002 (HIGH). `docs/designs/spec-panel-review-loop.md` and `tests/recommend/test_routing_refresh.py` are tracked at `44e877319` (round-3-B checked with `git ls-files`), so a byte-identical copy would overwrite them.
- **Integration point**:
  (a) FR-13 body slot 2:

  > Each manifest row is flagged NEW (no file at the target path at the baseline commit) or EXISTING. A NEW row is copied byte-identical and its hash checked. An EXISTING row is never copied: the archive's change to that file is applied again as a reviewed edit and recorded on the row. `docs/designs/spec-panel-review-loop.md` and `tests/recommend/test_routing_refresh.py` are EXISTING. Design-document rows go where the owner's OQ-8 answer puts them, and the promotion plan's edit scope names `docs/` for those rows only.

  (b) Consequential edit from Variant B's row: FR-16's first bullet must read "edits only the targets on the approved manifest". Change 3 already wrote it so; confirm and change nothing.
  (c) Consequential edit, so that "promotion" keeps one meaning: replace "copying a kept or aligned artifact into `src/<pkg>/` after approval." with:

  > applying, after approval, the rows of a kept or aligned record's approved manifest (FR-13): copying NEW rows and making the reviewed edits of EXISTING rows.

  (d) Insert a definition after the "Promotion" bullet, because INV-002, INV-008 and INV-015 all say "the baseline commit" and Variant A defines it only in its header:

  > - **Baseline commit**: `44e877319` on `origin/integration`, named in the header.

- **Risk**: Medium. The EXISTING rule changes what "copy" means for two files; (c) and (d) keep one meaning of "promotion" and "baseline commit".

### Change 19: INV-003, proof that the owner approved (Variant A's wording)

- **Source**: `base-selection.md` amendment 3; round-3-A, INV-003 row. The disclosure sentence is round-3-B's (Variants B and C agree on disclosing it).
- **Target**: Base FR-14, body slot 2, after Change 17's text (append).
- **Merge rule**: Variant A's wording (neither B nor C listed a dispute).
- **Rationale**: INV-003 (HIGH). The seed's gate, "before he approves", rested on a record the findings author writes; nothing proved the approval came from Clay.
- **Integration point**: Append:

  > Status becomes approved, approved with amendments or rejected only with a link to Clay's own act, such as his comment, review or commit on `IronbellyOrg/IronClaude` or a quoted, dated message with its source, that names the findings commit. The findings author never sets that status alone. Publication, silence, a passed deadline or an earlier experiment is never approval. A link proves which account acted, not who was typing. That limit is tolerable because this workflow has no stronger proof available.

- **Risk**: Low.

### Change 20: INV-005, the variant arm's base text (Variant B's wording); closes A-004

- **Source**: `base-selection.md` amendment 4; round-3-B, INV-005 row.
- **Target**: Base FR-11 (`variant-A.md:78-90`): new field 11 (insert); acceptance (replace one word); FR-7 (`:66`) (append the owner note).
- **Merge rule**: Variant B's wording (advocates B and C prefer it).
- **Rationale**: INV-005 (HIGH) and A-004 (NONE, 90%: "No variant fixes the variant arm's base text"). The base text's GAP rule differs from today's, so a difference in finding counts would measure the grading rule, not the contract.
- **Integration point**:
  (a) After field 10 insert:

  > 11. Variant-arm base: the variant arm is today's `spec-panel.md` at the comparator commit plus only the variant's own contract hunks. A comparison whose arms differ in any other hunk is reported as confounded and cannot change the outcome.

  (b) FR-11 acceptance: "all ten fields filled" becomes "all eleven fields filled".
  (c) Owner note (Variant B), appended to FR-7 after the armb sentence that Change 1 renamed ("...keep-and-commit must say what it adds beyond a second copy of that text."):

  > Because armb is the base text plus `name:`, armb rebased onto today's text under FR-11 field 11 equals today's command and has no contract left to test.

- **Risk**: Low.

### Change 21: INV-006, approving an iterate record authorizes only its test; the default is retire

- **Source**: `base-selection.md` amendment 5; round-3-A, INV-006 row without "or a temporary checkout"; the re-approval sentence kept as round-3-C asked.
- **Target**: Base FR-11 fields 9 and 10 (`variant-A.md:87-88`) (replace); FR-14, body slot 3 (append).
- **Merge rule**: keep the second-approval sentence; drop "temporary checkout".
- **Rationale**: INV-006 (MEDIUM). "normally RETIRE" let the default be another iterate, and nothing said a passing test needs a second approval. "Temporary checkout" clashes with the repository's four-case worktree exception (round-3-B).
- **Integration point**:
  (a) Replace field 9, "Default outcome on failure or missed deadline (normally RETIRE).", with (renamed per Change 1):

  > 9. Default outcome on failure, an inconclusive result or a missed deadline: retire, never another iterate.

  (b) Replace field 10, "Who runs it, and the deadline.", with the owner note of Variants B and C:

  > 10. Who runs it, how it runs the variant without installing it in a location C-2 names, and the deadline. Whether a variant can run as a command without being installed in a C-2 location is UNVERIFIED; if the runner cannot show how, the experiment is unavailable, not passed.

  `base-selection.md` says "field 8 must say how the test runs it". That is Variant B's numbering (B FR-9 item 8, "who runs the test"); in Variant A's numbering it is field 10.
  (c) Append to FR-14 (renamed per Change 1):

  > Approving an iterate record authorizes only its stated test. The test runs from the `.dev/` archive and places nothing under `src/`, `tests/`, `docs/` or `plugins/` (C-2). A passing test changes the outcome through a revision-log entry, and the revised record needs a new approval before any promotion.

- **Risk**: Low.

### Change 22: INV-008, approval covers manifest rows by path (Variant A's wording)

- **Source**: `base-selection.md` amendment 6; round-3-A, INV-008 row.
- **Target**: Base FR-5, body slot 3 (append sentences 1 and 3 plus a defining sentence); FR-13, body slot 4 (append sentences 2, 4 and 5).
- **Merge rule**: Variant A's wording. Variant B's proposal to drop the tag "an edit to an existing file" is not taken.
- **Rationale**: INV-008 (MEDIUM). The seed's decided record names six items, `product-paths.txt` lists 16 rows, approval covered records rather than rows, and the copied test imports constants from outside the 16 rows. Re-read for this plan: the archived `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/tests/skills/test_spec_panel_stoprule.py` line 15 imports `AT_CAP_CLAUSES, CANONICAL_CAP_TEXT`, line 167 asserts the command contains them, and both are defined at `tests/skills/test_review_severity_rule.py:237-238`.
- **Integration point**: The amendment is split by scope. Every sentence stays verbatim; the stoprule-only sentences go to the stoprule record, and the general ones to the manifest rule.
  (a) FR-5 body slot 3. The first sentence is a definition added so that "the seed's six decided items" has a meaning in the merged spec (source: the seed's decided order and Variant B C-3, `variant-B.md:147`); the next two are INV-008 sentences 1 and 3:

  > The seed's six decided items (the owner's decided stoprule record, C-3) are the command `spec-panel-stoprule.md`, the skill `sc-spec-panel-stoprule-protocol`, `stoprule.py`, `refs/rubric.md`, `refs/canaries.json` and the agent `finding-grader.md`. The record reconciles the seed's six decided items with the 16 rows of `product-paths.txt`, tagging each row as one of the six, a test or fixture of one, a design document, or an edit to an existing file. The manifest lists every module the copied tests import from outside the 16 rows, with its state at the baseline commit, and does not promote it.

  (b) FR-13 body slot 4 (INV-008 sentences 2, 4 and 5):

  > Approval covers manifest rows by path, and an unlisted row is not promoted. An installed-file hash match vouches for installed files only. A variant with no `product-paths.txt` (armb) lists its one command file as its whole inventory.

  The evidence about the cap constants goes into OQ-12 (Change 29).
- **Risk**: Medium. One amendment lands in two requirements; each sentence stays verbatim and appears once.

### Change 23: INV-009, one definition of #890-affected evidence (Variant A's wording)

- **Source**: `base-selection.md` amendment 7; round-3-A, INV-009 row. The consequential acceptance edit from round-3-B is applied in Change 4.
- **Target**: Base A §3 (Definitions), "#890-affected evidence" bullet (`variant-A.md:40`) (replace); FR-11 field 3 (`:81`) (replace a phrase); FR-10 acceptance (`:76`) (replace a phrase); C-4 (`:109`) (append).
- **Merge rule**: Variant A's wording.
- **Rationale**: INV-009 (MEDIUM). A's two-folder definition and B's whole-folder definition excluded different ranges, and #890 has no record in the repository, so "falls outside #890" cannot be graded VERIFIED.
- **Integration point**:
  (a) Replace the bullet with:

  > - **#890-affected evidence**: any figure in `.dev/eval-workspaces/tasklist-review-panel/`, or any figure derived from one. The same definition governs the evidence rule and FR-11 field 3. Because #890 has no record in the repository, a claim that a figure falls outside #890 is graded UNVERIFIED and supports no outcome.

  (b) FR-11 field 3: replace "none from #890-affected folders or the variant's own fixtures." with "none from `.dev/eval-workspaces/tasklist-review-panel/` or derived from a figure there (#890-affected evidence, section 3), and none from the variant's own fixtures."
  (c) FR-10 acceptance: replace "none in the excluded folders" with "none that is #890-affected evidence" (the old phrase leaned on the two-folder definition).
  (d) Owner note, appended to C-4. The first sentence is Variant B C-4's wording (`variant-B.md:148`), on which the owner note in `base-selection.md` relies ("C-4 rests decisions on structure, not on measured wins"):

  > Where no such figures exist, decisions rest on structure and dependencies, not on measured wins. Until #890 is recorded in the repository, the named yardstick contributes nothing.

- **Risk**: Low.

### Change 24: INV-010, empty input and known-debt reports at #733's boundary (text all three agreed)

- **Source**: `base-selection.md` amendment 8 (Variant A's Round 3 row; Variant B "AGREE with A as written").
- **Target**: Base FR-5, body slot 2, after Change 14's matrix paragraph (append).
- **Merge rule**: the agreed text, with "C's FR-15" pointed at the rule's merged location, FR-17 (as `base-selection.md` instructs).
- **Rationale**: INV-010 (MEDIUM). Variant C's matrix had no empty-input case, and the archived `test_stoprule_script.py:1272-1308` expects "PASS with known debt" alongside a final PASS, so such a report can satisfy all five #733 fields.
- **Integration point**: Append:

  > Empty or missing input is rejected and never reported as PASS with confirmed 0 (FR-17: 'Empty input shall be distinguished from a verified absence of findings'). A 'PASS with known debt' report is tested against its archived expected outcome (`test_stoprule_script.py:1272-1308`). Whether #733's gate accepts such a report is a decision asked of the owner, and the frozen rubric is not changed.

  The owner decision is OQ-9 (Change 29).
- **Risk**: Low.

### Change 25: INV-012, edits allowed after the copy (text all three agreed)

- **Source**: `base-selection.md` amendment 9 (Variant A's Round 3 row; B and C agree). It replaces Variant B FR-10's closed list.
- **Target**: Base FR-13, body slot 3 (insert).
- **Merge rule**: the agreed text.
- **Rationale**: INV-012 (HIGH). The copied test's `drift()` (lines 105-122) rejects any added, removed or changed line, line 201 requires `drift(...) == []`, and lines 193-197 forbid an unattended section. Any hunk the owner adopts, or #734's section, therefore fails the copied tests unless their expectations change in the same change set. X-004 (Variant C) needs the rule to admit the owner's OQ-1 answer.
- **Integration point**: Insert:

  > Allowed edits after the copy are the three mechanical ones (#878 front matter, package-root path rewrites, `name:`) plus each base-text hunk that the owner's OQ-1 answer adopts, named by hunk, excluding any hunk that changes a rule the frozen rubric controls (C-7). Each allowed command edit ships in the same change set as the matching edit to the copied test expectations (`test_spec_panel_stoprule.py:193-201`, the no-unattended and no-drift assertions), named on the manifest. Tests that pin the rubric hash are never edited. #734 owns `## Unattended mode` and its test edits.

  Variant B's hard-gate overlap fact goes into Change 28 (INV-015) and OQ-10 (Change 29).
- **Risk**: Medium. It allows edits to copied tests, which the frozen rubric limits; the text keeps rubric-hash tests untouchable and rubric-controlled hunks out.

### Change 26: INV-013, the #520 conflict goes to the owner (text all three agreed)

- **Source**: `base-selection.md` amendment 10 (Variant A's Round 3 row; agreed by A, B and C).
- **Target**: Base C-5 (`variant-A.md:110`) (delete a clause; append a paragraph); A §8 "Debt is named" bullet (`:158`) (delete); consequential edits to R-2 (`:165`), R-3 (`:166`) and template field 6 (`:125`) (replace).
- **Merge rule**: the agreed text, with its pointer "proved as in INV-003" retargeted to "proved as in FR-14", where INV-003's text lands (Change 19); a debate ID must not appear in the merged spec. The Round 3 refinement of Variants B and C ("an approval silent on the conflict does not unblock promotion") is not part of the agreed wording and is not taken. Variant B's FR-8 and R-2 are not imported, so B's consequential edits do not apply.
- **Rationale**: INV-013 (HIGH) and X-002 (Variant C). A's debt escape relaxed the seed's "must not"; all three advocates agreed in Round 2 to send the conflict to Clay.
- **Integration point**:
  (a) C-5: delete ", or records the gap as named debt with an owner", so the sentence ends "...states its mapping to `review-ledger/1` and `review-panel-resolution/1`."
  (b) C-5: append after that sentence:

  > A kept or aligned variant whose ledger or report does not map to `review-ledger/1` and `review-panel-resolution/1` is listed under 'Decisions asked of the owner' as a '#520 conflict, decision asked of the owner'. It is never called compliant and never endorsed, and its promotion is blocked until the owner gives an explicit instruction, proved as in FR-14. The findings are complete with the blocker recorded. If he accepts the conflict, the record names an owner and an end condition.

  (c) Delete the bullet "**Debt is named.** A kept variant with its own ledger outside the shared model records the debt, its owner (by default the #549 plan) and the condition that ends it."
  (d) Consequential edits, because Variant A's own text still names the deleted debt path:
  - R-2 mitigation: "FR-5 states the exception and consumers; C-5 names the convergence debt." becomes "FR-5 states the exception and consumers; C-5 records any #520 conflict under Decisions asked of the owner."
  - R-3 mitigation: "FR-6 field map; C-5 mapping or named debt." becomes "FR-6 field map; C-5 mapping or a #520 conflict asked of the owner."
  - Template field 6: "own ledger or schema, mapping, remaining debt (C-5)." becomes "own ledger or schema, mapping, or #520 conflict (C-5)."
- **Risk**: Medium. The decided keep-and-commit for stoprule can now be blocked until the owner rules; that is the intended effect (OQ-9).

### Change 27: INV-014, a retire record keeps and merges nothing (Variant B's wording)

- **Source**: `base-selection.md` amendment 11; round-3-B, INV-014 row (Variant C "AGREE with B as written").
- **Target**: Base FR-9 body, after Change 8's P-1 sentence (append).
- **Merge rule**: Variant B's wording. Dropped from Variant A's draft: "or the record cites a separately approved contract decision", which reopens the loophole.
- **Rationale**: INV-014 (MEDIUM). The check imported under C-011 let a retire record carry a merge component "with an explicit explanation", which breaks X-005 (Variant A: retire ports nothing).
- **Integration point**: Append (renamed per Change 1):

  > A retire record marks no component keep or merge. A contract that must survive moves the variant to align (fold). A contract that also lives in a kept variant is marked drop here, because the kept record carries it. An explanation is evidence, not approval.

  This replaces Variant C's "without an explicit explanation" in the check that Change 10 added to FR-9's acceptance; that check carries no exception.
- **Risk**: Low.

### Change 28: INV-015, a full per-variant diff with every hunk classified (Variant B's wording); closes A-003

- **Source**: `base-selection.md` amendment 12; round-3-B, INV-015 row, with Variant A's two stoprule examples and Variant B's hard-gate overlap fact from INV-012.
- **Target**: Base FR-8 body (append a paragraph after the sentence Change 15 edited); template field 4 (`variant-A.md:123`) (replace).
- **Merge rule**: Variant B's wording. The author does not label hunks adopt or decline, because that would answer OQ-1 for the owner (C-013).
- **Rationale**: INV-015 (HIGH): gate G4 failed. The stoprule archive differs from today's command in places no contract covers (line 320's "minimum 6 input condition rows per guard"; `mcp-servers`, `--target-release` and two removed `sc:roadmap` rows). A-003 had no winner (NONE, 90%: "Seven hunks outside the two sections; no variant requires a full diff").
- **Integration point**:
  (a) Append to FR-8's body:

  > Each record carries a full diff of the variant's command against today's `spec-panel.md` at the baseline commit, built separately for each variant. Every hunk is classified rubric-bound (stays as is) or owner choice with the author's recommendation, with lines cited on both sides. The owner's answer is recorded for each hunk. For stoprule this includes line 320's 'minimum 6 input condition rows per guard' (an owner choice), its own GAP rule at line 335 (rubric-bound), and the hard-gate overlap: today's hard-gate hunk (base lines 256-262) overlaps lines that stoprule already replaced (archived test lines 54-61: `BULLETS_2_TO_6` over base lines 257-261 and `PRECEDENCE = 262`), so adopting it is a manual merge into rubric-bound bullets, not the application of a hunk. A record with an unclassified hunk cannot be approved.

  (b) Template field 4: replace "section difference, missing hard-gate and unattended sections, contracts already carried as prose (FR-8)." with "the full diff with each hunk classified, section difference, missing hard-gate and unattended sections, and contracts already carried, as prose, executable enforcement or both (FR-8)." This single edit also carries Change 15's enforcement field into the template.
- **Risk**: Medium. Every record now carries a full diff, so the findings document grows; it is the only way through gate G4.

### Change 29: Open questions for the owner (the four owner-level items the debate left open)

- **Source**: `base-selection.md` "Owner-level unresolved items"; `debate-transcript.md` Convergence Assessment ("Unresolved points (owner-level decisions, not debate-level)"); round-3-A and round-3-B "Remaining disagreements" and "Final concessions".
- **Target**: Base A §10 (Open questions and owners): append a block after the OQ table; A §7 (Findings document structure), item 2 (`variant-A.md:138`) (append a sentence).
- **Rationale**: The Convergence Assessment lists four points no round could settle, and `base-selection.md` says to carry them into "Decisions asked of the owner". C-013 (won by Variant A) forbids defaults leaking into requirements, so each item gives options and a recommendation that applies only once the owner answers.
- **Integration point**:
  (a) After the OQ table, append:

  > **Open questions for the owner.** These four came out of the review of this specification, and no requirement settles them. Each has options and the author's recommendation. A recommendation is not a default: nothing applies until the owner answers.
  >
  > | ID | Question | Options | Recommendation | Owner | Needed by |
  > |---|---|---|---|---|---|
  > | OQ-9 | Known-debt authorization under the #520 conflict: does #733's gate accept a stoprule "PASS with known debt" report (FR-5), and, if stoprule's report does not map to the shared model, does the owner accept that #520 conflict (C-5)? | (a) The gate accepts such a report, and the owner accepts the conflict with an owner and an end condition. (b) The gate rejects such a report, and the owner accepts the conflict with an owner and an end condition. (c) No ruling yet: no consumer compatibility is claimed for that report, and stoprule's promotion stays blocked. | (b). A known-debt PASS is not evidence of zero total findings, and a false clean verdict that lets unattended work run on the wrong plan is the costliest failure. Accepting the conflict, with the #549 plan owner as its owner and "stoprule's report maps to `review-ledger/1`" (OQ-7) as its end condition, keeps the decided keep-and-commit for stoprule, which #733 and #734 need. | Clay; the owner of #733 for the gate side | Stoprule record approval |
  > | OQ-10 | How is today's hard-gate text merged into a promoted stoprule command (follows OQ-1)? Today's hard-gate hunk overlaps bullets stoprule already replaced, so it is a manual merge into rubric-bound text, not the application of a hunk (FR-8). | (a) A manual merge in #877's promotion change set, with the matching copied-test edits named on the manifest (FR-13 allowed edits), leaving `## Unattended mode` to #734. (b) Promote the archive copy byte-identical and do the merge in #734's edit. (c) Record the merge as a blocked owner choice wherever it would change behaviour the rubric controls. | Decide hunk by hunk from the stoprule record's FR-8 diff: (a) for hunks that change no rubric-controlled rule, (c) for any that do. (b) understates the work: the overlap is with stoprule's own bullets, and editing the fixture instead of the test code fails, because the fixture is pinned by its sha256 and a 472-line count and the allowed-edit line numbers are hard-coded in the copied test. | Clay; #734 implements the unattended part | Stoprule manifest approval |
  > | OQ-11 | Does #877 merge before #734? | (a) Yes: C-9 gains the sentence "#877 merges before #734." (b) Record only the prerequisite: #734 edits the promoted stoprule command, so that command must exist first; no merge order is set. | (a). `.dev/issues/877/issue-summary.md:46` says "#877 comes first, then #734", and #734 cannot edit a command that is not yet promoted; (b) leads to the same order without stating it. | Clay | Stoprule manifest approval |
  > | OQ-12 | Do the copied stoprule tests pass at today's HEAD? UNVERIFIED: nobody has run them. The archived `test_spec_panel_stoprule.py` imports `AT_CAP_CLAUSES` and `CANONICAL_CAP_TEXT` (line 15) from `tests/skills/test_review_severity_rule.py`, where both are defined at lines 237-238, and line 167 asserts the command contains them, so a change to either value would fail the copied test. | (a) Leave it UNVERIFIED; the FR-16 change set runs `uv run pytest` first, and a failure stops that promotion and returns the record to the owner. (b) Before approval, compare by reading the two constants at HEAD with the archived command's text, and record the result with path and line. (c) Run the archived tests before approval. | (b), then (a). A read-only comparison touches nothing outside `.dev/` and narrows the risk before approval; the real run stays in the FR-16 change set. (c) only if it can run without placing any file in a location C-2 names, which is UNVERIFIED. | Findings author; Clay decides whether (b) is needed before approval | Stoprule manifest approval |

  (b) Findings document structure, item 2 ("**Decisions asked of the owner**: each owner call with options and the author's recommendation."): append "It includes OQ-9 to OQ-12 and every #520 conflict (C-5)."
  (c) Do not add "#877 merges before #734." to C-9 now; it enters only if the owner picks OQ-11 (a).
- **Risk**: Low. Adds questions and recommendations only; the "not a default" sentence keeps C-013.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-002 (A, 90%) | Variant B's 14-field template with a pre-filled starting-facts table; Variant C's 8 fields with a check for every outcome. | "Revision log and 'n/a' with a reason." A's twelve fields, "n/a" with a reason and the append-only revision log stay. The Scoring Matrix line also says "add C's checks for every outcome"; `base-selection.md` lists no such import, so the only C checks taken are FR-17's cases (Change 3). |
| C-003 (A, 70%) | Variant B FR-6, one row per variant citing archive lines; Variant C's unpinned baseline. | "A requires a line in today's command for every yes or partial; B's FR-7 gives none." FR-8 is extended by Changes 15 and 28, not replaced. |
| C-004 (A, 70%) | Variant B also runs promotions in decision order; Variant C fixes only first and second place. | "The ledger record cites stoprule's; promotion order belongs to the plan the manifest constrains." For this reason Change 3 leaves out B's "Promotions run in the FR-3 order". |
| C-005 (A, 90%) | Variant B: approved or amended only, no rejected state; Variant C: revision-specific approval and partial scope. | "A rejected state, the approved commit, and scope limited to covered records." A's FR-14 is strengthened by INV-001, INV-003 and INV-006 (Changes 17, 19, 21). C's "approval readiness does not mean promotion readiness" lost with this point. |
| C-007 (A, 90%) | Variant B's nine items; Variant C's independent expected outcomes, regression limits and inconclusive rule. | "Ten operational fields; add C's expected outcomes and a rebase field." The rebase field comes in as INV-005 (Change 20), and "inconclusive" enters field 9 through INV-006 (Change 21). C's independent expected outcomes are not added: `base-selection.md` does not list them, and A's field 4 already requires a script-computed metric that counts lost and false findings. |
| C-012 (A, 90%) | Variant B's 13 sections with a debt register and a promotion plan; Variant C names no location. | "A fixed location, an owner-decisions section and an evidence index; C names no location." |
| C-013 (A, 90%) | Variant B's proposed default for every open question; Variant C's role-labelled bullets. | "Role owners and 'Needed by', with no defaults leaking into requirements." Change 29's recommendations are labelled "not a default". |
| X-005 (A, 90%) | Variant C allows a retired variant to merge a component with an explanation; Variant B's OQ-3 default folds c3 and c4 under retire. | "Retire ports nothing; C's own advocate rejects merges authorized by an explanation alone." Enforced by INV-014 (Change 27) and the FR-12 excluded list (Change 10). |
| X-007 (A, 90%) | Variant C treats the seed brief as the verified starting record; Variant B accepts any path, issue or hash. | "VERIFIED needs a path and line; C calls the seed brief verified." Change 4 deliberately leaves out B's FR-5 citation rule. |
| S-001 (TIE, 60%) | Variant C has no metadata or baseline commit. | A already has the metadata, baseline commit and constraints; nothing to take. |
| S-003 (TIE, 60%) | Upper- versus lower-case outcome names. | Wording only; settled by the X-001 rename (Change 1). |
| C-009 (TIE, 90%) | Variant B's three-value shared-model field with "declared exception"; Variant C's non-endorsement rule and ledger cases. | A's FR-6 field map stays. C's non-endorsement rule enters through X-002 (Change 11) and INV-013 (Change 26), and C's ledger cases through FR-17 (Change 3). B's FR-8 field and its "declared exception" are not imported, because INV-013 removes every exception path. |
| A-003 (NONE, 90%) | No variant required a full diff. | Closed by INV-015 (Change 28). |
| A-004 (NONE, 90%) | No variant fixed the variant arm's base text. | Closed by INV-005 (Change 20). |

Other material deliberately left out:

| Item | Source | Why it is not taken |
|---|---|---|
| Debt register with line counts (FR-12, U-007) | Variant B | Not part of any point B won; its "debt" framing would bring back the escape INV-013 removes. |
| Closed three-kind allowed-edit list | Variant B FR-10 | X-004 went to Variant C; replaced by INV-012 (Change 25). |
| "or a temporary checkout" | Variant A's INV-006 draft | Clashes with the four-case worktree exception (merge rule). |
| Full sha256 of every manifest row in the approval record; reset on any `spec-panel.md` edit | Variant A's INV-001 draft | Merge rule takes Variant B's wording. |
| "or the record cites a separately approved contract decision" | Variant A's INV-014 draft | Reopens the loophole (merge rule). |
| Adopt or decline labels on hunks | Variant A's INV-015 draft | Would answer OQ-1 for the owner (merge rule). |
| Dropping the tag "an edit to an existing file" | Variant B's INV-008 row | Merge rule takes Variant A's wording. |
| Approval-entry sentences (INV-001), current-target guard (INV-002), runnable-dependency check (INV-008), wider wording for INV-009, INV-010, INV-012, INV-013 and INV-015 | Variant C's Round 3 rows | Not in the merge rules of `base-selection.md`; INV-006's runner sentence is the one C addition the merge rule carries (as the owner note in Change 21). |
| "An approval silent on the conflict does not unblock promotion" | Round 3 refinement of Variants B and C to INV-013 | Not part of the agreed wording (merge rule). |
| P-3's sentence "The research places all six named values at baseline lines 256 to 264" | Variant B §4 | Undefined term and a line claim under another numbering (Change 8). |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | A missed token leaves two names for one outcome. | Revert A §3's Outcome bullet and the listed tokens. |
| 2 | Low | Copy ban stays narrower than the seed's. | Restore A's C-2. |
| 3 | Medium | FR-16 or FR-17 drops its "after approval" or "never passed" wording and weakens C-2. | Remove FR-16 and FR-17; restore A's FR-13 `git status` clause. |
| 4 | Low | Unlabelled #890 citations. | Remove the appended acceptance sentences. |
| 5 | Medium | FR-13 slots land out of order or overwrite each other. | Restore A's FR-13 and reapply in slot order. |
| 6 | Low | Missing archive files stay invisible. | Remove the inserted sentence. |
| 7 | Low | Disclosure misses the four claims. | Remove the appended text. |
| 8 | Medium | A stale section reference after renumbering. | Remove section 4 and restore the old numbers. |
| 9 | Low | An absent checker reads as a pass. | Remove the appended sentences. |
| 10 | Medium | FR-12 sentences conflict with Changes 13 and 16. | Restore A's FR-12 and reapply 10, 13 and 16 in order. |
| 11 | Low | The non-endorsement rule is missing. | Remove the sentence. |
| 12 | Low | Stoprule promoted before OQ-1 is answered. | Remove the appended sentences. |
| 13 | Low | A premature "known to port" instruction comes back. | Restore A's sentence (not advised). |
| 14 | Low | No check on #733's fields. | Remove the paragraph and the acceptance clause. |
| 15 | Low | Prose matches graded as enforcement. | Restore A's FR-8 phrase and acceptance. |
| 16 | Low | Pending items read as instructions. | Restore A's FR-12 acceptance. |
| 17 | Low | Approval survives later edits. | Remove the appended sentences. |
| 18 | Medium | An EXISTING file is overwritten. | Remove the paragraph and restore the Promotion definition. |
| 19 | Low | The author can mark approval alone. | Remove the appended sentences. |
| 20 | Low | Confounded iterate results. | Remove field 11 and the armb note; restore "ten". |
| 21 | Low | Iterate repeats without end, or a test result is promoted without new approval. | Restore fields 9 and 10 and remove the FR-14 sentences. |
| 22 | Medium | Approval scope stays ambiguous between six items and 16 rows. | Remove the FR-5 and FR-13 inserts. |
| 23 | Low | Two ranges of #890-affected evidence. | Restore A's definition, field 3, FR-10 phrase and C-4. |
| 24 | Low | An empty review passes #733's gate. | Remove the appended paragraph. |
| 25 | Medium | Copied tests fail after an owner-adopted edit, or rubric tests get edited. | Remove the allowed-edit paragraph (the manifest column then has no rule; re-plan). |
| 26 | Medium | The debt escape or its residue stays in R-2, R-3 or field 6. | Restore A's C-5, the debt bullet, R-2, R-3 and field 6 (not advised: breaks the seed's #520 rule). |
| 27 | Low | A retire record carries a merge. | Remove the paragraph. |
| 28 | Medium | Gate G4 stays failed. | Remove the paragraph and restore field 4. |
| 29 | Low | Owner items not surfaced. | Remove the block and the item 2 sentence. |

## Plan self-review

Checked after drafting; the plan was fixed where a check failed, and the fixes are listed at the end.

1. **Coverage: all present.**
   - Points Variant B won: S-002 (Change 8), C-001 (3), C-006 (4), C-008 (5), X-001 (1), X-003 (2), A-001 (6), A-002 (7). All 8 present.
   - Points Variant C won: C-010 (9), C-011 (10), X-002 (11), X-004 (12), X-006 (13), A-005 (14), A-006 (15), A-007 (16). All 8 present.
   - Invariant amendments: INV-001 (17), 002 (18), 003 (19), 005 (20), 006 (21), 008 (22), 009 (23), 010 (24), 012 (25), 013 (26), 014 (27), 015 (28). All 12 present, each with the merge rule from `base-selection.md`: B's wording for INV-001, 005, 014 and 015; INV-006 keeps the re-approval sentence and drops "temporary checkout"; A's wording for INV-003, 008 and 009; the agreed text for INV-002, 010, 012 and 013.
   - Owner items: Change 29, four rows (OQ-9 to OQ-12), each with options and a recommendation.
   - Points Variant A won (C-002, C-003, C-004, C-005, C-007, C-012, C-013, X-005, X-007) and the TIE and NONE points (S-001, S-003, C-009, A-003, A-004) are in "Changes NOT Being Made"; A-003 and A-004 are recorded as closed by INV-015 and INV-005.
2. **Seed constraints: no change breaks one.**
   - Owner approval before any copy or command change: C-1 unchanged; C-2 widened (Change 2); FR-14 gains a committed snapshot, proof of approver and iterate-only scope (Changes 17, 19, 21); FR-16 runs only after approval; FR-17's cases are "proposed, never passed"; test edits under INV-012 ship only inside a post-approval change set; the iterate test runs from `.dev/` and places nothing in a C-2 location. No change authorizes a copy before approval.
   - Stoprule first, then ledger: FR-4 and C-3 keep the order (Change 1 renames only). Change 3 drops B's promotion order (C-004), not the decision order. Changes 12 and 26 can delay stoprule's promotion but do not reorder decisions.
   - #890 evidence rule: one definition (Change 23), the search check (Change 4), field 3 (Change 23), and C-4's structure-not-wins sentence.
   - #520: C-5 keeps "must not", adds non-endorsement (Change 11) and routes any conflict to the owner (Change 26). A search of the merged text for "named debt", "Debt is named", "convergence debt" and "declared exception" must find nothing.
   - #878: C-6 plus the gap rule (Change 9); FR-16's bullet runs the check under C-6; the front-matter fix is one of INV-012's three mechanical edits.
   - Frozen stoprule rubric: C-7 unchanged; the rubric is marked byte-identical (Change 5); INV-012 excludes rubric-controlled hunks and never edits rubric-hash tests (Change 25); rubric-bound hunks "stay as is" (Change 28).
3. **No two changes edit the same sentence in conflicting ways.** Shared targets and their owners:
   - FR-5: rename (1), slot 1 (14), slot 2 (24), slot 3 (22), acceptance clause (14).
   - FR-8: body phrase and acceptance (15), new paragraph and template field 4 (28).
   - FR-9: P-1 sentence (8), retire paragraph (27), acceptance clause (10).
   - FR-11: lead (1), field 3 (23), fields 9 and 10 (21), field 11 and "eleven" (20).
   - FR-12: sentences 1 and 2 (10), sentence 3 (13), acceptance (16).
   - FR-13: sentence 1 and acceptance line (5, which carries Change 3's clause), body slots 1 to 4 (6, 18, 25, 22), acceptance slot (17).
   - FR-14: body slots 1 to 3 (17, 19, 21).
   - C-5: inserted sentence (11), deleted clause and paragraph (26).
   - Template fields: 4 (28), 6 (26), 8 (8), 9 and 10 (1).
   - R-10: risk cell (1), mitigation cell (8).
   - FR-16's first bullet is written once (3); Change 18 only confirms it.
4. **One definition per term.** The outcome values and "kept, folded, aligned" are defined once (Change 1); "#890-affected evidence" once (Change 23), with Variant B's "#890-affected figure" used only as a label; "promotion" once (Change 18); "baseline commit" once (Change 18). Variant B's "baseline" (meaning the file) is not imported: Changes 3 and 8 reword it. The EXISTING flag (copy mode) and INV-008's purpose tag "an edit to an existing file" are two different row fields: `tests/recommend/test_routing_refresh.py` is EXISTING and could carry either purpose tag, so they do not define one thing twice.
5. **Exact wording.** Every amendment text matches `base-selection.md`, apart from these named exceptions: the Change 1 rename (INV-006: ITERATE and RETIRE; INV-014: RETIRE); the pointer retargets "C's FR-15" to "FR-17" (instructed by `base-selection.md`) and "INV-003" to "FR-14" (same principle); INV-008 split sentence by sentence between FR-5 and FR-13, plus one defining sentence; the INV-003 disclosure taken from round-3-B; the INV-006 owner note placed in field 10, because "field 8" is Variant B's numbering.
6. **Defects found by this review and fixed in the plan.**
   - R-2, R-3 and template field 6 still named the debt path that INV-013 deletes. Added to Change 26.
   - FR-10's "none in the excluded folders" depended on the old two-folder definition. Added to Change 23.
   - INV-008 put the stoprule-only phrase "the 16 rows" into the general manifest rule. Fixed by splitting by scope (Change 22).
   - The draft of X-006 put a pending retire record's contract in both the excluded and the undecided lists. Narrowed to "a contract from an iterate record" (Change 13); approval status is shown per entry by A-007 (Change 16).
   - Variant B's "every row with no allowed edits are marked byte-identical" contradicted INV-002 for EXISTING rows. Narrowed to NEW rows (Change 5).
   - "The seed's six decided items" and "the baseline commit" had no definition in Variant A. Defining sentences added (Changes 22 and 18).
   - P-3's undefined "six named values" sentence. Dropped (Change 8).
   - The INV-006 owner note cited "field 8" in Variant B's numbering. Moved to field 10 (Change 21).
7. **Residual items, not defects.** No variant gave risk probabilities (Risk criterion 1, NOT MET for all three), so the merge has nothing to borrow and none is invented. The repository facts restated here (archived test line 15 and line 167, `tests/skills/test_review_severity_rule.py:237-238`, `.dev/issues/877/issue-summary.md:46`) were re-read for this plan. Every other line number comes from the debate files and was not re-checked.

## Review Status

- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-11-28T22:43:22Z
