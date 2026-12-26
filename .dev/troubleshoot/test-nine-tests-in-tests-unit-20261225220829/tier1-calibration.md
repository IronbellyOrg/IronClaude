# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/troubleshoot/test-nine-tests-in-tests-unit-20261225220829/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-25T22:32:34Z

(Persisted by the parent from the calibrator's returned report, unchanged in values.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | The cited lines match: the loader registers each module and never removes it (`run.py:82-89`, `:581`), the test setup copies `models.py` without its data file (test file 640-650), and the proxy reuses the loaded `models` (proxy 212, 227; `models.py:63`, 233-244). Both captured logs match the card's account. |
| Runtime check | 1.0 | The card declares a runtime claim backed by a captured reproduction. `repro-min-before.log` shows "2 failed, 1 passed in 2.25s", and `probe-run-67s.log` shows the loaded `models` moving to a temporary copy. |
| Symptom coverage | 0.5 | Only 2 of the 9 failing tests were reproduced after the planting test (card "Grounding gaps"). The card gives no error text. No run shows the proxy actually receiving the built-in minimum list. The card also leaves out a condition (see Notes). |
| Reproducibility fit | 1.0 | A short, order-dependent reproduction exists and matches the cited cause. |
| Fix directness | 1.0 | One existing always-on test setup step (test file 35-38) restores the loaded `models` after each test. It is small and sits where the leak happens. The fix has not been run. |
| Domain coherence | 1.0 | One area: test isolation around Python's module caching. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.92 | 5.5 / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 1.30 | does not bind |
| gated_min | 0.92 | lowest of the three above |
| verdict_cap | none | the runtime check scored 1.0, so no cap applies |
| **calibrated** | 0.92 | final |
| spot_check_unverifiable | none | the card cites no web addresses |
| structural_flags | none | one rule skipped (C8, the behaviour-definition check) |

## Confidence

- **Self-reported (in card)**: 0.90, read but not used in the score
- **Calibrated (this report)**: 0.92
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` = min(0.92, 1.30, 1.30) = 0.92. No rule adjusted a score, and no cap applied.
- **Delta**: +0.02.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `forced_by_depth_deep`
- **Rubric rule fired**: "`--depth deep` set → ESCALATE (set `escalation_reason: forced_by_depth_deep`)."
- **Execution restriction**: none. Neither `--no-escalate` nor `--depth quick` is set.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | - | - | tier1-hypothesis.md:1; score is 0.92 |
| C2 | no | - | - | tier1-hypothesis.md:27; no named outcome is ruled out |
| C3 | no | - | - | execution-locus.md:9 (see Notes) |
| C3b | no | - | - | execution-locus.md:4-5 |
| C4 | no | - | - | diagnosability-tasklist.md:18, 27-35 |
| C5 | no | - | - | tier1-hypothesis.md:11; the card has no timestamp |
| C6 | no | - | - | tier1-hypothesis.md:1; the headline has no limit |
| C7 | no | - | - | tier1-hypothesis.md:74 (judgment call, see Notes) |
| C8 | skipped | - | - | input absent: behaviour_definitions_path |

## Notes

- Missing condition in the claim. `load()` in src/superclaude/skills/ccsession-tag/models.py:233-244 tries the downloaded copy of the model list first. The temporary `models` returns the built-in minimum only if that downloaded copy is also missing or invalid in the test process. The observation file states the condition correctly. Neither log records whether a downloaded copy was readable.
- The last link is inferred. The logs show the module swap and the two test failures. They do not show what `load()` returned or why the assertions failed, because `repro-min-before.log` holds only the summary lines.
- "Pass alone" is not captured. None of the captured runs in `tier1-observation.md` shows the two session test files passing on their own.
- The environment rule (C7) is a judgment call. A strictly literal reading would cap the score at 0.50. The recommendation would still be to escalate.
- Small inaccuracy. The card says the test setup copies only two files into the temporary root. Line 644 of the test file also copies the whole `sc-issue-protocol` skill folder. No model data file is copied, so the argument holds.
- Not verified: the card's statement that no other test file plants `models`.
- `assertion_skipped: C8 (behaviour_definitions_path)`
