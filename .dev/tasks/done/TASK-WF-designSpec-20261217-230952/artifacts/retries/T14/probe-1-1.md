b85c1aed3839d8baefdeabbba87719101c76b9aa
Probe for the failing review r1-1 (review-1.md); written before the fix pass.

family allowed-list-gap
defect form: a changed path that the allowed list of Task 29 does not name (the whole-file digest pin of the launch prompt had to follow the Task 14 edit)
command: grep -n -F -e "test_issue_protocol" .dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/TASK-WF-designSpec-20261217-230952.md
before: no hit (the plan names `tests/skills/test_worker_contract.py` and `tests/skills/test_launch_prompt_handoff.py` but not `tests/skills/test_issue_protocol.py`); the changed path sits at tests/skills/test_issue_protocol.py:2547-2551
coupled sites: the Task 29 allowed list (plan lines 364-398), the commit plan of Task 30, and artifacts/allowed-list-differences.md
