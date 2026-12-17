# Evidence Validation Report

(persisted by the orchestrator on receipt from the evidence-validator agent)

**Report under validation**: .../REPORT.md.draft
**Total citations**: 5
**Verified**: 5
**Dropped**: 0
**Suggested report status**: success (validator contributes nothing below success; the draft's `partial` comes from its Grounding Gaps and is merged monotonically)

## Verified citations

1. launch.py:48 `GOVERNED_LEVELS_ALLOWED = False` verified (executable code).
2. docs/designs/sc-issue-launch-level-hook.md:369 verified.
3. docs/designs/sc-issue-launch-level-hook.md:627 verified (quote is a prefix of the line).
4. docs/designs/sc-issue-launch-level-hook.md:318 verified.
5. .dev/issues/827/issue-summary.md:11 verified.

## Dropped citations

None.

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| A1 | no | — | — | headline is UNDETERMINED, not a definite enum token; calibrated 0.80; observation_paths empty |
| A2 | skipped | — | — | input absent: diff_path |
| A3 | no | — | — | Date 04:35:49Z within 5 min of latest artifact mtime 04:35:33Z |
| A4 | no | — | — | hardening section says not applicable, applicable=false |
| A5 | no | — | — | no candidate-fixes.md (Tier 1); no consensus or dynamic claim |
| A6 | skipped | — | — | input absent: tasklist_path |
| A7 | no | — | — | RUN-SITE pending-producers is legal: producers.md has 0 rows |
| A8 | no | — | — | OBSERVE-VIA nobody; no CI arm |
| A9 | skipped | — | — | no probes |
| A10 | no | — | — | no capability-verdict |

## Notes

- Every Evidence citation matched at its cited line.
- Documentation Context file paths are not file:line citations and were not independently verified; their currency is `unknown`.
- The session's own OB-H2/OB-H3 outcome is not evidence and is listed as a Grounding Gap.
