# Calibration Report

(Returned by the confidence-calibrator agent; persisted by the orchestrator on receipt. Prose lightly condensed, scores and trace verbatim.)

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-517/.dev/issues/517/worker-debug/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-11-24T23:56:00Z

## Per-dimension scores

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Evidence grounding | 1.0 | Every proxy citation read and matches: SWITCH_RULES 396-414 has no effort-400 entry; _TEXT_ONLY 422 image-only; 945-947 log kind=request; 956-962 continue only on _TEXT_ONLY then return upstream body; 915 cool_down under `if reason:`; 933 server-status tuple; 975-987 text_only terminal branch. |
| Runtime check | 1.0 | (runtime_behavior, runtime_repro) cross-tab. Reproducer repro/test_repro_517.py asserts 400, models_called()==["muse-spark-1.3"], kind=request count=0; repro/run1.txt: 1 passed, 1 failed (assert 400 == 200). |
| Symptom coverage | 0.5 | Proxy symptom covered; the live gateway text is supplied historical evidence only, and the repro ran on tier2/muse-spark, not the reported tier3/glm-5.3. |
| Reproducibility fit | 1.0 | Deterministic scripted reproduction. |
| Fix directness | 1.0 | Small local change in `_forward_tier` beside the _TEXT_ONLY branch; mixed image+effort note wording left open (minor). |
| Domain coherence | 1.0 | Single domain: proxy routing. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.92 | (1.0+1.0+0.5+1.0+1.0+1.0)/6 = 0.9167 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 1.30 | not binding |
| gated_min | 0.92 | mean is the minimum |
| verdict_cap | none | M3a only when runtime_check < 1.0 |
| **calibrated** | 0.92 | no structural cap fired |
| spot_check_unverifiable | none | no remote URLs cited |
| structural_flags | none | C6 and C8 skipped for missing inputs |

## Confidence

- **Self-reported (in card)**: 0.90
- **Calibrated (this report)**: 0.92
- **Formula applied**: min(0.9167, 1.0+0.30, 1.0+0.30) = 0.92
- **Delta**: +0.02

## Escalation recommendation

- **Verdict**: `STOP`
- **Reason**: `none`
- **Rubric rule fired**: Rule 4, confidence >= 0.85 AND single-domain AND reproducible -> STOP at Tier 1.
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | - | - | no enum token in headline; 0.92 >= 0.50 |
| C2 | no | - | - | no enum excluded |
| C3 | no | - | - | no control arm cited; locus file read |
| C3b | no | - | - | card has runs-in=local ccsession proxy process |
| C4 | no | - | - | no measurement row or enabling task |
| C5 | no | - | - | card timestamp 23:55:00Z within mtime + 5 min, not T00:00:00Z |
| C6 | skipped | - | - | input absent: tasklist_path |
| C7 | no | - | - | no environment property needing a 2x2 row |
| C8 | skipped | - | - | input absent: behaviour_definitions_path |

## Notes

- Not spot-checked: the issue comment on the 1-hour cooldown, and the existing test names listed under "must still pass unchanged" (consistent with cool_down at proxy:915 which was verified).
- Main residual risk (not scored as a defect): the effort-rejection marker was never matched against live gateway wording; check with a fresh capture before merging.
