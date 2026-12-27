# Task 5, second attempt: the tests failing first

## Against the first-attempt judge.py (tree 213eac33)
```
                   "grader_model", "invalid_grader_replies", "review_failed")  # fmt: skip
FAILED tests/test_judge_broken.py::test_no_run_json_takes_the_run_id - Assert...
FAILED tests/test_judge_broken.py::test_an_unreadable_review_report_gives_no_count
2 failed, 17 deselected in 1.28s
```

## The name test against judge.py before this repair
```
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_a_report_name_no_file_can_have_gives_no_count[a\\0b]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_broken.py::test_a_report_name_no_file_can_have_gives_no_count[a\\ud800]
2 failed, 17 deselected in 1.03s
```
