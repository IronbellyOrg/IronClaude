# Refactoring Plan

## Overview

- Base variant: Variant 2 (`adversarial/adversarial/variant-2-original.md`, reviewer 2 card, qa, opus class); combined score 0.8936 against 0.6867 (`base-selection.md`).
- Incorporated from Variant 1 (`variant-1-original.md`): finding R1; the grade class Blocking (Missing) for the read-only test; the concise R3 fix; its "Checked and found sound" items.
- Output: one merged review card, `adversarial/merged-output.md` (under the reflect output folder), in the reviewer-card form (header, Deviations table with a grade for every row, coverage verdict, checked and found sound, could not verify, follow-up candidates, finding counts).
- Changes planned: 10. Changes not made: 5. Overall risk: Low (document-only merge, no code).
- Shared inputs the executor must Read: `variant-1-original.md`, `variant-2-original.md`, `diff-analysis.md`, `parts/consensus.md`, `parts/round1-variant1.md`, `parts/round1-variant2.md`, `parts/round2-variant1.md`, `parts/round2-variant2.md`, `invariant-probe.md`, `base-selection.md` (all in `.dev/reflect/pre-designSpec-20261204055824/adversarial/adversarial/`, except the two variant files which are in the same folder). The plan and spec under review are `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md` (PLAN) and `.../source.md` (SPEC).

## Planned Changes

### Change 1: add finding B1 (Task 4 stage and level validation), Blocking (Decision)
- Source: Variant 1, R1; debate points C-004, X-002; both advocates settled it as Blocking (Decision) in Round 2; evidence added by advocate 2: `approval_record.py:39,61-64,126-129` (a stage that fails the pattern raises `ApprovalError` with reason `bad-stage`, which PLAN:60 does not handle, so one malformed `next-steps.md` aborts the whole listing, against SPEC:104 "Per-item trouble is a `report` row"; a stage such as `bogus` passes the pattern, finds no row and becomes an `unadopted` candidate, against SPEC:97).
- Target: new row B1 of the Deviations table.
- Approach: insert. Rationale: Round 2, both advocates; the card of Variant 2 had called Task 4 sound without testing this path.
- Required fix text (resolves invariant INV-022, `invariant-probe.md`): Task 4 validates the stage against the closed set `research, spec, plan, implement, debug` and the level against `none, worktree, full, full-submit` before any classification or adoption lookup, for every source (entry prompt, kept line and `next-steps.md`). A value outside the set, or a value that makes `adopt_show` raise `bad-stage`, becomes the existing closed word `level-unknown` (no eighth word, so the seven-word Constraint at PLAN:23 stands); level `none` with stage `implement` stays `stage-no-brief`; only `research, spec, plan, debug` reach `adopt_show`. Add acceptance cases for an unknown, a blank and an upper-case stage and level, and for a per-item exception becoming a report row.
- Risk: Low.

### Change 2: replace D1 and R2 by one finding B2 (Task 5 read-only test), Blocking (Missing), label HIGH kept from Variant 2
- Source: Variant 2 D1 and Variant 1 R2; debate points C-001, X-001; the two advocates converged on Blocking (Missing) with a narrowed basis: SPEC:131 names "file-write functions patched to fail" and PLAN:76 patches only `os.rename`, `os.replace`, `os.remove` and `os.unlink` (remove and move calls), no write call; the snapshot is not said to be recursive and does not cover `<launch_cwd>/.dev/issues/N/`.
- Approach: replace. The grade class changes from Variant 2's Blocking (Decision) to Blocking (Missing) (Variant 1's classification, adopted by both advocates). Keep Variant 2's HIGH label (the one HIGH reviewer label of the run).
- Required fix text (from INV-023): run the verb through `CliRunner` as well as `build`; patch write-capable calls only, by mode or flags (`builtins.open` and `os.open` with write, append or create flags, `Path.write_text`, `Path.write_bytes`, `os.mkdir`, `os.makedirs`), so that the reads the command needs (`Path.read_bytes`, `read_text`, `os.lstat`) keep working; make the snapshot recursive and include the `launch_cwd` tree.
- Risk: Low.

### Change 3: merge R3 and D4 into one finding B3 (Task 8 acceptance), Blocking (Decision)
- Source: Variant 1 R3 and Variant 2 D4; debate point C-002; both advocates: tie, Blocking (Decision). Evidence: PLAN:114 says the only remaining `/sc:sweep` mentions are WC-16, WC-19 and the never-as-worker list; `src/superclaude/commands/sweep.md:27-30` and `docs/designs/orchestrator-mode.md:1,13` legitimately mention it; PLAN:115 forbids changing the sweep command.
- Required fix text: keep the first half of the criterion (no sentence may say the sweep notices or finds `result.md` or `stage.md`) and drop the blanket restriction; word the check as sentences that name `/sc:sweep` together with `result.md` or `stage.md`, so that the true statement at `docs/designs/issue-closeout-coordinator-route.md:22` (sweep probes) does not match (INV-024).
- Risk: Low.

### Change 4: re-grade D2 and D3 to Medium (M1, M2)
- Source: Variant 2 D2, D3; debate point C-005. Variant 2's advocate conceded Medium in Round 2 (the output is a closed schema, PLAN:23 and PLAN:72; the spec's own test table at SPEC:155-157 has no `approved` case). Variant 1's advocate kept the no-`approved` assertion as Blocking (Missing); the dissent is recorded in the merged card's note on M1 and in `base-selection.md`.
- Approach: modify the grade; keep Variant 2's fix text (an `approved` absence assertion in the CLI tests, a pin for "authorizes nothing" at clause level, one golden-output test of the schema and one for `--all`).

### Change 5: keep D6 as Medium (M3), D7 as Medium (M4), D9 as Medium (M5)
- Source: Variant 2; points C-003, C-007, C-008. D6: plan line 48 says "choose a line the same way `check_next_steps` does" but `check_next_steps` refuses unless exactly one line exists (`stage_steps.py:109-114`). D7: PLAN:22 says the import-boundary scan covers the new module; it covers only `issue_watch` (`tests/issue_watch/test_module_boundaries.py:33-34`). D9: the sort key for report rows without `issue` (PLAN:23, PLAN:72).

### Change 6: add M6, the missing explicit `--config` path in Task 6
- Source: Variant 2's Round 2 statement, "Anything missed" item 1 (`parts/round2-variant2.md`): SPEC:70 says `--config` works as for claim-status; PLAN:86 says the config path comes from `_config_for_repo(repo)` or `_DEFAULT_CONFIG` and never says to use an explicit `--config` first (`cli.py:888-889`). Medium; no case in PLAN:90 tests `--config`.

### Change 7: remove D5 and D10 (dependency declarations) and D12
- Rationale: not defects. `/sc:implement` runs unmarked tasks in source order and ignores `Depends on:` (`src/superclaude/skills/sc-implement-protocol/SKILL.md:97,115`); both advocates agreed in Round 2 (C-006). D12 is not a defect (PLAN:75 already tests the bound). D11 was a positive note and is not a finding.

### Change 8: keep D8 as Note (N1) and add N2 (the `governed` array row fields are undefined)
- Source: Variant 2 D8 (conceded to Note); N2 from Variant 2's Round 2 "Anything missed" item 2.

### Change 9: add the follow-up candidates from the invariant probe
- Source: `invariant-probe.md`: the ten MEDIUM items (INV-003, 006, 007, 008, 009, 011, 012, 014, 017, 023) and the LOW items, listed under "Follow-up candidates" with their evidence, NOT as graded findings (single-agent claims that no advocate debated). INV-023 is already folded into Change 2 and INV-022 into Change 1, INV-024 into Change 3.

### Change 10: union of "Checked and found sound" and "Could not verify"
- Source: both variants. Keep every sound item once, with its citation (Variant 1: Tasks 1, 2, 6, 7, 9; Variant 2: Tasks 1 to 4, 6 to 9 and the three scans). Merge "Could not verify" (no tests, lint or CLI were run; two test files not opened; live data not read).

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base or the debate outcome stands |
|---|---|---|
| S-003 | Variant 1's label column holding a grade word | form defect; Variant 2's blank-or-HIGH label use stays |
| C-005 (no-`approved` assertion) | Variant 1: Blocking (Missing) | Variant 2's advocate conceded Medium with evidence (closed schema); dissent recorded, not adopted |
| C-003 | Variant 1: Note, not counted | the instruction at PLAN:48 cannot be followed as written; kept at Medium |
| Probe items INV-003 to INV-020, 023 to 026 as graded findings | fault-finder verdicts | not debated; carried as follow-up candidates so they do not change `finding_counts` |
| INV-014 (convergence by grade 0.714) | fault-finder | recorded in `invariant-probe.md`; the convergence figure uses the protocol's definition (agreement on the superior approach) |

## Risk Summary

| Change | Risk | Impact | Rollback |
|---|---|---|---|
| 1 to 3 | Low | determine the three blocking findings and the repair text the surgical route will apply | re-merge from `variant-2-original.md` |
| 4 to 8 | Low | grades of six Medium and two Note findings | same |
| 9 to 10 | Low | follow-up list and union lists | same |

## Review Status

Auto-approved (non-interactive run); timestamp 2026-12-04T06:32:00Z.
