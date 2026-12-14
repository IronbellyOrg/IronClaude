# Merge Execution Log

## Metadata
- Base: Variant B (variant-2-original.md, reviewer 2 card, opus:qa)
- Other variant: Variant A (variant-1-original.md, reviewer 1 card, haiku:analyzer)
- Executor: merge-executor agent
- Plan: `.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/artifacts/reflect-1/adversarial/adversarial/refactor-plan.md`
- Merged output: `.dev/tasks/to-do/TASK-WF-implUnattendedR1-20261214-035117/artifacts/reflect-1/adversarial/merged-findings.md`
- Changes applied: 7 of 7 planned
- Status: success
- Timestamp: 2026-12-14

## Changes Applied

### Change 1: Add R1-1 as merged finding (from Variant A, widened)
- **Status**: Applied
- **Source**: Variant A, finding R1-1; INV-011; forced Round 3 qualification
- **Target**: Base, new finding, placed as MF-1 (Blocking, Missing)
- **Before**: Base had no finding on refusals before a source exists. Variant A R1-1 said only that Task 3 requires a plan file and Task 7 needs a contract for early refusals, with a repair of "define the writer inputs and output for refusals" plus two fixtures.
- **After**: MF-1 states the Task 3 versus Task 7 conflict and the four-part consequence: (a) null `plan_sha256`, null `plan_path` (departure from UI-07 at source.md:49), `tasks_total: 0`; (b) intake order so a parse refusal with a readable `--report-dir` runs `check-dir` and `write`, while a missing or duplicate `--report-dir` stays chat-only; (c) E-NO-SOURCE fixture; (d) E-SOURCE-MISSING fixture. Citations: all five from R1-1 plus source.md:49, source.md:52 and SKILL.md:61 from the plan.
- **Provenance tag**: `<!-- Source: Variant A (reviewer 1 card), finding R1-1 - merged per Change #1 (target MF-1; ...; disposition: incorporated) -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK
- **Note**: The plan says "insert after R2-F1 in Blocking order"; the task instruction fixed the order as MF-1 = R1-1, MF-2 = R2-F1, so the instruction's order was followed.

### Change 2: Merge R1-2 and R2-F5 into one finding, regrade to Blocking
- **Status**: Applied
- **Source**: Variant A R1-2 (Blocking) and Variant B R2-F5 (Medium); INV-006, INV-012
- **Target**: Base finding R2-F5, replaced; placed as MF-3 (Blocking, Decision)
- **Before**: R2-F5 Medium (two approximations in Task 5: blocked line after a retry record, E-PLAN-CHANGED before the first start line) and R1-2 Blocking (blocked line after a retry record only).
- **After**: One finding MF-3 with claim parts (i) row B versus rows P and H and (ii) the pre-start re-pin covering `plan` and `source_sha256`; consequence cites UI-37 (source.md:166), the ordered resume conditions, two fixtures (blocked after a retry record; header-only ledger with a differing pinned hash), and the reader note on WORKER-CONTRACT.md:343. R2-F5's third test case (an eligible-Ruling ledger) was kept as written in the base, stated as "kept alongside these two", so no base content is lost. Citations: the union of R1-2 and R2-F5 plus source.md:166, ledger.md:160 and SKILL.md:48 from the plan.
- **Provenance tag**: `<!-- Source: Variant A (reviewer 1 card) finding R1-2 and Variant B (reviewer 2 card) finding R2-F5 - merged per Change #2 (target MF-3; ...; disposition: merged, base finding replaced) -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 3: Regrade R2-F3 to Blocking
- **Status**: Applied
- **Source**: Variant B R2-F3 (Medium); Round 2 concessions of both advocates; INV-005
- **Target**: Base finding R2-F3; placed as MF-4 (Blocking, Decision)
- **Before**: Medium; claim ended "so this is not graded Blocking".
- **After**: Blocking (Decision). Claim and consequence kept. Added: UI-03 requires no containment "at any depth", the rule at plan:39 and the test table at plan:43 are what changes, and no safety harm was found (revert and archive do not touch ancestors, INV-005), so the grade rests on the required behaviour. Citation plan:43 added from the plan.
- **Provenance tag**: `<!-- Source: Variant B (reviewer 2 card), finding R2-F3 - merged per Change #3 (target MF-4; ...; disposition: modified) -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK
- **Note**: The base claim's last clause "so this is not graded Blocking" contradicted the new grade, so it was replaced by "but UI-03's wording does not [leave it open]". This is the minimum edit needed to keep the finding consistent with Change 3 and is the only wording change beyond the plan's additions.

### Change 4: Strengthen R2-F1 consequence (stays Blocking)
- **Status**: Applied
- **Source**: Variant B R2-F1; INV-004; Round 1 agreement of both advocates
- **Target**: Base finding R2-F1; placed as MF-2 (Blocking, Decision)
- **Before**: Consequence named the load-line or step 1 repair and a static pin. The card stated no "Task 8 exactly these changes" implication, so there was nothing to replace.
- **After**: Added: the stop inside the Wave 0 step 1 edit (plan:149) fits the "exactly these changes" check (plan:154), so that check is not an obstacle; the refusal text would exist twice (plan:37 and SKILL.md), so a Task 11 pin must compare both copies; the plan:15 goal "attended runs behave exactly as before" needs a qualifier because UI-02 changes attended runs that pass these flags (SKILL.md:61). Citations plan:15, plan:154 and SKILL.md:61 added from the plan.
- **Provenance tag**: `<!-- Source: Variant B (reviewer 2 card), finding R2-F1 - merged per Change #4 (target MF-2; ...; disposition: modified) -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 5: Extend R2-F4 to the `write` subcommand; keep Medium
- **Status**: Applied
- **Source**: Variant B R2-F4; INV-014
- **Target**: Base finding R2-F4; placed as MF-5 (Medium)
- **Before**: Claim and consequence covered check-dir only.
- **After**: Claim and consequence cover both check-dir and `write` (checkout root needed to drop paths outside the checkout from `artifacts`; no root argument; no git command allowed per plan:44, 72). Tag: grounded for check-dir, INFERRED for the `write` part. Citation plan:72 added (from the plan).
- **Provenance tag**: `<!-- Source: Variant B (reviewer 2 card), finding R2-F4 - merged per Change #5 (target MF-5; ...; disposition: modified) -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK
- **Note**: The consequence names Task 1 (check-dir) and Task 3 (write) because the plan places `write` in Task 3 (plan:72).

### Change 6: Regrade R2-F2 Medium to Note; R2-F8 Note to Medium
- **Status**: Applied
- **Source**: R2-F2 conceded to Note by its own advocate and by Variant A; R2-F8 raised by INV-013
- **Target**: Base findings R2-F2 (MF-9, Note, INFERRED) and R2-F8 (MF-8, Medium, grounded)
- **Before**: R2-F2 Medium; R2-F8 Note.
- **After**: MF-9 Note, with a grade-basis sentence (plan:37 "unattended: false and nothing else changes", conceded by both advocates); plan:37 added as a citation. MF-8 Medium, with a grade-basis sentence (the Task 12 full run rests on it, so not form only; no task is unable to pass its own check, so not Blocking). Tags unchanged.
- **Provenance tag**: `<!-- Source: Variant B (reviewer 2 card), finding R2-F2 - merged per Change #6 (target MF-9; ...) -->` and `<!-- Source: Variant B (reviewer 2 card), finding R2-F8 - merged per Change #6 (target MF-8; ...) -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

### Change 7: Keep R2-F6, R2-F7 (Medium) and R2-F9, R2-F10 (Note) as they stand
- **Status**: Applied (no text change, as planned)
- **Source**: Variant B
- **Target**: MF-6 (R2-F6), MF-7 (R2-F7), MF-10 (R2-F9), MF-11 (R2-F10)
- **Before / After**: Claim, consequence, citations and tag carried over unchanged (folded YAML text joined into prose).
- **Provenance tag**: `<!-- Source: Variant B (reviewer 2 card), finding <id> - merged per Change #7 (target MF-n; ...; disposition: kept) -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: OK. One H1 (title), H2 sections Scope, Summary Table, Findings, then H3 MF-1 to MF-11 under Findings. No level is skipped.
- Section ordering: OK. Blocking MF-1 to MF-4, Medium MF-5 to MF-8, Note MF-9 to MF-11, in the order the task fixed.
- Document flow: OK. Each finding has Grade, Claim, Consequence, Citations, Tag, Source ids and a provenance comment. The three provenance header comments from Section 6 of the artifact templates sit at the top.
- Ids: OK. MF-1 to MF-11 each occur once as a heading (grep count 1 each) and once in the summary table.
- Grades: OK. Counts are 4 Blocking, 4 Medium, 3 Note, and the summary table and the finding sections agree.
- Leftovers: none. No unfilled placeholder and no em dash remain in the merged file.

### Internal References
- Citations of R1-1 (5), R1-2 (5) and R2-F1 to R2-F10 (43 lines): 53 citation lines, 49 distinct per-card citations after removing repeats inside a card; all 49 found as exact full-path lines in the merged file. Missing: 0.
- Citations added beyond the sources, each named in the plan: plan:15, plan:154 (Change 4); plan:43 (Change 3); source.md:166, SKILL.md:48, ledger.md:160 (Change 2); source.md:49, source.md:52, SKILL.md:61 (Change 1). plan:72 (Change 5) was already a cited line of R1-1. No other citation was added.
- Paths: all citations keep full repository-relative paths; none was shortened to a bare file name.
- Broken references: 0.

### Contradiction Re-Scan
- New contradictions introduced: 0.
- Interactions checked and found compatible:
  - MF-9 (ignore the reference when parse reports unattended: false) and MF-2 (refuse an attended run that carries a banned flag): MF-9 concerns a quoted word with no banned flag and no refusal from parse; MF-2 concerns real banned flags without `--unattended`. They cover different inputs. If both are fixed, the MF-2 refusal takes precedence over the MF-9 clause when the flags are present. No text was added to say so, since the plan does not call for it.
  - MF-1 (nullable `plan_path`, `plan_sha256`, `tasks_total: 0` for refusals) and MF-8 (exact-key tests of Tasks 3 and 4): MF-1 changes values, not the key set, so the exact-key rule is not disturbed.
  - MF-3 and MF-8 both touch Task 5 preflight: MF-3 changes when a status is returned, MF-8 changes which keys the preflight contract may hold.
  - MF-4 and MF-5 both touch check-dir in Task 1: one changes the containment rule, the other the root of the `.dev/` test.
- The base claim "so this is not graded Blocking" in R2-F3 was reworded as part of Change 3 (see Change 3 note); this removes what would have been a contradiction with the new grade.

### Not carried over (outside the specified output format)
- Card-level fields `reviewer_id`, `persona`, `model_class`, `model_self_report`, `verdict`, `scope_checked` and `unverified_items` of both cards stay in variant-1-original.md and variant-2-original.md. The Scope paragraph of the merged file summarises the review target and carries the plan's grading rule.
- Probe observations INV-002, INV-003 and INV-009 are not card findings and were kept out, as the plan states.

## Summary
- Total changes planned: 7
- Successfully applied: 7
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
