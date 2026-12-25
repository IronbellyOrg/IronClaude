# Calibration Report

Run folder (holds the card and the run files named below): `/home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/`

**Card under calibration**: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/tier2-quality-engineer-hypothesis.md`
**Rubric**: `/home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md`
**Card tier**: 2
**Timestamp**: 2026-12-25T13:45:28Z

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | The three places where the guards compare the program name with `orca` match the source (launch guard lines 600 and 645, worktree guard line 145). The sampled version pins and test lists also match. |
| Runtime check | 0.5 | Captured runs 1 and 2 reproduce the fault, which would score 1.0. Capped because card line 11 says `runs-in=unknown` (where the code runs is not stated). |
| Symptom coverage | 1.0 | Covers both guards and why the quoted-message send is refused today. |
| Reproducibility fit | 1.0 | The result depends only on the command text, and the runs match the cited lines. |
| Fix directness | 0.5 | It edits the cited lines, but also needs a version bump, plugin copies, a Python constant and many test pins. |
| Domain coherence | 1.0 | One area: how the two guards recognise a program name. |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.83 | 5.0 / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | binding |
| gated_min | 0.80 | |
| verdict_cap | none | the card declares a fault visible in the source (`static_defect`) |
| **calibrated** | **0.80** | |
| spot_check_unverifiable | none | no web links cited |
| structural_flags | `locus_unknown` | no 0.3 or 0.5 overall cap fired |

## Confidence

- **Self-reported (in card)**: 0.85, not used in the score.
- **Calibrated (this report)**: 0.80
- **Formula applied**: min(0.83, 1.30, 0.80) = 0.80.
- **Delta**: -0.05, caused entirely by the `runs-in=unknown` line. Without it the score would be 0.92.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `forced_by_depth_deep`
- **Rubric rule fired**: "`--depth deep` set → ESCALATE"
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 definite headline, low score | no | - | - | score 0.80 is not below 0.50 |
| C2 unproven exclusion | no | - | - | card rules out no symptom category |
| C3 unproven control case | no | - | - | card cites no control case |
| C3b run location unknown | yes | `locus_unknown` | Runtime check capped at 0.5 | card line 11 |
| C4 missing advance predictions | no | - | - | `diagnosability-tasklist.md:19-25` |
| C5 bad timestamp | no | - | - | card line 5 is earlier than the file time |
| C6 unproven numeric threshold | no | - | - | none in the headline |
| C7 uncited environment property | no | - | - | none named |
| C8 missing behaviour definition | skipped | - | - | input absent: `behaviour_definitions_path` |

## Notes

- **The unknown run location looks like a copying slip.** `execution-locus.md:4-5` names a local bash process on this host, in the same environment as the output. The card template (`/home/coder/.claude/skills/sc-troubleshoot-protocol/refs/hypothesis-card-template.md:34`) contains a literal `runs-in=unknown` line. I applied the cap anyway, because the template (line 148) says `unknown` is capped. Correcting the card and re-grading is the clean way to lift it.
- **The third run is not in the observation file.** The parent note at the end of the card says run 3 (350 comparisons, none changing from refused to allowed) is in `tier1-observation.md`. The file I read ends at run 2 (line 52). I did not count run 3.
- **The headline overclaims.** It says the test plan "proves no refusal is lost". The fix has not been applied or run, and the card's own gaps section says the mixed-name comparison is pending. Say "is designed to check" until that result is on file.
- The card declares a source-visible fault and also asserts how the guard behaves at run time. Treating it as a runtime claim would not change the score, since the 0.84 cap would not bind.
- The card is 142 lines, well over the template's guide of about 60.
- **Citations not checked:** launch guard line 814, several test line ranges (including the mirror tests other than the worktree guard's), the CI trial files, and two of the three doc lines.
- `assertion_skipped: C8 (behaviour_definitions_path)`

<!-- Parent note: Run 3 was appended to tier1-observation.md a few seconds after this calibrator was dispatched, which is why it did not see it. The retained score stays 0.80; the card is not re-graded upward. -->
