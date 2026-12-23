# Evidence limits measurement

Tracked .dev files measured: 51622 (package artifacts: 14888, other .dev: 36734); missing on disk: 12; minimum samples: 5; headroom: 10 percent.

## Per kind, package artifacts, raw-role files excluded

| kind | n | median lines | p95 lines | max lines | n | median bytes | p95 bytes | max bytes | raw excluded |
|---|---|---|---|---|---|---|---|---|---|
| review | 555 | 6 | 35 | 137 | 555 | 1223 | 4220 | 20270 | 0 |
| repair | 49 | 4 | 5 | 6 | 49 | 703 | 1748 | 2042 | 0 |
| notes | 752 | 3 | 7 | 18 | 752 | 562 | 1575 | 4434 | 0 |
| brief | 53 | 23 | 56 | 90 | 53 | 4430 | 6900 | 12300 | 0 |
| readme | 8 | 13.5 | 21 | 21 | 8 | 1208.5 | 3494 | 3494 | 0 |
| saved-prompt | 2097 | 129 | 1250 | 51052 | 2097 | 14193 | 82171 | 2157383 | 34 |
| old-plan | 119 | 159 | 363 | 418 | 119 | 25901 | 62314 | 112989 | 0 |
| prior-findings | 119 | 61 | 270 | 688 | 119 | 6873 | 36409 | 96886 | 0 |
| plan-diff | 119 | 40 | 101 | 214 | 119 | 8698 | 32404 | 101427 | 0 |
| retry-diff | 59 | 248 | 4653 | 11005 | 59 | 28698 | 255285 | 262236 | 0 |
| unknown | 8132 | 21 | 112 | 50997 | 8132 | 1652 | 17672 | 4818389 | 2792 |

## Derived numbers

| output | samples | lines | bytes | note |
|---|---|---|---|---|
| limit:review | 555 | 151 | 22297 | max set by .dev/tasks/to-do/TASK-WF-releaseTesting-20261212-052702/artifacts/retries/C-r2/review-1.md (137 lines, 11566 bytes) |
| limit:repair | 49 | 7 | 2247 | max set by .dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/retries/T10/repair-2-1.md (6 lines, 1084 bytes) |
| limit:notes | 752 | 20 | 4878 | max set by .dev/tasks/done/TASK-WF-buildIncrementC1-20261214-150147/artifacts/retries/T26/notes.md (18 lines, 4434 bytes) |
| limit:brief | 53 | 99 | 13530 | max set by .dev/tasks/to-do/TASK-WF-releaseTesting-20261212-052702/artifacts/retries/T16_brief-4.md (90 lines, 12300 bytes) |
| limit:readme | 8 | 24 | 3844 | max set by .dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/renderings/README.md (21 lines, 3494 bytes) |
| limit:saved-prompt | 2097 | 56158 | 2373122 | max set by .dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/retries/T2/prompt-1-1.md (51052 lines, 2157383 bytes) |
| limit:old-plan | 119 | 460 | 124288 | max set by .dev/tasks/done/TASK-WF-buildIncrementC1-20261214-150147/artifacts/old-plan.md (418 lines, 112989 bytes) |
| limit:prior-findings | 119 | 757 | 106575 | max set by .dev/tasks/done/TASK-WF-designSpecRev1-20261217-230307/artifacts/prior-findings.md (688 lines, 96886 bytes) |
| limit:plan-diff | 119 | 236 | 111570 | max set by .dev/tasks/done/TASK-WF-designSpecR1-20261212-013003/artifacts/plan.diff (214 lines, 65318 bytes) |
| limit:retry-diff | 59 | 12106 | 288460 | max set by .dev/tasks/done/TASK-WF-designSpec-20261217-230952/artifacts/retries/T4/attempt-4.diff (11005 lines, 255285 bytes) |
| limit:unknown | 8132 | 56097 | 5300228 | max set by .dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/T2.diff (50997 lines, 2147874 bytes) |
| summary-cap:pytest | 1 | insufficient samples | insufficient samples | insufficient samples |
| summary-cap:lint | 7 | 623 | 91277 | largest example .dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/credit-lint-first.txt (623 lines, 91277 bytes) |
| summary-cap:command | 13 | 33 | 6777 | largest example .dev/tasks/done/TASK-WF-fixRound2Source-20261216-235309/artifacts/t8-round-1/reader-command.md (33 lines, 3783 bytes) |
| summary-cap:diff | 0 | insufficient samples | insufficient samples | insufficient samples |
| summary-cap:prompt | 0 | insufficient samples | insufficient samples | insufficient samples |
| summary-cap:review | 555 | 137 | 20270 | largest example .dev/tasks/to-do/TASK-WF-releaseTesting-20261212-052702/artifacts/retries/C-r2/review-1.md (137 lines, 11566 bytes) |
| summary-cap:transcript | 1 | insufficient samples | insufficient samples | insufficient samples |
| saved-prompt-margin | 2097 | 51021 | - | floor 31 lines |
| dev-file-limit | 31422 | 59210 | 17218608 | max set by .dev/design/orca-observer-20261106/gallery.html (44 lines, 15653280 bytes) |
| commit-range-budget | 1074 | - | 252665899 | largest commit adds 229696271 bytes |

## Result

report to the owner: limit:saved-prompt (56158 lines, 2373122 bytes) is not below the median of the 34 excluded raw files of that kind (773.0 lines, 46360.5 bytes); the files that set the legitimate maximum: .dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/retries/T2/prompt-1-1.md (51052 lines, 2157383 bytes); .dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/retries/T3/prompt-2-1.md (5241 lines, 372517 bytes); .dev/tasks/done/TASK-WF-buildIncrementC1-20261214-150147/artifacts/retries/T23/prompt-1-2.md (4171 lines, 333889 bytes)
report to the owner: limit:unknown (56097 lines, 5300228 bytes) is not below the median of the 2792 excluded raw files of that kind (10.0 lines, 648.0 bytes); the files that set the legitimate maximum: .dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/T2.diff (50997 lines, 2147874 bytes); .dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/blame-credit.tsv (20687 lines, 1984434 bytes); .dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/review-input-T3-A2.md (5241 lines, 372517 bytes)
report to the owner: the generic decision-file limit of 56097 lines would not refuse the raw fixture review-input-T3-A2.md (5241 lines); the files that set the unknown-kind maximum: .dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/T2.diff (50997 lines, 2147874 bytes); .dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/blame-credit.tsv (20687 lines, 1984434 bytes); .dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/review-input-T3-A2.md (5241 lines, 372517 bytes)
report to the owner: the generic decision-file limit of 56097 lines would not refuse the raw fixture t3-lc1.md (2000 lines); the files that set the unknown-kind maximum: .dev/tasks/done/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/T2.diff (50997 lines, 2147874 bytes); .dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/blame-credit.tsv (20687 lines, 1984434 bytes); .dev/tasks/done/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/review-input-T3-A2.md (5241 lines, 372517 bytes)
report to the owner: insufficient samples for summary-cap:pytest: 1 found, 5 needed; no threshold is invented
report to the owner: insufficient samples for summary-cap:diff: 0 found, 5 needed; no threshold is invented
report to the owner: insufficient samples for summary-cap:prompt: 0 found, 5 needed; no threshold is invented
report to the owner: insufficient samples for summary-cap:transcript: 1 found, 5 needed; no threshold is invented
report to the owner: dev-file-limit (17218608 bytes) is not below the median of the 5312 excluded raw .dev files (2409.0 bytes); the files that set the legitimate maximum: .dev/design/orca-observer-20261106/gallery.html (44 lines, 15653280 bytes); .dev/issues/409/orca-observer-design-package.zip (53827 lines, 14438526 bytes); .dev/design/orca-observer-20261106/agent-focus/gallery.html (44 lines, 13952741 bytes)
