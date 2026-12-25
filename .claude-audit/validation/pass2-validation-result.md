# Pass 2 spot-check result

Date: 2026-12-25. Written by the orchestrator from the two validator reports.

| Sample group | Report | Validated | Confirmed | Discrepancies | Critical | Status |
|---|---|---|---|---|---|---|
| 1 | `.claude-audit/validation/pass2-validation-1.md` | 24 | 24 | 0 | 0 | PASS |
| 2 | `.claude-audit/validation/pass2-validation-2.md` | 23 | 23 | 0 | 0 | PASS |
| Total | | 47 | 47 | 0 (0%) | 0 | PASS |

- Sample: 47 of the 461 Pass 2 findings (10.2%): all 6 DELETE, the 1 MOVE, 25 FLAG and 15 KEEP drawn at random.
  Sample files: `.claude-audit/validation/pass2-sample-1.tsv` and `pass2-sample-2.tsv`.
- Gate: PASS (under 20% discrepancies, no critical failure). All 6 DELETE findings were confirmed.
- Limit: the validators are the same model with the same search tools and no shell. No test was run.
