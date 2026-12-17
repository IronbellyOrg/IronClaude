# Calibration Report

Persisted by the orchestrator from the confidence-calibrator agent's returned result (the agent had no Write tool). Notes are condensed; scores, trace and verdict are as returned.

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1147/.dev/troubleshoot/bug-worker-sessions-pushed-plan-packages-20261203140000/tier1-hypothesis.md
**Card tier**: 1
**Timestamp**: 2026-12-03T14:36:31Z

## Per-dimension scores

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Evidence grounding | 1.0 | Cited lines re-read and match (launch-prompt.md:45-52, rendered 881 prompt, launch-level-pre-push.sh:17, remediate.py:73-74 and :81-82, remediation.md:84, 881 contract FAIL with 10 blockers). Two items could not be checked (see Notes). |
| Runtime check | 0.0 | Claim class `mixed` with evidence class `source_static`: min of the two cross-tab rows is 0.0. No runnable command or captured output, so the 0.5 override does not apply. Card self-scored 0.5. |
| Symptom coverage | 0.5 | Card's account of 1129, 1132 and 1137 is inconsistent between its Claim and its self-assessment; it does not explain why a worker told to "stop, report ... to the user" (remediation.md:84) went on to push. |
| Reproducibility fit | 0.5 | Deterministic and recorded in contracts and PR bodies, but no replay attempted. |
| Fix directness | 0.5 | Right area, but broad: new gate, routing change, chain cap, three skills, four test files. |
| Domain coherence | 0.5 | Two sub-causes (no publish gate; route override) across three skills. Card self-scored 1.0. |

## Stage-2 trace

| Step | Value |
|---|---|
| arithmetic_mean(all_six) | 0.50 |
| gate_M1: evidence_grounding + 0.30 | 1.30 (not binding) |
| gate_M2: runtime_check + 0.30 | 0.30 (binding) |
| gated_min | 0.30 |
| verdict_cap | none (M3a applies to `runtime_behavior` only) |
| calibrated | 0.30 |
| structural_flags | locus_unknown |

## Confidence

- Self-reported: 0.85
- Calibrated (this report): 0.30
- Delta: -0.55

## Escalation recommendation

- Verdict: ESCALATE
- Reason: low_confidence (rubric rule 3: confidence < 0.85)
- Execution restriction: none

## Structural assertions

| id | fired | flag | evidence |
|---|---|---|---|
| C1 | no | — | headline names an absent guard, not an enum value |
| C2 | no | — | no enum exclusion |
| C3 | no | — | no control arm cited |
| C3b | yes | locus_unknown | `runs-in=unknown`; execution-locus.md RUN-SITE unknown; Runtime check already 0.0 |
| C4 | no | — | no measurement row on card text |
| C5 | no | — | timestamp 14:36:15Z within bounds |
| C6 | skipped | — | tasklist_path absent |
| C7 | no | — | no environment property |
| C8 | skipped | — | behaviour_definitions_path absent |

## Notes

- Not verified by the calibrator (no Grep or Bash): the "0 matches" search of sc-pr-submit-protocol, and the bodies and commit titles of PRs 1129, 1132, 1137. The issue-706 contracts were outside its source roots.
- The calibrator notes that "PR 1129 pushed this contract" is unverified: the 881 contract it read sits in `archive/` with `superseded_by` set.
- The card's "worker carries on after escalate" is an inference; remediation.md:84 and :91 say escalate stops and reports to the user.
- The current template submit block has more steps than the rendered 881 prompt; the card cites both without saying so. The rendered prompt is the better evidence for what the worker saw.
- The card does not rule out an owner-ordered push (it admits this under "If I'm wrong").
