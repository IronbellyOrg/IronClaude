# Merge Execution Log

## Metadata

- Base: Variant A (architect lens)
- Executor: merge-executor agent
- Plan: `refactor-plan.md` (16 changes, auto-approved 2026-11-28T22:41:12+00:00)
- Output: `../merged-spec.md` (`.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/merged-spec.md`)
- Changes applied: 16 of 16 planned
- Status: success
- Timestamp: 2026-11-28T22:47:19Z (merge start)
- Validation marks are written as PASS or FAIL in words, not symbols.

## Changes Applied

Merged-spec section numbers below are the new numbers (1 to 15 plus Appendix A); base section numbers are those of `blind/variant-A.md`. Base section order was kept; the inserted sections sit where the plan puts them. Change 6 targets base section 5 and Change 7 base section 4, so in the merged document Change 7's section (7) comes before Change 6's (8), following base order.

### Change 1: Frontmatter, status and constraints

- **Status**: Applied
- **Source**: Base header and section 1; Variant B FR-8; `seed-brief.md` Constraints; `round3-advocate-A.md` INV-030
- **Target**: new top of document (insert): frontmatter, provenance header comments, merged section 1
- **Before**: base had a three-line status header (variant label, sources, path note) and no constraint list; no variant stated the staging, fork-only or sync-dev constraints (rubric C1 gap)
- **After**: YAML frontmatter (`topic`, `status: draft for owner approval`, `adversarial_status: pass`, `convergence`, `created`); provenance comments; section 1 with the status paragraph (build nothing before Clay approves), a figure-provenance rule, path and source conventions, and eight constraints (evidence first; active time; script-readable hours line; no `src/superclaude/` path in installed primitives with `make sync-dev` and `make verify-sync`; never stage `.claude/` or `.dev/issues/`; fork-only PR, never merge; Jev permission; no GitHub write by the collector)
- **Provenance tag**: `<!-- Source: Base header and section 1 (original, modified); Variant B FR-8; seed-brief.md Constraints; round3-advocate-A.md INV-030 — merged per Change 1 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 2: Evidence found so far

- **Status**: Applied
- **Source**: Variant B RC1-RC5 and evidence table; `round2-advocate-B.md` section 0; `round3-advocate-B.md` section 4 ([D1]-[D6]); `round3-advocate-A.md` header; `invariant-probe.md`; `enrichment/codebase-context.md`
- **Target**: new section 3, after the Overview (insert)
- **Before**: base section 2 gave the 191-issue count and marked the Complexity-field fill UNVERIFIED; no analysis
- **After**: a 26-row evidence table E-1..E-26, each row with its source file and a "re-checked" column ("advocate 2026-11-28; merge: no"); the advocates' caveats kept (9 of 10 real claims; 28 of 51, 28 of 46 and 26 of 49 against claim-to-close; 46 of 51 linked through three channels; `.dev/` paths in 41 of 46; the two subsystem-count proxies); the base's UNVERIFIED field count replaced by 73 and 46; a short "what the findings show" list
- **Provenance tag**: `<!-- Source: Variant B "Root causes" RC1-RC5 and "Evidence dataset requirements"; round2-advocate-B.md section 0 (recounts); round3-advocate-B.md section 4 ([D1]-[D6]); round3-advocate-A.md header (git ls-files); invariant-probe.md; enrichment/codebase-context.md — inserted per Change 2 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS (figures copied as given; three source disagreements reported side by side, see Conflicts C-14 to C-16)

### Change 3: Evidence dataset

- **Status**: Applied
- **Source**: Variant B dataset and clock sections; Variant C "Data contract"; base section 2; `round2-advocate-A.md` criticism 2; `round2-advocate-B.md` D8 and section 0; `round3-advocate-{A,B,C}.md` INV-012, INV-018
- **Target**: base section 2, restructured as merged section 4
- **Before**: base population note, record-field sentence, "earliest of, in precedence order" clock start, exclusion when no merged PR, union rule, source-adapter table, thin-evidence note
- **After**: source-adapter table kept (statuses updated from section 3, prospective shadow records added as a source); record-field table from the data contract plus the base and Variant B fields (create-time and claim complexity kept apart, `updatedAt`, claimant kind, link channel); clock start as "earliest event wins, order only breaks ties", `start_kind`, `pre-claim`, first-commit fallback; clock end through three link channels with `closedAt` beside and close-only issues as their own population; min(g, T) at the research example 5, 15, 30 minutes, union plus summed agent-hours, null on partial coverage; rejects ledger; full pagination (REST PR files, comments, edits, title events); one path normalizer with the `ignore` list; byte-identical rebuild; dataset under `.dev/estimation/`, never read at claim time
- **Provenance tag**: `<!-- Source: Base section 2 (original, restructured) — source-adapter table kept; Variant B ... ; Variant C "Data contract" and "Back-test and operations" ...; round2-advocate-A.md criticism 2; round2-advocate-B.md D8 and section 0; round3-advocate-A.md INV-018; round3-advocate-B.md INV-012, INV-018; round3-advocate-C.md INV-012, INV-018 — merged per Change 3 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 4: Reference table and publishing

- **Status**: Applied
- **Source**: base P2; Variant B FR-12; Variant C operations; `round2-advocate-{A,B,C}.md` D6; `round3-advocate-A.md` INV-001, INV-002, INV-003, INV-011, INV-019, INV-040; `round3-advocate-B.md` INV-001; `round3-advocate-C.md` INV-001, INV-040
- **Target**: new merged section 5, after the dataset section (insert)
- **Before**: base had one P2 table row ("versioned, shipped with the skill")
- **After**: aggregate-only table at `<skill base>/data/`; header fields (schema version, source commit, dataset hash, snapshot date, `repositories_covered`, policies, `registry_sha256`, definitions hash, `adopted_arm` with date and back-test hash); git as the publish step, no runtime pointer; validate and pin once per claim; registry-hash runtime mismatch and the pytest; rebuilt table starts unadopted and prints changed keys and p50 values; basis prints date and commit; case-insensitive repository compare; installer delete-then-copy, `--force`, sync-dev leftovers and per-worktree copies recorded as an accepted risk detected by the basis line and `make verify-sync`
- **Provenance tag**: `<!-- Source: Base section 1 P2 (original, expanded); Variant B FR-12; Variant C "Back-test and operations" (publishing, pinning); round2-advocate-A.md D6; ...; round3-advocate-C.md INV-001, INV-040 — inserted per Change 4 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 5: Estimate method and summary format

- **Status**: Applied
- **Source**: base section 3; `round2-advocate-A.md` D1-D4; `round2-advocate-B.md` D1-D4; `round2-advocate-C.md` D1-D4; `round3-advocate-A.md` INV-007, INV-008, INV-009, INV-015, INV-020, INV-021, INV-026, INV-027, INV-037; `round3-advocate-B.md` INV-007; `round3-advocate-C.md` INV-007, INV-015, INV-026, NEW-005; Variant C script-readable contract
- **Target**: base section 3, replaced by merged section 6
- **Before**: class p50 headline before any back-test; breakdown total as a "thin evidence" fallback; `- <piece>: <h> hours` lines
- **After**: three-phase headline table (today's accuracy-worker number until the switch; breakdown Total from the switch until an arm passes; class p50 of the most specific key at the floor after, then a coarser key, then the Total); headline always numeric; summary format block with `## Effort breakdown (worker estimate, not measured)` and per-piece lines (script-assigned subsystem id, kind, hours, predicted paths, text); at least one positive piece; exact-decimal Total, never scaled, no decimal-places limit; closed list of `Estimate basis:` forms with date and commit; `Estimate check:`; thin-class output (n only at n of 2 or less, observed min-max at 3 or more, never a median, `no records for class <key>` at n=0); line-ownership table per phase; shadow failures record a failed observation and never stop a claim; post-switch failure policy left to O-13
- **Provenance tag**: `<!-- Source: Base section 3 (original, replaced) — ...; round2-advocate-A.md D1-D4; ...; Variant C "Script-readable contract" (legacy and duplicate lines) — merged per Change 5 -->`
- **Validation**: Structural integrity PASS (one `## Effort breakdown` line sits inside a fenced `text` block as example output) | References PASS | Contradictions PASS

### Change 6: Estimate agent and its isolation

- **Status**: Applied
- **Source**: base section 5; `round2-advocate-A.md` D7 table; `round2-advocate-B.md` D7; `round2-advocate-C.md` D7; `round3-advocate-A.md` INV-002, INV-004, INV-028, INV-029, INV-036; `round3-advocate-B.md` INV-028, INV-036; `round3-advocate-C.md` INV-004, INV-028, INV-036, NEW-001, NEW-002
- **Target**: base section 5, replaced by merged section 8, with new subsections "Estimate agent", "Input channels", "Tests and accepted residual risks"
- **Before**: a two-column may-read/may-not-read table in which the estimator reads "issue body and comments"; guess moved to a routing file; grep test; frontmatter-description question UNVERIFIED
- **After**: Wave 4 split (accuracy job as today; estimate job at one fixed tier); new agent file pinned to the Member-user tier; Read, Grep, Glob, Write, no Bash; inputs are the run's filtered facts file, the definitions file and the code tree outside `.dev/` and `.claude/`, passed as absolute paths; run-specific paths and run identifier, no shared filenames, no wildcard; per-agent `PreToolUse` hook (canonical paths, constrained default searches, no symlink escape, Write only to the current output) exercised in a real spawn; 16-row channel table merging the Round 2 table with the story-file, depth, body-hours and labels rows and the retrieval and context channels; filter with a closed pattern list; tests (grep, invariance, filter fixtures, precision check); accepted residuals with mode names stored on each shadow record; the hook-versus-audit choice carried to O-11
- **Provenance tag**: `<!-- Source: Base section 5 (original, replaced) — structural removal, routing file and grep test kept; round2-advocate-A.md D7 channel table; ...; Variant C "Anchoring removal" (invariance fixture) — merged per Change 6 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 7: Complexity and subsystem definition

- **Status**: Applied
- **Source**: base section 4; Variant B and Variant C complexity sections; `round2-advocate-A.md` D5; `round3-advocate-A.md` INV-006, INV-014, INV-018, INV-023, INV-030, INV-031, INV-038; `round3-advocate-B.md` INV-014, INV-038; `round3-advocate-C.md` INV-006, INV-014, INV-023, INV-038, NEW-003
- **Target**: base section 4, replaced by merged section 7
- **Before**: per-repository path-prefix map; unmapped paths as `unmapped:<folder>`; fallback for unmapped repositories open (D-3); complexity from facts, hour bands dropped (D-1)
- **After**: one definitions file (proposed `refs/estimate.md`); registry at one fixed repository path (proposed `.dev/estimation/subsystems.yaml`), never in the skill folder, because of `test_issue_protocol.py:972-983`; entries with name, capability, contract or state boundary, path prefixes, optional `restates` with an established source relationship; `ignore` list on both sides; longest-prefix count; no or invalid registry means today's behaviour and the basis says so; verified zero paths versus failed scope discovery; complex structural under O-4 (a); simple versus medium by the Total band as owner decision O-5 (4 hours recommended by one advocate); class key type plus `complex|not-complex`; registry PR prints per-claim count, word, Level and chain row for Clay's approval; fixture of complex claims mapping to one entry; accepted risk of flags and splits
- **Provenance tag**: `<!-- Source: Base section 4 (original, replaced) — own definitions file and the five consumers kept; ...; round3-advocate-C.md INV-006, INV-014, INV-023, INV-038, NEW-003; story file (#923, #921) — merged per Change 7 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS (complex-is-structural and the class key are marked as applying under O-4 (a); FR-32 and FR-33 carry the same condition)

### Change 8: Launch rule, shadow period and the switch

- **Status**: Applied
- **Source**: base section 6; `round3-advocate-A.md` INV-005, INV-026, INV-032, INV-037; `round3-advocate-B.md` INV-014, INV-026; `round3-advocate-C.md` INV-026, INV-037; Variant B and Variant C launch sections
- **Target**: base section 6, restructured as merged section 9
- **Before**: Wave 5 step 3 label; edit-last order whose step 2 changed definitions with "cutoff still 16"; cutoff names its time basis
- **After**: label and order test kept; the rule takes a summary path and #773 calls it; today's outcomes listed; stored level, `none`, plan boundaries and permissions preserved; re-claim never escalates; `worktree.json` launch entry stores estimate and basis; three steps (shadow; one switch commit after #772 containing definitions, launch inputs, removal of the guess from the accuracy worker, the cutoff decision, every restated copy and the tests; evaluation and adoption); before-and-after route table per claim (word, chain row, tier line, Level) approved by Clay; both-sides table at 16 and at each candidate cutoff; probability form as a reported arm only; merge order
- **Provenance tag**: `<!-- Source: Base section 6 (original, restructured) — ...; edit-last step 2 corrected to shadow-only; ...; round3-advocate-C.md INV-026, INV-037 — merged per Change 8 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS (base step 2 "cutoff still 16" with changed definitions removed, per INV-026)

### Change 9: Back-test and evaluation

- **Status**: Applied
- **Source**: base section 7; Variant B back-test design; `round2-advocate-{A,B,C}.md` D8; `round3-advocate-{A,B,C}.md` INV-012, INV-017, INV-018, INV-025, INV-039; `round3-advocate-C.md` NEW-004
- **Target**: base section 7, replaced by merged section 10
- **Before**: frozen sample file; arms A, B, C; leave-one-out unless a date split; `git show` replay; |log| measure; refusal guard
- **After**: prospective shadow records as recommended primary evaluation (O-8), rolling-origin replay secondary, leave-one-out as a sensitivity row; pre-registration contents; arms 0-3 plus the probability form (arm 3 and the probability form reported only); measures from Variant B plus confusion table, unmapped share and flag rate; acceptance with margin M, bias, launch agreement, confusion cap and minimum evaluable coverage; `not evaluable`; `threshold-sensitive`; scoring under the shipped key; replay isolation (export or `git show`, export-rooted allowlist, sanitized commit facts built outside the estimator with `--until`, merge-date-bounded search, title events, the `includesCreatedEdit` rule, full pagination); accepted risk of today's registry and definitions; no external services; cost approval
- **Provenance tag**: `<!-- Source: Base section 7 (original, replaced) — frozen sample file, refusal guard, no external model service kept; Variant B "Back-test design" ...; round3-advocate-C.md INV-012, INV-018, INV-039, NEW-004 — merged per Change 9 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS (replay never uses a checkout or worktree)

### Change 10: Interactions table

- **Status**: Applied
- **Source**: base section 8; Variant C consumer obligations; story file
- **Target**: base section 8, updated as merged section 11
- **Before**: 11-row table
- **After**: rows #930 (never parse hours; interim plan task count; explicit state fields `pipeline_level`, `launch_status` for permission), #773 (calls the rule with a summary path), #572 (workers live; estimate agent is a new file), #898/#899 (breakdown section and script-readable lines kept both ways) updated; rows #776 and #921 added from the story file; row for the existing test `test_issue_protocol.py:972-983` added
- **Provenance tag**: `<!-- Source: Base section 8 (original, updated) — rows #930, #773, #572, #898/#899 updated, existing-test row added; Variant C "Consumer obligations"; story file 721.md "What other issues decide"; round3-advocate-A.md INV-030, INV-032 — merged per Change 10 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 11: Requirements list

- **Status**: Applied
- **Source**: base FR-1..FR-28; Variant B FR-1..FR-22; Variant C FR-1..FR-10; Round 3 amended D1-D8; NEW-001..NEW-005
- **Target**: base section 9, rebuilt as merged section 12
- **Before**: 28 grouped requirements in six groups
- **After**: 71 requirements FR-1..FR-71 in seven groups (Dataset FR-1..FR-14, Estimate FR-15..FR-26, Definitions FR-27..FR-36, Anchoring FR-37..FR-44, Launch and switch FR-45..FR-53, Back-test FR-54..FR-63, Operations and safety FR-64..FR-71). Every requirement the plan named as B-only or C-only is present: acceptance null outcome (FR-59), refusal guard (FR-54), duplicate aggregate lines invalid and legacy summaries parse (FR-16), re-claim never escalates (FR-51), Write limited to the output (FR-42), exact-decimal Total (FR-18), at least one positive piece (FR-17), registry-hash test (FR-67), no `src/superclaude/` path in the skill folder (FR-35). Each body section ends with a "Requirements:" line naming its FRs
- **Provenance tag**: `<!-- Source: Base section 9 (original, rebuilt) — FR-1..FR-28 renumbered into groups; Variant B FR-1..FR-22; Variant C FR-1..FR-10; round2-advocate-{A,B,C}.md D1-D8 as amended in round3-advocate-{A,B,C}.md; invariant-probe.md Resolution Log and NEW-001..NEW-005 — rebuilt per Change 11 -->` (the FR numbers inside this tag are the variants' own numbering)
- **Validation**: Structural integrity PASS | References PASS (71 defined, 71 referenced, all resolve) | Contradictions PASS

### Change 12: Decisions for Clay

- **Status**: Applied
- **Source**: base D-1..D-11; Variant B D1..D13; Variant C closing paragraph; `round3-advocate-{A,B,C}.md` owner decisions; Resolution Log
- **Target**: base section 10 decisions, rebuilt as merged section 13
- **Before**: eleven one-line questions D-1..D-11
- **After**: a table O-1..O-21 with question, options, the advocates' recommendation and what each changes; covers every item the plan lists (idle threshold O-1, clock end O-2, floor O-3, hour bands O-4, simple-medium band O-5, launch for a thin estimate O-7, primary evaluation O-8, margin and confusion cap O-9, 16-hour line O-10, tool-guard enforcement O-11, estimate-agent tier O-12, create-mode depth O-14, repositories O-15, Jev question O-16, hours number or #923's band O-17, cadence and owner O-18, residual risks O-21) plus range quantiles O-6 (base D-2), post-switch failure policy O-13, export confirmation O-19 and the original case O-20; a list of approval gates; a separate read-only list "Already decided by the story"
- **Provenance tag**: `<!-- Source: Base section 10 decisions D-1..D-11 (original, rebuilt); Variant B D1..D13; Variant C closing paragraph; ...; story file "Decided for this work" — rebuilt per Change 12 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 13: Risks with mitigations and ratings

- **Status**: Applied
- **Source**: base, Variant B and Variant C risk sections; `invariant-probe.md` and its Resolution Log; `diff-analysis.md` A-001, A-003
- **Target**: base section 10 risks, rebuilt as merged section 14
- **Before**: one paragraph of five risks without likelihood or mitigation
- **After**: table R-1..R-22 with likelihood (labelled "the merge's judgement"), impact, mitigation and owner decision; accepted residuals from Round 3 marked "Accepted residual" (R-9, R-10 in part, R-12, R-17, R-18)
- **Provenance tag**: `<!-- Source: Base section 10 risks (original, rebuilt); Variant B "Risks, failure modes"; Variant C "Risks and open decisions"; invariant-probe.md INV-001..INV-040 and Resolution Log (accepted risks); diff-analysis.md A-001, A-003 — rebuilt per Change 13; likelihood ratings are the merge's judgement -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 14: Glossary

- **Status**: Applied
- **Source**: pass-2 L4 findings (`base-selection.md`); seed brief; research enrichment; story file
- **Target**: new merged section 15
- **Before**: section did not exist
- **After**: 22 one-line definitions, each of a term used in the spec: active time, arm, Clay, class key, floor, Full and the launch levels, Jev, Launch level rule, leave-one-out, Member users, METR, p25/p50/p75, prospective shadow record, registry, rolling origin, scout, shadow, switch, T, T1 and T2, Wave 4, Wave 5
- **Provenance tag**: `<!-- Source: new section per Change 14 (pass-2 clarity finding L4 in base-selection.md: terms used without definition); definitions drawn from seed-brief.md, enrichment/research-deep.md, the story file and the sections above -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 15: Traceability appendix

- **Status**: Applied
- **Source**: `invariant-probe.md` findings table and Resolution Log; `round3-advocate-C.md` section 3; `base-selection.md`; plan "Changes NOT Being Made"
- **Target**: new Appendix A
- **Before**: did not exist
- **After**: "Findings to sections" table for all 11 HIGH findings (INV-001, 006, 013, 014, 018, 026, 028, 036, 037, 038, 039) and NEW-001..NEW-005, each with resolution type, merged section and FRs or O-items; "Positions withdrawn in the debate" list (23 items: the nine rows of the plan's "Changes NOT Being Made" plus the positions withdrawn or superseded in Rounds 2 and 3)
- **Provenance tag**: `<!-- Source: invariant-probe.md (findings table and Resolution Log); round3-advocate-C.md section 3 (NEW-001..NEW-005); base-selection.md; refactor-plan.md "Changes NOT Being Made" — new appendix per Change 15 -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 16: Provenance and formatting

- **Status**: Applied
- **Source**: `refs/artifact-templates.md` Section 6
- **Target**: whole document
- **Before**: no provenance
- **After**: three header provenance comments plus a plan comment; one `<!-- Source: ... -->` tag directly above each of the 16 H2 headings naming base or variant, sections and change number; H1 for the title, H2 for sections, H3 only inside sections 8 and Appendix A; no model names. The base header comment reads "Variant A (architect lens)" instead of the template's agent spec, to keep model names out
- **Provenance tag**: header comments `<!-- Provenance: This document was produced by /sc:adversarial -->`, `<!-- Base: Variant A (architect lens) -->`, `<!-- Merge date: 2026-11-28T22:47:19Z -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

## Conflicts Resolved During the Merge

Where two sources conflicted, the plan's wording decided when it named a winner; otherwise the later round won (Round 3 over Round 2 over Round 1 over the variants). Each case is listed so the orchestrator can review it.

| # | Conflict | Sources | Applied | Basis |
|---|---|---|---|---|
| C-1 | Shadow-phase breakdown heading | plan Change 5: `## Effort breakdown (worker estimate, not measured)`; `round3-advocate-A.md` INV-026: `... not measured, not used for routing)` | the plan's heading, with ", not used for routing" added during phase 1 only | later round, consistent with the plan |
| C-2 | Decimal places of a piece | `round3-advocate-A.md` INV-015: at most one decimal; `round3-advocate-C.md` NEW-005: no precision gate | no limit; exact decimal sum | Resolution Log carries NEW items into the spec as requirements; plan Change 5 names only exact-decimal arithmetic |
| C-3 | Stale `estimate-input.md` and output on a re-claim | `round3-advocate-A.md` INV-004: delete and stamp; `round3-advocate-B.md`: also delete the output; `round3-advocate-C.md` INV-004, NEW-002: run-specific paths | run-specific paths and a run identifier, no deletion of shared files | plan Change 6 names run-specific paths |
| C-4 | Allowlist form | `round3-advocate-B.md` INV-028: `.dev/issues/*/estimate-input.md`; `round3-advocate-C.md` INV-028: exact current input, no wildcard | no wildcard | plan Change 6 |
| C-5 | `restates` suppression | `round3-advocate-A.md` INV-038: 0 whenever another entry matches; `round3-advocate-C.md` NEW-003: only with an established source relationship | established relationship | plan Change 7 |
| C-6 | Invalid breakdown in shadow | `round3-advocate-A.md` INV-007: retry then STOP; `round3-advocate-B.md` and `round3-advocate-C.md` INV-007: never STOP in shadow | no STOP in shadow; the post-switch policy carried to O-13 with the retry-then-STOP proposal | Resolution Log INV-026 ("shadow failures never stop a claim"); plan Change 5 |
| C-7 | Reconstructible edit history | `round3-advocate-A.md` INV-012: oldest `editedAt` heuristic; `round3-advocate-B.md` and `round3-advocate-C.md`: `includesCreatedEdit` rule | `includesCreatedEdit` rule | plan Change 9 |
| C-8 | Zero predicted paths | `round3-advocate-A.md` INV-023: `not-complex`; `round3-advocate-C.md` INV-023: distinguish failed discovery | both: verified zero gives `not-complex`; failed discovery never does | plan Change 7 |
| C-9 | Tool-guard enforcement | `round3-advocate-A.md` INV-036: owner decision (audit or hook); `round3-advocate-B.md` and `round3-advocate-C.md`: adopt the hook | the hook is the requirement (FR-42); the audit alternative is carried as O-11 | Resolution Log (ADOPT with B, C; A's option carried to Clay); plan Changes 6 and 12 |
| C-10 | Analysis-depth channel | `round2-advocate-B.md` D7: mask depth markers or fix the accuracy job's depth, Clay decides; `round3-advocate-A.md` INV-028, INV-036: no analysis report on the input list | no analysis report on the input list; the Round 2 choice is not an owner decision and is listed as superseded | later round |
| C-11 | Labels channel | `round2-advocate-B.md` D7: labels need no rule (no size labels exist); `round2-advocate-C.md` D7: exclude size and complexity metadata anyway | excluded, with the fact that no size labels exist today recorded | same round, so the round rule does not decide; the plan lists a labels row "extended by B"; the merge applied the exclusion because under the Round 2 finding it changes nothing today. Flagged for review |
| C-12 | Estimate-agent tier | `round3-advocate-A.md` INV-029: pinned to the Member-user tier (adopted, unchallenged); plan Change 12 lists the tier as an owner decision | the pin is the proposed rule; O-12 asks Clay to confirm | plan |
| C-13 | Replay code access | `round2-advocate-A.md` D8: `git show <commit>:<path>`; `round3-advocate-A.md` INV-039: `git archive` export | export as the primary mechanism, `git show` kept as an allowed alternative; never a checkout | later round; plan's "Changes NOT Being Made" row X-002 endorses both |
| C-14 | Completed-claim class counts | `blind/variant-B.md`: 24/18/9; `round3-advocate-B.md` [D1]: 24/19/8 from the first claim comment | both reported (E-4), with the #517 explanation the source gives | figures are kept as given; not a rule conflict |
| C-15 | Local claim summaries | `blind/variant-B.md`: 25; `blind/variant-A.md`: 24; `round3-advocate-B.md`: 24 tracked | all three reported, unreconciled (E-14) | the merge re-verifies nothing |
| C-16 | Restating files of the launch rule | `blind/variant-A.md` lists six paths; `blind/variant-B.md` counts 7 files and 16 occurrences | both reported; the switch covers every copy found (section 9, E-26) | figures kept as given |
| C-17 | Issues with no linked merged PR | base: excluded with a reason; `round2-advocate-B.md` changed verdict C-005: own close-only population | close-only population | later round |
| C-18 | Clock start | base: "earliest of, in precedence order"; `round2-advocate-A.md` criticism 2: earliest wins, order breaks ties | earliest wins | later round |
| C-19 | Label of the Total fallback | base: `thin evidence`; `round2-advocate-A.md` criticism 5: `no adopted reference class: worker breakdown total` | the Round 2 label | later round |
| C-20 | Back-test arms and measures | base arms A, B, C and \|log\|; Variant B arms 0-3 and \|log2\|; `round2-advocate-B.md` section 2 (a): class p50 alone cannot ship | Variant B's arms and measures; arm 3 reported only | plan Change 9 ("arms and measures from B") and later round |
| C-21 | Hours never change the complexity word | base FR-16; `round3-advocate-A.md` INV-014: narrowed to complex versus not complex | narrowed (FR-32) | later round |
| C-22 | Removing the routing clause from the worker job titles | `round2-advocate-A.md` D7: delete; `round3-advocate-A.md` INV-026: removing the guess from the accuracy worker is part of the switch | deleted at the switch, not before | later round |
| C-23 | Table read path | `blind/variant-B.md` FR-12: "installed path"; `round2-advocate-A.md` and `round2-advocate-B.md` D6: `<skill base>/data/` (installed or dev copy) | `<skill base>/data/` | later round |

**Gaps left open, not filled by the merge** (no source fixes them; inventing them would be a strategic decision):

- Where prospective shadow records are stored (section 9 says the design step fixes it).
- The basis-line text for a missing, invalid or unsupported table and for a definitions-hash mismatch (section 6 says "a line naming the cause").
- How two basis forms share one line, and the exact piece-line syntax (left to the design step).

**Names kept on purpose.** "Jev" is the name of an external typed decision service, not a model that serves any tier; Changes 12 and 14 and the story file require it (O-16, glossary). Tier names `tier1b` and `tier2` are not used as model lines; tiers are named by their worker files (`issue-worker-t1`, `issue-worker-t2`).

## Post-Merge Validation

All checks were run on the final file with Grep, `grep`, `awk` and `wc` (read-only).

### Structural Integrity

- Heading hierarchy: PASS. One H1 (line 14). Sixteen H2: sections 1 to 15 and Appendix A (lines 17, 39, 74, 119, 178, 211, 287, 342, 404, 443, 504, 526, 623, 674, 704, 730). H3 only under section 8 (lines 348, 368, 393) and Appendix A (lines 732, 755). No H4 or deeper; no level gaps. One line beginning `## Effort breakdown` (line 242) lies inside the fenced `text` block of lines 234-245: it is the example summary format, not a document heading. A naive `^## ` grep will count it; a fence-aware check does not.
- Section ordering: PASS. Base order kept (overview, dataset, method, complexity, anchoring, launch, back-test, interactions, requirements, decisions and risks); inserted sections at the plan's positions (status first; evidence after the overview; reference table after the dataset; glossary and appendix at the end).
- Document flow: PASS. Every body section ends with a "Requirements:" line naming its FRs; definitions used in a section either precede it or point forward by section number.
- Provenance tags: PASS. Each of the 16 H2 headings is directly preceded by a `<!-- Source: ... -->` line naming the base or variant, the sections and the change number.
- Length: about 15,150 words of prose (HTML comments and table pipes excluded; 782 lines), above the expected 6,000 to 9,000. The plan requires the content behind most of it: 71 atomic requirements (about 2,300 words), a 26-row evidence table with sources and re-check labels (about 1,500), 21 decisions with options and recommendations (about 1,200), 22 rated risks (about 800) and a 16-row channel table. Nothing was cut, because trimming would drop planned content; the orchestrator may decide otherwise.

### Internal References

- Requirement IDs: 71 defined (FR-1 to FR-71, each once), 71 distinct IDs referenced; all resolve.
- Decision IDs: 21 defined (O-1 to O-21), 21 referenced; all resolve.
- Evidence IDs: 26 defined (E-1 to E-26), 26 referenced; all resolve.
- Risk IDs: 22 defined (R-1 to R-22); referenced only in their table.
- INV IDs: 34 distinct IDs cited, all within INV-001 to INV-040 of `invariant-probe.md`. NEW IDs: NEW-001 to NEW-005, all in `round3-advocate-C.md` section 3.
- Section references: every internal reference names a section from 3 to 14, and sections 1 to 15 exist. Hits on "section 0", "section 1", "section 2" and some "section 3" and "section 4" belong to external files (`round2-advocate-B.md` section 0, `blind/variant-A.md` section 2, "Base section N" inside tags, `round3-advocate-B.md` section 4, `round3-advocate-C.md` section 3).
- Change references: only in Source tags, Change 1 to Change 16; all exist in the plan.
- FR numbers inside Source tags such as "Variant B FR-8" or "FR-1..FR-28" are the variants' own numbering, labelled as such.
- Occurrence totals: FR 137, O 85, E 72, INV 121, NEW 22, R 22, section references 114.
- Total references checked: 573. Resolved: 573. Broken: 0.

### Contradiction Re-Scan

Grep over the final file for `unavailable`, `current.json`, `project-relative`, `project path`, `non-numeric`, `checkout`, `hour band`, `median`:

- Headline non-numeric: none. Section 6 and FR-15 say the headline is a number in every phase; `unavailable` appears only as a value of `active_coverage`, as "an unavailable estimate agent", in a "no phase writes `unavailable`" sentence, and in the withdrawn list.
- Table at a project-relative path at claim time: none. The table is read only from `<skill base>/data/` (sections 5, FR-64); "project path" refers to the per-record dataset, which is never read at claim time; `current.json` and "project-relative" appear only in the withdrawn list.
- Thin class prints a median: none. Every "median" hit is a measure, the evidence table, the class-median arm (reported only), the reason n of 2 prints no range, or a "never shows a median" rule.
- Replay uses a checkout: none. Section 10 says a replay never uses a checkout or worktree; "checkout" otherwise refers to where evidence was read and the withdrawn list.
- Complexity keeps hour bands without an owner decision: none. Section 7 ties the structural rule to O-4 (a) and the simple-medium band to O-5; FR-32 and FR-33 are conditional on O-4 (a); the shadow phase keeps today's rubric only until the switch, which carries those decisions.
- New contradictions introduced: 0.

### Model-Name Check

Case-insensitive grep for the four banned words named in the task brief, plus two other common model-family names: no hit for three of the banned words or for the two extra names. Every hit of the fourth banned word is inside the repository name IronClaude or a path (`src/superclaude/`, `.claude/`, `.claude/skills/`, `~/.claude/hooks/`). The base header comment names the base by its lens ("architect lens"), not by an agent spec. PASS.

## Summary

- Total changes planned: 16
- Successfully applied: 16
- Failed: 0
- Skipped: 0
- Conflicts resolved: 23 (one, C-11, resolved by the merge's reading within a single round, flagged for review)
- Gaps left for the design step: 3
- Post-merge validation: PASS (length above the expected range, reported above)

