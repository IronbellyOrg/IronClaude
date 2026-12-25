a174e774831aa3bf7ccff263458c1584cf44b915
family=allowed-files-incomplete
defect form: a handed-over work text leaves out a file its own done conditions need
search: grep -rn scan_content tests/review
before:
tests/review/test_review_handoff_safety.py:90 asserts the old scanner misses the token
coupled sites: .dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/scanner-followup-issue.md:50 (Step 3), .dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/scanner-followup-issue.md:54 (allowed files)
after: .dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/scanner-followup-issue.md:50 and .dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/scanner-followup-issue.md:54 name tests/review/test_review_handoff_safety.py
