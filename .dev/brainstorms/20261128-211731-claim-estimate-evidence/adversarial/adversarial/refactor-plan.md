# Refactoring Plan: Merge into Base (Variant A)

Paths below are relative to `.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/adversarial/` (call it `ADV`) unless absolute. Sources: `blind/variant-A.md` (base), `blind/variant-B.md`, `blind/variant-C.md`, `round2-advocate-{A,B,C}.md` (Round 2 final rules D1-D8), `round3-advocate-{A,B,C}.md` (resolutions), `invariant-probe.md` (INV-001..INV-040 plus the Resolution Log), `diff-analysis.md`, `base-selection.md`. The merged document is `ADV/../merged-spec.md` at `.dev/brainstorms/20261128-211731-claim-estimate-evidence/adversarial/merged-spec.md`.

## Overview

- Base: Variant A (opus:architect)
- Incorporating strengths from: Variant B (analyzer) and Variant C (backend), and the converged debate rules of Rounds 2 and 3
- Planned changes: 16
- Risk level: Medium overall (the base is restructured in places, not only appended to)

Ground rules for the executor: the converged rules of Round 3 override any older text of the base, B or C; never copy a rule that a later round withdrew (see "Changes NOT Being Made"); keep every number that is quoted from a source exactly as the source gives it and mark it with its provenance and "not re-verified by the merge"; mark anything the advocates marked UNVERIFIED as UNVERIFIED; do not invent values (floors, thresholds, margins, bands, caps) and leave each as an owner decision; never use model names in the document.

## Planned Changes

### Change 1: Frontmatter, status and constraints (from base header, Variant B FR-8, seed brief)
- **Source**: Base header and section 1; B FR-8; `seed-brief.md` Constraints
- **Target**: new top of document (insert)
- **Rationale**: Rubric C1 gap found in pass 2 (no variant stated "never stage `.claude/` or `.dev/issues/`", "PR target is the fork only, never merge", "edit `src/` then `make sync-dev`, no `src/superclaude/` path in installed primitives"); U-014; R3 INV-030
- **Integration point**: YAML frontmatter (`topic`, `status: draft for owner approval`, `adversarial_status`, `convergence`), a status paragraph (build nothing before Clay approves), and a "Constraints this spec must respect" list
- **Risk**: Low, additive

### Change 2: Evidence found so far (from Variant B, Round 2 B section 0, Round 3 B section 4)
- **Source**: B Root causes RC1-RC5; `round2-advocate-B.md` section 0 (recounts); `round3-advocate-B.md` section 4 (D1-D6 data); `enrichment/codebase-context.md`
- **Target**: new section after Overview (insert)
- **Rationale**: U-009, U-010, U-011; C-013 won 85%; replaces the base's UNVERIFIED Complexity-field count
- **Integration point**: a table of findings with the caveats the advocates added (9 of 10 real claims rather than 23 of 24; 28 of 51 against claim-to-close and its assumptions; 46 of 51 completed claims link a merged PR through three channels; `.dev/` paths in 41 of 46 claims; subsystem-count proxies); every figure labelled "read 2026-11-28 by an advocate, not re-verified by the merge"
- **Risk**: Medium, figures are second-hand

### Change 3: Dataset section (from Variants B and C, Round 2 D6)
- **Source**: B "Evidence dataset requirements" and Clock sections; C "Data contract"; base section 2; `round2-advocate-B.md` D8, section 0; `round3-advocate-C.md` INV-018, INV-012
- **Target**: Base section 2 (restructure)
- **Rationale**: C-004, C-005, C-006 (merges won 85-88%); U-013; INV-012, INV-018
- **Integration point**: keep A's source-adapter table; add B's clock start (earliest event wins, order only breaks ties, `start_kind`, `updatedAt` flag, first-commit fallback, pre-claim flag) and end (merge via closing reference, `issue-<N>` branch or closing keyword; `closedAt` beside; close-only issues their own population); active time at 5, 15 and 30 minutes, union and summed agent-hours, null on partial coverage (C); C's record fields (schema version, canonical key, flags, source hashes, rejects ledger, byte-identical rebuild); full pagination (PR files by REST, comments, edits); one path normalizer with an `ignore` list on both sides
- **Risk**: Medium

### Change 4: Reference table and its publishing (from Variants A, B, C, Round 2 D6, Round 3)
- **Source**: A P2; B FR-12; C operations; `round2-advocate-A.md` D6; `round3-advocate-A.md` INV-001, INV-002, INV-003, INV-040; `round3-advocate-C.md` INV-001, INV-040
- **Target**: new section "Reference table and publishing" (insert, after the dataset section)
- **Rationale**: C-007 (90%), C-014 (78%), X-003
- **Integration point**: aggregate-only table at `<skill base>/data/`; per-record dataset under a project path and never read at claim time; header fields (schema version, source commit, dataset hash, snapshot date, repositories covered, policies, `registry_sha256`, definitions hash, `adopted_arm`); git is the publish step; no runtime pointer; the claim validates and pins the table once; a registry-hash test fails when registry and table differ; a rebuilt table starts unadopted and must pass the acceptance rule again; a rebuild PR prints changed class keys and p50 values; basis prints table date and commit; installer delete-then-copy and `--force` behaviour recorded as accepted risk with detection by the basis line and `make verify-sync`
- **Risk**: Medium

### Change 5: Estimate method and summary format (from Variant A, Round 2 D1-D3, D4, Round 3 INV-026, INV-037)
- **Source**: A section 3; `round2-advocate-A.md` D1-D4; `round3-advocate-A.md` INV-026, INV-037, INV-007, INV-008, INV-015, INV-020, INV-021; `round3-advocate-C.md` INV-015
- **Target**: Base section 3 (replace)
- **Rationale**: C-001 (88%), C-008 (92%), C-012 (88%), X-001, X-007
- **Integration point**: three-phase headline (today's accuracy-worker number until the switch; breakdown Total from the switch until an arm passes; class p50 of the most specific key at the floor after, with coarser keys then the breakdown Total as fallback); the summary stays numeric (no `unavailable`); a separate `## Effort breakdown (worker estimate, not measured)` section with per-piece lines (subsystem id assigned by the script, kind, hours, predicted paths, text), `Total:` summed with exact decimal arithmetic and never scaled; `Estimate basis:` line; `Estimate check:` line when the Total lies outside the class range; thin-class output (n only at n of 2 or less; observed min-max above; never a median; n=0 basis text); shadow lines are never launch inputs; shadow failures record a failed observation and never stop a claim
- **Risk**: High (changes the core method, pinned tests)

### Change 6: Estimate agent and its isolation (from Variant A, Round 2 D7, Round 3)
- **Source**: A section 5; `round2-advocate-A.md` D7 table; `round2-advocate-B.md` D7; `round2-advocate-C.md` D7; `round3-advocate-A.md` INV-028, INV-036, INV-004, INV-029; `round3-advocate-B.md` INV-028, INV-036; `round3-advocate-C.md` INV-028, INV-036, NEW-001, NEW-002
- **Target**: Base section 5 (replace) plus new subsection "Estimate agent"
- **Rationale**: C-009 (85%), U-003, U-008; the probe showed the two-file input list could not predict paths
- **Integration point**: a new agent file pinned to the tier that restricted users are served, tools Read, Grep, Glob and Write, no Bash; inputs are a filtered facts file and the definitions file passed as absolute paths plus the code tree outside `.dev/` and `.claude/`; run-specific input and output paths and a run identifier (no shared filenames, no wildcard allowlist); a per-agent `PreToolUse` hook with an allowlist (canonical paths, default-directory searches constrained, Write limited to the current output), exercised in a real spawn; the closed channel table from Round 2 A D7 extended by B (story files, analysis depth markers, body hours always masked, labels) and C (retrieval and context channels); tests: grep for banned strings in worker definitions, an invariance fixture, filter fixtures, a precision check of the filter; accepted residual risks (prose anchors, injected session context) with mode names stored on each shadow record
- **Risk**: High

### Change 7: Complexity and subsystem definition (from Variants A, B, C, Round 2 D5, Round 3)
- **Source**: A section 4; B "Complexity and subsystem"; C same; `round2-advocate-A.md` D5; `round3-advocate-A.md` INV-006, INV-014, INV-018, INV-023, INV-030, INV-031, INV-038; `round3-advocate-B.md` INV-014, INV-038; `round3-advocate-C.md` INV-006, INV-014, INV-023, INV-038, NEW-003
- **Target**: Base section 4 (replace)
- **Rationale**: C-002, C-003 (88-92%), X-006
- **Integration point**: the registry lives in the repository at one fixed path named in the definitions file (proposed `.dev/estimation/subsystems.yaml`) and never inside the skill folder (the existing test forbids `src/superclaude/` text there); entries name a capability, its contract or state boundary and path prefixes; longest-prefix match; `ignore` list applies to predicted and merged paths alike; `restates` only with an established source relationship; with no registry or an invalid one the claim behaves exactly as today and says so; zero predicted paths is distinguished from failed scope discovery; complex is structural (two or more entries, or a security or data-migration flag); simple versus medium by the breakdown Total band is an owner decision (A recommends 4 hours); class key is type plus complex or not-complex; a registry PR prints, for every completed claim, its entry count, word, Level and chain row and Clay approves it; a fixture lists completed complex claims that map to one entry; define "subsystem" once, shared with #923
- **Risk**: High

### Change 8: Launch rule, shadow period and the switch (from Variant A section 6, Round 3)
- **Source**: A section 6; `round3-advocate-A.md` INV-026, INV-032; `round3-advocate-B.md` INV-014, INV-026; `round3-advocate-C.md` INV-026, INV-037
- **Target**: Base section 6 (restructure)
- **Rationale**: C-010 (92%); INV-026 and INV-037 (both HIGH, accepted by all three)
- **Integration point**: keep the Wave 5 step 3 label and order; three phases (shadow, switch commit after #772, evaluation); the switch is one commit containing definitions, launch inputs, removal of the guess from the accuracy worker, the cutoff decision, every restated copy and the tests; a before-and-after route table per completed claim (complexity word, chain row, tier line, Level) approved by Clay; the cutoff names its time basis; #773 calls the rule with a summary path; re-claim never changes a launched agent's stored level; unknown evidence never grants implementation; both-sides-of-16 table; probability form is a reported arm only
- **Risk**: High

### Change 9: Back-test and evaluation (from Variants A and B, Round 2 D8, Round 3 INV-039)
- **Source**: A section 7; B "Back-test design"; `round2-advocate-A.md` D8; `round2-advocate-B.md` D8; `round2-advocate-C.md` D8; `round3-advocate-{A,B,C}.md` INV-018, INV-039, INV-012, INV-025, INV-017
- **Target**: Base section 7 (replace)
- **Rationale**: C-011 (85%), U-012
- **Integration point**: prospective shadow records are the primary evaluation (owner decision); rolling-origin replay is secondary with leave-one-out as a sensitivity row; replay isolation (export, `--until`, merge-date-bounded search, title and edit history under the `includesCreatedEdit` rule, an export-rooted allowlist, sanitized commit facts); arms and measures from B; margin M, bias and launch agreement; a minimum evaluable coverage; the confusion cap on predicted versus actual subsystem counts; scoring under the key the shipped rule would pick; `not evaluable` outcome; refuse to run without a frozen sample; if no arm passes the breakdown ships and the launch rule stays
- **Risk**: Medium

### Change 10: Interactions table (from Variant A section 8, Variant C)
- **Source**: A section 8; C consumer obligations; story file
- **Target**: Base section 8 (update)
- **Rationale**: S-004 (90%), X-005 (78%)
- **Integration point**: keep A's table; update #930 (never parse the hours line; interim plan task count from the story; explicit state fields for permission), #773 (calls the rule with a summary path), #572 (workers live; the estimate agent is a new file), #899 and #898 (keep the breakdown section; script-readable lines), #918, #923, #602, #611; add the existing test that forbids a source-tree path in the skill folder
- **Risk**: Low

### Change 11: Requirements list (from Variants A, B, C and all debate rules)
- **Source**: A section 9 (FR-1..FR-28); B FR-1..FR-22; C FR-1..FR-10; Round 3 amended D1-D8
- **Target**: Base section 9 (rebuild)
- **Rationale**: S-002 (95%): grouped atomic requirements; U-005, U-008, U-013, U-014
- **Integration point**: renumber into groups (Dataset, Estimate, Definitions, Anchoring, Launch and switch, Back-test, Operations and safety); keep each requirement testable and falsifiable; add the requirements that only B or C had (acceptance rule null outcome; refusal guard; duplicate aggregate lines invalid; legacy summaries still parse; re-claim never escalates; Write limited to the output; exact-decimal Total; at least one positive piece; registry-hash test; no `src/superclaude/` path in the skill folder)
- **Risk**: High (consistency of numbering and cross-references)

### Change 12: Decisions for Clay (from the three variants and Round 3)
- **Source**: A D-1..D-11; B D1..D13; C closing paragraph; `round3-advocate-A.md` owner decisions; `round3-advocate-B.md`; `round3-advocate-C.md`
- **Target**: Base section 10 decisions (rebuild)
- **Rationale**: S-003 (95%): numbered decisions as the union of A's and B's IDs
- **Integration point**: one numbered list O-1..; each with the question, the options, the advocates' recommendation if any, and what it changes; include at least: primary idle threshold; primary clock end; sample floor; simple versus medium band; whether complexity loses its hour bands; launch level for a thin estimate; primary evaluation (prospective or replay); tool-guard enforcement; acceptance margin and the confusion cap; the 16-hour line (after #772); create-mode depth rule; repositories in scope; later audited Jev question; separate hours number or #923's band (affects #930); table rebuild cadence and owner; tier of the estimate agent; which residual risks are accepted. Keep a separate short list "already decided by the story" (read only)
- **Risk**: Low

### Change 13: Risks with mitigations and ratings (from Variants A, B, C and the probe)
- **Source**: A, B, C risk sections; `invariant-probe.md`; the Resolution Log
- **Target**: Base section 10 risks (rebuild)
- **Rationale**: pass-1 and pass-2 both found R1 (probability and impact) and R2 (mitigation) missing for A and C; the merge must supply them
- **Integration point**: a table: risk, likelihood (High, Medium, Low, marked "the merge's judgement"), impact, mitigation, owner decision if any; add accepted residuals from Round 3
- **Risk**: Low

### Change 14: Glossary (from the pass-2 clarity gap)
- **Source**: pass-2 L4 findings; seed brief
- **Target**: new short section at the end
- **Rationale**: no variant defined Jev, METR, Wave 4 and 5, Full, T1 and T2, class key, shadow and switch
- **Integration point**: one line per term; do not add terms not used in the spec
- **Risk**: Low

### Change 15: Traceability appendix (from the debate)
- **Source**: `invariant-probe.md` Resolution Log; `base-selection.md`
- **Target**: new appendix
- **Rationale**: lets the design step see which rule came from which finding
- **Integration point**: a table INV-ID to section of the merged spec for all HIGH items and for the Round 3 NEW items; a list of withdrawn positions
- **Risk**: Low

### Change 16: Provenance and formatting (all)
- **Source**: `refs/artifact-templates.md` Section 6
- **Target**: whole document
- **Rationale**: protocol requirement
- **Integration point**: header provenance comments and one `<!-- Source: ... -->` tag per section; no model names; keep headings H1 for the title and H2 for sections
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-008, X-001 | C: pieces may read `not separately measured`; `Effort estimate: unavailable hours` | C withdrew it in Round 2; bugs would lose `full` (`refs/claim.md:82`) and the issue requires a per-piece hours breakdown |
| C-001 | C: class median always, pinned as the total | Withdrawn; the whole rule must pass the acceptance gate first |
| C-007, X-003 | C: project-relative snapshot with an atomic `current.json` pointer | Withdrawn; claims in other projects would find no table |
| C-014 | C: runtime pointer and concurrent refresh machinery | Not needed for a git-versioned table; install atomicity kept as an accepted risk |
| C-012, X-004 | C: descriptive median for a thin class | Withdrawn; it would expose the point statistic barred from routing |
| X-002 | B: replay on a checkout of `origin/integration` | A's `git show` and the export rule are correct; B conceded |
| C-001 | A (base): class p50 headline before any back-test | Replaced by the three-phase headline; A conceded |
| C-009 | A (base): estimator reads "issue body and comments" | Replaced by the filtered channel table; A conceded (A-007) |
| C-001 | B: probability form as a launch input | Kept only as a reported arm; B conceded |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 5 | High | The merged method disagrees with the converged rules | Re-apply from `round2-advocate-A.md` D1 and `round3-advocate-A.md` deltas |
| 6 | High | The estimate agent is described inconsistently | Re-apply from Round 3 INV-028 and INV-036 resolutions |
| 7 | High | Subsystem definition left untestable | Re-apply from Round 2 A D5 plus Round 3 |
| 8 | High | Shadow and switch phases contradict | Re-apply from INV-026 |
| 11 | High | Requirement numbers and cross-references drift | Rebuild the list from the changes above |
| others | Low or Medium | Additive or local | Remove the inserted section |

## Review Status

- [x] Auto-approved (default, `--interactive` not set)
- Approved by: auto
- Approval timestamp: 2026-11-28T22:41:12+00:00
