# Merge Log

Base: variant-1-original.md. Plan: refactor-plan.md (7 changes). Output: /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/reflect/pre-designSpec-20261222022423/adversarial/merged-output.md

## Change 1: Final findings list in the Deviations table
- Source: variant-1-original.md rows 1 to 5; variant-2-original.md rows 1 to 16; invariant-probe.md (INV-004, 005, 012, 013, 015, 016, 017); debate scoring matrix confidences as given in the plan.
- Target: merged-output.md, section Deviations (restructured from V1's 5 rows to 19 rows M1 to M19, ordered Blocking, Medium, Note).
- Status: applied. Rows 1 to 4 Blocking (2 Decision, 2 Missing), rows 5 to 11 Medium, rows 12 to 19 Note. Category `Drift` on every row; grade is the prefix of the "What diverged" cell. Two columns were added to the V1 table (Confidence, Provenance). Row 8 and row 19 keep their unresolved marking. Rows 9, 10, 11, 17 and 18 carry "not debated" because the plan gives no confidence for them. Citations are those of the plan rows; evidence cells for rows 6 to 11 and 13 to 15 were filled only from citations inside the plan row text.

## Change 2: Grade corrections from the debate
- Source: debate-transcript.md Round 2 rebuttals, as summarised in refactor-plan.md.
- Target: merged-output.md rows 5 and 2.
- Status: applied. Row 5 (V1 mode check) is Medium, not Blocking (Missing). Row 2 text omits V1's clause "the format step cannot be green until Task 11" and keeps only the job-log and version 0.17.7 points.

## Change 3: Executor-protocol evidence for the baseline
- Source: variant-1-original.md Notes (executor evidence bullet).
- Target: merged-output.md Notes.
- Status: applied. The bullet cites sc-implement-protocol/SKILL.md lines 118, 129-147, 149-159, 178-192 and adds line 100 (the executor ignores `depends-on` and runs in source order). The other V1 notes were kept and re-pointed from V1 finding numbers to merged row numbers (1, 3, 5, 2, 12, 13, 14, 19); no new claim was added to them.

## Change 4: Withdrawn and corrected claims
- Source: debate Round 1 and Round 2 withdrawals and both calibration reports, as listed in refactor-plan.md.
- Target: merged-output.md Notes (appended bullet with five items).
- Status: applied. Items: V2 `test_worker_contract.py:3433-3481` pointer withdrawn; V2 `python -m` complaint withdrawn to Note (row 14); V2 row 2 Blocking grade withdrawn (row 12); the Task 11 staging claim corrected (row 17); the coverage-matrix false-negative list unverified (row 19).

## Change 5: Invariant probe summary
- Source: invariant-probe.md Summary.
- Target: merged-output.md Notes (appended bullet).
- Status: applied. 19 invariants probed, 11 ADDRESSED, 8 UNADDRESSED (HIGH 0, MEDIUM 5, LOW 3); falsifiers of "the planned fixes alone suffice": launcher mode bit (row 5) and rebase drift (row 11). Rows 9, 10, 11 and 18 are named as probe additions.

## Change 6: Adherence summary and verdict
- Source: variant-2-original.md Adherence summary and per-criterion delivery list; counts from refactor-plan.md.
- Target: merged-output.md, section Adherence summary (replaced V1's counts).
- Status: applied. 29 spec units; Drift 19 (4 Blocking, 7 Medium, 8 Note); Authorized 0, Necessary 0, Regression 0; verdict FAIL with four blocking findings; the six REQ-618001 to 618006 lines added with row references updated to the merged numbering. The plan gives no merged "fully adherent" figure, so the report says it was not re-scored and quotes the two source figures instead of inventing one.

## Change 7: Header and provenance
- Source: variant-1-original.md header, refactor-plan.md Change 7.
- Target: merged-output.md header.
- Status: applied. Persona `analyzer + qa (merged)`, grounding root `/home/coder/workspaces/worktrees/IronClaude/issue-618` (live worktree, no snapshot), total deviations 19, convergence 0.81, base variant-1-original. Per-row provenance annotation (V1, V2, probe) is in the Provenance column. The V1 YAML calibration block was not carried over; the two calibrated confidences (0.73, 0.70) are named in the header.

## Skipped changes
- None.
