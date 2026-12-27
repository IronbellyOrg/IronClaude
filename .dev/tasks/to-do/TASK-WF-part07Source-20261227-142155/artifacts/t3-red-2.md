argv: timeout 200 uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=69 of=70 truncated=no
raw: .dev/evidence/TASK-WF-part07Source-20261227-142155/t3-red-2-20261227T144410Z-f3770c1a.log sha256=f3770c1a2142fb058087f0f1c4aff77c13961013e4e9d5a9bf41f74d46847f2c bytes=6218 lines=70 redactions=0
@@ raw 2-70 sha256=412bcd0c303863fab1294f5f1ef181afe4cdc9c5248998debcc9d054d8fdde63
=================================== FAILURES ===================================
_ test_a_planned_case_without_its_three_archives_leaves_no_manifest[no entry] __
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:75: in test_a_planned_case_without_its_three_archives_leaves_no_manifest
    refused(whole, capsys, "no saved archive")
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:63: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
E   AssertionError: assert (0 == 1)
E    +  where 0 = <function freeze at 0x782f1779aca0>(PosixPath('/tmp/pytest-of-coder/pytest-4718/test_a_planned_case_without_it0/folder'))
E    +    where <function freeze at 0x782f1779aca0> = freeze.freeze
----------------------------- Captured stdout call -----------------------------
frozen: 13 inputs, overall 34a6f3ec6af29686600fb2b4374e66297a96296792aa2a2c1f4af9659bdbaa5e
_ test_a_planned_case_without_its_three_archives_leaves_no_manifest[a role left out] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:75: in test_a_planned_case_without_its_three_archives_leaves_no_manifest
    refused(whole, capsys, "no saved archive")
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:63: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
E   AssertionError: assert (0 == 1)
E    +  where 0 = <function freeze at 0x782f1779aca0>(PosixPath('/tmp/pytest-of-coder/pytest-4718/test_a_planned_case_without_it1/folder'))
E    +    where <function freeze at 0x782f1779aca0> = freeze.freeze
----------------------------- Captured stdout call -----------------------------
frozen: 15 inputs, overall b513ce0a63b288e30f98f266e9d39f6173398f01706f7be0773044994dd89da7
_ test_a_planned_case_without_its_three_archives_leaves_no_manifest[another tree than the case file] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:75: in test_a_planned_case_without_its_three_archives_leaves_no_manifest
    refused(whole, capsys, "no saved archive")
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:63: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
E   AssertionError: assert (0 == 1)
E    +  where 0 = <function freeze at 0x782f1779aca0>(PosixPath('/tmp/pytest-of-coder/pytest-4718/test_a_planned_case_without_it2/folder'))
E    +    where <function freeze at 0x782f1779aca0> = freeze.freeze
----------------------------- Captured stdout call -----------------------------
frozen: 15 inputs, overall 57521872caefc6c79f03d4acad49442553b89303640e5d3fe84b624cdb5a461e
____ test_a_delivered_entry_that_is_no_list_leaves_no_manifest[delivered0] _____
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:82: in test_a_delivered_entry_that_is_no_list_leaves_no_manifest
    refused(whole, capsys, "judge-delivered")
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:63: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
E   AssertionError: assert (0 == 1)
E    +  where 0 = <function freeze at 0x782f1779aca0>(PosixPath('/tmp/pytest-of-coder/pytest-4718/test_a_delivered_entry_that_is0/folder'))
E    +    where <function freeze at 0x782f1779aca0> = freeze.freeze
----------------------------- Captured stdout call -----------------------------
frozen: 16 inputs, overall 7333a69a7fcfadfe0a846687597dd9874750d20194907f8df9b5bfdb007588ff
____ test_a_delivered_entry_that_is_no_list_leaves_no_manifest[delivered1] _____
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:82: in test_a_delivered_entry_that_is_no_list_leaves_no_manifest
    refused(whole, capsys, "judge-delivered")
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:63: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
E   AssertionError: assert (0 == 1)
E    +  where 0 = <function freeze at 0x782f1779aca0>(PosixPath('/tmp/pytest-of-coder/pytest-4718/test_a_delivered_entry_that_is1/folder'))
E    +    where <function freeze at 0x782f1779aca0> = freeze.freeze
----------------------------- Captured stdout call -----------------------------
frozen: 16 inputs, overall 7c5ec147c3706a2ad7ecd20e58224f19d99588ac77891bc1f02fe679bf8313d9
____ test_a_delivered_entry_that_is_no_list_leaves_no_manifest[delivered2] _____
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:82: in test_a_delivered_entry_that_is_no_list_leaves_no_manifest
    refused(whole, capsys, "judge-delivered")
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:63: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
E   AssertionError: assert (0 == 1)
E    +  where 0 = <function freeze at 0x782f1779aca0>(PosixPath('/tmp/pytest-of-coder/pytest-4718/test_a_delivered_entry_that_is2/folder'))
E    +    where <function freeze at 0x782f1779aca0> = freeze.freeze
----------------------------- Captured stdout call -----------------------------
frozen: 16 inputs, overall 792ea7caa6c47e003a37ddfbf4b052e61cc1f9819387e3fe6bbed706cfc79644
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_planned_case_without_its_three_archives_leaves_no_manifest[no entry]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_planned_case_without_its_three_archives_leaves_no_manifest[a role left out]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_planned_case_without_its_three_archives_leaves_no_manifest[another tree than the case file]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_delivered_entry_that_is_no_list_leaves_no_manifest[delivered0]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_delivered_entry_that_is_no_list_leaves_no_manifest[delivered1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_delivered_entry_that_is_no_list_leaves_no_manifest[delivered2]
6 failed, 40 passed in 6.18s
