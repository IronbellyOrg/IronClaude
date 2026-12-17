# Evidence Validation Report (third pass, final)

**Report under validation**: REPORT.md.draft (mtime 2026-12-03T08:23:24Z)
**Timestamp**: 2026-12-03T08:23:25Z
**Total citations**: 9 | **Verified**: 5 | **Dropped**: 0 | **Passed through (command, no reexec)**: 4
**Suggested report status**: success from the validator's side (no citation dropped, no structural rule fired)

Earlier passes: evidence-validation-1.md (A1 and A5 fired), evidence-validation-2.md (A5 fired).

## Verified citations

| # | Location | Verdict |
|---|---|---|
| 1 | branch-landed.sh:190 | verified: `if [ "$ncommits" -gt 1 ]; then`, no merge-kind or parent check |
| 2 | branch-landed.sh:151 | verified: `git diff --no-renames --name-only "${merge}~$1...${head}" </dev/null 2>/dev/null` |
| 3 | branch-landed.sh:159 | verified: `git diff-tree -r --no-renames --name-only "${merge}~${i}^1" "${merge}~${i}" ... || return 1` inside the K-step loop at 158-161 |
| 4 | branch-landed.sh:171 | verified: `[ "$held" = "$merged" ]` last statement of `same_sets`; matches producers.md P1 |
| 5 | settle.sh:387 | verified: `if [ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" ]]; then reopened=1; fi` |

Also read beyond Evidence: settle.sh:360 is `if [[ "$at" > "$MARK_AT" ]]; then MARK_AT=$at; fi` (confirms the "must NOT change" warning); docs/designs/sc-closeout.md lines 279, 282, 284, 296, 332 fit the draft's description.

Passed through (no re-execution by policy): 6 repro.sh (matches tier1-observation.md:8-16); 7 equal-second witness (matches tier2-observation-defect2.md:8); 8 fix3.sh (matches tier2-observation-variant.md:6-9); 9 tie-rule run and the `>=` syntax check (matches tier2-observation-tie-rule.md:6-8 and line 13).

## Dropped citations

none

## Structural assertions

| id | fired | flag | consequence | evidence |
|---|---|---|---|---|
| A1 | no | none | none | `same`, `differs` in tier1-observation.md:9-16; `how=closed_now` and no `why=reopened` in tier2-observation-defect2.md:8-10 (real settle.sh); max calibrated 0.80; the only unobserved item in Grounding Gaps is GitHub's author-time and subject preservation, not an enum token |
| A2 | skipped | n/a | n/a | input absent: diff_path, tasklist_path |
| A3 | no | n/a | n/a | Date 2026-12-03T08:13:18Z earlier than the draft mtime; not T00:00:00Z |
| A4 | no | n/a | n/a | no pipeline_hardening_verdict value; "HC0 not run — applicability unassessed" is not a verdict token |
| A5 | no | none | none | judgement call: the fix-safety claim for the tie rule is now observed (tier2-observation-tie-rule.md:6-11), the `>=` syntax hazard is observed and the report states the valid form, the F-D1 mechanism disagreement was settled by observation in tier2-observation-variant.md; the remaining unobserved premise (GitHub keeps author time and subject on a rebase merge) is not a consensus claim and is disclosed. A literal reading could fire it because tier2-root-cause-analyst-calibration.md:14 still labels defect 2 source_static (written at 08:11, before the observations) |
| A6 | skipped | n/a | n/a | no Reference-context value |
| A7 | no | n/a | n/a | RUN-SITE resolved to a file range |
| A8 | no | n/a | n/a | OBSERVE-VIA same-shell; no CI arm |
| A9 | skipped | n/a | n/a | no literal Reference-context value |
| A10 | no | n/a | n/a | no capability-verdict |

## Notes

The calibration files were not refreshed after the defect 2 and tie-rule observations. candidate-fixes.md still writes F-D2 as `>=` (the report overrides it with the valid form). Item 9's claim that the one failing test passes on the unpatched repository rests on tier2-observation-tie-rule.md:11 and was treated as passed through. No drift between the draft's quoted values and the captured observation files. No repo-rule violation visible.
