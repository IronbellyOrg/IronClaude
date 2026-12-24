# Merge log

Base: variant-2-original.md (opus:qa). Plan: refactor-plan.md. Output: merged-verdict.yaml.

## Applied: 10 of 10

| # | id | grade | source |
|---|----|-------|--------|
| 1 | F1 | Blocking | both |
| 2 | F2 | Blocking | both |
| 3 | F3 | Blocking | both |
| 4 | Q1 | Blocking | variant-2 |
| 5 | F5 | Medium | variant-2 |
| 6 | F6 | Medium | both |
| 7 | Q2 | Medium | variant-2 |
| 8 | F4 | Note | variant-1 |
| 9 | F7 | Note | both |
| 10 | F8 | Note | both |

Short file names in the plan's evidence were expanded to full repo-relative paths.
Q2's "plan:34-35" was expanded to the path of the plan under review.

## Check

PASS: the YAML loads, has 10 findings in the plan's order, grades are only Blocking, Medium or Note,
and every source card and evidence file exists. Line numbers and the claims themselves were not re-checked.
