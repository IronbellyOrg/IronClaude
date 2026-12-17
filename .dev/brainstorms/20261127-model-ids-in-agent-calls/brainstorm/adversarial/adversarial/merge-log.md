# Merge Execution Log

## Metadata
- Base: Variant 2 (haiku:refactorer)
- Executor: merge-executor agent
- Plan: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/adversarial/refactor-plan.md
- Output: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-model-ids-in-agent-calls/brainstorm/adversarial/merged-output.md
- Changes applied: 21 of 21 planned (0 failed, 0 skipped)
- Status: success, with 2 items escalated to the orchestrator (see Escalations)
- Timestamp: 2026-11-27 (UTC 18:28 at the start of the merge)
- Method: base copied to the output path with `cp`, then each change applied in plan order with Edit; a final read-only validation pass ran after all edits.

Numbering note: the merged document numbers FRs continuously, FR-001 to FR-072. The plan's changes map as follows: Change 2 = FR-001 to FR-003; Change 4 = FR-004 to FR-007; Change 5 = FR-008 to FR-013; Change 7 = FR-014 to FR-017; Change 8 = FR-018 to FR-025; Change 9 = FR-026; Change 10 = FR-027 to FR-034; Change 11 = FR-035 to FR-045; Change 12 = FR-046 to FR-060; Change 13 = FR-061 to FR-072. NFR-001 to NFR-010 and D1 to D13 are as in the plan.

## Changes Applied

### Change 1: Front matter, contents, glossary and evidence marks
- **Status**: Applied
- **Source**: Variant 3, Section 0; Variant 1, Section 0
- **Target**: Base header lines (replace Lens and Status lines); new Section 0 (insert)
- **Before**: Title, Status, Date, Lens, Parent, Output scope lines; no glossary, no contents, no marks.
- **After**: Provenance comments; new title; status line says nothing was run or approved; Summary block (six answers; added because the merge brief requires a short summary at the top); contents list; Section 0 with FR, NFR and D conventions, glossary (alias, tier id, named id, native id, picker id, park, served), marks PROVEN, CITED and UNVERIFIED, assumptions A1 to A4 (A4 says 30 calls per run is quoted, not measured), and a line explaining that INV, S, C, X and A ids point to the debate files.
- **Provenance tag**: `<!-- Source: Variant 3, Section 0 (conventions, glossary, assumptions A1 to A4) and Variant 1, Section 0 (evidence marks) per Change 1 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 2: Decision and evidence boundary
- **Status**: Applied
- **Source**: Base Boundary; Variant 1 Section 1 P2 and Section 9; invariant resolution INV-026
- **Target**: Base "Boundary" (restructure)
- **Before**: Choice paragraph, FR-001 to FR-003 with no Accept lines, no stage-one wording, no entry point, no starting issues.
- **After**: Choice paragraph kept; STAGE ONE sentence (does not reach the 13 models in Tiers 1 to 4); entry-point paragraph (`preflight_models`, no new command verbs); starting-issues paragraph (384, 488, 489, 516, 523, 546, 551, Coder 445, 477, 494, one clause each); dependency sentence; FR-001 to FR-003 each with an Accept line.
- **Provenance tag**: `<!-- Source: Base (original, modified): Boundary section; FR-001 to FR-003 given Accept lines; ... per Change 2 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 3: Section 1 status table
- **Status**: Applied
- **Source**: Variant 1 Section 2.1; Variant 3 Section 1.1; enrichment failover-research.md
- **Target**: Base S1 table (insert rows)
- **Before**: 3-column table, 10 rows.
- **After**: 4-column table (Work, State, Effect, Evidence), original 10 rows kept, 6 rows added: IronClaude 384, 488, 516, 523, the issue 392 fallback table (UNVERIFIED) and "Anything in progress: NONE FOUND". Dates were checked against failover-research.md (384 closed 2026-11-05; 488 closed 2026-11-17; 516 merged 2026-11-12; 523 closed 2026-11-24; 392 and 481 on 2026-11-10; Coder 494 closed 2026-11-12). The Coder 445, 477 and 494 sentences were kept.
- **Provenance tag**: `<!-- Source: Base (original, modified): S1 table kept with all 10 rows; Evidence column added ... per Change 3 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK
- **Note**: the plan said "add a third column"; the base table already had three columns, so the result has four.

### Change 4: Named-fallback requirements
- **Status**: Applied
- **Source**: Variant 1 Section 2.2; Base FR-004 to FR-006; invariant probe INV-006
- **Target**: Base S1 after FR-006 (insert one FR, amend FR-004)
- **Before**: FR-004 to FR-006, no Accept lines.
- **After**: FR-004 amended with the window and parked-model caveat; new FR-005 (worked Sonnet 5.5 case: tier1b, gpt-6.1-sol then muse-wonder-full-1.0, UNVERIFIED until a live check, Accept: no Opus id in the tier1b list); base FR-005 and FR-006 renumbered FR-006 and FR-007 with Accept lines.
- **Provenance tag**: `<!-- Source: Base (original, modified): FR-004 amended ... Change 4 -->` and `<!-- Source: Variant 1, Section 2.2 ... -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 5: Evidence capture and join rules
- **Status**: Applied
- **Source**: Base FR-007 to FR-009; Variant 1 FR-002, FR-006; Variant 3 FR-031, FR-002, Section 8.1; invariant probe INV-001, 002, 003, 005, 008, 012, 015, 016
- **Target**: Base S1 FR-007 to FR-009 (replace and split)
- **Before**: Three FRs; statuses INVALID-MODEL-SUBSTITUTION and INVALID-MODEL-UNKNOWN; isolation test paragraph.
- **After**: Six FRs, FR-008 to FR-013. Run record fields (route closed set, effective effort, `model_data` version at the start and end, `claude --version`); evidence rule (only `RESPONSE backend served model=`, normalization, first smoke output defines the spelling, exit success and output); one status crosswalk (AMBIGUOUS dropped); join (dedicated proxy, upstream `CCSESSION_GATEWAY_URL`, runner starts it and drains stderr, serialized calls, poll health until `active` is 0, missing file is size 0, rotation, line-count cross-check, no served line is UNKNOWN); isolation test and stop rule with both positions written (advocates 1 and 3 versus advocate 2); cross-cell state (park wait, replacements capped at two, no very large `CCSESSION_FAILS_BEFORE_SWITCH`, `ANTHROPIC_DEFAULT_*` in `env_vars`). Proxy line numbers (620 to 629, 651) are cited as "per the invariant probe" and were not re-read.
- **Provenance tag**: `<!-- Source: Base (original, modified): FR-007 to FR-009 replaced by six FRs (FR-008 to FR-013) per Change 5; ... -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 6: Policy-test impact tables
- **Status**: Applied
- **Source**: Variant 3 Sections 2.1, 2.4, 2.5
- **Target**: Base S2 after the four-check table (insert two sub-blocks)
- **Before**: Four-check table and three example sentences only.
- **After**: 2.1 table of all eleven tests (audit-scanner pin, reflect default alias, allow-list entries and pin map, mapping document, three unaffected, plus the four checks); 2.2 edge-case table with Variant 3's eight rows plus three preflight rows (empty list, single id, log file not yet existing). Test names labelled proposals. Variant 3's wording "test aimed at frontmatter that nothing reads" was not copied.
- **Provenance tag**: `<!-- Source: Variant 3, Section 2.1 ... per Change 6 -->` and `<!-- Source: Variant 3, Section 2.4 ... -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 7: Id authority, no third list
- **Status**: Applied
- **Source**: Base FR-010, FR-011; Variant 3 FR-010; invariant resolution INV-014; round 2 advocates 2 and 3
- **Target**: Base S2 FR-010 and FR-011 (replace)
- **Before**: Two FRs naming a "maintained catalog".
- **After**: Sub-heading 2.3 and FR-014 to FR-017. No new file; list computed from `review-tiers.default.json` with ordered `assign_aliases`; drift test reads the bundled file and compares only used models; runtime uses the live picker plus the smoke call; both positions on the runtime mapping recorded; plain statement on tier membership and Ember (D2, UNVERIFIED); locator for `models.py` as a first task. Facts from the advocates (`gateway_alias` is only the sanitizer; locator precedent in `doctor.py` and `install_ccsession.py`) are marked "re-verify" because the merge did not re-read them.
- **Provenance tag**: `<!-- Source: Base (original, modified): FR-010 and FR-011 replaced by FR-014 to FR-017 per Change 7; ... -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 8: Id rules, tier text, native ids, never-Opus
- **Status**: Applied
- **Source**: Base FR-012 to FR-016; Variant 3 FR-011, 013, 014, 016, Section 2.2; Variant 1 N5, N8, Section 3.4
- **Target**: Base S2 FR-011 to FR-016 (replace and split)
- **Before**: Five FRs (dated ids; Agent-call values; worker pins and tier-text; negative fixtures; audit-scanner and reflect).
- **After**: Sub-heading 2.4 and FR-018 to FR-025: allowed frontmatter forms; tier-text rule limited to the model line; `DATED_ID` with check 3 unchanged and check 4 changed narrowly; never-Opus computed from resolved tiers with the legacy set labelled; Agent-call values limited to the tool schema; mutation test; fixtures; audit-scanner and reflect assertions. No `eval_only` flag. Base text kept inside the matching FRs.
- **Provenance tag**: `<!-- Source: Base (original, modified): FR-012 to FR-016 replaced and split into FR-018 to FR-025 per Change 8; ... -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 9: Safe migration order
- **Status**: Applied
- **Source**: Base S2 migration steps; Variant 1 Section 3.4; Variant 3 Section 2.6
- **Target**: Base S2 migration list (restructure)
- **Before**: Six unlabelled steps.
- **After**: Sub-heading 2.5; six steps in base order labelled issue 915 (1 to 4) and issue 916 (5 and 6); steps 1 to 3 touch no agent, command or skill file; step 1 lists the additive items; step 4 begins with owner approval in chat for D1; step 5 is the canary; FR-026 with the after-every-step pytest command. The three test paths were checked and exist (`ls`, 2026-11-27).
- **Provenance tag**: `<!-- Source: Base (original, modified): "Safe migration order" six steps kept in base order ... per Change 9 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK
- **Note**: in step 1 the base words "catalog-validation" became "maintained-list validation", so the step does not suggest a catalog file (Change 7 forbids one).

### Change 10: Section 3 access and the preflight function
- **Status**: Applied
- **Source**: Base S3 FR-017 to FR-020; Variant 3 FR-021, FR-024, Section 3; Variant 1 FR-012, FR-013; invariant probe INV-005, INV-019
- **Target**: Base S3 (replace FR-018 and FR-019, extend FR-017, keep FR-020)
- **Before**: Four FRs including an unconditional stop on listing absence.
- **After**: FR-027 to FR-034: dispatch-boundary location; LISTED is never SERVED and UNLISTED is not unavailable; smoke at real effort with EFFORT_REJECTED and one named constant; one `preflight_models` definition with the fixed message; failure classes and one crosswalk, mid-run 4xx is FAILED_UNSERVED; edge cases (empty list, single id, log file missing, floor of three); outside ccsession is UNSERVED; no alias replacement.
- **Provenance tag**: `<!-- Source: Base (original, modified): S3 FR-017 to FR-020 replaced by FR-027 to FR-034 per Change 10; ... -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 11: Section 4 stage one, one run number, expansion rule
- **Status**: Applied
- **Source**: Base S4; Variant 3 FR-030; invariant resolution INV-026; probe INV-011, INV-028
- **Target**: Base S4 (replace FR-021 and FR-023, amend FR-022 and FR-024, add FRs)
- **Before**: FR-021 to FR-024, one bundled FR-023.
- **After**: Title "(STAGE ONE)"; FR-035 to FR-045; the C0 to C3 table kept; one arithmetic block (12 attempts, 60 card evaluations, 360 + 4 = 364 calls, ceiling 14 attempts and 424 calls, Ember miss gives 9 attempts and 273 calls); plan guard at 30 runs; expansion rule (13 models cannot be reached; GLM-5.3, Grok 4.7 and text-only first; Opus only if owner-named); Decide gate; judge evidence only.
- **Provenance tag**: `<!-- Source: Base (original, modified): S4 retitled STAGE ONE; ... per Change 11 ... -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK
- **Note**: the dropped alternatives (24 runs, 720 and 744 calls, "about 2 percent", the 18-run recompute) are not in the merged document, so there is no second run count.

### Change 12: Section 5 mechanism, probe result, route tests
- **Status**: Applied
- **Source**: Base S5; Variant 1 Section 7; Variant 3 Section 5.4, FR-051, FR-052; enrichment agent-call-probe.md; round 2 advocate 3; invariant probe INV-005, INV-029
- **Target**: Base S5 (replace FR-025's last sentences, add probe block, extend route tests)
- **Before**: FR-025 to FR-030, with one vague closing phrase in FR-025.
- **After**: FR-046 to FR-060: route (d) through `ClaudeProcess`; concrete tool-profile rule (replaces the vague phrase); negative write test with both positions; child-environment test; effort mechanism as an UNVERIFIED first task; reflect separation; probe block "Agent-call probe result (observed 2026-11-27)" stated as in agent-call-probe.md (refused by the tool's own input check, allowed values sonnet, opus, haiku, fable, PROVEN for this build; UNVERIFIED items; build number not recorded); route table with (a) CLOSED, (b), (c), (e) UNVERIFIED, (d) SELECTED and the pilot ids; rules for routes (b), (c), (e); named-id adoption gate; cheap-first order with stop gate; re-probe rule and the three re-tests with the pilot id in place of the probe's test id.
- **Provenance tag**: `<!-- Source: Base (original, modified): S5 FR-025 kept except its one vague closing phrase ... per Change 12 ... -->` and `<!-- Source: Base (original, modified): new probe block from enrichment agent-call-probe.md ... -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 13: Section 6 agent refactor
- **Status**: Applied
- **Source**: Base S6; Variant 3 Sections 6.2, 6.3; Variant 1 Section 8.1, FR-027, FR-028; invariant probe INV-009, 010, 013, 022, 027, 028, 030
- **Target**: Base S6 (replace FR-031 and FR-033, add FRs, keep others with edits)
- **Before**: FR-031 to FR-035 with an inline five-item decision list in FR-032.
- **After**: FR-061 to FR-072: inventory table with full absolute paths (12 sonnet, 2 opus, 3 pins) and 16 edit points; explicit outcome with `model: inherit` as a proposal tied to D3 and both positions on X-008; batch order (gate, pins, canary, audit family with the scanner test, reviewer family, workflow-reviser with mirror and sc-bare-review, opus agents after D6, the 33 last); override inventory; call-site aliases (D12); outside-ccsession gate with advocate 1's view from round 2; production gate (D4); plugin mirror check; batch pull request contents; effort settings; Sonnet recommendation for the two opus agents; pointer to the Owner decisions list (the inline list was removed).
- **Provenance tag**: `<!-- Source: Base (original, modified): S6 FR-031 to FR-035 replaced and extended into FR-061 to FR-072 per Change 13; ... -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK (see Escalations 1 and 2)

### Change 14: Parent/sub-issue split
- **Status**: Applied
- **Source**: Base "Split"; Variant 3 Section 7; Variant 1 Section 9
- **Target**: Base "Parent/sub-issue split" (restructure)
- **Before**: Prose paragraph.
- **After**: Two-column table (915 and 916 contents with FR pointers), base sentences kept, done-when lines for both issues, dependency sentence, list of separate later issues, Decide outside both issues with "whether one exists is UNVERIFIED".
- **Provenance tag**: `<!-- Source: Base (original, modified): "Parent/sub-issue split" restructured ... per Change 14 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 15: Acceptance structure
- **Status**: Applied
- **Source**: Variant 3 Section 0 convention; Base NFR-001 to NFR-008
- **Target**: Whole base, then NFR section
- **Before**: FRs without Accept lines; bundled FR-019 and FR-023; NFR-001 to NFR-008.
- **After**: All 72 FRs numbered continuously with no gaps and 72 Accept lines (one per FR); base FR-019 and FR-023 split; NFR-001 to NFR-008 kept; NFR-009 and NFR-010 added; acceptance paragraph kept, including "This document does not claim those gates have run".
- **Provenance tag**: `<!-- Source: Base (original, modified): NFR-001 to NFR-008 kept; NFR-009 and NFR-010 added ... per Change 15 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 16: Test inventory
- **Status**: Applied
- **Source**: Variant 3 Section 8, Section 2.5
- **Target**: New section after NFR, before Risks (insert)
- **Before**: Section did not exist.
- **After**: Four tables (failover attribution and evidence, unserved model, effort rejection, policy route and agent tests). Reuse of `shim` (line 883) and `StandInGateway` (line 745) in `tests/unit/test_ccsession_tiers.py`, both checked with grep. Labelled "proposals, not coverage"; `tests/evals/` UNVERIFIED. Removed on purpose: the Agent-call enum snapshot test, the AMBIGUOUS-window test, the `count_model_aliases` frontmatter test and tests for Variant 3 FR-061. Live tests carry a skip marker.
- **Provenance tag**: `<!-- Source: Variant 3, Section 8 (8.1 failover attribution, 8.2 unserved model, 8.3 effort rejection) and Section 2.5 ... per Change 16 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 17: Navigation, cross-references and consistency pass
- **Status**: Applied
- **Source**: Variant 1 and Variant 3 navigation style
- **Target**: Whole merged spec
- **Before**: No contents, no cross-references.
- **After**: Contents list; "see section N" and FR pointers throughout (preflight to statuses, migration to owner decisions, 916 gates to D4 and D5, arithmetic to section 4); reference check run by script (see Post-Merge Validation). Two reference texts were fixed during the pass (FR-052 pointed to a section that does not exist; FR-060 pointed to an NFR that does not cover it).
- **Provenance tag**: none of its own (editing pass)
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 18: Risks table
- **Status**: Applied
- **Source**: Base Risks; Variant 3 Section 9; Variant 1 Section 11; invariant probe
- **Target**: Base Risks (append rows)
- **Before**: 7 rows.
- **After**: 7 base rows kept (the word "Catalog" in row 4 became "Maintained-list"); 22 rows added: 10 from Variants 3 and 1 and 12 from the probe (INV-002, 003, 005, 008, 012, 016, 020, 023, 027, 028, 022, 030). Rows on dropped designs (mode confusion) were not copied; the Variant 1 "catalog stale" row was restated as "the id list goes stale" because no catalog file exists.
- **Provenance tag**: `<!-- Source: Base (original, modified): Risks table, 7 base rows kept; rows appended ... per Change 18 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK
- **Note**: likelihood and impact for probe rows that the debate did not rate are marked "(estimate)", and a sentence under the table says the merge executor set them.

### Change 19: Not built yet
- **Status**: Applied
- **Source**: Variant 1 Section 10; Base "Skipped deliberately"
- **Target**: New section after Risks (insert)
- **Before**: One base sentence.
- **After**: Nine bullets with reasons (model-policy hook, proxy request-id line, failover off switch, installer rendering, models and grids beyond stage one and unnamed Opus cells, Decide module, dashboard, reflect launch contract, catalog and role map and resolver verbs).
- **Provenance tag**: `<!-- Source: Variant 1, Section 10 ("Not built yet (on purpose)") and Base "Evidence" sentence "Skipped deliberately", per Change 19 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 20: Evidence locations and UNVERIFIED list
- **Status**: Applied
- **Source**: Base "Evidence"; Variant 3 Section 10; Variant 1 Section 0
- **Target**: Base "Evidence" (amend) plus new "UNVERIFIED list" (insert)
- **Before**: Four source anchors and one UNVERIFIED sentence.
- **After**: Source anchors kept without line numbers, plus `review-tiers.default.json` and the debate and enrichment files by absolute path; a numbered UNVERIFIED list of 20 items, each with the test or decision that settles it (the plan's 19 items plus the agent-count difference); build number gap stated.
- **Provenance tag**: `<!-- Source: Base (original, modified): "Evidence locations and remaining unknowns" ... per Change 20 -->` and `<!-- Source: Variant 3, Section 10 ... per Change 20 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 21: Owner decisions list
- **Status**: Applied
- **Source**: Variant 2 FR-032; Variant 1 Section 8.4; Variant 3 Section 6.4; invariant resolution; debate C-029
- **Target**: New last section (insert); FR-032's inline list removed (done in Change 13)
- **Before**: Five decisions inline in FR-032.
- **After**: Last section with the plan's D1 to D13 table text, then the probe summary paragraph, the split pointer and the UNVERIFIED pointer, in the order the plan states. All approvals are stated as chat answers recorded by the agent, never a file the owner writes.
- **Provenance tag**: `<!-- Source: Variant 2 FR-032 ... union of the three lists per Change 21 and debate row C-029 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: OK. One H1 (the title, after the provenance comments), then H2 sections and H3 sub-sections; no level gap (checked with `grep -n '^#'`).
- Section ordering: OK. Summary; 0; Decision and evidence boundary; 1 to 6; Parent/sub-issue split; NFR; Test inventory; Risks; Not built yet; Evidence locations; UNVERIFIED list; Owner decisions list (last). Section 2 holds 2.1 to 2.5 and section 5 holds the probe block as an H3.
- Document flow: OK. The Summary answers the six questions first and the details follow; the Owner decisions list is last.
- Em dashes: 0 (also 0 en dashes). Banned vague words ("appropriate", "as needed", "properly", "adequate", "should consider", "might", "various", "etc.", "best practices", "industry standard"): 0 after one provenance comment was reworded.
- Opus as a recommended default: none. Every Opus mention is a rule against it, a fact (opus maps to tier1a), the existing two `opus` agents, or the reflect default flagged for the owner (D11).
- Every FR has an Accept line: 72 FR definitions, 72 Accept lines.

### Internal References
- Total references: 356 occurrences (FR 259, NFR 21, D 76), 95 unique ids (FR-001 to FR-072, NFR-001 to NFR-010, D1 to D13).
- Resolved: 356
- Broken: 0. Two broken pointers were found by reading during the pass and fixed (FR-052 pointer to a non-existent "Route tests" section; FR-060 pointer to NFR-010, which is about the log parser).
- External ids: INV-nnn (21 unique), and S, C, X and A ids are cited only as sources; Section 0 says they point to the debate files, which are listed by absolute path under Evidence locations.
- FR pointers were spot-checked against their definitions: FR-030 (preflight), FR-043 (expansion rule), FR-028 and FR-029 (list and smoke), FR-011 (join), FR-050 (effort), FR-058 and FR-060 (route adoption and re-test), FR-061 to FR-072 (916). All correct.

### Contradiction Re-Scan
- New contradictions introduced: 0 after the fixes below.
- Run counts: one set only (12 attempts, 60 card evaluations, 360 + 4 = 364 calls, ceiling 14 attempts and 424 calls, Ember miss 9 attempts and 273 calls). A grep for 24 runs, 720, 744, 18 runs, 1,170 and 39 runs found none.
- Model lists: one list (Wonder, Sol, Ember, native Sonnet 5.5) in the summary, FR-035, the C0 to C3 table and D2.
- Route ranking: route (d) is selected everywhere; the uses in FR-055 and the test order in FR-059 do not rank routes against each other, and FR-056 forbids automatic fallback.
- Canary: the plan says "one agent" in migration step 5 (Change 9) and names two agents in Change 13. Resolved in favor of the plan's batch order: FR-063 says `eval-run-reporter` first and `eval-docs-loader` next, and step 5 stays "one agent". Logged here as an interpretation.
- Catalog wording: the base used "catalog" in places (migration step 1, risk row 4, policy table cells) while Change 7 says no catalog file exists. The migration step and the risk row were reworded; the base policy-table cells that say "catalog-validated" (check 3 and check 4 rows) were left as base text and are explained by FR-014 (a static list check). This is a residual wording difference, not a design conflict.
- Probe result: stated identically in the Summary, section 5 and the Owner decisions list (refused by the tool's input check, allowed values sonnet, opus, haiku, fable, route (a) closed, tier-id refusal and newer-build widening UNVERIFIED).

## Escalations to the orchestrator
1. Agent count. The plan and the research say 50 agents (51 files, `README.md` not an agent) and 33 with no model line. A read-only re-count on 2026-11-27 of `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/agents/` found 50 Markdown files including `README.md`, so 49 agent files, 17 with a model line and 32 without (the folder's 51st entry is `__init__.py`). The merged spec keeps the plan's 50 and 33 as the research figure and states the discrepancy in the Summary, in section 6 (FR-061) and in UNVERIFIED item 20. The plan's partition and D3 text still say "50" and "33"; the orchestrator or the owner should decide whether to correct them.
2. Per-call alias line. The plan names `src/superclaude/skills/sc-adversarial-protocol/SKILL.md` line 1972 as a per-call alias. The line read on 2026-11-27 holds `model: "opus or sonnet (highest available)"`, which looks like prose and not a launch value. FR-065 lists it with its status marked UNVERIFIED; `sc-recommend/SKILL.md` line 73 (`model: haiku`) was confirmed.

## Verification done by the executor (read-only)
- Test files exist: `tests/skills/test_model_alias_policy.py`, `tests/skills/test_issue_worker_agents.py`, `tests/unit/test_ccsession_tiers.py`; the data file `src/superclaude/cli/review/data/review-tiers.default.json` exists.
- Plugin agents: 22 files, 9 identical to their source, 13 differ; only `workflow-reviser.md` has a model line (`sonnet`) and it matches its source.
- `sc-bare-review/SKILL.md` line 5 is `model: sonnet`; `plugins/superclaude/agents/workflow-reviser.md` line 6 is `model: sonnet`; `effort:` lines exist only in `implement-retry-adviser.md` (high) and `issue-worker-t3.md` (low).
- Not re-read, so marked "re-verify" in the spec: proxy line numbers (58, 90, 327 to 387, 620 to 629, 651), `process.py` lines 150 to 154 and 163 to 164, `models.py` function behavior, and the `doctor.py` and `install_ccsession.py` precedent lines.

## Summary
- Total changes planned: 21
- Successfully applied: 21
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS (2 escalations recorded above; neither blocks the merge)
