d7a2678fe0d9a162d420bd1c5bd863aabac91c52
family: pr-notes-missing
defect form: an acceptance criterion requires the list of changed existing tests in ./artifacts/pr-notes.md (an empty list must say so), and the file does not exist
command: grep -n -e 'Existing tests changed under Task' .dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/pr-notes.md
before:
grep: .dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/pr-notes.md: No such file or directory
coupled sites: Task 7 and Task 8 write into the same file (Task 8 completes it and must keep the Task 6 line); no product or test file is coupled
after:
7:Existing tests changed under Task 6: none. The Task 6 diff only appends new tests to `tests/swarm/test_openai_compat.py`, `tests/swarm/test_model_pool_guard.py` and `tests/swarm/test_resume_context.py`; the pass run `./artifacts/t6-pass.log` (246 passed, 1 skipped) needed no change to a test that was there before.
