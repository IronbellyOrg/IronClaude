# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-25T13:35:02Z

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | All three cited causes match the source: `launch-level-guard.sh:600` (the only case label for `orca`) and `:628`, the send/ask pattern at `:645-647` and `:678`, and `require-orca-worktree-agent.sh:145`. |
| Runtime check | 1.0 | The card declares a source-visible defect with an executed reproduction. The captured exit codes in `tier1-observation.md` (lines 7-31) show both real scripts reproducing each symptom. |
| Symptom coverage | 1.0 | It explains the missed `orca-ide` calls in the launch guard, the missed worktree create, and why the quoted-message send is refused today. |
| Reproducibility fit | 1.0 | `probe.py` exists, its commands match the captured rows, and the outcome depends only on the command text. |
| Fix directness | 0.5 | The script edits sit on the cited lines, but the change also needs plugin copies, a version number bump, tests and three documents. The proposed variable name is also already taken (see Notes). |
| Domain coherence | 1.0 | One area: how two shell scripts match command words. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.92 | 5.5 / 6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | upper limit set by the evidence score; does not bind |
| gate_M2: runtime_check + 0.30 | 1.30 | upper limit set by the runtime score; does not bind |
| gated_min | 0.92 | lowest of the three above |
| verdict_cap | none | runtime check is 1.0 |
| **calibrated** | 0.92 | final |
| spot_check_unverifiable | none | the card cites no web addresses |
| structural_flags | none | one rule (behaviour definitions) skipped, no input path |

## Confidence

- **Self-reported (in card)**: 0.88, read but not used as input.
- **Calibrated (this report)**: 0.92
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` = min(0.92, 1.30, 1.30) = 0.92. No structural rule changed a score, and no cap applied.
- **Delta**: +0.04. The card states 0.88, while its own six scores average 0.92 under the rubric.

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `forced_by_depth_deep`
- **Rubric rule fired**: "`--depth deep` set → ESCALATE (set `escalation_reason: forced_by_depth_deep`)."
- **Execution restriction**: none (`--no-escalate` and `--depth quick` are not set).

The security rule (confidence below 0.95) is written for `--type security`, and this run is `--type auto`. If the parent treats it as a security run, 0.92 would also escalate.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 (firm headline on low confidence) | no | — | — | `tier1-hypothesis.md:1`; confidence is 0.92 |
| C2 (rules out a named result without source proof) | no | — | — | `tier1-hypothesis.md:13-15` rules out none |
| C3 (unproven control run) | no | — | — | `tier1-observation.md:3` states a single run arm; see Notes |
| C3b (unknown place of execution) | no | — | — | `execution-locus.md:4` |
| C4 (measurement without a stated expected result) | no | — | — | `diagnosability-tasklist.md:17-25` |
| C5 (impossible timestamp) | no | — | — | `tier1-hypothesis.md:5` is earlier than the file's modification time |
| C6 (unproven numeric threshold in headline) | no | — | — | `tier1-hypothesis.md:1` asserts no threshold |
| C7 (environment property without a comparison row) | no | — | — | `diagnosability-tasklist.md:27`; no environment property is claimed |
| C8 (missing behaviour definition) | skipped | — | — | input absent: behaviour_definitions_path |

## Notes

**Problem in the proposed fix: the new variable name `LL_SI` is already in use.**
- The script already uses it in `launch-level-guard.sh` as the position of the git subcommand, at `:329`, `:814`, `:830`, `:844` and `:849`.
- From reading the order of the code, behaviour would not break today. The new flag would be read at `:643`, and the git code overwrites the name only later.
- The fix should still use a different name. The card does not notice the clash, and its safety argument does not cover it.

**A side effect the card's Risks section understates.** By reading `:590-634` (not run), a command that merely has `orca-ide` as a word or as the last part of a path would become refused. Examples are `which orca-ide` and `ls /opt/orca-ide`. `orca` is treated this way today. The card mentions only quoted message text.

**Citations checked.** The other cited lines in the guard, `orca_worktree.py:1022` and `:1170-1171`, the test lines and the three document lines all match. The card's statements that the class list is only appended to, and is read before the final decision only at `:864`, also match the file.

**A judgement call on C3.** I did not treat the paired `orca` commands as a "control run", because they are other inputs in the same single run. If the parent reads them as a control run, symptom coverage drops to 0.5 and confidence to 0.83. The verdict stays `ESCALATE`.

**Declarations.** The card has no YAML header block. I took the claim type, evidence type and verdict direction from its bold header lines. Treating the claim as runtime behaviour instead would not change any score.

**Missing input.** `input_absent: behaviour_definitions_path`, so `assertion_skipped: C8 (behaviour_definitions_path)`.

I did not re-run `probe.py`, and I did not check how the two hooks are registered (the probe calls the scripts directly). The captured exit codes are the parent's, checked only against the probe file and the source.
