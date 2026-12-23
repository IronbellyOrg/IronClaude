# Evidence limits measurement

Tracked .dev files measured: 51683 (package artifacts: 14894, other .dev: 36789); missing on disk: 12; minimum samples: 100; headroom: 10 percent.

Notes (values fixed by the coordinator):
- Percentile method: nearest rank (rank = ceil(0.99 * n), the value at that rank of the sorted samples).
- Minimum samples per kind: 100. Below it a kind records `too few samples` and takes the generic limit of the unknown kind (below 100 samples the nearest-rank 99th percentile is simply the largest file, which the rule excludes).
- Every limit is floor(p99 * 1.10) in whole lines and whole bytes (rounded down), lines and bytes derived separately.
- A past file above its limit is not a stop: it is written through `superclaude evidence capture` and committed as a summary.
- The generic limit of the unknown kind must not be under 40 lines (the 40-line commit-refused-1.log must be allowed).
- Raw-fixture check: the generic limit and each kind with its own derived limit must stay below the 5,241-line review-input fixture, the 2,000-line t3-lc1 fixture and the 70,000-line PASSED fixture.
- Median check (limit below the median size of the excluded raw files of its kind) is evaluated only for a kind with its own derived limit, against the raw-role files that classify to the same kind by exact basename; it is NOT evaluated for the unknown kind or for a kind that took the generic limit, because the raw population of the unknown kind is dominated by tiny logs and a limit below their median would refuse the 40-line allowed log, which the raw-fixture check already covers.
- The commit-range budget and the saved-prompt margin have no generic fallback (a range and a difference of lines are not per-file limits); they record `too few samples`.

## Per kind, package artifacts, raw-role files excluded

| kind | n | median lines | p95 lines | p99 lines | max lines | n | median bytes | p95 bytes | p99 bytes | max bytes | raw excluded |
|---|---|---|---|---|---|---|---|---|---|---|---|
| review | 555 | 6 | 35 | 72 | 137 | 555 | 1223 | 4220 | 9977 | 20270 | 0 |
| repair | 49 | 4 | 5 | 6 | 6 | 49 | 703 | 1748 | 2042 | 2042 | 0 |
| notes | 752 | 3 | 7 | 10 | 18 | 752 | 562 | 1575 | 2501 | 4434 | 0 |
| brief | 53 | 23 | 56 | 90 | 90 | 53 | 4430 | 6900 | 12300 | 12300 | 0 |
| readme | 8 | 13.5 | 21 | 21 | 21 | 8 | 1208.5 | 3494 | 3494 | 3494 | 0 |
| saved-prompt | 27 | 96 | 318 | 366 | 366 | 27 | 12822 | 19737 | 22906 | 22906 | 2104 |
| old-plan | 119 | 159 | 363 | 417 | 418 | 119 | 25901 | 62314 | 71694 | 112989 | 1 |
| prior-findings | 120 | 60 | 260 | 573 | 688 | 120 | 6901.5 | 33616 | 89637 | 96886 | 0 |
| plan-diff | 0 | - | - | - | - | 0 | - | - | - | - | 120 |
| retry-diff | 0 | - | - | - | - | 0 | - | - | - | - | 59 |
| unknown | 7435 | 14 | 94 | 425 | 3354 | 7435 | 1297 | 11538 | 105870 | 4818389 | 3492 |

## Derived numbers

| output | samples | lines | bytes | note |
|---|---|---|---|---|
| limit:unknown | 7435 | 467 | 116457 | p99 plus headroom; 114 past files above it are saved as summaries |
| limit:review | 555 | 79 | 10974 | p99 plus headroom; 4 past files above it are saved as summaries |
| limit:repair | 49 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| limit:notes | 752 | 11 | 2751 | p99 plus headroom; 6 past files above it are saved as summaries |
| limit:brief | 53 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| limit:readme | 8 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| limit:saved-prompt | 27 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| limit:old-plan | 119 | 458 | 78863 | p99 plus headroom; 1 past files above it are saved as summaries |
| limit:prior-findings | 120 | 630 | 98600 | p99 plus headroom; 1 past files above it are saved as summaries |
| limit:plan-diff | 0 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| limit:retry-diff | 0 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| summary-cap:pytest | 1 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| summary-cap:lint | 7 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| summary-cap:command | 13 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| summary-cap:diff | 0 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| summary-cap:prompt | 0 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| summary-cap:review | 555 | 79 | 10974 | p99 plus headroom; 4 past files above it are saved as summaries |
| summary-cap:transcript | 1 | too few samples | too few samples | too few samples; uses the generic limit of the unknown kind (467 lines, 116457 bytes) |
| saved-prompt-margin | 27 | too few samples | too few samples | too few samples |
| dev-file-limit | 31056 | 869 | 134607 | p99 plus headroom; 378 past files above it are saved as summaries |
| commit-range-budget | 1074 | - | 25315734 | p99 plus headroom; the largest commit adds 229043248 bytes |

## Result

report to the owner: limit:old-plan (458 lines, 78863 bytes) is not below the median size of the 1 excluded raw files of that kind (311 lines, 47622 bytes); the largest legitimate files of the kind: .dev/tasks/done/TASK-WF-buildIncrementC1-20261214-150147/artifacts/old-plan.md (418 lines, 112989 bytes); .dev/tasks/done/TASK-WF-designSpec-20261217-230952/artifacts/old-plan.md (417 lines, 58753 bytes); .dev/tasks/to-do/TASK-WF-mergedDesignSpec-20261217-222137/artifacts/old-plan.md (403 lines, 71694 bytes)
report to the owner: dev-file-limit (134607 bytes) is not below the median size of the 5733 excluded raw .dev files (2409 bytes); the largest legitimate files: .dev/tasks/to-do/COMPARE-review-panel-run1-vs-run2-20261114/MERGED-review-panel-unification.md (10109 lines, 2630124 bytes); .dev/research/orca-dashboard-20261105/visual-v2/contact-sheet.png (7916 lines, 2418148 bytes); .dev/tasks/to-do/TASK-RESEARCH-review-panel-run2-20261114-075454/synthesis/synth-08-value-inventory.md (6127 lines, 2024775 bytes)
