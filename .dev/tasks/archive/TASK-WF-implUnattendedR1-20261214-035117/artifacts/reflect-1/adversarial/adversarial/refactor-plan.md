# Refactoring Plan: Merge into Base (Variant B = variant-2-reviewer-2-card)

## Overview
- Base: Variant B (variant-2-original.md, reviewer 2 card, opus:qa)
- Incorporating strengths from: Variant A (variant-1-original.md, reviewer 1 card, haiku:analyzer), plus invariant-probe outcomes INV-004, INV-006, INV-011, INV-013, INV-014
- Planned changes: 7
- Risk level: Low (every change edits finding text or grade; no finding is removed)
- Merged output: `merged-findings.md` in the output folder (the folder that contains `adversarial/`); the verdict file `merged-verdict.yaml` is written by the judge from the merged findings, not by the merge executor.

Grading rule for every change (the lead's rule): Blocking only when correcting the finding changes a named decision, acceptance check or required behaviour, when a required deliverable is absent in substance, or when following the plan would break a safety boundary or leave a task unable to pass its own acceptance check; otherwise Medium (real defect nothing named rests on) or Note (form only).

## Planned Changes

### Change 1: Add R1-1 as merged finding M-1 (from Variant A, widened)
- **Source**: Variant A, finding R1-1; invariant INV-011; forced Round 3 qualification by the Variant B advocate
- **Target**: Base, new finding (insert after R2-F1 in Blocking order)
- **Rationale**: C-002 (95% confidence, Variant A won); Variant B conceded Blocking in Round 2; INV-011 showed relaxing `write` inputs alone is not enough
- **Integration point**: Claim: Task 3 `write` (plan:72) makes `--plan` and `--tasks-total` required and hashes the plan bytes, but Task 7 (plan:138) requires one `write` per pre-run refusal (E-NO-SOURCE, E-SOURCE-MISSING, parse refusals) where no plan exists. Consequence (all four parts): (a) `write` takes no plan and no task count for refusals before source resolution: `plan_sha256: null`, `plan_path: null` (a departure from UI-07 at source.md:49 that the owner should see), `tasks_total: 0`; (b) the intake order lets a parse refusal that has a readable `--report-dir` run `check-dir` and `write` (missing or duplicate `--report-dir` stays chat-only); (c) a Task 4 fixture: E-NO-SOURCE with a valid `--report-dir` gives a failed contract with null `plan_sha256` and `tasks_total: 0`; (d) a missing-path fixture (E-SOURCE-MISSING). Grade Blocking (Missing). Citations: plan:72, 138; source.md:41, 49, 50, 52, 77; SKILL.md:61. Tag grounded. source_ids: R1-1, INV-011.
- **Risk**: Low - additive

### Change 2: Merge R1-2 and R2-F5 into one finding M-2, regrade to Blocking
- **Source**: Variant A R1-2 (Blocking) and Variant B R2-F5 (Medium); invariants INV-006, INV-012; forced Round 3 (both advocates ACCEPT)
- **Target**: Base finding R2-F5 (replace, keep its id R2-F5 as a source id)
- **Rationale**: C-001 and C-004 describe one defect class in the same Task 5 sentences. Same standard as R2-F3: correcting it changes required behaviour (UI-37, source.md:166: the preflight returns what a real run would give)
- **Integration point**: Claim: (i) plan:106 treats "a halt or a blocked line with no eligible Ruling" as operator-review-not-run, but a blocked line after a retry record is resume row B (ledger.md:164), which runs the retry ladder; only rows P and H (ledger.md:159, 160) are operator reviews (spec M-12 source.md:341, UI-12 source.md:91). (ii) plan:110 returns E-PLAN-CHANGED whenever the pinned hash differs, but a differing hash before the first `T<id>: start` line is re-pinned (managed-workspace.md:44; SKILL.md:48), and the pin covers both `plan` and `source_sha256`. Consequence: state rows P and H and the PLAN pin rule exactly as the sources give them, with two fixtures: a blocked line after a retry record, and a header-only ledger with a differing pinned hash; neither may return blocked or E-PLAN-CHANGED. Note for the reader: WORKER-CONTRACT.md:343 already freezes the row-B state, which limits harm but does not change the required behaviour. Grade Blocking (Decision). Tag grounded. source_ids: R1-2, R2-F5, INV-006, INV-012.
- **Risk**: Medium - modifies an existing finding's grade

### Change 3: Regrade R2-F3 to Blocking
- **Source**: Variant B R2-F3 (Medium); Round 2 concessions by both advocates; invariant INV-005
- **Target**: Base finding R2-F3
- **Rationale**: UI-03 (source.md:33) says the directory "contains neither the source nor the ledger" at any depth; plan:39 refuses only "the parent of, or equal to"; Task 1's test table (plan:43) has one case per listed refusal. Same standard as Change 2
- **Integration point**: Keep claim and consequence; add that no safety harm was found (revert and archive do not touch ancestors, INV-005), so the grade rests on the stated required behaviour. Grade Blocking (Decision). Tag grounded. source_ids: R2-F3, INV-005.
- **Risk**: Low

### Change 4: Strengthen R2-F1 consequence (stays Blocking)
- **Source**: Variant B R2-F1; invariant INV-004; Round 1 agreement of both advocates
- **Target**: Base finding R2-F1
- **Rationale**: C-003 (90% confidence, Variant B won). INV-004 corrected one argument: adding the stop inside the Wave 0 step 1 edit (plan:149) fits the "exactly these changes" check (plan:154), so that check is not an obstacle
- **Integration point**: Replace the "Task 8 exactly these changes" implication (none is stated in the card); add that the exact refusal text would then exist twice (parse at plan:37 and SKILL.md), so a Task 11 pin must compare both copies, and the plan:15 goal "attended runs behave exactly as before" needs a qualifier because UI-02 deliberately changes attended runs that pass these flags (SKILL.md:61 otherwise walks `--plan-only` as an option and builds the plan). Tag grounded. source_ids: R2-F1, INV-004.
- **Risk**: Low

### Change 5: Extend R2-F4 to the `write` subcommand; keep Medium
- **Source**: Variant B R2-F4; invariant INV-014
- **Target**: Base finding R2-F4
- **Rationale**: `write` also needs the checkout root to drop paths outside the checkout from `artifacts` (plan:72) and has no root argument; no git command is allowed (plan:44, 72); precedent `archive_workspace.py --root`
- **Integration point**: Add "both check-dir and write" to claim and consequence; tag the `write` part INFERRED (the debate did not re-read archive_workspace.py beyond lines 128-133). Grade Medium. source_ids: R2-F4, INV-014.
- **Risk**: Low

### Change 6: Regrade R2-F2 Medium to Note; R2-F8 Note to Medium
- **Source**: R2-F2 conceded to Note by its own advocate and by Variant A (plan:37 "unattended: false and nothing else changes"); R2-F8 raised by invariant INV-013 (Task 4 "no key outside the UI-07 set", plan:96, versus Task 5 keys `implement.plan_only` and `implement.preflight`, plan:106; the Task 12 full run would exercise both)
- **Target**: Base findings R2-F2 and R2-F8
- **Rationale**: grade by consequence under the lead's rule. R2-F8 now has a named acceptance check resting on it (Task 12 full run), so it is a real defect, not form only; no task is made unable to pass its own check, so it is not Blocking
- **Integration point**: Change only grade and consequence-basis sentence. Tags unchanged (R2-F2 INFERRED, R2-F8 grounded). source_ids: R2-F2, R2-F8, INV-013.
- **Risk**: Low

### Change 7: Keep R2-F6, R2-F7 (Medium) and R2-F9, R2-F10 (Note) as they stand
- **Source**: Variant B
- **Target**: Base findings R2-F6, R2-F7, R2-F9, R2-F10
- **Rationale**: Both advocates ended at Medium for R2-F6 and R2-F7 (Variant A advocate said Note; Variant B advocate and the judge keep Medium because the plan:141 ban is narrower than the existing test at test_task_workspace_lifecycle.py:267 and a reference citing `ledger.md:NN` would pass Task 7 but fail Task 12); R2-F9 and R2-F10 are Notes by both
- **Integration point**: No change to text
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|----------------------------|
| S-001 | Variant A's two-finding, all-Blocking spread | The merge uses Variant B's consequence-graded spread; the debate agreed grades follow consequence (S-001 split but no effect on any finding) |
| S-002 | Variant A's repair-instruction-only consequence | Variant B's "affected action and grade basis" phrasing is kept (both advocates agree) |
| S-003 | Variant A's area-list scope | Variant B's M-item trace is kept (both advocates agree) |
| X-003 | Variant A's claim "Two remaining defects" | Dropped: contradicted by R2-F1, the Task 5 pin boundary and R2-F3 |
| Probe observations INV-002, INV-003, INV-009 | New Medium issues the fault-finder found (preflight versus the freeze rule and "ledger is proof"; eligible-Ruling test not pointed to; `--stop none` shapes without a status) | Not card findings and not debated; kept out of `findings` and listed under `probe_observations` for the lead |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Missing Blocking finding; plan could ship a writer that cannot report early refusals | Re-add from Variant A R1-1 |
| 2 | Medium | Grade of a merged finding wrong | Restore R2-F5 Medium, R1-2 Blocking separately |
| 3 | Low | Over-blocking by one wording defect | Revert to Medium |
| 4 | Low | Reviser misled about Task 8 check | Restore original text |
| 5 | Low | Extra scope in a Medium | Remove the write sentence |
| 6 | Low | Grade drift on two minor findings | Revert grades |
| 7 | Low | None | None |

## Review Status
- [x] Auto-approved (default)
- Approved by: auto
- Approval timestamp: 2026-12-14
