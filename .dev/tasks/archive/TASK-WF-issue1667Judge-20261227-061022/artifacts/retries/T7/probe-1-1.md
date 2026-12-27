58faef13af88d007185ec44ea1b5c20f4d8e9fa9

## timing-evidence, reason-scan
- defect form: a criterion about all judge tests or all reasons is shown for only a part of them
- search: grep -n -F "fullmatch" .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py
- before: test_judge_examples.py:47
- coupled: judge.py:400 builds the limit names from parts; artifacts/t7-test.md
after: reason_words reads hyphenated strings and every string a function adds to or writes in a set
