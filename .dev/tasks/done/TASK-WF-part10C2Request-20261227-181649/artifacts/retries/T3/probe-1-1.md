a8922b865883399e9a13fd4fc310e3e2140c2c5d
family=evidence-file,test-location
form: the passing-run file holds a failed run; arm B tests outside test_rows.py
before:
command: head -n 3 .dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/t3-green.md; grep -c disprove_row .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py
argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py:0
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:1
after:
command: head -n 3 .dev/tasks/to-do/TASK-WF-part10C2Request-20261227-181649/artifacts/t3-green.md; grep -c disprove_row .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py
argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 0
result: pass
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py:1
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:0
