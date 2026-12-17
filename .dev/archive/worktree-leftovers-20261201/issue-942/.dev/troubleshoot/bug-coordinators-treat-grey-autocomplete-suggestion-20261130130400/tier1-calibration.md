# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-11-30T13:10:07Z
(Persisted by the parent on receipt from the confidence-calibrator agent; text condensed only in the justification column wording, all numbers and the structural table are as returned.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 0.5 | Every contract and test citation read and matches: WORKER-CONTRACT.md :124 (S3), :132 (S11), :139 (A3), :141 (veto), :173/:174 (S12), :321, :323-324 contain the quoted "empty prompt" text and none defines "empty"; test_worker_contract.py:4007, 220, 241, 245 match. The gap is real; the causal link to the incident is not evidenced (screen text never captured, D1-D6 pending). Not verified: the absence claim "No test mentions a suggestion or ghost text"; orca_worktree.py:1611-1620 was not re-read by the card author or the calibrator. |
| Runtime check | 0.0 | Card declares `doc_contract` but also says the screen behaviour is `environment_dependent`, so scored as mixed (min): doc_contract x doc_static = 1.0, environment_dependent x doc_static = 0.0. Nothing executed; D1-D6 pending. |
| Symptom coverage | 0.5 | Explains the refusal to send via the veto at :141 and the missing definition; admits it cannot show the reporter's session read the suggestion as a draft; names a rival cause (model misjudgement under sufficient rules). |
| Reproducibility fit | 0.0 | No reproducer attempted; D1-D6 pending; incident environment-dependent and never captured. |
| Fix directness | 0.5 | Bounded to contract plus test file; content depends on D5; fallback is "record the limit". C4 did not fire. |
| Domain coherence | 1.0 | Contract and test file only. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.42 | (0.5+0.0+0.5+0.0+0.5+1.0)/6 = 0.4167; no C-rule adjusted a dimension |
| gate_M1: evidence_grounding + 0.30 | 0.80 | |
| gate_M2: runtime_check + 0.30 | 0.30 | |
| gated_min | 0.30 | M2 binding |
| verdict_cap | none | M3a needs declared claim_class runtime_behavior; would not bind (0.30 < 0.84) |
| **calibrated** | 0.30 | no structural cap lowers it |
| spot_check_unverifiable | none | no remote URLs cited as card evidence |
| structural_flags | C3b fired as `locus_unknown` (Runtime already 0.0, no change); no other flag | |

## Confidence

- **Self-reported (in card)**: 0.60 (not used as input)
- **Calibrated (this report)**: 0.30
- **Formula applied**: min(0.42, 0.50 + 0.30 = 0.80, 0.00 + 0.30 = 0.30) = 0.30; no verdict cap; no structural cap lowered it
- **Delta**: -0.30

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Escalation decision rule 3: confidence < 0.85 -> ESCALATE (`low_confidence`); Reproducibility 0.0 would also trigger `not_reproducible`, first match wins. C1 did not fire.
- **Execution restriction**: none (no_escalate false, depth standard, no hard stop)

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | none | none | calibrated 0.30 < 0.50 but the headline states no enum token (prose, tier1-hypothesis.md:1); ESCALATE comes from the rubric rule |
| C2 | no | none | none | no enum excluded; rejected alternatives are fix options (tier1-hypothesis.md:76-80); producers.md P1-P6 all surviving |
| C3 | no | none | none | no control arm cited; D1 pending, not cited as a proven control |
| C3b | yes | locus_unknown | Runtime check <= 0.5 (already 0.0, no change) | tier1-hypothesis.md:11 (runs-in=unknown); execution-locus.md:5 (SAME-ENV unknown) |
| C4 | no | none | none | every measurement row has a prediction and outcome mapping; unknowns in D1 and D5 justified; enabling task links D1-D6 (diagnosability-tasklist.md) |
| C5 | no | none | none | card Timestamp 13:09:48Z not later than card_mtime 13:10:03Z + 5 min, not T00:00:00Z (the parent replaced the worker's later timestamp) |
| C6 | no | none | none | no numeric environment threshold asserted; bracket.md absent (no trigger) |
| C7 | no | none | none | environment claims tied to behaviour-definition rows 1 and 2 |
| C8 | no | none | none | rows 1 and 2 exist with non-empty Status (behaviour-definitions.md:5-6) |

## Notes

- Claim-class discrepancy: declared `doc_contract`, but the central claim (a coordinator cannot tell a suggestion from a draft) is a runtime claim with nothing observed behind it; scored as mixed (min) = 0.0. The orchestrator should consider declaring `mixed`.
- Unverified: orca_worktree.py:1611-1620 (taken from tier1-observation.md); the absence claim about tests; the `orca help terminal read` text.
- Behaviour definitions: row 1 describes the desktop, VS Code and interactive-mode UI (limit stated in behaviour-definitions.md).
- assertion_skipped: none. All C-rules evaluated.
