# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-01T22:08:37Z
(Returned by the confidence-calibrator agent; persisted by the parent on receipt.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | settle.sh read at the cited ranges and they match the card: `load_pr` :759-769 requests `mergedAt` and tests only `jq -e 'type == "object"'` (:765); `differs` gates at :792-795, :869-872, :940-943, :1103-1106, :1183-1185; `cmd_evidence` reads `mergedAt` at :956 and never tests it, `mktemp -d` at :947 before that read; `cmd_entry` (:1084-1137) has no PR argument and no `resolve_repo`; `cmd_task` parses `PR` at :1160 and uses it only in the `--result` text at :1247; producers P1-P11 at the cited lines. |
| Runtime check | 0.0 | `claim_class: mixed`, `evidence_class: source_static`: the cross-tab takes the min; the static part inherits 1.0, the `runtime_behavior` part with `source_static` is 0.0. No executed reproducer or captured output. The card's own "0.5 per the filling rule" is not a rubric anchor and was discarded. |
| Symptom coverage | 1.0 | The cause covers all five steps and all 11 producer rows. C3 did not fire. |
| Reproducibility fit | 0.5 | Deterministic missing guard, but no reproducer was run; M1-M5 pending; re-run permission unknown (execution-locus.md:7). |
| Fix directness | 0.5 | Correct location (one `require_merged` next to `load_pr`, five call sites) but adds a required `entry --pr` and touches about eight files. |
| Domain coherence | 1.0 | One domain: a missing guard in one shell script. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.67 | (1.0+0.0+1.0+0.5+0.5+1.0)/6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.30 | binding |
| gated_min | 0.30 | min(0.67, 1.30, 0.30) |
| verdict_cap | none | declared `mixed`, so the M3a cap does not apply |
| **calibrated** | 0.30 | final |
| spot_check_unverifiable | none | no remote URLs cited |
| structural_flags | none | C1-C8 evaluated, none fired |

## Confidence

- **Self-reported (in card)**: 0.80 (not used as input)
- **Calibrated (this report)**: 0.30
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` = 0.30
- **Delta**: -0.50 (Runtime check 0.0 for a `mixed` card with source-only evidence; Fix directness 0.5)

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence`
- **Rubric rule fired**: Escalation decision, rule 3: `confidence < 0.85` -> ESCALATE. No hard stop applies (`depth` standard, `no_escalate` false).
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline is a missing-guard claim, not an enum token |
| C2 | no | none | none | the card excludes no enum; producers.md rows are code sites, not competing enum values |
| C3 | no | none | none | the card cites no control arm |
| C3b | no | none | none | `runs-in=not required (SAME-ENV: yes)`, execution-locus.md:5 `SAME-ENV: yes` |
| C4 | no | none | none | tasklist M1 has predictions and mapping; M2-M5 by reference to M1 (borderline) |
| C5 | no | none | none | timestamp 22:08:00Z not later than card_mtime 22:08:17Z + 5 min |
| C6 | no | none | none | no numeric threshold asserted; Bracket not triggered |
| C7 | no | none | none | no environment property named |
| C8 | no | none | none | behaviour-definitions.md row 1 exists with non-empty Status; the card cites it |

## Notes

- settle.sh citations were verified by Read. `find_issue` / `read_issue` (:250 onward) were not read by the calibrator. SKILL.md, refs/settle.md, plugin-twin and test-file citations were not spot-checked.
- An observed run showing an open-PR fixture prints `AUDIT clear|flagged`, not `AUDIT escalated`, would move Runtime check off 0.0.
