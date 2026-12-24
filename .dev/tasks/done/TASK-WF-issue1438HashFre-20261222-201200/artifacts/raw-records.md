# Over-long records kept out of git

Owner rule of 2026-12-23: generated logs and evidence files over 1000 lines stay out of git. These saved reviewer prompts were moved after the package was archived.

| File (in the `issue-1438` worktree) | Lines | sha256 |
|---|---|---|
| `.dev/eval-runs/issue-1438/retries/T5/prompt-1-1.md` | 1076 | `29124647a416dad8a3d8a8a26e38c6fc7dd6a9c6f88e0268562edb6a2860db7c` |
| `.dev/eval-runs/issue-1438/retries/T7/prompt-1-1.md` | 1376 | `011e18ff5d3b00c651177afb270600c230606fd88b822b7bbe2767b25b979769` |
| `.dev/eval-runs/issue-1438/retries/T7/prompt-2-1.md` | 1477 | `df7eb878136a3bdf98a508f1e7fbeb5928ea08e4a1156fe0c5e2ada89b548b8f` |
| `.dev/eval-runs/issue-1438/retries/T17/prompt-5-1.md` | 1248 | `4bb165725cb1e6ce82923062a59bbfa1123ad0ae3586fdbebcc238ada34a7374` |

The study's `scores.json` is listed the same way in `tests/review/grader_eval/studies/grader-eval-1438-2/raw-records.md`. Archive the worktree and check the archive before removing it.
