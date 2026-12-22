# Merge Execution Log

## Metadata
- Base: Variant C (blind label; `blind/variant-C.md`)
- Executor: merge-executor agent
- Plan: `refactor-plan.md` (39 planned changes, auto-approved 2026-12-22T07:23:04Z)
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/merged-output.md` (536 lines)
- Changes applied: 39 of 39
- Status: success (with 6 recorded minor deviations, none to the invariant texts)
- Timestamp: 2026-12-22T07:29:49Z (merge start; also the merge date in the output header)

## Changes Applied

Method: the base was copied with `cp`, then edited with the Edit tool. Edits were grouped per base section (one edit for section 3, one for section 4, and so on); within each section the changes follow plan order, and changes that target an earlier section from a later number (10, 11, 16, 17, 21, 22, 31) were applied at their own targets. The end text equals sequential application because no two changes edit the same sentence. "Exact" below means every `>` line of the change was found verbatim as a whole line in the output (scripted check); "payload" means a labelled append or replace whose text after the label was found as a substring.

### Change 1: Source front matter and "Not checked" list
- **Status**: APPLIED
- **Before/After**: no front matter, no closing list -> YAML block at the top of the file; "Not checked by this specification" paragraph as the last line of section 10.
- **Provenance tag**: `<!-- Source: Variant B, front matter (lines 1-16) - merged per Change #1 -->` and `<!-- Source: Variant B, closing line 281 - merged per Change #1 -->`
- **Validation**: exact 8/8. Deviation 1: the document provenance header (Provenance, Base, Merge date comments) is placed after the YAML block, not above it, so the front matter stays the first thing in the file and remains valid YAML front matter.

### Change 2: Goals block
- **Status**: APPLIED
- **Before/After**: section 1 had no goals list -> G1 to G4 plus the constraint line, inserted after "Neither alternative is assumed sufficient before measurement."
- **Provenance tag**: `<!-- Source: Variant A, Section 1 Goals G1-G4 (with Variant B, Section 1 G2 as the constraint) - merged per Change #2 -->`
- **Validation**: exact 6/6; FR-013, FR-020, FR-022 and sections 2 and 7 resolve.

### Change 3: Terms used
- **Status**: APPLIED
- **Before/After**: terms undefined -> one "Terms used" paragraph after the evidence list.
- **Provenance tag**: `<!-- Source: Base (original, modified) - added per Change #3 (base-selection weakness: undefined terms) -->`
- **Validation**: exact 1/1.

### Change 4: Notation for W and the gate job
- **Status**: APPLIED
- **Before/After**: only B, J, L defined -> W and the gate-job rule added after the "Let B be ..." line.
- **Provenance tag**: `<!-- Source: debate round3-C.md, notation for W and the gate job (scoring A-002) - merged per Change #4 -->`
- **Validation**: exact 1/1; NFR-014 resolves.

### Change 5: "Split in disguise" owner proposal
- **Status**: APPLIED
- **Before/After**: no D2 boundary -> proposal bullet after the last Reading B bullet; stated as a proposal, not an acceptance rule.
- **Provenance tag**: `<!-- Source: Variant A, Section 2 Reading B bullet 3 and D2 - merged per Change #5 -->`
- **Validation**: exact 1/1; D2 and S-05 resolve; no reading decided.

### Change 6: Components and FR-022
- **Status**: APPLIED (with deviation)
- **Before/After**: no component description -> `### Components` subsection (paragraph and 3-row table) after the section 3 intro line; FR-022 placed between FR-021 and FR-023.
- **Provenance tag**: `<!-- Source: Variant A, Section 3 (organising idea, boundary table, extension points) - merged per Change #6 -->`; FR-022: `<!-- Source: Variant A, Section 3 FR-004, FR-005 and extension points - merged per Change #6 -->`
- **Validation**: exact 9/9. Deviation 2: inserting an H3 before the requirement list would have put all of FR-001 to FR-023 inside "Components", so a `### Requirements` heading (with its own provenance comment) was added after the Components table. No requirement text was added.

### Change 7: One check label
- **Status**: APPLIED
- **Before/After**: 22 `Acceptance check:` labels -> `Check:`; "Acceptance evidence" in section 10 untouched.
- **Provenance tag**: `<!-- Source: Base (original, modified) - Change #7 -->` before each base requirement whose only change is the label; combined tags (for example "Change #13, Change #7") where another change also touched it.
- **Validation**: 0 `Acceptance check:` left; 38 `Check:` lines for 38 requirements.

### Change 8: FR-002 collection cost split
- **Status**: APPLIED
- **Before/After**: FR-002 measured stages only -> also splits time before the first result by source, with methods and a per-source table row in the check.
- **Provenance tag**: `<!-- Source: Variant B, FR-002 (with Variant A, FR-003) - merged per Change #8 -->`
- **Validation**: exact 2/2. B's "about half of the 90 s" not imported.

### Change 9: FR-006 empty shards
- **Status**: APPLIED
- **Before/After**: no empty-shard rule -> requirement and check extended (shard count capped, empty lanes removed, FR-013 enforcement, dry-run check).
- **Provenance tag**: `<!-- Source: debate round3-A.md, INV-017 (accepted in round3-B.md) - merged per Change #9; label per Change #7 -->`
- **Validation**: payload 2/2. The check append is joined to the base check with "; " because it starts in lower case.

### Change 10: FR-008 and S-03 benchmark corrections
- **Status**: APPLIED
- **Before/After**: unqualified "roughly 402 s across the four approximately 100 s cases" -> code-grounded S-03 Basis; FR-008 check, S-03 Measure and S-03 Risk extended.
- **Provenance tag**: `<!-- Source: Base (original, modified) - Change #10 (debate X-006 tie text), Change #7 -->` (FR-008); `<!-- Source: Base (original, modified) - Change #10 (...) -->` (S-03)
- **Validation**: payload 4/4; appends joined with "; ".

### Change 11: FR-009 and S-05 swarm exclusion scope
- **Status**: APPLIED
- **Before/After**: FR-009 generic -> limited to ids the swarm lanes collect, global marker exclusion forbidden; S-05 Mechanism sentence appended.
- **Provenance tag**: `<!-- Source: Variant A, Section 5 S-06 (swarm exclusion scope) - merged per Change #11 -->`; S-05: `<!-- Source: Base (original, modified) - Change #11 (...) -->`
- **Validation**: exact 2/2 (FR-009), payload 1/1 (S-05).

### Change 12: FR-017 later-lane branch coverage
- **Status**: APPLIED
- **Before/After**: no branch rule for later lanes -> FR-017 added; "Later lanes also satisfy FR-017." appended to FR-010's requirement line.
- **Provenance tag**: `<!-- Source: debate round3-A.md, INV-007 (round3-B.md simplest form, round3-C.md check) - merged per Change #12 -->`
- **Validation**: exact 2/2; NFR-010 resolves.

### Change 13: FR-013 completeness check (invariant)
- **Status**: APPLIED
- **Before/After**: no runtime completeness check -> FR-013 with four inputs, placements for both readings, check budget and dry-run check; "FR-013 enforces this on every run." appended to FR-005's check.
- **Provenance tag**: `<!-- Source: debate round3-B.md, INV-019 (with round3-A.md and round3-C.md amendments; Variant A FR-006, C-007) - merged per Change #13 -->`
- **Validation**: exact 5/5 (full closing text present, line 135).

### Change 14: FR-014 ledger as machine input
- **Status**: APPLIED
- **Before/After**: ledger human-only -> FR-014, one machine-readable ledger read by FR-013.
- **Provenance tag**: `<!-- Source: debate round3-A.md, INV-010 (with round3-B.md one-source amendment) - merged per Change #14 -->`
- **Validation**: exact 2/2; D14 resolves.

### Change 15: FR-015 one exclusion source (invariant)
- **Status**: APPLIED
- **Before/After**: no rule for explicit paths -> FR-015 with filtered lists, import-time worker guard, hook alternative under equivalence proof; "FR-015 keeps it out of every parallel selection." appended to FR-007.
- **Provenance tag**: `<!-- Source: debate round3-A.md, INV-015 (check from round3-C.md, hook alternative from round3-B.md) - merged per Change #15 -->`
- **Validation**: exact 2/2 (full closing text present, line 144); UNVERIFIED kept.

### Change 16: FR-016 stable identities before pruning
- **Status**: APPLIED
- **Before/After**: no identity rule -> FR-016; "Follow FR-016 before any prune." appended to S-04 Measure.
- **Provenance tag**: `<!-- Source: debate round3-C.md, FR stable identities before pruning (INV-016) - merged per Change #16 -->`
- **Validation**: exact 2/2.

### Change 17: FR-018 budget-closing gate (invariant)
- **Status**: APPLIED
- **Before/After**: no measured budget gate -> FR-018 with the R formula, Reading B owner routes, Reading A rule, orientation numbers and check; the section 8 last-risk mitigation replaced with "Report an unmet target with FR-018's table; the arithmetic is a warning, not permission to delete more tests."
- **Provenance tag**: `<!-- Source: debate round3-B.md, INV-027 (...) - merged per Change #17 -->`
- **Validation**: exact 5/5 (full closing text present, line 153); the replaced mitigation appears in table row R14.

### Change 18: FR-019 stable check names
- **Status**: APPLIED
- **Before/After**: generic name rule -> FR-019 naming the identity test files, branch-protection doc line and live ruleset (UNVERIFIED).
- **Provenance tag**: `<!-- Source: Variant A, FR-010 and D5 (with Variant B FR-011 and R3; scoring A-006; invariant-probe INV-009, INV-021) - merged per Change #18 -->`
- **Validation**: exact 2/2.

### Change 19: FR-020 per-item ceiling
- **Status**: APPLIED
- **Before/After**: none -> FR-020 with D15 derivation.
- **Provenance tag**: `<!-- Source: Variant B, FR-009 (per-item ceiling) - merged per Change #19 -->`
- **Validation**: exact 2/2; D15 resolves.

### Change 20: FR-021 local reproduction
- **Status**: APPLIED
- **Before/After**: none -> FR-021 (`make test` full suite, one documented rerun command).
- **Provenance tag**: `<!-- Source: Variant A, FR-014 (check from Variant B, FR-012) - merged per Change #20 -->`
- **Validation**: exact 2/2.

### Change 21: FR-023 evidence-led shard search
- **Status**: APPLIED
- **Before/After**: none -> FR-023 (K_pred rule, three counts, no infeasibility claim from a truncated search); "Choose shard counts by FR-023." appended to S-02 Measure.
- **Provenance tag**: `<!-- Source: debate round3-A.md, INV-024 (...) - merged per Change #21 -->`
- **Validation**: exact 2/2; D13 and NFR-005 resolve.

### Change 22: NFR-002 repeatability and baseline protocol
- **Status**: APPLIED
- **Before/After**: NFR-002 without a sample rule -> proposed counts, median, margin, BORDERLINE and NOT DEMONSTRATED rule; baseline-protocol paragraph appended to section 6 "Comparable baseline and candidate".
- **Provenance tag**: `<!-- Source: debate round3-A.md, INV-025 (...) - merged per Change #22 -->`; section 6: `<!-- Source: Variant B, Section 6 comparable-baseline rule (...) - merged per Change #22 -->`
- **Validation**: exact 2/2 (NFR-002), payload 1/1 (section 6); D5 resolves.

### Change 23: NFR-003 flakiness
- **Status**: APPLIED
- **Before/After**: generic -> no retries or `continue-on-error`, named timing-sensitive tests, proposed flake bar (D9).
- **Provenance tag**: `<!-- Source: Variant B, NFR-001 and NFR-002 (with Variant A, NFR-002) - merged per Change #23 -->`
- **Validation**: exact 2/2.

### Change 24: NFR-005 runner qualification
- **Status**: APPLIED
- **Before/After**: requirement line extended with the runner-label qualification and the UNVERIFIED 4 vCPU / 16 GB note.
- **Provenance tag**: `<!-- Source: Base (original, modified) - Change #24 (scoring A-007), Change #7 -->`
- **Validation**: payload 1/1.

### Change 25: NFR-006 dependency details
- **Status**: APPLIED
- **Before/After**: requirement extended (preference order, pinned range, `make verify-deps` limit); check replaced.
- **Provenance tag**: `<!-- Source: Base (original, modified) - Change #25 (...), Change #7 -->`
- **Validation**: payload 1/1, exact 1/1 (check).

### Change 26: NFR-007 mirrors in every test job
- **Status**: APPLIED
- **Before/After**: check extended with `make sync-dev` before pytest in every test-running job.
- **Provenance tag**: `<!-- Source: Base (original, modified) - Change #26 (Variant A FR-008, Variant B NFR-004), Change #7 -->`
- **Validation**: payload 1/1.

### Change 27: NFR-013 frozen comparisons and NFR-009 edit
- **Status**: APPLIED
- **Before/After**: NFR-009 check extended (no automatic cross-run refresh); NFR-013 added between NFR-012 and NFR-014.
- **Provenance tag**: `<!-- Source: debate round3-A.md, INV-022 (...) - merged per Change #27 -->`; NFR-009: `<!-- Source: Base (original, modified) - Change #27 (round3-A.md INV-022), Change #7 -->`
- **Validation**: exact 2/2, payload 1/1.

### Change 28: NFR-010 fail-closed propagation (invariant)
- **Status**: APPLIED
- **Before/After**: generic "reliable workflow result" -> fail-closed aggregator rule, expected-shard reports, static assertion and induced-failure check for both readings.
- **Provenance tag**: `<!-- Source: debate round3-B.md, INV-006 (...) - merged per Change #28 -->`
- **Validation**: exact 2/2 (full closing text present, line 204).

### Change 29: NFR-011 placement regression screening
- **Status**: APPLIED
- **Before/After**: none -> NFR-011.
- **Provenance tag**: `<!-- Source: debate round3-B.md, INV-004 (...) - merged per Change #29 -->`
- **Validation**: exact 2/2; D9 resolves.

### Change 30: NFR-012 failure signal and early stop
- **Status**: APPLIED
- **Before/After**: none -> NFR-012.
- **Provenance tag**: `<!-- Source: Variant B, NFR-008 (with Variant A, FR-009 and NFR-007) - merged per Change #30 -->`
- **Validation**: exact 2/2.

### Change 31: NFR-014 separate feedback-time claims
- **Status**: APPLIED
- **Before/After**: none -> NFR-014; "Report W and its verdict under NFR-014." inserted after the "Also publish total runner time ..." line of "Final timing verdicts".
- **Provenance tag**: `<!-- Source: debate round3-A.md, INV-026 (...) - merged per Change #31 -->`
- **Validation**: exact 2/2; D1 resolves.

### Change 32: NFR-015 landing order
- **Status**: APPLIED
- **Before/After**: none -> NFR-015.
- **Provenance tag**: `<!-- Source: Variant B, Section 5 ordering principle and NFR-006 (with Variant A, NFR-008) - merged per Change #32 -->`
- **Validation**: exact 2/2.

### Change 33: Section 5 swap rule and orientation table
- **Status**: APPLIED
- **Before/After**: none -> swap rule, blocked-trial rule and 11-row orientation table after "Expected savings are hypotheses ...".
- **Provenance tag**: `<!-- Source: debate round2-A/B/C swap rule (invariant-probe INV-028; scoring X-007), Variant A batch table and combination arithmetic - merged per Change #33 -->`
- **Validation**: exact 15/15; still exactly ten strategies.

### Change 34: S-01 and S-02 manifests and whole-file shards
- **Status**: APPLIED
- **Before/After**: one-file batches and node-id slices -> multi-file saved manifests, whole-file lists filtered by FR-015, new S-02 Fair alternative, S-01 Risk extended.
- **Provenance tag**: `<!-- Source: Base (original, modified) - Change #34 (...) -->` under the S-01 and S-02 headings
- **Validation**: payload 5/5. Note: the plan's batch paths are repository-relative (`tests/skills/...`), unlike the base's absolute paths; kept as written.

### Change 35: S-08 batch widened
- **Status**: APPLIED
- **Before/After**: one file -> three repository-building files (425 worker-seconds estimate); Basis and Risk extended.
- **Provenance tag**: `<!-- Source: Base (original, modified) - Change #35 (...) -->`
- **Validation**: payload 3/3. Deviation 3: the Basis and Risk appends start with lower case in the plan; they follow a full stop in the base, so their first letter was capitalised ("The pre-push ...").

### Change 36: Section 7 ledger table, actions and approval split
- **Status**: APPLIED
- **Before/After**: field list only -> four actions paragraph and 11-row field table after the "Required fields ..." line; the "Moving a verified duplicate ..." line replaced by the approval-split paragraph; hygiene sentence appended after the last line.
- **Provenance tag**: `<!-- Source: Variant B, Section 7 (...) - merged per Change #36 -->` (three tags)
- **Validation**: exact 14/14 (table), payload 2/2. Deviation 4: the hygiene sentence is a new sentence, so "one ledger" was capitalised to "One ledger". The owner-approval line (base line 260) is kept.

### Change 37: Section 8 risk table
- **Status**: APPLIED
- **Before/After**: 14 bullets -> table R1 to R21 with a Reading column (R9, R11 = A; R14 = B; others A, B; R16 "A, and B for lanes"); R15 to R21 added.
- **Provenance tag**: `<!-- Source: Base (original, modified) - Change #37 (...) -->`
- **Validation**: 21 rows, base bullet text kept in order; R14 carries the Change 17 mitigation. Deviation 5: the plan gives no mitigation sentence for R15 to R21, so their Mitigation cell holds only the requirement id the plan names (for example "NFR-010").

### Change 38: Section 9 numbered decisions and Assumptions
- **Status**: APPLIED
- **Before/After**: 8 unnumbered bullets -> D1 to D15 (plan text verbatim); `### Assumptions and debate accounting` with the 13-row table and the closing paragraph; "No design may turn an unanswered decision into an assumed acceptance rule ..." kept as the last paragraph of section 9.
- **Provenance tag**: `<!-- Source: Base (original, modified) - Change #38 (...) -->`; `<!-- Source: debate round3-A.md, INV-012 (...) - merged per Change #38 -->`
- **Validation**: exact 32/32. Deviation 6 (flag for the orchestrator): the plan's D8 text drops the base sentence "Confirm shard, marker and serial-lane required-check behavior before changing the workflow shape."; instruction 2 makes the `>` text exact, so it was not re-added. The same duty is carried by FR-019's check and NFR-010.

### Change 39: Section 10 mapping table
- **Status**: APPLIED
- **Before/After**: four H3 blocks -> one 4-row table (quote, requirements, evidence), the maintainability sentence, the two closing lines ("This specification supplies ..."), then the Change 1 closing paragraph.
- **Provenance tag**: `<!-- Source: Base (original, modified) - Change #39 (...) -->`, `<!-- Source: Variant A, Section 10 maintainability list - merged per Change #39 -->`
- **Validation**: payload 5/5. Each criterion cell starts with the REQ id and the old H3 title, then the base quote verbatim; each evidence cell is the base sentence after the "Acceptance evidence:" label, verbatim. The base "Maps to ..." lines were removed with the H3 blocks, as the plan's replacement implies; their content is covered by the Requirements cells.

## Post-Merge Validation

All checks ran with grep and awk against the output file after the last edit.

### (a) Structural Integrity: PASS
- Heading hierarchy: no level gaps (H1 -> H2 -> H3 only).
- Section ordering: exactly 10 H2 sections, in base order 1 to 10.
- Provenance: every H2 and H3 has a `<!-- Source: ... -->` comment on the next line (0 missing); all 38 FR/NFR bullets have a provenance comment directly before them (38 of 38).
- Subsections: H3s are Components and Requirements (section 3), S-01 to S-10 (section 5), four (section 6), Assumptions and debate accounting (section 9). None orphaned. Section 10 no longer has H3s (replaced by the table, per Change 39).

### (b) Internal References: PASS
- Definitions: FR-001 to FR-023 and NFR-001 to NFR-015 (38, each defined once); S-01 to S-10; D1 to D15; R1 to R21.
- References outside provenance comments: 145 FR/NFR, 36 S-nn, 33 Dn, plus 16 "section N" references (sections 2, 5, 6, 7, 8).
- Broken: 0. Every FR, NFR, S, D and section reference resolves.

### (c) Contradiction Re-Scan: PASS
- Duplicate requirement ids: 0.
- No debate code (INV-, C-0xx, S-0xx, X-0xx, U-0xx, A-00x) appears outside provenance comments (the Assumptions subsection text, where they would be allowed, has none either).
- Reading A versus Reading B: no requirement decides it. FR-001 ("never PASS by substitution"), D1 and section 9's closing rule are intact; Change 5 and the section 7 approval split are worded as proposals; every base "Reading A"/"Reading B" sentence is present, verbatim or inside its restructured table row or relabelled check.
- Same-quantity numbers agree: the 10 s check budget (FR-013, D13), the 0.9 margin (FR-023, D13), 5 green runs (NFR-003, NFR-011, D9), at least 3 baseline runs (NFR-002, D5), 3,130 worker-seconds and 2,000 for the ten slowest files.
- New contradictions introduced: 0. Non-blocking observations for the orchestrator (all come from plan text, so none were edited):
  1. Rounding: R14 keeps the seed's "roughly 280 s ... plus 130 s", while the orientation table says "about 282 s on 4 workers" and FR-018 says "about 412 s, about 2.96x". Same seed estimate, different rounding, all marked approximate.
  2. S-08 Basis still opens with the base's "seed reports about 90 worker-seconds", which describes only the original file; the widened Batch line gives the three-file total (425).
  3. R11's mitigation "refresh timings" (base text) reads more loosely than NFR-013's "no automatic refresh within an arm"; they are compatible because NFR-009 and NFR-013 allow regeneration by the documented command as a new comparison.
  4. The H1 still says "variant C" (the plan does not change it), while the closing line now says "This specification supplies".
  5. D1 uses "favours" (plan text), the rest of the base uses "favors".

### (d) Invariant Gate: PASS
Every `>` line of each change was matched as a whole line in the output.
| Change | Requirement | Lines matched | Starts at line |
|---|---|---|---|
| 13 | FR-013, completeness check without a second collection | 5 of 5 | 135 |
| 15 | FR-015, one exclusion source that also binds explicit paths | 2 of 2 | 144 |
| 17 | FR-018, budget-closing gate | 5 of 5 | 153 |
| 28 | NFR-010, fail-closed result propagation | 2 of 2 | 204 |

### (e) Exactly 10 strategies: PASS
10 `### S-` headings, S-01 to S-10, no eleventh; the swap rule keeps the count at ten.

### (f) Acceptance mapping: PASS
REQ-1420001 to REQ-1420004 each have one row in the section 10 table (lines 523 to 526), with every FR and NFR id mapped either in a row or in the maintainability sentence.

### (g) Leftover placeholders: PASS
0 matches for TODO, TBD, `{{` or `<<`.

### Preservation checks
- UNVERIFIED markers: 16 in the base, 25 in the output (none removed).
- Check labels: 0 `Acceptance check:` left; 38 `Check:` lines.
- Scratch copy `merged-work.md` was never created, so nothing was deleted.

## Summary
- Total changes planned: 39
- Successfully applied: 39
- Failed: 0
- Skipped: 0
- Deviations recorded (all minor, none in the invariant texts): 6. Header comments after the YAML block (Change 1); added `### Requirements` heading (Change 6); capitalised appended sentences (Changes 35, 36); id-only mitigation cells for R15 to R21 (Change 37); D8 drops one base sentence as the plan's exact text does (Change 38, flagged for the orchestrator).
- Post-merge validation: PASS ((a) to (g) all PASS)

## Review Corrections (fix cycle 1)

Input: `plan-review.md` (verdict FAIL; BLOCKING B1, B2; MINOR M1 to M11) and the non-blocking observations and Deviation 6 above. Each fix was applied with the Edit tool to `merged-output.md` (now 538 lines) and to the matching change of `refactor-plan.md` (its `>` text, plus a line "Revised after review (fix cycle 1): <ids>" under the change; 12 such lines). Edited merged text carries a provenance comment naming the review fix. Line numbers below are `merged-output.md` lines after the last edit.

- B1: APPLIED, line 135 (FR-013 requirement; per-run "destination collected the id" test limited to destinations that run on the current event; later-trigger lanes compared to the approved assignment per push and proved by FR-017 run evidence at acceptance and on their own trigger, per round3-C.md INV-019) and line 139 (Check: later-trigger dry run and FR-017 evidence). Plan Change 13.
- B2: APPLIED, line 135 (part (3) now reads the collected node ids recorded by every per-push test job, the big job or each shard and the swarm lanes, in one comparison; node-level duplicate clause kept) and line 139 (duplicated-identifier dry run names the big job and a swarm lane). Plan Change 13.
- M1: APPLIED, line 135 (the swarm lanes write no record today, `test.yml` line 80; each gets the recording step and its cost counts in that lane). Plan Change 13.
- M2: APPLIED, line 114 (FR-006 now cites NFR-010 and the empty-shard mechanics instead of FR-013). Plan Change 9.
- M3: APPLIED, line 141 (FR-014: "any new ignore not in the exclusion source (FR-015)"). Plan Change 14.
- M4: APPLIED, line 135 (the lane table lists the swarm lanes; a file in the big job and a swarm lane is allowed only when ledger rows account for the overlap at node level). Plan Change 13.
- M5: APPLIED, line 144 (FR-015 scoped to parallel or shared selections; the isolated serial step, `test.yml` line 142, named as the one legitimate exception). Plan Change 15.
- M6: APPLIED, line 124 (FR-009 check: equal outcomes shown "before any duplicate is removed"). Plan Change 11.
- M7: APPLIED, line 369 (one sentence defining "evidence file" in section 6, after the run-links line). Plan Change 22.
- M8: APPLIED, line 152 (provenance comment: "Variant B's R10, not merged R10"); plan Overview ("sections 3, 7, 8, 9, 10"), Change 17 Source and Rationale ("B's R10") and the INV-015 not-made row ("B's R11"). The `>` texts did not contain these ids.
- M9: APPLIED, line 13 (H1 "Requirements specification: faster Python 3.10 CI checks (issue 1420)") and the front matter (lines 1-6, "base: Variant C" removed). The HTML provenance header comment `<!-- Base: Variant C -->` (line 9) is kept, because provenance comments are required and it is not document text; a grep of the text with comments removed finds no "Variant A/B/C". Plan Change 1.
- M10: APPLIED, line 513 (tie sentence now names the four elements and points to S-03 Measure). Plan Change 38.
- M11: APPLIED, line 407 ("Report W and its verdict under NFR-014." moved after the last verdict line, base line 246, so it follows both readings' lines). Plan Change 31 (target changed from line 242 to line 246).
- Observation i (Deviation 6, D8): APPLIED, line 486 (base sentence "Confirm shard, marker and serial-lane required-check behavior before changing the workflow shape." restored). Plan Change 38.
- Observation ii (280 s versus 282 s / 412 s): APPLIED, line 468 (R14 now "about 282 s ideal execution (1,130 worker-seconds on 4 workers) plus about 130 s fixed cost, about 412 s", matching line 246 and FR-018 line 156; no "280 s" remains). Plan Change 37.
- Observation iii (S-08 90 s): APPLIED, line 330 (Basis states 90 worker-seconds as the original single-file estimate and 90 + 228 + 107 = 425 for the three-file batch, the members' values in line 240 and line 327). Plan Change 35.
- Observation 3 (R11 "refresh timings" versus NFR-013): NOT CHANGED, not an error; R11 is base text and NFR-009 and NFR-013 allow regeneration by the documented command as a new comparison.
- Observation 4 (H1 "variant C"): resolved by M9.
- Observation 5 ("favours" in D1 versus "favors"): NOT CHANGED, not a plain error; the document already mixes British and American spellings ("behaviour" and "behavior") in base and plan text.

### Re-run of post-merge validation (grep and awk, after the last edit)
- (a) Structure: PASS. 1 H1, 10 H2, 17 H3; no heading-level gap; every H2 and H3 has a `<!-- Source: ... -->` comment on the next line (0 missing).
- (b) Internal references: PASS. 38 FR/NFR ids defined once each (0 duplicates); every FR and NFR id referenced outside comments is defined (0 undefined); D1 to D15 defined (15 bullets) and all referenced D ids exist; S-01 to S-10 and R1 to R21 (21 rows) present.
- (c) No new contradictions: PASS. No debate code (INV-, C-0xx, X-0xx, U-0xx, A-00x) outside comments; no blind label outside comments; the seed numbers agree (282 s, 130 s, 412 s at lines 156, 246, 468); FR-006 (line 114) and NFR-010 agree on empty shards; FR-013 (line 135) agrees with FR-017 and NFR-010 that merge-only lanes are not per-push; FR-014 (line 141) agrees with FR-013 part (1) on the exclusion source; no text answers the owner's reading question (47 "Reading A" and 41 "Reading B" lines kept). Design consequence, not a contradiction: until S-05 or ledger rows exist, today's swarm duplicates fail FR-013's node-level clause, which is what the review asked for.
- (d) Invariant texts: PASS. Every `>` line of the revised plan changes matched as a whole line: Change 13 FR-013 5 of 5, line 135; Change 15 FR-015 2 of 2, line 144; Change 17 FR-018 5 of 5, line 153; Change 28 NFR-010 2 of 2, line 204.
- (e) Exactly 10 strategies: PASS. 10 `### S-` headings, S-01 to S-10.
- (f) REQ mapping: PASS. REQ-1420001 to REQ-1420004 at lines 525 to 528.
- (g) Placeholders: PASS. 0 matches for TODO, TBD, `{{` or `<<`.
- Preservation: 25 UNVERIFIED markers (unchanged); 38 `Check:` lines, 0 `Acceptance check:`.

## Review Corrections (fix cycle 2)

Input: `plan-review-2.md` section 3 (verdict FAIL; BLOCKING N1; MINOR M-N1, M-N2, M-N3). Each fix was applied with the Edit tool to `merged-output.md` (now 539 lines) and mirrored in the `>` text of the matching `refactor-plan.md` change, with a line "Revised after review (fix cycle 2): <ids>" under Changes 11, 13 and 36. Changes 12 (FR-017) and 28 (NFR-010) needed no text change: FR-017 and NFR-010 already keep merge-only lanes out of per-push `needs`, and NFR-010's "directly or through a gate that follows the same rule" agrees with the new part (3) placement. Line numbers are `merged-output.md` lines after the last edit.

- N1: APPLIED. Line 135 (the agreed sentence appended at the end of FR-013's first paragraph: one `keep` row per node id the big job and a swarm lane both collect today, or `move` rows after S-05; baseline runs record ids but do not evaluate the check); line 139 (Check extended: the landing change carries those rows and its first run passes; baseline runs report no check verdict); line 418 (section 7 now names five actions, defines `keep`, its fields, and says Protection lost, Why ROI is too low and Revert path read "not applicable (keep)"); lines 423 to 425 (Action cell lists `keep`, Destination cell names the two lanes, new row "Keep reason and end"); line 417 (provenance comment notes the fifth action); line 298 (S-05 Fair alternative: rejected after trial means the rows stay `keep`). Plan Changes 13, 36 (heading now "five actions"), 11, and the coverage cross-check row for Variant B. The merge-log's own fix-cycle-0 entry "four actions paragraph" (Change 36 record) is history and is left as written.
- M-N1: APPLIED. Line 135 and line 139: "the approved assignment (the lane table's list for that lane)". Plan Change 13.
- M-N2: APPLIED. Line 135: "when a deselected id that the lane's own marker expression, listed in the lane table, does not account for has no ledger row" (the words "has no ledger row" are kept, because without them every non-marker deselection would fail even with a row, contradicting FR-014's check "the same with a row passes"); line 139 dry run: "one unledgered explicit `--deselect`". Plan Change 13. Not changed: FR-014 line 141 still says "deselected id ... without a matching row fails the check"; it reads FR-013's rule by reference and the review did not name it; flagged for the orchestrator.
- M-N3: APPLIED. (a) Line 136: part (3) runs in "Test Summary", or in a "Test on Python 3.10" gate job that also needs the swarm lanes. (b) Line 138: "The transfer (upload and download of the records) and the checkout the reading job needs are measured too and charged to their actual jobs and to W."; line 139 Check adds "the transfer and checkout times are recorded per job and included in W". Plan Change 13.

### Re-run of post-merge validation (grep and awk, after the last edit)
- (a) Structure: PASS. 539 lines; 1 H1, 10 H2, 17 H3; every H2 and H3 has a `<!-- Source: ... -->` comment on the next line (0 missing).
- (b) Internal references: PASS. 38 FR/NFR ids defined once (0 duplicates); 0 undefined FR/NFR references outside comments; D1 to D15 defined, 0 undefined D references; S-01 to S-10 headings, 0 undefined S references; R1 to R21 (21 rows).
- (c) No new contradictions: PASS. 0 "four actions", "four-action" or "four ledger" outside comments; 0 action lists without `keep`; `keep` appears consistently in FR-013 (lines 135, 139), S-05 (line 298) and section 7 (line 418); "approved assignment" appears twice, both tied to the lane table; 0 debate codes outside comments; 0 text answering the Reading A versus Reading B question (47 "Reading A" and 41 "Reading B" lines kept; D1 still asks the owner).
- (d) Invariant texts: PASS. Every `>` line of the revised plan changes matched in `merged-output.md`: Change 13 FR-013 5 of 5, lines 135 to 139; Change 15 FR-015 2 of 2, lines 144 to 145; Change 17 FR-018 5 of 5, lines 153 to 157; Change 28 NFR-010 2 of 2, lines 204 to 205. Also Change 11 4 of 4 (lines 123, 124, 295, 298) and Change 36 16 of 17 (the one miss is the hygiene sentence at line 450, capitalised "One" at the start of a line, the deviation already recorded for Change 36).
- (e) Exactly 10 strategies: PASS. 10 `### S-` headings, S-01 to S-10.
- (f) REQ mapping: PASS. REQ-1420001 to REQ-1420004 at lines 526 to 529; every FR and NFR id appears in section 10 (a row or the maintainability line).
- (g) Placeholders: PASS. 0 matches for TODO, TBD, `{{` or `<<`.
- Preservation: 25 UNVERIFIED markers (unchanged); 38 requirement bullets and 38 `Check:` lines, 0 `Acceptance check:`.

## Orchestrator note after fix cycle 2 and review 3

- Orchestrator edit (merged-output.md line 141, FR-014): the wording "deselected id ... without a matching row" was aligned with FR-013 ("a deselected id that the lane's own marker expression, listed in the lane table, does not account for"), the leftover the fix-cycle-2 log flagged. One edit; no other text changed.
- Review history (limit: 3 fix cycles, 4 reviews): review 1 `plan-review.md` FAIL (2 BLOCKING, 11 MINOR) -> fix cycle 1 -> review 2 `plan-review-2.md` FAIL (1 BLOCKING, 3 MINOR) -> fix cycle 2 -> review 3 `plan-review-3.md` PASS (0 BLOCKING, 5 MINOR).
- Open MINOR notes carried forward, not fixed (for the design step): M-O1 fields of the other ledger columns for `keep`; M-O2 no named approver for a `keep` row; M-O3 staleness of `keep` rows only implied; M-O4 a gate job that needs the swarm lanes changes what "Test on Python 3.10" means; M-O5 one `keep` row per node id can be many rows.
- Invariant gate: the closing texts of INV-006 (NFR-010), INV-015 (FR-015), INV-019 (FR-013) and INV-027 (FR-018) are present in the merged output (validation (d) of the original merge and of both fix cycles), so `unaddressed_invariants` is empty.
