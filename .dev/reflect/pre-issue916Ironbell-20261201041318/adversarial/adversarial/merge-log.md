# Merge Execution Log

## Metadata
- Base: Variant 3 (reviewer-3, opus:refactorer)
- Executor: merge-executor agent
- Changes applied: 11 of 11
- Status: success (one plan anchor escalated, see Change 6)
- Timestamp: 2026-12-01T04:51:02Z
- Plan: `adversarial/refactor-plan.md`
- Merged output: `merged-card.md` (the --output directory root)
- Card tags used in the output: V1 = reviewer-1 (sonnet:analyzer), V2 = reviewer-2 (haiku:qa), V3 = reviewer-3 (opus:refactorer)

## Changes Applied

### Change 1: Rewrite M1 (Task 1 caller-override inventory) from V1 F1 and V2 F1 onto base F1
- **Status**: Applied
- **Source**: V1 F1 (two counterexamples, direct retry lines, troubleshoot lines, fix wording); V2 F1 (agent-type line, spec item (5), coverage-matrix row INF-008); V3 F1 (base: plan lines 28 and 32, grounding file, adviser and analyst lines, docs corroboration, fix for lines 28 and 32)
- **Target**: Base F1, restructured as M1. Grade kept at Blocking (Decision).
- **Before**: One paragraph. Two counterexamples, adviser cites limited to V3's indirect and table lines, consequence with a live-proof clause, fix that edits lines 28 and 32 only.
- **After**: M1 with a grade line, a statement, a consequence paragraph, `Raised by:` (reviewer-1 F1, reviewer-2 F1, reviewer-3 F1; folds reviewer-1 F2), `Debate confidence: 91%` (plus X-001 89% and C-002 64%), 15 citation lines each tagged with the card(s) that gave it, and a fix naming all three agents, the per-agent-name sweep, "may be incomplete", and the residual environment-variable risk line.
- **Provenance tag**: `<!-- Source: V3 F1 (base) restructured with V1 F1 and V2 F1, V1 F2 folded in, live-proof clause removed, Change #1 #2 #7, Disposition: merged-from-multiple -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS
- **Notes**:
  - Plan line 32 is tagged [V2, V3]. Reviewer-1 quotes the same bullet without a line number, and the card says so. (The plan's integration point tags it V3 only; its anchor table tags it V1, V2, V3. The card follows what each card actually gives.)
  - `retry.md:71` is described in words as indirect context. `retry.md:100` is described in words as agent-type selection only. `:172`, `:176-179`, `:187` and line 189 are marked as direct evidence.
  - Two citations are written with the full path where the card used shorthand after the same path: `.../refs/retry.md:172` (V3 wrote `:172` after `.../refs/retry.md:71`) and `.../sc-troubleshoot-protocol/SKILL.md:414` (V3 wrote `:414` after the full `SKILL.md:406` path; V1 wrote "line 414"). Same file, same line. V1's "Line 189" is kept in its "line 189" form.

### Change 2: Fold V1 F2 into M1's fix as a method clause
- **Status**: Applied
- **Source**: V1 F2 (Medium; Grep covered only literal `model: "<alias>"` text; require a per-agent caller check)
- **Target**: M1 fix paragraph (append); the why-missed sentence also sits in M1's statement, where V1 F1 first gave it.
- **Before**: Base fix had no method clause.
- **After**: "Method (folded from reviewer-1 F2): Task 1 should require a per-agent caller check, not a pattern Grep ...". M1's `Raised by:` names reviewer-1 F2 (Medium, method gap) and notes reviewer-3 listed the same gap as "not finished". V1's list of `src/superclaude/cli/` files is omitted.
- **Provenance tag**: `<!-- Source: V3 F1 fix (lines 28 and 32) + V1 F1 fix (three agents, may be incomplete) + V1 F2 method clause, Change #1 #2, Disposition: merged-from-multiple -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 3: Keep base F2 as M2 (Medium, Task 11 test scope), annotate the count
- **Status**: Applied
- **Source**: V3 F2
- **Target**: M2, second finding
- **Before**: V3 F2 paragraph with six citations and no fix text.
- **After**: Statement verbatim. One annotation line: "about 16 files" is approximate (17 by one advocate, 15 by the judges); a break was not shown. `Raised by: reviewer-3 F2`, `Debate confidence: 72%`, six tagged citation lines.
- **Provenance tag**: `<!-- Source: V3 F2 (base), Change #3, Disposition: modified (statement preserved exact, one annotation added) -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS
- **Note**: The task requires `Fix:` on every finding and V3 F2 has no fix text. The `Fix:` line says so and restates the gap the finding already names (cover the tests that read the changed agent files, for example by running the full suite as CI does). It adds no citation. Tagged `Disposition: modified`.

### Change 4: Keep base F3 as M3 (Medium, format gate), verbatim
- **Status**: Applied
- **Source**: V3 F3
- **Target**: M3, third finding
- **Before**: V3 F3 paragraph with four citations and no fix text.
- **After**: Statement verbatim. `Raised by: reviewer-3 F3`, `Debate confidence: 85%`, four tagged citation lines. The pre-commit installation evidence from the debate is not carried.
- **Provenance tag**: `<!-- Source: V3 F3 (base), Change #4, Disposition: preserved-exact -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS
- **Note**: Same as Change 3: the `Fix:` line states that reviewer-3 gave no fix text and restates the gap (add the CI format check to the plan's local checks at plan lines 104 and 132). No citation added.

### Change 5: Merge base F4 and V1 F3 into M4 (Note, Depends-on lines)
- **Status**: Applied
- **Source**: V3 F4 (plan lines 75, 81, 97; `sc-implement-protocol/SKILL.md:97`, `:115`); V1 F3 (`.md:108`)
- **Target**: M4
- **Before**: V3 F4 covered Tasks 6 and 8 only.
- **After**: V3 F4 verbatim plus V1 F3 verbatim as "In addition (reviewer-1 F3)". Three defects stated (Task 6, Task 8, Task 9). `Raised by: reviewer-1 F3, reviewer-3 F4`, `Debate confidence: 87%`. V1's citation kept in its given form `.md:108`.
- **Provenance tag**: `<!-- Source: V3 F4 (base) + V1 F3 appended, Change #5, Disposition: merged-from-multiple -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 6: Merge base F5 and V1 F4 into M5 (Note, Task 9 pointers)
- **Status**: Applied, with one anchor not carried (escalated)
- **Source**: V3 F5 (plan line 110; `docs/reference/model-aliases.md` line 17; lines 3, 50, 150); V1 F4 (`docs/reference/model-aliases.md:3`, `:50`, `:150`; pin to line 33)
- **Target**: M5
- **Before**: V3 F5 covered the "line 17" pointer only.
- **After**: V3 F5 verbatim, V1 F4 verbatim as "In addition (reviewer-1 F4)", and the dispute in one sentence (reviewer-2 advocate: contextual-reading instruction, line 33 target correct; reviewer-1 and reviewer-3 advocates: pointer unrelated to the edit; all agree no effect on the replaced line). `Raised by: reviewer-1 F4, reviewer-3 F5`, `Debate confidence: 86%`.
- **Provenance tag**: `<!-- Source: V3 F5 (base) + V1 F4 appended, Change #6, Disposition: merged-from-multiple -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS
- **Deviation (escalated)**: The plan says to pin "the acceptance wording at plan line 113", and its anchor table lists plan line 113 under V1 and V3. Neither card gives plan line 113: V1 F4 says "Task 9's acceptance wording" with no plan line, and V3 F5 cites plan line 110 only. The task's hard rule allows only card citations, so the card says "Task 9's acceptance wording" and does not write the line number. The point itself is carried in full.

### Change 7: Drop the live-proof sentence from base F1's consequence
- **Status**: Applied
- **Source**: V3 F1 consequence clause about the live proof
- **Target**: M1 consequence (clause deleted)
- **Before**: The consequence ended with a clause about the live proof.
- **After**: Clause absent. Listed in "Folded or not carried" as dropped, with the reason (`source.md` puts the live proof outside the plan; X-002, 87%, all three advocates DROP).
- **Provenance tag**: `<!-- Source: V3 F1 consequence (live-proof clause removed) + V1 F1 + V2 F1, Change #1 #7, Disposition: merged-from-multiple -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 8: Drop the inexact `tools:` premise from base "What I checked"
- **Status**: Applied
- **Source**: V3 "What I checked"
- **Target**: "What the cards checked"
- **Before**: A premise about how `tools:` lines are written, followed by the conclusion that a trailing `model: inherit` line keeps the frontmatter valid.
- **After**: Conclusion only, marked "conclusion only; the premise is not carried". The premise is listed as dropped in "Folded or not carried" with the reason (false for two Task 5 agent files per the correctness judges). The judges' line citations are not carried.
- **Provenance tag**: `<!-- Source: V3 What I checked, Change #8, Disposition: modified -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 9: Add the merged header and Verdict
- **Status**: Applied
- **Source**: V3 verdict (base), V1 and V2 verdicts
- **Target**: New header block and `## Verdict`
- **Before**: Base header was `persona`, `model_class`, `reviewer_confidence_self_reported`; verdict "FAIL. One Blocking finding (F1). ...".
- **After**: Three provenance header comments; key: value block with `merge_method: adversarial`, `cards_merged`, `base_card: reviewer-3`, `debate_depth: standard`, `convergence_diff_points: 1.00`, `convergence_status: BLOCKED_BY_INVARIANTS (INV-001)`, `calibration_weights` (0.80, 0.72, 0.79). Verdict: FAIL, one Blocking finding (M1), the other four Medium (M2, M3) or Note (M4, M5). The base's sentence that the 32 files are right, the order works and the plugin mirror check is handled is kept and attributed to reviewer-3. Reviewer-2's own category and label are not carried.
- **Provenance tag**: `<!-- Source: V3 verdict (base) + V1 verdict + V2 verdict, Change #9, Disposition: merged-from-multiple -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 10: Add "Folded or not carried" and the union of checked and not checked
- **Status**: Applied
- **Source**: V1, V2, V3 "What I checked" sections and not-checked disclosures
- **Target**: New sections `## Folded or not carried`, `## What the cards checked`, `## Not checked`
- **Before**: Sections did not exist (each card had its own "What I checked").
- **After**: "Folded or not carried" lists seven items: V1 F2 folded, V1 F2's file list dropped, V1 F3 and F4 merged, V2 F1 merged with its framing not used, V2's own label not carried, V3's live-proof clause dropped, V3's `tools:` premise dropped. "What the cards checked" is a union tagged per card, including V2's note that live proof is outside the plan and that no other omitted in-plan requirement group was established. "Not checked" is a union of the three disclosures. V1 F2's [INFERRED] sentence about `sc-adversarial` `--agents` and the `sc-brainstorm` rotation is carried there as a not-established item, so no V1 anchor is silently lost.
- **Provenance tag**: `<!-- Source: union of the V1, V2 and V3 "What I checked" sections, Change #8 #10, Disposition: merged-from-multiple -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 11: Add "Probe notes (raised by no card)"
- **Status**: Applied
- **Source**: `invariant-probe.md` (Round 2.5), not a card
- **Target**: New section after "Folded or not carried"
- **Before**: Section did not exist.
- **After**: A short intro (not findings, no grade, no citation; gate blocked by INV-001, which stays open at depth standard) and one-line statements for INV-001 (HIGH), INV-002, INV-006, INV-008 (MEDIUM), plus a pointer for the LOW items (INV-003, INV-009 unaddressed; INV-004, INV-005, INV-007, INV-010 addressed). No file:line anywhere in the section.
- **Provenance tag**: `<!-- Source: adversarial/invariant-probe.md (Round 2.5 fault-finder), not a card, Change #11, Disposition: modified (IDs and one-line statements only) -->`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

## Post-Merge Validation

Checks were run by a read-only script against the merged card and the three original cards. First run: one failure (the "Folded or not carried" tag read "Changes #2 ..." and did not match the `Change #N` tag format). Fixed, then re-run once: all checks PASS.

### Structural Integrity
- Heading hierarchy: PASS. One H1; six H2 (Verdict, Findings, Folded or not carried, Probe notes (raised by no card), What the cards checked, Not checked); five H3 under Findings; no skipped level.
- Section ordering: PASS. Matches the plan's target card layout, items 1 to 7. Findings run M1 Blocking (Decision), M2 Medium, M3 Medium, M4 Note, M5 Note.
- Document flow: PASS. Every finding has a grade line, `Statement:`, `Raised by:`, `Debate confidence:` (91%, 72%, 85%, 87%, 86%), `Citations (as given by the cards):` and `Fix:`. M1 names reviewer-1 F2 (Medium, method gap) as folded.
- Provenance: PASS. All three header comments present. 68 `<!-- Source: ... -->` tags, each with `Change #N` and a disposition of preserved-exact, modified or merged-from-multiple. Every finding, all 32 citation-list lines, every other line that carries a file:line, every grade line and the verdict carry a tag.

### Internal References
- Total references: 23 distinct (12 finding cross-references: M1 to M5 in the verdict, M1, M4, M5 in "Folded or not carried", M1 and M2 in the probe notes; 10 INV ids, INV-001 to INV-010; 1 file pointer, `adversarial/invariant-probe.md`)
- Resolved: 23 (finding ids exist as H3 headings; every INV id is in `invariant-probe.md`; the pointer resolves relative to `merged-card.md`)
- Broken: 0

### Citation Check
- Card citations of the five surviving findings and of the checked sections: 49 of 49 present.
- New file:line tokens: 0. Every file:line in the card is either an exact card string or a full-path form of a card's shorthand on the same file and line (two cases: `retry.md:172`, `SKILL.md:414`, see Change 1).
- Every line number written in "line N" form is one the cards give. Plan line 113 does not appear (see Change 6).
- Probe-notes section: no file:line and no "line N".

### Contradiction Re-Scan
- New contradictions introduced: 0
- Details: grade lines read Blocking, Medium, Medium, Note, Note and match the verdict's "One Blocking finding (M1)". The verdict's "the order works" agrees with M4 (no effect in file order). M2's "about 16" agrees with its annotation (15 to 17). M1's fix ("may be incomplete") agrees with probe note INV-001. No remaining text says the live proof is part of the plan; "Folded or not carried" and V2's checked line both say it is outside. The kept `tools:` conclusion does not depend on the dropped premise.

### Threshold-Preservation Check
- PASS. Present as given: plan lines 28, 32, 75, 81, 97, 104, 110, 132; `.md:108`; all `retry.md` lines (71 marked indirect, 100 marked agent-type selection, 172, 176-179, 187, 189); troubleshoot `SKILL.md` 39, 406, 414; `commands/troubleshoot.md:55`; `docs/reference/model-aliases.md` 3, 17, 33, 50, 150, 180; `artifacts/codegraph-grounding.md:22-26`; `test.yml:47`, `test.yml:106`; `.pre-commit-config.yaml:126-134`; `Makefile:48-50`; the three test-file cites and `tests/unit/test_cli_install.py`; `sc-implement-protocol/SKILL.md:97`, `:115`; counts 32, 49, 17, 12, 9+7+4+4+8, "2 of the 32"; calibration weights 0.80, 0.72, 0.79; debate confidences 91, 72, 85, 87, 86, 89, 64; `convergence_diff_points: 1.00`.
- Modified with rationale: "about 16" (annotated approximate, 15 to 17), as planned.
- Not carried: plan line 113 (no card gives it; Change 6).

### Dropped-Anchor Audit
- Dropped text absent: PASS. No match for the live-proof clause wording, the `tools:` premise wording, V1's listed `src/superclaude/cli/` file names, or V2's category and label text. Uppercase MEDIUM appears only in the probe notes as probe severity (three lines), not as V2's label.
- Each dropped item is listed with its reason in "Folded or not carried": PASS (4 of 4).
- V1 anchors: every V1 citation (F1, F3, F4 and its checked section) is present. V1 F2's file list is dropped by plan; its [INFERRED] dispatch question is kept under "Not checked".
- V2 anchors: plan line 32, `retry.md:100`, `retry.md:187`, spec item (5), INF-008, all present.
- Debate-only and judge-only line citations (the correctness judges' lines, the probe's evidence lines, the advocates' hook evidence) are absent, as required.

## Summary
- Total changes planned: 11
- Successfully applied: 11
- Failed: 0
- Skipped: 0
- Deviations: 1 escalated (Change 6, plan line 113 not carried because no card gives it). 2 noted (Changes 3 and 4, `Fix:` lines say reviewer-3 gave no fix text and restate the gap, to meet the rule that every finding has a fix; no citation added).
- Post-merge validation: PASS (one tag-format failure on the first run, fixed, re-checked once)
- Pipeline status (from the debate, not the merge): convergence BLOCKED_BY_INVARIANTS (INV-001); the merged card carries the probe notes.
