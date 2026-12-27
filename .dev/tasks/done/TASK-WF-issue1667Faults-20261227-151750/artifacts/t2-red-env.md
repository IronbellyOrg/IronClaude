argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py::test_the_environment_of_the_job -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=14 of=15 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Faults-20261227-151750/t2-red-env-20261227T153835Z-9135d721.log sha256=9135d7210758dc103ed4dce5383a1c52d053caaa16a6fc2185aa20fc1194bdcd bytes=970 lines=15 redactions=0
@@ raw 2-15 sha256=ef840bed46ac3f6af75bda5a97615ed0c0308132c4f6dd931df6cfe9e246185d
=================================== FAILURES ===================================
_______________________ test_the_environment_of_the_job ________________________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py:234: in test_the_environment_of_the_job
    assert {name: env.get(name) for name in expected} == expected
E   AssertionError: assert {'TMPDIR': '/...NE': '1', ...} == {'TMPDIR': '/...NE': '1', ...}
E     
E     Omitting 10 identical items, use -vv to show
E     Differing items:
E     {'BASH_DEFAULT_TIMEOUT_MS': None} != {'BASH_DEFAULT_TIMEOUT_MS': '7200000'}
E     {'BASH_MAX_TIMEOUT_MS': None} != {'BASH_MAX_TIMEOUT_MS': '7200000'}
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_sandbox.py::test_the_environment_of_the_job
1 failed in 1.91s
