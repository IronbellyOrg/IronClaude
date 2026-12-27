argv: timeout 200 uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=38 of=39 truncated=no
raw: .dev/evidence/TASK-WF-part07Source-20261227-142155/t5-red-20261227T145643Z-de4c2aaf.log sha256=de4c2aafdef5b13ebbbd6a68b26badae28c46b13f512e2ffbc5e74a378d2a3a4 bytes=3287 lines=39 redactions=0
@@ raw 2-39 sha256=61e0c33423fbc66f44f695b324e54737b7b26249e01ab26efbe65c28e4bc1c06
=================================== FAILURES ===================================
______ test_the_estimate_is_the_median_pilot_pair_times_24_plus_a_quarter ______
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:283: in test_the_estimate_is_the_median_pilot_pair_times_24_plus_a_quarter
    assert freeze.estimate(tmp_path) == 0
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'estimate'
__ test_an_estimate_without_a_whole_pair_gives_one_message_and_fails[no file] __
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:295: in test_an_estimate_without_a_whole_pair_gives_one_message_and_fails
    assert freeze.estimate(tmp_path) != 0
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'estimate'
___ test_an_estimate_without_a_whole_pair_gives_one_message_and_fails[empty] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:295: in test_an_estimate_without_a_whole_pair_gives_one_message_and_fails
    assert freeze.estimate(tmp_path) != 0
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'estimate'
_ test_an_estimate_without_a_whole_pair_gives_one_message_and_fails[half a pair] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:295: in test_an_estimate_without_a_whole_pair_gives_one_message_and_fails
    assert freeze.estimate(tmp_path) != 0
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'estimate'
_ test_an_estimate_without_a_whole_pair_gives_one_message_and_fails[a line with no fields] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:295: in test_an_estimate_without_a_whole_pair_gives_one_message_and_fails
    assert freeze.estimate(tmp_path) != 0
           ^^^^^^^^^^^^^^^
E   AttributeError: module 'freeze' has no attribute 'estimate'
__________________________ test_estimate_is_a_command __________________________
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:302: in test_estimate_is_a_command
    monkeypatch.setattr(freeze, "estimate", lambda *a: seen.append(a) or 0)
E   AttributeError: <module 'freeze' from '/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/freeze.py'> has no attribute 'estimate'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_the_estimate_is_the_median_pilot_pair_times_24_plus_a_quarter
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_an_estimate_without_a_whole_pair_gives_one_message_and_fails[no file]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_an_estimate_without_a_whole_pair_gives_one_message_and_fails[empty]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_an_estimate_without_a_whole_pair_gives_one_message_and_fails[half a pair]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_an_estimate_without_a_whole_pair_gives_one_message_and_fails[a line with no fields]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_estimate_is_a_command
6 failed, 56 passed in 11.24s
