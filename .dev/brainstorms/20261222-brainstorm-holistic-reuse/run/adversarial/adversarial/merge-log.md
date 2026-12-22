# Merge Execution Log

## Metadata
- Base: Variant 2 (opus:qa), `variant-2-opus-qa.md`
- Executor: merge-executor agent
- Plan: `refactor-plan.md` (24 changes; passed independent review after one correction: `refactor-plan-review.md`, `plan-recheck.md`)
- Output: `.dev/brainstorms/20261222-brainstorm-holistic-reuse/run/adversarial/merged-output.md`
- Changes applied: 24 of 24 planned (0 failed, 0 skipped; fact corrections and editorial notes are logged as D1 to D8 under "Deviations and fact checks")
- Status: success
- Timestamp: 2026-12-22T19:25:00Z (start)
- Context7: unavailable (quota); no library documentation was needed or consulted. Validation is structural (grep and counts on the output file) plus read-only fact checks of repository and installed skill files.

## Changes Applied

Section numbers below are the merged document's section numbers (1 = part (a) ... 11 = part (k)). "M" = `merged-output.md`. Every entry's validation is: heading hierarchy kept, internal references resolve (checked by script, see Post-Merge Validation), no new contradiction. A tick means that check was run on the final file.

### Change 1: Restructure the base into the required order and keep its labels and layout
- **Status**: Applied
- **Source**: Variant 2, sections 1 to 10 and the opening block
- **Target**: M front matter, `## In plain words`, `## Labels, scope and what was not done`, section 1 (a) to section 11 (k); (i) and (j) new
- **Before**: V2 had `## In plain words`, 10 numbered sections, no front matter
- **After**: YAML front matter (title, status draft, source run, base variant, adversarial status); V2 sections 2 to 10 became sections 1 to 8 and 11 in the order (a) to (h), (k); (i) and (j) added; editorial-names note in section 1
- **Provenance tag**: `<!-- Source: Base (original, modified) -- front matter reshaped ... Change 1 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 2: State the honest size and require owner acceptance
- **Status**: Applied
- **Source**: Variant 3 "Bounds on small extensions" and INV-015 concession; Variant 1 INV-015 row
- **Target**: M section 2 (b) (production inventory, "substantial" statement), In plain words, closing status line
- **Before**: V2 "about 39 lines across existing files", "reuses five existing parts", "slight"
- **After**: inventory table (4 production files, about 250 lines; fetcher fifth at P1), adopted bound (3 files, 100 lines), "substantial", owner acceptance, inventory-comparison test
- **Provenance tag**: `<!-- Source: Base (original, modified) -- Variant 2 section 3 change-list table kept; sizes and the substantial label replaced per Change 2 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (the 100 versus 150 line difference is the plan's own, carried as W2)

### Change 3: Replace the topic-name queries instead of stacking a new search layer
- **Status**: Applied
- **Source**: Variant 3 "Evidence and placement decision" and R1; `refs/handoff-routing.md:20-21`
- **Target**: M section 1 (a), section 2 P0-3, section 3 R1 and 3.7 (`--no-codebase`)
- **Before**: V2 added a "neighbourhood" row on top of the old queries; `--no-codebase` turned the row off
- **After**: route-gated reuse-scan row in every domain; the two topic-name queries replaced; `--no-codebase` removes only code queries; tests (S9, process-topic case, search for leftover topic-name queries)
- **Provenance tag**: `<!-- Source: Base (original, modified) -- Variant 2 section 2 restated ... Variant 3 "Evidence and placement" merged per Change 3 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 4: Give "candidate" an operational meaning
- **Status**: Applied
- **Source**: Variant 1 INV-005; Variant 3 four facets; Variant 2 correction
- **Target**: M section 3.1
- **Before**: "With at least one extend candidate" (undefined once the auditor left discovery)
- **After**: 2-of-4 facets with quoted lines, ranking, top becomes Required Design 1, "no 2-of-4 candidate" wording, held-out tuning, three frozen tests (kappa 0.6, at most 1 of 12, at least 10 of 12)
- **Provenance tag**: `<!-- Source: Variant 1 (opus:architect), Section 3 R1 and round3-V1.md INV-005; Variant 3 ...; Variant 2 correction ... -- merged per Change 4 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (V3's stricter form is W5, not merged)

### Change 5: Required-design slots that survive the proposal-count rules
- **Status**: Applied (the corrected text: numbered extra debate pass; the withdrawn "not debated" sentence is absent)
- **Source**: Variant 1 section 2 P0-3 and INV-009; Variant 3 extra pass (U-012)
- **Target**: M section 3.3; section 2 P0-4
- **Before**: V2 templates "extend-existing (row N)" and "named-alternative (row N)", dropped at 2 proposals
- **After**: `required-design` number-only slot, exception to `agent-spec-builder.md:101`, assignment last in Wave 2B and on F1 retry, overflow to numbered extra passes, late alternative needs an extra pass; tests
- **Provenance tag**: `<!-- Source: Variant 1 (opus:architect), Section 2 P0-3 and round3-V1.md INV-009; Variant 3 ... extra pass (U-012) -- merged per Change 5 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (grep for "not debated" in M: 0 hits)

### Change 6: Make a required design survive the merge, and measure it when it does not
- **Status**: Applied
- **Source**: Variant 1 INV-002; Variant 3 INV-002; Variant 2 planted-drop fixture
- **Target**: M section 3.4
- **Before**: V2 had no merge check
- **After**: Success Criterion per Required Design; Wave 3 step 6 disposition check (pointer fails); `reuse_check.required_designs_dropped`; stable `status` untouched; `required_design_traced`; planted-drop fixture; residual disagreement 2 pointer
- **Provenance tag**: `<!-- Source: Variant 1 (opus:architect), round3-V1.md INV-002; Variant 3 INV-002; Variant 2 planted-drop fixture -- merged per Change 6 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 7: Move inherited rejections out of the Constraints list
- **Status**: Applied
- **Source**: Variant 1 INV-003; Variant 3 INV-003 guard; Variant 2 R4
- **Target**: M section 3.5
- **Before**: V2 R4 "no option scoped out without a row"
- **After**: rejection table with `re-checked` or `UNVERIFIED`; both wordings side by side (residual disagreement 5); V3's narrower wording named as the safe default until the owners rule (plan Risk Summary row 7; recheck INV-003); gate g3, `grep_regex`, planted pair
- **Provenance tag**: `<!-- Source: Variant 1 ... INV-003; Variant 3 ... INV-003 guard; Variant 2 R4 -- merged per Change 7 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 8: Respect `--dry-run` and run the budget arithmetic first
- **Status**: Applied
- **Source**: Variant 1 INV-008, INV-009; Variant 2 INV-008, INV-009; Variant 3 dry-run row
- **Target**: M section 3.7
- **Before**: "Under `--dry-run` the issue screen and post-merge check do not run"
- **After**: full dry-run rule (code queries only, no screens, "planned, not run"), budget arithmetic at start of Wave 2A, `--unattended` direct `Task` calls, replays at standard depth with 3 proposals, exact-zero tests, INV-020 pointer
- **Provenance tag**: `<!-- Source: Variant 1 ... INV-008, INV-009; Variant 2 ...; Variant 3 -- merged per Change 8 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 9: Show that the new steps are enough, before and during the study
- **Status**: Applied
- **Source**: Variant 1 gate trace (INV-001); Variant 2 `chain_traced`; Variant 3 pilots
- **Target**: M section 4.1 (new "pre-study checks" before the corpus)
- **Before**: sufficiency asserted
- **After**: gate trace g1 to g4 (3 unscored runs, g1 on Tier 1 and Tier 2, study blocked if g1 or g2 fail in 2 of 3), three pilots, `chain_traced`, broken-chain fixture; INV-021 left open
- **Provenance tag**: `<!-- Source: Variant 1 ... INV-001 gate trace; Variant 2 ... chain_traced; Variant 3 ... pilot runs -- merged per Change 9 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 10: Replay each past case on its own pre-design snapshot, with an exclusion rule and a canary
- **Status**: Applied (INV-019 and INV-023 stated as open; count corrected, see D3)
- **Source**: Variant 1 INV-004, INV-006, INV-007 corrected by Variant 2 and Variant 3; base 5.2 and 5.7
- **Target**: M section 4.3 and 4.8
- **Before**: "read-only checkout at `891f61d77`" and one exclusion path
- **After**: per-case `git archive` snapshot, no worktree, Tier 2 on the extract with remote search removed, tier check from traces, earlier-run exclusion, key set and 6-word audit, canary, per-case provenance, published drops, case 1 facts, "certifies only what it shows"
- **Provenance tag**: `<!-- Source: Variant 1 ... INV-004, INV-006, INV-007, corrected by Variant 2 and Variant 3 ... -- merged per Change 10 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 11: Issue-side scorers report only, and say what a replay cannot certify
- **Status**: Applied
- **Source**: Variant 3 dissent and A-003; Variant 2 INV-006 correction; `fetch_candidates.py:115-124`
- **Target**: M section 4.3 (second block), section 4.4 table (S3)
- **Before**: S3 gate "at least 2 key issues cited, the Decide tracking issue required on case 1"
- **After**: S3 reports only; number-to-creation-time list (UNVERIFIED); no issue filter certifies an as-of replay; residual disagreement 1; fixture
- **Provenance tag**: `<!-- Source: ... Issue-side scorers report only (Variant 3 dissent and A-003, merged per Change 11) -->` (inline label inside the Change 10 block)
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 12: Balanced corpus, held-out calibration, independent raters and the first three cases
- **Status**: Applied
- **Source**: Variant 3 "Evaluation and positive return"; Variant 2 sections 5.1, 5.2
- **Target**: M section 4.2
- **Before**: 24 documents, 21 drawn
- **After**: 12 plus 12 plus 6 held-out, frozen seed, quotas, counts (106, 81, 77), raters, four labels, kappa 0.6, third rater, exclusions, three cases, synthetic cases, V3's alternative third case
- **Provenance tag**: `<!-- Source: Variant 3 ... "Evaluation and positive return"; Variant 2 ... sections 5.1 and 5.2 -- merged per Change 12 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 13: Keep the judges format-neutral and show it
- **Status**: Applied
- **Source**: Variant 2 sections 5.4, 5.5; Variant 1 converter; INV-018 in all three
- **Target**: M section 4.5
- **Before**: heading strip and calibration only
- **After**: converter, calibration (0.8 agreement, kappa 0.6, anchors), 6 format twins (5 of 6), blinding check (above 7 of 10 demotes), residual disagreement 3, name stuffing
- **Provenance tag**: `<!-- Source: Variant 2 ... sections 5.4 and 5.5; Variant 1 ... converter -- merged per Change 13 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (W11 recorded)

### Change 14: One statistics unit, a real case-1 gate and a frozen analysis plan
- **Status**: Applied (with wording correction D1)
- **Source**: Variant 3 and Variant 1 INV-016; `stats.py:24,40,119`
- **Target**: M section 4.6
- **Before**: Wilson on runs, paired by (case, repeat), sign test; case-1 line "B passes in at least 4 of 5 runs"
- **After**: topic unit; case 1 gate (B at least 4 of 5, A at most 1 of 5); frozen analysis plan; sign-test values (0.031, 0.125, 0.039, 0.109); three fixtures; the three adoption rules side by side; V2's second dissent pointer
- **Provenance tag**: `<!-- Source: Variant 3 ... and Variant 1 ... INV-016; stats.py:24,40,119 -- merged per Change 14 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 15: Run every named assertion through the grader before the freeze, and add the missing check types
- **Status**: Applied
- **Source**: Variant 2 A-006 ballot and S8; Variant 3; Variant 1 grader types
- **Target**: M section 4.4
- **Before**: S8 = the 13 assertions
- **After**: scorer table S1 to S9 plus `chain_traced`; seven new grader types with fixtures; the 13 run once before the freeze; `evals.json` 12 cases note
- **Provenance tag**: `<!-- Source: Base (original, modified) -- Variant 2 section 5.4 scorers S1 to S9 kept; ... grader types and S8 per Change 15 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 16: Keep the reuse auditor advisory and unchanged until its pre-stage fixtures pass
- **Status**: Applied
- **Source**: Variant 2 P0-6 and section 9 first row; `reuse-auditor.md:39,40,47,78`
- **Target**: M section 3.6, section 2 P0-6, section 8.1 row 1
- **Before**: V2 R6 and P0-6
- **After**: four fixtures; advisory, full path only, post-merge use waits; two failures mean keep only `evidence-validator`; `reuse-auditor.md` not edited; W9 recorded
- **Provenance tag**: `<!-- Source: Variant 2 (opus:qa), P0-5, P0-6 and R6 (base kept); Variant 1 R6 -- merged per Change 16 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 17: Measure cost from whole-run session usage, set the margin from a pilot, and keep three kinds of return apart
- **Status**: Applied
- **Source**: Variant 2 section 6 and P1-1; Variant 3 cost section and evidence separation
- **Target**: M sections 5.1, 5.2 and 4.9
- **Before**: V2 total tokens, 5-run pilot, trigger
- **After**: measures list, pilot margin M, trigger, pre-flight, owner's rule on cost, steering-avoided gate through `chain_traced`, V3 projection reported beside it, three kinds of return; reconciliation test
- **Provenance tag**: `<!-- Source: Variant 2 ... section 6 and P1-1; Variant 3 ... -- merged per Change 17 -->` and `<!-- Source: Base (original, modified) -- ... positive return, extended per Change 17 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 18: Protected steps and a stricter acceptance rule for the `/ponytail` loop
- **Status**: Applied
- **Source**: Variant 3 INV-017; Variant 1 INV-017; Variant 2 withdrawal
- **Target**: M section 5.3
- **Before**: "within 1 of 5 runs" acceptance
- **After**: at most 3 variants and 2 rounds, protected-step list, acceptance rule, fresh-seed confirmation, person decides if none accepted, four tests; INV-022 and W4 pointers
- **Provenance tag**: `<!-- Source: Variant 3 ... Variant 1 ... INV-017; Variant 2 withdrawal ... -- merged per Change 18 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 19: Light versus full routing, with an honest `degraded` status and routing tests that read artifacts
- **Status**: Applied
- **Source**: Variant 2 section 7 and R10; Variant 1 INV-010; Variant 3 INV-010
- **Target**: M section 6 and S9 in section 4.4
- **Before**: S9 checked a label only
- **After**: routing rule with quick exemption, light and full paths, `degraded` with reason, cost target, four tests; W6 pointer
- **Provenance tag**: `<!-- Source: Base (original, modified) -- Variant 2 section 7 extended per Change 19 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 20: Neighbourhood lookup that fails safe, fits the index and checks every outcome
- **Status**: Applied (citation check, see D2)
- **Source**: Variant 1 P1-1 and R2; Variant 3 INV-011, INV-012; Variant 2 R2
- **Target**: M section 3.2, section 2 P1-1
- **Before**: V2 R2 fed the problem statement as `description.md`; acceptance "rows carry both quotes"
- **After**: 300-word anchor, pull-request switch, earlier-run Grep, failure handling for six STOP codes plus any other, index paging with `screen_overbroad`, repaired acceptance check, five tests
- **Provenance tag**: `<!-- Source: Variant 1 ... R2 and P1-1; Variant 3 ... R2 -- merged per Change 20, repairing Variant 2 R2 -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 21: Bound "slightly modify an existing system" with checkable limits
- **Status**: Applied
- **Source**: Variant 2 section 8; Variant 1 section 7; Variant 3 "Bounds"
- **Target**: M section 7 (g)
- **Before**: four limits, numbers only
- **After**: limits table, no-go areas, "major extension" with sign-off, three tests; the 100 versus 150 note (W2)
- **Provenance tag**: `<!-- Source: Base (original, modified) -- Variant 2 section 8 kept as the base and extended per Change 21 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (W2 carried, not new)

### Change 22: Reverse without a new flag, and say what would change the recommendation
- **Status**: Applied
- **Source**: Variant 3 "Risks and reversal conditions"; Variant 2 section 9; Variant 1 section 8
- **Target**: M section 8 (h)
- **Before**: V2 risk table and a "Reversal" line naming `--no-codebase`
- **After**: V2 risk table with five added rows; reversal without a flag; revert inventory; revert triggers; evidence table with eight actions
- **Provenance tag**: `<!-- Source: Base (original, modified) -- Variant 2 section 9 risk table kept; reversal line replaced and rows added per Change 22 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 23: Add build-new controls and a forced-light routing arm
- **Status**: Applied
- **Source**: Variant 1 section 4 (K1 to K3, G4), section 6 (A1L), G1 gaming rule; `diff-analysis.md` U-002, U-005
- **Target**: M section 4.7
- **Before**: V2 had case 3 only
- **After**: K1 to K3 with G4 (2 of 3 runs), arm A1L with the expectation recorded before the freeze, citation-less row scores 0 for G1
- **Provenance tag**: `<!-- Source: Variant 1 ... section 4 (K1 to K3, G4), section 6 (arm A1L) ... -- merged per Change 23 ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅

### Change 24: Write the seven answers, the open items and the "found on the way" list
- **Status**: Applied
- **Source**: `inputs/topic.md`; `invariant-recheck.md`; Variant 1 section 9, Variant 2 section 10, Variant 3 "Separate findings"; `diff-analysis.md` ledger
- **Target**: M sections 9 (i), 10 (j), 11 (k)
- **Before**: V2 section 10 (four items)
- **After**: (i) seven-row table; (j) 5 residual disagreements and 6 open mediums in the recheck's wording, UNVERIFIED inputs, and the ten Medium weaknesses W2 to W11 under the required heading; (k) seven items (a) to (g) of the plan
- **Provenance tag**: `<!-- Source: Variant 2 ..., Variant 1 ..., Variant 3 ... -- new section merged per Change 24 (editorial; adds no rule) -->` and `<!-- Source: Variant 1, Variant 2, Variant 3 and both fault checks ... -->`
- **Validation**: Structural integrity ✅ | References ✅ | Contradictions ✅ (the search test: all 6 INV IDs and 5 disagreements present)

### Deviations and fact checks (logged, none blocks)

- **D1 (Change 14, fact).** The plan wrote V1's adoption rule as "6 wins and 0 losses". `round3-V1.md` INV-016 gives it as a topic-level bootstrap lower bound above 0 plus `stats.sign_test` over topics with p below 0.05, with 6 and 0 as the smallest passing count. M states it that way. V3's "case-resampled" interval is kept with a note that its final text says topic resampling. The other gaps of review finding 4 (V3's consistency line, 3-point bound, 10 percent saving rule) are NOT repaired; they are listed as W4.
- **D2 (Change 20, fact).** The plan cites `create.md:34` for "the merged file keeps one quote". Re-read today: `create.md:34` says the quote of the existing issue is never kept, and `src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py:19-24` says the same. Both are cited in M. Review note N1 (which says `create.md:34` says the opposite) is not borne out by line 34; no change to M beyond citing both.
- **D3 (Change 10, fact).** Counted today: 106 top-level run folders, 81 with `merged-requirements.md`, 77 with `seed-brief.md`, 52 with a full `YYYYMMDD-HHMMSS-` name. M's body uses 106. The INV-023 row of part (j) keeps the recheck's wording "52 of 110" and adds a bracketed re-count, as the task asked for the recheck's wording.
- **D4 (part (j), wording).** The INV-020 row quotes the recheck except "my calculation" became "the recheck's calculation".
- **D5 (layout).** The plan's "Changes NOT Being Made" table is not carried as a table in M (the target layout (a) to (k) has no slot for it, and it cost about 400 words). Each rejection and its reason appears where the topic arises (sections 1, 2, 3.2, 3.3, 3.6, 4.3, 4.6, 5.3, 6). The one reason not repeated in M is V1's separate 8K summary budget (A-002); it stays in `refactor-plan.md`.
- **D6 (layout).** The provenance comments are the first three lines as instructed, so the YAML front matter starts at line 5, not byte 0.
- **D7 (length).** M is about 10,500 words by a clean count (comments, table pipes and markdown marks removed) and about 12,000 by raw `wc -w`, above the 7,000 to 9,000 aim. Reason: 24 changes each carry a rule, a home and a test, and part (j) quotes the recheck's wording as required. No rule or test was dropped.
- **D8 (tension, not a contradiction).** Section 4.6 says case 1 does not discriminate when arm A passes 2 or more of 5 (no improvement claim); section 8.3 says the P0 list shrinks when arm A passes 3 or more of 5. Both come from the plan (Changes 14 and 22); the actions differ, so they are kept.
- **Facts re-read today in the repository and installed skill files (all matched the plan):** brainstorm `SKILL.md` lines 158-159, 184, 229, 239-243, 252, 313, 339, 440; `refs/agent-spec-builder.md` 77, 101, 146, 152-153; `refs/handoff-routing.md` 18, 20-21, 77; `create.md` 13, 14, 22, 24, 30, 34, 45; `stats.py` 24, 40-41, 119; `grader.py` 215-223; `reuse-auditor.md` 39, 40, 47, 78, 127; `CLAUDE.md` 149, 152; adversarial `SKILL.md` 298-300, 583, 592; reflect `SKILL.md` 525, 645; line counts 440, 722, 173, 170. Not re-run (as in the plan): the `git archive` extract, the two past return contracts, the issue count, and anything needing network or a model.

## Post-Merge Validation

Method: structural checks by `grep` and a read-only shell script on `merged-output.md` (Context7 unavailable, so no library-documentation check; none was needed). Nothing was run beyond reads and counts.

### Structural Integrity
- Heading hierarchy: ✅ one H1 (title), 13 H2 (In plain words; Labels, scope and what was not done; sections 1 to 11), 26 H3, no H4; no skipped level.
- Section ordering: ✅ sections 1 to 11 are the plan's target layout (a) to (k) in order (a decision, b change list, c R1 to R10, d eval design, e cost and loop, f routing, g limits, h risks, i seven questions, j open items, k found on the way); `## In plain words` is the first section after the title; the front matter and the three provenance comments are present (provenance comments first, as instructed).
- Document flow: ✅ no leftover stub marker (`TODO` count 0); the closing status line states that the document is a draft, not approval to build, and that nothing was run.
- Provenance: ✅ 35 `<!-- Source: ... -->` tags, one before each section or significant block; the three header comments (Provenance, Base, Merge date) are the first three lines.
- Required content: ✅ R7 and R8 quoted verbatim (full-string match against `inputs/topic.md`, 415 and 220 characters, one hit each); nothing was run is stated in the In plain words block, the labels section and the status line; "substantial" and the owner-acceptance statement appear in the In plain words block, section 2 and the status line; part (j) holds the 5 residual disagreements, the 6 open medium findings (INV-006, INV-019, INV-020, INV-021, INV-022, INV-023) and the 10 plan-review weaknesses W2 to W11 under the heading "Weaknesses recorded by the independent plan review (Medium, not repaired in this pass)".
- Public-safe: ✅ no names of people (search for the two first names in the evidence file: 0 hits), no absolute machine paths in the document (0 hits for the workspace root).

### Internal References
- Total references: 85 (cross-references of the form "section N" or "sections N and M" outside comment lines, counted per section number), plus 10 weakness pointers (W2, W3, W4, W6, W7, W8, W10 are cited in the text; W5, W9, W11 are defined only), 5 residual-disagreement pointers and the INV ids.
- Resolved: 85
- Broken: 0. (One more match, "section 17", points into `SPEC.md` and is an external reference, not counted.)
- Fixes made during validation: 5 references mis-numbered after the layout was fixed (P0-5, P0-7, P1-2 and P1-3 pointed one section too high; the S9 pointer named the wrong section) and the "Changes not made" pointer in section 1; all corrected and re-checked.

### Contradiction Re-Scan
- New contradictions introduced: 0.
- Checked against the plan's list of conflicts. Carried as stated in the plan and recorded in part (j), not new: the two size numbers (100 and 150 lines, W2); the two statements of the inherited-rejection rule (residual disagreement 5, W3); the three adoption rules (residual disagreement 4); live issue text in replays (residual disagreement 1, INV-006); a lost required design (residual disagreement 2); judge blinding (residual disagreement 3); the two deep fixtures (INV-020); the auditor's role in the first version (W9).
- Checked and consistent: the P0 count (4 files, about 250 lines) in the In plain words block, section 2, section 9 and the status line; the light-path status `degraded` in section 3.6, section 4.4 (S9) and section 6; S3 report-only in section 4.3, section 4.4 and section 4.6; the case-1 gate (B at least 4 of 5, A at most 1 of 5) in section 4.1, section 4.6 and section 8.3 (see D8 for the 2-of-5 and 3-of-5 thresholds, which drive different actions); the withdrawn "not debated" rule is absent (0 hits).

## Summary

- Total changes planned: 24
- Successfully applied: 24
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
- Notes for the orchestrator: (1) length is above the aim (about 10,500 clean words, D7); (2) the plan's weaknesses W2 to W11 are listed in the document and not repaired, as instructed; (3) D1 states V1's adoption rule from its final text rather than from the plan's shorter phrase; (4) no model was called, no network, no git, no other agent; Context7 unavailable.

## Correction pass 1 (two blocking findings of the independent check)

Brief: fix only the two blocking findings of `independent-check.md`; Medium findings and notes untouched. Both findings were checked against the files before editing: the installed and repository `merge_related_issues.py` differ (`diff -q`), line 34 of the two `refs/create.md` files differs, the installed script returns both quote cells for the four quoted kinds (`~/.claude/skills/sc-issue-protocol/scripts/merge_related_issues.py:97-105`, note `:27-33`), and the repository copy never keeps the existing issue's quote (`merge_related_issues.py:19-24`). All edits carry a provenance comment ("corrected once for the blocking findings of independent-check.md"); no existing tag was removed.

### Blocking 1 (installed versus repository issue skill)
- **Section 3.2, new first bullet "Precondition (FACT)"**: states the difference with both paths and lines; makes "the installed issue skill carries the issue 1080 fix" an explicit precondition of the neighbourhood step, with the equivalent alternative (the adapter reads only issue number and ruling kind, never the quote cells).
- **Section 3.2, "Issues" bullet**: "run unchanged" replaced by "run ... as they are in the version in use (see the precondition; not edited by this change)".
- **Section 3.2, "Acceptance check"**: made version-aware (checked against the version in use; an installed copy that still keeps the existing issue's quote fails it and coverage is recorded as `skipped` unless the adapter reads only number and kind).
- **Section 3.2, "Tests"**: added a fixture against an installed skill without the fix, which must fail the acceptance check.
- **Section 11 (k), new item 8**: the installed issue skill lags the repository copy; claims only the two diffs.

### Blocking 2 (S1 scope)
- **Section 4.4 opening**: judge scorers S1 and S4 read the whole converted document for both arms, with the reason (arm A writes no `## Reuse decisions` table); the "disposition rows only, a pointer fails" rule is assigned to `required_design_traced` and `chain_traced` (arm B attribution).
- **Section 4.4, S1 row**: "Reads only disposition rows" replaced by "Reads the whole converted document, for both arms"; gating cell now "yes, for arm B through `chain_traced`".
- **Section 3.4, "Tests"**: the phrase "S1 reads only disposition rows, so a pointer fails S1" replaced by the `required_design_traced` rule applying to arm B, and a note that S1 reads the whole document.
- **Checked**: grep for "disposition rows", "Reads only", "S1 reads" finds only the corrected texts (section 3.2 precondition mentions none; line 156, line 254). Sections 4.1 and 4.6 and the section 9 table needed no change (they refer to `chain_traced` for arm B and to a disposition row per design, not to S1's input).

Not touched: all Medium findings and notes of the check, W2 to W11, the six open findings, the five residual disagreements.
