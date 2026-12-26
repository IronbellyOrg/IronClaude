# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-25T22:36:42Z

(Persisted by the parent from the calibrator's returned report, unchanged in values.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | The main code lines in E1 to E4 match the files: the overwrite at `run.py:87` and `:581`, the fixture that copies only `models.py`, the proxy's `import models`, and the built-in fallback at `models.py:243`. |
| Runtime check | 1.0 | A claim about run-time behaviour with a captured reproduction (E5): `2 failed, 1 passed in 2.25s`. The probe log shows the temporary copy appearing. |
| Symptom coverage | 0.5 | All nine have a traced path, but only two were reproduced, and no error message or stack trace for any of them is shown. |
| Reproducibility fit | 1.0 | The three-test command matches the cause: a test that plants the copy, then two of the nine failing. |
| Fix directness | 1.0 | One existing per-test setup step changes, in the file that plants the copy. The fix has not been run. |
| Domain coherence | 1.0 | One area: tests leaking Python's loaded-module table into each other. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.92 | 5.5 / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 1.30 | not binding |
| gated_min | 0.92 | lowest of the three |
| verdict_cap | none | the runtime check scored 1.0 |
| **calibrated** | 0.92 | final |
| spot_check_unverifiable | none | no web links cited |
| structural_flags | none | one rule (C8) skipped, see below |

## Confidence

- **Self-reported (in card)**: 0.90, read but not used as input
- **Calibrated (this report)**: 0.92
- **Formula applied**: `min(0.92, 1.0 + 0.30, 1.0 + 0.30) = 0.92`. No rule adjusted a score and no cap applied.
- **Delta**: +0.02.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `forced_by_depth_deep`
- **Rubric rule fired**: "`--depth deep` set → ESCALATE (set `escalation_reason: forced_by_depth_deep`)."
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | - | - | calibrated 0.92 is not below 0.50 |
| C2 | no | - | - | the card excludes no named exit outcome |
| C3 | no | - | - | execution-locus.md:9 carries the control proof |
| C3b | no | - | - | card line `runs-in=SAME-ENV` |
| C4 | no | - | - | diagnosability-tasklist.md:18, :27-35 |
| C5 | no | - | - | the card has no timestamp line |
| C6 | no | - | - | the headline states no numeric threshold |
| C7 | no | - | - | the headline cause is not an environment property |
| C8 | skipped | - | - | input absent: behaviour_definitions_path |

## Notes

- No failure output: `repro-min-before.log` keeps only the failing test names. That the proxy got the built-in minimum list is read from the code and was not observed.
- One overstatement: "lines 2-10" of the probe log show swaps to the repository file only for lines 2-9. The swap recorded on line 10 is to the temporary copy.
- Partial coverage: seven of the nine are matched by reading code only. The tenth failing test is outside the nine and its cause is unproven, as the card says.
- Skipped rule: `assertion_skipped: C8 (behaviour_definitions_path)`.
- Not checked: the card's repository-wide "none found" claims are unverified by the calibrator.
