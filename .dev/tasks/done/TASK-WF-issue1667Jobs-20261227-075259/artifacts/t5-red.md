argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=65 of=66 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Jobs-20261227-075259/t5-red-20261227T083105Z-1d09d25f.log sha256=1d09d25fafbac9d466c6ab0d0b8dc0b049e25359d171ea482093dcb38228d77c bytes=4523 lines=66 redactions=0
@@ raw 2-66 sha256=c38e00026efd4ad63bdb2306ad08e7f8eae34c258de7d7dd2fc9ac2c61f001bd
=================================== FAILURES ===================================
___________________ test_the_good_answer_is_judged_pass[J1] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:44: in test_the_good_answer_is_judged_pass
    assert (record["outcome"], record["reasons"]) == ("PASS", []), record
E   AssertionError: {'schema': 1, 'run_id': 'J1-C2-1-20261227T083048Z-ace6', 'arm': 'C2', 'job': 'J1', ...}
E   assert ('BROKEN', ['...idden-check']) == ('PASS', [])
E     
E     At index 0 diff: 'BROKEN' != 'PASS'
E     Use -v to get more diff
___________________ test_the_good_answer_is_judged_pass[J2] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:44: in test_the_good_answer_is_judged_pass
    assert (record["outcome"], record["reasons"]) == ("PASS", []), record
E   AssertionError: {'schema': 1, 'run_id': 'J2-C2-1-20261227T083051Z-6ed0', 'arm': 'C2', 'job': 'J2', ...}
E   assert ('BROKEN', ['...idden-check']) == ('PASS', [])
E     
E     At index 0 diff: 'BROKEN' != 'PASS'
E     Use -v to get more diff
___________________ test_the_good_answer_is_judged_pass[J3] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:44: in test_the_good_answer_is_judged_pass
    assert (record["outcome"], record["reasons"]) == ("PASS", []), record
E   AssertionError: {'schema': 1, 'run_id': 'J3-C2-1-20261227T083052Z-4a3a', 'arm': 'C2', 'job': 'J3', ...}
E   assert ('BROKEN', ['...idden-check']) == ('PASS', [])
E     
E     At index 0 diff: 'BROKEN' != 'PASS'
E     Use -v to get more diff
____________________ test_the_bad_answer_is_judged_fail[J1] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:55: in test_the_bad_answer_is_judged_fail
    assert (record["outcome"], record["reasons"]) == ("FAIL", ["hidden-check"]), record
E   AssertionError: {'schema': 1, 'run_id': 'J1-C2-1-20261227T083054Z-d05e', 'arm': 'C2', 'job': 'J1', ...}
E   assert ('BROKEN', ['...idden-check']) == ('FAIL', ['hidden-check'])
E     
E     At index 0 diff: 'BROKEN' != 'FAIL'
E     Use -v to get more diff
____________________ test_the_bad_answer_is_judged_fail[J2] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:55: in test_the_bad_answer_is_judged_fail
    assert (record["outcome"], record["reasons"]) == ("FAIL", ["hidden-check"]), record
E   AssertionError: {'schema': 1, 'run_id': 'J2-C2-1-20261227T083056Z-bb62', 'arm': 'C2', 'job': 'J2', ...}
E   assert ('BROKEN', ['...idden-check']) == ('FAIL', ['hidden-check'])
E     
E     At index 0 diff: 'BROKEN' != 'FAIL'
E     Use -v to get more diff
____________________ test_the_bad_answer_is_judged_fail[J3] ____________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:55: in test_the_bad_answer_is_judged_fail
    assert (record["outcome"], record["reasons"]) == ("FAIL", ["hidden-check"]), record
E   AssertionError: {'schema': 1, 'run_id': 'J3-C2-1-20261227T083058Z-c771', 'arm': 'C2', 'job': 'J3', ...}
E   assert ('BROKEN', ['...idden-check']) == ('FAIL', ['hidden-check'])
E     
E     At index 0 diff: 'BROKEN' != 'FAIL'
E     Use -v to get more diff
________________ test_a_patch_that_does_not_apply_is_not_a_pass ________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py:63: in test_a_patch_that_does_not_apply_is_not_a_pass
    assert steps[-1]["status"] == "failed"
E   AssertionError: assert 'step-failed' == 'failed'
E     
E     - failed
E     + step-failed
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_good_answer_is_judged_pass[J1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_good_answer_is_judged_pass[J2]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_good_answer_is_judged_pass[J3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_bad_answer_is_judged_fail[J1]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_bad_answer_is_judged_fail[J2]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_the_bad_answer_is_judged_fail[J3]
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_known_good.py::test_a_patch_that_does_not_apply_is_not_a_pass
7 failed in 17.56s
