---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261129-000611
version: "1"
priority: Medium
created_date: "2026-11-28"
---

# Write the owner-review findings document for the five spec-panel variants (issue 877)

Source: ./source.md
Goal: A committed findings document at `.dev/research/spec-panel-variants-877/findings.md`, with five decision records (stoprule, ledger, diffgate, ponytail, armb), the cross-variant contract table, the #549 port list, the shared-finding-model table, promotion manifests, the decisions asked of the owner and an approval record in status `pending`, so that Clay can approve, amend or reject each decision before any variant file is copied into the repository or any command is changed.

## Constraints

- Owner gate: nothing is promoted. No variant file is copied into `src/`, `tests/`, `docs/` or `plugins/`; no command, skill or agent is created or edited; today's `src/superclaude/commands/spec-panel.md` and its plugin mirror stay untouched. Writing under `.dev/` is allowed.
- Requirements source: the merged requirements at `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md` (FR-1 to FR-17, C-1 to C-9, P-1 to P-6, OQ-1 to OQ-12) and the seed brief at `.dev/brainstorms/20261128-212100-spec-panel-variants-877/seed-brief.md`. The design in `./source.md` decides where the document lives (D-1) and how the installer rule is stated (D-8).
- Location: the document and its evidence live under `.dev/research/spec-panel-variants-877/` (`findings.md` and `work/`). Nothing under `.claude/` or `.dev/issues/` is staged or committed by this plan.
- Evidence collection is read-only: `sha256sum`, `wc -l`, `diff -u`, `grep`, `git ls-files`, `git cat-file`, `gh issue view --repo IronbellyOrg/IronClaude`. No archived test or script is run. The installed files and the issue's archive folder are unreachable from this machine, so every claim about them is UNVERIFIED.
- Evidence grades: VERIFIED (checked in the repository, with path and line), UNVERIFIED, UNDECIDABLE-BY-EVIDENCE. No figure from `.dev/eval-workspaces/tasklist-review-panel/` supports any outcome; such figures appear only in an excluded-evidence list.
- Outcomes are exactly keep-and-commit, fold, retire or iterate. The stoprule outcome is keep-and-commit (the owner's decision); the other four are the author's recommendations for Clay to approve or change. Order of work and presentation: stoprule, ledger, diffgate, ponytail, armb.
- No debate identifiers from the brainstorm (INV-, S-, C-, X-, A- followed by digits) and no model names appear in the findings document, except that C-1 to C-9 and FR-n, P-n, OQ-n, R-n are the requirement and constraint names of the merged requirements and may be cited.
- Out of scope: the pull request body table (FR-15), the promotion change sets (FR-16), any push or pull request, and any test written or run. They start only after Clay's go.

## Phase 1: Workspace and baseline

## Task 1: Create the findings workspace and skeleton

Create the folder `.dev/research/spec-panel-variants-877/work/` and the file `.dev/research/spec-panel-variants-877/findings.md`. The file holds a title, a line `Baseline commit: 44e877319 on origin/integration`, and these twelve H2 headings in this order, taken from section 8 of `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`: Summary for the owner; Decisions asked of the owner; Evidence base and limits; Today's spec-panel baseline; Decision records; Cross-variant contract table and #549 port list; Shared finding model position; Promotion manifests; Risks; Open questions and owners; Approval record; Evidence index. Under "Approval record" write the line `Status: pending`. Run `git merge-base --is-ancestor 44e877319 HEAD` and `git status --porcelain` and save both outputs, with the exit code of the first, to `.dev/research/spec-panel-variants-877/work/baseline-check.txt`.

Acceptance criteria:
- `.dev/research/spec-panel-variants-877/findings.md` has exactly twelve H2 headings, in the order above (`grep -c '^## '` prints 12).
- The Approval record section contains `Status: pending`.
- `.dev/research/spec-panel-variants-877/work/baseline-check.txt` records exit code 0 for the ancestor check, and the porcelain lines name only paths under `.dev/` (none under `src/`, `tests/`, `docs/`, `plugins/` or `.claude/`).

## Phase 2: Evidence extraction

## Task 2: Record the anchors of the five variant commands

Depends on: Task 1

For each of the five variant commands compute `sha256sum` and `wc -l` and write them to `.dev/research/spec-panel-variants-877/work/anchors.txt` as a table with columns variant, path, lines, sha256 (full), sha256 prefix. Paths: armb at `.dev/experiments/346-validation/phase5/final-bundle/measurements/diffgate/reviews/instruments/commands/sc/spec-panel-armb.md`; diffgate, ledger, ponytail and stoprule at `.dev/experiments/346-validation/phase5/final-bundle/builds/<variant>/source/spec-panel-<variant>.md`. For the four builds also compute the same values for the mirror copy under `.dev/research/346-review-loop-experiments/exp346/.dev/experiments/346-validation/phase5/final-bundle/builds/<variant>/source/spec-panel-<variant>.md` and record whether the hashes are equal. Compare each value with the prefixes the requirements state in FR-1 of `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`: armb 00cab10e (472 lines), diffgate d144aa09 (481), ledger 4624c31f (475), ponytail 6f561278 (483), stoprule c3f7377b (481).

Acceptance criteria:
- `.dev/research/spec-panel-variants-877/work/anchors.txt` has five rows with full sha256 and line count, and a mirror-equal column for the four builds.
- Every computed prefix and line count equals the value stated above; any difference is written in the file as a finding with both values and is not corrected silently.

## Task 3: Extract the command diffs and section lists against today's spec-panel

Depends on: Task 2

Write five diff files under `.dev/research/spec-panel-variants-877/work/`: `diff-armb.diff`, `diff-diffgate.diff`, `diff-ledger.diff`, `diff-ponytail.diff`, `diff-stoprule.diff`, each made with `diff -u src/superclaude/commands/spec-panel.md <variant command path from Task 2>` (an exit code of 1 from `diff` means the files differ and is expected). Write `.dev/research/spec-panel-variants-877/work/baseline-sections.txt` with the output of `grep -n '^## '` for today's command and for each of the five variant commands, and `.dev/research/spec-panel-variants-877/work/unattended-flag.txt` with the count of lines containing `--unattended` and the presence or absence of the headings `## Review-loop prompts (hard gate)` and `## Unattended mode` for each of the six command files.

Acceptance criteria:
- The five diff files exist and are non-empty.
- `.dev/research/spec-panel-variants-877/work/baseline-sections.txt` shows today's `## Review Loop`, `## Review-loop prompts (hard gate)` and `## Unattended mode` with their line numbers, and those line numbers are confirmed by reading `src/superclaude/commands/spec-panel.md` at those lines (the requirements state 256, 266 and 453; a difference is recorded as a finding).
- `.dev/research/spec-panel-variants-877/work/unattended-flag.txt` has one row per command file, six in all.

## Task 4: Build the promotion inventories with NEW or EXISTING flags

Depends on: Task 2

For each of diffgate, ledger, ponytail and stoprule read `.dev/experiments/346-validation/phase5/final-bundle/builds/<variant>/product-paths.txt` (26, 19, 10 and 16 lines) and write `.dev/research/spec-panel-variants-877/work/product-paths-<variant>.txt`. Each row gives: the archive source path in the build (look in `repo-files/` and `source/`), whether that source file exists (`test -f`), its full sha256 or the word `missing`, the target path in the repository, and the flag NEW (no file at the target path at the baseline commit, from `git cat-file -e 44e877319:<target>` failing) or EXISTING (the file exists at the baseline commit). Read the format of `product-paths.txt` first and keep every row. Armb has no build, so its inventory is its one command file (FR-13 of `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`); write it as `.dev/research/spec-panel-variants-877/work/product-paths-armb.txt`.

Acceptance criteria:
- The row counts of the four inventory files equal 26, 19, 10 and 16, and the armb file has one row.
- Every row has a source-exists value, a sha256 or `missing`, a target path and NEW or EXISTING.
- The stoprule file marks `docs/designs/spec-panel-review-loop.md` and `tests/recommend/test_routing_refresh.py` as EXISTING if they are in its rows; if the rows differ from this expectation the difference is recorded as a finding.

## Phase 3: Stoprule record

## Task 5: Write stoprule record fields 1 to 4 with the hunk classification

Depends on: Task 3

In `.dev/research/spec-panel-variants-877/findings.md`, under "Decision records", add the subsection "Stoprule" and fill fields 1 to 4 of the twelve-field template in section 7 of `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`: identity and anchor (from `.dev/research/spec-panel-variants-877/work/anchors.txt`) with the installed-state line (FR-2: the installed files and the issue's archive folder were not read, so installed-state claims are UNVERIFIED); what it does in at most five sentences (read `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/source/spec-panel-stoprule.md` and the skill under `builds/stoprule/repo-files/src/superclaude/skills/sc-spec-panel-stoprule-protocol/`); dependencies and consumers; and the comparison with today's spec-panel (FR-8). The comparison classifies every hunk of `.dev/research/spec-panel-variants-877/work/diff-stoprule.diff` as rubric-bound (stays as is) or owner choice with the author's recommendation, citing lines on both sides. It includes line 320 of the stoprule command ("minimum 6 input condition rows per guard", an owner choice), its own rule at line 335 (rubric-bound), and the hard-gate overlap: today's hard-gate text (base lines 256 to 262) overlaps lines the stoprule command already replaced (the archived test `builds/stoprule/repo-files/tests/skills/test_spec_panel_stoprule.py`, lines 54 to 61 and 193 to 201), so adopting it is a manual merge into rubric-bound text. Read each cited line before citing it.

Acceptance criteria:
- The Stoprule subsection has fields 1 to 4, each with at least one evidence grade; no installed-state claim is graded VERIFIED.
- Every hunk of `.dev/research/spec-panel-variants-877/work/diff-stoprule.diff` appears in a classification table with class, lines on both sides and a recommendation; the row count equals the hunk count (`grep -c '^@@'`).
- The record states whether the stoprule command accepts `--unattended` and whether it carries today's hard-gate and unattended sections, matching `.dev/research/spec-panel-variants-877/work/unattended-flag.txt`.

## Task 6: Record the stoprule consumers and the gate fields of #733

Depends on: Task 3

Read, with `gh issue view <n> --repo IronbellyOrg/IronClaude --json number,title,state,body` for 733, 734, 731, 549, 520, 878 and 890, the current state and text of each issue and save the JSON to `.dev/research/spec-panel-variants-877/work/consumers.json`. From #733 quote the five fields its unattended gate reads (verdict PASS, sentinel `review=N/3`, confirmed 0, matching plan hash, `stoprule.py check` exit 0) with the issue number and the quoted words; from #734 quote the statement that only the stoprule variant's script-computed verdict can gate the build and the plan to add `## Unattended mode`. Read the archived tests that fix two behaviours: a FAIL report passes `check` with exit 0 (`builds/stoprule/repo-files/tests/skills/test_stoprule_script.py`, around lines 1145 to 1160) and a "PASS with known debt" report (the same file, around lines 1272 to 1308), under `.dev/experiments/346-validation/phase5/final-bundle/`. Write the result into the Stoprule subsection of `.dev/research/spec-panel-variants-877/findings.md` as the consumer paragraph of field 3 and the gate-field list for field 5.

Acceptance criteria:
- `.dev/research/spec-panel-variants-877/work/consumers.json` holds the seven issues and their states.
- The Stoprule subsection lists the five gate fields each with a quoted source and a grade, and states the effect on #733, #734 and #731.
- The two archived-test behaviours are cited with the lines actually read (a line range that differs from the one above is recorded as read), and the record says that `check` exit 0 alone does not prove a PASS verdict.

## Task 7: Complete the stoprule record, manifest and test matrix

Depends on: Task 4, Task 5, Task 6

Complete fields 5 to 12 of the Stoprule subsection of `.dev/research/spec-panel-variants-877/findings.md` and its promotion manifest, following FR-5, FR-9, FR-13 and FR-17 of `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`. The outcome is keep-and-commit with the reason (#733 and #734 have no other computed verdict source; #731 depends on it) and the principle it rests on; state that keeping `stoprule.py` is an exception to the research finding that scripts do not transfer. List every file: command `spec-panel-stoprule.md`, skill `sc-spec-panel-stoprule-protocol`, `stoprule.py` (2,050 lines), `refs/rubric.md` with its full sha256, `refs/canaries.json`, agent `finding-grader.md`, two tests, fixtures and two design documents, and reconcile the six decided items with the 16 rows of `.dev/research/spec-panel-variants-877/work/product-paths-stoprule.txt`, tagging each row as one of the six, a test or fixture of one, a design document, or an edit to an existing file. List every module the archived tests import from outside the 16 rows with its state at the baseline commit. For OQ-12 option (b): read the constants `AT_CAP_CLAUSES` and `CANONICAL_CAP_TEXT` at `tests/skills/test_review_severity_rule.py` lines 237 to 238 and the archived test's import (line 15) and assertion (line 167), and record the result with path and line; do not run any test. Add the proposed test matrix (valid report; rejection cases for a changed plan, an inconsistent count, a missing sentinel, a failed check and a non-PASS verdict; cases at the cap and beyond; empty input distinguished from a verified absence of findings; the "PASS with known debt" case), marked proposed.

Acceptance criteria:
- The Stoprule subsection has all twelve fields; field 8 names exactly one outcome, keep-and-commit; field 9 is `n/a` with the reason.
- The manifest has one row per file of `.dev/research/spec-panel-variants-877/work/product-paths-stoprule.txt` (16 rows) with archive path, source sha256, target path, NEW or EXISTING, byte-identical or the allowed edits, and the rubric row is marked byte-identical with its full sha256.
- The skill-name check of the design (strip `sc-`; no command file `spec-panel-stoprule-protocol.md` exists; the installer rule at `src/superclaude/cli/install_skills.py` lines 40 to 57) is recorded with the result of `ls src/superclaude/commands/spec-panel-stoprule-protocol.md`.
- OQ-12 (b) is recorded with the two lines read; the tests are not run and the record says so.
- No test case is graded passed.

## Phase 4: Ledger record

## Task 8: Map the variant ledger fields to the shared ledger

Depends on: Task 7

Read the variant ledger script `.dev/experiments/346-validation/phase5/final-bundle/builds/ledger/repo-files/src/superclaude/skills/sc-review-ledger/scripts/review_ledger.py` (its `SCHEMA` at line 34, the state constructor `new_state` at line 443, `PROFILES`, `CAP_REVIEWS`; the variant has no function called `new_ledger`) and the repository's `src/superclaude/cli/review/ledger.py` (`SCHEMA = "review-ledger/1"` at line 17, `STATUSES` at line 19, `new_ledger` at line 37). Write a field map to `.dev/research/spec-panel-variants-877/work/ledger-field-map.md` with one row per top-level field of the variant ledger schema: the variant field, its counterpart in `review-ledger/1`, or the words "no counterpart". Include the profile `spec-panel`, the grades CRITICAL, MAJOR, MINOR, its blocking rule, `CAP_REVIEWS = 3` and the status values of both ledgers.

Acceptance criteria:
- `.dev/research/spec-panel-variants-877/work/ledger-field-map.md` has a row for every top-level field that `new_state` of the variant creates (and any field a later command adds to the state, such as `rows`), each marked counterpart or "no counterpart".
- Every cited line was read; the shared ledger's status values are quoted from `src/superclaude/cli/review/ledger.py` line 19.

## Task 9: Write the ledger decision record

Depends on: Task 8

In `.dev/research/spec-panel-variants-877/findings.md`, under "Decision records", add the subsection "Ledger" with all twelve fields of the template in section 7 of `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md` (FR-6). It cites the Stoprule subsection and says how the ledger outcome relates to stoprule's ledger and to `review-ledger/1`. It includes the field map from `.dev/research/spec-panel-variants-877/work/ledger-field-map.md`, a statement on whether the sealed-ledger and owner-counting-rule contracts can be carried by the shared model without a second review loop (#520), the fact that the variant refuses `--unattended`, the hunk classification of `.dev/research/spec-panel-variants-877/work/diff-ledger.diff` (FR-8), and the comparison with today's spec-panel by contract (prose, executable enforcement or both). Recommend one outcome from the four allowed names with the principle (P-1 to P-6) it relies on; a keep-and-commit outcome must say why the shared model cannot carry the contracts; an iterate outcome states the eleven-field test of FR-11.

Acceptance criteria:
- The Ledger subsection has twelve fields; field 8 has exactly one allowed outcome and a reason of at most three sentences citing field 7.
- A sentence cites the Stoprule subsection and a #520 statement is present.
- The hunk table row count equals `grep -c '^@@' .dev/research/spec-panel-variants-877/work/diff-ledger.diff`.
- No figure from `.dev/eval-workspaces/tasklist-review-panel/` is used as support.

## Phase 5: Remaining variant records

## Task 10: Write the diffgate decision record

Depends on: Task 9

In `.dev/research/spec-panel-variants-877/findings.md`, under "Decision records", add the subsection "Diffgate" with all twelve template fields (section 7 of `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`). Cover FR-7: the computed re-review surface, the fix map per hunk, the held-count disclosure, and the installer rule that fixed its skill name `sc-diffgate` (read `builds/diffgate/repo-files/tests/skills/test_diffgate_script.py` around line 1134, `test_skill_installs_under_its_own_name`, and `src/superclaude/cli/install_skills.py` lines 40 to 57). Include the hunk classification of `.dev/research/spec-panel-variants-877/work/diff-diffgate.diff` and the comparison by contract with today's command. Recommend one allowed outcome with the principle it relies on; a keep-and-commit or fold outcome adds the proposed behaviour cases of FR-17 for changed-surface review: no change, an empty diff, omitted context, an edit spanning a section boundary and an incorrect fix mapping. An iterate outcome states the eleven-field test of FR-11 in the same merged requirements file.

Acceptance criteria:
- The Diffgate subsection has twelve fields and exactly one allowed outcome.
- The four FR-7 topics (re-review surface, fix map, held-count disclosure, installer rule) are each present.
- The hunk table row count equals `grep -c '^@@' .dev/research/spec-panel-variants-877/work/diff-diffgate.diff`.

## Task 11: Write the ponytail decision record

Depends on: Task 10

In `.dev/research/spec-panel-variants-877/findings.md`, under "Decision records", add the subsection "Ponytail" with all twelve template fields. State its dependency on the outside plugin skill `ponytail:ponytail-review` (the research report file `RESEARCH-REPORT-review-panel-unification-run2.md`, around line 2909, read before citing; locate it with `find .dev/tasks -name RESEARCH-REPORT-review-panel-unification-run2.md`, because the folder holding it may move) and, for a keep-and-commit or iterate outcome, say how it runs from the repository alone. Include the fix-audit skill and script (`builds/ponytail/repo-files/`), the hunk classification of `.dev/research/spec-panel-variants-877/work/diff-ponytail.diff` and the comparison by contract (the fail-closed invalid-zero rule among them). Recommend one allowed outcome with its principle; a keep-and-commit or fold outcome adds the FR-17 cases for fix auditing: an invalid zero result, a missing outside dependency and a fix whose stated necessity disagrees with its observed effect. An iterate outcome states the eleven-field test of FR-11 in `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`.

Acceptance criteria:
- The Ponytail subsection has twelve fields and exactly one allowed outcome.
- The outside-dependency statement is present and the line read in the research report is cited.
- The hunk table row count equals `grep -c '^@@' .dev/research/spec-panel-variants-877/work/diff-ponytail.diff`.

## Task 12: Write the armb decision record

Depends on: Task 11

In `.dev/research/spec-panel-variants-877/findings.md`, under "Decision records", add the subsection "Armb" with all twelve template fields. Verify from `.dev/research/spec-panel-variants-877/work/diff-armb.diff` and `.dev/research/spec-panel-variants-877/work/anchors.txt` that armb differs from the archived base text only in its `name:` line, and state what the diff against today's command is made of (the base-text-to-today differences). A keep-and-commit outcome must say what armb adds beyond a second copy of the base text; because armb is the base text plus `name:`, armb rebased onto today's text equals today's command and has no contract left to test, which an iterate record must state, together with the eleven-field test of FR-11 in `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`. Recommend one allowed outcome with its principle.

Acceptance criteria:
- The Armb subsection has twelve fields and exactly one allowed outcome.
- The claim "differs from the base text only in `name:`" is graded and cites the lines read from the archive copy, or is graded UNVERIFIED with the reason.
- The hunk table row count equals `grep -c '^@@' .dev/research/spec-panel-variants-877/work/diff-armb.diff`.

## Phase 6: Cross-variant tables and manifests

## Task 13: Build the cross-variant contract table

Depends on: Task 7, Task 9, Task 12

In the section "Cross-variant contract table and #549 port list" of `.dev/research/spec-panel-variants-877/findings.md` write the table of FR-9 in `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`: one row per contract and one column per variant, each cell exactly one disposition (keep, merge with its destination, or drop). Cover at least these twelve contracts: owner counting-rule metrics, held-count disclosure, fail-closed parsing, model provenance, fix map per hunk, computed re-review surface, sealed ledger, review cap, frozen rubric, independent confirmation of blocking findings, computed verdict, fix audit. For each contract record whether today's `src/superclaude/commands/spec-panel.md` already carries it and whether as prose, executable enforcement or both (find the line with `grep -n`). Rules: no script has the disposition merge; a merge into today's spec-panel tightens its prose; a retire record marks no component keep or merge; a contract that also lives in a kept variant is marked drop here. Each row points back to the record fields it comes from.

Acceptance criteria:
- The table has at least twelve rows and five variant columns; no cell is empty or holds two dispositions.
- Every merge cell names its destination; every cell is consistent with its variant's outcome in the decision records.
- Every "already carried" claim cites a line of `src/superclaude/commands/spec-panel.md` that was read.

## Task 14: Write the #549 port list

Depends on: Task 13

In the same section of `.dev/research/spec-panel-variants-877/findings.md` add the port list of FR-12 in `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`: every contract of the table sorted into three lists, contracts proposed for porting, contracts excluded because their variants are retired, and undecided contracts (contracts that come from an iterate or pending record go here). Each entry names the contract, its source variant, that variant's outcome and a link to its decision record and approval status. Place the stoprule cap and the ledger's sealed ledger explicitly in one list each, without assuming either whole script transfers. A contract from a retired variant is in the excluded list unless a keep-and-commit or fold record carries it. Mark every pending or retired item so that it cannot read as an unconditional instruction.

Acceptance criteria:
- Every contract of the table appears in exactly one of the three lists.
- No contract of a retired variant is in the proposed list unless a keep-and-commit or fold record carries it.
- The stoprule cap and the sealed ledger each appear in exactly one list.

## Task 15: Write the shared-finding-model position table

Depends on: Task 13

In the section "Shared finding model position" of `.dev/research/spec-panel-variants-877/findings.md` write one table across the five variants for C-5 in `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md` (#520). For each variant give: whether it has its own ledger, report or schema; how that maps to `review-ledger/1` and `review-panel-resolution/1` in `src/superclaude/cli/review/` (read `ledger.py` line 17 and the schema constants of `panel.py` before citing); and, where it does not map, the entry "#520 conflict, decision asked of the owner", which blocks its promotion until Clay gives an explicit instruction and names an owner and an end condition if he accepts the conflict. No variant is called compliant or endorsed while a conflict is open. Use `.dev/research/spec-panel-variants-877/work/ledger-field-map.md` for ledger and the stoprule record for stoprule.

Acceptance criteria:
- The table has five rows, each with a mapping or the exact conflict wording.
- Every #520 conflict row appears again in "Decisions asked of the owner" (Task 17 completes that section; the rows are listed by variant here).
- No row says compliant or endorsed for a variant whose report does not map.

## Task 16: Write the promotion manifests

Depends on: Task 4, Task 13

In the section "Promotion manifests" of `.dev/research/spec-panel-variants-877/findings.md` write one manifest for each record whose outcome is keep-and-commit or fold, following FR-13 and FR-16 of `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`. Rows come from `.dev/research/spec-panel-variants-877/work/product-paths-<variant>.txt`. Each row gives: archive source path, full source sha256 (or `missing`, in which case the row stays but is not promoted), target path, NEW or EXISTING, byte-identical or the allowed edits (front matter for #878, package-root path rewrites, the `name:` field, plus any hunk the owner's OQ-1 answer adopts and no hunk that changes a rule the frozen rubric controls), tests to add, plugin mirror target, primitive lookups to rewrite to installed paths, the installer skill-name check of the design (D-8 in `./source.md`), and the #878 front-matter check. Each manifest states that promotion runs through a written implementation plan, one variant per change set, and that the manifest is that plan's input and not work done now. EXISTING rows are never copied; the archive's change is applied again as a reviewed edit and recorded on the row. Approval covers rows by path. Add the proposed behaviour cases of FR-17 for each manifest as a table with input condition, expected observable result, failure signal and affected contract, all marked proposed.

Acceptance criteria:
- A manifest exists for every keep-and-commit or fold record and the stoprule manifest from Task 7 is included unchanged in meaning.
- Every row is flagged NEW or EXISTING; every "missing" source is visible.
- The section says that nothing under `src/`, `tests/`, `docs/` or `plugins/` is changed by the commit that adds the findings.

## Phase 7: Owner-facing sections

## Task 17: Write the decisions asked of the owner, the risks and the open questions

Depends on: Task 14, Task 15, Task 16

In `.dev/research/spec-panel-variants-877/findings.md` write three sections from `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md`. "Decisions asked of the owner": each owner call with options and the author's recommendation, covering OQ-1 to OQ-12 of section 11 (the four owner-level items OQ-9 known-debt authorization under the #520 conflict, OQ-10 how today's hard-gate text is merged into a promoted stoprule command, OQ-11 whether #877 merges before #734, and OQ-12 whether the copied stoprule tests pass today, which stays UNVERIFIED) and every #520 conflict row from the shared-model table, each with the owner, the "needed by" point and a statement that a recommendation is not a default. Copy each line that exists only under `.dev/issues/` (OQ-11's `.dev/issues/877/issue-summary.md:46` and any other) with its source name into a committed file under `.dev/research/spec-panel-variants-877/work/`, and cite it from there as UNVERIFIED, not restated as a quote with an issue number. "Risks": R-1 to R-10 of section 10, updated with what the work found. "Open questions and owners": the table of section 11, updated, with OQ-5 (who supplies a readable copy of the installed files) recorded as closed by Clay's answer and not as an open question; no one is asked for a readable copy of the installed files.

Acceptance criteria:
- Every OQ-1 to OQ-12 appears once with options, a recommendation and an owner, except OQ-5, which is recorded as closed by Clay's answer.
- Every #520 conflict row of the shared-model table appears in "Decisions asked of the owner".
- The Risks section has R-1 to R-10, each with an effect and a mitigation.

## Task 18: Write the summary, baseline, evidence base, approval record and evidence index, then check the document

Depends on: Task 17

Fill the remaining sections of `.dev/research/spec-panel-variants-877/findings.md`: "Summary for the owner" (decision table with variant, outcome, one-line reason and files to promote, in the order stoprule, ledger, diffgate, ponytail, armb, and what approval authorizes); "Evidence base and limits" (archive anchors, the installed-state disclosure with the four UNVERIFIED items of FR-2 and a stated gap (the archive folder named in the issue was not reachable from this workspace, and the installed originals may differ from it), the excluded #890-affected evidence list, the "no validated winner" status citing `.dev/experiments/346-validation/phase5/FINAL-REPORT.md` line 42 and research row Q-38); "Today's spec-panel baseline" (review-loop sections with their lines, what the base text lacks, from `.dev/research/spec-panel-variants-877/work/baseline-sections.txt`); "Approval record" (status pending, date 2026-11-28, the line `Commit approved: to be named when the findings commit exists`, and the FR-14 rules: status leaves pending only with a link to Clay's own act naming the commit, never set by the author alone, silence or publication is never approval); and "Evidence index" (every source cited with path and line, each claim graded). Then run the independent review (last acceptance criterion), fix what it finds, and run the document checks of section 7 of `./source.md` and save their output to `.dev/research/spec-panel-variants-877/work/verification.txt`; fix any defect they find in the document.

Acceptance criteria:
- `.dev/research/spec-panel-variants-877/findings.md` has the twelve sections in order, five decision records with twelve numbered fields each, and every outcome is one of keep-and-commit, fold, retire, iterate; the stoprule outcome is keep-and-commit.
- Every row of the evidence index has a path; every VERIFIED claim cites path and line; `grep` finds no citation of `.dev/eval-workspaces/tasklist-review-panel/` outside the excluded-evidence list and no debate identifier (INV-, or S-, C-, X-, A- followed by three digits) and no model name.
- Every evidence-index path is written from the repository root, without `:line` and not in `./` form; is tracked or lies under a folder Task 19 stages; and is not under `.dev/issues/`. Stated locations (installed files, the unread archive folder) are not index rows.
- `git diff --name-only 44e877319` and `git status --porcelain` show only paths under `.dev/` (nothing under `src/`, `tests/`, `docs/`, `plugins/` or `.claude/`) and no new `spec-panel-*` file outside `.dev/`; the output is in `.dev/research/spec-panel-variants-877/work/verification.txt`.
- Before Task 19 starts, a read-only reviewer with fresh context compares `.dev/research/spec-panel-variants-877/findings.md` with sections 5 to 8 of `.dev/brainstorms/20261128-212100-spec-panel-variants-877/merged-requirements.md` and section 9 of `./source.md`, and records each unmet requirement in `.dev/research/spec-panel-variants-877/work/independent-review.md`; each one is fixed in the document or listed under "Decisions asked of the owner"; the order is review, fixes, re-run of the section 7 checks, then saving `.dev/research/spec-panel-variants-877/work/verification.txt`; `independent-review.md` exists before Task 19 starts.
- The Approval record says `Status: pending`.

## Phase 8: Commit and hold

## Task 19: Commit the findings locally and stop before any push

Depends on: Task 18

Stage `.dev/research/spec-panel-variants-877/`, the brainstorm folder `.dev/brainstorms/20261128-212100-spec-panel-variants-877/` and `.dev/tasks`, and make one local commit on the current branch `clayphi/issue-877` with the message `docs(spec-panel): findings on the five installed-only variants (refs #877)`. Stage nothing under `.claude/` and nothing under `.dev/issues/`. Do not push, open a pull request, or promote any file: Clay's go is needed first. Then write the commit hash into the "Approval record" line `Commit approved:` of `.dev/research/spec-panel-variants-877/findings.md` as `Findings commit: <hash> (status still pending)`, and leave that edit uncommitted for the later approval commit.

Acceptance criteria:
- `git show --name-only --format= HEAD` lists only paths under `.dev/research/spec-panel-variants-877/`, `.dev/brainstorms/20261128-212100-spec-panel-variants-877/` and `.dev/tasks/`.
- `git status --porcelain` shows no staged path under `.claude/` or `.dev/issues/`, and `git log origin/integration..HEAD` shows the new commit and nothing was pushed.
- Every evidence-index path is listed by `git ls-tree -r --name-only HEAD` at the findings commit (a directory is matched by prefix).
- The Approval record holds the findings commit hash and the status `pending`.
