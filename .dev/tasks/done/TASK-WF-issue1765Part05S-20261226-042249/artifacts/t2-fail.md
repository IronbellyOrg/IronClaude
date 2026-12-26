argv: uv run pytest -p no:cacheprovider -q tests/swarm/test_resume_crash_recovery.py -k status_line -rA
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=30 of=38 truncated=no
raw: .dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/t2-fail-20261226T045332Z-15611dcf.log sha256=15611dcf07ec49709650c0db1a87b1e5d5586f4fc7dc637eeda0700fa7ac5465 bytes=2971 lines=38 redactions=0
@@ raw 2-23 sha256=8437d91fdc4a2780dac83eeb45dcea7dc6d2b0e27edc58ab80ce58faef9df42e
=================================== FAILURES ===================================
_ test_resume_that_did_not_succeed_exits_non_zero_with_one_status_line[2-partial-3] _
tests/swarm/test_resume_crash_recovery.py:1428: in test_resume_that_did_not_succeed_exits_non_zero_with_one_status_line
    assert result.exit_code == code, result.output
E   AssertionError: swarm run --resume: job_id=lens-bare-review-fa785f51 workers=3 skipped=0 redispatched=3
E     
E   assert 0 == 3
E    +  where 0 = <Result okay>.exit_code
_ test_resume_that_did_not_succeed_exits_non_zero_with_one_status_line[1-failed-1] _
tests/swarm/test_resume_crash_recovery.py:1428: in test_resume_that_did_not_succeed_exits_non_zero_with_one_status_line
    assert result.exit_code == code, result.output
E   AssertionError: swarm run --resume: job_id=lens-bare-review-7e948e54 workers=3 skipped=0 redispatched=3
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
_ test_resume_that_did_not_succeed_exits_non_zero_with_one_status_line[0-failed-1] _
tests/swarm/test_resume_crash_recovery.py:1428: in test_resume_that_did_not_succeed_exits_non_zero_with_one_status_line
    assert result.exit_code == code, result.output
E   AssertionError: swarm run --resume: job_id=lens-bare-review-58efb929 workers=3 skipped=0 redispatched=3
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
@@ raw 31-38 sha256=5b78d066fb4aab3a6e4ad6687da9b3c9162c6cd1fe63fc40572e3c31fdba2395
=========================== short test summary info ============================
PASSED tests/swarm/test_resume_crash_recovery.py::test_resume_with_every_worker_succeeded_exits_0_without_a_status_line
PASSED tests/swarm/test_resume_crash_recovery.py::test_refused_resume_prints_no_status_line[missing]
PASSED tests/swarm/test_resume_crash_recovery.py::test_refused_resume_prints_no_status_line[mismatch]
FAILED tests/swarm/test_resume_crash_recovery.py::test_resume_that_did_not_succeed_exits_non_zero_with_one_status_line[2-partial-3]
FAILED tests/swarm/test_resume_crash_recovery.py::test_resume_that_did_not_succeed_exits_non_zero_with_one_status_line[1-failed-1]
FAILED tests/swarm/test_resume_crash_recovery.py::test_resume_that_did_not_succeed_exits_non_zero_with_one_status_line[0-failed-1]
3 failed, 3 passed, 122 deselected, 1 warning in 2.85s
