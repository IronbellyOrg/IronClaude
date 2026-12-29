# Task

Label an unparseable reply of undeclared length as `network` (fault 4)

Covers: REQ-1742001, REQ-1742002

In `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, function `post` (line 440): a reply with no `Content-Length` header and not sent in chunks is read until the connection closes, and Python's `http.client` raises nothing when it is cut off on the way, so the partial text fails to parse in `check_reply` (line 474) and the filing reads `bad_reply`. Inside `exchange`, after the body is read: when the reply declares no length and is not chunked, and the body is not valid JSON (catch `ValueError`, so a cut inside a multi-byte character counts too, review finding F2), raise `http.client.IncompleteRead(b"")`, which `_reason` (line 495) already turns into `network`. The exception carries no reply text. State the limit in a one-line comment there: for such a reply a cut-off and a complete but malformed body cannot be told apart, so both read as `network`; a reply that declares its length or is chunked keeps `bad_reply` for a malformed body.

Add a test in `tests/skills/test_issue_jev_trial.py` next to `test_a_reply_cut_off_partway_is_a_network_error` (line 567), built the same way with the stand-in server's raw-reply hook: send a status line and headers without `Content-Length` and without chunking, half of a JSON body, then close the connection. Add a second new test through the same hook (review finding F2): the same kind of reply, but with the whole valid body that `_good(request)` builds.

Constraints:
- Only two files change: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` and `tests/skills/test_issue_jev_trial.py`. The script stays standard library only. `TARGET = 20` is not changed (`tests/skills/test_decide_pipeline_suite.py` pins it).
- Never write a real secret or key value into a test, a comment or a report; tests use the placeholder key the test file already uses.
- Fix the root cause once in the shared function; keep the existing error handling and the existing status words that other tests pin.

Acceptance criteria:
- A reply of undeclared length that is cut off partway is recorded as `not_run` with reason `network`, and its text reaches no file.
