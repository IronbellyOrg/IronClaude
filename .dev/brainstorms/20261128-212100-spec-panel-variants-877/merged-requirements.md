<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant A -->
<!-- Merge date: 2026-11-28T22:51:41Z -->

# Specification: owner-reviewed decisions on the five spec-panel variants (issue 877)

<!-- Source: Base (original) -->
- Status: draft requirements, for owner review
- Date: 2026-11-28; baseline `origin/integration` at `44e877319`
- Owner and approver: Clay
- Notation: `<pkg>` stands for the repository's package folder name, so `src/<pkg>/` is the package source and `plugins/<pkg>/` its plugin mirror.

## 1. Purpose

<!-- Source: Base (original) -->
This specification says how the decision work on the five installed-only spec-panel variants (armb, diffgate, ledger, ponytail, stoprule) must be done, and what the findings document for the owner must contain. It does not make the decisions. It fixes the order, the evidence rules, the per-variant template, the test any "iterate" outcome must state, and the gate that keeps variant files out of distributable source until the owner approves.

The design goal is maintainability: every decision is written in one fixed shape, so the owner can compare the five side by side, a revisit can add to a record without rewriting it, and the #549 port plan and the later promotion plan can consume the results without re-reading the archives.

## 2. Scope and non-goals

<!-- Source: Base (original) -->
In scope: reading the in-repository archives of the five variants; comparing each with today's `src/<pkg>/commands/spec-panel.md`; one decision record per variant in a fixed order; one findings document holding the records, a cross-variant contract table, the #549 port list, promotion manifests, risks, open questions and an approval record.

Not in scope:

- Copying any variant file into `src/`, `tests/`, `docs/` or `plugins/`, or editing any command, skill or agent, before approval.
- Writing or running the #549 plan; changing the shared review code in `src/<pkg>/cli/review/`; correcting the #890 figures.
- Adding `## Unattended mode` to the stoprule command (that is #734).
- Recovering the installed files from the author's machine (open question OQ-5).
- Running any "iterate" test. This spec requires the test to be stated, not run.

## 3. Definitions

<!-- Source: Base (original) -->
- **Variant**: one of the five spec-panel commands from the 346 review-loop experiments, with the skill, script, agent, tests and fixtures it needs.
- **Today's spec-panel**: the 488-line command at `src/<pkg>/commands/spec-panel.md` at `44e877319`. Its review-loop area has `## Review Loop` (line 256), `## Review-loop prompts (hard gate)` (line 266) and `## Unattended mode` (line 453).
- **Base text**: the 472-line PR 427 text of 2026-11-08 that every variant was built on. It has neither the hard-gate nor the unattended section.
- **Archive**: the in-repository copies under `.dev/experiments/346-validation/phase5/final-bundle/`, mirrored under `.dev/research/346-review-loop-experiments/exp346/`.
- **Installed state**: the variant files on the author's machine. Not reachable here; nothing about them is verified.
- **Contract**: a named behaviour rule a variant adds, such as fail-closed parsing, model provenance, a sealed ledger, a frozen rubric, a computed verdict or a review cap. The research says contracts and invariants transfer; scripts do not.
<!-- Source: Variant B, Section 3 (Definitions), rows Outcome, Keep-and-commit, Fold, Retire, Iterate - merged per Change #1 -->
<!-- Source: Base (original, modified) - outcome values renamed so the two forms of align keep the seed's three values, per Change #1 -->
- **Outcome**: one value from the seed's closed set of three: align, retire or iterate. Keep-and-commit and fold are the two forms of the issue's "align", so each record names exactly one of keep-and-commit, fold, retire or iterate:
  - **keep-and-commit** (align): commit the variant as its own primitives (command plus its skill, script, agent and tests).
  - **fold** (align): the variant is not promoted as a command; named contracts fold into today's spec-panel or the shared review stack.
  - **retire**: port nothing; the `.dev/` archive is the record.
  - **iterate**: stays out of `src/` until a stated test shows it beats today's spec-panel; the record names the outcome that applies if the test fails or is not run by its deadline.
- **Kept, folded, aligned**: describe a variant or record whose outcome is keep-and-commit, fold, or either of those two, respectively.
<!-- Source: Base (original) -->
- **Shared finding model**: the review contracts `review-panel-resolution/1` and `review-ledger/1` in `src/<pkg>/cli/review/`, of which #520 names spec-panel a caller.
<!-- Source: Round 3 amendment INV-009 - merged per Change #23 -->
- **#890-affected evidence**: any figure in `.dev/eval-workspaces/tasklist-review-panel/`, or any figure derived from one. The same definition governs the evidence rule and FR-11 field 3. Because #890 has no record in the repository, a claim that a figure falls outside #890 is graded UNVERIFIED and supports no outcome.
<!-- Source: Base (original) -->
- **Evidence grade**: VERIFIED (checked in the repository, with path and line), UNVERIFIED (claimed, not checkable here) or UNDECIDABLE-BY-EVIDENCE (no evidence either way; the owner decides).
<!-- Source: Round 3 amendment INV-002 - merged per Change #18 -->
<!-- Source: Base (original, modified) - promotion keeps one meaning under the NEW and EXISTING row rule, per Change #18 -->
- **Promotion**: applying, after approval, the rows of a kept or aligned record's approved manifest (FR-13): copying NEW rows and making the reviewed edits of EXISTING rows.
- **Baseline commit**: `44e877319` on `origin/integration`, named in the header.

## 4. Transformation principles

<!-- Source: Variant B, Section 4 (Transformation principles) - merged per Change #8 -->
When two outcomes are both possible, these principles decide between them. Each decision names the principle it relied on.

- **P-1. Contracts move; scripts are kept whole or dropped.** The research says the pieces that can transfer are "contracts and invariants, not scripts" (report line 2934). A script is never cut down or merged in part.
- **P-2. Retire is free.** The archives already exist twice (`final-bundle/builds/` and the `exp346/` mirror), so retiring a variant needs no code and no deletion.
- **P-3. Prose before code.** If today's spec-panel already states a contract in prose, folding it means tightening that prose, not adding a script; FR-8 records whether a match is prose, executable enforcement, or both.
- **P-4. Copy, then check the hash; never retype.** Promoted NEW files are copied from the archive and their sha256 is checked; EXISTING files take a reviewed edit (FR-13). Only the edits that FR-13's allowed-edit rule names are made after the copy.
- **P-5. One variant per change set.** Each promotion can be reverted on its own and includes no unrelated clean-up.
- **P-6. Every iterate decision has an end.** It names a date and the outcome that applies if its test fails or is not run by then.

## 5. Functional requirements

<!-- Source: Base (original, modified) - section reference updated after the new section 4, per Change #8 -->
"Record" means the per-variant decision record of section 7.

<!-- Source: Base (original) -->
**FR-1. Archive anchoring.** Each record names the archive path, line count and command sha256 prefix: armb `00cab10e` (472 lines, `measurements/diffgate/reviews/instruments/commands/sc/spec-panel-armb.md`), diffgate `d144aa09` (481), ledger `4624c31f` (475), ponytail `6f561278` (483), stoprule `c3f7377b` (481), the last four under `builds/<variant>/source/`.
*Acceptance*: recomputing sha256 on each path gives the stated prefix; for the four builds the `exp346/` mirror gives the same hash.

<!-- Source: Variant B, Section FR-13 - merged per Change #7 -->
**FR-2. Installed-state disclosure.** Each record states in one line that the installed files and the issue's archive folder were not read, so every claim about the installed state is UNVERIFIED. The findings document also lists, as UNVERIFIED: that the installed files and the issue's archive match the repository archives byte for byte; the 17-of-17 match with the install hashes; any change made to the installed files after 2026-11-08; and the six missing control measurement files.
*Acceptance*: the line is in all five records; no installed-state claim is graded VERIFIED; the findings document lists at least these four UNVERIFIED items.

<!-- Source: Base (original) -->
**FR-3. One outcome per variant.** Each record has exactly one outcome from the closed set.
*Acceptance*: five records, five outcomes.

**FR-4. Order.** Records are written and presented as stoprule, ledger, then diffgate, ponytail and armb. The ledger record cites the stoprule record and says how its outcome relates to stoprule's ledger and the shared model. The last three do not wait for #549.
*Acceptance*: the document shows that order and the ledger record cites stoprule's.

<!-- Source: Base (original, modified) - outcome renamed per Change #1 -->
<!-- Source: Variant C, Section FR-8 - merged per Change #14 -->
<!-- Source: Round 3 amendment INV-010 - merged per Change #24 -->
<!-- Source: Round 3 amendment INV-008 - merged per Change #22 -->
**FR-5. Stoprule record.** The outcome is keep-and-commit. The record lists every file: command `spec-panel-stoprule.md`, skill `sc-spec-panel-stoprule-protocol`, `stoprule.py` (2,050 lines), `refs/rubric.md`, `refs/canaries.json`, agent `finding-grader.md`, two tests, fixtures, two design documents. Reason: #733 and #734 have no other computed verdict source, and #731 depends on it. It lists the fields #733's unattended gate reads: verdict PASS, sentinel `review=N/3`, confirmed 0, matching plan hash, `stoprule.py check` exit 0. It states that keeping `stoprule.py` is an exception to the research finding that scripts do not transfer, justified by those consumers. The record explains the effect on #733, #734 and #731, including why an ordinary reviewer-written verdict is not a substitute, and specifies compatibility checks for each gate field: verdict PASS, sentinel `review=N/3`, confirmed 0, matching plan hash and `stoprule.py check` exit 0. Cases at the cap and beyond it have distinct expected outcomes under the existing contract; this specification does not redefine that contract. Unknown consumer details are labelled, not invented. Empty or missing input is rejected and never reported as PASS with confirmed 0 (FR-17: 'Empty input shall be distinguished from a verified absence of findings'). A 'PASS with known debt' report is tested against its archived expected outcome (`test_stoprule_script.py:1272-1308`). Whether #733's gate accepts such a report is a decision asked of the owner, and the frozen rubric is not changed. The seed's six decided items (the owner's decided stoprule record, C-3) are the command `spec-panel-stoprule.md`, the skill `sc-spec-panel-stoprule-protocol`, `stoprule.py`, `refs/rubric.md`, `refs/canaries.json` and the agent `finding-grader.md`. The record reconciles the seed's six decided items with the 16 rows of `product-paths.txt`, tagging each row as one of the six, a test or fixture of one, a design document, or an edit to an existing file. The manifest lists every module the copied tests import from outside the 16 rows, with its state at the baseline commit, and does not promote it.
*Acceptance*: every file has an archive path and a target path; the full sha256 of `refs/rubric.md` is recorded; the five gate fields and the exception are stated; the proposed test matrix includes a valid report and rejection cases for a changed plan, inconsistent count, missing sentinel, failed check, and non-PASS verdict, and cases at the cap and beyond it.

<!-- Source: Base (original, modified) - outcome renamed per Change #1 -->
**FR-6. Ledger record.** The record compares the variant ledger (`review_ledger.py`, schema 1, profile `spec-panel`, grades CRITICAL/MAJOR/MINOR, its blocking rule, `CAP_REVIEWS = 3`) with `review-ledger/1` (rounds and rows with fingerprint, blocking, severity_max, status, anchor, span) in a field map: each variant field, its shared counterpart, or "no counterpart". It says whether the sealed-ledger and owner-counting-rule contracts can be carried by the shared model without a second review loop, and notes that the variant refuses `--unattended`. A keep-and-commit outcome must state why the shared model cannot carry its contracts.
*Acceptance*: the map covers every top-level field of the variant schema; a #520 statement is present; a keep-and-commit outcome carries its reason.

<!-- Source: Base (original, modified) - outcome renamed per Change #1 -->
<!-- Source: Round 3 amendment INV-005 - merged per Change #20 -->
**FR-7. Records for diffgate, ponytail, armb.** diffgate covers the computed re-review surface, fix map per hunk, held-count disclosure, and the installer rule that fixed its skill name. ponytail states its dependency on the outside plugin skill `ponytail:ponytail-review`; keep-and-commit or iterate must say how it runs from the repository alone. armb states that it differs from the base text only in `name:`; keep-and-commit must say what it adds beyond a second copy of that text. Because armb is the base text plus `name:`, armb rebased onto today's text under FR-11 field 11 equals today's command and has no contract left to test.
*Acceptance*: each item appears; each conditional statement appears whenever its outcome is chosen.

<!-- Source: Base (original, modified) - evidence and kind of match required, per Change #15 -->
<!-- Source: Variant C, Section template note - merged per Change #15 -->
<!-- Source: Round 3 amendment INV-015 - merged per Change #28 -->
**FR-8. Comparison with today's spec-panel.** Each record shows the section difference in the review-loop area, whether `--unattended` is accepted, and, per contract, whether today's command already carries it, and whether as prose, executable enforcement, or both. Each record carries a full diff of the variant's command against today's `spec-panel.md` at the baseline commit, built separately for each variant. Every hunk is classified rubric-bound (stays as is) or owner choice with the author's recommendation, with lines cited on both sides. The owner's answer is recorded for each hunk. For stoprule this includes line 320's 'minimum 6 input condition rows per guard' (an owner choice), its own GAP rule at line 335 (rubric-bound), and the hard-gate overlap: today's hard-gate hunk (base lines 256-262) overlaps lines that stoprule already replaced (archived test lines 54-61: `BULLETS_2_TO_6` over base lines 257-261 and `PRECEDENCE = 262`), so adopting it is a manual merge into rubric-bound bullets, not the application of a hunk. A record with an unclassified hunk cannot be approved.
*Acceptance*: one row per contract with yes, partial or no, and a line in today's command for every yes or partial. Each yes or partial ("already in today's command") requires an evidence reference and identification of whether the match is prose, executable enforcement, or both.

<!-- Source: Base (original, modified) - disposition check and principle pointer, per Changes #8, #10 and #27 -->
<!-- Source: Variant B, Section 4 - merged per Change #8 -->
<!-- Source: Round 3 amendment INV-014 - merged per Change #27 -->
**FR-9. Keep, merge or drop per contract.** Every pair of variant and contract has exactly one disposition: keep (with the variant), merge (naming the destination: today's spec-panel or a shared contract) or drop. At least these contracts are covered: owner counting-rule metrics, held-count disclosure, fail-closed parsing, model provenance, fix map per hunk, computed re-review surface, sealed ledger, review cap, frozen rubric, independent confirmation of blocking findings, computed verdict, fix audit. No script has the disposition merge (P-1), and a merge into today's spec-panel follows P-3. A retire record marks no component keep or merge. A contract that must survive moves the variant to align (fold). A contract that also lives in a kept variant is marked drop here, because the kept record carries it. An explanation is evidence, not approval.
*Acceptance*: no pair missing or doubled; every merge names its destination; no component action contradicts its variant's outcome.

<!-- Source: Base (original, modified) - acceptance extended per Changes #4 and #23 -->
<!-- Source: Variant B, Section FR-5 - merged per Change #4 -->
**FR-10. Evidence rules.** Every claim carries a grade; VERIFIED claims cite path and line. No #890-affected figure supports any outcome; such figures appear only in a list of excluded evidence. Outside research (self-review without an outside signal does not reliably help; debate does not beat voting at equal budget; judges carry position and verbosity bias; caps of 3 to 4 rounds are common) supports design judgment only, never a measured win. Any claim that a variant beats today's spec-panel also cites the phase-5 result "Convergence not proven; no validated winner" (`.dev/experiments/346-validation/phase5/FINAL-REPORT.md:42`) and research row Q-38 (UNDECIDABLE-BY-EVIDENCE), and says why the claim still holds.
*Acceptance*: an evidence index lists every source, none that is #890-affected evidence; every superiority claim carries both citations. Each citation of `.dev/eval-workspaces/tasklist-review-panel/` is labelled #890-affected and supports no outcome. A reviewer can open every cited path at `44e877319` or later.

<!-- Source: Base (original, modified) - outcome renamed per Change #1; field 3 per Change #23 -->
<!-- Source: Round 3 amendment INV-006 - merged per Change #21 -->
<!-- Source: Round 3 amendment INV-005 - merged per Change #20 -->
**FR-11. Stated test for iterate.** Every iterate record states a test whose fields are all fixed before any run:
1. Hypothesis, one sentence.
2. Comparator: today's spec-panel at a named commit.
3. Corpus: a fixed list of spec inputs by path, none from `.dev/eval-workspaces/tasklist-review-panel/` or derived from a figure there (#890-affected evidence, section 3), and none from the variant's own fixtures.
4. Metric: computed by a script from run output, not from a reviewer-typed verdict; it counts real findings lost as well as false findings removed, since a verifier pass can cut both.
5. Threshold: the margin the variant must beat.
6. Budget parity: same reviewer count, round cap and model tier on both arms.
7. Repeats and variance handling.
8. Fail-closed rule: unparseable output counts as a failed run, not zero findings.
9. Default outcome on failure, an inconclusive result or a missed deadline: retire, never another iterate.
10. Who runs it, how it runs the variant without installing it in a location C-2 names, and the deadline. Whether a variant can run as a command without being installed in a C-2 location is UNVERIFIED; if the runner cannot show how, the experiment is unavailable, not passed.
11. Variant-arm base: the variant arm is today's `spec-panel.md` at the comparator commit plus only the variant's own contract hunks. A comparison whose arms differ in any other hunk is reported as confounded and cannot change the outcome.

*Acceptance*: all eleven fields filled; threshold and corpus dated before the first run.

<!-- Source: Variant C, Section FR-16 - merged per Changes #10 and #13 -->
<!-- Source: Variant C, Section FR-16 acceptance - merged per Change #16 -->
**FR-12. Port list for #549.** The port list sorts every FR-9 contract into three lists: contracts proposed for porting, contracts excluded because their variants are retired, and undecided contracts. Each entry names the contract, its source variant and that variant's outcome. A contract from a retired variant is in the excluded list unless a keep-and-commit or fold record carries it. The stoprule cap and ledger's sealed ledger are each placed explicitly in one of the three lists, without assuming either whole script transfers. A contract from an iterate record is in the undecided list.
*Acceptance*: every FR-9 contract appears in exactly one of the three lists; no contract from a retired variant is in the proposed list unless a keep-and-commit or fold record carries it. Every contract in the handoff links to a decision record and approval status. Pending or retired items cannot appear as unconditional implementation instructions.

<!-- Source: Variant B, Section FR-10 - merged per Change #5 -->
<!-- Source: Variant B, Section FR-10 - merged per Change #6 -->
<!-- Source: Round 3 amendment INV-002 - merged per Change #18 -->
<!-- Source: Round 3 amendment INV-012 - merged per Change #25 -->
<!-- Source: Round 3 amendment INV-008 - merged per Change #22 -->
<!-- Source: Round 3 amendment INV-001 - merged per Change #17 -->
**FR-13. Promotion manifest.** Each keep-and-commit or fold record has a manifest (P-4). A keep-and-commit manifest's rows are taken from the build's `product-paths.txt`, not written from memory. Each row gives: archive source path, full source sha256, target path, whether the copy must be byte-identical, the edits allowed after the copy (the allowed-edit rule below), tests to add, plugin mirror target, primitive lookups to rewrite to installed paths, the installer skill-name check, and the #878 front-matter check. It states that promotion runs through a written implementation plan, since it touches more than one source file; the manifest is that plan's input, not work done now. A row whose archive source file is missing stays on the manifest with its source sha256 marked "missing", so the gap is visible to the owner; such a row cannot be filled in and is not promoted. Each manifest row is flagged NEW (no file at the target path at the baseline commit) or EXISTING. A NEW row is copied byte-identical and its hash checked. An EXISTING row is never copied: the archive's change to that file is applied again as a reviewed edit and recorded on the row. `docs/designs/spec-panel-review-loop.md` and `tests/recommend/test_routing_refresh.py` are EXISTING. Design-document rows go where the owner's OQ-8 answer puts them, and the promotion plan's edit scope names `docs/` for those rows only. Allowed edits after the copy are the three mechanical ones (#878 front matter, package-root path rewrites, `name:`) plus each base-text hunk that the owner's OQ-1 answer adopts, named by hunk, excluding any hunk that changes a rule the frozen rubric controls (C-7). Each allowed command edit ships in the same change set as the matching edit to the copied test expectations (`test_spec_panel_stoprule.py:193-201`, the no-unattended and no-drift assertions), named on the manifest. Tests that pin the rubric hash are never edited. #734 owns `## Unattended mode` and its test edits. Approval covers manifest rows by path, and an unlisted row is not promoted. An installed-file hash match vouches for installed files only. A variant with no `product-paths.txt` (armb) lists its one command file as its whole inventory.
*Acceptance*: A manifest exists for every keep-and-commit or fold record. The commit that adds the findings document changes nothing under `src/`, `tests/`, `docs/` or `plugins/`, and nothing in the sync-dev output folder or the installed command folder. The stoprule rubric and every NEW row with no allowed edits are marked byte-identical. Before the copy, each source's sha256 is compared with the value in the approved commit's manifest. After the copy, each byte-identical target's sha256 equals its source's.

<!-- Source: Base (original) -->
<!-- Source: Round 3 amendment INV-001 - merged per Change #17 -->
<!-- Source: Round 3 amendment INV-003 - merged per Change #19 -->
<!-- Source: Round 3 amendment INV-006 - merged per Change #21 -->
**FR-14. Approval record.** The document ends with status (pending, approved, approved with amendments, rejected), date, per-variant amendments and the commit approved. Promotion starts only on approval, and only for the records it covers. The findings document is committed before it is presented. The approval record names that commit. Any later change to a record's text (other than filling in its approval entry), to a manifest row, or to an archived source the record names returns that record to pending until the owner approves the new commit. A revision-log entry never carries approval forward. If today's `spec-panel.md` changes before promotion, the record's FR-8 diff is rebuilt, and the record returns to pending only if a hunk is new or changed. Status becomes approved, approved with amendments or rejected only with a link to Clay's own act, such as his comment, review or commit on `IronbellyOrg/IronClaude` or a quoted, dated message with its source, that names the findings commit. The findings author never sets that status alone. Publication, silence, a passed deadline or an earlier experiment is never approval. A link proves which account acted, not who was typing. That limit is tolerable because this workflow has no stronger proof available. Approving an iterate record authorizes only its stated test. The test runs from the `.dev/` archive and places nothing under `src/`, `tests/`, `docs/` or `plugins/` (C-2). A passing test changes the outcome through a revision-log entry, and the revised record needs a new approval before any promotion.
*Acceptance*: status is pending when first presented; no promotion commit predates the approval.

<!-- Source: Base (original) -->
**FR-15. Pull request record.** After approval, the decision table (variant, outcome, one-line reason, approval date) is copied into the pull request body.
*Acceptance*: five rows matching the approved document.

<!-- Source: Variant B, Section FR-15 (with Variant C, Section FR-15 cases) - merged per Change #3 -->
**FR-16. Promotion change sets.** The written implementation plan of FR-13 promotes each approved record as its own change set, one variant per change set (P-5). Each change set:
- edits only the targets on the approved manifest;
- runs `make sync-dev`, then `make verify-sync` (C-8);
- adds the variant's tests, including the FR-5 consumer cases and the FR-17 cases;
- runs the #878 front-matter check under C-6.

*Acceptance*: `make verify-sync` passes, the variant's tests pass under `uv run pytest`, and nothing in the sync-dev output folder is staged. Reverting the change set restores every file it touched byte-identical to its state before the change set.

<!-- Source: Variant C, Section FR-15 and Test surface and regression priorities - merged per Change #3 -->
**FR-17. Proposed behaviour cases.** Each keep-and-commit or fold record lists the behaviour cases its promotion must add as tests, in a case table with four columns: input condition, expected observable result, failure signal, and affected contract. Where they apply, the cases cover missing, malformed, stale, duplicated, contradictory and out-of-order evidence. Empty input shall be distinguished from a verified absence of findings. For the variants below, a keep-and-commit or fold record includes at least these rows:
- changed-surface review (diffgate): no change, an empty diff, omitted context, an edit spanning a section boundary, and an incorrect fix mapping;
- fix auditing (ponytail): an invalid zero result, a missing outside dependency, and a fix whose stated necessity disagrees with its observed effect;
- finding accounting (ledger): duplicate identity, changed severity, a finding repeated across rounds, an unresolved blocking finding hidden by aggregation, and a sealed record changed after acceptance; equal counts with different underlying findings do not show compatibility;
- a fold into today's spec-panel: its hard-gate and unattended behaviour survive, not only their headings. For a keep-and-commit command, these cases follow the owner's OQ-1 answer.

Stoprule's consumer cases are in FR-5. The cases are requirements for the promotion plan: none is written as a test or run before approval (C-2), and the findings document marks each one proposed, never passed.
*Acceptance*: every row names its input, expected result, failure signal and contract, and maps to a test that the FR-16 change set adds and runs under `uv run pytest`; the findings document reports no case as passed.

## 6. Constraints

<!-- Source: Base (original, modified) - section reference updated after the new section 4, per Change #8 -->
- **C-1. Owner approval gate.** The owner instruction of 28 Nov 2026 binds: findings first. Nothing in section 5 authorizes promotion.
<!-- Source: Variant B, Section 6 C-2 - merged per Change #2 -->
- **C-2. No copy or command change before approval.** Nothing is copied and no command is changed until FR-14 shows approval. This covers `src/`, `tests/`, `docs/` and `plugins/`; today's `spec-panel.md` and its plugin mirror; the installed copies; any new `spec-panel-*` command; the sync-dev output folder; and the installed command folder. Writing the findings document under `.dev/` is allowed.
<!-- Source: Base (original, modified) - outcome renamed per Change #1 -->
- **C-3. Fixed order.** Stoprule first, recorded as keep-and-commit; ledger second; then diffgate, ponytail and armb without waiting for #549.
<!-- Source: Base (original, modified) - owner note appended per Change #23 -->
<!-- Source: Round 3 amendment INV-009 - merged per Change #23 -->
- **C-4. #890 exclusion.** Cite only figures #890 does not touch; the named yardstick cannot support any outcome. Where no such figures exist, decisions rest on structure and dependencies, not on measured wins. Until #890 is recorded in the repository, the named yardstick contributes nothing.
<!-- Source: Variant C, Section FR-11 - merged per Change #11 -->
<!-- Source: Round 3 amendment INV-013 - merged per Change #26 -->
- **C-5. One shared finding model (#520).** A kept variant must not become a second review loop outside the shared model. The findings must not endorse a second independent review loop. A kept or aligned variant with its own ledger or schema states its mapping to `review-ledger/1` and `review-panel-resolution/1`. A kept or aligned variant whose ledger or report does not map to `review-ledger/1` and `review-panel-resolution/1` is listed under 'Decisions asked of the owner' as a '#520 conflict, decision asked of the owner'. It is never called compliant and never endorsed, and its promotion is blocked until the owner gives an explicit instruction, proved as in FR-14. The findings are complete with the blocker recorded. If he accepts the conflict, the record names an owner and an end condition.
<!-- Source: Variant C, Section FR-18 and FR-15 - merged per Change #9 -->
- **C-6. Front-matter check (#878).** Whichever of #877 and #878 merges second runs the check over the other's command files; every promoted command has correct opening and closing `---` lines. An unavailable checker is a reported verification gap, not a recorded pass. Unsupported output or failed validation never counts as a clean pass.
<!-- Source: Base (original) -->
- **C-7. Frozen stoprule rubric.** `refs/rubric.md` (B1 to B3) is copied byte-identical; any change is a new rubric version.
- **C-8. Rules for promoted primitives.** Edit only under `src/<pkg>/`, then `make sync-dev` and `make verify-sync`. Never stage the local development mirror that `make sync-dev` writes. No hardcoded `src/<pkg>/` path in an installed primitive; look primitives up through the installed path and the project copy (dual surface). Keep `plugins/<pkg>/` in step; it is already out of step for `spec-panel.md` (38,258 against 40,197 bytes). Name skills so the installer rule `_has_corresponding_command` (strips `sc-`, skips a skill matching a command file) does not skip them.
<!-- Source: Variant C, Section FR-9 - merged per Change #12 -->
- **C-9. Stoprule consumers.** Retiring stoprule voids #734, and #733's gate reads a stoprule report. #734 owns adding `## Unattended mode` to the stoprule command. Stoprule is not promoted until the owner has answered OQ-1. Ownership of the hard-gate merge and of the unattended addition is recorded before promotion.

## 7. Per-variant decision template

<!-- Source: Base (original) -->
Every record uses these twelve fields in order. A field that does not apply says "n/a" and why.

1. **Identity and anchor**: name, archive path, lines, sha256 prefix, mirror match (FR-1); installed-state line (FR-2).
2. **What it does**: at most five sentences: the section added or replaced in the review-loop area, companion skill, script and agent, flags.
3. **Dependencies and consumers**: companion files with line counts, outside dependencies, open issues that read its output.
<!-- Source: Round 3 amendment INV-015 - merged per Change #28 (also carries the enforcement field of Change #15) -->
4. **Comparison with today's spec-panel**: the full diff with each hunk classified, section difference, missing hard-gate and unattended sections, and contracts already carried, as prose, executable enforcement or both (FR-8).
<!-- Source: Base (original) -->
5. **Contract dispositions**: pointers to rows of the cross-variant table (FR-9).
<!-- Source: Base (original, modified) - debt path removed per Change #26 -->
6. **Shared-model position**: own ledger or schema, mapping, or #520 conflict (C-5).
<!-- Source: Base (original) -->
7. **Evidence**: claims by grade (FR-10).
<!-- Source: Base (original, modified) - principle citation added per Change #8 -->
8. **Outcome and reason**: one outcome and the principle (P-1 to P-6) it rests on; a reason of at most three sentences citing field 7.
<!-- Source: Base (original, modified) - outcome renamed per Change #1 -->
9. **Stated test**: the FR-11 fields for iterate, else "n/a".
10. **Promotion manifest**: link for keep-and-commit or fold, else "n/a".
<!-- Source: Base (original) -->
11. **Open items**: what stays undecided, with owner.
12. **Revision log**: dated entries; a later revisit appends and never rewrites earlier fields.

## 8. Findings document structure

<!-- Source: Base (original, modified) - section references updated after the new section 4, per Change #8 -->
One Markdown file under `.dev/issues/877/`, with these sections in order:

1. **Summary for the owner**: decision table (variant, outcome, one-line reason, files to promote) and what approval authorizes.
<!-- Source: Base (original, modified) - owner items surfaced per Change #29 -->
2. **Decisions asked of the owner**: each owner call with options and the author's recommendation. It includes OQ-9 to OQ-12 and every #520 conflict (C-5).
<!-- Source: Base (original, modified) - section references updated per Change #8 -->
3. **Evidence base and limits**: archive anchors, installed-state disclosure, excluded #890 evidence, "no validated winner" status.
4. **Today's spec-panel baseline**: review-loop sections with lines; what the base text lacks.
5. **Decision records**: stoprule, ledger, diffgate, ponytail, armb (section 7 template).
6. **Cross-variant contract table and #549 port list** (FR-9, FR-12).
7. **Shared finding model position**: one table across the five (C-5).
8. **Promotion manifests** (FR-13).
9. **Risks**: section 10 below, updated with what the work found.
10. **Open questions and owners**: section 11 below, updated.
11. **Approval record** (FR-14).
12. **Evidence index**: every source cited, with path and line.

## 9. Maintainability and extension rules

<!-- Source: Base (original) -->
- **Stable names.** Variant names never change. Contract labels reuse the research's labels where given (for example c3 fail-closed parsing, c4 model provenance); new labels only for unlabelled contracts; never renumbered.
- **One place per fact.** The cross-variant contract table is the single source for dispositions; records point to its rows, so a change is made once.
<!-- Source: Base (original, modified) - outcome renamed per Change #1 -->
- **Append-only after approval.** Approved records change only through a dated revision entry. A failed or expired iterate test appends an entry moving the outcome to its stated default.
<!-- Source: Base (original) -->
- **The manifest is the hand-off.** The promotion plan consumes the manifest as written. A file the manifest lacks means amending and re-approving the manifest first.
- **The template is the extension point.** Another variant, or a second look at one of these, adds one record and one row per cross-variant table; no other section changes shape.
<!-- Source: Variant C, Section FR-18 and FR-15 - merged per Change #9 -->
- **Guards travel with promoted files.** A kept rubric gets a test pinning its sha256; a kept command passes the #878 check; a kept skill name is checked against the installer rule. These guards are tests in the promotion plan, so the rules outlive their authors. The C-6 rule on unavailable checkers and failed validation applies to each of these guards.

## 10. Risks

<!-- Source: Base (original, modified) - R-2, R-3 and R-10 changed per Changes #1, #8 and #26; R-8 and R-9 per Changes #1 and #8 -->
| ID | Risk | Effect | Mitigation |
|---|---|---|---|
| R-1 | Installed files differ from the archive. | A decision rests on the wrong text. | FR-2 disclosure; hash comparison once a readable copy exists (OQ-5). |
| R-2 | Keeping `stoprule.py` goes against "scripts do not transfer". | A 2,050-line script maintained apart from `cli/review`. | FR-5 states the exception and consumers; C-5 records any #520 conflict under Decisions asked of the owner. |
| R-3 | Stoprule and ledger keep ledgers shaped unlike `review-ledger/1`. | A second review loop, against #520. | FR-6 field map; C-5 mapping or a #520 conflict asked of the owner. |
| R-4 | The base text predates today's spec-panel. | Merging the hard gate and `## Unattended mode` collides with #734. | OQ-1 settles who merges what, in which order. |
| R-5 | #877 and #878 merge in an unplanned order. | A command fails the front-matter check. | C-6; the manifest lists the check. |
| R-6 | Weak measured evidence is presented as a win. | Approval on false confidence. | FR-10 forces the "no validated winner" and Q-38 citations. |
| R-7 | The plugin mirror is already out of step. | Promotion widens the drift. | C-8; the manifest lists mirror targets. |
| R-8 | ponytail needs an outside plugin skill. | Not runnable from the repository alone. | FR-7 condition on keep-and-commit or iterate. |
| R-9 | A formatter or line-ending change alters the frozen rubric. | Stoprule verdicts silently change meaning. | C-7; sha256 pinning test (section 9). |
| R-10 | Iterate tests never run. | Variants stay undecided. | FR-11 deadline and default outcome (P-6). |

## 11. Open questions and owners

<!-- Source: Base (original, modified) - OQ-3 and OQ-4 outcome names changed per Change #1 -->
| ID | Question | Owner | Needed by |
|---|---|---|---|
| OQ-1 | Does the promoted stoprule command need today's `## Review-loop prompts (hard gate)` merged in, and does that merge belong to the #877 promotion or to #734's unattended work? | Clay decides; #734 implements the unattended part | Stoprule manifest approval |
| OQ-2 | Can ledger's sealed-ledger and owner-counting-rule contracts fold into the shared model, or does ledger stay a variant? | Clay, on the FR-6 field map | Ledger record approval |
| OQ-3 | For diffgate, ponytail and armb, is retire enough, or do fail-closed parsing and model provenance (the two contracts with incident evidence) justify fold into the core? | Clay | Approval of those records |
| OQ-4 | What stated test would show an iterated variant beats today's spec-panel without #890 figures? | Findings author proposes per FR-11; Clay approves | Any iterate approval |
| OQ-5 | Who supplies a readable copy of the installed files, given the issue's archive folder is unreachable? | Issue author (holder of the machine); Clay decides whether it is needed before approval | Closing R-1 |
| OQ-6 | Who runs the #878 check over the other issue's command files? | Author of whichever of #877 and #878 merges second | That merge |
| OQ-7 | When and how does stoprule's ledger converge with `review-ledger/1`? | #549 plan owner | Named in the #549 plan |
| OQ-8 | Do the stoprule design documents land in `docs/` or stay in `.dev/`? | Clay, on the stoprule manifest | Stoprule manifest approval |

<!-- Source: Base (original, modified) - owner-level items left open by the debate added per Change #29 -->
**Open questions for the owner.** These four came out of the review of this specification, and no requirement settles them. Each has options and the author's recommendation. A recommendation is not a default: nothing applies until the owner answers.

| ID | Question | Options | Recommendation | Owner | Needed by |
|---|---|---|---|---|---|
| OQ-9 | Known-debt authorization under the #520 conflict: does #733's gate accept a stoprule "PASS with known debt" report (FR-5), and, if stoprule's report does not map to the shared model, does the owner accept that #520 conflict (C-5)? | (a) The gate accepts such a report, and the owner accepts the conflict with an owner and an end condition. (b) The gate rejects such a report, and the owner accepts the conflict with an owner and an end condition. (c) No ruling yet: no consumer compatibility is claimed for that report, and stoprule's promotion stays blocked. | (b). A known-debt PASS is not evidence of zero total findings, and a false clean verdict that lets unattended work run on the wrong plan is the costliest failure. Accepting the conflict, with the #549 plan owner as its owner and "stoprule's report maps to `review-ledger/1`" (OQ-7) as its end condition, keeps the decided keep-and-commit for stoprule, which #733 and #734 need. | Clay; the owner of #733 for the gate side | Stoprule record approval |
| OQ-10 | How is today's hard-gate text merged into a promoted stoprule command (follows OQ-1)? Today's hard-gate hunk overlaps bullets stoprule already replaced, so it is a manual merge into rubric-bound text, not the application of a hunk (FR-8). | (a) A manual merge in #877's promotion change set, with the matching copied-test edits named on the manifest (FR-13 allowed edits), leaving `## Unattended mode` to #734. (b) Promote the archive copy byte-identical and do the merge in #734's edit. (c) Record the merge as a blocked owner choice wherever it would change behaviour the rubric controls. | Decide hunk by hunk from the stoprule record's FR-8 diff: (a) for hunks that change no rubric-controlled rule, (c) for any that do. (b) understates the work: the overlap is with stoprule's own bullets, and editing the fixture instead of the test code fails, because the fixture is pinned by its sha256 and a 472-line count and the allowed-edit line numbers are hard-coded in the copied test. | Clay; #734 implements the unattended part | Stoprule manifest approval |
| OQ-11 | Does #877 merge before #734? | (a) Yes: C-9 gains the sentence "#877 merges before #734." (b) Record only the prerequisite: #734 edits the promoted stoprule command, so that command must exist first; no merge order is set. | (a). `.dev/issues/877/issue-summary.md:46` says "#877 comes first, then #734", and #734 cannot edit a command that is not yet promoted; (b) leads to the same order without stating it. | Clay | Stoprule manifest approval |
| OQ-12 | Do the copied stoprule tests pass at today's HEAD? UNVERIFIED: nobody has run them. The archived `test_spec_panel_stoprule.py` imports `AT_CAP_CLAUSES` and `CANONICAL_CAP_TEXT` (line 15) from `tests/skills/test_review_severity_rule.py`, where both are defined at lines 237-238, and line 167 asserts the command contains them, so a change to either value would fail the copied test. | (a) Leave it UNVERIFIED; the FR-16 change set runs `uv run pytest` first, and a failure stops that promotion and returns the record to the owner. (b) Before approval, compare by reading the two constants at HEAD with the archived command's text, and record the result with path and line. (c) Run the archived tests before approval. | (b), then (a). A read-only comparison touches nothing outside `.dev/` and narrows the risk before approval; the real run stays in the FR-16 change set. (c) only if it can run without placing any file in a location C-2 names, which is UNVERIFIED. | Findings author; Clay decides whether (b) is needed before approval | Stoprule manifest approval |
