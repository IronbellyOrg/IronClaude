argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_job_of_a_frozen_suite_uses_the_frozen_commit .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_the_record_of_a_clean_run_holds_every_field .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py::test_clean_folder_passes_with_every_field -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=34 of=35 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t2-red2-20261227T174512Z-38b2eeb1.log sha256=38b2eeb13acd2301982d5f061f845433a4a0a4039523cb5508b69ac79a9fb721 bytes=2247 lines=35 redactions=0
@@ raw 2-35 sha256=76885019558e5311ecf36c00ea9c6ab5533e98af617c9dde709610e830ac27b3
=================================== FAILURES ===================================
_____________ test_a_job_of_a_frozen_suite_uses_the_frozen_commit ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:142: in test_a_job_of_a_frozen_suite_uses_the_frozen_commit
    assert run.main(["job", "--job", "J1"]) == 0 and given == [commit]
E   AssertionError: assert (0 == 0 and ['375adf45e24...9d27ca844eee'] == ['fffffffffff...ffffffffffff']
E    +  where 0 = <function main at 0x7979af7c9260>(['job', '--job', 'J1'])
E    +    where <function main at 0x7979af7c9260> = run.main
E     
E     At index 0 diff: '375adf45e2461fd837d840637d9c9d27ca844eee' != 'ffffffffffffffffffffffffffffffffffffffff'
E     Use -v to get more diff)
----------------------------- Captured stdout call -----------------------------
/tmp/pytest-of-coder/pytest-4933/test_a_job_of_a_frozen_suite_u0
_______________ test_the_record_of_a_clean_run_holds_every_field _______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:297: in test_the_record_of_a_clean_run_holds_every_field
    assert FIELDS <= set(record)
E   AssertionError: assert {'arm', 'atte..., 'live', ...} <= {'arm', 'atte...', 'job', ...}
E     
E     Extra items in the left set:
E     'seeded'
__________________ test_clean_folder_passes_with_every_field ___________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py:50: in test_clean_folder_passes_with_every_field
    assert set(record) == FIELDS
E   AssertionError: assert {'arm', 'atte...'freeze', ...} == {'arm', 'atte...'freeze', ...}
E     
E     Extra items in the right set:
E     'live'
E     'parallel'
E     'seeded'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py::test_a_job_of_a_frozen_suite_uses_the_frozen_commit
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py::test_the_record_of_a_clean_run_holds_every_field
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_record.py::test_clean_folder_passes_with_every_field
3 failed in 3.20s
