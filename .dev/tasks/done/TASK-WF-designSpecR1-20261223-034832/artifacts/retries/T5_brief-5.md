pick: refactor of advice-4-b.md; runner-up: none; reason: escalation 3
## Task 5: Add the per-kind summarizers
Acceptance criteria:
- `tests/evidence/test_summarize_pytest.py`, `test_summarize_lint.py`, `test_summarize_command.py`, `test_summarize_diff.py` and `test_summarize_prompt.py` generate fixtures at test time (for example a 10,000-line verbose pytest log with two failures) and assert the cap, verbatim `@@ raw` ranges, the result line, determinism, and that the header SHA-256 equals the spool bytes.
- A CRLF line has its CR dropped and a lone CR becomes the two characters `\r`, shown by one test case for each input; the summary ends with exactly one line feed.
- A saved prompt with an elided diff slot keeps every template line outside the slots unchanged.
- Tests over generated fixtures show an exit-zero run with failing output is not `pass`, unrecognized output is not `pass`, and an incomplete or interrupted diagnostic is rejected as launch-success evidence.
- `tests/evidence/test_summarize_review.py` and `tests/evidence/test_summarize_transcript.py` generate one fixture each: the review report stays whole within the cap with its verdict and every `path:line` finding, and the transcript summary keeps the first and last 30 lines, every `error`, `FAIL` or `refused` line and the result line.
- The summarizers stream their input: a generated 50 MB raw log is summarized with at most 64 MiB of memory, the measured peak is recorded in `./artifacts/`, and a runner that exceeds the bound stops the task with a report instead of loosening it.
- A new kind is added by one function and one registry row with no change to any other module, shown by a test that registers a fake kind.
Steps:
1. Restore the nine files with `git show b6000f332b4d16b5c2abe58b1d0de78506846b4c:<path>`: `src/superclaude/cli/evidence/summarize.py`, `tests/evidence/conftest.py`, and `tests/evidence/test_summarize_{command,diff,lint,never_pass,prompt,pytest,review,transcript}.py`. This keeps what attempt 4 got right: a kind only marks line numbers, one function re-reads the raw copy and chooses, every left-out count comes from the marked sets, and a lint location line travels with its rule line.
2. In `summarize.py`, remove terminal colour codes once, in the shared reader `_lines`, from the text every kind matches on. Delete the pytest summarizer's own stripping. The lines copied into a summary still come from the raw copy, byte for byte.
3. Look through every other match in `summarize.py` for a pattern applied to text that still holds colour codes, and fix it at the shared reader rather than in the kind.
4. Add one test per marking kind (`lint`, `command`, `transcript`, `review`, `diff`, `pytest`) that feeds the same input with and without colour codes and asserts the same result and the same kept line numbers. For `lint` use Ruff's full format with a coloured rule line and a coloured location line. For `pytest` colour the section titles, the `FAILED` lines and the result line.
5. In the same parametrized way, run each of those kinds over one failing input with: CRLF line ends, no final line feed, one line over 200,000 bytes, and more failing lines than fit. Assert the result is never `pass` and that at least one failing line with its location is kept. Fix any defect this shows.
6. Keep the test check of `conftest.py` that proves kept plus cut plus left-out failures equals the raw line count for every capture.
7. Run `uv run pytest tests/evidence -q -p no:cacheprovider` and `uv run ruff check src/superclaude/cli/evidence tests/evidence`. Write `./artifacts/t5-memory.md` anew with the peak of every shape in the suite, and measure once, outside the suite, 50 MB of `x` lines for `command`, `review` and `pytest`. If any peak is over 65536 KiB, stop and report.
lessons from A4:
- F4.3 (review-4.md:27): stripping colour codes was left to each kind, so the lint patterns saw them and kept no rule or location line. Steps 2 to 4 strip once in the shared reader and test every kind with colour.
differs-by: colour codes are removed once in the shared reader, so every kind matches on plain text, and every marking kind is tested with the same awkward inputs.
