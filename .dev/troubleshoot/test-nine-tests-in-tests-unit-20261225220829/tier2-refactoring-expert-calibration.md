# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/tier2-refactoring-expert-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-25T22:36:42Z

(Persisted by the parent from the calibrator's returned report, unchanged in values.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | The cited lines for the research runner, both research test files, the two existing workarounds, the proxy script and the model loader all match what the card says. |
| Runtime check | 1.0 | The card's claim is about runtime behaviour and is backed by a captured run (2 failed, 1 passed in 2.25 s) plus a log showing the loaded `models` module being replaced by a temporary copy. |
| Symptom coverage | 0.5 | Only 2 of the nine failures were reproduced, the card does not list the other seven or their errors, and the tenth failure is unexplained. |
| Reproducibility fit | 1.0 | The short run includes the test that plants the copy and two tests that then fail, which matches the stated cause. |
| Fix directness | 1.0 | One restore step in the fixture at line 35 of the file whose tests plant the copy; the second test file imports that fixture at line 24. |
| Domain coherence | 1.0 | One area: test isolation (loaded-module state leaking between test files). |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.92 | 5.5 / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 1.30 | does not bind |
| gated_min | 0.92 | |
| verdict_cap | none | runtime check is 1.0 |
| **calibrated** | 0.92 | final |
| spot_check_unverifiable | none | no web addresses cited |
| structural_flags | none | one rule skipped; see the judgement on rule C7 in Notes |

## Confidence

- **Self-reported (in card)**: 0.85, not used as input
- **Calibrated (this report)**: 0.92
- **Formula applied**: `min(0.92, 1.30, 1.30) = 0.92`; no dimension was adjusted, and no direction cap or structural cap applied.
- **Delta**: +0.07.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `forced_by_depth_deep`
- **Rubric rule fired**: "`--depth deep` set → ESCALATE (set `escalation_reason: forced_by_depth_deep`)."
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | - | - | score is 0.92 |
| C2 | no | - | - | the card rejects fix locations, not fixed status values |
| C3 | no | - | - | execution-locus.md:9 has the required proof line |
| C3b | no | - | - | card line `runs-in=SAME-ENV` |
| C4 | no | - | - | diagnosability-tasklist.md:18, :27-35 |
| C5 | no | - | - | the card carries no timestamp |
| C6 | no | - | - | the headline asserts no threshold |
| C7 | no | - | - | see Notes |
| C8 | skipped | - | - | input absent: behaviour_definitions_path |

## Notes

- Judgement on rule C7: the card says the automated build (CI) splits test files across processes, with no comparison-table row. Read as a side risk, not part of the cause; a strict reading would cap the score at 0.50.
- The passing-alone comparison is weak: execution-locus.md:9 points to a source line, and none of the captured runs shows the two failing test files passing by themselves.
- The fix has not been run, so Fix directness rates how targeted it is, not whether it works.
- Not verified: that no fixture in the file outlives one test, that the built-in minimum list is the only source of the wrong data, and the CI splitting claim.
- `assertion_skipped: C8 (behaviour_definitions_path)`.
