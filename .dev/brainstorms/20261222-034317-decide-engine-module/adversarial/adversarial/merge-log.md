# Merge Execution Log

## Metadata
- Base: Variant B (`blind/variant-B.md`)
- Plan: `refactor-plan.md` (30 planned changes, 18 rejected changes not applied)
- Merged output: `/home/coder/workspaces/worktrees/IronClaude/issue-1041/.dev/brainstorms/20261222-034317-decide-engine-module/adversarial/merged-output.md` (258 lines, 30 `<!-- Source: ... -->` tags plus the 3-line document header)
- Executor: merge-executor agent
- Changes applied: 30 of 30 planned
- Status: success
- Timestamp: 2026-12-22T04:37:00Z
- Code facts re-read before writing: `src/superclaude/cli/review/findings.py:110-215`, `findings_v2.py:10-129,179-258`, `verify_cmd.py:1-145`, `cluster.py:20-27,60-159`, `manifest.py:25-164`, `tests/review/test_review_manifest.py:1-90`, `tests/review/test_review_verify_citations.py:1-150`, `tests/review/test_review_findings_v2.py:390-412`, `tests/review/test_review_cluster.py:276-294`, `scripts/reflect_shadow_exit.py:200-234`, `.dev/iterations/iteration-4/stories/1041.md` (whole), `.dev/issues/1041/issue-summary.md` (whole); `ls` of the 14 shadow manifest folders (13 listed plus shadow02); `git ls-files` counts 3566 (`.dev/brainstorms`) and 4868 (`.dev/issues`); `git log` shows `fc4b22402` as the only commit touching the shadow manifests.
- Deviations from the plan text (both by instruction or for consistency, none changes a decision):
  1. The closing keyword is written `Refs IronbellyOrg/IronClaude#1041` (the delegation prompt's mandated form) instead of the plan's `Refs #1041` (Changes 21, 27).
  2. Section 4 item 4 says the literal `git diff --cached --name-only` check runs "on the staged set before each commit"; the plan says only "run as written". After a commit the staged set is empty, so the plan's wording alone would make the check vacuous (found by the contradiction re-scan, see below).

## Changes Applied
Validation column legend: Structural = heading hierarchy intact after the change; References = every reference the change added resolves; Contradictions = no new contradiction found by the re-scan.

### Change 1: Byte-level default-output pins on every existing fixture
- **Status**: Applied
- **Source**: Variant C, Section 5 (`test_default_command_matches_frozen_bytes`) and Section 3; Variant A, Section 8 (capture commit named in a comment)
- **Target**: Base, Section 5, row T9 (replace)
- **Before**: T9 `test_default_output_shape_is_unchanged` checked only key sets of `precheck.json`, rows and stdout.
- **After**: T9 `test_default_output_is_byte_identical`: sha256 of `precheck.json` per existing successful fixture equals a base-captured constant; console bytes with only the `written` path filled (`verify_cmd.py:139-144`, re-read; plan said 140-144); cards unchanged; exactly one output file; key-set check removed.
- **Provenance tag**: `<!-- Source: Base (original, modified) — ... T9 replaced per Change #1 (Variant C, Section 5; Variant A, Section 8) ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 2: Requirement map for REQ-1041001..006
- **Status**: Applied
- **Source**: Variant C, Section 7, fourth and fifth bullets
- **Target**: Base, new Section 9 "Requirement map"
- **Before**: Section did not exist; B mapped only REQ-1041006.
- **After**: Six-row table: requirement, what it requires, where met, evidence, observed or inferred. REQ-1041004 "met by inference"; REQ-1041005 file check against the reconciled list only.
- **Provenance tag**: `<!-- Source: Variant C, Section 7 (fourth and fifth bullets) — merged per Change #2 -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 3: Blocked path and a non-skipped run for acceptance of the 13 manifests
- **Status**: Applied
- **Source**: Variant C, Section 6, last bullet; Variant C round-2 resolution 8
- **Target**: Base, Section 6, after G3 (append)
- **Before**: B allowed a G3 skip with no statement about acceptance evidence.
- **After**: Two bullets: "A skip is never evidence" (one observed non-skipped G3 run required) and "Blocked path" (run G1, G2, T9 only, list missing paths, mark REQ-1041004 blocked, no placeholder).
- **Provenance tag**: `<!-- Source: Variant C, Section 6 (last bullet) and round-2 resolution 8 — merged per Change #3 -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 4: Container-level strict rule for the `citations` field
- **Status**: Applied
- **Source**: Variant C, Section 2, fifth bullet (refined by Variant C round-2 response 3 and resolution 5)
- **Target**: Base, Section 2 (new "Container rule (strict only)" bullet); Section 8 anchor-only bullet restated as risk row R2
- **Before**: B had no rule for a present invalid `citations` value; strict on an anchor-only finding returned `[]`.
- **After**: Absent or `None` returns `[]`; present non-list or list outside 1 to 8 gives one row `(0, None, "malformed-citation", "citations must be a list of 1 to 8 citations")`, nothing read; a valid-size list is walked member by member. Default keeps `or []`. Message text checked against `findings.py:157`.
- **Provenance tag**: `<!-- Source: Variant C, Section 2 (fifth bullet) — merged per Change #4; test rule per Change #25; single-rule implementation per Change #26 -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 5: Parsed-block cluster case next to the direct pin
- **Status**: Applied
- **Source**: Variant C, Section 5, `test_parsed_decide_uses_first_citation`
- **Target**: Base, Section 5, new row T4b after T4
- **Before**: Only the direct CHAR pin T4 existed.
- **After**: T4b `test_parsed_decide_block_clusters_by_first_citation` in `tests/review/test_review_cluster.py`: parse then cluster; three parameters; fails before at parsing (`findings_v2.py:108-109`, re-read).
- **Provenance tag**: `<!-- Source: Base (original, modified) — ... T4b added per Changes #5 and #30 (Variant C, Section 5) ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 6: Boundary cases for strict mode and the observed-results rule
- **Status**: Applied
- **Source**: Variant C, Section 8, second bullet; Variant C, Section 5 "Acceptance"
- **Target**: Base, Section 5 rows T5 and T7; Section 7 "Order of checks"
- **Before**: T5 had 6 parameters; T7 one clean finding; no observed-results rule.
- **After**: T5 has 8 parameters (adds empty file "file has 0 lines" and last-line-plus-one); T7 adds last-line-exact and a two-line whitespace quote; Section 7 adds "Every result in the PR body is a run that happened ...". The 8 and 9 entry bounds sit in T5b (Change 25).
- **Provenance tag**: `<!-- Source: Base (original, modified) — ... T5, T7 extended per Change #6 (Variant C, Section 8) ... -->` and `... observed-results rule per Change #6 (Variant C, Section 5) -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 7: Repo-relative `src/superclaude/...` citations instead of `<pkg>`
- **Status**: Applied
- **Source**: Variant A, all sections
- **Target**: Base, header and every section using `<pkg>`
- **Before**: B defined `<pkg>` in the header and used `<pkg>/cli/review/...`.
- **After**: Full repo-relative path on first use per section, short forms after; `<pkg>` definition dropped (the token remains only inside two provenance comments); branch `ironbelly/issue-1041` and base `7efa22639` kept. Also made `sc-reflect-protocol/refs/reviewer-spec.md:39` repo-relative (`src/superclaude/skills/...`), checked to exist at line 39.
- **Provenance tag**: `<!-- Source: Base (original, modified) — `<pkg>` replaced by repo-relative paths per Change #7; ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 8: Default-manifest digest beside B's literal 15 keys
- **Status**: Applied
- **Source**: Variant A, Section 6, test 6b
- **Target**: Base, Section 6, G2 (append)
- **Before**: G2 pinned the 15 keys, schema, state, stages and `FROZEN_FIELDS`.
- **After**: G2 also asserts `mf.sha256_json(<default manifest from fixed inputs>)` equals a base-captured constant; fixed inputs are those of `fresh()` (`test_review_manifest.py:32-38`, re-read). Variant C's serialization objection recorded in Section 10 (`manifest.py:87-90` versus `:156-163`, re-read).
- **Provenance tag**: `<!-- Source: Base (original, modified) — G2 digest added per Change #8 (Variant A, Section 6 test 6b); ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 9: Future `--strict` contract deferred; issue drawback corrected
- **Status**: Applied
- **Source**: Variant A, Section 3 and Section 8 fourth bullet; Variant C round-2 resolution 6
- **Target**: Base, Section 3 second bullet; Section 8 (note after the table)
- **Before**: "If an owner later wants it (recorded, not built)".
- **After**: "Future contract. Deferred, not built, and not an acceptance condition of this issue:"; Section 8 "Correction to the issue" bullet (first citation is used, `cluster.py:133-134`, T4 pins it).
- **Provenance tag**: `<!-- Source: Base (original, modified) — marked deferred per Change #9 ... -->` and `<!-- Source: Variant A, Section 8 (fourth bullet) — merged per Change #9 -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 10: Recorded base run before any constant is captured, with a stop rule
- **Status**: Applied
- **Source**: Variant A round-2 response 8; diff point A-008; INV-030
- **Target**: Base, Section 7 "Order of checks" (step 0) and commit 1 sentence
- **Before**: Commit 1 "green on untouched code, so it is the proof of the baseline"; no base run.
- **After**: Step 0 base run of `uv run pytest tests/review tests/cli/reflect -q` with stop rule; commit 1 "Commit 1 is green on untouched code; together with the recorded base run (step 0 below) it is the baseline."
- **Provenance tag**: `<!-- Source: Base (original, modified) — base run and stop rule inserted per Change #10 ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 11: Strict flag name `malformed-citation`
- **Status**: Applied
- **Source**: Variant A, Section 2; Variant C, Section 2
- **Target**: Base, Section 2 "What stops a strict call"; Section 5 T5
- **Before**: flag `malformed`.
- **After**: flag `malformed-citation` everywhere; reason stays the `check_citation_shape` message.
- **Provenance tag**: `<!-- Source: Base (original, modified) — flag renamed per Change #11 -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 12: One message line per failure, row 0 labelled as the citation list
- **Status**: Applied
- **Source**: Variant A, Section 2
- **Target**: Base, Section 2 "Exception" bullet
- **Before**: single-line `str(err)` `"<n> citation(s) failed the strict check: <number>:<flag>[:<reason>], ..."`.
- **After**: first line `<k> citation(s) failed the strict check`, then `citation <n>: <flag> (<reason>)` per row; row 0 prints `citation list: malformed-citation (<reason>)`; text built from number, flag, reason only.
- **Provenance tag**: `<!-- Source: Base (original, modified) — message format replaced per Change #12 (from Variant A, Section 2) -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 13: The 13 manifests listed literally; fail if any is missing
- **Status**: Applied
- **Source**: Variant C, Section 6 (13 paths); Variant B Section 6 rule
- **Target**: Base, Section 6, G3
- **Before**: G3 selected by the exit-script glob and required `len >= 13`.
- **After**: Literal tuple of the 13 directory names (all 13 confirmed present by `ls`; shadow02 present and excluded as `clustered`), `len == 13`, validate and stage check, skip only when `.dev/reflect` is absent, a missing listed file fails; no digests. Exit-script lines `scripts/reflect_shadow_exit.py:209-222` re-read.
- **Provenance tag**: `<!-- Source: Base (original, modified) — ... G3 glob and `len >= 13` replaced by a literal list per Change #13 (Variant C, Section 6) -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 14: No 150-line rule; departure recorded in the PR body
- **Status**: Applied
- **Source**: Variant C, Section 7
- **Target**: Base, Section 7 first bullet and PR body content
- **Before**: "each under 150 changed lines (INFERRED cap)".
- **After**: "There is no changed-line cap per commit"; PR body states diff stat per commit and that the issue's 150-line estimate is not met as a rule, with the reason.
- **Provenance tag**: `<!-- Source: Base (original, modified) — 150-line cap removed per Change #14; ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 15: PR body quotes story lines 28 and 30 and gives the reason for one raise point
- **Status**: Applied
- **Source**: Variant A and B round-2 response 6; Variant C round-2 resolution 2
- **Target**: Base, Section 2 (new "Story wording" bullet after API); Section 7 PR body content; Section 10
- **Before**: No mention of the story's wording.
- **After**: Quotes of story lines 28 and 30 (re-read, exact) and the reason sentence; listed as an open review point.
- **Provenance tag**: `<!-- Source: Base (original, modified) — story-wording sentence appended per Change #15 -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 16: Decide-lens tests cover `Decide`, wrong types and inherited or null lenses
- **Status**: Applied
- **Source**: Variant A, Section 5 row 5.1b; Variant C, Section 5
- **Target**: Base, Section 5 rows T1 and T2
- **Before**: T1 explicit decide only; T2 `lens="post"` only.
- **After**: T1 adds inherited and null-line-lens cases; T2 adds `"Decide"` and `3`, each once per side, with the reason each case sets only one lens (`findings_v2.py:104-106`, `findings.py:115-116`, re-read). Helpers `err`, `base`, `v2report`, `line` confirmed in `tests/review/test_review_findings_v2.py`.
- **Provenance tag**: `<!-- Source: Base (original, modified) — rows T1, T2 extended per Change #16; ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 17: Remove the lone "1a" label and move the T4 label note into the table
- **Status**: Applied
- **Source**: base-selection.md, Repairs to B, item 1 (STR-2)
- **Target**: Base, Section 1 bullet "1a"; line under the Section 5 table
- **Before**: "1a. Unchanged rules" and "see 1a"; a stray "T4 label note" line.
- **After**: "Unchanged rules." bullet and "see Unchanged rules below"; the note text is in T4's "Fails before because" cell ("pins, does not fail before"); stray line deleted.
- **Provenance tag**: `<!-- Source: Base (original, modified) — paths made repo-relative per Change #7; "1a" label removed per Change #17 -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 18: Define `fp`, "primary index" and Decide on first use
- **Status**: Applied
- **Source**: base-selection.md, Repairs to B, item 2 (CLR-4)
- **Target**: Base, header (Terms block) and Section 5 row T4
- **Before**: No glosses.
- **After**: Header "Terms used below" defines Decide and the other terms used later (findings-v2 line, lens, citation, snapshot, root, cache, row, strict call, CHAR test, base-captured constant, PR); T4 glosses primary index and `fp`, checked against `cluster.py:104-116,119-123,133-147`.
- **Provenance tag**: `<!-- Source: Base (original, modified) — terms gathered for first use per Change #18 (CLR-4 repair) -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 19: Probability and impact for every risk in Section 8
- **Status**: Applied
- **Source**: base-selection.md, Repairs to B, item 3 (RISK-1)
- **Target**: Base, Section 8
- **Before**: Nine unrated bullets.
- **After**: Table R1 to R18 with Probability, Impact, Mitigation, labelled as judgments; every B risk kept (R1, R2, R3, R4, R5, R6, R7, R14, R18) plus the rows of Changes 9, 22, 24, 27 and 30, and INV-003 and INV-024.
- **Provenance tag**: `<!-- Source: Base (original, modified) — bullet list restructured into a rated table per Change #19 (RISK-1 repair); ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 20: New section "Open risks and unverified items"
- **Status**: Applied
- **Source**: requested outline; B Section 6 "Not provable"; Variant C, Section 6; round-2 "Not checked" lines
- **Target**: Base, new Section 10 (after Requirement map, before Out of scope)
- **Before**: Section did not exist.
- **After**: Eight items marked ACCEPTED RISK, INFERRED, UNVERIFIED or open point, including the list of everything never run at spec time and the BLOCKED_BY_INVARIANTS gate status.
- **Provenance tag**: `<!-- Source: Base (original, modified) — B's "Not provable" bullet widened into a section per Change #20; ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 21: Allowed-file list superseded by the reconciled list; honest REQ-1041005 check (INV-024)
- **Status**: Applied
- **Source**: invariant-probe INV-024; Variant C, Section 4; Variant B, Section 4
- **Target**: Base, Section 4 ("New list" and "Check" replaced); Section 7 PR body; Section 10; Section 11
- **Before**: "New list" of six paths and a "Check" claiming exactly those 6 paths plus `.dev/tasks/`.
- **After**: Five numbered items: Superseded; Reconciled list (six paths, `.dev/tasks/`, the brainstorm folder; `.dev/issues/1041/` excluded with the story step 9 conflict, `stories/1041.md:49` re-read); Written before edits; literal check restated against the reconciled list and stated as failing against the old list; accepted risk with the owner's chat quote (`issue-summary.md:13`, re-read). Out of scope gains "no new fixture file". Closing keyword uses the full form `Refs IronbellyOrg/IronClaude#1041` (delegation prompt).
- **Provenance tag**: `<!-- Source: Base (original, modified) — "New list" and "Check" bullets replaced per Change #21 (INV-024; Variant C, Section 4) -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS (after the step-order fix recorded under Contradiction Re-Scan)

### Change 22: Cache freshness rule and a fresh-cache test (INV-002)
- **Status**: Applied
- **Source**: invariant-probe INV-002; Variant C, Section 8, fourth bullet
- **Target**: Base, Section 2 "Docs"; Section 5 new row T10; Section 8 row R6
- **Before**: B's "Shared `cache`" bullet only.
- **After**: Docstring sentence on path-keyed cache; T10 `test_hard_fail_retry_needs_a_fresh_cache`; R6 rated Low/Medium. No cache-invalidation code.
- **Provenance tag**: `<!-- Source: Base (original, modified) — docstring lines added per Changes #22, #24 and #30 ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 23: Re-run base-captured pins after the rebase (INV-003)
- **Status**: Applied
- **Source**: invariant-probe INV-003
- **Target**: Base, Section 7 "Order of checks" step 3
- **Before**: No rebase rule.
- **After**: After fetch and rebase, re-run G1, G2, T9; on failure diff the inputs between capture base and new base; re-capture only on an upstream change, naming the new capture commit; otherwise fix the regression. Risk row R15.
- **Provenance tag**: `<!-- Source: Base (original, modified) — ... rebase and pin re-run per Changes #23 and #27 (INV-003, INV-019); ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 24: Resolved absolute `root` as a documented precondition (INV-004)
- **Status**: Applied
- **Source**: invariant-probe INV-004
- **Target**: Base, Section 2 "Docs"; Section 5 new row T11 and notes; Section 8 row R8
- **Before**: Not stated.
- **After**: Docstring precondition sentence; every new strict test passes `root.resolve()` (`test_review_verify_citations.py:132,144`, re-read); T11 `test_unresolved_root_reports_outside_root` (CHAR, default call); R8; the function does not resolve `root` itself.
- **Provenance tag**: `<!-- Source: invariant-probe INV-026 — merged per Change #29; root rule per Change #24 -->` (notes) and the Section 2 Docs tag
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 25: Strict container cases tested with `is None` (INV-005)
- **Status**: Applied
- **Source**: invariant-probe INV-005
- **Target**: Base, Section 5 new row T5b; Section 2 container rule sentence
- **Before**: Not present.
- **After**: "The strict branch tests `finding.get("citations") is None` before any other step"; T5b over `[]`, `0`, `""`, `False`, `{}`, `"abc"`, `5`, 9 citations (raise row 0), 8 citations (pass), absent and `None` (`[]`), default call does not raise.
- **Provenance tag**: `<!-- Source: Variant C, Section 2 (fifth bullet) — merged per Change #4; test rule per Change #25; ... -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 26: One shared container rule, members checked one by one (INV-006)
- **Status**: Applied
- **Source**: invariant-probe INV-006; Variant C round-2 "New aggregation trap"
- **Target**: Base, Section 2 container rule "Implementation rule"; Section 5 row T6; Section 11 bullet
- **Before**: Not present.
- **After**: Private helper `_citation_list_error` (working name) cut from `findings.py:156-157` (re-read); `check_anchor_or_citations` returns the same strings and its tests stay unedited; calling `check_anchor_or_citations` from the strict branch is forbidden (it returns only the first member error, `findings.py:158`); T6 adds two malformed plus one missing-file case; Section 11 notes the helper touches `check_anchor_or_citations` only.
- **Provenance tag**: `<!-- Source: Variant C, Section 2 (fifth bullet) — ... single-rule implementation per Change #26 -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 27: One pull request against the story's order and issues 1043 and 917 (INV-019)
- **Status**: Applied
- **Source**: invariant-probe INV-019; story lines 23 and 27 (re-read)
- **Target**: Base, Section 7 commits bullet, order of checks step 2, PR body; Section 10; Section 8 row R16
- **Before**: Three commits with no statement on story order or other issues.
- **After**: Commit order 2 then 3 quoted against story line 23; `git log origin/integration -- findings_v2.py findings.py` check before rebase; PR body records 1041 builds both edits, 917 drops Tasks 1 and 2, separable commit 2 offered; one PR listed as an accepted risk.
- **Provenance tag**: `<!-- Source: Base (original, modified) — ... story order and separable commit per Change #27 -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 28: What the manifest guard proves and how REQ-1041004 is reported (INV-025)
- **Status**: Applied
- **Source**: invariant-probe INV-025; Variant A round-2 new evidence (`fc4b22402`)
- **Target**: Base, Section 6 "Not provable" and "Unchanged means unchanged files" (merged)
- **Before**: Two bullets: identity INFERRED; "the allowed-file check in section 4 proves it".
- **After**: One "What the guard proves" bullet: G1 to G3 run by REQ-1041004's command; `manifest.py` imports only the standard library (`manifest.py:29-36`, re-read), so G3 is a guard, not proof; unchanged shown by staged list and history (`fc4b22402`, confirmed the only commit touching the shadow manifests); identity INFERRED; reported "met by inference".
- **Provenance tag**: `<!-- Source: Base (original, modified) — "Not provable" and "Unchanged means unchanged files" merged into one bullet per Change #28 (INV-025) -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 29: Import `CitationCheckError` inside the tests (INV-026)
- **Status**: Applied
- **Source**: invariant-probe INV-026
- **Target**: Base, Section 5 implementation notes under the table
- **Before**: Not stated.
- **After**: Strict tests reach the class as `fnd.CitationCheckError` (or `getattr`) inside the test body, never by a module-level import; reason and base-run effect stated.
- **Provenance tag**: `<!-- Source: invariant-probe INV-026 — merged per Change #29; root rule per Change #24 -->`
- **Validation**: Structural PASS | References PASS | Contradictions PASS

### Change 30: Grouped LOW probe items (INV-007, 008, 011, 013, 014, 017, 021, 030)
- **Status**: Applied
- **Source**: invariant-probe LOW UNADDRESSED rows
- **Target**: Base, Section 2 "Docs" and new "Row-0 sentinel" bullet; Section 3 future contract; Section 5 T4b; Section 7 PR body; Section 8 rows
- **Before**: Not present.
- **After**: INV-007 docstring line; INV-008 row R9 (and "Default stays advisory" now says "no new raise", pointing at R9); INV-011 row-0 sentinel in Section 2 and the future writer rule in Section 3; INV-013 PR body estimates (`issue-summary.md:6,27` and `:40`, re-read); INV-014 row R10; INV-017 row R11; INV-021 T4b extra case and row R12 (`findings_v2.py:248-254`, re-read); INV-030 stop rule (Change 10) and row R13.
- **Provenance tag**: `<!-- Source: invariant-probe INV-011 — merged per Change #30 -->` plus the Section 2, 3, 5 and 8 tags naming Change #30
- **Validation**: Structural PASS | References PASS | Contradictions PASS

## Post-Merge Validation
### Structural Integrity
- Heading hierarchy: PASS. One H1 (title), then eleven H2 sections numbered 1 to 11 in the Part 6 order; no H3 or deeper, so no level gaps and no orphaned subsections. The document starts with the provenance header and then the H1.
- Section ordering: PASS. Matches the plan's Part 6 table (header, 1 to 8 from the base, 9 Requirement map, 10 Open risks and unverified items, 11 Out of scope). Terms are defined in the header before first use.
- Document flow: PASS. Every section and significant block carries a provenance tag (30 tags). Tables: Section 5 (13 rows), Section 8 (18 rows), Section 9 (6 rows) have consistent column counts.

### Internal References
- Method: counted every "section N", "step N", T-id, G-id and R-id outside comment lines (140 occurrences), removed the 34 row definitions (13 T, 3 G, 18 R) and the 3 references to story step 9, then added the 6 named-block references ("Unchanged rules below", "Story wording", "Fails before because", "Opening the PR", "blocked path" twice).
- Total references: 112 (109 internal plus 3 to story step 9)
- Resolved: 112 (internal targets all exist in the merged document; story step 9 resolves to `.dev/iterations/iteration-4/stories/1041.md:49`, re-read)
- Broken: 0
- External file:line citations: every path and line cited was re-read in this checkout (list in Metadata) or is base text carried unchanged from Variant B (`cluster.py:24-25`, `reviewer-spec.md:39` and `dependency-assessment-520-549.md:75` were also re-checked). Two plan line numbers were corrected to the re-read source: `verify_cmd.py:139-144` (plan 140-144) and `verify_cmd.py:92-95` for the `ValueError` handler (base text said `:94`, the `except` line inside that range).

### Contradiction Re-Scan
- New contradictions introduced: 0 remaining (3 found during the scan and fixed in the merged text before this log was closed).
- Details of the three fixed:
  1. Section 4 item 4 ran the `git diff --cached --name-only` check "as written", and Section 7 placed it after the commits, where the staged set is empty. Fixed: the check runs on the staged set before each commit (Section 4 item 4 and Section 7 step 1); the separate post-commit step was removed.
  2. The Terms block said row numbers count from 1 while Section 2 adds the row-0 sentinel. Fixed: the Terms entry now says 0 is reserved for the citation list in strict mode.
  3. Section 2 "Default stays advisory" said "never raises" while risk R9 (INV-008) shows a NUL-byte path already raises. Fixed: "no new raise; R9 records the one existing raise". The same tension in the API bullet ("Advisory, never raises" docstring) is now worded "is not edited (section 8 records the one input ... for which it is already false)".
- Pre-existing tension carried, not new: step 0 says "stop to report" on a red base run and also "failures not caused by this change are listed in the PR body"; this is the plan's own wording (Change 10) and reads as "stop, then, if the owner continues, list them".
- None of the 18 rejected changes appears in the merged text (checked: no first-failure raise, no `hard_fail` on `check_citation_file`, no raw-byte digests, no `.dev/issues/` staging, no import-boundary test, no drift test 5.1c, no `mf.validate` count over 31 manifests, no literal refusal sentence).
- Blind rule: no model or vendor name appears in either output; the only matches for the word list are the repository names in paths and the fork name.

## Summary
- Total changes planned: 30
- Successfully applied: 30
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS (structure PASS; references 112 total, 112 resolved, 0 broken; new contradictions 0 after 3 fixed during the scan)
- Carried open: INV-024 (owner approval of the reconciled allowed-file list) stays an ACCEPTED RISK in the merged spec, not a resolved item; nothing in the spec was run (tests, lint, sync, base constants), as Section 10 of the merged spec lists.
