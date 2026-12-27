# Line counts after Task 6 (part 04 of issue 1670)

Counted with `wc -l` on 2026-12-26, after Task 6.

| What | Lines |
|---|---|
| Code files (the `.py` files directly in `.dev/eval-workspaces/exp-subtract-first/`, tests not counted) | 1,936 |
| Code lines this plan added (1,936 now, 1,076 before the plan) | 860 |
| Whole folder (every file under the folder, without `private/` and compiled files) | 5,523 |

Per file: `cases.py` 215, `conftest.py` 6, `counter.py` 96, `run.py` 447 (269 before), `score.py` 391, `sides.py` 682 (new), `size.py` 99.

- Limit that applies: 2,000 code lines (owner, chat, 2026-12-26 22:03 UTC: "A1- 2000"; code files only, owner, chat, 2026-12-26 00:50 UTC: "code files only"). 64 lines are left for parts 05, 06 and 07.
- Stop rule of the plan's Constraints: the code lines added by this plan (860) are above 600, so the rule applies: the executor makes no commit and reports the count to the coordinator.
