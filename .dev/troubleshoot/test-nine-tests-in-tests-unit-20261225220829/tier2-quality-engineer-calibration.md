# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/tier2-quality-engineer-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-25T22:36:42Z

(Persisted by the parent from the calibrator's returned report, unchanged in values.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | The cited source lines matched when read, including the loader that leaves `models` in Python's module table and the fallback return at `models.py` line 243. |
| Runtime check | 1.0 | Runtime claim with an executed reproduction: the saved log shows `2 failed, 1 passed in 2.25s`. |
| Symptom coverage | 0.5 | Only 2 of the 9 tests are reproduced, the other 7 are not named, and no failure message is shown or explained. |
| Reproducibility fit | 1.0 | The short run fails after the test that leaves the temporary copy, and the probe log shows that copy appearing. |
| Fix directness | 1.0 | A small change to one always-on test setup step plus one test, in the file that causes the leak. |
| Domain coherence | 1.0 | One area: tests sharing process-wide import state. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.92 | 5.5 / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 1.30 | does not bind |
| gated_min | 0.92 | the mean is lowest |
| verdict_cap | none | runtime check is 1.0 |
| **calibrated** | 0.92 | final |
| spot_check_unverifiable | none | no remote links cited |
| structural_flags | none | one rule skipped (C8); no caps or adjustments |

## Confidence

- **Self-reported (in card)**: 0.90, not used as an input.
- **Calibrated (this report)**: 0.92
- **Formula applied**: `min(0.92, 1.30, 1.30) = 0.92`. No dimension was adjusted and no cap applied.
- **Delta**: +0.02.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `forced_by_depth_deep`
- **Rubric rule fired**: "`--depth deep` set → ESCALATE (set `escalation_reason: forced_by_depth_deep`)."
- **Execution restriction**: none.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | none | none | tier2-quality-engineer-hypothesis.md:1 |
| C2 | no | none | none | tier2-quality-engineer-hypothesis.md:14-16 |
| C3 | no | none | none | execution-locus.md:9 |
| C3b | no | none | none | execution-locus.md:5 |
| C4 | no | none | none | diagnosability-tasklist.md:18 |
| C5 | no | none | none | the card carries no timestamp |
| C6 | no | none | none | tier2-quality-engineer-hypothesis.md:1 (no threshold) |
| C7 | no | none | none | tier2-quality-engineer-hypothesis.md:62 |
| C8 | skipped | none | none | input absent: behaviour_definitions_path |

## Notes

- Citations verified. The probe log prints "old value -> new value", so it agrees with the card on which test leaves the temporary copy.
- Not observed: the saved reproduction log holds only its last lines, with no failure messages. The step "the tests fail because the built-in minimum list is used" is read from the source. The fix has not been run.
- Comparison run: none of the captured runs shows the two session test files passing on their own. Rule C3 did not fire because the execution-location file declares proof, but it points to a line of test code, not to a passing run.
- Judgment call on C7: "one-process run" treated as a setting of the test command, not a property of the environment. Counting it would cap the score at 0.50.
- `assertion_skipped: C8 (behaviour_definitions_path)`
