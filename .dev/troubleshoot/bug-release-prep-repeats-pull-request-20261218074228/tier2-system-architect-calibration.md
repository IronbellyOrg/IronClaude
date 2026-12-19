# Calibration Report

Worker: confidence-calibrator. Persisted by the parent on receipt, 2026-12-18T08:02:50Z. Justifications are shortened from the returned report; every score, the trace, the recommendation and the nine-row table are as returned.

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command/.dev/troubleshoot/bug-release-prep-repeats-pull-request-20261218074228/tier2-system-architect-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-18T08:00:57Z

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Cited lines match: `SKILL.md:45` and `:66` (DOCS_SYNC read-back), `:75` Wave 3, `:80` Return contract; `scripts/release_prep.py:352` and `:437-444`; `tests/release_prep/test_script_rules.py:24-28` and `:105` (rejects `extra=1`); pr-submit `SKILL.md:283-284` (`merge_guard`, `merge_guard_live`); `merge-guard.md:135-140`; `run.jsonl:726-727` holds the filled command. Not verified: the E4 grep counts (9 hits) and E5 (no filled command before 726). The causal link from gap to model behaviour is inferred. |
| Runtime check | 0.5 | Card is `mixed`: `static_defect` with log or source evidence gives 1.0, `runtime_behavior` with `log_evidence` gives 0.5; the minimum is 0.5. No reproducer was run; the live re-run is pending. |
| Symptom coverage | 0.5 | Explains the relayed command. Does not explain why the existing ban at `:75` and the "nothing is printed" clause at `:66` were ignored, and does not address the four-sentence overrun (confirmed at `run.jsonl:726`). The card admits both gaps. |
| Reproducibility fit | 0.5 | One captured nested run, no reproducer; model output, not a deterministic exception. |
| Fix directness | 0.5 | Small and local (two additions to one file); no pinned line reworded; avoids `gh pr`, `integration`, `master`, `E-` codes and dashes (`test_release_prep_protocol.py:138-166`, `test_release_prep_recovery.py:127-128`). Effect on model behaviour unverified. |
| Domain coherence | 1.0 | One file and one skill boundary; the tests verify the fix, they are not a second domain of the cause. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.67 | (1.0+0.5+0.5+0.5+0.5+1.0)/6 = 0.667 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.80 | does not bind |
| gated_min | 0.67 | the mean is lowest |
| verdict_cap | 0.84 (not binding) | claim_class is `mixed`; the AFFIRM cap was applied anyway because the runtime half is behavioural; 0.67 is already below it |
| **calibrated** | 0.67 | final |
| spot_check_unverifiable | none | no remote URLs |
| structural_flags | none | no C-rule fired |

## Confidence

- **Self-reported (in card)**: 0.55 (read, not used as input).
- **Calibrated (this report)**: 0.67
- **Formula applied**: `min(0.67, 1.30, 0.80) = 0.67`. The 0.84 AFFIRM cap does not bind. No structural cap fired, so the final value is 0.67.
- **Delta**: +0.12. The card marked itself down by hand (cap 0.65, self-score 0.55); its own per-dimension numbers average 0.67, the same as this report.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: "`confidence < 0.85` → ESCALATE (`escalation_reason: low_confidence`)". No hard stop or forced-depth rule applies before it. `runtime_check` is 0.5, not below 0.5, so `source_only_dynamic_claim` does not fire.
- **Execution restriction**: none (`no_escalate` false, depth standard); the card is Tier 2, so any step past it is the orchestrator's decision.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | none | none | Headline is free text with no enum token; calibrated 0.67 is above 0.50. |
| C2 | no | none | none | The card excludes no enum; its rejected alternatives are approaches. |
| C3 | no | none | none | `execution-locus.md:12`: one failing arm only, no control arm cited. |
| C3b | no | none | none | The card declares `runs-in=nested-model-session:isolated-HOME:scratch-repo`, so it is not unknown. |
| C4 | no | none | none | Falsification standard gives both outcomes; `diagnosability-tasklist.md:19-26` has operational verification and rollback; no measurement rows exist by design (`:14`). Moot anyway: Fix directness is already 0.5. |
| C5 | no | none | none | Card Timestamp 2026-12-18T08:00:30Z equals `card_mtime` and is not T00:00:00Z. |
| C6 | no | none | none | The headline asserts no numeric threshold or bracket. |
| C7 | no | none | none | The card asserts no environment property as a cause; the runs-in label is the locus label only. |
| C8 | no | none | none | `behaviour-definitions.md:5` has row 1 with Status `fetched:local-source`; the card cites "behaviour-definition: row 1" in E6. |

## Notes (from the report)

- Every `file:line` checked matched the card; `scripts/release_prep.py` sits at the repo top level.
- Not verified: the E4 grep counts and the "template-only" claim for stream lines 52, 304, 306, 308, 514, 533 (the calibrator could only Read `run.jsonl:726-727`); E5.
- The card's falsification run assumes pr-submit ends with `merge_guard: held`. The stream at 726 says only "kept the pull request as a draft (status `terminal_augment_no_response`)"; the `merge_guard` value was not observed in the stream.
- Line 726 overruns the three-sentence limit of `SKILL.md:80` (four sentences before the script line).
- The proposed sub-bullet sits between `:75` and the `Exit:` bullet; `test_release_prep_ends_at_open_pr.py:52-57` reads `lines[start:start+2]` and the Wave 3 sentence stays in `:75`, so the insertion does not break it.
- No input skipped; no `input_absent` entries.

## Parent receipt check (2026-12-18T08:02:50Z)

Markers present, six dimensions justified, trace recomputes (mean 0.667 matches), final confidence 0.67 finite, recommendation and nine-row table present. Valid; no retry needed.
