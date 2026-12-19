65e40644763515adc311d68252d0882a097ae8f6
Implementer claims (not evidence). Attempt A2 = the fix pass after the A1 review.
1. Built: the fixture `tests/sweep/fixtures/ask-format-coverage.jsonl` (header plus 16 examples, written by hand in the shapes of the slice 0 logs) and replay tests at the end of `tests/sweep/test_asks.py`.
2. Why: the task asks for a replay of every observed form, a fixture scan, and a named failed criterion for each observed form with no detector.
3. A2 fix pass: the field-dropped test now edits the records only; the two derived file examples were given the form the logs held (no `ask_format: 1` line); the opt-in forms became synthetic examples; the test treats any example holding `ask_format` as synthetic.
4. Believed met: T22.AC1 (replay passes for every example; a dropped field fails), T22.AC2 (scan test; synthetic examples labelled), T22.AC3 (failed criteria named for unmarked-chat and unannounced-write).
5. Known weakness the A2 review found: announced-file-ask was observed with 2 of 3 asks undetected, but only its marker-caught shape is in the fixture, so that undetected shape is not named as a failed criterion.
