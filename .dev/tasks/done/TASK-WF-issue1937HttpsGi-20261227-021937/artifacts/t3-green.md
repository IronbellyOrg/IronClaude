argv: uv run pytest tests/skills/test_workflow_remediation.py -q -p no:cacheprovider --tb=short
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=23 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/t3-green-20261227T030333Z-5fcf8ee5.log sha256=5fcf8ee50f7ce662d4edc9c5bc06fd8037d27e9bb78b2ec8a03bede86770a6ba bytes=1928 lines=23 redactions=0
@@ raw 7-14 sha256=bff823a6f1b3c00dd1bf1477e59c9abe823d1485d316d9711bdab5cc204ab811
=================================== FAILURES ===================================
__________ test_mark_medium_unreadable_alone_and_with_every_other_key __________
tests/skills/test_workflow_remediation.py:2991: in test_mark_medium_unreadable_alone_and_with_every_other_key
    assert keys.count(key) == 1, key
E   AssertionError: reviewed_plan_sha256
E   assert 0 == 1
E    +  where 0 = <built-in method count of list object at 0x7318e1f91c00>('reviewed_plan_sha256')
E    +    where <built-in method count of list object at 0x7318e1f91c00> = ['contract_version', 'status', 'slug', 'plan_path', 'source_path', 'unresolved', ...].count
@@ raw 21-23 sha256=0c1e6fe9de9e6fbe50cbdc21e2471ed58f13857e293add9476cefce5eabd20c6
=========================== short test summary info ============================
FAILED tests/skills/test_workflow_remediation.py::test_mark_medium_unreadable_alone_and_with_every_other_key
1 failed, 382 passed, 1 warning in 14.22s
