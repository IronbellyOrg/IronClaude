# Specification: owner-reviewed decisions on the five spec-panel variants (issue 877)

- Status: draft requirements, for owner review
- Date: 2026-11-28; baseline `origin/integration` at `44e877319`
- Owner and approver: Clay
- Notation: `<pkg>` stands for the repository's package folder name, so `src/<pkg>/` is the package source and `plugins/<pkg>/` its plugin mirror.

## 1. Purpose

This specification says how the decision work on the five installed-only spec-panel variants (armb, diffgate, ledger, ponytail, stoprule) must be done, and what the findings document for the owner must contain. It does not make the decisions. It fixes the order, the evidence rules, the per-variant template, the test any "iterate" outcome must state, and the gate that keeps variant files out of distributable source until the owner approves.

The design goal is maintainability: every decision is written in one fixed shape, so the owner can compare the five side by side, a revisit can add to a record without rewriting it, and the #549 port plan and the later promotion plan can consume the results without re-reading the archives.

## 2. Scope and non-goals

In scope: reading the in-repository archives of the five variants; comparing each with today's `src/<pkg>/commands/spec-panel.md`; one decision record per variant in a fixed order; one findings document holding the records, a cross-variant contract table, the #549 port list, promotion manifests, risks, open questions and an approval record.

Not in scope:

- Copying any variant file into `src/`, `tests/`, `docs/` or `plugins/`, or editing any command, skill or agent, before approval.
- Writing or running the #549 plan; changing the shared review code in `src/<pkg>/cli/review/`; correcting the #890 figures.
- Adding `## Unattended mode` to the stoprule command (that is #734).
- Recovering the installed files from the author's machine (open question OQ-5).
- Running any "iterate" test. This spec requires the test to be stated, not run.

## 3. Definitions

- **Variant**: one of the five spec-panel commands from the 346 review-loop experiments, with the skill, script, agent, tests and fixtures it needs.
- **Today's spec-panel**: the 488-line command at `src/<pkg>/commands/spec-panel.md` at `44e877319`. Its review-loop area has `## Review Loop` (line 256), `## Review-loop prompts (hard gate)` (line 266) and `## Unattended mode` (line 453).
- **Base text**: the 472-line PR 427 text of 2026-11-08 that every variant was built on. It has neither the hard-gate nor the unattended section.
- **Archive**: the in-repository copies under `.dev/experiments/346-validation/phase5/final-bundle/`, mirrored under `.dev/research/346-review-loop-experiments/exp346/`.
- **Installed state**: the variant files on the author's machine. Not reachable here; nothing about them is verified.
- **Contract**: a named behaviour rule a variant adds, such as fail-closed parsing, model provenance, a sealed ledger, a frozen rubric, a computed verdict or a review cap. The research says contracts and invariants transfer; scripts do not.
- **Outcome**: one value from a closed set:
  - **KEEP**: commit the variant as its own primitives (command plus its skill, script, agent and tests).
  - **ALIGN**: retire the variant as a command and fold named contracts into today's spec-panel or the shared review stack.
  - **RETIRE**: port nothing; the `.dev/` archive is the record.
  - **ITERATE**: stays out of `src/` until a stated test shows it beats today's spec-panel; the record names the outcome that applies if the test fails or is not run by its deadline.
- **Shared finding model**: the review contracts `review-panel-resolution/1` and `review-ledger/1` in `src/<pkg>/cli/review/`, of which #520 names spec-panel a caller.
- **#890-affected evidence**: any figure from `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/` or `.../20261116-holdout/` (the Recipe Ledger hold-out result).
- **Evidence grade**: VERIFIED (checked in the repository, with path and line), UNVERIFIED (claimed, not checkable here) or UNDECIDABLE-BY-EVIDENCE (no evidence either way; the owner decides).
- **Promotion**: copying a kept or aligned artifact into `src/<pkg>/` after approval.

## 4. Functional requirements

"Record" means the per-variant decision record of section 6.

**FR-1. Archive anchoring.** Each record names the archive path, line count and command sha256 prefix: armb `00cab10e` (472 lines, `measurements/diffgate/reviews/instruments/commands/sc/spec-panel-armb.md`), diffgate `d144aa09` (481), ledger `4624c31f` (475), ponytail `6f561278` (483), stoprule `c3f7377b` (481), the last four under `builds/<variant>/source/`.
*Acceptance*: recomputing sha256 on each path gives the stated prefix; for the four builds the `exp346/` mirror gives the same hash.

**FR-2. Installed-state disclosure.** Each record states in one line that the installed files and the issue's archive folder were not read, so every claim about the installed state is UNVERIFIED.
*Acceptance*: the line is in all five records; no installed-state claim is graded VERIFIED.

**FR-3. One outcome per variant.** Each record has exactly one outcome from the closed set.
*Acceptance*: five records, five outcomes.

**FR-4. Order.** Records are written and presented as stoprule, ledger, then diffgate, ponytail and armb. The ledger record cites the stoprule record and says how its outcome relates to stoprule's ledger and the shared model. The last three do not wait for #549.
*Acceptance*: the document shows that order and the ledger record cites stoprule's.

**FR-5. Stoprule record.** The outcome is KEEP ("keep and commit"). The record lists every file: command `spec-panel-stoprule.md`, skill `sc-spec-panel-stoprule-protocol`, `stoprule.py` (2,050 lines), `refs/rubric.md`, `refs/canaries.json`, agent `finding-grader.md`, two tests, fixtures, two design documents. Reason: #733 and #734 have no other computed verdict source, and #731 depends on it. It lists the fields #733's unattended gate reads: verdict PASS, sentinel `review=N/3`, confirmed 0, matching plan hash, `stoprule.py check` exit 0. It states that keeping `stoprule.py` is an exception to the research finding that scripts do not transfer, justified by those consumers.
*Acceptance*: every file has an archive path and a target path; the full sha256 of `refs/rubric.md` is recorded; the five gate fields and the exception are stated.

**FR-6. Ledger record.** The record compares the variant ledger (`review_ledger.py`, schema 1, profile `spec-panel`, grades CRITICAL/MAJOR/MINOR, its blocking rule, `CAP_REVIEWS = 3`) with `review-ledger/1` (rounds and rows with fingerprint, blocking, severity_max, status, anchor, span) in a field map: each variant field, its shared counterpart, or "no counterpart". It says whether the sealed-ledger and owner-counting-rule contracts can be carried by the shared model without a second review loop, and notes that the variant refuses `--unattended`. A KEEP outcome must state why the shared model cannot carry its contracts.
*Acceptance*: the map covers every top-level field of the variant schema; a #520 statement is present; a KEEP carries its reason.

**FR-7. Records for diffgate, ponytail, armb.** diffgate covers the computed re-review surface, fix map per hunk, held-count disclosure, and the installer rule that fixed its skill name. ponytail states its dependency on the outside plugin skill `ponytail:ponytail-review`; KEEP or ITERATE must say how it runs from the repository alone. armb states that it differs from the base text only in `name:`; KEEP must say what it adds beyond a second copy of that text.
*Acceptance*: each item appears; each conditional statement appears whenever its outcome is chosen.

**FR-8. Comparison with today's spec-panel.** Each record shows the section difference in the review-loop area, whether `--unattended` is accepted, and, per contract, whether today's command already carries it as prose.
*Acceptance*: one row per contract with yes, partial or no, and a line in today's command for every yes or partial.

**FR-9. Keep, merge or drop per contract.** Every pair of variant and contract has exactly one disposition: keep (with the variant), merge (naming the destination: today's spec-panel or a shared contract) or drop. At least these contracts are covered: owner counting-rule metrics, held-count disclosure, fail-closed parsing, model provenance, fix map per hunk, computed re-review surface, sealed ledger, review cap, frozen rubric, independent confirmation of blocking findings, computed verdict, fix audit.
*Acceptance*: no pair missing or doubled; every merge names its destination.

**FR-10. Evidence rules.** Every claim carries a grade; VERIFIED claims cite path and line. No #890-affected figure supports any outcome; such figures appear only in a list of excluded evidence. Outside research (self-review without an outside signal does not reliably help; debate does not beat voting at equal budget; judges carry position and verbosity bias; caps of 3 to 4 rounds are common) supports design judgment only, never a measured win. Any claim that a variant beats today's spec-panel also cites the phase-5 result "Convergence not proven; no validated winner" (`.dev/experiments/346-validation/phase5/FINAL-REPORT.md:42`) and research row Q-38 (UNDECIDABLE-BY-EVIDENCE), and says why the claim still holds.
*Acceptance*: an evidence index lists every source, none in the excluded folders; every superiority claim carries both citations.

**FR-11. Stated test for ITERATE.** Every ITERATE record states a test whose fields are all fixed before any run:
1. Hypothesis, one sentence.
2. Comparator: today's spec-panel at a named commit.
3. Corpus: a fixed list of spec inputs by path, none from #890-affected folders or the variant's own fixtures.
4. Metric: computed by a script from run output, not from a reviewer-typed verdict; it counts real findings lost as well as false findings removed, since a verifier pass can cut both.
5. Threshold: the margin the variant must beat.
6. Budget parity: same reviewer count, round cap and model tier on both arms.
7. Repeats and variance handling.
8. Fail-closed rule: unparseable output counts as a failed run, not zero findings.
9. Default outcome on failure or missed deadline (normally RETIRE).
10. Who runs it, and the deadline.

*Acceptance*: all ten fields filled; threshold and corpus dated before the first run.

**FR-12. Port list for #549.** One table gives each contract, its source variant, that variant's outcome, and "port" or "do not port". A contract from a RETIRED variant is "do not port" unless a KEEP or ALIGN record carries it. The table names the contracts #549 is known to port: the stoprule cap and the sealed ledger.
*Acceptance*: every FR-9 contract appears once; no retired-only contract is marked "port".

**FR-13. Promotion manifest.** Each KEEP or ALIGN record has a manifest giving, per file: archive path, full sha256, target under `src/<pkg>/{commands,skills,agents}/`, tests to add, plugin mirror target, primitive lookups to rewrite to installed paths, the installer skill-name check, and the #878 front-matter check. It states that promotion runs through a written implementation plan, since it touches more than one source file; the manifest is that plan's input, not work done now.
*Acceptance*: a manifest exists for every KEEP or ALIGN; `git status` shows no change under `src/`, `tests/`, `docs/` or `plugins/` when the document is presented.

**FR-14. Approval record.** The document ends with status (pending, approved, approved with amendments, rejected), date, per-variant amendments and the commit approved. Promotion starts only on approval, and only for the records it covers.
*Acceptance*: status is pending when first presented; no promotion commit predates the approval.

**FR-15. Pull request record.** After approval, the decision table (variant, outcome, one-line reason, approval date) is copied into the pull request body.
*Acceptance*: five rows matching the approved document.

## 5. Constraints

- **C-1. Owner approval gate.** The owner instruction of 28 Nov 2026 binds: findings first. Nothing in section 4 authorizes promotion.
- **C-2. No copy or command change before approval.** No variant file enters `src/`, `tests/`, `docs/` or `plugins/`, and today's `spec-panel.md` is not edited, until FR-14 shows approval. Writing the findings document under `.dev/` is allowed.
- **C-3. Fixed order.** Stoprule first, recorded as KEEP; ledger second; then diffgate, ponytail and armb without waiting for #549.
- **C-4. #890 exclusion.** Cite only figures #890 does not touch; the named yardstick cannot support any outcome.
- **C-5. One shared finding model (#520).** A kept variant must not become a second review loop outside the shared model. A kept or aligned variant with its own ledger or schema states its mapping to `review-ledger/1` and `review-panel-resolution/1`, or records the gap as named debt with an owner.
- **C-6. Front-matter check (#878).** Whichever of #877 and #878 merges second runs the check over the other's command files; every promoted command has correct opening and closing `---` lines.
- **C-7. Frozen stoprule rubric.** `refs/rubric.md` (B1 to B3) is copied byte-identical; any change is a new rubric version.
- **C-8. Rules for promoted primitives.** Edit only under `src/<pkg>/`, then `make sync-dev` and `make verify-sync`. Never stage the local development mirror that `make sync-dev` writes. No hardcoded `src/<pkg>/` path in an installed primitive; look primitives up through the installed path and the project copy (dual surface). Keep `plugins/<pkg>/` in step; it is already out of step for `spec-panel.md` (38,258 against 40,197 bytes). Name skills so the installer rule `_has_corresponding_command` (strips `sc-`, skips a skill matching a command file) does not skip them.
- **C-9. Stoprule consumers.** Retiring stoprule voids #734, and #733's gate reads a stoprule report. #734 owns adding `## Unattended mode` to the stoprule command.

## 6. Per-variant decision template

Every record uses these twelve fields in order. A field that does not apply says "n/a" and why.

1. **Identity and anchor**: name, archive path, lines, sha256 prefix, mirror match (FR-1); installed-state line (FR-2).
2. **What it does**: at most five sentences: the section added or replaced in the review-loop area, companion skill, script and agent, flags.
3. **Dependencies and consumers**: companion files with line counts, outside dependencies, open issues that read its output.
4. **Comparison with today's spec-panel**: section difference, missing hard-gate and unattended sections, contracts already carried as prose (FR-8).
5. **Contract dispositions**: pointers to rows of the cross-variant table (FR-9).
6. **Shared-model position**: own ledger or schema, mapping, remaining debt (C-5).
7. **Evidence**: claims by grade (FR-10).
8. **Outcome and reason**: one outcome; a reason of at most three sentences citing field 7.
9. **Stated test**: the FR-11 fields for ITERATE, else "n/a".
10. **Promotion manifest**: link for KEEP or ALIGN, else "n/a".
11. **Open items**: what stays undecided, with owner.
12. **Revision log**: dated entries; a later revisit appends and never rewrites earlier fields.

## 7. Findings document structure

One Markdown file under `.dev/issues/877/`, with these sections in order:

1. **Summary for the owner**: decision table (variant, outcome, one-line reason, files to promote) and what approval authorizes.
2. **Decisions asked of the owner**: each owner call with options and the author's recommendation.
3. **Evidence base and limits**: archive anchors, installed-state disclosure, excluded #890 evidence, "no validated winner" status.
4. **Today's spec-panel baseline**: review-loop sections with lines; what the base text lacks.
5. **Decision records**: stoprule, ledger, diffgate, ponytail, armb (section 6 template).
6. **Cross-variant contract table and #549 port list** (FR-9, FR-12).
7. **Shared finding model position**: one table across the five (C-5).
8. **Promotion manifests** (FR-13).
9. **Risks**: section 9 below, updated with what the work found.
10. **Open questions and owners**: section 10 below, updated.
11. **Approval record** (FR-14).
12. **Evidence index**: every source cited, with path and line.

## 8. Maintainability and extension rules

- **Stable names.** Variant names never change. Contract labels reuse the research's labels where given (for example c3 fail-closed parsing, c4 model provenance); new labels only for unlabelled contracts; never renumbered.
- **One place per fact.** The cross-variant contract table is the single source for dispositions; records point to its rows, so a change is made once.
- **Append-only after approval.** Approved records change only through a dated revision entry. A failed or expired ITERATE test appends an entry moving the outcome to its stated default.
- **The manifest is the hand-off.** The promotion plan consumes the manifest as written. A file the manifest lacks means amending and re-approving the manifest first.
- **The template is the extension point.** Another variant, or a second look at one of these, adds one record and one row per cross-variant table; no other section changes shape.
- **Guards travel with promoted files.** A kept rubric gets a test pinning its sha256; a kept command passes the #878 check; a kept skill name is checked against the installer rule. These guards are tests in the promotion plan, so the rules outlive their authors.
- **Debt is named.** A kept variant with its own ledger outside the shared model records the debt, its owner (by default the #549 plan) and the condition that ends it.

## 9. Risks

| ID | Risk | Effect | Mitigation |
|---|---|---|---|
| R-1 | Installed files differ from the archive. | A decision rests on the wrong text. | FR-2 disclosure; hash comparison once a readable copy exists (OQ-5). |
| R-2 | Keeping `stoprule.py` goes against "scripts do not transfer". | A 2,050-line script maintained apart from `cli/review`. | FR-5 states the exception and consumers; C-5 names the convergence debt. |
| R-3 | Stoprule and ledger keep ledgers shaped unlike `review-ledger/1`. | A second review loop, against #520. | FR-6 field map; C-5 mapping or named debt. |
| R-4 | The base text predates today's spec-panel. | Merging the hard gate and `## Unattended mode` collides with #734. | OQ-1 settles who merges what, in which order. |
| R-5 | #877 and #878 merge in an unplanned order. | A command fails the front-matter check. | C-6; the manifest lists the check. |
| R-6 | Weak measured evidence is presented as a win. | Approval on false confidence. | FR-10 forces the "no validated winner" and Q-38 citations. |
| R-7 | The plugin mirror is already out of step. | Promotion widens the drift. | C-8; the manifest lists mirror targets. |
| R-8 | ponytail needs an outside plugin skill. | Not runnable from the repository alone. | FR-7 condition on KEEP or ITERATE. |
| R-9 | A formatter or line-ending change alters the frozen rubric. | Stoprule verdicts silently change meaning. | C-7; sha256 pinning test (section 8). |
| R-10 | ITERATE tests never run. | Variants stay undecided. | FR-11 deadline and default outcome. |

## 10. Open questions and owners

| ID | Question | Owner | Needed by |
|---|---|---|---|
| OQ-1 | Does the promoted stoprule command need today's `## Review-loop prompts (hard gate)` merged in, and does that merge belong to the #877 promotion or to #734's unattended work? | Clay decides; #734 implements the unattended part | Stoprule manifest approval |
| OQ-2 | Can ledger's sealed-ledger and owner-counting-rule contracts fold into the shared model, or does ledger stay a variant? | Clay, on the FR-6 field map | Ledger record approval |
| OQ-3 | For diffgate, ponytail and armb, is RETIRE enough, or do fail-closed parsing and model provenance (the two contracts with incident evidence) justify ALIGN into the core? | Clay | Approval of those records |
| OQ-4 | What stated test would show an iterated variant beats today's spec-panel without #890 figures? | Findings author proposes per FR-11; Clay approves | Any ITERATE approval |
| OQ-5 | Who supplies a readable copy of the installed files, given the issue's archive folder is unreachable? | Issue author (holder of the machine); Clay decides whether it is needed before approval | Closing R-1 |
| OQ-6 | Who runs the #878 check over the other issue's command files? | Author of whichever of #877 and #878 merges second | That merge |
| OQ-7 | When and how does stoprule's ledger converge with `review-ledger/1`? | #549 plan owner | Named in the #549 plan |
| OQ-8 | Do the stoprule design documents land in `docs/` or stay in `.dev/`? | Clay, on the stoprule manifest | Stoprule manifest approval |
