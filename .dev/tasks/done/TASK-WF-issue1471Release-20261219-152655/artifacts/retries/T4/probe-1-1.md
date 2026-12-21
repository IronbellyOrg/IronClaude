3095cfc8e6c3e38b803ec9542bf026fe5587bd03
## family assignee-word-left
defect: the word assignee is still in the test files other than the --no-assign flag and the one new test
cmd: grep -n -i -e assignee tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_templates.py tests/skills/release_testing_fakes.py
before: (14 hits listed in the review)
after:
tests/skills/test_release_testing_file_tests.py:808:    for flag in ("--team", "--assignees"):
