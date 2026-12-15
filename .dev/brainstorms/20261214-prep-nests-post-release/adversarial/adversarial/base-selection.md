# Base Selection Report

## Quantitative Scoring (50% weight)

Computed from the variant text with fixed counts (a read-only script over the three files; same input gives the same numbers). Body lines exclude blank lines, headings, front matter and table separator rows.

| Measure | V1 (opus:architect) | V2 (sonnet:analyzer) | V3 (haiku:backend) |
|---|---|---|---|
| Body lines | 215 | 191 | 265 |
| Lines with a concrete marker (a digit or a backticked token) | 184 | 166 | 126 |
| Lines with a vague marker (the skill's list: appropriate, as needed, properly, adequate, should consider, might, various, etc., best practices, industry standard) | 0 | 0 | 0 |
| Lines carrying a `path:line` citation | 96 | 104 | 6 |
| H2 sections | 12 | 12 | 12 |
| Internal references (section numbers, flip rows, risks) | 22, all resolve (sections 2 to 12) | 31 section refs + F1-F9 and R1-R7 refs, all resolve | 0 |

Requirement coverage uses section-level topic matching, because the seed brief has no formal requirement IDs. The 18 requirement topics are taken from the seed's Success Criteria, Open Questions and Constraints (`seed-brief.md:29-54`): R-01 prep changes (skill, script and legs, command, page steps); R-02 prep steps that overlap the sync; R-03 the anchor; R-04 what A, B and C can and cannot prove before a tag; R-05 standalone decision and after-tag work; R-06 how the docs land; R-07 release page Steps 2 and 6; R-08 `/sc:release`; R-09 `/sc:release-testing`; R-10 post-release tests and docs; R-11 every open question answered with a flippable answer; R-12 install-proof owner; ~~R-13 the 350 to 127 plan~~ (struck); R-14 the eight checks and `_dirty`; R-15 what is cut; R-16 nesting by parameters with defaults; R-17 reuse, no copy of `e2e-install.sh`; ~~R-18 the size limits~~ (struck). Each variant addresses all 16 remaining topics (coverage, not compliance; compliance is judged in the qualitative layer).

**Size limits struck by owner correction; re-scored without them.** The owner's coordinator correction (14 Dec 2026, 5:50 PM Central) removed every size limit, so topics R-13 (the 350 to 127 plan) and R-18 (the size limits) are struck from requirement coverage. RC before: V1 18/18 = 1.000, V2 18/18 = 1.000, V3 18/18 = 1.000; after: V1 16/16 = 1.000, V2 16/16 = 1.000, V3 16/16 = 1.000. X-007's IC count rests on "Minimal and surgical" and the read-only thin-script architecture, not on a size limit, so it stays. quant_score is unchanged by the correction (the debate-driven IC revision below is separate).

| Metric | Weight | V1 | V2 | V3 |
|--------|--------|----|----|----|
| requirement_coverage (RC) | 0.30 | 1.000 (16/16) | 1.000 (16/16) | 1.000 (16/16) |
| internal_consistency (IC) | 0.25 | 1.000 (0 contradictions / 184 claims) | 1.000 (0 / 166) | 0.992 (1 / 126: X-007, a requirement-constraint conflict with the seed's "minimal and surgical" and "thin command around a read-only script") |
| specificity_ratio (SR) | 0.15 | 1.000 (184 / (184 + 0)) | 1.000 (166 / (166 + 0)) | 1.000 (126 / (126 + 0)) |
| dependency_completeness (DC) | 0.15 | 1.000 (22/22) | 1.000 (all resolve) | 1.000 (0/0: no internal references; counted as no unresolved reference) |
| section_coverage (SC) | 0.15 | 1.000 (12/12) | 1.000 (12/12) | 1.000 (12/12) |
| **quant_score** | | **1.000** | **1.000** | **0.998** |

Notes on the computation:
- The skill gives SR two definitions: the implementation formula `concrete / (concrete + vague)` (used above, as the formula of record) and the summary-table wording "concrete / total substantive statements". Under the second wording SR would be V1 0.856 (184/215), V2 0.869 (166/191), V3 0.475 (126/265), changing quant_score to V1 0.978, V2 0.980, V3 0.919. The ranking between V1 and V2 would move by 0.002; the formula of record is kept.
- The quantitative layer barely separates the variants, because all three were written to the same 12-section brief and none uses the vague words. The qualitative layer decides the base.
- Citation density (96 / 104 / 6 lines with `path:line`) is not a skill metric; it is recorded because the brief asks to penalise claims that cannot be supported with a readable line, and it feeds Correctness criterion 5 below.
- IC may be revised after the debate if an advocate shows a verified internal contradiction; any revision is logged under Combined Scoring.

## Qualitative Scoring (50% weight) - Additive Binary Rubric

Claim-Evidence-Verdict: each cell is MET (1) or NOT MET (0), and every MET names the evidence. Citations are variant section numbers (V1 §n) or line numbers in the variant file (`v1:NN`), plus repo lines where a claim was checked. A MET without citable evidence defaults to NOT MET. Debate findings that the orchestrator re-read at HEAD `7543a9b52` are used as evidence (marked "debate").

### Completeness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| 1. Covers all explicit requirements (success criteria and constraints, `seed-brief.md:29-44`) | MET | All 18 topics; nesting rule met for both nested skills (`DOCS_SYNC`, `PR_OPEN`, V1 §4); no script change, cuts listed (V1 §10) | NOT MET | Keeps the fixed `/sc:pr-submit` in the Waves (V2 §4), against "no fixed skill names" (`seed-brief.md:26,33`); conceded by its advocate in Round 2 | NOT MET | Extends the script with modes, a ninth leg, words, tokens, hashing (V3 §4, §5, §8), against "Minimal and surgical" and "a thin command around a read-only script" (`seed-brief.md:31-32`); conceded (X-007) |
| 2. Edge cases and failure scenarios | MET | `E-DOCS` row, interrupted sync and `dirty` refusal (V1 §4-§5), wrong-branch version STOP (§6), 6.4.0 transition (§8) | MET | Risks R1-R7, died run, rebase orphaning the anchor (V2 §12) | MET | Retry table with nine states (V3 §8) |
| 3. Dependencies and prerequisites | MET | "Order matters and is fixed": page items before the sync because of the `[X.Y.Z]` seed (V1 §4, `workstream-playbook.md:25`) | MET | "one-way dependency: the sync must run after the cut" (V2 §5 overlap table) | MET | "Changelog cutting must precede the pass" (V3 §5) |
| 4. Success / completion criteria | MET | Three new tests that fail today, with the reason each fails (V1 §10) | MET | One new test with four ordered assertions (V2 §10) | MET | `test_complete_prep_without_docs_manifest_fails_docs_sync` and its fail-today reason (V3 §10) |
| 5. Explicit out-of-scope list | MET | "Not built, on purpose" list (V1 §10) | MET | "Not built" list (V2 §10) | MET | "Cut new guide workstreams..." (V3 §10) and "Skipped" line (V3 §12) |
| **Subtotal** | **5/5** | | **4/5** | | **4/5** | |

### Correctness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| 1. No factual errors | NOT MET | V1 §5 overlap table names "Second `check`: `notes`" as the guard of the release notes and §4 calls the legs "the guard of prep's own five paths whoever edited them"; the `notes` leg only looks for template tokens (`release_prep.py:575-583`) (debate A-004; conceded) | NOT MET | V2 §6: the next diff "sees the same code whether `<prev_ref>` is the old anchor or the tag"; false, the tag tree equals the release PR head, not the anchor (`release-procedure.md:85,121`; conceded in Round 2) | MET | Its VERIFIED claims were checked and hold: manifest schema 1 with no anchor field (template `:1-11`), tag-only STOP (`SKILL.md:69-74`), leg order (`release_prep.py:586-595`), archive fallback (`e2e-install.sh:7-9`), no `release.md` command file |
| 2. Feasible within stated constraints (size limits struck) | MET | Zero script lines; every pinned test it changes is named (V1 §5, §10) | MET | Zero script lines; pinned tests named (V2 §5, §10) | NOT MET | The script extension goes against "Minimal and surgical" and the read-only thin-script architecture, and breaks pinned tests (`test_check.py:90-91`, `test_script_rules.py:13-27,115`) (V3 §4, §5) |
| 3. Consistent terminology | MET | anchor, `<anchor>`, `anchor_commit`, `anchor_kind`, tagged / untagged run used the same way throughout (V1 §2, §6, §7) | MET | anchor, `--anchor`, `<prev_ref>`, `previous_anchor` consistent (V2 §2, §6) | MET | "frozen commit", `anchor_commit`, "metadata commit", "docs/evidence commit" consistent (V3 §2, §4, §8) |
| 4. No internal contradictions | NOT MET | V1 §6 (`v1:166`, base is the tag "when the tag now exists") contradicts V1 §7 (`v1:217`, a skipped after-tag run "diffs from its `anchor_commit`"); conceded in Round 2 | NOT MET | V2 §2 (`v2:83`, next diff `<previous_anchor>..<this_anchor>` "covers every commit") contradicts V2 §6 (`v2:193`, tag first once it exists); conceded in Round 2 | MET | No contradiction found; §8's "normally" reconciles the extra commit for script fixes |
| 5. Claims supported by evidence | MET | 96 lines carry a `path:line` citation; decision rows cite the line they change | MET | 104 cited lines; every decision tagged `[V]`/`[I]`/`[U]` | NOT MET | 6 cited lines; most decisions are `[INFERRED]` paragraphs with no line (V3 §4-§8); conceded by its advocate |
| **Subtotal** | **3/5** | | **3/5** | | **3/5** | |

### Structure (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| 1. Logical section order | MET | 12 sections: anchor (§2) before its users (§3-§9) | MET | Same order; root cause before the fix (§1) | MET | Same 12-section order |
| 2. Consistent hierarchy, no orphans | MET | H2 only | MET | H3 only under §1 and §6 H2s | MET | H2 only |
| 3. Separation of concerns | MET | One topic per section; script decisions only in §5 | MET | One topic per section; script decisions only in §5 | NOT MET | The prep script's changes are spread over §4 (modes, words), §5 (`docs_sync` leg, `_dirty`), §8 (hashing, retry tokens) and §9 (`--docs-only`) |
| 4. Navigation aids (cross-references) | MET | 22 internal section references, all resolve | MET | 31 section references plus F1-F9 and R1-R7 IDs, all resolve | NOT MET | No internal cross-reference |
| 5. Follows the artifact's conventions (the 12-section proposal ending with the flip table) | MET | 12 sections, §12 flip table | MET | 12 sections, §12 flip table plus risks | MET | 12 sections, §12 flip table |
| **Subtotal** | **5/5** | | **5/5** | | **3/5** | |

### Clarity (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| 1. Unambiguous language | MET | No hedge word in an instruction; the one "Usually small" (`v1:213`) is an estimate, not an instruction | MET | No hedge word found (search for the skill's list plus "when needed", "normally", "optionally") | NOT MET | "Check published links when needed" (`v3:61`), "optionally run the same runner" (`v3:63`), "normally" (`v3:200,203`) |
| 2. Concrete rather than abstract | MET | Exact commands, lines and file edits (V1 §4-§6) | MET | Exact commands and the Wave 2 text block (V2 §4) | MET | Exact field rules, tokens and the last-line grammar (V3 §2, §4) |
| 3. Each section has a clear purpose | MET | Each section opens with its decision line | MET | Each section states its decision | MET | Each section opens with its rule |
| 4. Terms defined on first use | NOT MET | "rows U1 to U3 and A1 to A4" at `v1:66` before §9 explains them; "Catalogue row G06" (`v1:256`) never defined | NOT MET | "rows U1 to U3" (`v2:93`), "eval case PRC2" (`v2:212`), "The G06 step file" (`v2:251`) not defined; "review row R1" (`v2:251`) collides with risk R1 | MET | Glosses each named thing in plain words: "`_dirty`, the unrelated-change detector" (`v3:129`), "issue 1267, the release-testing work" (`v3:249`), "issue 1269, the future release-publication work" (`v3:256`); workstreams defined in the §3 table |
| 5. Actionable decision points | MET | §12 table: 15 decisions with the effect of flipping | MET | §12 table F1-F9 | MET | §12 table, 11 decisions |
| **Subtotal** | **4/5** | | **4/5** | | **4/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| 1. At least 3 risks with probability and impact | NOT MET | Costs stated (V1 §8) but no probability | NOT MET | R1-R7 with impact, no probability | NOT MET | Operational risks with impact, no probability |
| 2. Mitigation for each identified risk | MET | Each named cost has a response: longer run runs in the person's session (V1 §8); unreadable origin noted with its effect (§3); 6.4.0 not blocked (§8) | MET | R1 to R7 each carry a mitigation or an accepted cost (V2 §12) | MET | Each operational risk has a rule (one writing session per branch, keep old transcripts, V3 §12) |
| 3. Failure modes and recovery | MET | Interrupted sync is refused by `dirty` for a person to look at (V1 §5); `E-DOCS` leaves the tree as it is (§4) | MET | Died run: manual commit or discard (R2); rebase: tag fallback (R3) | MET | Retry table (V3 §8) |
| 4. External dependencies and their failures | MET | Origin readable without a credential is UNVERIFIED and its effect stated (V1 §3); approvals voided by a push (§8) | MET | pr-submit rebase, GitHub tag fetch, `record.sh` `head_moved` (V2 §8) | MET | Unreachable remote reported as unverified (V3 §6); remote state re-read before PR (§8) |
| 5. Monitoring or validation | MET | New tests including size caps (V1 §10) | MET | New test (V2 §10); G5 `make verify-sync` (R6) | MET | New regression test and check leg (V3 §10) |
| **Subtotal** | **4/5** | | **4/5** | | **4/5** | |

### Invariant & Edge Case Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|-----------|----|----------|----|----------|----|----------|
| 1. Collection boundaries | MET | "Skip the commit when nothing is staged" (V1 §4); no prior manifest, non-`vN.N.N` manifest skipped (§6); "Tagged, no prior untagged run" row (§7) | MET | Baseline over the real set `v5.0.0`, `v6.0.0`, `master-51f0c9a1` (V2 §6) | MET | "If no valid baseline remains, run the existing full first pass"; duplicate baselines stop (V3 §6) |
| 2. State across component boundaries | MET | Anchor shared by prep and the sync; manifest fields carried across runs (V1 §2, §6) | MET | Anchor drift between anchor and tested commit (V2 §2, R3) | MET | `base_commit`, `anchor_commit`, `status: in-progress` across retries (V3 §2, §8) |
| 3. Guard condition gaps | MET | New version STOP for untagged runs; local-only tag STOP kept (V1 §6 table) | MET | "anchor is not a commit" stop; tag STOPs kept for the tagged route (V2 §6) | MET | Rejects missing, ambiguous or option-shaped refs; traversal and symlinks (V3 §2, §5) |
| 4. Count divergence (line budgets struck as evidence) | MET | "Take the highest key below `<version>`" (strict bound) and exactly eight legs kept (V1 §5, §6) | MET | Baseline "strictly below `<version>`"; eight legs pinned (V2 §5, §6) | MET | "highest lower numeric release version"; duplicate baselines stop selection (V3 §6) |
| 5. Interaction effects | MET | Overlap table: each prep item against the sync glob that can touch it (V1 §5) | MET | Overlap table plus the Waves-test interplay (V2 §4, §5) | MET | Release-notes overlap; renames need both sides planned (V3 §5) |
| **Subtotal** | **5/5** | | **5/5** | | **5/5** | |

### Qualitative Summary

| Dimension | V1 | V2 | V3 |
|-----------|----|----|----|
| Completeness | 5/5 | 4/5 | 4/5 |
| Correctness | 3/5 | 3/5 | 3/5 |
| Structure | 5/5 | 5/5 | 3/5 |
| Clarity | 4/5 | 4/5 | 4/5 |
| Risk Coverage | 4/5 | 4/5 | 4/5 |
| Invariant & Edge Case | 5/5 | 5/5 | 5/5 |
| **qual_score** | **26/30 = 0.867** | **25/30 = 0.833** | **23/30 = 0.767** |

**Size limits struck by owner correction; re-scored without them.** Two criteria had cited line budgets as part of their evidence: Correctness 2 (feasibility) and Invariant 4 (count divergence). Re-scored with the budgets removed, every verdict stands on its remaining evidence. Before: V1 26/30 = 0.867, V2 25/30 = 0.833, V3 23/30 = 0.767. After: V1 26/30 = 0.867, V2 25/30 = 0.833, V3 23/30 = 0.767. (V3's Correctness 2 NOT MET now rests only on "Minimal and surgical", the read-only thin-script architecture and the pinned tests.)

### Edge Case Floor Check

| Variant | Invariant & Edge Case | Eligible as base (floor 1/5) |
|---|---|---|
| V1 | 5/5 | Yes |
| V2 | 5/5 | Yes |
| V3 | 5/5 | Yes |

## Position-Bias Mitigation

Pass 1 read the variants in input order (V1, V2, V3); pass 2 read them in reverse (V3, V2, V1). Both passes were run by the orchestrator, so the dual pass reduces order effects only; it is not two independent judges. Rows below are the criteria where the passes disagreed; every other criterion-variant pair agreed.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final (re-evaluation) |
|-----------|---------|--------|--------|-----------|-------|
| Completeness 1 (covers explicit requirements) | V3 | MET (all topics addressed) | NOT MET (violates a stated constraint) | DISAGREE | NOT MET: the seed's constraints are explicit requirements (`seed-brief.md:29-36`); V2 is judged the same way for the nesting rule |
| Correctness 1 (no factual errors) | V1 | NOT MET | MET (read as an overstatement) | DISAGREE | NOT MET: the overlap table names the `notes` leg as the guard of the release notes, and that leg only looks for template tokens (`release_prep.py:575-583`) |
| Structure 3 (separation of concerns) | V3 | MET | NOT MET | DISAGREE | NOT MET: script changes spread over four sections |
| Risk 2 (mitigation per risk) | V1 | NOT MET (no risk list) | MET | DISAGREE | MET: each risk V1 names carries a response (V1 §3, §8) |
| Clarity 4 (terms defined) | V3 | NOT MET (`workstreams.C_install_deploy` in §2 before §3) | MET | DISAGREE | MET: that is a JSON field name, not a term; V3 glosses every named component in plain words |
| Clarity 4 (terms defined) | V1 | MET | NOT MET | DISAGREE | NOT MET: "rows U1 to U3 and A1 to A4" (`v1:66`) before §9; "G06" (`v1:256`) never defined |

Disagreements re-evaluated: 6
Final verdicts that differ from pass 1: 5

## Combined Scoring

IC revision after the debate (announced in the quantitative notes): the debate found, and the orchestrator re-read, one internal contradiction in V1 (§6 `v1:166` against §7 `v1:217`, the baseline when the after-tag run is skipped) and one in V2 (§2 `v2:83` against §6 `v2:193`, the baseline once the tag exists). Both advocates conceded them in Round 2. IC becomes V1 1 - 1/184 = 0.995, V2 1 - 1/166 = 0.994, V3 unchanged 0.992. quant_score becomes V1 0.999, V2 0.998, V3 0.998.

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate credit (tiebreaker) |
|---------|---------------|--------------|-----------------|-------------------|
| V1 (opus:architect) | 0.499 | 0.433 | **0.933** | 16.5 of 42 (39.3%) |
| V2 (sonnet:analyzer) | 0.499 | 0.417 | **0.916** | 19.0 of 42 (45.2%) |
| V3 (haiku:backend) | 0.499 | 0.383 | **0.882** | 3.5 of 42 (8.3%) |

**Margin**: V1 leads V2 by 0.017 (1.7 points), below the 5% threshold, so the tiebreaker applies.
**Tiebreaker applied**: Yes, level 1 (debate performance).

**Size limits struck by owner correction; re-scored without them.** The correction did not change any quant or qual number (see the two notes above), but it changed the debate credits that decide the tiebreaker, because two debate points (C-014 and C-024) had been won by V1 on size grounds:
- Before the correction: debate credit V1 18.0 (42.9%) against V2 18.5 (44.0%), within 5 points, so level 1 was a tie; level 2 (correctness criteria met) V1 3 against V2 3, a tie; level 3 (input order) selected **V1**.
- After the correction: debate credit V1 16.5 (39.3%) against V2 19.0 (45.2%), a gap of 5.9 points (13% relative), so level 1 decides and selects **V2**.

The selected base therefore changed from V1 to V2 because of the owner's correction. Both outcomes are recorded here so the owner can see that the base choice is close and that the merge takes many V1 parts either way (refactor plan).

## Selected Base: Variant 2 (sonnet:analyzer)

### Selection Rationale
- The top two are within 1.7 points on the combined score; V1's lead comes from one criterion (Completeness 1: V2 keeps a fixed `/sc:pr-submit`, against the nesting rule), which V2's advocate conceded in Round 2 and which one `PR_OPEN` row fixes.
- With size arguments removed, V2 won more debate points than V1 (19.0 against 16.5), including most of the High-severity decisions where the advocates' majority sided with V2: the explicit `--anchor` with an unchanged bare run (C-001, X-003), landing in the same prep PR with options B to D rejected on evidence (C-007), nothing after the tag and `next: none` for issue 1269 (C-013, C-017, C-021, X-004), naming the reversal of commit `a41d1c2ed` (C-016), and the root cause from git (S-004, U-001).
- V2 has the densest evidence (104 cited lines) and its §1 root cause is the only one checked against git, which the orchestrator re-ran.

### Strengths to Preserve from Base
1. V2 §1 root cause and hypothesis table (U-001): the 6.0.0 docs commit `bc3d796aa` is not in `v6.0.0`.
2. V2 §2 and §6: prep passes `--anchor <40-hex>`; a bare `/sc:post-release vX.Y.Z` keeps the exact tag lookup and its STOP (with the test renamed).
3. V2 §5: zero lines changed in `scripts/release_prep.py`, with the leg-by-leg table and the `_dirty` reasoning.
4. V2 §8: landing options A to D with their evidence; option A chosen.
5. V2 §5 and §9: Step 6 becomes a repair path, stale "line 74" and "guides" text removed; issue 1269 prints `next: none`; release testing unchanged except its input.
6. V2 §12: risks R1 to R7 (R1 names the `a41d1c2ed` reversal; R6 names the stage-line risk).

### Strengths to Incorporate from Non-Base Variants
1. From V1 §4: `PR_OPEN` = `/sc:pr-submit --monitor 3` next to `DOCS_SYNC` in a prep `## Parameters` table (C-004, X-005).
2. From V1 §4: pass `--output docs/testing/vX.Y.Z/` (C-005, U-002).
3. From V1 §6: STOP when the version metadata at an untagged anchor is not `<version>` (C-003, X-006).
4. From V1 §9: workstream C keeps its own throwaway-install smoke; drop V2's `--install defer` and the `deferred` value (C-012, X-002).
5. From V1 §2: field names `anchor_commit`, `anchor_kind`, `"tag": null`, and the `Needs the tag:` report line (C-020, U-008, U-009).
6. From V1 §6 and §10: the nested run skips the tag-ancestry check (C-002, nested half); the exact pin list for tests and worker-contract keys (C-015).
7. From V3 §6 (with V2's Round 2 fallback): the next baseline is the recorded `anchor_commit`, else the tag; a missing anchor object means ground-up (C-019).
8. From V3 §8: rerun rules: skip the sync when the docs commit exists with a completed result for the same version and anchor (C-023, U-003).
9. From V1 and V3 Round 2: a five-path byte diff after the sync that STOPs without restoring (C-006, A-004); exact reviewed-path staging (C-008).
10. From the debate (no variant had them): the prep run as the sync's "standing authorization" (A-001); a missing RESULT or `status` counts as `failed` (A-002); the `Task`-reach note (A-003); the owner's size correction (no line budgets; the two existing cap assertions removed or relaxed).

