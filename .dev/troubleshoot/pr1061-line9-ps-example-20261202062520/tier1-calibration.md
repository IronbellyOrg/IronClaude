# Calibration Report

**Card under calibration**: .dev/troubleshoot/pr1061-line9-ps-example-20261202062520/tier1-hypothesis.md
**Rubric**: ~/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-02T06:26:25Z
(persisted by the orchestrator on receipt from the confidence-calibrator agent)

## Per-dimension scores

Declared frontmatter: `claim_class: runtime_behavior`, `evidence_class: runtime_repro`, `verdict_direction: AFFIRM`. No misdeclaration.

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Evidence grounding | 1.0 | Cited lines read and match: `issue-watcher-live-test.md:9` and `issue-watcher-setup.md:700` carry the same sentence including "(for example `ps -o args= -p <pid>`)"; lines 26 and 32 carry the "never the argv" statements; line 29 is the filtered loop; line 42 elides the settings value. |
| Runtime check | 1.0 | Cross-tab (`runtime_behavior`, `runtime_repro`) gives 1.0: an executed reproducer on a throwaway `perl` process printed the whole argv with the bare `ps` and `0` with the filtered form (tier1-observation.md Observation 4; not re-run by the calibrator, which has no Bash). |
| Symptom coverage | 1.0 | The only symptom is a wording contradiction: line 9's unfiltered example against the method on lines 26 and 32; the cause explains all of it. |
| Reproducibility fit | 1.0 | Reproducer exists, matches the cause, deterministic. |
| Fix directness | 1.0 | One parenthetical on one line of the cited file, with a grep test and a falsification standard. |
| Domain coherence | 1.0 | One domain, documentation wording. The card's own 0.5 doubted PR relevance, a severity judgment, not a span across domains. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 1.00 | |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 1.30 | not binding |
| gated_min | 1.00 | |
| verdict_cap | none | M3a not binding: runtime_check is 1.0 |
| calibrated | 1.00 | no structural cap fired |

## Confidence

- Self-reported (in card): 0.90 (not used as input)
- Calibrated (this report): 1.00
- Delta: +0.10 (the card scored Domain coherence 0.5 for a severity doubt; the rubric anchors it on domains spanned)

## Escalation recommendation

- **Verdict**: `STOP`
- Reason: none. Rubric rule 4 (default): confidence at least 0.85, single domain, reproducible, STOP at Tier 1. `--no-escalate` false, depth standard, not intermittent, untyped (no security override), no split-pending cluster.
- Execution restriction: none.

## Structural assertions

| id | fired | consequence | evidence |
|---|---|---|---|
| C1 | no | none | calibrated 1.00 is not below 0.50, no enum headline |
| C2 | no | none | no enum excluded |
| C3 | no | none | no control arm cited |
| C3b | no | none | RUN-SITE n/a with reason, SAME-ENV yes (execution-locus.md) |
| C4 | no | none | no measurement row or enabling task |
| C5 | no | none | card timestamp 06:26:30Z vs card_mtime 06:26:23Z, inside tolerance |
| C6 | skipped | none | input absent: tasklist |
| C7 | no | none | names tool behaviour, not an environment property |
| C8 | skipped | none | input absent: behaviour_definitions_path (the behaviour was observed directly in this run) |

## Notes

- Not independently verified by the calibrator: the record past line 50 (the card's Grep result), Observation 4 (not re-run), and the text of review comment 4765577643.
- Open judgment for the orchestrator (calibrator's note): edit line 9, or only file the runbook follow-up for `docs/designs/issue-watcher-setup.md` line 700.
