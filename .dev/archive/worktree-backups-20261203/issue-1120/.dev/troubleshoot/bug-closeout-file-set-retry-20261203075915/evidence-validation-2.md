# Evidence Validation Report (second pass; superseded by evidence-validation.md after a second grounded repair)

**Report under validation**: REPORT.md.draft (mtime 2026-12-03T08:17:48Z)
**Timestamp**: 2026-12-03T08:17:49Z
**Total citations**: 8 | **Verified**: 5 | **Dropped**: 0 | **Passed through (command, no reexec)**: 3
**Suggested report status**: partial (A5 fires)

## Verified citations

Items 1 to 5 verified again at branch-landed.sh:190, 151, 159, 171 and settle.sh:387 (same findings as the first pass). Passed through: 6 `bash /tmp/ic1120/repro.sh` (matches tier1-observation.md), 7 the pytest witness of defect 2 (matches tier2-observation-defect2.md line 8), 8 `bash /tmp/ic1120/fix3.sh` (matches tier2-observation-variant.md).

## Dropped citations

none

## Structural assertions

| id | fired | flag | consequence | evidence |
|---|---|---|---|---|
| A1 | no | none | none | `same`, `differs` appear in tier1-observation.md lines 9-16; the defect 2 behaviour (the close proceeds, no `why=reopened`) appears in tier2-observation-defect2.md:8-10 from the real settle.sh; max calibrated 0.80; the first-pass reason (defect 2 had no captured run) is cleared |
| A2 | skipped | n/a | n/a | input absent: diff_path, tasklist_path |
| A3 | no | n/a | n/a | Date 2026-12-03T08:13:18Z is not more than 5 minutes after the draft mtime and not T00:00:00Z |
| A4 | no | n/a | n/a | no pipeline_hardening_verdict value |
| A5 | yes | consensus_on_unobserved | partial | F-D2 (`>` to `>=`) is consensus across all three cards and Wave 4 was not run; the bug half is now observed, but the fix-safety claim (`>=` raises no false `reopened` on the normal path) is still static-only and `>=` was never run; no cards or calibrations were refreshed after the observation |
| A6 | skipped | n/a | n/a | no Reference-context value |
| A7 | no | n/a | n/a | RUN-SITE resolved |
| A8 | no | n/a | n/a | OBSERVE-VIA same-shell, not a CI job |
| A9 | skipped | n/a | n/a | no literal Reference-context value |
| A10 | no | n/a | n/a | no capability-verdict |

## Notes

A5 would clear once the fix-safety claim is observed (for example the equal-timestamp test with the tie rule applied escalates) or recorded as unconfirmed. Parent action: ran the tie rule on a temporary copy (tier2-observation-tie-rule.md), which also showed that a literal `>=` is a bash syntax error inside `[[ ]]`, and revalidated.
