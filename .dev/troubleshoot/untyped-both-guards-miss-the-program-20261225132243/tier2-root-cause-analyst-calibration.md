# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/tier2-root-cause-analyst-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-25T13:43:34Z

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | The guard lines checked match: launch guard :10, :514, :600, :628, :643-678; worktree guard :100-102, :117, :145, :234. |
| Runtime check | 1.0 | Source defect with a captured reproduction: Runs 1 and 2 in tier1-observation.md show what the card says. The fix itself has not been run. |
| Symptom coverage | 1.0 | Covers the missed `orca-ide` name in both guards, the quoted-message send, and the reset that would turn two refusals into allows. |
| Reproducibility fit | 1.0 | The outcome depends on command text, and the captured rows match the cited code. |
| Fix directness | 0.5 | The behaviour edits are small and exact, but the version-number bump spreads into the plugin copy, the claim script, tests and docs. |
| Domain coherence | 1.0 | One problem: how the guards match a program name. |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.92 | 5.5 / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 1.30 | not binding |
| gated_min | 0.92 | |
| verdict_cap | none | source defect, runtime check 1.0 |
| **calibrated** | **0.92** | final |
| spot_check_unverifiable | none | no web links cited |
| structural_flags | none | C8 skipped |

## Confidence

- **Self-reported (in card)**: 0.88, not used as input
- **Calibrated (this report)**: 0.92
- **Formula applied**: min(0.92, 1.30, 1.30) = 0.92. No assertion adjustment or cap.
- **Delta**: +0.04. The card's own six scores also average 0.92.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `forced_by_depth_deep`
- **Rubric rule fired**: "`--depth deep` set → ESCALATE"
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | — | — | no headline category label; score 0.92 |
| C2 | no | — | — | card rules out no category label |
| C3 | no | — | — | no control arm; tier1-observation.md:3 says single arm |
| C3b | no | — | — | card:11 names where the code runs |
| C4 | no | — | — | diagnosability-tasklist.md:19-25 has predictions and outcome mapping |
| C5 | no | — | — | card time 13:35:02Z is not after its file time 13:43:31Z |
| C6 | no | — | — | no numeric threshold in the headline |
| C7 | no | — | — | claim does not rest on an environment property |
| C8 | skipped | — | — | input absent: behaviour_definitions_path |

## Notes

- `assertion_skipped: C8 (behaviour_definitions_path)`.
- **One name-parity gap the card does not list (from reading, not run).** With its fix, `orca-ide status() orca-ide worktree create --name x` would still be allowed, while the same text with `orca` is refused. The second `orca-ide` does not restart word collection. Bash rejects this line as a syntax error, so I see no way to run it as a bypass. It is allowed today too, so it does not break the card's "nothing refused becomes allowed" claim.
- **That claim holds on reading.** In the worktree guard, the new condition only starts tracking where today's script does not. In the launch guard, any `orca` send or ask word keeps today's pattern. Neither patched script was run.
- **The card's time stamp is stale.** It reads 13:35:02Z but cites Run 2, captured at 13:39:29Z.
- The Run 2 cases have no rows with predictions in the tasklist.
- The card declares its claim and evidence types as bold lines, not a frontmatter block. I accepted them as the declarations.
- The card says why the quoted send is refused today, which is a claim about behaviour. Treating it as a runtime claim changes nothing, because captured output exists.
- **Judgement calls that would lower the score:**
  - Counting the `orca` comparison commands as a control arm (C3) would give 0.83.
  - Scoring "logic plus tests" as two domains would also give 0.83.
  - I applied neither: there is one environment and one defect. The verdict is `ESCALATE` either way.
- **Citations checked outside the guards:** claim script :1022, guard tests :267 and :4927-4931, claim tests :2314-2338, and freshness-hooks.md:62 all match.
- **Not checked:**
  - the other three doc lines;
  - `S-04.txt`;
  - claim tests :1491 and :2496, and the test at :2192;
  - launch guard lines 31-469 and after 859;
  - whether the new variable name `LL_PN` is unused across the whole script.

Skipped: nothing was executed and no search tool was available, so the parity gap and the fix's safety rest on reading the code.
