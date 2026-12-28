# Task

Print the filing's place, never `skipped`, once it is counted (fault 2)

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `start` (line 974) and its caller `_start` (line 1006): today an error raised after the record was made is re-raised at line 994 and `_start` prints `skipped`, although the filing took one of the 20 places; the same happens for an error in the lines that build the status line after the requests went out (lines 997 to 1003). Change `start` so that from the moment `create_record` returned `counted` it always returns a line that starts with `filing <position> of 20`: an error in `_fill_and_send` is recorded as today (`not_sent("error_<class name>")`, with the save itself guarded) and becomes the reason shown as `; this one not run: error_<class name>`; an error while counting the not-run filings or writing the report adds `; count unavailable: error_<class name>` instead of raising. The error's message is never printed, only its class name, as everywhere else in the script. `skipped` remains only for a filing that takes no place: another repository, no joined rulings, a busy lock in `create_record`, another project's issue list, or an error before the record exists.

Change `test_an_error_after_the_record_leaves_it_not_run` in `tests/skills/test_issue_jev_trial.py` (line 1053), which expects `skipped` today, to expect `filing 1 of 20, 1 not run; this one not run: error_JSONDecodeError` and keep its other assertions. Add a second test with the fixtures `armed` and `fake`: let the filing send normally, make `jev.read_records` raise after `_fill_and_send` returned (monkeypatch), and check the line.

Constraints:
- Never run the `arm`, `start`, `send` or `report` command of the script against the real trial folder (`.dev/issues/1728/jev-trial/` of the main checkout), and make no call to the Jev service. Tests use pytest temporary folders and the local stand-in server that the test file already has (`Fake`, fixture `fake`).
- Only two files change: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` and `tests/skills/test_issue_jev_trial.py`. The script stays standard library only. `TARGET = 20` is not changed (`tests/skills/test_decide_pipeline_suite.py` pins it).
- Never write a real secret or key value into a test, a comment or a report; tests use the placeholder key the test file already uses.
- Fix the root cause once in the shared function; keep the existing error handling and the existing status words that other tests pin.

Acceptance criteria:
- An error after the record is made and before sending prints `filing 1 of 20, 1 not run; this one not run: error_JSONDecodeError`, exit code 0, and the record reads `not_run` with that reason and `requests_sent` 0.
- An error after the requests went out prints a line that starts with `filing 1 of 20` and contains `count unavailable: error_`, exit code 0, and the stand-in server received the requests.
