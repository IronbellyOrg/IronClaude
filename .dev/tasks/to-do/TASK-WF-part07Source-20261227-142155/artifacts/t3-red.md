argv: timeout 120 uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=102 of=103 truncated=no
raw: .dev/evidence/TASK-WF-part07Source-20261227-142155/t3-red-20261227T144104Z-20647535.log sha256=206475352bc3497650545f59d2006b96bf1a86cc8ff3fe0a6490ca058304cfaa bytes=8224 lines=103 redactions=0
@@ raw 2-103 sha256=8595f50a9a4a9cfcf5d72c82c67a1dee42f28969b2b9b12d945835685784b81a
=================================== FAILURES ===================================
_ test_freeze_redraws_on_a_copy_writes_a_manifest_that_verifies_and_the_runner_reads_its_hash _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:69: in test_freeze_redraws_on_a_copy_writes_a_manifest_that_verifies_and_the_runner_reads_its_hash
    assert freeze.freeze(whole) == 0 and freeze.verify(whole) == []
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
________________ test_a_redraw_that_fails_leaves_no_manifest[1] ________________
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:79: in test_a_redraw_that_fails_leaves_no_manifest
    refused(whole, capsys, "prepare")
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:61: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
________________ test_a_redraw_that_fails_leaves_no_manifest[2] ________________
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:79: in test_a_redraw_that_fails_leaves_no_manifest
    refused(whole, capsys, "prepare")
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:61: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
_______________ test_the_real_redraw_of_too_few_cases_is_refused _______________
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:83: in test_the_real_redraw_of_too_few_cases_is_refused
    refused(whole, capsys, "prepare")
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:61: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
_____________ test_a_changed_case_draw_leaves_no_manifest[scored] ______________
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:89: in test_a_changed_case_draw_leaves_no_manifest
    refused(whole, capsys, key)
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:61: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
______________ test_a_changed_case_draw_leaves_no_manifest[pilot] ______________
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:89: in test_a_changed_case_draw_leaves_no_manifest
    refused(whole, capsys, key)
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:61: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
_____________ test_a_changed_case_draw_leaves_no_manifest[reserve] _____________
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:89: in test_a_changed_case_draw_leaves_no_manifest
    refused(whole, capsys, key)
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:61: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
_ test_a_missing_input_leaves_no_manifest_and_is_named[frozen/goals/PKG--T1.md-goals] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:99: in test_a_missing_input_leaves_no_manifest_and_is_named
    refused(whole, capsys, word)
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:61: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
_ test_a_missing_input_leaves_no_manifest_and_is_named[frozen/checks/PKG--T1/map.json-checks] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:99: in test_a_missing_input_leaves_no_manifest_and_is_named
    refused(whole, capsys, word)
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:61: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
_ test_a_missing_input_leaves_no_manifest_and_is_named[frozen/judge-delivered.json-judge-delivered] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:99: in test_a_missing_input_leaves_no_manifest_and_is_named
    refused(whole, capsys, word)
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:61: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
_____ test_a_missing_input_leaves_no_manifest_and_is_named[None-archives] ______
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:99: in test_a_missing_input_leaves_no_manifest_and_is_named
    refused(whole, capsys, word)
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:61: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
___ test_a_case_with_no_delivered_entry_or_a_refused_seat_leaves_no_manifest ___
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:105: in test_a_case_with_no_delivered_entry_or_a_refused_seat_leaves_no_manifest
    refused(whole, capsys, "PKG/T1")
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:61: in refused
    assert freeze.freeze(folder) == 1 and not (folder / "frozen/manifest.json").exists()
           ^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'freeze'
___________________________ test_freeze_is_a_command ___________________________
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:113: in test_freeze_is_a_command
    monkeypatch.setattr(freeze, "freeze", lambda *a: seen.append(a) or 0)
E   AttributeError: <module 'freeze' from '/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/freeze.py'> has no attribute 'freeze'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_freeze_redraws_on_a_copy_writes_a_manifest_that_verifies_and_the_runner_reads_its_hash
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_redraw_that_fails_leaves_no_manifest[1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_redraw_that_fails_leaves_no_manifest[2]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_the_real_redraw_of_too_few_cases_is_refused
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_changed_case_draw_leaves_no_manifest[scored]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_changed_case_draw_leaves_no_manifest[pilot]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_changed_case_draw_leaves_no_manifest[reserve]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_missing_input_leaves_no_manifest_and_is_named[frozen/goals/PKG--T1.md-goals]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_missing_input_leaves_no_manifest_and_is_named[frozen/checks/PKG--T1/map.json-checks]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_missing_input_leaves_no_manifest_and_is_named[frozen/judge-delivered.json-judge-delivered]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_missing_input_leaves_no_manifest_and_is_named[None-archives]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_case_with_no_delivered_entry_or_a_refused_seat_leaves_no_manifest
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_freeze_is_a_command
13 failed, 26 passed in 4.99s
