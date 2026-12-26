Implementer claims for attempt 2 of Task 8 (not verified by the writer of this file):
- Built: score._write (the one writer: masked text to a part file, renamed only after a clean scan), write_rows, read_rows, _blocks and write_result in score.py, and 12 new tests in test_score.py.
- Why this way: every number of result.md is built once as a list of blocks, and result.json holds the same blocks, so the two files cannot differ.
- Attempt 1 failed on F1.1 (a carriage return in a value did not come back from a rows file). The fix pass changed score.py lines 164, 179 and 199 and one test value.
- What went wrong in attempt 2: the fix pass edited score.py, test_score.py, codegraph.md, t8-green.md, t8-lint.md and t8-scope.md after the last `git add`, and did not stage them again before the review. The index therefore still held the code of attempt 1 (finding F2.1, on AC14 and AC16).
- Believed met: AC1 to AC13 and AC15, as the second review marks them. AC14 and AC16 are about what is staged and are not met until both places are staged again and the staged evidence check is run again.
- The working tree itself holds the fixed code; 302 tests pass and the lint is clean on it (extras-2.md, extras-2-2.md).
