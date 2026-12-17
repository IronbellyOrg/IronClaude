# Merge Execution Log

## Metadata
- Base: Variant C
- Executor: merge-executor agent
- Changes applied: 25 of 25 planned (21 in the plan body, 4 in the addendum)
- Status: success
- Timestamp: 2026-12-01
- Output: /home/coder/workspaces/worktrees/IronClaude/issue-949/.dev/issues/949/worker-spec/nested/adversarial-1/merged-output.md

## Changes Applied

Each row: status, merged section, provenance tag. Validation columns are in the section "Post-Merge Validation" (all passed unless noted).

| # | Title | Status | Merged section | Provenance tag |
|---|---|---|---|---|
| 1 | Root cause and premise corrections | Applied | 1 | `Source: Variant B, Section 1 (1.1, 1.2), merged per Change #1`. B's "Decision: no initial agent" not copied; moved to OD-1. |
| 2 | Non-goals | Applied | 2.2 | `Source: Variant A, Section 2 "Non-goals", merged per Change #2`. `full --submit` points to OD-3, not copied as settled. |
| 3 | Owner-rule constraints | Applied | 2.3 | `Source: Merge-authored per Change #3`. Restates seed brief K3/K4 only. |
| 4 | Terms | Applied | 3 | `Source: Merge-authored per Change #4`. WC-13 clause text and guard source marked "to confirm". |
| 5 | Roles table and sequence | Applied | 4.1, 4.2 | `Source: Variant A, Sections 3 and 4, merged per Change #5`. State column added; availability check is step 3; OD-1 tags on steps 3, 4, 6. A's "failed launch lets claim re-run" removed. |
| 6 | Start command and brief contract | Applied | FR-6.6, FR-6.9, FR-6.7, 4.2 step 7 | `Source: Variant A, Section 4 step 7 and FR-5, merged per Change #6` |
| 7 | Channel comparison | Applied | 5.1 | `Source: Variant B, Section 4, merged per Change #7` |
| 8 | One versioned handoff file | Applied | 5.2 | `Source: Variant A, Section 5, merged with Base FR-2/FR-3/FR-4, per Change #8`. File location left as a design question with two candidates, because the base and GAP-4-R2 name different places. |
| 9 | One-line FRs, numbering | Applied | 6 (FR-1 to FR-8) | `Source: Base (original, restructured) ... per Change #9`. Clause check below. |
| 10 | `--role` seam | Applied | FR-6.10, FR-6.11 | `Source: Variant A, FR-2 and FR-3, merged per Change #10`. A's file removal on failed launch dropped. |
| 11 | `retire` rules | Applied | FR-8.7 to FR-8.14 | `Source: Variant A, Section 6 and FR-6 (without automated release), merged per Change #11`. `operation_id` fallback dropped (FR-8.12). |
| 12 | Enforcement-absent handling | Applied | FR-6.14 | `Source: Variant B, FR-5, merged per Change #12` |
| 13 | `continue.md` writer | Applied | FR-7.6 | `Source: Variant B, FR-7, merged per Change #13` |
| 14 | Replace "where applicable" | Applied | FR-3.3 | `Source: Base (original, modified) ... per Change #14` |
| 15 | Invariants section | Applied | 7.1 to 7.3 | `Source: Merge per Change #15 ...`. INV-001..004, 006, 013 plus (addendum) 014, 015, 016, 017, 019 in 7.1 as requirement or named open risk. |
| 16 | Assumption carry-over | Applied | 7.4 | `Source: Merge per Change #16` |
| 17 | Open decisions | Applied | 8 (OD-1 to OD-3, plus OD-4) | `Source: Merge per Change #17 ...`. Opening sentence "does not settle any decision" present. |
| 18 | Labelled ACs | Applied | 9.1 | `Source: Variant A, Section 10, merged per Change #18`. AC-1 and AC-3 reworded (INV-013, INV-004); AC-9 conditional on OD-3. |
| 19 | Extra tests | Applied | 9.2 | `Source: Variant B, Section 9, merged per Change #19` |
| 20 | Risk register | Applied | 11.1 | `Source: Variant A, Section 13, merged per Change #20`. RK-1..RK-12; probabilities marked "estimate". |
| 21 | Not verifiable statically | Applied | 11.2 | `Source: Variant B, Section 10, merged per Change #21` |
| 22 | Gap 1: Task and Dispatch id | Applied | 4.3 (inside Section 4 as an H3; plan said "new section after the roles table") | `Source: Merge per Change #22 — coordinator's notes (gap-probe.md GAP-1), not debated`. The section states that this material comes from the coordinator's notes. |
| 23 | Gap 2: one Run per coordinator | Applied | 4.4 | `Source: Merge per Change #23 ...`. Depends on issues 755 and 786, stated. |
| 24 | Gap 3: key by Dispatch id | Applied | 5.3 | `Source: Merge per Change #24 ...` |
| 25 | Gap 4: handoff in contract, handover record | Applied | 5.4 (plus FR-8.13, INV-019, INV-020) | `Source: Merge per Change #25 ...` |

Failed: 0. Skipped: 0.

## Deviations and judgment calls (report to the orchestrator)

1. OD-4 added. The plan lists three decisions (OD-1 to OD-3) but Change 22 says the "worker-start versus cmd_launch" decision "stays an owner decision" with the gap evidence and a lean. The merge records it as OD-4 so it is not hidden. No decision was settled; leans are those the plan states.
2. Changes 22 and 23 are H3 subsections 4.3 and 4.4, not new H2 sections, to keep the plan's section order and numbering.
3. Citation convention: `$SRC` stands for the absolute source root, defined once at the top, instead of repeating it on every citation.
4. Citations dropped or marked UNVERIFIED (not re-read this merge): `approval_record.py:235-298`; `orca_worktree.py:603-620` (first-tab close), `:636`, `:796/1923/1934/1950`, `:1546-1566`; `refs/claim.md:99`, `:104`, `:130`, `:134`, `:143` (the Grep output omitted long lines); `brief.py` lines; `launch.py:33-37, :49`; `tests/hooks/test_launch_level_observations.py` path. Confirmed by Read: `WORKER-CONTRACT.md:307, 311, 313-316, 319, 322, 324`; `launch.py:121-166, 135-142, 145-166`; `orca_worktree.py:1753-1770, 1771, 1779-1807, 1810, 1826-1842, 1851, 1863-1866`; `claim.md:139`. The `brief.py:74-80` and `cli.py:202-233` lines from Variant A were not carried.
5. The coordinator-notes files named in Changes 22 to 25 (`draft-notes.md`, `run-id-research.md`) were not read; their content is taken from `gap-probe.md`. The "12 of 162 worktrees span Runs" figure is marked "not re-checked".
6. Section 10 keeps Variant A's `handoff.py` and `retire` as "proposed, design step depends".
7. Base's "coordinator-handoff.json" name removed per Change 8; the location of the single file is a design question.

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: pass. One H1, eleven H2 in the plan's order (Sections 1 to 11), H3 only under H2 (checked by heading grep). Section 6 uses H3 `FR-n` groups, Section 8 uses H3 `OD-n`.
- Section ordering: pass; matches "Structure of the merged document" (rows 0 to 11).
- Document flow: pass. Placeholders: none left (grep for `[[S` found none).
- Frontmatter: all required keys present (`title`, `issue: 949`, `generated_by`, `adversarial_status: partial`, `convergence_score: 0.915`, `convergence_gate: BLOCKED_BY_INVARIANTS`, `base_variant: C`, `unresolved_conflicts` list C-001, C-005, X-001, X-004).
- Model names: grep for model names and agent-spec words found none in the output.

### Internal References
- References checked: FR-1.5, FR-3.3, FR-5.5, FR-6.7, FR-6.9, FR-6.10, FR-6.11, FR-6.14, FR-6.15, FR-7.6, FR-7.7, FR-8.2, FR-8.7, FR-8.10, FR-8.12 to FR-8.14; AC-1, AC-4, AC-6; INV-001 to INV-021; OD-1 to OD-4; RK-1 to RK-12; sections 4.3, 4.4, 5.2, 5.3, 5.4; Section 10; A-001 to A-011.
- Resolved: all. Broken: 0. One fix during the merge: `RK-4b` renamed `RK-12` to match the register.
- Clause check for Change 9: each base FR-1 to FR-8 clause maps to an FR-n.m line (e.g. base FR-6 "Existing legacy entries block automatic conversion" is FR-6.11; "Notifications containing session identifiers use mode 0600" is FR-4.6; "Cleanup targets only recorded, freshly verified" is FR-8.6). No unmatched clause found. The base's AC list is carried as AC-1 to AC-6, with changes noted.

### Contradiction Re-Scan
- New contradictions introduced: 0 found. Items checked:
  - "cleanup finishes first" (FR-8.7) against "`cleanup-blocked` is the usual outcome" (FR-8.10): the tension is recorded, not resolved, under OD-2 and FR-8.14.
  - Base "Preserve `full --submit`" (2.2) against OD-3 lean toward moving it: stated as the base's position, not a decision.
  - AC-1 weaker than seed brief SC1: stated on purpose in INV-013 and Section 8.
  - 4.3 lean for `worker-start` against FR-6.6: FR-6.6 says the verb is OD-4.
  - 5.4 `handoff/<handoff_id>.json` location against base FR-3 location: left as a design question in 5.2.
- Residual: a single-writer tension between the immutable setup part and the mutable progress part is a named risk (RK-6), not a contradiction.

## Summary
- Total changes planned: 25
- Successfully applied: 25
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
