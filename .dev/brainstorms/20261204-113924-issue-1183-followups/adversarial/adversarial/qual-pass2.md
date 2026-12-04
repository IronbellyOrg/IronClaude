# Qualitative scoring, pass 2 (reverse order: C, B, A), 30 binary criteria

Repository checks were read-only, made on 2026-12-04 in this worktree. Each verdict follows Claim, Evidence, Verdict; MET needs a quote from the variant.

## Variant C

| Criterion | Claim | Evidence | Verdict |
|---|---|---|---|
| C1 | All seven items, the item 1 text and a full file list are covered. | Scope: "This specification covers all seven follow-ups: the issue 721 decision comment; safe specification routing ...; and all five small review notes." FR-001 to FR-014 map to items 1 to 7e; "## Files touched" names 20 files. | MET |
| C2 | Failure paths and bad inputs are specified. | Failures and phases: "Unreadable summary: report the existing failure and change nothing. Duplicate lines or invalid marker pairs: report refusal and change nothing." | MET |
| C3 | Ordering prerequisites and data prerequisites are stated. | FR-006: "Regenerate ... estimate-table.json from the same adopted snapshot after all definition prose edits"; Q5: "unavailable build inputs block that deliverable." | MET |
| C4 | Completion criteria are stated per item. | Item 1 text: "Posting failure or missing permalink leaves this item incomplete at closeout." Tests: "hermetic route, header, rounding, record and refusal checks must run and pass" | MET |
| C5 | Explicit non-goals are listed. | Scope: "Non-goals: changing the adopted arm, the floor, time allowance, idle threshold, complexity band, launch-level policy, dataset membership ..." | MET |
| K1 | Load-bearing claims checked against the repository are true. | FR-007: "`_headline` currently formats raw p50 at line 1484". Verified true: estimate_lookup.py:1484, :765 (`_show`), :1544 early return, :1347 `_refusal`; claim.md:82 and :104; estimate_table.py:122-124; test_issue_estimate_record.py:501-502; dataset-rebuild-20261203.md:33, :47; all cited test files exist. Only slip: launch-before-after.md table cited at :139 (rows at 140-142), a citation Note. | MET |
| K2 | The approach is feasible within the installed-script constraint. | Write boundary: "Use one small helper local to the standalone lookup script; do not import a package-only route helper into an installed script." | MET |
| K3 | Terms are used consistently. | Exact decision table: "The input is the final summary word, not structural `not-complex`"; "route normalization" and "repair" used the same way in FR-003 to FR-005 and Tests. | MET |
| K4 | No internal contradiction found; the narrowed failure rule is updated where it is stated. | FR-004: "This deliberately narrows the current promise that every failed job leaves the route alone"; FR-005 updates "failure rule f". (External note: SKILL.md:104 also states that rule and is not in the edit list.) | MET |
| K5 | Each requirement carries evidence or rationale. | FR-003: "Evidence: duplicate headline lines are refused at ...estimate_lookup.py:1347" | MET |
| S1 | Sections run scope, decisions, design, tests, files, risks, questions. | Headings: "## Scope and non-goals", "## Decisions", "## Item 2 design in detail", "## Tests", ... "## Open questions remaining" | MET |
| S2 | Heading depth is consistent with no orphans. | "## Item 2 design in detail" then "### Exact decision table", "### Write boundary and reason text"; "## Tests" then six "###" subsections. | MET |
| S3 | Decisions, tests, files and risks are in separate sections. | "## Files touched" with subsections "### Runtime code ...", "### Tests", "### Existing evidence documents"; "## Risks and rollback" separate. | MET |
| S4 | Cross-references link sections. | FR-001: "carry the exact `Item 1 text` below"; Q6: "differences already allowed under Tests." | MET |
| S5 | Follows requirements-spec form (numbered FRs, owner marks, acceptance). | "FR-002, item 2, [OWNER], recommended default: conservative route repair in the existing writer." | MET |
| L1 | Requirements use binding wording without hedges. | FR-006: "`build` shall read the definitions text once, use its single fenced `estimate_constants` object" | MET |
| L2 | Concrete values and strings are given. | FR-007: "Thus 5.079722 becomes 5.08, 6.736667 becomes 6.74, 4.283611 becomes 4.28, and 6 stays 6." | MET |
| L3 | Each section states its purpose. | Risks: "Each detection check below is required evidence at implementation time, not a claim that it has already passed." | MET |
| L4 | Acronyms and domain terms are not defined on first use. | No evidence found, searched: Scope, Decisions, Item 2 design: "FR", "p50", "floor", "phase 2/3", "brief" appear without a definition. | NOT MET |
| L5 | Owner and implementer decision points are listed with defaults. | "Three owner decisions remain open. The coordinator presents them one at a time; the recommended defaults below are not consent." | MET |
| R1 | Risks have impact but no probability. | No evidence found, searched: Risks and rollback (columns Concrete risk, Detection check, Rollback step); no likelihood stated for any row. | NOT MET |
| R2 | Every risk row has a detection check and a rollback step. | "\| Concrete risk \| Detection check \| Rollback step \|" with 11 filled rows. | MET |
| R3 | Recovery is defined. | "Rollback means a reviewed reversal of the affected implementation change, not deletion of historical data." | MET |
| R4 | External dependencies and their failures are covered. | "A package-only import in the lookup script can work in this checkout but fail when the script is installed elsewhere." Q5 covers dataset availability. | MET |
| R5 | A detection mechanism exists for each risk. | "Run the unconditional shipped definitions-hash assertion and compare every parsed family before and after generation" | MET |
| E1 | Empty, missing and duplicate route lines are covered. | Tests: "A route value of `designer`, an empty value, or a sentence that mentions design later is invalid"; "Duplicate route prefixes refuse ... including duplicate equal values." | MET |
| E2 | State across summary, record, brief and launch prompt is handled. | Failures and phases: "Record conflict: restore the pre-apply summary under the current immutable-record rule, including its route." | MET |
| E3 | Guard gaps on lookalike words and header input are covered. | "A lookalike word such as `complexity`, a capitalized unknown word, an empty line and a missing line must not become design." | MET |
| E4 | The 16-hour rounding boundary is named. | "Rounded headlines can cross the 16-hour launch boundary for future data: 16.004 becomes 16 even though the raw value exceeds 16." | MET |
| E5 | Cross-item interaction (prose edits and table hash) is covered. | "Definition prose edits invalidate the table's definitions hash and can force claims onto fallback." | MET |

Subtotals, variant C: Completeness 5, Correctness 5, Structure 5, Clarity 4, Risk coverage 4, Invariants and edge cases 5. Total 28 of 30. Edge Case Floor: 5 of 5, eligible as base.

## Variant B

| Criterion | Claim | Evidence | Verdict |
|---|---|---|---|
| C1 | All seven items, item 1 text and a file list are covered. | "In scope: the seven items of issue 1183, in one pull request against `integration`." FR-001 to FR-015 map to items 1 to 7e; "## Files touched" lists 16 files. | MET |
| C2 | Failure and refusal rows are in the mapping. | "estimate job failed or unusable breakdown (`_apply` returns at `:1544-1548`, before `_headline`) \| any \| byte-equal" | MET |
| C3 | The rebuild ordering prerequisite is stated. | R1: "the rebuild runs last, after the final edit to `refs/estimate.md`" | MET |
| C4 | Acceptance checks are given per requirement. | FR-007: "Acceptance: `jq -S .families` of the new file equals `jq -S .families` of `git show HEAD:...`" | MET |
| C5 | Explicit non-goals are listed. | "Non-goals (each named so a reviewer can see it was left out on purpose):" | MET |
| K1 | Load-bearing claims checked against the repository are true. | FR-007: "The snapshot is tracked, its `dataset.jsonl` hashes to the shipped header's `dataset_sha256` `816b7158...`". Verified true: snapshot tracked and hash 816b71584fd5; registry 51e25c5a; estimate_table.py:122-124; estimate_lookup.py:1484, :765-769, :973-976, :1347-1355; claim.md:61, :64, :82, :133; SKILL.md:104; designs doc :77; done-path fresh-build.py exists. Only slip: "the six assertions stay" (test_brief.py:103 has five), a Note. | MET |
| K2 | The change is feasible and small. | "Item 2 adds one regex constant and about ten lines inside the existing `_headline` of `estimate_lookup.py`" | MET |
| K3 | "Raise" and "byte-equal" are used consistently. | FR-005: "The script only raises a route, never lowers it" | MET |
| K4 | No internal contradiction found. | Non-goals: "No downgrade of a route (`brainstorm` never becomes `design`): see FR-005." matches T-03 "never changes the route". (External note: estimator-status.md:7 keeps the old route sentence and is listed as not touched.) | MET |
| K5 | Rationale is given for each decision. | FR-005: "Rationale: `design` needs \"a stated acceptance criterion\" (`refs/claim.md:61`), a judgment the script does not make" | MET |
| S1 | Section order is logical. | Headings: "## Scope and non-goals", "## Decisions", "## Item 2 design in detail", "## Tests", "## Item 1 text", "## Files touched", "## Risks and rollback" | MET |
| S2 | Heading depth is consistent with no orphans. | "## Item 2 design in detail" then "### Where the derivation lives", "### Mapping ...", "### The new line" | MET |
| S3 | Concerns are separated. | "## Files touched" split into "Source (staged)", "Evidence (staged)", "Tests (staged)", "Not staged", "Not touched" | MET |
| S4 | Cross-references link sections. | FR-002: "Exact behaviour in section \"Item 2 design in detail\"." | MET |
| S5 | Follows requirements-spec form. | "FR-002 [OWNER] (item 2, the route). In `<skill>/scripts/estimate_lookup.py`, function `_headline`" | MET |
| L1 | Wording is binding, not hedged. | FR-009: "Do not relabel the headline: its form `- Effort estimate: <number> hours` is fixed" | MET |
| L2 | Concrete values are given. | T-item 4: "`5.079722` -> `5.08`, `6.736667` -> `6.74`, `2.005` -> `2.01`, `6` -> `6`" | MET |
| L3 | Each section has a clear purpose. | "Not touched (named because a reader might expect them)" | MET |
| L4 | Only path placeholders are defined; domain terms are not. | No evidence found, searched: Path convention, Decisions: only `<pkg>`, `<cli>`, `<skill>` defined; "FR", "p50", "floor", "phase" undefined. | NOT MET |
| L5 | Decision points have answer effects. | Q1: "derive (FR-002, recommended) or keep the worker's line as is. Yes: ... No: FR-002 to FR-004 and their tests are dropped" | MET |
| R1 | Fewer than three risks state both probability and impact. | No evidence found, searched: Risks and rollback R1-R6; only R1 "(highest impact)" and R3 "a theoretical case"; R2, R4, R5, R6 state no likelihood. | NOT MET |
| R2 | Several risks have no mitigation. | No evidence found, searched: R4 ("This is the behaviour the existing rule already requires"), R5, R6 ("It is not regenerated (non-goal)"); no mitigation given. | NOT MET |
| R3 | Recovery is defined. | "Rollback: one revert of the single commit. The table file and `refs/estimate.md` revert together, so their hashes stay paired" | MET |
| R4 | Consumer dependencies and failure scenario are considered. | R5: "Every known reader takes the first word after `spec-route:` ... A reader that expects the line to fit on one short line is not known." | MET |
| R5 | Tests act as detection. | R1: "`test_shipped_table_hashes_match_the_shipped_definitions` ... and `test_estimate_table.py:224-230` fail otherwise." | MET |
| E1 | Zero and two route lines are covered. | T-05: "one summary with no `- spec-route:` line (asserts none is added ...), one with two (asserts both are byte-equal" | MET |
| E2 | Cross-component state (route, floor, brief, stage) is covered. | "`--stage spec` ... the route floor does not run for a `--stage` claim (`refs/claim.md:104`). The line is the only guard there." | MET |
| E3 | Token guard and an unguarded duplicate case are named. | "matched with `brainstorm(?![A-Za-z0-9_-])` at its start"; Q6: "a summary with two `- spec-route:` lines is left alone (T-05) rather than refused" | MET |
| E4 | Rounding boundary is named. | R3: "Rounding the class p50 to two decimals can move a value just over 16 hours (below 16.005) to `16`" | MET |
| E5 | Cross-item interaction is covered. | "FR-007 (items 2, 3 and 5, the table rebuild). Because FR-003 and FR-009 change the prose of `refs/estimate.md`, its definitions hash changes" | MET |

Subtotals, variant B: Completeness 5, Correctness 5, Structure 5, Clarity 4, Risk coverage 3, Invariants and edge cases 5. Total 27 of 30. Edge Case Floor: 5 of 5, eligible as base.

## Variant A

| Criterion | Claim | Evidence | Verdict |
|---|---|---|---|
| C1 | All seven items, item 1 text and a file list are covered. | "In scope: the seven items of issue 1183, as listed in its body ... and its \"Done when\" paragraph." FR-001 to FR-017 map to items 1 to 7e; "## Files touched" tables. | MET |
| C2 | Failure and unreadable cases are specified. | Section "When the estimate job fails or Complexity cannot be read": "Two `- Complexity:` or two `- Effort estimate:` lines: `apply` refuses before any change" | MET |
| C3 | Ordering and handoff prerequisites are stated. | FR-008: "regenerate it with the CLI, after every edit of `SK/refs/estimate.md` in this change (FR-004, FR-010)" | MET |
| C4 | Each test states the assertion that fails on regression. | Tests: "New tests (N) and changed tests (C). Each row gives the assertion that fails when the behaviour regresses." | MET |
| C5 | Explicit non-goals are listed. | "Non-goals (each is a deliberate exclusion, not an oversight):" NG-1 to NG-9. | MET |
| K1 | Load-bearing claims checked against the repository are true. | FR-007: "The lookup reads only `idle_thresholds_s` from `policies` (`estimate_lookup.py:930-943`, `:1414`)". Verified true; also launch_before_after.py:132 calls `_headline`; cli.py:70/:75 options; PR 1181 merge 2a73d55; policy.json has three "not applicable"; pyproject.toml:71, :108; test_brief.py:103 five assertions. Issue 721 close time not checked (network). (External note: estimator-status.md:7 keeps the old route sentence and is listed as not touched.) | MET |
| K2 | Dropping header keys is feasible because the parser checks only the key set of the header, not of `policies`. | R-4: "the only reader of `policies` in `PKG/` and `tests/` is `parse_table` and `_look_up` ... which read `idle_thresholds_s` only" | MET |
| K3 | "Raise" is used consistently with an output key. | FR-002: "the line is replaced by the raised line defined in `## Item 2 design in detail`" | MET |
| K4 | No internal contradiction found. | FR-005 "the raise is one-way" agrees with mapping row "`simple` or `medium` \| any \| unchanged (FR-005, no downgrade) \| `null`" and T-02. | MET |
| K5 | Rationale is given for each requirement. | FR-007: "Copying the values into the header at build time ... would be correct on the day of the build and silently wrong after the next owner edit" | MET |
| S1 | Section order is logical. | Headings: "## Scope and non-goals", "## Decisions", "## Item 2 design in detail", "## Tests", "## Item 1 text", "## Files touched", "## Risks and rollback" | MET |
| S2 | A broken code fence swallows a top-level heading. | Line 239 is three backticks followed directly by "## Files touched": not a valid closing fence, so "Files touched", "Risks and rollback" and "Open questions" render inside the Item 1 code block. | NOT MET |
| S3 | Concerns are separated per item. | "### Item 1: ...", "### Item 2: nothing re-derives `spec-route:` after the switch", "### Item 3: ..." under Decisions | MET |
| S4 | Navigation aids exist (path shorthand and cross-references). | "Path shorthand used throughout"; FR-010: "add the text of `## Item 2 design in detail`, section \"Item 5 sentences\"" | MET |
| S5 | Follows requirements-spec form with WHERE and WHAT. | "Each requirement names WHERE (file and section or function) and WHAT changes, and is checked by the test named in `## Tests`." | MET |
| L1 | Wording is binding, not hedged. | FR-009: "format the class p50 with the existing `_show` ... instead of `format_decimal`" | MET |
| L2 | Concrete strings and values are given. | T-01: "`- spec-route: brainstorm — raised by the estimate: Complexity is complex, ... the accuracy worker wrote design: a reason`" | MET |
| L3 | Each section has a clear purpose. | "`[OWNER]` marks a choice that belongs to the owner; the text states the recommended default" | MET |
| L4 | Path shorthand and OWNER are defined, domain terms are not. | No evidence found, searched: Path shorthand, Decisions: "FR", "p50", "floor", "research finding 1, shape a" undefined. | NOT MET |
| L5 | Decision points are listed with defaults. | Q-1: "[OWNER] FR-005, downgrade. Recommended default: never lower `brainstorm`. Yes to the default: ..." | MET |
| R1 | Seven risks carry likelihood and impact. | R-1: "every claim gets `no table: definitions changed ...`" with "high if forgotten"; R-2 "low"; R-3 "only for a class p50 in (16, 16.005)" | MET |
| R2 | Every risk has a mitigation entry. | Table header "\| Risk \| Likelihood and evidence \| Mitigation \| Rollback \|"; R-1 mitigation "FR-008 runs last among the edits; T-20 already fails on a mismatch" | MET |
| R3 | Recovery is defined. | "Rollback unit: the whole pull request reverts cleanly with `git revert` of its merge commit; FR-007 plus FR-008 must be reverted together" | MET |
| R4 | Outside consumers and their failures are considered. | R-4: "The dropped header keys are read by a tool outside the lookup" with "T-21 runs the whole lookup suite on the new header shape" | MET |
| R5 | Tests act as detection. | R-1 mitigation: "T-20 already fails on a mismatch; T-19 fails on an old header shape" | MET |
| E1 | Zero, one and many route lines are covered. | Mapping: "`complex` \| zero lines or two or more lines start `- spec-route:` \| unchanged" | MET |
| E2 | State across apply, record and handoff hash is covered. | "Wave 8 stores the sha256 of `issue-summary.md` ... The raise happens in Wave 4 Step 4b, before that hash is taken" | MET |
| E3 | Token guard and a known unguarded gap are named. | "The input line matches `^- spec-route:[ \t]*design(?P<rest>[ \t].*)?$`"; "Known gap, not closed here: a worker that itself wrote `Complexity: complex` with `spec-route: design`" | MET |
| E4 | Rounding boundary uses an explicit open interval. | R-3: "only for a class p50 in (16, 16.005): it prints `16` and passes `16 hours or less`" | MET |
| E5 | Cross-item interaction is covered. | "Edits 1 to 3 change the definitions hash, so FR-008 (regenerate the table) runs after them." | MET |

Subtotals, variant A: Completeness 5, Correctness 5, Structure 4, Clarity 4, Risk coverage 5, Invariants and edge cases 5. Total 28 of 30. Edge Case Floor: 5 of 5, eligible as base.

## Totals

| Dimension | A | B | C |
|---|---|---|---|
| Completeness | 5 | 5 | 5 |
| Correctness | 5 | 5 | 5 |
| Structure | 4 | 5 | 5 |
| Clarity | 4 | 4 | 4 |
| Risk coverage | 5 | 3 | 4 |
| Invariants and edge cases | 5 | 5 | 5 |
| Total | 28 | 27 | 28 |

Edge Case Floor: A 5 of 5, B 5 of 5, C 5 of 5; all three are eligible as base.
