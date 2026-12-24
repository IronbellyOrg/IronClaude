# Merge log

Base: `variant-2-original.md`. Plan: `refactor-plan.md`. Output: `merged-verdict.yaml`.

| # | Change | Source | Applied |
|---|--------|--------|---------|
| 1 | N2 raised from Medium to Blocking; overall verdict PASS to FAIL | Variant 1, scoring matrix C-002 and X-001 | Yes |
| 2 | N2 fix adds: never re-run an earlier attempt's extras file; add the conditions to the acceptance check | Variant 2 advocate | Yes |
| 3 | N1 stays Medium; fix adds where the header rule sits and the test row | Both variants, C-001 and C-003 | Yes |
| 4 | QA1 to QA4 and N3 kept | Base | Yes |

## Validation

| Check | Result |
|-------|--------|
| YAML parses (`uv run --no-project python -I`, yaml available) | Pass |
| Seven findings in order N2, N1, N3, QA1, QA2, QA3, QA4 | Pass |
| 18 evidence file:line entries exist | Pass |
| 7 plan_line entries exist in the plan file | Pass |
| 2 source card files exist | Pass |

The checks prove the cited lines exist, not that their content supports each claim.

## Path notes

- The two reviewer cards are in the run folder's `reviewer-cards/`, one level above `adversarial/`, not inside it as the plan's `OUT/reviewer-cards/` reads.
- QA3's "plan line 105" is written as the plan file path with `:105`.
- `refs/commit-step.md` inside the N2 fix is written as its full repo path.
