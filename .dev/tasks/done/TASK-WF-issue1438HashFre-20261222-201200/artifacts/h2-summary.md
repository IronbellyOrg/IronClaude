# Second hypothesis: smaller-model arms

Source: `tests/review/grader_eval/studies/grader-eval-1438-2/results.jsonl` and `tests/review/grader_eval/studies/grader-eval-1438-2/scores.json`. Freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`, frozen at 2026-12-23T18:10:56Z.

Terminal rows: 480 (462 valid, 18 INVALID). First call started 2026-12-23T18:20:51Z, after the freeze.

8 smaller models, 6 batches, 10 repeats. 50 arms composed offline by the seat-to-pool map. Only the majority mode can pass; it needs at least 32 of 36 consistent items.

| Arm | Seats | Consistent items: majority / unanimous / average | Agreement with Opus majority | Tie share | Median s | Median tokens | Passes (majority) |
|---|---|---|---|---|---|---|---|
| qwen4-max | 1 | 35 / 35 / 35 | 171/180 | 0/180 | 14.5 | 4707 | yes |
| muse-ember-1.1 | 1 | 32 / 32 / 32 | 164/180 | 0/180 | 10.0 | 6463 | yes |
| muse-wonder-1.0 | 1 | 32 / 32 / 32 | 166/180 | 0/180 | 9.4 | 5528 | yes |
| gpt-6-luna | 1 | 28 / 28 / 28 | 159/180 | 0/180 | 31.6 | 5366 | no |
| gpt-6.1-terra | 1 | 27 / 27 / 27 | 143/180 | 0/174 | 9.2 | 4128 | no |
| muse-spark-1.3 | 1 | 27 / 27 / 27 | 151/180 | 0/174 | 35.0 | 7102 | no |
| grok-4.7 | 1 | 24 / 24 / 24 | 156/180 | 0/168 | 153.5 | 18144 | no |
| claude-haiku-5-5 | 1 | 21 / 21 / 21 | 150/180 | 0/162 | 13.6 | 3167 | no |
| muse-wonder-1.0+muse-wonder-1.0 | 2 | 32 / 32 / 32 | 163/180 | 7/180 | 9.9 | 11162 | yes |
| muse-ember-1.1+muse-ember-1.1 | 2 | 31 / 31 / 31 | 166/180 | 4/180 | 10.9 | 12961 | no |
| qwen4-max+muse-ember-1.1 | 2 | 31 / 31 / 31 | 162/180 | 11/180 | 14.8 | 11236 | no |
| qwen4-max+muse-wonder-1.0 | 2 | 30 / 30 / 30 | 158/180 | 21/180 | 14.9 | 10444 | no |
| muse-wonder-1.0+gpt-6-luna | 2 | 27 / 27 / 27 | 155/180 | 15/180 | 31.6 | 11040 | no |
| qwen4-max+qwen4-max | 2 | 27 / 27 / 27 | 163/180 | 4/174 | 15.0 | 9243 | no |
| gpt-6-luna+gpt-6-luna | 2 | 26 / 26 / 26 | 146/180 | 26/180 | 34.3 | 10775 | no |
| gpt-6-luna+muse-ember-1.1 | 2 | 26 / 26 / 26 | 150/180 | 23/180 | 31.6 | 11896 | no |
| gpt-6.1-terra+gpt-6.1-terra | 2 | 26 / 26 / 26 | 135/180 | 6/168 | 10.0 | 8226 | no |
| muse-spark-1.3+muse-spark-1.3 | 2 | 26 / 26 / 26 | 138/180 | 10/162 | 44.1 | 14831 | no |
| qwen4-max+gpt-6-luna | 2 | 26 / 26 / 26 | 152/180 | 26/180 | 31.6 | 10048 | no |
| grok-4.7+grok-4.7 | 2 | 24 / 24 / 24 | 145/180 | 8/162 | 167.1 | 33568 | no |
| grok-4.7+muse-ember-1.1 | 2 | 24 / 24 / 24 | 148/180 | 12/168 | 153.5 | 24794 | no |
| grok-4.7+muse-spark-1.3 | 2 | 24 / 24 / 24 | 138/180 | 16/162 | 152.9 | 25447 | no |
| grok-4.7+muse-wonder-1.0 | 2 | 24 / 24 / 24 | 148/180 | 16/168 | 153.5 | 24126 | no |
| grok-4.7+qwen4-max | 2 | 24 / 24 / 24 | 150/180 | 15/168 | 153.5 | 22928 | no |
| qwen4-max+muse-spark-1.3 | 2 | 24 / 24 / 24 | 146/180 | 24/174 | 35.0 | 11996 | no |
| muse-spark-1.3+gpt-6.1-terra | 2 | 23 / 23 / 23 | 130/180 | 24/168 | 34.1 | 11230 | no |
| gpt-6.1-terra+muse-ember-1.1 | 2 | 22 / 22 / 22 | 136/180 | 29/174 | 10.7 | 10611 | no |
| muse-spark-1.3+gpt-6-luna | 2 | 22 / 22 / 22 | 141/180 | 23/174 | 35.7 | 12411 | no |
| muse-wonder-1.0+gpt-6.1-terra | 2 | 22 / 22 / 22 | 141/180 | 22/174 | 10.0 | 9744 | no |
| qwen4-max+gpt-6.1-terra | 2 | 22 / 22 / 22 | 135/180 | 38/174 | 14.8 | 8878 | no |
| grok-4.7+gpt-6-luna | 2 | 21 / 21 / 21 | 144/180 | 17/168 | 153.5 | 23377 | no |
| grok-4.7+gpt-6.1-terra | 2 | 21 / 21 / 21 | 129/180 | 26/162 | 152.9 | 22421 | no |
| muse-ember-1.1+claude-haiku-5-5 | 2 | 21 / 21 / 21 | 143/180 | 10/162 | 14.0 | 9855 | no |
| muse-wonder-1.0+claude-haiku-5-5 | 2 | 21 / 21 / 21 | 144/180 | 12/162 | 14.6 | 8764 | no |
| qwen4-max+claude-haiku-5-5 | 2 | 21 / 21 / 21 | 145/180 | 13/162 | 15.6 | 8035 | no |
| gpt-6-luna+claude-haiku-5-5 | 2 | 18 / 18 / 18 | 137/180 | 18/162 | 31.5 | 8564 | no |
| grok-4.7+claude-haiku-5-5 | 2 | 16 / 16 / 16 | 133/180 | 12/150 | 140.1 | 21254 | no |
| muse-spark-1.3+claude-haiku-5-5 | 2 | 16 / 16 / 16 | 135/180 | 12/156 | 32.7 | 10194 | no |
| gpt-6.1-terra+claude-haiku-5-5 | 2 | 14 / 14 / 14 | 125/180 | 24/156 | 13.6 | 7338 | no |
| claude-haiku-5-5+claude-haiku-5-5 | 2 | 11 / 11 / 11 | 127/180 | 9/144 | 14.6 | 6188 | no |
| grok-4.7+muse-wonder-1.0+gpt-6.1-terra | 3 | 28 / 21 / 28 | 147/180 | 0/162 | 152.9 | 28320 | no |
| grok-4.7+qwen4-max+muse-wonder-1.0 | 3 | 28 / 24 / 28 | 162/180 | 0/168 | 153.5 | 28732 | no |
| qwen4-max+muse-wonder-1.0+gpt-6.1-terra | 3 | 27 / 21 / 27 | 161/180 | 0/174 | 14.9 | 14615 | no |
| grok-4.7+qwen4-max+gpt-6.1-terra | 3 | 25 / 21 / 25 | 153/180 | 0/162 | 152.9 | 27179 | no |
| qwen4-max+muse-wonder-1.0+claude-haiku-5-5 | 3 | 21 / 21 / 21 | 151/180 | 0/162 | 15.6 | 13812 | no |
| grok-4.7+gpt-6.1-terra+claude-haiku-5-5 | 3 | 17 / 14 / 17 | 134/180 | 0/144 | 138.9 | 25632 | no |
| grok-4.7+muse-wonder-1.0+claude-haiku-5-5 | 3 | 17 / 16 / 17 | 140/180 | 0/150 | 140.1 | 26590 | no |
| grok-4.7+qwen4-max+claude-haiku-5-5 | 3 | 17 / 16 / 17 | 140/180 | 0/150 | 140.1 | 26064 | no |
| muse-wonder-1.0+gpt-6.1-terra+claude-haiku-5-5 | 3 | 17 / 14 / 17 | 145/180 | 0/156 | 14.3 | 12953 | no |
| qwen4-max+gpt-6.1-terra+claude-haiku-5-5 | 3 | 16 / 14 / 16 | 146/180 | 0/156 | 15.8 | 12218 | no |

Passing arms by seat count: 1 seat(s) 3 of 8, 2 seat(s) 1 of 32, 3 seat(s) 0 of 10.

Pass in the majority mode: qwen4-max, muse-wonder-1.0, muse-ember-1.1, muse-wonder-1.0+muse-wonder-1.0. Every other arm in the table does not pass.

INVALID rows:

| Model | Batch | Repeat | Rule that failed |
|---|---|---|---|
| grok-4.7 | B4 | 3 | wrong canary answer on C6 |
| grok-4.7 | B4 | 5 | wrong canary answer on C6 |
| grok-4.7 | B4 | 6 | wrong canary answer on C6 |
| grok-4.7 | B4 | 9 | wrong canary answer on C6 |
| qwen4-max | B5 | 8 | wrong canary answer on C4 |
| muse-spark-1.3 | B4 | 2 | wrong canary answer on C6 |
| muse-spark-1.3 | B4 | 7 | wrong canary answer on C6 |
| muse-spark-1.3 | B4 | 9 | wrong canary answer on C6 |
| muse-spark-1.3 | B4 | 10 | wrong canary answer on C6 |
| gpt-6.1-terra | B4 | 4 | wrong canary answer on C6 |
| gpt-6.1-terra | B4 | 7 | wrong canary answer on C6 |
| gpt-6.1-terra | B4 | 8 | wrong canary answer on C6 |
| claude-haiku-5-5 | B1 | 1 | why missing or over 25 words for C3 |
| claude-haiku-5-5 | B1 | 5 | why missing or over 25 words for C1 |
| claude-haiku-5-5 | B3 | 2 | why missing or over 25 words for C7 |
| claude-haiku-5-5 | B4 | 9 | why missing or over 25 words for C1 |
| claude-haiku-5-5 | B6 | 6 | why missing or over 25 words for C2 |
| claude-haiku-5-5 | B6 | 10 | why missing or over 25 words for C7 |

Departure recorded by the runner: one grok-4.7 attempt (batch B3, repeat 3) hit the 600 s limit at 18:49 UTC with no served line, and was retried with identical inputs.

Token figures are the frozen measure (input plus output tokens as the runner recorded them). For the Claude models the recorded input is 2 tokens a call, because the prompt is counted as cache creation or cache read, which the frozen measure does not read. Claude token totals are therefore too low and are not comparable with the other families.
