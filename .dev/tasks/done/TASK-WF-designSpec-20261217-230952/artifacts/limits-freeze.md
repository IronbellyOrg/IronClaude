# Threshold freeze (Task 27)

Source of the figures: `.dev/issues/1298/coverage/summary.md` (the slice 0 review of 50 frozen session logs; a private working file, never staged). Only counts are quoted here.

## The three constants

`LIMITS` in `src/superclaude/cli/sweep/ask_format.py` (line 42):

| Constant | Check | Old value | New value | Reason |
|---|---|---|---|---|
| `T1_words` | T1: the question has fewer than this many words | 3 | 3 | unchanged |
| `T4_effect_words` | T4: an option effect has fewer than this many words | 3 | 3 | unchanged |
| `T7_context_chars` | T7: the Context line is empty or longer than this many characters | 600 | 600 | unchanged |

Reason for keeping all three: the review measured the sweep's reports of asks, the heuristic and the plain-words flag (T8); it did not measure how long a question, an option effect or a Context line is, because the 50 logs predate the ask block and hold no `Context` or option-effect fields to measure. The review therefore gives no evidence for a different value, and the three stay the estimates of the design (design section 4, decision 7). `ask_format.py` is not edited by this task, so the tests of Task 6 and Task 24 need no change.

## Figures from the summary

- Heuristic (the unmarked-ask heuristic of the hook): 16 hits among 2,915 final messages without a marker; 12 of the 16 are labelled asks, so precision is 12/16 = 0.75 (summary section 5). Recall is 12 of 129 unmarked asks = 0.09.
- Promotion bar: the heuristic may be proposed for blocking only at precision 0.8 or more. The measured 0.75 does not meet it, and this work never blocks on the heuristic: it only writes a `heuristic` log line.
- T8 flag share (internal code without a plain explanation): 87 of 233 real asks flagged = 0.37 (marker, selection and dispatch asks 47 of 95 = 0.49; unmarked-chat asks 31 of 129 = 0.24; file asks 9 of 9). The rule uses the pattern and the 60-character window of the design (summary section 6).
- Hook cost target: 50 ms for the shell filter. This is an estimate of the design and was not measured here.

No value was changed after the review without a recorded reason (none was changed).
