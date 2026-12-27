argv: uv run pytest tests/skills/test_workflow_remediation.py -q -p no:cacheprovider --tb=line -k 'medium_unreadable or mark_records'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=96 of=103 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/t3-red-20261227T030251Z-5203174c.log sha256=5203174c0b07ce5d830e40e5abddbdd408a14db3384680d46f0ea7ae9e9735c9 bytes=9750 lines=103 redactions=0
@@ raw 2-82 sha256=65d9362e10fbf0e3a19c0a349dc2fbfcce01e376170205f744c3ef435ffec8f1
=================================== FAILURES ===================================
E   AssertionError: usage: remediate.py [-h]
                          {route,reserve,prepare,archive,place,restore,mark,release,medium-ids,complexity,gate}
                          ...
      remediate.py: error: unrecognized arguments: --medium-unreadable 3
      
    assert 2 == 0
     +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1666/.venv/bin/python', '/home/coder/workspa...m-ids,complexity,gate}\n                    ...\nremediate.py: error: unrecognized arguments: --medium-unreadable 3\n').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:634: AssertionError: usage: remediate.py [-h]
E   AssertionError: usage: remediate.py [-h]
                          {route,reserve,prepare,archive,place,restore,mark,release,medium-ids,complexity,gate}
                          ...
      remediate.py: error: unrecognized arguments: --reviews-only
      
    assert 2 == 0
     +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1666/.venv/bin/python', '/home/coder/workspa...e,medium-ids,complexity,gate}\n                    ...\nremediate.py: error: unrecognized arguments: --reviews-only\n').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:634: AssertionError: usage: remediate.py [-h]
E   AssertionError: usage: remediate.py [-h]
                          {route,reserve,prepare,archive,place,restore,mark,release,medium-ids,complexity,gate}
                          ...
      remediate.py: error: unrecognized arguments: --medium-unreadable 2
      
    assert 2 == 0
     +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1666/.venv/bin/python', '/home/coder/workspa...m-ids,complexity,gate}\n                    ...\nremediate.py: error: unrecognized arguments: --medium-unreadable 2\n').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:634: AssertionError: usage: remediate.py [-h]
E   AssertionError: usage: remediate.py [-h]
                          {route,reserve,prepare,archive,place,restore,mark,release,medium-ids,complexity,gate}
                          ...
      remediate.py: error: unrecognized arguments: --medium-unreadable 1
      
    assert 2 == 0
     +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1666/.venv/bin/python', '/home/coder/workspa...m-ids,complexity,gate}\n                    ...\nremediate.py: error: unrecognized arguments: --medium-unreadable 1\n').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:634: AssertionError: usage: remediate.py [-h]
E   AssertionError: usage: remediate.py [-h]
                          {route,reserve,prepare,archive,place,restore,mark,release,medium-ids,complexity,gate}
                          ...
      remediate.py: error: unrecognized arguments: --medium-unreadable 1
      
    assert 2 == 0
     +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1666/.venv/bin/python', '/home/coder/workspa...m-ids,complexity,gate}\n                    ...\nremediate.py: error: unrecognized arguments: --medium-unreadable 1\n').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:634: AssertionError: usage: remediate.py [-h]
E   AssertionError: usage: remediate.py [-h]
                          {route,reserve,prepare,archive,place,restore,mark,release,medium-ids,complexity,gate}
                          ...
      remediate.py: error: unrecognized arguments: --medium-unreadable 1
      
    assert 2 == 0
     +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1666/.venv/bin/python', '/home/coder/workspa...m-ids,complexity,gate}\n                    ...\nremediate.py: error: unrecognized arguments: --medium-unreadable 1\n').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:634: AssertionError: usage: remediate.py [-h]
E   TypeError: mark() got an unexpected keyword argument 'medium_unreadable'
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:2958: TypeError: mark() got an unexpected keyword argument 'medium_unreadable'
E   TypeError: mark() got an unexpected keyword argument 'medium_unreadable'
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:2958: TypeError: mark() got an unexpected keyword argument 'medium_unreadable'
E   TypeError: mark() got an unexpected keyword argument 'medium_unreadable'
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:2958: TypeError: mark() got an unexpected keyword argument 'medium_unreadable'
E   AssertionError: usage: remediate.py [-h]
                          {route,reserve,prepare,archive,place,restore,mark,release,medium-ids,complexity,gate}
                          ...
      remediate.py: error: unrecognized arguments: --medium-unreadable 2
      
    assert 2 == 0
     +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1666/.venv/bin/python', '/home/coder/workspa...m-ids,complexity,gate}\n                    ...\nremediate.py: error: unrecognized arguments: --medium-unreadable 2\n').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:634: AssertionError: usage: remediate.py [-h]
E   AssertionError: usage: remediate.py [-h]
                          {route,reserve,prepare,archive,place,restore,mark,release,medium-ids,complexity,gate}
                          ...
      remediate.py: error: unrecognized arguments: --medium-unreadable 0
      
    assert 2 == 0
     +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1666/.venv/bin/python', '/home/coder/workspa...m-ids,complexity,gate}\n                    ...\nremediate.py: error: unrecognized arguments: --medium-unreadable 0\n').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:634: AssertionError: usage: remediate.py [-h]
E   AssertionError: usage: remediate.py [-h]
                          {route,reserve,prepare,archive,place,restore,mark,release,medium-ids,complexity,gate}
                          ...
      remediate.py: error: unrecognized arguments: --medium-unreadable 2
      
    assert 2 == 0
     +  where 2 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1666/.venv/bin/python', '/home/coder/workspa...m-ids,complexity,gate}\n                    ...\nremediate.py: error: unrecognized arguments: --medium-unreadable 2\n').returncode
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:634: AssertionError: usage: remediate.py [-h]
E   TypeError: mark() got an unexpected keyword argument 'medium_unreadable'
/home/coder/workspaces/worktrees/IronClaude/issue-1666/tests/skills/test_workflow_remediation.py:3028: TypeError: mark() got an unexpected keyword argument 'medium_unreadable'
@@ raw 89-103 sha256=c2b5dff658a09af466f6fa1fda1c57761ce4227fb6b4ca72ecdbe818beb9b8b1
=========================== short test summary info ============================
FAILED tests/skills/test_workflow_remediation.py::test_mark_medium_unreadable_writes_the_count_and_the_item_once
FAILED tests/skills/test_workflow_remediation.py::test_mark_records_what_the_final_review_after_a_medium_pass_could_not_read
FAILED tests/skills/test_workflow_remediation.py::test_mark_records_the_count_when_no_medium_finding_is_readable
FAILED tests/skills/test_workflow_remediation.py::test_mark_records_the_unreadable_count_of_each_report_shape[no-block]
FAILED tests/skills/test_workflow_remediation.py::test_mark_records_the_unreadable_count_of_each_report_shape[open-fence]
FAILED tests/skills/test_workflow_remediation.py::test_mark_records_the_unreadable_count_of_each_report_shape[bad-line]
FAILED tests/skills/test_workflow_remediation.py::test_mark_medium_unreadable_adds_the_item_to_each_unresolved_shape[]
FAILED tests/skills/test_workflow_remediation.py::test_mark_medium_unreadable_adds_the_item_to_each_unresolved_shape[unresolved: []\n]
FAILED tests/skills/test_workflow_remediation.py::test_mark_medium_unreadable_adds_the_item_to_each_unresolved_shape[unresolved:\n  - "an older item"\n]
FAILED tests/skills/test_workflow_remediation.py::test_mark_medium_unreadable_alone_and_with_every_other_key
FAILED tests/skills/test_workflow_remediation.py::test_mark_medium_unreadable_zero_adds_no_item_and_bad_values_are_refused
FAILED tests/skills/test_workflow_remediation.py::test_mark_medium_unreadable_without_a_contract_creates_the_minimal_one
FAILED tests/skills/test_workflow_remediation.py::test_mark_without_the_option_leaves_medium_unreadable_alone
13 failed, 1 passed, 369 deselected, 1 warning in 1.90s
