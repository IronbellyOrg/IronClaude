# Gold standard: five Opus repeats (claude-opus-5-6)

Source: `tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl` and `tests/review/grader_eval/studies/grader-eval-1438-2/scores.json`. Freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`, frozen at 2026-12-23T18:10:56Z.

Terminal rows: 30 (30 valid, 0 INVALID). First call started 2026-12-23T18:10:57Z, after the freeze.

| Measure | Value [Wilson 95%] |
|---|---|
| Consistency (same verdict in all 5 repeats) | 33/36 [0.78, 0.97] |
| Canary accuracy | 30/30 [0.89, 1.00] |
| Valid-reply rate | 30/30 [0.89, 1.00] |
| Items with a usable reference | 36/36 |
| Median seconds per batch | 8.3 |
| Median tokens per batch | 935 |

Reference: available (usable share 36/36; the rule needs at least 80 percent). The run goes on.

Pass threshold that follows: an arm needs at least 32 of 36 consistent items (Opus 33, margin 5/100).

INVALID rows:

No INVALID row.

Token figures are the frozen measure (input plus output tokens as the runner recorded them). For the Claude models the recorded input is 2 tokens a call, because the prompt is counted as cache creation or cache read, which the frozen measure does not read. Claude token totals are therefore too low and are not comparable with the other families.
