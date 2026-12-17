# Calibration Report

**Card under calibration**: .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier2-quality-engineer-hypothesis.md
**Rubric**: ~/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-03T08:11:11Z
(Returned by confidence-calibrator; persisted by the orchestrator.)

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | cited source read and matching: branch-landed.sh:171, 190, 100-101; settle.sh:387, 360; test_closeout_protocol.py 612-624, 626-655, 862-878 |
| Runtime check | 0.5 | cross-tab (runtime_behavior, runtime_repro) literally 1.0; scored 0.5 because (1) the repro replays the git commands and did not run the production branch-landed.sh, (2) defect 2 was never executed ("Not run live"), (3) the new tests and fix variants ran only in the replica. A literal 1.0 would give 0.92 |
| Symptom coverage | 1.0 | cases A, B, C and the same-second reopen |
| Reproducibility fit | 1.0 | defect 1 reproducer matches the cause; defect 2 deterministic with a clear trigger |
| Fix directness | 0.5 | right code but not small: new `rebase_same` helper with jq reads and a gate, five fixture changes, three doc lines, plugin mirror |
| Domain coherence | 1.0 | shell logic in the closeout scripts with tests and docs |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.83 | (1.0+0.5+1.0+1.0+0.5+1.0)/6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | binding |
| gated_min | 0.80 | |
| verdict_cap | 0.84 | AFFIRM, runtime_behavior, runtime_check < 1.0; not binding |
| calibrated | 0.80 | final; no structural cap fired |
| spot_check_unverifiable | none | |
| structural_flags | none | C1 to C5, C7, C8, C3b did not fire; C6 skipped |

## Confidence

- Self-reported: 0.70 (not used)
- **Calibrated (this report)**: 0.80
- Formula applied: min(0.83, 1.30, 0.80) = 0.80; cap 0.84 not binding

## Escalation recommendation

- **Verdict**: ESCALATE
- Reason: low_confidence (rubric rule 3, 0.80 < 0.85); `source_only_dynamic_claim` did not fire (runtime_check 0.5 is not below 0.5); multi_domain, intermittent, not_reproducible did not fire
- Restriction: none. Card is Tier 2; the orchestrator decides what escalation means. Provenance: agent (confidence-calibrator)

## Structural assertions

| id | fired | flag | consequence | evidence |
|---|---|---|---|---|
| C1 | no | none | none | no enum token; calibrated 0.80 not below 0.50 |
| C2 | no | none | none | the card excludes no enum |
| C3 | no | none | none | no control arm cited |
| C3b | no | none | none | runs-in line present; execution-locus.md:4 |
| C4 | no | none | none | no tasklist; no measurement rows; Falsification standard names pass and fail outcomes |
| C5 | no | none | none | no Timestamp line; card_mtime 2026-12-03T08:10:50Z supplied |
| C6 | skipped | none | none | input absent: tasklist_path |
| C7 | no | none | none | environment properties cite behaviour rows 1-3 (best reading; no "2x2 row" definition found in the inputs) |
| C8 | no | none | none | rows 1, 2, 3 exist with non-empty Status |

## Notes

`evidence_class: runtime_repro` is only partly earned (defect 2 source-only; replica runs). Verified: every branch-landed.sh and settle.sh citation and test ranges 612-624, 626-655, 862-878. Not verified: callers at test lines 690, 829, 853, 886, 906, 3723 and the asserted failure lines 808 and 813 (not load-bearing). Open risks admitted by the card: headline preservation unobserved (behaviour row 1 partial); `drop=` fixture, empty-commit skip and 100-commit padding not run. Failure direction is safe: a misaligned pairing gives differs, which escalates and writes nothing. To reach 0.85, run the four new regressions and the settle.sh same-second reopen regression against the real scripts with captured output.
