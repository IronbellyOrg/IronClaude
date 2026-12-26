# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (`variant-1-original.md`, reviewer 1, persona analyzer)
- Incorporating strengths from: Variant 2 (`variant-2-original.md`, reviewer 2, persona qa), the debate (`debate-transcript.md`) and the invariant probe (`invariant-probe.md`)
- Planned changes: 6
- Risk level: Low (overall). One grade of the base changes (finding 1, by concession of its own advocate); every other change adds a finding, a correction or a condition. No finding of the base is removed.
- Finding ids in the merged card: base findings 1 to 6 keep their ids F1 to F6; the finding taken from Variant 2 becomes F7.

## Planned Changes

### Change 1: Regrade F1 from blocking to medium and add its conditions (from the debate, INV-001, INV-002, INV-003)
- **Source**: Round 1 critique by Variant 2's advocate; round 2 concession of Variant 1's advocate (point 1); invariant probe INV-001, INV-002, INV-003
- **Target**: Base, row 1 of the findings table and the F1 row of the findings block (modify the grade, append conditions)
- **Rationale**: U-001 keep at medium by agreement of both advocates in both rounds. The card itself says "It happens only if the implementer writes the command", so no named acceptance check is unable to pass.
- **Integration point**: In the table, replace "**Blocking (Missing)**, affects the test runs of Tasks 7, 8 and 9." by "**Medium** (regraded in the debate from blocking: the failure is conditional and shows loudly in Task 7)." Keep the rest of the row word for word. In the block row F1 set `"blocking":false` and keep `"severity":"MAJOR"`. Append to the table row, after the existing "Fix:" sentence, three conditions: (INV-001) the audit pattern at `tests/skills/test_worker_contract.py` 3282-3285 matches any `gh pr` or `gh api` text, in prose too (3270-3271), so a ban must cover both strings in any form, not one command; (INV-002) with the text banned, no line says how `--monitor 0` with `--pr <N>` gets the branch name, because the head binding bullet (`SKILL.md` 350) is skipped at level 0, so the table-row option is the one without a gap; (INV-003) the table key is the whole stripped line (3335, 3340-3342) and `test_classification_table_has_no_stale_entries` (5330-5335) fails on a key no longer present, so the row is written after the bullet's final wording. Add to the block row F1 the citation `tests/skills/test_worker_contract.py` 5330-5335 (role spec).
- **Concrete anchors preserved**: REQ-1418003; plan lines 144, 150, 171; `test_worker_contract.py` 3282-3285, 3339-3346, 5326-5327; `SKILL.md` 350; Tasks 6, 7, 8, 9.
- **Risk**: Medium — modifies a grade of the base; the change was conceded by the base's own advocate.

### Change 2: Add the placement conditions to F2 (from INV-005 and INV-006)
- **Source**: Invariant probe INV-005, INV-006
- **Target**: Base, row 2 of the findings table (append)
- **Rationale**: U-002 keep at medium by agreement. The fault-finder showed that the correction names no file and that the guide section has room for 2 words only.
- **Integration point**: Append to row 2 after the "Fix:" sentence: "Conditions: the guide section is at 498 of 500 tested words after Task 2 (plan lines 21, 65, 74), so the sentence goes into the two skill notes (Tasks 5 and 6), not into the guide section; and the pull request skill runs in other projects, where `.github/branch-roles.conf` may be missing (`SKILL.md` 348 handles that case for the evidence bullet), so the sentence says what happens then (no roles file: nothing is exempted)." The block row F2 stays as it is (`severity` MAJOR, `blocking` false, which the consumer reads as medium).
- **Concrete anchors preserved**: REQ-1418003, REQ-1418005; plan lines 72, 144; `release.sh` 553-561, 648-649; `.github/branch-roles.conf`.
- **Risk**: Low — additive.

### Change 3: Add the audit condition to F3 (from INV-009)
- **Source**: Invariant probe INV-009
- **Target**: Base, row 3 of the findings table (append)
- **Rationale**: U-003 keep at minor by agreement. A reworded paragraph must not name the push as a git command, because the template is under the audit roots and Task 7 runs that test.
- **Integration point**: Append to row 3: "Condition: a reworded paragraph holds no git or gh command text, and the whole-file digest (plan line 164) is taken after the final wording."
- **Concrete anchors preserved**: REQ-1418004; plan lines 163, 164.
- **Risk**: Low — additive.

### Change 4: Add Variant 2's finding as F7 at grade blocking (from Variant 2)
- **Source**: Variant 2, its finding 1 (the "Deviations" table row and the block row F1), and both round 2 statements
- **Target**: Base, new row 7 of the findings table and a new block row F7 (insert after F6)
- **Rationale**: U-007 keep at blocking by agreement after round 2 (Variant 1's advocate moved from medium to blocking). Ground: a rule is lost. `source.md` 105 makes the decisions of `.dev/issues/1418/decisions.md` binding; lines 17 and 18 of that file each hold a pull request clause; plan line 29 carries both decisions and drops exactly these clauses; plan line 30 passes on only follow-ups; the submit steps of `.dev/issues/1418/launch-prompt.md` name neither statement. Both advocates named medium as the fallback if "lost" is read as "exists nowhere", and both rejected that reading.
- **Integration point**: Table row 7: "**Blocking (a rule is lost).** The coordinator's decisions, which bind the plan, require two statements in the pull request text: nothing in this repository creates an `auto/upstream/...` branch today, and the edit of `docs/developer-guide/documentation-index.md` is outside the issue's file list. Plan line 29 carries both decisions but drops both statements, plan line 30 passes on only follow-ups, and no task, acceptance check or submit step restores them. Fix: one sentence in the plan's Constraints that names both statements and their owner (the session that submits), in the way plan line 31 names an owner for each check outside the tasks. Condition (INV-007): nothing verifies delivery, so the sentence also says that the session's closing report names both statements. Both advocates named medium as the fallback grade." Evidence cell: "plan lines 29, 30; `source.md` 105; `decisions.md` 17-18". Block row: id F7, severity MAJOR, blocking true, category missing-requirement, lens reflect-pre, claim "The plan drops two pull request statements that the binding decisions require (no tool here creates auto/upstream/... branches; the documentation-index edit is outside the issue's file list); no task, check or submit step restores them.", refs empty, citations plan 29-30 (role plan), `source.md` 105 (role spec), `.dev/issues/1418/decisions.md` 17-18 (role spec). The citation of the reviewer brief (lines 798-818) is not carried.
- **Concrete anchors preserved**: plan lines 29, 30; `source.md` 105; `decisions.md` 17, 18; `auto/upstream/...`; `docs/developer-guide/documentation-index.md`.
- **Risk**: Low — additive.

### Change 5: Add Variant 2's adherence statement and the correction about the decisions check (from Variant 2 and the debate)
- **Source**: Variant 2, "Adherence summary"; round 2 concession of Variant 1's advocate (point 2)
- **Target**: Base, the list "What I checked and found sound" (append two bullets)
- **Rationale**: U-008 keep as context; X-001 won by Variant 2.
- **Integration point**: Append: "- Statement of reviewer 2, not rechecked in the debate: the plan addresses the eight numbered requirements and the eleven inferred rows in substance." and "- Correction from the debate: reviewer 1 said it checked the plan against the coordinator's decisions but missed the two pull request statements of `decisions.md` lines 17 and 18; they are finding 7."
- **Concrete anchors preserved**: 498 words, 19 bytes, 61 available (all base bullets stay word for word).
- **Risk**: Low — additive.

### Change 6: Update the header, the verdict sentence and the status table (from the debate)
- **Source**: Scoring matrix of `debate-transcript.md` (C-001, X-001)
- **Target**: Base, header lines, first sentence and the NEXT row of the status table (replace)
- **Rationale**: The counts change from "1 blocking finding, 1 medium finding and 4 notes" to 1 blocking (F7), 2 medium (F1, F2) and 4 notes (F3 to F6).
- **Integration point**: Replace the four header lines by one line: "merged_from: reviewer-1 (analyzer, claude-sonnet-5-6), reviewer-2 (qa, pinned claude-haiku-5-5, observed gpt-6.1-sol)". First sentence becomes: "Merged verdict on the issue 1418 plan: **FAIL**, with 1 blocking finding, 2 medium findings and 4 notes. Nothing was changed and no test was run." Remove the base's second paragraph about the blocked message (it concerns the delivery of the card, not the plan). NEXT row becomes: "Fix finding 7 in the plan's Constraints before the plan is carried out; findings 1 and 2 are for the one Medium pass." The line `reviewer_model_self_report` at the end is replaced by the two self-reports, one per line: "reviewer_model_self_report (reviewer-1): claude-gw-tier1b[1m] (the session also describes itself as Claude Fable 5.2)" and "reviewer_model_self_report (reviewer-2): claude-fable-5-2; session model label: claude-gw-tier2[1m]".
- **Concrete anchors preserved**: the plan file path line; the status table DONE row.
- **Risk**: Low — the counts follow from Changes 1 and 4.

## Threshold and number table (each value must appear in the merged card)

| Value | Where | Disposition |
|-------|-------|-------------|
| 498 words, limit 500 | "found sound" list; F2 condition | preserved |
| 19 bytes of 61 available | "found sound" list | preserved |
| `test_worker_contract.py` 3282-3285, 3339-3346, 5326-5327 | F1 | preserved |
| `test_worker_contract.py` 5330-5335, 3335, 3340-3342, 3270-3271 | F1 conditions | added |
| `SKILL.md` 350 | F1 | preserved |
| `SKILL.md` 348 | F2 condition | added |
| `release.sh` 553-561, 648-649 | F2 | preserved |
| plan lines 144, 150, 171, 72, 163, 207, 185, 15 | F1 to F6 | preserved |
| plan line 164 | F3 condition | added |
| `WORKER-CONTRACT.md` 311-321 (not 316) | F4 | preserved |
| `release-procedure.md` 253-256, line 255 | F5 | preserved |
| `readme_template.md` 418 | F6 | preserved |
| plan lines 29, 30, 31; `source.md` 105; `decisions.md` 17-18 | F7 | added |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|----------------------------|
| S-001, S-002 | Variant 2's title, bold field lines, "In plain words" section and "Deviations" table | Presentation only; S-002 won by Variant 1 (states what was not checked) |
| C-002 | Variant 2's table labels "Drift" and "MEDIUM" for its finding | Contradict its own block; conceded by Variant 2's advocate (round 2, point 1). The merged grade comes from the debate |
| U-009 | Variant 2's remark that the review brief's coverage table has no row for `source.md` 105 | About the brief, not the plan; conceded (round 2, point 4) |
| F2 block label | Changing `MAJOR` to another severity word | `MAJOR` with `blocking` false is the block's form for a medium finding; a label of form only |

Omitted anchors of Variant 2:

| Source variant | Anchor type | Anchor | Reason for omission | Evidence from debate |
|----------------|-------------|--------|---------------------|----------------------|
| Variant 2 | citation | reviewer brief `reviewer-2.md:798-818` with role spec | Not a plan or source file; flagged by the citation pre-check | Round 2, Variant 2, point 4: "conceded" |
| Variant 2 | header | "Grounding root", "Total deviations: 1" | Replaced by the merged header and verdict (Change 6) | S-001: presentation only |
| Variant 2 | text | "Smallest correction ... give each a coverage entry" | The coverage entry concerns the review brief; the correction itself is carried in F7 | Round 2, Variant 2, point 4 |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | F1 keeps the conceded blocking grade | Revert row 1 and block row F1 |
| 2 | Low | F2 lacks its placement conditions | Remove the appended sentence |
| 3 | Low | F3 lacks its condition | Remove the appended sentence |
| 4 | Low | The blocking finding is missing | Remove F7 |
| 5 | Low | Context bullets missing | Remove the two bullets |
| 6 | Low | Verdict line shows the old counts | Revert the lines |

## Review Status
- Auto-approved (default): yes
- User-approved (--interactive): not applicable
- Approved by: auto
- Approval timestamp: 2026-12-26T02:20:00Z
