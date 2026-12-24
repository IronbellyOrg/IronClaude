# First hypothesis: single larger models

Source: `tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl` and `tests/review/grader_eval/studies/grader-eval-1438-2/scores.json`. Freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`, frozen at 2026-12-23T18:10:56Z.

Terminal rows: 90 (89 valid, 1 INVALID). First call started 2026-12-23T18:12:28Z, after the freeze.

Pass rule: consistent items times 100 at least Opus 33 times 100 minus 5 times 36, so at least 32 of 36.

| Model | Rows | INVALID | Consistency | Needed | Pass | Agreement with Opus majority | Median s | Median tokens |
|---|---|---|---|---|---|---|---|---|
| claude-sonnet-5-6 | 30 | 0 | 31/36 [0.71, 0.94] | 32 | no | 166/180 [0.87, 0.95] | 10.7 | 1512 |
| gpt-6.1-sol | 30 | 0 | 35/36 [0.86, 1.00] | 32 | yes | 154/180 [0.80, 0.90] | 14.6 | 4331 |
| muse-wonder-full-1.0 | 30 | 1 | 29/36 [0.65, 0.90] | 32 | no | 157/180 [0.82, 0.91] | 19.2 | 5062 |

Answer: yes. A larger model reaches Opus consistency within the margin: gpt-6.1-sol.

INVALID rows:

| Model | Batch | Repeat | Rule that failed |
|---|---|---|---|
| muse-wonder-full-1.0 | B4 | 5 | wrong canary answer on C6 |

Token figures are the frozen measure (input plus output tokens as the runner recorded them). For the Claude models the recorded input is 2 tokens a call, because the prompt is counted as cache creation or cache read, which the frozen measure does not read. Claude token totals are therefore too low and are not comparable with the other families.
