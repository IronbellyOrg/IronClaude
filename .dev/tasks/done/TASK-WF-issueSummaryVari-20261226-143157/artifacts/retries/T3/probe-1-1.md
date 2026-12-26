66f12ff1daaeb8593f2ebddf12d5a8e347c9341c

family: test-value-not-generated
defect form: a new Task 3 test uses a fixed literal where the task asks for a value generated at test time
command: grep -n -F "plain-looking-value" tests/review/test_review_handoff_accept.py tests/review/test_review_handoff_cmd.py tests/review/test_review_handoff_eval_runner.py tests/review/test_review_handoff_publish.py tests/review/test_review_handoff_intake.py
before:
tests/review/test_review_handoff_intake.py:390:    value = "plain-looking-value"
tests/review/test_review_handoff_intake.py:398:    value = "plain-looking-value"
coupled sites: none. Line 390 is the older test's fixture, written by Task 1 as the plan's Task 1 states it (present in the start snapshot); it stays. Only line 398 is the defect.
after:
tests/review/test_review_handoff_intake.py:390:    value = "plain-looking-value"

family: artifact-wording
defect form: a sentence of the caller table's header states a wrong number of added lines
command: grep -n -E "lines? (was|were) added" .dev/tasks/to-do/TASK-WF-issueSummaryVari-20261226-143157/artifacts/t3-callers.md
before:
3:Line numbers are those of the checkout after Task 3 (two lines were added above line 669 of `publish.py` and one above line 580 of `handoff_cmd.py`; ...
coupled sites: none. The rows of the table already give the right line numbers (670 and 581).
after:
3:Line numbers are those of the checkout after Task 3 (one line was added above line 669 of `publish.py` and one above line 580 of `handoff_cmd.py`; ...
