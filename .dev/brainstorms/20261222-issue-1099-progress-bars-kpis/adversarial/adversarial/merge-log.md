# Merge Execution Log

## Metadata
- Base: Variant 3 (`haiku:backend`), `variant-3-haiku-backend.md`
- Executor: merge-executor agent
- Plan: `refactor-plan.md` (33 planned changes, auto-approved 2026-12-22T21:20:00Z)
- Merged output: `/home/coder/workspaces/worktrees/IronClaude/issue-1099/.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/adversarial/merged-output.md` (429 lines, limit 650)
- Changes applied: 33 of 33 planned
- Status: success (all changes applied; 3 new contradictions flagged for the orchestrator, see Post-Merge Validation)
- Timestamp: 2026-12-22T21:27:25Z
- Orchestrator overrides followed: front matter uses the fields the orchestrator named (`title`, `issue`, `source`, `base`, `status: draft requirements`, plus the plan's `created`); the plan's `variant: merged` and `status: draft-merged-spec` were replaced by them. `adversarial_status` is left out as instructed.
- Code checked by this executor (read-only, 2026-12-22): `render.py:238` (`FRAME_ROWS = 2`), `render.py:1169` (`MIN_LEDGER_ROWS = 3`), `render.py:1223` (fallback test), `terminal.py:21-24,32,35` (width edges 80/116/160, `truncate`, `block`), `snapshot.schema.json:3,4,6`, `sweep/module.py:410-411` (300 s, 100 s), `observe/sweepfile.py:26` (2 MiB); existence of every other cited file path. All other code facts carry the citation of the debate file or plan line they came from.

## Changes Applied
Validation column key: S = structural integrity, R = references resolve, C = no new contradiction from this change. "OK" means the check passed; a named NC-n points to Post-Merge Validation.

### Change 1: Ten-section layout, title and front matter
- **Status**: Applied (front matter per orchestrator override, see Metadata)
- **Source**: Variants 1 and 2, headings and front matter
- **Target**: whole base (restructure)
- **Before**: no H1, unnumbered H2 sections, front matter `variant/model/persona`
- **After**: H1 title, numbered H2 sections 1-12, front matter with `issue: 1099`
- **Provenance tag**: document header comments (`Provenance`, `Base`, `Merge date`)
- **Validation**: S OK | R OK | C OK

### Change 2: Citation form, one UNVERIFIED label, Source lines
- **Status**: Applied
- **Source**: Variant 2, preamble line 12 and `Source:` lines
- **Target**: preamble and every REQ block
- **Before**: absolute paths, no citation preamble
- **After**: preamble sentence on relative paths, read date and UNVERIFIED; a short-name key for repeated files; each REQ has a `Source.` line naming `issue-summary.md:59`-`64` plus its code lines; absolute path kept only for the live sweep file
- **Provenance tag**: `<!-- Source: Variant 2 (sonnet:analyzer), preamble line 12 - merged per Change #2 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 3: Summary and recommendation with the owner gates
- **Status**: Applied
- **Source**: Round 2 resolutions of all three (C-009, X-004)
- **Target**: section 1 (replace)
- **Before**: hybrid recommendation with a new spec-stage record
- **After**: six numbered points: derive in the sweep, NO central PostgreSQL and NO new running service, brainstorm-only spec milestones, owner gates, triage line not an owner answer (OD-13), the two kept meaning sentences; the "Add one small, explicit spec-stage record" sentence deleted
- **Provenance tag**: `<!-- Source: Base (original, modified) - rewritten per Change #3 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 4: REQ-1099001 active-worktree rule
- **Status**: Applied
- **Source**: Variants 1 and 2 REQ-1099001, Round 2 binding, INV-001, INV-010, INV-014
- **Target**: REQ-1099001 Design and Acceptance
- **Before**: active = non-archived managed package or spec record; scrolling acceptance
- **After**: `changed_paths` and locator binding; folder presence never binds; active = unfinished bound package or incomplete bound brainstorm run (marked as planner consistency fix, part of OD-8); stage-file default to `finishedOrIdleWorktrees`; commit-tasks clause; main checkout labelled; three-part acceptance
- **Provenance tag**: `<!-- Source: Variant 1 (opus:architect) and Variant 2 (sonnet:analyzer), Section 2 REQ-1099001 ... merged per Change #4 ... -->`
- **Validation**: S OK | R OK | C see NC-3

### Change 5: REQ-1099002 stage, total and done
- **Status**: Applied
- **Source**: Variant 2 done rule, Round 2 stage default, INV-002
- **Target**: REQ-1099002 (replace)
- **Before**: specification as stage 1 by default; empty plan `0 tasks`
- **After**: stage index default (OD-7) with positive evidence for stage 1, `package-unbound`, `done/` packages at stage 3 `archived`, empty plan null; debate record of V3's rejection; `_TASK_HEADING` total; latest-`complete`-after-latest-`start` done rule
- **Provenance tag**: `<!-- Source: Variant 2 (sonnet:analyzer), Section 2 REQ-1099002 done rule ... merged per Change #5 -->`
- **Validation**: S OK | R OK | C OK

### Change 6: REQ-1099003 freshness and cadence
- **Status**: Applied
- **Source**: Round 2 C-007, X-001, INV-012
- **Target**: REQ-1099003 and contract field `maxAgeSeconds`
- **Before**: 300 s `maxAgeSeconds` stale limit
- **After**: no new write; one sweep plus one poll; 300 s cadence and 100 s timeout; uninstalled cron line (OD-4); observer 1200 s threshold; one stale clock from `collected.end`; 600 s against 1200 s to OD-4
- **Provenance tag**: `<!-- Source: Base (original, modified) - replaced per Change #6 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 7: REQ-1099004 roll-up, several packages, duplicates
- **Status**: Applied
- **Source**: base REQ-1099004 and rule 6, Round 2 C-002, A-005, X-007, R2-V3 response 6
- **Target**: REQ-1099004 Design (Acceptance kept)
- **Before**: sum of distinct identities; dedupe key included pinned plan
- **After**: base sum kept; grouping by logical package; `+n pkgs`; `FINAL:` package visible at stage 3 `awaiting-final`; tasks only (OD-6). Producer rule 6 key aligned with this grouping (base weakness "different plan hashes count twice", fixed by this change)
- **Provenance tag**: `<!-- Source: Base (original, modified) - base sum and Acceptance kept; X-007 and duplicate grouping added per Change #7 -->`
- **Validation**: S OK | R OK | C see NC-3

### Change 8: REQ-1099005 and REQ-1099006 acceptance
- **Status**: Applied
- **Source**: Variant 1 REQ-1099006, Variant 2 T9 and T15, Round 2 A-015
- **Target**: REQ-1099005 and REQ-1099006
- **Before**: "five storage choices", "four written KPIs", 80/120/160 tests; generic independence acceptance
- **After**: REQ-1099005 Design points at sections 3 and 6 (consistency edit, because Changes 9 and 27 give seven options and eight KPIs); acceptance names sections 3, 5 and 9. REQ-1099006 adds schema path, the one v1 location, the other-dashboard rule, and four acceptance checks
- **Provenance tag**: `<!-- Source: Base (original), Design first paragraph; appended and Acceptance replaced per Change #8 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 9: Storage options lettered, one recommendation, database evidence
- **Status**: Applied
- **Source**: Variant 1 section 3 rows (a)-(g), Variant 2 recorded search
- **Target**: section 3 (restructure)
- **Before**: five unlettered rows; hybrid recommendation; database client UNVERIFIED
- **After**: rows (a)-(g) with the base columns and effort words; "Recommended: (a) only" with OD mapping; database evidence with the eval fixture hit and `telemetry.py:12`; base lines on `probes.py:810-822` and `:793-807` kept
- **Provenance tag**: `<!-- Source: Base (original, modified) - restructured per Change #9 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 10: Contract field list
- **Status**: Applied
- **Source**: base contract; Variant 1 `basis`, `steps[]`, typed stage, `signals`; Variant 2 `phase`
- **Target**: section 4 field bullets
- **Before**: base fields with `maxAgeSeconds`, numeric `stage`
- **After**: root, `project`, `worktrees[]`, `packages[]`, `state` and `reason` codes, `phase` enum, free-string `stage.word`; `maxAgeSeconds` deleted; base "schema carries facts" paragraph kept with the adapter seam; Variant 2 `units[]` recorded as a rejected alternative (plan "Changes NOT Being Made", C-011)
- **Provenance tag**: `<!-- Source: Base (original, modified) - field list merged per Change #10 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 11: Compatibility rule and unknown values
- **Status**: Applied
- **Source**: base paragraph; Round 2 V2 response 10, V3 C-013; Variant 2 R8
- **Target**: section 4 compatibility paragraph
- **Before**: closed-object note, consumers reject unknown majors
- **After**: additive rule, enum clause as own extension, producer exact and consumer projection, null plus reason declared as a deviation, "PROPOSED" header
- **Provenance tag**: `<!-- Source: Base (original, modified) - replaced per Change #11 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 12: Example JSON
- **Status**: Applied
- **Source**: base example plus Variant 1 spec example
- **Target**: section 4 example block
- **Before**: one worktree, base field names
- **After**: two worktrees (`example-spec` with four steps and no packages; `example-impl` with one running package), project totals from worktree 2 only, Change 10 names
- **Provenance tag**: `<!-- Source: Base (original, modified) - example replaced per Change #12 ... -->`
- **Validation**: S OK | R OK | C OK (not validated against a schema file, which does not exist yet)

### Change 13: Producer-rules section, module location, parity tests
- **Status**: Applied
- **Source**: base "Integrity and publication rules"; Variant 1 file list; Variant 2 parser placement; Round 2 new evidence
- **Target**: sub-section renamed "Producer rules"
- **Before**: rules 1-10, no module location
- **After**: intro paragraph on `contracts/progress.py`, call point before the report reduction, regex pin test, parity fixtures with the two recorded differences
- **Provenance tag**: `<!-- Source: Base (original, modified) - "Integrity and publication rules" renamed and introduced per Change #13 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 14: Plan validity, total and pin rules
- **Status**: Applied
- **Source**: base rules 1, 2, 4; Round 2 responses
- **Target**: Producer rules 1, 2, 4
- **Before**: generic plan IDs, plan and ledger pair, pin conflict after start
- **After**: managed-only with `_TASK_HEADING`; `unsupported-plan`; four-file bounded set with `ledger-over-bound`; pre-start re-pin legal, post-start `plan-changed` or `source-changed`. Base sentence on missing and unreadable ledgers kept in rule 1
- **Provenance tag**: `<!-- Source: Base (original, modified) - rules 1, 2, 4 reworded per Change #14 ... -->`
- **Validation**: S OK | R OK | C see NC-2

### Change 15: Done, orphan, blocked and nonconforming-ledger rules
- **Status**: Applied
- **Source**: Variant 2 REQ-1099002 and T4-T6; INV-004, INV-005, INV-006
- **Target**: Producer rule 3
- **Before**: strict parse; later blocked removes completion
- **After**: strict parse with `ledger-truncated`; orphan default (OD-9); blocked and `retrying`; `ledger-nonconforming` with measured rate (OD-10)
- **Provenance tag**: `<!-- Source: Variant 2 (sonnet:analyzer), Section 2 REQ-1099002 and T4-T6, with INV-004, INV-005, INV-006 - merged per Change #15 -->`
- **Validation**: S OK | R OK | C OK

### Change 16: Publication and consumer rules
- **Status**: Applied
- **Source**: Round 2 V3 responses 2 and 12; DA X-009
- **Target**: Producer rules 7 and 8
- **Before**: lockfile plus atomic replace; rollback rejection
- **After**: existing hard-link then in-place `flock` writer, no new lockfile or rename, durability not claimed; session-scoped rollback rule
- **Provenance tag**: `<!-- Source: Variant 2 (sonnet:analyzer), publication facts ... merged per Change #16 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 17: Bounded reads and stage-file open guard
- **Status**: Applied
- **Source**: Round 2 A-008; INV-007
- **Target**: new Producer rule 11
- **Before**: rule did not exist
- **After**: heavy reads only for bound packages inside the 90 s and 100 s limits; guarded `stage.md` open
- **Provenance tag**: `<!-- Source: Round 2 A-008 rows and INV-007 - inserted per Change #17 -->`
- **Validation**: S OK | R OK | C OK

### Change 18: Whole sweep-file size budget
- **Status**: Applied
- **Source**: INV-003
- **Target**: base transport-budget risk bullet (removed) and new Producer rule 12
- **Before**: 256 KiB progress reserve
- **After**: whole-file budget below `SWEEP_FILE_MAX_BYTES`, drop order, live 1,229,720-byte measurement; risk R4 points at it
- **Provenance tag**: `<!-- Source: invariant probe INV-003 - inserted per Change #18 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 19: Quiet-tick guard
- **Status**: Applied
- **Source**: INV-013
- **Target**: new Producer rule 13
- **Before**: rule did not exist
- **After**: `progress` kept out of the fingerprint except through `revision`; test T27
- **Provenance tag**: `<!-- Source: invariant probe INV-013 - inserted per Change #19 -->`
- **Validation**: S OK | R OK | C OK

### Change 20: Observer reader change and locating the sweep file
- **Status**: Applied
- **Source**: base reader paragraph; Round 2 A-010; INV-011
- **Target**: section 4 (append) and section 5 (insert)
- **Before**: reader-change sentence only
- **After**: `SweepRead.progress` with its own version check; main-checkout lookup default with the `--sweep-dir` alternative recorded
- **Provenance tag**: `<!-- Source: Base (original) sentence on the reader; appended per Change #20 ... -->` and `<!-- Source: invariant probe INV-011 - inserted per Change #20 -->`
- **Validation**: S OK | R OK | C OK

### Change 21: Clean every displayed string
- **Status**: Applied
- **Source**: Round 2 A-016 rows
- **Target**: section 5, new bullet
- **Before**: bullet did not exist
- **After**: `sanitize` before width calculation; raw identity kept apart
- **Provenance tag**: `<!-- Source: Round 2 A-016 rows (V1, V2, V3 response 11) - inserted per Change #21 -->`
- **Validation**: S OK | R OK | C OK

### Change 22: Screen placement inside the existing panes
- **Status**: Applied
- **Source**: Round 2 A-009 and N-5 of all three
- **Target**: section 5 first paragraph
- **Before**: "Add progress immediately after the count strip"
- **After**: OBSERVATION pane on the framed screen, `head` on the plain screen; base sentences on questions, session capacity and `view.py` kept; "after the count strip" deleted
- **Provenance tag**: `<!-- Source: Round 2 debate, all three advocates (A-009, C-019) - placement replaced per Change #22 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 23: One height budget, one-line clipping, hidden rows
- **Status**: Applied
- **Source**: Variant 1 section 5 formula; INV-009
- **Target**: section 5 height bullet and Tab/arrow sentences
- **Before**: five-row cap, second "shown" row, Tab and arrow focus
- **After**: one formula using the `render.py:1223` test, one-line clipping, budgets 0/1/n, `+k more`, no focus mode. The base row bullets (Row 1, Row 2, Rows 3-5 with "selection retained") were reduced to one structure bullet, because Row 2 is deleted by this change and the examples move to the Change 24 mock-ups
- **Provenance tag**: `<!-- Source: Variant 1 (opus:architect), Section 5 height formula, with INV-009 - merged per Change #23 -->`
- **Validation**: S OK | R OK | C OK

### Change 24: Width classes and mock-ups
- **Status**: Applied
- **Source**: Variant 1 section 5 columns; Variant 2 width mocks
- **Target**: section 5 width bullet and new mock-up block
- **Before**: 80/120/160 edges, 10/16/20 bars, 20/30/40 labels
- **After**: classes 80-115, 116-159, 160+; V1 columns; mock-ups at 80, 116, 160 copied verbatim from the plan; base accessibility note kept
- **Provenance tag**: `<!-- Source: Variant 1 (opus:architect), Section 5 columns, and Variant 2 (sonnet:analyzer) width mocks - merged per Change #24 ... -->`
- **Validation**: S OK | R OK | C see NC-1, NC-2

### Change 25: Row order and unknown, zero and stale display
- **Status**: Applied
- **Source**: Round 2 C-024, C-025
- **Target**: section 5 display bullet
- **Before**: unknown glyph track, zero denominator `0 tasks`
- **After**: order blocked, stage, identity; computed percent; reason words; `n/?`; empty plan unknown; `0 active`; stale; `known tasks`
- **Provenance tag**: `<!-- Source: Base (original, modified) - display bullet replaced per Change #25 ... -->`
- **Validation**: S OK | R OK | C see NC-1, NC-2

### Change 26: Display switch and snapshot export
- **Status**: Applied
- **Source**: Variant 1 REQ-1099001 and section 5 export
- **Target**: section 5, two bullets
- **Before**: bullets did not exist
- **After**: band follows `show_sweep`, sweep-off golden; snapshot gains optional root `progress`
- **Provenance tag**: `<!-- Source: Variant 1 (opus:architect), Section 2 REQ-1099001 and Section 5 export - merged per Change #26 -->`
- **Validation**: S OK | R OK | C OK

### Change 27: Compact KPIs
- **Status**: Applied
- **Source**: base KPI table; Variant 1 and Variant 2 KPI tables
- **Target**: section 6 table
- **Before**: four KPIs; age stale at `maxAgeSeconds`
- **After**: eight KPIs with contract sources; width rule; exclusion sentence kept; age sentence kept with its stale clause pointed at REQ-1099003 (consistency edit, `maxAgeSeconds` deleted by Changes 6 and 10)
- **Provenance tag**: `<!-- Source: Base (original, modified) - table merged per Change #27 ... -->`
- **Validation**: S OK | R OK | C see NC-3

### Change 28: Spec-stage sub-progress
- **Status**: Applied
- **Source**: Variant 1 section 7; Round 2 resolutions; Variant 2 option S2
- **Target**: section 7 (replace)
- **Before**: new `spec-progress.json` writer as the v1 source
- **After**: four brainstorm milestones, binding rule, `missing` default (OD-12), other routes unknown; base writer design and V2 wave marker as a "Later option (owner-gated, OD-3)"; base seed-brief citation kept
- **Provenance tag**: `<!-- Source: Variant 1 (opus:architect), Section 7 ... replaced per Change #28 -->`
- **Validation**: S OK | R OK | C OK

### Change 29: Risks and open questions with ids
- **Status**: Applied
- **Source**: base bullets; Variant 1 risks; Variant 2 R1-R8; INV measurements
- **Target**: section 8
- **Before**: unnumbered bullets, 256 KiB reserve
- **After**: R1-R12 plus R-commit; R1 updated to drop the database and writer items that Changes 9 and 16 now settle; R6 corrected to 3 of 35
- **Provenance tag**: `<!-- Source: Base (original, modified) - restructured with risk ids per Change #29 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 30: One owner-decision list
- **Status**: Applied
- **Source**: base decisions 1-5; Variant 1 D1-D5; Variant 2 D1-D6; INV items
- **Target**: section 9
- **Before**: five decisions
- **After**: table OD-1 to OD-13, each with what each answer does; opening "None of these is answered; recommendations are not consent"; defaults marked as not owner answers
- **Provenance tag**: `<!-- Source: Base (original, modified) - replaced per Change #30 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 31: Test plan with ids, fixtures and named test files
- **Status**: Applied
- **Source**: Variant 1 F1-F10 and test files; Variant 2 T1-T16; base rows; INV fixtures
- **Target**: section 10
- **Before**: 15 unnumbered rows including atomic-replace and kill rows
- **After**: base opening kept; T1-T31 table exactly as enumerated in the plan; file map; T27 file UNVERIFIED; closing sentence without the parser-reuse decision
- **Provenance tag**: `<!-- Source: Base (original, modified) - table replaced per Change #31 ... -->`
- **Validation**: S OK | R OK | C OK

### Change 32: Invariant resolutions table
- **Status**: Applied
- **Source**: `invariant-probe.md`
- **Target**: new section 11
- **Before**: section did not exist
- **After**: 14-row table (id, severity, requirement, where, fixture) in plan order, with owner marks for INV-001, -002, -004, -006; note that INV-015 to INV-025 were already addressed. "Where" names spec sections instead of plan change numbers
- **Provenance tag**: `<!-- Source: invariant probe (invariant-probe.md) ... appended per Change #32 -->`
- **Validation**: S OK | R OK | C OK

### Change 33: Debate record paragraph
- **Status**: Applied
- **Source**: `base-selection.md` metadata and margin analysis; INV summary
- **Target**: new section 12
- **Before**: section did not exist
- **After**: the plan's paragraph verbatim
- **Provenance tag**: `<!-- Source: base-selection.md metadata and margin analysis, invariant-probe.md summary - appended per Change #33 -->`
- **Validation**: S OK | R OK | C OK

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: PASS. One H1; H2 sections numbered 1-12 in plan order; H3 only under H2 (six REQ headings under section 2, "Producer rules" under section 4). No level gaps, no orphaned sub-sections. Checked with a heading listing of the file.
- Section ordering: PASS. Order matches Change 1 (1 Summary ... 10 Test plan, 11 Invariant resolutions, 12 Debate record).
- Document flow: PASS. Front matter first, then provenance header comments, then the H1; every section and significant block carries a provenance comment.
- Length: 429 lines (limit 650).

### Internal References
- Method: every reference of the forms "section N", REQ-1099NNN, OD-N, "Producer rule N", TN, RN / R-commit and INV-NNN was extracted from the body (comments, headings and code blocks excluded; defining table cells and risk labels excluded) and checked against its definition in the file.
- Total references: 118
- Resolved: 118 (114 to definitions inside the merged file; 4 point at source files by design: INV-015, INV-016 and INV-025 at `invariant-probe.md`, "Variant 2 R5" at `variant-2-sonnet-analyzer.md`)
- Broken: 0

### Contradiction Re-Scan
- Baseline: X-001 to X-017 of `diff-analysis.md`. All of them that the plan resolves are resolved in the merged text (X-001 1200 s threshold; X-002 watcher word display only; X-003 start-before-complete rule; X-004 no new write in v1; X-005 brainstorm milestones; X-006 grouping by logical package; X-008 pre-start re-pin legal; X-009 existing writer kept; X-010 null plus reason declared; X-011 reader change stated; X-012 and X-015 no focus mode; X-013 over bound is unknown; X-014 not carried; X-016 empty plan null; X-017 no default-off switch). X-007 is carried with the new tension NC-3.
- New contradictions introduced: 3. All three come from the plan's own text, not from executor wording; they are reported, not fixed, because fixing them would mean choosing a rule the plan does not state.
  - **NC-1 (Low)**: section 5, 116-column mock-up shows `5/10 tasks` beside `+?` and `known 2/3`, while the "Order and states" bullet says partial coverage labels the fraction `known tasks` (the 160-column mock-up does). Source: Change 24 mock-up against Change 25.
  - **NC-2 (Medium)**: section 5, the 116-column row `plan changed 4/? tasks` and the rule "`n/?` when only the numerator is known" against Producer rule 4, which gives `plan-changed` null counts (and `packages[].tasks` is all-or-null in section 4). Which numerator, if any, is shown for a known reason is undefined. Source: Changes 24 and 25 against Changes 10 and 14.
  - **NC-3 (Medium)**: meaning of `awaiting-final`. REQ-1099004 says a to-do package with `FINAL:` stays visible at stage 3, phase `awaiting-final`; section 6 defines Awaiting final as all tasks complete and no `FINAL:`; REQ-1099001 counts a package as finished (worktree not active) once `FINAL:` is written, so it is unclear whether a `FINAL:` package keeps a visible row. Source: Change 7 against Changes 4 and 27.

## Summary
- Total changes planned: 33
- Successfully applied: 33
- Failed: 0
- Skipped: 0
- Consistency edits made while applying (each logged under its change): REQ-1099005 option and KPI counts pointed at sections 3 and 6 (Change 8); Producer rule 6 dedupe key aligned with REQ-1099004 (Change 7); "of a nonempty plan" in Producer rule 5 (Change 5); base row bullets reduced (Change 23); KPI age sentence stale clause (Change 27); R1 evidence list (Change 29); test-plan closing sentence (Change 31).
- Post-merge validation: structural PASS; references 118 total, 118 resolved, 0 broken; contradiction re-scan found 3 new contradictions (NC-1 Low, NC-2 Medium, NC-3 Medium), escalated to the orchestrator for a plan decision.
- Owner decisions: all 13 (OD-1 to OD-13) stay open in section 9; none is stated as settled.

## Orchestrator resolution of NC-1 to NC-3 (after the merge executor returned)

Each fix aligns the weaker text with a rule that the merged specification already states elsewhere; no new rule is added. Each edited sentence carries a bracketed note in `merged-output.md`.

- NC-1 (Low): the 116-column mock-up now reads `5/10 known tasks`, as the 160-column one and the "Order and states" rule do.
- NC-2 (Medium): the 116-column row now reads `plan changed` with no counts, and the "Order and states" rule says a known reason replaces the bar and the counts because Producer rule 4 gives those states null counts; `n/?` is kept only for a valid ledger with an unknown plan total.
- NC-3 (Medium): REQ-1099004 now says a package with `FINAL:` is finished (REQ-1099001), is not counted under Awaiting final (section 6) and keeps phase `complete` until the archive moves it. Consequence the owner may want to rule on: a worktree whose only package carries `FINAL:` drops out of the active count and gets no row until archived.
- Re-check: after the three edits no contradiction from the re-scan list remains open in the lines that were edited; a second full re-scan was not run.
