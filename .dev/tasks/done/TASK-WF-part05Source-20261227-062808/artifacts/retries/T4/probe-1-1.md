db797f1b22bf56946d37c6ae4300a4e86ddb18a6

family=line-split
form: a line number from git used on lines that were split at more than newlines
search: grep -n -F splitlines .dev/eval-workspaces/exp-subtract-first/sides.py
before: read_lines is the one place that pairs split lines with git's line numbers
coupled: none

family=limit-test
form: a test case whose expected value holds whether or not the rule it names works
search: grep -n -F "a limit" .dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
before: 2 ids
coupled: none

family=not-seen-red
form: a test that never failed
search: grep -c -F test_a_broken_line_carries_none .dev/tasks/to-do/TASK-WF-part05Source-20261227-062808/artifacts/t4-red.md
before: 0
coupled: none
