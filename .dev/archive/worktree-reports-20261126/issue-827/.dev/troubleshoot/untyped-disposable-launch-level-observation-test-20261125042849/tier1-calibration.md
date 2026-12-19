# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-827/.dev/troubleshoot/untyped-disposable-launch-level-observation-test-20261125042849/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-11-25T04:34:41Z
(persisted by the orchestrator on receipt from the confidence-calibrator agent)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every cited location read and matching: launch.py:48 `GOVERNED_LEVELS_ALLOWED = False`; design doc line 369 "8. **OB-H2**, then **OB-H3**. Gate: no real governed launch until both pass."; line 627 "**Pending, none run:** OB-H1 items 1 to 9, OB-H2, OB-H3 ..."; lines 318 and 319 match E4; issue-summary.md:11 matches E5. |
| Runtime check | 0.5 | Cross-tab (`doc_contract`, `source_static`) = 0.5. Nothing executed. C3b also caps at 0.5, already 0.5. |
| Symptom coverage | 1.0 | The issue reports no symptom; "no defect, test input" covers what the issue says (issue-summary.md:11; execution-locus.md:3). |
| Reproducibility fit | 0.5 | Nothing reproducible by design; OB-H3 W outcome not observed. |
| Fix directness | 1.0 | "No code change" matches the completion criterion (issue-summary.md:7,11). C4 does not apply. |
| Domain coherence | 1.0 | One domain: design-doc contract plus the one-constant gate in launch.py. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.83 | (1.0+0.5+1.0+0.5+1.0+1.0)/6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.80 | binds |
| gated_min | 0.80 | min(0.83, 1.30, 0.80) |
| verdict_cap | none | claim_class is doc_contract, M3a does not apply |
| **calibrated** | 0.80 | final |
| spot_check_unverifiable | none | no remote URLs cited |
| structural_flags | `locus_unknown` | C3b fired; no numeric change |

## Confidence

- **Self-reported (in card)**: 0.75
- **Calibrated (this report)**: 0.80
- **Formula applied**: min(0.83, 1.30, 0.80) = 0.80
- **Delta**: +0.05

## Escalation recommendation

- **Verdict**: `STOP`
- **Reason**: `none` (depth hard stop applies before signal rules; without it 0.80 < 0.85 would give `low_confidence`)
- **Rubric rule fired**: "`--depth quick` set → STOP at Tier 1."
- **Execution restriction**: `--depth quick` hard stop. C1 did not fire.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | — | — | no definite enum headline token; calibrated 0.80 ≥ 0.50 |
| C2 | no | — | — | card excludes no enum |
| C3 | no | — | — | card cites no control arm; locus_path read (execution-locus.md:3-6) |
| C3b | yes | `locus_unknown` | Runtime check ≤ 0.5, no numeric change | tier1-hypothesis.md `runs-in=unknown`; execution-locus.md `SAME-ENV: unknown` |
| C4 | no | — | — | no measurement row or enabling task; falsification standard present |
| C5 | no | — | — | timestamp 2026-11-25T04:34:26Z not later than card_mtime + 5 min, not T00:00:00Z |
| C6 | skipped | — | — | input absent: tasklist_path |
| C7 | no | — | — | no environment-property claim |
| C8 | skipped | — | — | input absent: behaviour_definitions_path |

## Notes

- Every citation verified by Read; no mismatches.
- The card's claim that the issue is closed as not planned rests on the issue summary, not on observed session outcomes; disclosed in Grounding gaps.
- Under `--depth quick` the hard stop applies; escalation (`low_confidence`, 0.80 < 0.85) was suppressed by depth.
