# Qualitative scoring, pass 1 (input order A, B, C): 30 binary criteria, Claim-Evidence-Verdict

Repository checks made for correctness (read-only, 2026-12-04): `estimate_lookup.py` (`_headline` 1470, `_apply` 1510, `_finish` 1568, `_show` 765, `_refusal` 1347, policies read only at 930 and 1414), `estimate_table.py:119-125`, `rebuild.py:1-11` and `:145-166`, shipped `estimate-table.json` header and sha256 (`be1c0e68...`), snapshot `941292874988/dataset.jsonl` sha256 (`816b7158...`), constants block of `refs/estimate.md`, `refs/claim.md:61,64,82,86,103-104`, `SKILL.md:104`, `templates/launch-prompt.md:59`, `templates/issue-summary.md:10`, `docs/designs/issue-watcher-status-pipelines.md:77`, `tests/issue_pipeline/test_brief.py:90-112`, test files named by the variants, commit `bc5a7a435` diff of `test_issue_estimate_record.py`, the `done` path of `fresh-build.py`, evidence files under `.dev/estimation/evidence/`, and issue 721 and pull request 1181 on the fork (closed 2026-12-04T00:13:40Z, 6 comments, 1 Dec comment says "waits for shadow data"; merged 2026-12-04, commit 2a73d55).

## Variant A

| Criterion | Claim | Evidence | Verdict |
|---|---|---|---|
| C1 | All seven items and every success criterion are covered, including the file list. | Decisions: "### Item 1" to "### Item 7: five minor review notes"; Files touched: "Estimated diff: about 60 changed lines of source, about 200 lines of tests" | MET |
| C2 | Edge and failure cases of the route rule are covered. | "### When the estimate job fails or Complexity cannot be read" ... "Two `- Complexity:` or two `- Effort estimate:` lines: `apply` refuses before any change" | MET |
| C3 | Prerequisites and ordering are stated. | FR-008: "regenerate it with the CLI, after every edit of `SK/refs/estimate.md` in this change (FR-004, FR-010)" | MET |
| C4 | Completion criteria are given as checks and failing assertions. | Tests: "Each row gives the assertion that fails when the behaviour regresses."; FR-008: "`families` must be byte-equal" | MET |
| C5 | Out-of-scope items are listed. | "Non-goals (each is a deliberate exclusion, not an oversight): NG-1 ... NG-9" | MET |
| K1 | Load-bearing claims checked true: `_headline` at 1470 is called by `launch_before_after.py:132`; lookup reads only `idle_thresholds_s` (930, 1414); `bc5a7a435` removed the overhead assertion; issue 721 closed 2026-12-04T00:13:40Z with 6 comments; `done/.../fresh-build.py` exists. | FR-002: "`.dev/estimation/tools/launch_before_after.py:132` calls it directly"; FR-014: "restores the assertion commit `bc5a7a435` removed" | MET |
| K2 | The approach (pure function inside `_apply`, header key removal, table regeneration) fits the code. | FR-002: "a new pure function `_raise_route(text: str, written_complexity: str \| None)` ... called once from `_apply`" | MET |
| K3 | Terms and shorthands are defined once and used the same way. | "`PKG/` is the one package folder under `src/`"; "`SK/` is `PKG/skills/sc-issue-protocol/`" | MET |
| K4 | No requirement contradicts another. | NG-3 "No downgrade of `brainstorm` to `design` by code" agrees with FR-005 "the raise is one-way" and T-02 | MET |
| K5 | Each requirement carries a rationale with file evidence. | FR-007: "Rationale: the owner values live only in the constants block ... (`SK/refs/estimate.md:71`)" | MET |
| S1 | Sections run scope, decisions, design detail, tests, text, files, risks, questions. | Headings "## Scope and non-goals", "## Decisions", "## Item 2 design in detail", "## Tests", ... "## Open questions remaining" | MET |
| S2 | A broken code fence swallows the last three top-level headings, so they render as code. | Line 239: "```## Files touched" (closing fence and heading on one line; Files touched, Risks and Open questions are inside the fence) | NOT MET |
| S3 | Decisions, design detail, tests and risks are kept apart. | "## Item 2 design in detail" holds mapping and docs; "## Tests" holds only T-rows | MET |
| S4 | Requirements and tests are cross-referenced by ID. | Files touched: "`tests/skills/test_issue_estimate_apply.py` \| T-01 to T-10, T-21 to T-25, T-29" | MET |
| S5 | It follows requirement-spec form (numbered FRs, non-goals, acceptance, open questions). | "**FR-001.** WHERE: ... WHAT: ... WHO: ... CARRIER: ... Check:" | MET |
| L1 | Requirements use firm wording; "may" appears only as a permission or description. | FR-008: "Only `definitions_sha256` and the three `policies` keys may differ from today's file" | MET |
| L2 | Exact replacement text, commands and assertions are given. | Docs edit 1: "replace the sentence ... with: 'The `spec-route:` line depends on complexity. The accuracy worker writes it; ...'" | MET |
| L3 | Each section states its role. | "## Item 1 text: The coordinator posts the block below, unchanged, as a new comment on issue 721 (FR-001)." | MET |
| L4 | Several terms are used before definition ("FR", "p50", "floor"). | No evidence found, searched: header, Scope, Decisions for definitions of FR, p50, floor before first use | NOT MET |
| L5 | Owner decisions are marked with defaults and alternatives. | "Q-1. [OWNER] FR-005, downgrade. Recommended default: never lower `brainstorm`. Yes to the default: ..." | MET |
| R1 | At least three risks carry likelihood and stated consequence. | R-1: "high if forgotten"; R-2: "low"; R-3: "only for a class p50 in (16, 16.005)" | MET |
| R2 | Every risk row has a mitigation entry. | Risk table columns "Mitigation" filled for R-1 to R-7, e.g. R-1 "FR-008 runs last among the edits; T-20 already fails" | MET |
| R3 | Recovery is given per risk and as a rollback unit. | "Rollback unit: the whole pull request reverts cleanly ... FR-007 plus FR-008 must be reverted together" | MET |
| R4 | No failure scenario for external dependencies (coordinator posting, snapshot absence). | No evidence found, searched: Risks and rollback, Open questions, FR-001, FR-008 | NOT MET |
| R5 | Named tests detect the main risks. | R-1 Mitigation: "T-20 already fails on a mismatch; T-19 fails on an old header shape" | MET |
| E1 | Zero, one and many route lines are handled. | Mapping row: "zero lines or two or more lines start `- spec-route:` \| unchanged" | MET |
| E2 | Cross-component state (stage path, route floor, Wave 8 hash) is analysed. | "The raise happens in Wave 4 Step 4b, before that hash is taken, so the coordinator's hash check sees the raised file." | MET |
| E3 | Guard gaps are named, including an unclosed one. | "Known gap, not closed here: a worker that itself wrote `Complexity: complex` with `spec-route: design` ... keeps that pair" | MET |
| E4 | The rounding boundary at 16 hours is analysed. | R-3: "only for a class p50 in (16, 16.005): it prints `16` and passes `16 hours or less`" | MET |
| E5 | Combined effects of doc edits on the table hash are handled. | "Edits 1 to 3 change the definitions hash, so FR-008 (regenerate the table) runs after them." | MET |

Subtotals, variant A: Completeness 5/5, Correctness 5/5, Structure 4/5, Clarity 4/5, Risk coverage 4/5, Invariant and edge case 5/5. Total 27/30. Edge Case Floor: 5/5, eligible as base.

## Variant B

| Criterion | Claim | Evidence | Verdict |
|---|---|---|---|
| C1 | All seven items and every success criterion are covered, with a numbered file list. | FR-001 (item 1) to FR-015 (item 7e); "Files touched": items 1 to 16 | MET |
| C2 | Failure and edge rows of the route rule are covered. | Mapping: "estimate job failed or unusable breakdown (`_apply` returns at `:1544-1548`, before `_headline`) \| any \| byte-equal" | MET |
| C3 | Prerequisites (snapshot, rebuild after final prose edit) are stated and checked. | FR-007: "The snapshot is tracked, its `dataset.jsonl` hashes to the shipped header's `dataset_sha256` `816b7158...`" | MET |
| C4 | Completion is defined by checks and failing tests. | FR-007: "Acceptance: `jq -S .families` of the new file equals `jq -S .families` of `git show HEAD:...`" | MET |
| C5 | Non-goals are listed. | "Non-goals (each named so a reviewer can see it was left out on purpose)" | MET |
| K1 | Load-bearing claims checked true: `docs/designs/...:77` says "No code judges it"; design 3.2 marks header policies as owner values; table sha `be1c0e68`; `rebuild.py:3` has the stale run line; idempotence test at `:551`. One non-load-bearing miscount (test_brief has five assertions, not six). | FR-004: "replace 'No code judges it' in `docs/designs/issue-watcher-status-pipelines.md:77`"; R6: "the shipped table already hashes to `be1c0e68...`" | MET |
| K2 | Edits inside `_headline` and a shared block-finder helper are feasible. | FR-006: "Reuse the block finder of `definitions_hash` (`:50-69`) by splitting its block-locating loop into one private helper" | MET |
| K3 | `<pkg>`, `<cli>`, `<skill>` and route terms are used consistently. | "`<skill>` is `<pkg>/skills/sc-issue-protocol`" | MET |
| K4 | No contradiction: "no new output field" matches the route design. | Non-goals: "No new module, class, option, CLI flag or output field"; Output and record: "No new output key." | MET |
| K5 | Rationales cite files and lines. | FR-005: "Rationale: `design` needs 'a stated acceptance criterion' (`refs/claim.md:61`), a judgment the script does not make" | MET |
| S1 | Section order puts scope and decisions before detail, tests, files and risks. | "## Scope and non-goals", "## Decisions", "## Item 2 design in detail", "## Tests", "## Item 1 text", "## Files touched" | MET |
| S2 | Headings nest consistently (## then ###) with no orphan. | "### Where the derivation lives", "### Mapping ...", "### The new line" under "## Item 2 design in detail" | MET |
| S3 | Decisions, design text, tests and risks are separate. | "### Text for `<skill>/refs/estimate.md`" and "### Text for the other files" hold only replacement text | MET |
| S4 | Sections and FRs cross-reference each other. | FR-002: "Exact behaviour in section 'Item 2 design in detail'." | MET |
| S5 | Requirement-spec form: FR IDs, owner tags, checks, open questions. | "FR-002 [OWNER] (item 2, the route). In `<skill>/scripts/estimate_lookup.py`, function `_headline`" | MET |
| L1 | No hedging in requirements; "may" only as permission. | FR-013: "only the interval hash may differ from the first snapshot" | MET |
| L2 | Exact new line, regex and commands are given. | "- spec-route: brainstorm — set by the estimate: Complexity is complex, and every Complex issue goes to brainstorm (the worker wrote: <old value>)" | MET |
| L3 | Each section has a clear purpose. | "### Effect on `--stage spec` versus no-stage claims" covers only that question | MET |
| L4 | "FR", "p50" and "floor" are used before definition. | No evidence found, searched: header, Path convention, Scope, Decisions | NOT MET |
| L5 | Owner decisions carry answer lines. | Q1: "Yes: the lookup script raises `design` to `brainstorm` on a complex result. No: FR-002 to FR-004 and their tests are dropped" | MET |
| R1 | Risks have impact words but no probability for most. | R1: "definitions hash (highest impact)"; R2, R4, R5, R6 give no likelihood | NOT MET |
| R2 | Some risks have no mitigation. | R4: "each costs one extra `/sc:brainstorm` step. This is the behaviour the existing rule already requires" (no mitigation) | NOT MET |
| R3 | Recovery is stated. | "Rollback: one revert of the single commit. The table file and `refs/estimate.md` revert together" | MET |
| R4 | No failure scenario for external dependencies (coordinator posting, snapshot absence). | No evidence found, searched: Risks and rollback, Open questions, FR-001, FR-007 | NOT MET |
| R5 | Tests act as detectors for the main risks. | R1: "`test_shipped_table_hashes_match_the_shipped_definitions` ... and `test_estimate_table.py:224-230` fail otherwise" | MET |
| E1 | Zero, one and two route lines are handled. | T-05: "one summary with no `- spec-route:` line (asserts none is added ...), one with two (asserts both are byte-equal" | MET |
| E2 | Interaction with stage path, route floor and brief is analysed. | "It also covers what the floor does not: a bug of any complexity (`route_floor.py:201-203` exempts bugs)" | MET |
| E3 | Guard gaps are named. | Q6: "a summary with two `- spec-route:` lines is left alone (T-05) rather than refused like two `Complexity:` lines" | MET |
| E4 | Rounding boundaries are analysed. | R3: "can move a value just over 16 hours (below 16.005) to `16` ... A class p50 below 0.005 h would print `0`" | MET |
| E5 | Combined effects of prose edits on the table hash are handled. | FR-007: "Because FR-003 and FR-009 change the prose of `refs/estimate.md`, its definitions hash changes" | MET |

Subtotals, variant B: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk coverage 2/5, Invariant and edge case 5/5. Total 26/30. Edge Case Floor: 5/5, eligible as base.

## Variant C

| Criterion | Claim | Evidence | Verdict |
|---|---|---|---|
| C1 | All seven items and every success criterion are covered, with a counted file list. | "This specification covers all seven follow-ups"; "The proposed implementation changes exactly these 20 maintained files." | MET |
| C2 | Failure and edge cases are covered in depth. | "### Failures and phases" ... "Unreadable summary: report the existing failure and change nothing." | MET |
| C3 | Prerequisites and their availability are stated. | Q5: "Is the adopted dataset available for regeneration and band reproduction? ... unavailable build inputs block that deliverable" | MET |
| C4 | Completion and acceptance conditions are explicit. | "Acceptance is a bounded implementation change with executable regression checks and a coordinator-owned comment handoff" | MET |
| C5 | Non-goals are listed. | "Non-goals: changing the adopted arm, the floor, time allowance, idle threshold, complexity band, launch-level policy" | MET |
| K1 | Load-bearing claims checked true: test files `test_issue_orca_worktree.py`, `test_estimator_status.py`, `test_route_floor.py` exist; launch-prompt spec block has the "high complexity" qualifier; record test asserts only two nullness lines at 501-502; constants are 900, merge, [p25, p75]. | FR-011: "The existing shipped test asserts only projected_hours and working_time nullness at lines 501-502" | MET |
| K2 | Route normalization, `_refusal` extension and header reading are feasible in the named functions. | FR-003: "`_refusal` shall refuse two route lines before writing any summary bytes." | MET |
| K3 | "normalize", "repair" and "final complexity" are used consistently. | "The input is the final summary word, not structural `not-complex` and not the class-median hours." | MET |
| K4 | The deliberate change to failure rule f is stated, not contradictory. | FR-004: "This deliberately narrows the current promise that every failed job leaves the route alone" | MET |
| K5 | Decisions cite evidence. | FR-006: "three fields are currently hardcoded at `.../estimate_table.py:122`, while `.../refs/estimate.md:80` holds the owner values" | MET |
| S1 | Sections follow scope, decisions, detail, tests, text, files, risks, questions. | "## Scope and non-goals", "## Decisions", "## Item 2 design in detail", "## Tests", ... "## Open questions remaining" | MET |
| S2 | Headings nest consistently with no orphan. | "### Runtime code, maintained instructions and generated reference data", "### Tests", "### Existing evidence documents" under "## Files touched" | MET |
| S3 | Concerns are separated (routing tests, consumer checks, header tests, rounding). | "### Routing behavior, mandatory hermetic checks", "### Consumer and stage regression checks", "### Header values, determinism and data preservation" | MET |
| S4 | Cross-references link decisions to tests and design. | FR-002: "using the complete mapping below"; Q6: "differences already allowed under Tests" | MET |
| S5 | Requirement-spec form with "shall", FR IDs, owner tags. | "FR-001, item 1, coordinator-only decision record. The implementation handoff shall carry the exact `Item 1 text` below." | MET |
| L1 | Requirements use "shall"; "may" appears only as description or permission. | FR-002: "Complex always becomes brainstorm, including an issue with a Done when list." | MET |
| L2 | Exact reason strings and the mapping are concrete. | "Complex: `final complexity complex requires brainstorm`." | MET |
| L3 | Each section has a clear purpose. | "### Explicit stage versus no stage" covers only that difference | MET |
| L4 | "FR" and "p50" are used before definition. | No evidence found, searched: Scope and non-goals, Decisions | NOT MET |
| L5 | Owner decisions and implementer checks are separated and numbered. | "Three owner decisions remain open. The coordinator presents them one at a time; the recommended defaults below are not consent." | MET |
| R1 | Risks have no probability. | Risk table columns: "Concrete risk \| Detection check \| Rollback step" (no likelihood) | NOT MET |
| R2 | Each risk has a detection check and rollback step as mitigation. | Row 1: "Run the unconditional shipped definitions-hash assertion and compare every parsed family before and after generation" | MET |
| R3 | Failure modes and recovery are given per risk. | "Rollback means a reviewed reversal of the affected implementation change, not deletion of historical data." | MET |
| R4 | External dependencies and their failure are covered. | "A package-only import in the lookup script can work in this checkout but fail when the script is installed elsewhere."; "Posting failure or missing permalink leaves this item incomplete" | MET |
| R5 | A detection mechanism is named for each risk. | Column "Detection check"; "Each detection check below is required evidence at implementation time" | MET |
| E1 | Empty, missing and duplicate route lines are handled. | Decision table: "any \| missing, empty or invalid route token \| brainstorm"; "any \| two route lines \| Refuse summary write" | MET |
| E2 | Cross-component state (apply to brief, launch prompt, route floor) is tested. | "take a repaired complex summary from the lookup fixture, extract only its route token, and pass that to the production brief builder" | MET |
| E3 | Guard gaps such as lookalike words and null versus missing are covered. | "A lookalike word such as `complexity`, a capitalized unknown word, an empty line and a missing line must not become design." | MET |
| E4 | Rounding boundary and half-up cases are covered. | "16.004 becomes 16 even though the raw value exceeds 16"; "1.005 -> 1.01" | MET |
| E5 | Combined feature effects (prose edits and hash, record conflict and route) are covered. | "an existing immutable result conflict restores the original summary, route included" | MET |

Subtotals, variant C: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk coverage 4/5, Invariant and edge case 5/5. Total 28/30. Edge Case Floor: 5/5, eligible as base.

## Totals

| Dimension | A | B | C |
|---|---|---|---|
| Completeness | 5 | 5 | 5 |
| Correctness | 5 | 5 | 5 |
| Structure | 4 | 5 | 5 |
| Clarity | 4 | 4 | 4 |
| Risk coverage | 4 | 2 | 4 |
| Invariant and edge case | 5 | 5 | 5 |
| **Total (of 30)** | **27** | **26** | **28** |

Edge Case Floor: A 5/5, B 5/5, C 5/5; all three are eligible as base.
