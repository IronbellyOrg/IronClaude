argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=13 of=32 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/t1-green-20261227T222138Z-887cd944.log sha256=887cd944f4bee557fe3af7d39d7aed9ec8264a7cda5af5547ffcfe0897f09247 bytes=2448 lines=32 redactions=0
@@ raw 20-32 sha256=fa7666426b443fe272d71ee36d2a78d2f1e6673c32c0d7cd1f4bd88e276fe609
=================================== FAILURES ===================================
__ test_the_call_layer_files_name_no_model_family_and_the_documents_name_them __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_step.py:158: in test_the_call_layer_files_name_no_model_family_and_the_documents_name_them
    assert {path: named(source(path)) for path in changed} == dict.fromkeys(changed, [])
E   AssertionError: assert {'ftd/calls.p....py': [], ...} == {'ftd/calls.p....py': [], ...}
E     
E     Omitting 8 identical items, use -vv to show
E     Differing items:
E     {'ftd/run.py': ['glm']} != {'ftd/run.py': []}
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_step.py::test_the_call_layer_files_name_no_model_family_and_the_documents_name_them
1 failed, 1348 passed in 64.65s (0:01:04)
