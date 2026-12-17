# Calibration Report

**Card under calibration**: .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier2-root-cause-analyst-hypothesis.md
**Rubric**: ~/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-03T08:11:11Z
(Returned by confidence-calibrator; persisted by the orchestrator.)

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Evidence grounding | 1.0 | every cited range read and matching: branch-landed.sh:190-198, 151, 159, 171; settle.sh:387, 824-830, 814-821, 674, 700, 733-737; E3 matches tier1-observation.md; E7 to E9 match behaviour rows 1 to 3 |
| Runtime check | 0.5 | defect 1 runtime_repro (1.0); defect 2 source_static (0.0 on the cross-tab; 0.5 override because the card gives a runnable pytest command without captured output); the `%at` identity and net diff declared unrun by the analyst; minimum applies |
| Symptom coverage | 1.0 | explains false differs (1b), false same (1a) and the dropped same-second reopen |
| Reproducibility fit | 0.5 | defect 1 reproduced; defect 2 never reproduced ("no real timeline reopened event observed"); the fix premise (GitHub keeps author date and headline) unobserved (row 1 partial) |
| Fix directness | 0.5 | right lines (branch-landed.sh 154-162, 189-198; settle.sh:387) but also mirrors, design doc lines 279, 282, 332 and tests; identity gate rests on assumed GitHub behaviour |
| Domain coherence | 1.0 | boundary or comparison logic in one skill's shell scripts |

## Stage-2 trace

| Step | Value | Notes |
|---|---|---|
| arithmetic_mean(all_six) | 0.75 | (1.0+0.5+1.0+0.5+0.5+1.0)/6; no C-rule adjusted any dimension |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | not binding |
| gated_min | 0.75 | the mean is the minimum |
| verdict_cap | 0.84 | M3a applies, not binding (0.75 < 0.84) |
| calibrated | 0.75 | final, no structural caps fired |
| spot_check_unverifiable | none | |
| structural_flags | none | C1 to C8 evaluated; none fired; C6 skipped |

## Confidence

- Self-reported: 0.68 diagnosis, 0.55 fix (not used)
- **Calibrated (this report)**: 0.75
- Formula applied: min(0.75, 1.30, 0.80) = 0.75; M3a cap 0.84 not binding; no structural cap

## Escalation recommendation

- **Verdict**: ESCALATE
- Reason: low_confidence (rubric rule 3, confidence < 0.85); no other signal fired. Card is Tier 2, so the orchestrator decides what escalation means.
- Restriction: none. Provenance: agent (confidence-calibrator)

## Structural assertions

| id | fired | flag | consequence | evidence |
|---|---|---|---|---|
| C1 | no | none | none | no enum token in the headline; calibrated 0.75 not below 0.50 |
| C2 | no | none | none | the card excludes no enum |
| C3 | no | none | none | no control arm cited; none in execution-locus.md |
| C3b | no | none | none | runs-in matches execution-locus.md RUN-SITE |
| C4 | no | none | none | no measurement rows; tasklist_path null; evaluated on card text |
| C5 | no | none | none | card has no Timestamp line; card_mtime 2026-12-03T08:10:18Z supplied |
| C6 | skipped | none | none | input absent: tasklist_path |
| C7 | no | none | none | environment properties cite behaviour rows 1, 2, 3 |
| C8 | no | none | none | rows 1, 2, 3 exist with non-empty Status |

## Notes

Runtime check is mixed evidence (runtime_repro for defect 1, source_static for defect 2); without the runnable pytest command it would be 0.0 and the composite capped at 0.30. tier2-observation-variant.md (a parent-run of this card's `%at %s` identity plus net diff on scratch repos: A same; B, B2, C differs) was not cited by the card and raised no score; the unobserved premise remains GitHub keeping author date and headline on a real rebase merge, and the same-second reopen was never run live. The claim that `>=` is safe on the normal path holds against the source (first run: write_done, post_note, do_close; reopen_guard only when a counting marker exists and the issue is OPEN). Not verified by the calibrator: "no `gh issue reopen` anywhere in scripts/", and the contents of tier1-observation-fixcheck.md.
