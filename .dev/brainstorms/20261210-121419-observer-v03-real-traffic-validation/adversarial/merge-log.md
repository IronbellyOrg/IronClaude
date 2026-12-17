# Merge Execution Log

## Metadata

- Base: Variant A (`blind/variant-A.md`)
- Plan: `refactor-plan.md` (48 planned changes, 23 rejected, auto-approved 2026-12-10T13:16:26Z)
- Output: `merged-output.md`
- Executor: merge-executor agent
- Changes planned: 48
- Changes applied: 48 of 48
- Changes failed: 0
- Changes skipped: 0
- Status: success
- Timestamp: 2026-12-10T13:25:56Z (merge start); log written after post-merge validation the same session

Application order followed the plan's own rule: section-level replacements (5, 6, 7, 21, 22, 23, 24, 25, 48), then whole-FR and whole-OQ replacements (1 OQ 4 part, 2, 4, 8, 10, 11, 12, 13, 14, 15, 16, 17, 19 OQ 5 part, 26, 27, 33), then every append, insert or sentence replacement in change-number order. All inserted text is the plan's quoted text, with `<checkout>` kept as the placeholder. Variant B and Variant C were not opened: every change that takes text from them quotes that text in full in the plan.

Provenance tag form used in the merged file: `Source: Base (original)`, `Source: Base (original, modified) — <reason>`, `Source: Variant <B|C>, Section <ref> — merged per Change #<N>`, and, for the invariant closures, `Source: invariant-probe INV-0NN — merged per Change #<N>`. The three header lines sit directly after the YAML front matter, so the front matter stays valid. 48 Source tags in total.

## Changes Applied

Validation key for every row: structural integrity PASS, references PASS, contradictions PASS unless a note says otherwise.

### Change 1: Sweep scope is an explicit production Run list (INV-001)
- **Status**: Applied
- **Source**: invariant-probe INV-001, wording merged from Variants A, B and C
- **Target**: FR-014 (appended paragraph); section 4 OQ 4 Decision cell (one clause)
- **Before**: The sweep used "`--run` for each Run in the session", which included test Runs.
- **After**: "Sweep scope (INV-001)" paragraph: one `--run` per production Run of the step-1 snapshot, never a test Run or the test terminal, `scope.runs` compared by counts, "matched 0 of 0" is not a result, "not comparable (limited in scope)". OQ 4 points to FR-014 step 2.
- **Provenance tag**: `invariant-probe INV-001 ... merged per Change #1`

### Change 2: Build identity for every observer and sweep step (INV-002)
- **Status**: Applied
- **Target**: FR-001 (replaced)
- **Before**: Start facts with `superclaude --version` only.
- **After**: `git rev-parse HEAD`, the `uv run --project <checkout>` prefix, the import-path check, `command -v`, the version caveat (K-29), the receipt `rev` and the `git log` build test.
- **Provenance tag**: `Base (original, modified) — FR-001 replaced per Change #2 to close INV-002`

### Change 3: Sweep stdout to `/dev/null`, counts by `jq` on named keys (INV-003)
- **Status**: Applied
- **Target**: FR-014 (appended paragraph after Change 1)
- **Before**: No redirect on `sweep run`.
- **After**: "Sweep output (INV-003)" paragraph: stdout to `/dev/null`, stderr to a mode-600 file, named-key `jq` only, `asks` never projected. The NFR-001 sentence is in Change 21.
- **Provenance tag**: `invariant-probe INV-003 ... merged per Change #3`

### Change 4: #706 links #954 in every outcome (INV-004)
- **Status**: Applied
- **Target**: FR-016 (replaced)
- **Before**: "Post V-8 and the sweep result on #706, with the #954 link."
- **After**: One #706 comment with V-8 and sweep results, #954 linked in every FR-015 outcome row with per-class counts; "where it applies" banned.
- **Provenance tag**: `Base (original, modified) — FR-016 replaced per Change #4 to close INV-004`

### Change 5: Correct K-8 and add K-25 to K-30
- **Status**: Applied
- **Target**: Section 2 fact table
- **Before**: K-8 said question text is never in the record; facts ended at K-24.
- **After**: K-8 notes the record still carries each subject (K-28); six rows K-25 to K-30 appended.
- **Provenance tag**: `Variant B, Sections 4 and 11, and invariant-probe INV-001 to INV-003 — merged per Change #5`

### Change 6: Capture rule, stdout to `/dev/null` and `jq` on `questions`
- **Status**: Applied
- **Target**: Section 2 second correction paragraph; section 3 part 1
- **Before**: Capture without `--width` was described as safe record text.
- **After**: Every questions read sends stdout to `/dev/null`; only the snapshot `questions` group is used; instruments use the `uv run --project` prefix.
- **Provenance tag**: `Variant B, Section 4 (FR-002) — merged per Change #6`

### Change 7: Two committed files, procedure inside the record, no production ids
- **Status**: Applied
- **Target**: OQ 1 Decision and Reason; section 3 part 3 and the "Extension points" paragraph; FR-020, FR-021, FR-022; section 7 table
- **Before**: Record, `schemaVersion` evidence JSON and a separate runbook file; a #1171 comment.
- **After**: Exactly two files (record and questions extract), key whitelist, procedure as numbered steps in the record, "Reuse" paragraph, new section 7 table with production ids never kept. In the OQ 1 Reason cell, after deleting "and is the input shape for 1.105", "is diffable, survives comment edits" was joined as "is diffable and survives comment edits" to keep the sentence grammatical.
- **Provenance tag**: `Variant B, Sections 2 and 6 — merged per Change #7` (Reuse), `Variant B, Sections 4 (FR-003, FR-007) and 6 — merged per Change #7` (FR-020 to FR-022), `Variant B, Section 6 — merged per Change #7` (section 7)

### Change 8: Owner go before any Orca write, one Run per phase, `reply` only if the go allows it
- **Status**: Applied
- **Target**: FR-002 (replaced); section 3 part 2 first sentence and heading; OQ 3 Decision; FR-009 clause
- **Before**: Agent writes with no owner go; one shared test Run; FR-009 `reply` outside the write set.
- **After**: Owner go names Run count, burst sizes, fresh message, total and `reply`; one Run per phase; heading "Test Runs"; OQ 3 lists the go as owner step (a); FR-009 `reply` only if the go allowed it.
- **Provenance tag**: `Variant B, Section 4 (FR-001, FR-006) — merged per Change #8`

### Change 9: Canary with a counter
- **Status**: Applied
- **Target**: Section 3 part 2, second sentence
- **Before**: Fixed body `Q1172-SYNTHETIC-CANARY`.
- **After**: `Q1172-SYNTHETIC-CANARY-<n>` per phase counter. Leak-check scope is in Change 21.
- **Provenance tag**: covered by the section 3 tag `Base (original, modified) — ... part 2 per Changes #8 and #9`

### Change 10: Production traffic, two reads at least 60 minutes apart
- **Status**: Applied
- **Target**: FR-004 (replaced)
- **Before**: 60-minute, 15 s loop on production.
- **After**: Two owner reads at least 60 minutes apart, after FR-007 and FR-008; `createdAt` bucketing; "observed-sample peak"; no production ids committed.
- **Provenance tag**: `Variant B, Sections 3 and 4 (FR-003) — merged per Change #10`

### Change 11: Bursts of 60, 100 and 130, one fresh Run each
- **Status**: Applied
- **Target**: OQ 2 Decision and Reason; FR-010 (replaced)
- **Before**: 90 control and 130 burst in one shared Run.
- **After**: B1 = 60, B2 = 100, B3 = 130, each in a fresh Run with an empty-Run read; S, R, L recorded; "post-burst worst case" label.
- **Provenance tag**: `Variant B, Sections 2, 4 (FR-004) and 9 — merged per Change #11`

### Change 12: The V-8 and sweep recipe as ordered steps
- **Status**: Applied
- **Target**: FR-014 (replaced)
- **Before**: One-paragraph V-8 and sweep instruction.
- **After**: Four ordered steps with `--sweep-dir`, the hybrid scheduled-or-manual sweep, conflicting and odd-form id counts, `bound_reached`.
- **Provenance tag**: `Variant B, Section 4 (FR-012) — merged per Change #12, amended with Variant C's conflicting-id count and --sweep-dir`

### Change 13: "Could not determine": three fields kept apart, with an outcome table
- **Status**: Applied
- **Target**: FR-015 (replaced)
- **Before**: Breakdown by field, rule and note; #954 linked when the note dominates.
- **After**: Three meanings kept apart; four-row outcome table; #954 state read first; #706 links #954 in every row.
- **Provenance tag**: `Variant B, Section 4 (FR-013) — merged per Change #13`

### Change 14: Fix-issue content and decision wording
- **Status**: Applied
- **Target**: FR-011 (replaced)
- **Before**: "file a fix issue" with the no-question-text rule and the production peak; control-burst clause.
- **After**: Fix issue carries the no-question-text and read-only rules, L, peak, 60 s gap and no-paging fact; "no loss observed at the measured rates" branch; B1 or B2 loss is its own high bug.
- **Provenance tag**: `Variant B, Section 4 (FR-008), with Variant C, Section 4 (FR-005) read-only rule and no-loss phrase — merged per Change #14`

### Change 15: One comment on #726 and one on #727
- **Status**: Applied
- **Target**: FR-012 (replaced)
- **Before**: One shared comment that also covered OQ 5.
- **After**: One comment on each issue; owner confirmation on either branch; 1.105 handoff in the done section.
- **Provenance tag**: `Variant B, Section 4 (FR-008) — merged per Change #15`

### Change 16: Criterion (a) verdict, one row per sub-claim
- **Status**: Applied
- **Target**: FR-013 criterion (a) bullet (replaced)
- **Before**: One sentence covering all sub-claims, grep over the whole observe folder.
- **After**: Four-row sub-claim table naming files, tests and goldens; cite the guide sentence by its words.
- **Provenance tag**: `Variant B, Sections 2 (OQ-6) and 4 (FR-009) — merged per Change #16`

### Change 17: Criterion (b) verdict walks every register row
- **Status**: Applied
- **Target**: FR-013 criterion (b) bullet (replaced)
- **Before**: Only register entries touched by this run.
- **After**: Three parts; every row of `:41-67` and `:29-37` gets one outcome.
- **Provenance tag**: `Variant B, Section 4 (FR-010) — merged per Change #17`

### Change 18: #1171 tick list in the done section
- **Status**: Applied
- **Target**: FR-023 (appended sentence); section 3 part 4 (one clause)
- **Before**: A #1171 comment; part 4 listed "#726/#727 (same owner), #1171".
- **After**: Tick list lives in the done section, no #1171 comment; part 4 lists #726, #727 and, when FR-015 says so, #954.
- **Provenance tag**: FR-023 tag notes Changes #18 and #19; section 3 tag notes part 4 per Change #18

### Change 19: The release 1.105 handoff lives in the done section
- **Status**: Applied
- **Target**: OQ 5 Decision; FR-023 (appended sentence)
- **Before**: A #727 comment naming the evidence file and runbook.
- **After**: The done section names release 1.105 and lists replaceable steps; no ticket and no comment.
- **Provenance tag**: section 4 tag (OQ 5 per Change #19); FR-023 tag

### Change 20: Bounded load (NFR-008)
- **Status**: Applied (carried in Change 21's NFR-008 row, cap 350 per Change 39)
- **Before**: No load bound.
- **After**: NFR-008 row.
- **Provenance tag**: section 6 tag lists Change #20

### Change 21: NFR section as a table with a "Maps to" column
- **Status**: Applied
- **Target**: Section 6 (replaced)
- **Before**: Seven NFR bullets.
- **After**: NFR-001 to NFR-008 table carrying Changes 2, 3, 9, 20, 29, 31, 33, 39 and 46.
- **Provenance tag**: `Variant B, Section 5 — merged per Change #21 (table form); rows also carry Changes #2, #3, #9, #20, #29, #31, #33, #39 and #46`

### Change 22: Acceptance per FR and NFR
- **Status**: Applied
- **Target**: Section 8 (replaced)
- **Before**: Seven rows per REQ.
- **After**: One row per FR-001 to FR-023 and NFR-001 to NFR-008. Post-merge fix: the FR-018 row's "with the Change 30 content" (a plan-internal reference that does not resolve in the spec) became "with the content FR-018 lists".
- **Provenance tag**: `Variant B, Section 7 — merged per Change #22`

### Change 23: Evidence classes E1 to E3 and counting rules
- **Status**: Applied
- **Target**: Section 3, new H3 after the Reuse paragraph
- **Before**: Section did not exist.
- **After**: E1 to E3 table and two counting rules.
- **Provenance tag**: `Variant B, Section 3 — merged per Change #23`

### Change 24: Debt found while specifying
- **Status**: Applied
- **Target**: New section 9; base sections 9 to 12 renumbered 10 to 13
- **Before**: Section did not exist.
- **After**: Six-row debt table. Renumbering checked: no body text referred to base sections 9 to 12 by number.
- **Provenance tag**: `Variant B, Section 8 — merged per Change #24`

### Change 25: Numbered risks R-1 to R-13
- **Status**: Applied
- **Target**: Section 10 Risks (base section 9) table (replaced)
- **Before**: Eight unnumbered risks.
- **After**: R-1 to R-13 with updated mitigations.
- **Provenance tag**: `Variant B, Section 9 — merged per Change #25 (...)`

### Change 26: Production sent and lost are "unknown"
- **Status**: Applied
- **Target**: FR-005 (replaced)
- **Before**: "lost: 0" when no read was full.
- **After**: Production sent and lost "unknown"; read is a count with the full-read count.
- **Provenance tag**: `Variant C, Section 4 (FR-002) — merged per Change #26`

### Change 27: Steady phase with a successful read between sends
- **Status**: Applied
- **Target**: FR-006 (replaced)
- **Before**: Exit-code counting in one test Run.
- **After**: Steady Run, 20 sends every 30 s, reads every 15 s, gaps recorded, section 3 counting rules.
- **Provenance tag**: `Variant C, Section 4 (FR-003) — merged per Change #27`

### Change 28: Loss accounting by (Run id, message id)
- **Status**: Applied
- **Target**: Section 3 counting-rules list (three bullets appended)
- **After**: S, R, read and lost definitions; unresolved sends; reconciliation only on complete phases.
- **Provenance tag**: `Variant C, Section 4 (FR-002) — merged per Change #28`

### Change 29: Sweep privacy, disclose and contain
- **Status**: Applied
- **Target**: FR-014 (appended paragraph after Change 3)
- **After**: `git check-ignore` record, file names only, files stay local, hazard stated, sweep not blocked.
- **Provenance tag**: `Variant C, Section 5 (NFR-002), remedy as settled in debate — merged per Change #29`

### Change 30: Severity definitions and defect-issue content
- **Status**: Applied
- **Target**: FR-017 last sentence (replaced); FR-018 (appended sentence)
- **Before**: "Each finding gets a severity (high, medium, low) with a one-line reason."
- **After**: Defined high, medium and low; defect issues carry revision, time, reproduction, expected and observed, requirement, text-free evidence, regression expectation, once or repeated, and link to duplicates.
- **Provenance tag**: FR-017 and FR-018 tags name Variant C, Section 4 (FR-009) per Change #30

### Change 31: Completeness status, retention epochs, separate rerun phases
- **Status**: Applied (carried in Change 21's NFR-006 row)
- **Provenance tag**: section 6 tag lists Change #31

### Change 32: Action ledger by write class
- **Status**: Applied
- **Target**: FR-002 (appended sentence after Change 8)
- **After**: Four-class action ledger; an unexpected production write stops the session.
- **Provenance tag**: within the FR-002 block (Change #8 tag); listed here

### Change 33: Three-way done status and the PR command
- **Status**: Applied
- **Target**: FR-023 (replaced); NFR-004 sentence carried in Change 21
- **Before**: "The done record states: nothing from #727 was built; 1.105 is left to #727 (OQ 5)."
- **After**: Done status "completed", "completed with filed defects" or "blocked"; met acceptance lines; nothing from #727 built; then Changes 18 and 19 sentences.
- **Provenance tag**: `Variant C, Section 6 — merged per Change #33; appended sentences from Variant B, Section 4 (FR-015) per Changes #18 and #19`

### Change 34: INV-005, what the ordering guard can see
- **Status**: Applied
- **Target**: FR-008 (appended sentence)
- **Provenance tag**: `Base (original, modified) — sentence appended per Change #34 (INV-005)`

### Change 35: INV-006, screen and `--once` reads never at the same time
- **Status**: Applied
- **Target**: FR-007 (sentence replaced)
- **Before**: "In parallel the owner watches the interactive screen ..."
- **After**: Screen opened after R1, closed before R2, reopened after R2; in FR-010 only after each post-burst read; schedule recorded.
- **Provenance tag**: FR-007 tag names Change #35

### Change 36: INV-007, finish a Run's reads before the next `run-create`
- **Status**: Applied
- **Target**: FR-003 (appended sentence)
- **Provenance tag**: `Base (original, modified) — sentence appended per Change #36 (INV-007)`

### Change 37: INV-008, rows skipped by the parser are not cap loss
- **Status**: Applied
- **Target**: FR-010 (appended sentence)
- **Provenance tag**: within the FR-010 block (Change #11 tag); listed here

### Change 38: INV-009, a smoke send decides the counting method
- **Status**: Applied
- **Target**: FR-006 (appended sentence)
- **Note**: Post-merge fix, see validation item 5.
- **Provenance tag**: within the FR-006 block (Change #27 tag); listed here

### Change 39: INV-010, the message total in the go covers every phase
- **Status**: Applied
- **Target**: FR-002 (appended sentence after Change 32); NFR-008 cap 350 in Change 21
- **After**: 1 + 20 + 1 + 60 + 100 + 130 = 312, go total at most 350. Arithmetic checked.
- **Provenance tag**: within the FR-002 block; listed here

### Change 40: INV-011, "0 of 0" is not a V-8 result
- **Status**: Applied (confirmation only)
- **After**: The sentence "A "matched 0 of 0" row is not a V-8 result: at least one shared id must join." is present in FR-014's Sweep scope paragraph (from Change 1).

### Change 41: INV-012, when a scheduled `latest.json` counts
- **Status**: Applied
- **Target**: FR-014 (appended paragraph after Change 29); defines the "conditions below" of step 2
- **Provenance tag**: `invariant-probe INV-012 — merged per Change #41`

### Change 42: INV-013, production interactive session without `--questions`
- **Status**: Applied
- **Target**: FR-017 (sentence inserted before the severity sentence; "test Run" changed to "test Runs")
- **Provenance tag**: FR-017 tag names Change #42

### Change 43: INV-014, which counts meet REQ-1172001
- **Status**: Applied
- **Target**: FR-005 (appended sentence after Change 26)
- **Provenance tag**: within the FR-005 block; listed here

### Change 44: INV-015, decision when no over-cap burst completes
- **Status**: Applied
- **Target**: FR-011 (appended sentence after Change 14)
- **Provenance tag**: within the FR-011 block; listed here

### Change 45: INV-016, "met by absence" covers the sweep text producers
- **Status**: Applied
- **Target**: FR-013 criterion (a) (appended paragraph after the table paragraph)
- **Provenance tag**: `invariant-probe INV-016 — merged per Change #45`

### Change 46: INV-017, PR path list allows `.dev/tasks/` and the brainstorm folder
- **Status**: Applied (carried in Change 21's NFR-007 row)
- **Provenance tag**: section 6 tag lists Change #46

### Change 47: Stale references and the steady Run
- **Status**: Applied
- **Target**: Section 2 seed-brief paragraph; FR-007; section 12 (base section 11)
- **Before**: "(FR-014)"; "On the test Run:"; first UNVERIFIED bullet "(FR-006)".
- **After**: "(FR-015)"; "On the steady Run, after the steady phase and while it holds fewer than 100 questions:"; "(the FR-006 smoke send settles it)"; new `delivered_at` bullet appended. The other three stale references were removed by Change 7.
- **Provenance tag**: `Base (original, modified) — stale reference (FR-014) corrected to FR-015 per Change #47`, FR-007 and section 12 tags, `invariant-probe INV-005 — merged per Change #47` on the new bullet

### Change 48: Traceability table
- **Status**: Applied
- **Target**: Section 13 (base section 12) table (replaced)
- **After**: Rows for REQ-1172001 to 004, constraints (NFR-001 to NFR-008) and Reuse (FR-022).
- **Provenance tag**: `Base (original, modified) — table content updated per Change #48 ...`

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: PASS. One H1, H2 sections 1 to 13 numbered in sequence, H3 only under H2 (section 3 gets one new H3; section 5 keeps its seven H3 groups). No level gaps, no orphan headings.
- Section ordering: PASS. New section 9 sits between acceptance (8) and risks (10), as the plan places it.
- Document flow: PASS. FR-001 to FR-023 and NFR-001 to NFR-008 appear in order; no FR was renumbered (the plan keeps every FR id), so no renumbering of FR or NFR ids was needed. Only H2 section numbers 9 to 12 moved to 10 to 13. A stray blank line between a provenance tag and the last FR-013 sub-bullet was removed so the list stays one list.
- Front matter: kept valid; provenance header placed directly after it.

### Internal References
- FR references: every FR id cited is one of FR-001 to FR-023. Broken: 0.
- NFR references: every NFR id cited is one of NFR-001 to NFR-008. Broken: 0.
- K-fact references: every K id cited is one of K-1 to K-30. Broken: 0.
- Section references in body text: "section 2", "section 3" and "section 8" all point at the intended sections. Broken: 0.
- OQ references: OQ 1 to OQ 6 all exist. Broken: 0.
- Risk ids R-1 to R-13: defined, not cross-cited.
- Plan-internal references: one found and fixed ("Change 30" in the FR-018 acceptance row). After the fix no body text names a plan Change.
- Note, not changed: the plan's verbatim text labels three paragraphs "(INV-001)", "(INV-002)" and "(INV-003)". These name the invariant-probe findings by id; they are labels from the plan's quoted text, not references the spec must resolve.

### Contradiction Re-Scan
- New contradictions found: 4. All fixed with the smallest wording change; each fix only aligns older base text with a planned change.
  1. Section 1 Purpose, second paragraph: still said 1.105 would "consume this run's evidence file as its input shape" and named "an isolated test Run". This conflicted with Change 7 (no schema, no second file, the procedure is the reuse path) and Change 8 (one Run per phase). Changed to "isolated test Runs, a counts-only record and extract file" and "can reuse this run's record and procedure as its input".
  2. OQ 6 Reason: "named in the #727 comment" conflicted with Change 19 (no 1.105 comment is posted). Changed to "named in the done section (FR-023)", which matches the section 9 debt row.
  3. OQ 3 Decision (Change 8 text): allowed the agent to run the sweep "in the dedicated test terminal", which conflicts with Change 1 ("never run from the isolated test terminal"). Changed to "every scripted step on the test Runs in the dedicated test terminal, and every read-only step (sweep, V-8 diff, counting), the sweep never from that terminal (FR-014)".
  4. FR-006 (Change 38): the smoke send "is not counted in any phase" while FR-021 (Change 7) lists "smoke" as an extract phase. Changed to "is not counted in any measured phase (the extract keeps it as its own smoke phase, FR-021)".
- Observations left as they are (not contradictions, and both tables are plan single-source text): the section 13 traceability table and the "Maps to" columns of sections 6 and 8 are not mirror images (for example NFR-001 maps to REQ-1172002 in section 6, while the section 13 REQ-1172002 row lists NFR-001 only through the Constraints row). Nothing states the opposite; a later editor may wish to align them.
- Re-checked and consistent: the 312-message total and the 350 cap (FR-002, NFR-008, acceptance NFR-008); four test Runs in the go and one steady Run plus three bursts (FR-002, FR-010); production reads only after FR-007 and FR-008 (FR-004, FR-017, R-1); the #954 link in every outcome (FR-015, FR-016, section 7, acceptance FR-016); no #1171 and no 1.105 comment (FR-012, FR-023, OQ 5, section 7).

### Style checks
- Em dashes outside provenance comments: 0. The provenance tags use the em dash because the requested tag format contains it.
- AI model or vendor names: none. The only match for a vendor-like word is the repository name `IronbellyOrg/IronClaude`, which the spec must name for the fork-only rule.

## Summary
- Total changes planned: 48
- Successfully applied: 48
- Failed: 0
- Skipped: 0
- Post-merge fixes: 5 (one broken plan-internal reference, four new contradictions), plus one grammar join in OQ 1 and one blank-line removal
- Post-merge validation: PASS
