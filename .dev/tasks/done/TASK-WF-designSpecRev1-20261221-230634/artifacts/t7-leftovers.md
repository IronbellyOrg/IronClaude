# Task 7 leftovers: sentences about the old Verification rule that this plan left unchanged

Searched with `grep -n 'not known otherwise'` over `recommendation.md` and `measurements.md`: no hit (the one sentence with that wording was row 4.10, now edited). A wider read of `recommendation.md`, `measurements.md` and `baseline.md` found three rows that still state the OLD measured result of the variant C renderings (a Verification row with the result `not known` and the label `not known`). After the re-render of Task 5 those rows read `not run` and `UNVERIFIED` (and `ran` and `INFERRED` for one small-sample row). They are left unchanged on purpose, because this task edits only the one sentence of row 4.10 and never runs the builder; the coordinator decides whether to regenerate them.

| File | Row | Line | What it says now (old result) |
|---|---|---|---|
| `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md` | 4.18 | 94 | the same rendering has one Verification row with the result not known and the label not known (cites `./artifacts/renderings/pr951-variant-c.md:27`) |
| `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md` | 4.20 | 96 | the variant C rendering of pull request 1408 has two Verification rows with the result not known and the label not known (cites `./artifacts/renderings/small-variant-c.md:30-31`) |
| `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation.md` | 4.22 | 98 | the variant C rendering of pull request 1427 has six Verification rows with the result not known and the label not known (cites `./artifacts/renderings/large-variant-c.md:28-29`, `:31` and `:33-35`) |

The same three rows (4.18, 4.20, 4.22) sit in `.dev/tasks/done/TASK-WF-planTheResearchI-20261217-062949/artifacts/recommendation-tools/build_recommendation.py` at lines 110, 112 and 114, so a later run of the builder would repeat them. Nothing else was found in `measurements.md` or `baseline.md`.
