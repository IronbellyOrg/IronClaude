# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/tier2-security-engineer-hypothesis.md ("card" below)
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-25T13:41:44Z

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | The cited script lines I checked match, including the worktree guard's `:145` (collection reset) and `:234` (empty `()`), and the launch guard's `:600`, `:628`, `:643-645`. |
| Runtime check | 0.5 | Scored as a claim about run-time behaviour (see Notes). The card gives runnable commands but ran nothing. Run 2 shows today's script refuses the `() orca-ide status` case. No edited script was run, so "allowed after the first-round (Tier 1) fix" is unobserved. |
| Symptom coverage | 1.0 | Covers both guards and the limit that nothing refused today may become allowed. |
| Reproducibility fit | 1.0 | Depends only on command text. Runs 1 and 2 in `tier1-observation.md` match the cited cause. |
| Fix directness | 1.0 | Small edits at the exact cited lines. Not having run them is counted under Runtime check. |
| Domain coherence | 1.0 | Shell word matching only. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.92 | 5.5 / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | |
| gate_M2: runtime_check + 0.30 | 0.80 | |
| gated_min | 0.80 | |
| verdict_cap | 0.84 | Applies to a supporting verdict with runtime check below 1.0; not binding |
| **calibrated** | **0.80** | |
| spot_check_unverifiable | none | No web links cited |
| structural_flags | none | One rule skipped (C8) |

## Confidence

- **Self-reported (in card)**: 0.65, read but not used
- **Calibrated (this report)**: 0.80
- **Formula applied**: min(0.92, 1.30, 0.80) = 0.80; the 0.84 cap does not lower it; no structural adjustment or cap fired.
- **Delta**: +0.15. The card lowered its own figure below the formula and marked the fix down for being unrun. The rubric counts that under Runtime check only.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `forced_by_depth_deep`
- **Rubric rule fired**: "`--depth deep` set → ESCALATE". The score is also below 0.85.
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | card:1; score 0.80, no status-code headline |
| C2 | no | none | none | card:13-15; no status code excluded |
| C3 | no | none | none | card:15-48; no control arm cited |
| C3b | no | none | none | card:11; run location stated |
| C4 | no | none | none | diagnosability-tasklist.md:19-25; predictions and mappings present |
| C5 | no | none | none | card:5; earlier than file time |
| C6 | no | none | none | card:1; no numeric threshold in headline |
| C7 | no | none | none | card:13-15; claim rests on no environment property |
| C8 | skipped | none | none | input absent: behaviour_definitions_path |

## Notes

- **Claim type is misdeclared.** The card says `static_defect` (visible in the source alone), but its main claim is what the guard refuses or allows when run. I scored it as `runtime_behavior`. As declared, it would score 0.92.
- **What Run 2 does not cover:**
  - The `() orca-ide --agent` and `() orca-ide --help` rows were not run.
  - Run 2 writes `x()` where the card writes `x ()`. From the code they should behave the same.
  - Neither the first-round edit nor this card's edit, in either guard, was run.
- **What would raise the score:** on scratch copies, run the three must-stay-refused rows against both edits, then compare old and new scripts over the existing refuse lists.
- **Argument for the card's edit:** from reading `:97-102`, `:117` and `:145`, its claim that the new condition only adds refusals holds. This is not a run result.
- **Minor gap (card:31):** words are processed again after a case pattern's `)`, because `:240` leaves the "ignore words" state. The card's "no flip" reason is therefore incomplete. Its guarded condition still covers that path.
- **Out of scope, log for follow-up:** Run 2 shows `orca worktree create() orca status` is allowed today. The card's list of remaining bypasses omits this reset after `()`. The card says Bash would reject such a command as a syntax error; I did not verify that.
- **Stale text:** card:66 and card:111 predate Run 2.
- **Format:** the classification fields are header lines, not a frontmatter block.
- **Not verified:** the card's two search claims (new variable names unused; no existing test for this case).
- I read the whole worktree guard, but only lines 320-339 and 505-849 of the launch guard. I ran nothing.
