# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1361/.dev/tasks/to-do/TASK-WF-issueSummary-20261222-233000/artifacts/t11-troubleshoot/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-22T23:57:19Z
**Calibrator**: confidence-calibrator agent (persisted by the parent on receipt)

## Per-dimension scores

Declared on the card: `claim_class: static_defect`, `evidence_class: runtime_repro`, `verdict_direction: AFFIRM`.

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | E1 cites check_total.py:2 as `return sum(items) - 1`, and E2 cites check_total.py:5 as the assert. The 5-line file was read and both lines match exactly. The producer P1 row in producers.md:8 also matches. |
| Runtime check | 1.0 | The cross-tab gives (static_defect, runtime_repro) = 1.0. E3 points to a parent-captured run (run-1, 23:54:31Z) in tier1-observation.md:5-14, which shows the traceback, `AssertionError: total of 1, 2 and 3 should be 6`, and `exit=1`. Reading the claim as runtime_behavior gives the same 1.0 because the evidence class is runtime_repro. |
| Symptom coverage | 1.0 | The reported symptoms are the AssertionError, its message and its location at line 5. Line 2 explains all three. The card says plainly that the returned value 5 is derived arithmetic and was not captured; that is not a reported symptom. |
| Reproducibility fit | 1.0 | Deterministic, single process, no external input. A reproducer was run and matches the cited cause. |
| Fix directness | 1.0 | The fix removes `- 1` from line 2, one token on the exact cited line. The card names a before-and-after test and a falsification standard. |
| Domain coherence | 1.0 | One domain, plain Python arithmetic. No config, performance or auth aspects. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 1.00 | (1.0 + 1.0 + 1.0 + 1.0 + 1.0 + 1.0) / 6. No C-rule adjusted any dimension. |
| gate_M1: evidence_grounding + 0.30 | 1.30 | Not binding. |
| gate_M2: runtime_check + 0.30 | 1.30 | Not binding. |
| gated_min | 1.00 | min(1.00, 1.30, 1.30) |
| verdict_cap | none | M3a applies only to claim_class=runtime_behavior with runtime_check < 1.0. Here runtime_check is 1.0, so it would not bind under either reading of the claim class. |
| **calibrated** | 1.00 | No structural cap fired. |
| spot_check_unverifiable | none | All citations are local files. No remote URLs. |
| structural_flags | none | C1, C2, C3, C3b, C4, C5 and C7 were evaluated and did not fire. C6 and C8 were skipped (missing inputs). |

## Confidence

- **Self-reported (in card)**: 0.95. Read but not used as input.
- **Calibrated (this report)**: 1.00
- **Formula applied**: `min(mean(all_six), evidence_grounding + 0.30, runtime_check + 0.30)` = min(1.00, 1.30, 1.30) = 1.00. No dimension was adjusted by a C-rule. The verdict-direction cap does not apply. No structural cap (0.3 or 0.5) fired.
- **Delta**: +0.05 over the self-report.

## Escalation recommendation

- **Verdict**: `STOP`
- **Reason**: `none`
- **Rubric rule fired**: Escalation decision rule 1, Hard stops: "`--depth quick` set → STOP at Tier 1." Had the hard stop not applied, no signal rule in rule 3 would have fired: confidence is 1.00 (at least 0.85), domain coherence is 1.0, reproducibility is 1.0, the claim is not intermittent, the type is `test` (not security), and runtime_check is 1.0. Rule 4 (default) would also give STOP.
- **Execution restriction**: Rule 1, the first matching hard stop: `--depth quick` set. `--no-escalate` is false, so it is not the restriction here.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | Final calibrated is 1.00, at or above 0.50. The headline names no enum token (tier1-hypothesis.md:1). |
| C2 | no | — | — | The card excludes no enum. The two rejected alternatives (tier1-hypothesis.md:66-67) are hypotheses, not enum exclusions. The single producer P1 has its raise line cited (producers.md:8). |
| C3 | no | — | — | No control arm is cited. The run is "only arm" (tier1-observation.md:3). The locus was supplied, so this was evaluated and not skipped. |
| C3b | no | — | — | `runs-in=local uv python process` (tier1-hypothesis.md:11). The locus RUN-SITE and SAME-ENV: yes (execution-locus.md:4-5) agree. |
| C4 | no | — | — | The card has no measurement row and no enabling task. Its fix is a direct one-line edit with a named test and falsification standard (tier1-hypothesis.md:29-31, 53-55). Evaluated against card text only. |
| C5 | no | — | — | The card Timestamp is 2026-12-22T23:59:00Z (tier1-hypothesis.md:5). `card_mtime` is 23:57:16Z, so the limit is 00:02:16Z; the timestamp is within it and is not T00:00:00Z. |
| C6 | skipped | — | — | input absent: tasklist_path (no location for bracket.md). The headline asserts no numeric threshold or bracket. |
| C7 | no | — | — | The card names no environment property that needs a 2x2 row. `runs-in` is a locus field. Evaluated against card text only (tasklist_path absent). |
| C8 | skipped | — | — | input absent: behaviour_definitions_path (null). The card states that no behaviour-definition row was needed or cited (tier1-hypothesis.md:25). |

## Notes

- Spot-checks passed: E1 and E2 match check_total.py:2 and :5; E3 matches tier1-observation.md:5-14; the grep claim matches tier1-observation.md:28; P1 and "no exit statement" match producers.md:8.
- claim_class check: the claim "the function returns 5" touches runtime wording. It is arithmetic on a 5-line file, and the card says the 5 was derived and not captured. `static_defect` kept; the score is the same under runtime_behavior because evidence_class is runtime_repro.
- Timestamp: the card Timestamp (23:59:00Z) is later than now_iso (23:57:19Z) and the card mtime (23:57:16Z) but within C5's 5-minute tolerance, so C5 did not fire. Not load-bearing.
- Unverified (not scored down): the card's claim that the file is untracked, so codegraph was not used.
- Defaulted or absent inputs: input_absent tasklist_path (C4 and C7 evaluated against card text only); input_absent behaviour_definitions_path; assertion_skipped C6 and C8. claim_class, evidence_class and verdict_direction were all declared; locus_path was supplied, so C3 was evaluated.
- Not checked: the calibrator did not re-run check_total.py (no Bash); it relied on the parent-captured run in tier1-observation.md.
