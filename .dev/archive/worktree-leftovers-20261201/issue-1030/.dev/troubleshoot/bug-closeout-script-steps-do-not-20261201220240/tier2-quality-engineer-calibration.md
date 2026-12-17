# Calibration Report

**Card under calibration**: .dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/tier2-quality-engineer-hypothesis.md
**Rubric**: ~/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 2
**Timestamp**: 2026-12-01T22:13:06Z
(Returned by the confidence-calibrator agent; persisted by the parent on receipt.)

## Per-dimension scores

| Dimension | Score | Justification (cite card content) |
|-----------|-------|-----------------------------------|
| Evidence grounding | 1.0 | Every range checked matches: `settle.sh:956-958`, `:1103`, `:1194-1197` then `make_work` `:1198`; tests `:665-684` (`mergedAt` null unless `state == "MERGED"`), `:186-197`, `:108-116`, `:1072-1077`, `:2548-2608` (`calls[:5] == EXPECTED_EVIDENCE_CALLS` at `:2607`), `:2905`, `:3013-3019`, `:4106-4109`, `:4129-4136`. |
| Runtime check | 0.5 | `mixed` + `source_static`: runtime half 0.0; step-4 override lifts to 0.5 because the card names runnable commands (`uv run pytest ... -k "not_merged"` and a hand-run); nothing executed, so 0.5 is the ceiling. Borderline. |
| Symptom coverage | 1.0 | Five steps, open and closed-unmerged, unreadable PR, `--match differs` precedence, empty `mergedAt` shape. The audit/issue half rests on Tier 1 (`load_pr` `:763` and `:1-250` not read by the card). |
| Reproducibility fit | 0.5 | Deterministic from source; no reproducer attempted. |
| Fix directness | 0.5 | Right place but broad: five gates, a new optional `--pr` on entry (a calling-contract change), SKILL.md, plugin copy, refs, token tests and many existing entry/task tests. C4 fired (no numeric effect). |
| Domain coherence | 1.0 | One logic defect; tests and docs are the verification surface. |

## Stage-2 trace

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.75 | (1.0+0.5+1.0+0.5+0.5+1.0)/6 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | not binding |
| gate_M2: runtime_check + 0.30 | 0.80 | not binding |
| gated_min | 0.75 | |
| verdict_cap | none | `mixed` |
| **calibrated** | 0.75 | no structural cap below 0.75 fired |
| structural_flags | `no_prereg_falsifier` | C4 only |

## Confidence

- **Self-reported (in card)**: 0.70 (not used)
- **Calibrated (this report)**: 0.75
- **Formula applied**: min(0.75, 1.30, 0.80) = 0.75
- **Delta**: +0.05

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence` (rule 3: confidence < 0.85)
- **Execution restriction**: none

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| C1 | no | none | none | calibrated 0.75 not below 0.50 |
| C2 | no | none | none | the card excludes placements, not enum tokens |
| C3 | no | none | none | no control arm cited |
| C3b | no | none | none | `runs-in=not required`, locus SAME-ENV: yes |
| C4 | yes | `no_prereg_falsifier` | Fix directness at most 0.5 (already 0.5) | tasklist M1 has predictions; M2-M5 only "same shape"; Task 1 names no row ids; borderline |
| C5 | no | none | none | timestamp 22:13:00Z, card_mtime 22:13:05Z |
| C6 | no | none | none | no threshold asserted; Bracket not triggered |
| C7 | no | none | none | only SAME-ENV, cited |
| C8 | no | none | none | row 1 present with non-empty Status |

## Notes

- Spot-check inaccuracy 1: the card describes `:2905` and `:3134` as `entry --key k --match differs`; the actual call at `:2904-2906` is `entry --key k1 --issue-open --match differs`. The point holds (`merge_differs` wins without `--pr`).
- Spot-check inaccuracy 2: an empty `mergedAt` needs no state edit; `add_pr` at `:679-684` keeps `merged_at` whenever `state == "MERGED"`, so `s.add_pr(PR_N, merged_at="")` already makes it.
- `:2901` runs `entry --key k1 --issue-open` with no `--pr` and expects exit 0, `already_final` and an empty `sc_log`; a required `--pr` breaks it (listed in the card's Risks as an accepted cost).
- `:4106-4109` counts only `issue_out` tokens, so `not_merged` printed through `printf` or `task_out` is not caught by it.
