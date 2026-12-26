31f5e9a0e5dbfc783ee4cb5466459bdeb6082dd5
family: reader-line-not-refused (F1.1, F1.2)
defect form: a line of a session file that is not valid JSON (a blank line, or bytes that are not UTF-8) does not raise UsageError with the file name and line number.
command: grep -n -E -e 'strip\(\)|open\(|json\.loads|records\(' -- .dev/eval-workspaces/exp-cost-recording/expcost/sessions.py .dev/eval-workspaces/exp-cost-recording/expcost/survey.py .dev/eval-workspaces/exp-cost-recording/tests/test_replies.py
before:
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:33:def records(path):
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:36:    with open(path, encoding="utf-8") as handle:
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:38:            if not line.strip():
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:41:                record = json.loads(line)
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:85:    for number, record in records(path):
.dev/eval-workspaces/exp-cost-recording/expcost/survey.py:70:        with path.open(encoding="utf-8", errors="replace") as handle:
.dev/eval-workspaces/exp-cost-recording/expcost/survey.py:72:                if not line.strip():
.dev/eval-workspaces/exp-cost-recording/expcost/survey.py:75:                    record = json.loads(line)
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:46:    with path.open("a") as handle:
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:96:        list(sessions.records(path))
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:104:        list(sessions.records(path))
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:111:    assert [n for n, _ in sessions.records(path)] == list(range(1, len(sessions.KNOWN_TYPES) + 1))
coupled sites: sessions.py:36-41 is the one place every reader function reads lines (replies goes through records at line 85), so the fix is made there once. survey.py:70-75 is the survey's own counting loop: it counts lines that are not valid JSON instead of raising; its blank-line skip at line 72 hides blank lines from that count, so the skip is removed there too and a blank line counts as not valid JSON. tests/test_replies.py gains the tests for a blank line and for bytes that are not UTF-8.
after:
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:33:def records(path):
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:36:    with open(path, "rb") as handle:
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:39:                record = json.loads(line.decode("utf-8"))
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:83:    for number, record in records(path):
.dev/eval-workspaces/exp-cost-recording/expcost/survey.py:70:        with path.open(encoding="utf-8", errors="replace") as handle:
.dev/eval-workspaces/exp-cost-recording/expcost/survey.py:73:                    record = json.loads(line)
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:46:    with path.open("a") as handle:
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:96:        list(sessions.records(path))
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:104:        list(sessions.records(path))
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:112:        list(sessions.records(path))
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:119:    assert [n for n, _ in sessions.records(path)] == list(range(1, len(sessions.KNOWN_TYPES) + 1))
