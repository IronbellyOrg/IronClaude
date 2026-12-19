# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-11-30T13:13:52Z
(Persisted by the parent on receipt from the confidence-calibrator agent; justification wording condensed, all numbers and the structural table as returned.)

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 0.5 | Contract citations check out: WORKER-CONTRACT.md :124, :132, :139, :141, :173-174, :321, :323-324 match the quotes; test :4007 matches; test :241 contains "an empty prompt" (loose match). The card's bare `orca_worktree.py:1611-1620` could not be verified by path: the calibrator tried src/superclaude/cli/orca_worktree.py, which does not exist (the real file is src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py, parent-verified). What `tail` and `draft` hold for a suggestion was never captured. |
| Runtime check | 0.0 | claim_class `mixed` (doc_contract + environment_dependent), evidence source_static + doc_static: environment_dependent with static evidence = 0.0, the mixed row takes the minimum. No reproducer; D1-D6 pending. |
| Symptom coverage | 0.5 | Explains why a coordinator holds back; cannot show what the incident coordinator read (transcript never captured, execution-locus.md:3). |
| Reproducibility fit | 0.0 | No reproducer; SAME-ENV unknown (execution-locus.md:5). |
| Fix directness | 0.5 | Bounded to WORKER-CONTRACT.md and its test file; wording depends on pending D5. |
| Domain coherence | 1.0 | Contract text and its pin tests. |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.42 | (0.5+0.0+0.5+0.0+0.5+1.0)/6 = 0.4167 |
| gate_M1: evidence_grounding + 0.30 | 0.80 | |
| gate_M2: runtime_check + 0.30 | 0.30 | binding gate |
| gated_min | 0.30 | |
| verdict_cap | none | claim_class is `mixed`, not `runtime_behavior`; would not bind (0.30 < 0.84) |
| **calibrated** | 0.30 | final |
| spot_check_unverifiable | orca_worktree.py citation unverifiable by bare name | |
| structural_flags | locus_unknown (C3b, no-op: Runtime already 0.0) | |

## Confidence

- **Self-reported (in card)**: 0.50 (not used)
- **Calibrated (this report)**: 0.30
- **Formula applied**: min(0.42, 0.80, 0.30) = 0.30; no verdict cap; no structural cap lowers it
- **Delta**: -0.20

## Escalation recommendation

- **Verdict**: ESCALATE
- **Reason**: `low_confidence`
- **Rubric rule fired**: Rule 3 (confidence < 0.85). `source_only_dynamic_claim` and `not_reproducible` also hold; low_confidence is listed first. C1 did not fire.
- **Execution restriction**: none (no_escalate false, depth standard). Tier 2 card: further escalation is the orchestrator's call.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | no definite enum token in the headline |
| C2 | no | none | none | no enum excluded |
| C3 | no | none | none | no control arm cited |
| C3b | yes | locus_unknown | Runtime check <= 0.5 (already 0.0, no change) | card line 11 `runs-in=unknown`; execution-locus.md:5 |
| C4 | no | none | none | D1-D6 carry predictions and outcome mappings (diagnosability-tasklist.md:21-26); D1 and D5 unknowns justified; Task 1 links D1-D6 |
| C5 | no | none | none | card Timestamp 13:12:27Z, card_mtime 13:12:43Z, not T00:00:00Z |
| C6 | no | none | none | no numeric threshold; Bracket not triggered |
| C7 | no | none | none | environment properties tied to rows 1 and 2 and D2/D4/D5 (borderline for the default-vs---screen claim; a cap of 0.5 would not change 0.30) |
| C8 | no | none | none | rows 1 and 2 exist with non-empty Status (behaviour-definitions.md:5-6) |

## Notes

- input_absent: none; producers.md read (P1-P6 lines match the contract at :124, :132, :139, :141, :174, :323).
- The Wave 5 validator must resolve the bare `orca_worktree.py` citation to src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py.
- The score is driven by two missing things: no captured screen read for a suggestion, and no incident transcript showing which read the coordinator used. Running D1-D6 would lift the Runtime check.
