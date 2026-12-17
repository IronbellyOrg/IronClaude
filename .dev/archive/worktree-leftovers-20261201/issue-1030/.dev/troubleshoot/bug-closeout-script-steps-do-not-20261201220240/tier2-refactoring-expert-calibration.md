# Calibration Report

**Card under calibration**: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/tier2-refactoring-expert-hypothesis.md
**Rubric**: ~/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-01T22:13:06Z
(Returned by the confidence-calibrator agent; persisted by the parent on receipt.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Cited ranges read and match: `settle.sh:759-769`, `:792`, `:940`, `:1103`, `ev_fail` `:906-913`, `cmd_task` `:1186`, `:1187-1190`, `:1194-1197`; `test_closeout_protocol.py:4097-4109` and `AUDIT_WHY_TOKENS` `:4026-4034`; `test_closeout_command.py:135-152`; Makefile targets. E8 plugin drift honestly flagged as inferred. |
| Runtime check | 0.0 | `mixed` + `source_static`: min rule; no executed reproducer; falsification standard is a described hand-run, not a runnable command with a fixture. |
| Symptom coverage | 1.0 | All five steps traced to the same missing check; also the E5 test coupling and the entry-without-PR hole. |
| Reproducibility fit | 0.5 | Deterministic from source; no reproducer; re-run permitted unknown. |
| Fix directness | 0.5 | Small jq test per step, but required `--pr` on entry touches six test calls and about ten doc anchors, a new token across four skill files and a test constant, and a full 13-file plugin copy that already drifts in 5 files. |
| Domain coherence | 0.5 | One script bug whose fix spans logic, tests, docs and packaging mirror. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0+0.0+1.0+0.5+0.5+0.5)/6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.30 | binding |
| gated_min | 0.30 | |
| verdict_cap | none | `mixed` |
| **calibrated** | 0.30 | final |
| structural_flags | none | C1-C8 evaluated, none fired (C4 borderline, no numeric effect) |

## Confidence

- **Self-reported (in card)**: 0.78 (not used)
- **Calibrated (this report)**: 0.30
- **Formula applied**: min(0.58, 1.30, 0.30) = 0.30
- **Delta**: -0.48

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence` (rule 3); rule `multi_domain` also matches (Domain coherence 0.5) but low_confidence matches first
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | headline names no definite enum token; `not_merged` is a proposed token |
| C2 | no | none | none | no enum claim |
| C3 | no | none | none | no control arm cited |
| C3b | no | none | none | `runs-in=not required`, locus SAME-ENV: yes |
| C4 | no | none | none | borderline: "the five measurements" without naming M1-M5; no numeric effect |
| C5 | no | none | none | timestamp 22:12:30Z, card_mtime 22:12:35Z |
| C6 | no | none | none | no threshold asserted |
| C7 | no | none | none | no uncited environment property |
| C8 | no | none | none | row 1 present with Status `fetched:context7` |

## Notes

- Verified: settle.sh :759-769, :792-814, :900-969, :1084-1204; test file :4020-4115; test_closeout_command.py :125-153; Makefile :60-159. Not verified: `issue_out` :219-230, the audit :869-875 lines, `scripts/build_superclaude_plugin.py:17,47`.
- The Scratch fake-gh fixtures were not read, so the risk that existing tests lack `mergedAt` is real (the quality-engineer card later read them: `add_pr` keeps `mergedAt` for MERGED PRs).
- A captured fake-gh hand-run or a named test run showing an open PR prints a non-`merge_differs` result would lift Runtime check to 1.0.
