415c3f0d7db3838d9d3f99e3b8385ce165c4ab47

## bad-name-crashes, no-red-record
- defect form: a name a session wrote reaches a file read that raises an error the handler does not catch
- search: grep -n -F "read_bytes" .dev/eval-workspaces/exp-autonomy-suite/judge.py
- before: judge.py:425
- coupled: invalid_grader_replies in the record; tests/test_judge_broken.py; the saved failing run under artifacts/
