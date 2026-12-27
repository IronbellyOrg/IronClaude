argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=42 of=44 truncated=no
raw: .dev/evidence/TASK-WF-part05Request-20261227-150617/after-final-red-20261227T154129Z-f528c494.log sha256=f528c494e21d372c00fa70ed31eecba2500d89af0e5f51ac5bb5d10c8d79b349 bytes=2915 lines=44 redactions=0
@@ raw 3-44 sha256=0757de7906563bf084b932c49658a1cf9b9ea0676fa7a0eff138d0f492131c91
=================================== FAILURES ===================================
_ test_a_folder_that_cannot_be_read_is_named_and_not_skipped[cases/scored/closed] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:208: in test_a_folder_that_cannot_be_read_is_named_and_not_skipped
    failed(tree, root_hash, name)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:68: in failed
    assert tree.verify(root_hash, study) == {
E   AssertionError: assert {'passed': Tr...290194629c87'} == {'passed': Fa...290194629c87'}
E     
E     Omitting 2 identical items, use -vv to show
E     Differing items:
E     {'passed': True} != {'passed': False}
E     {'first_differing_file': None} != {'first_differing_file': 'exp/cases/scored/closed'}
E     Use -v to get more diff
__ test_a_folder_that_cannot_be_read_is_named_and_not_skipped[prompts/closed] __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:208: in test_a_folder_that_cannot_be_read_is_named_and_not_skipped
    failed(tree, root_hash, name)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:68: in failed
    assert tree.verify(root_hash, study) == {
E   AssertionError: assert {'passed': Tr...290194629c87'} == {'passed': Fa...290194629c87'}
E     
E     Omitting 2 identical items, use -vv to show
E     Differing items:
E     {'passed': True} != {'passed': False}
E     {'first_differing_file': None} != {'first_differing_file': 'exp/prompts/closed'}
E     Use -v to get more diff
____ test_a_folder_that_cannot_be_read_is_named_and_not_skipped[ftd/closed] ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:208: in test_a_folder_that_cannot_be_read_is_named_and_not_skipped
    failed(tree, root_hash, name)
.dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py:68: in failed
    assert tree.verify(root_hash, study) == {
E   AssertionError: assert {'passed': Tr...290194629c87'} == {'passed': Fa...290194629c87'}
E     
E     Omitting 2 identical items, use -vv to show
E     Differing items:
E     {'passed': True} != {'passed': False}
E     {'first_differing_file': None} != {'first_differing_file': 'exp/ftd/closed'}
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_folder_that_cannot_be_read_is_named_and_not_skipped[cases/scored/closed]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_folder_that_cannot_be_read_is_named_and_not_skipped[prompts/closed]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_freeze.py::test_a_folder_that_cannot_be_read_is_named_and_not_skipped[ftd/closed]
3 failed, 81 passed in 2.67s
