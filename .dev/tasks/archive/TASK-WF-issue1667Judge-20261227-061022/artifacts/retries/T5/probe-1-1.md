415c3f0d7db3838d9d3f99e3b8385ce165c4ab47

## missing-example, unknown-shown-as-known, false-null-reason
- defect form: the record of a run with no run.json states a value or a cause it cannot know, and no saved example shows that run
- search: grep -n -F "missing" .dev/eval-workspaces/exp-autonomy-suite/judge.py
- before: judge.py:494, judge.py:495, judge.py:532, judge.py:543
- coupled: nulls for served, grader_model, freeze, seconds, tokens, invalid_grader_replies; review_failed; tests/test_judge_broken.py

## unread-counted-zero
- defect form: a file that cannot be read is counted as holding nothing
- search: grep -n -F "_records(file)" .dev/eval-workspaces/exp-autonomy-suite/judge.py
- before: judge.py:431
- coupled: invalid_grader_replies in the record
