# Refactoring Plan: Merge into Base (Variant A = variant-1-original)

## Overview
- Base: Variant A (variant-1-original, reviewer 1, analyzer, haiku class)
- Incorporating strengths from: Variant B (variant-2-original, reviewer 2, qa, opus class) and the Round 2.5 invariant probe (`invariant-probe.md`)
- Planned changes: 10
- Risk level: Low overall (the merge is a consolidation of finding records; no finding is invented, every citation is copied from a card or from the probe)
- Output: `merged-output.md` (one merged review register, YAML) in the folder above this one, plus `merge-log.md` here.
- Inputs the executor reads: this plan; `variant-1-original.md` (base); `variant-2-original.md`; `invariant-probe.md`; `rounds/consensus-after-round2.md` (register M-01..M-17 and repairs R-A..R-G); `rounds/scoring-matrix.md` (final grades per diff point); `diff-analysis.md`.

## Planned Changes

### Change 1: Final grades per the debate (from the scoring matrix, base kept)
- **Source**: Variant A findings R1-1..R1-11 and Variant B findings R2-1..R2-12.
- **Target**: Base register; one merged finding per consensus id M-01..M-14 with the grade in `rounds/consensus-after-round2.md`: Blocking(Decision) for M-01, M-02, M-10; Blocking(Missing) for M-03, M-04, M-05, M-06, M-07, M-08, M-09, M-11; Medium for M-12 (the carriage-return wording, downgraded from both cards' Blocking(Decision)), M-13, M-14.
- **Rationale**: C-001..C-010, X-001..X-004 outcomes in `rounds/scoring-matrix.md`.
- **Integration point**: each merged finding lists `sources` (the card finding ids), the verbatim citations of those findings, `affected_action` and one `fix`.
- **Risk**: Low (copying records).

### Change 2: Task order fix text (M-01)
- **Source**: Variant A R1-3 (move producer tasks before the guard).
- **Target**: M-01 `fix`: move old Tasks 9-10 after old Task 13 and renumber; the guard task depends on the last producer task. Do not carry Variant B's alternative "make Task 9 depend on Task 13" (rejected: the plan gate allows only a lower K; X-004).
- **Risk**: Low.

### Change 3: Backup handoff fix (M-05)
- **Source**: Variant A R1-4 (four backup states) plus Variant B R2-5 (the `unavailable` reader rule).
- **Target**: M-05 `fix` holds both, plus constraint RC-1 (a `- Start state:` bullet when worker or coordinator text changes).
- **Risk**: Low.

### Change 4: Task 1 scope (M-04)
- **Source**: Variant A R1-2 and Variant B R2-1.
- **Target**: M-04 `fix`: the script derives and prints every limit (summary caps, E2 margin, E3, E5, generic), Task 2 copies them into its table, each output has an insufficient-samples stop; E3 and E5 name their sample source.
- **Risk**: Low.

### Change 5: Incorporate Variant B's unique findings
- **Source**: Variant B R2-11 (Task 9 skip and cap rules), R2-12 (policy lookup tests), R2-9 (history range), and the coverage_audit leads.
- **Target**: M-11 (Blocking(Missing)), M-14 (Medium, with INV-003 base-directory note), M-13 (Medium, conditional, with INV-009 note), M-17 (Note).
- **Rationale**: both advocates agreed (rounds/r2-advocate-A.md "Response to criticisms" 3, 4, 5; rounds/r2-advocate-B.md Final positions).
- **Risk**: Low.

### Change 6: Incorporate the invariant probe's accepted items
- **Source**: `invariant-probe.md` INV-002, INV-014, INV-015, INV-013 and the disposition table.
- **Target**: new findings M-18 (INV-014, Blocking(Missing): the frozen top-level roster test), M-19 (INV-015, Blocking(Decision): Task 1 on this repository's real data), M-20 (INV-002, Blocking(Decision): the run's own raw evidence at the end commit), M-21 (INV-013, Medium: worktrees command wording pins); repair constraints RC-1 (INV-004), RC-2 (INV-005), RC-3 (INV-007) listed in a `repair_constraints` section.
- **Rationale**: the four HIGH rows were checked again by the orchestrator (see the disposition in `invariant-probe.md`).
- **Risk**: Medium: these rest on one fault-finder and the orchestrator's re-check; each carries its evidence.

### Change 7: Slice-gate fix text (M-07)
- **Source**: Variant A R1-8 (per-slice map) with Variant B's correction and INV-011.
- **Target**: M-07 `fix`: map tasks to slices; the three checks at each slice end; slice commits only when the operator allows per-slice commits, otherwise one commit after all slices; do not impose one commit per task.
- **Risk**: Low.

### Change 8: Tier 1 finding dispositions
- **Source**: both cards' `t1_findings_verdicts`.
- **Target**: a `t1_dispositions` list: F1 Blocking(Decision) (M-02), F2 Blocking(Missing) (M-03), F3 Blocking(Decision) (M-01), F4 Note (M-15), F5 Blocking(Missing) (M-06), F6 Medium (M-12), F7 Blocking(Missing) (M-09), F8 Note (M-16), F9 Blocking(Missing) (M-07), F10 verified clean (only the claims checked by both cards), F11 Medium (M-13), F12 Medium (M-14).
- **Risk**: Low.

### Change 9: Provenance and identity record
- **Source**: both cards' header lines.
- **Target**: a `provenance` section: reviewer 1 pinned claude-gw-tier2, self-report "OpenAI ChatGPT" (identity_mismatch_suspected), reviewer 2 pinned claude-gw-tier1a with a matching self-report; calibration scores C 0.77 and 0.85.
- **Risk**: Low.

### Change 10: Merge notes
- **Target**: a `merge_notes` section that lists the two open advocate disagreements (C-008, C-011 carriage-return rule; settled Medium by the judge; Variant B's view that the byte rule is absent from every task is kept as a one-line dissent) and the three limits both advocates stated (source review only; nothing was run; future limits unknown).
- **Risk**: Low.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-002, X-004 | Variant B: "or make Task 9 depend on Task 13" | Breaks the plan gate rule that `Depends on: Task K` names only a lower K (quality-gates.md:42); Variant B conceded. |
| C-007 | Variant B: add the two checks to the per-task rule at plan line 19 | The requirement is per slice and per commit (requirements line 306); Variant B conceded Variant A's map is more faithful. |
| C-009 | Variant B grade Medium for the retry-diff test | Requirements line 298 names it as part of AC-09; Variant B conceded Blocking(Missing). |
| C-010, X-003 | Variant B grade Medium for `--limits` | Missing-deliverable rule (source.md line 65); Variant B conceded. |
| C-008 | Variant A and B grade Blocking(Decision) for the carriage-return wording | Judge ruling Medium: Task 5 already requires "CR and final-line-feed handling"; the cited rule sits in the requirements. |
| S-004 | Variant A's identity record | Kept as provenance only; no finding rests on it. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A grade is copied wrongly | Compare with `rounds/scoring-matrix.md` |
| 6 | Medium | A probe row is wrong or over-graded | Drop that M-id; the evidence is in `invariant-probe.md` |
| 2-5, 7-10 | Low | Text slip | Re-run the merge |

## Review Status
- [x] Auto-approved (default)
- Approved by: auto
- Approval timestamp: 2026-12-22T20:45:00Z
