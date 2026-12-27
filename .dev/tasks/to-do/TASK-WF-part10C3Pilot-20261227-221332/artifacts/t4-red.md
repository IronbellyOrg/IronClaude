argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_step.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=13 of=14 truncated=no
raw: .dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/t4-red-20261227T225638Z-fabf0894.log sha256=fabf08946783ea08a761c77fb3bfd9016c2df1c854c3877a3c5a5836d7516c32 bytes=1014 lines=14 redactions=0
@@ raw 2-14 sha256=ad35ec315432778ce5dc54967cf423345416d471e26bd2edc9a9d96a0890efa8
=================================== FAILURES ===================================
__ test_the_call_layer_files_name_no_model_family_and_the_documents_name_them __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run_step.py:158: in test_the_call_layer_files_name_no_model_family_and_the_documents_name_them
    assert {path: named(source(path)) for path in changed} == dict.fromkeys(changed, [])
E   AssertionError: assert {'ftd/calls.p....py': [], ...} == {'ftd/calls.p....py': [], ...}
E     
E     Omitting 11 identical items, use -vv to show
E     Differing items:
E     {'tests/test_pilot.py': ['glm']} != {'tests/test_pilot.py': []}
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run_step.py::test_the_call_layer_files_name_no_model_family_and_the_documents_name_them
1 failed, 26 passed in 2.62s
