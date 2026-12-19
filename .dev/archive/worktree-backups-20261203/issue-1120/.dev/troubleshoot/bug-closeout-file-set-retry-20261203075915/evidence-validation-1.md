# Evidence Validation Report (first pass; superseded by evidence-validation.md after repair)

**Report under validation**: REPORT.md.draft (as of 2026-12-03T08:13:57Z)
**Timestamp**: 2026-12-03T08:13:59Z
**Total citations**: 7 | **Verified**: 5 | **Dropped**: 0 | **Passed through (command, no reexec)**: 2
**Suggested report status**: partial (A1 and A5 fired, both partial)

## Verified citations

| # | Location | Verdict |
|---|---|---|
| 1 | branch-landed.sh:190 | verified: `if [ "$ncommits" -gt 1 ]; then`; 190-198 hold no merge-kind or parent check |
| 2 | branch-landed.sh:151 | verified: three-dot `git diff --no-renames --name-only "${merge}~$1...${head}"` in `files_held` |
| 3 | branch-landed.sh:159 | verified: `git diff-tree -r ... "${merge}~${i}^1" "${merge}~${i}" ... || return 1` inside the `while` loop in `files_merged` |
| 4 | branch-landed.sh:171 | verified: `[ "$held" = "$merged" ]` last statement of `same_sets`; feeds match=same (186) and match=differs (188); agrees with producers.md P1 |
| 5 | settle.sh:387 | verified: strict `>` in `if [ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" ]]` |

Passed through (no re-execution by policy): 6 `bash /tmp/ic1120/repro.sh` (matches tier1-observation.md), 7 `bash /tmp/ic1120/fix3.sh` (matches tier2-observation-variant.md).

## Dropped citations

none

## Structural assertions

| id | fired | flag | consequence | evidence |
|---|---|---|---|---|
| A1 | yes | deduced_headline | partial | the `reopened` outcome for defect 2 is absent from the captured failing-run output in tier1-observation.md; defect 2 was source-only; max calibrated 0.80 so the below-0.50 clause does not apply; `same` and `differs` for defect 1 do appear |
| A2 | skipped | n/a | n/a | input absent: diff_path |
| A3 | no | n/a | n/a | Date 2026-12-03T08:13:18Z is not more than 5 minutes after the draft mtime and not T00:00:00Z |
| A4 | no | n/a | n/a | no pipeline_hardening_verdict value in the report |
| A5 | yes | consensus_on_unobserved | partial | F-D2 (`>` to `>=`) is consensus across three cards, Wave 4 not run; the root-cause card gives defect 2 evidence class source_static with claim class runtime_behavior |
| A6 | no | n/a | n/a | no Reference-context field or discriminator form |
| A7 | no | n/a | n/a | RUN-SITE resolved to two script paths; producers.md has one row |
| A8 | no | n/a | n/a | OBSERVE-VIA same-shell; not a CI job |
| A9 | skipped | n/a | n/a | no literal Reference-context value |
| A10 | no | n/a | n/a | no capability-verdict blocked |

## Notes

Zero drops. Docs lines (279, 282, 284, 296, 332) appear outside `## Evidence` and were not verified. A1 is a slightly conservative reading (`reopened` is an input event name as well as the expected escalation reason); A5 fires either way. Consequence applied by the orchestrator: parent repaired the unobserved premise by running defect 2 against the real settle.sh (tier2-observation-defect2.md) and rematerialized the draft for revalidation.
