argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=56 of=57 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t2-red-20261227T111843Z-2cc6330d.log sha256=2cc6330d9c577a7597f0a84bf70541868e03aef1ae0a7147a22738282cad89a1 bytes=4621 lines=57 redactions=0
@@ raw 2-57 sha256=ff33c9c94457542b36e3b69d4841848965e539d1fb948f450c97b21b31e63f7b
=================================== FAILURES ===================================
_ test_check_env_runs_the_old_tests_placed_in_each_snapshot_and_starts_no_model _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:204: in test_check_env_runs_the_old_tests_placed_in_each_snapshot_and_starts_no_model
    assert run.check_env(folder, work) == 0
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'check_env'
_____ test_a_case_that_cannot_run_is_named_with_its_reason[installed copy] _____
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:223: in test_a_case_that_cannot_run_is_named_with_its_reason
    assert run.check_env(folder, work) == 1
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'check_env'
__ test_a_case_that_cannot_run_is_named_with_its_reason[package not imported] __
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:223: in test_a_case_that_cannot_run_is_named_with_its_reason
    assert run.check_env(folder, work) == 1
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'check_env'
___ test_a_case_that_cannot_run_is_named_with_its_reason[error on accepted] ____
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:223: in test_a_case_that_cannot_run_is_named_with_its_reason
    assert run.check_env(folder, work) == 1
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'check_env'
___ test_a_case_that_cannot_run_is_named_with_its_reason[outside dependency] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:223: in test_a_case_that_cannot_run_is_named_with_its_reason
    assert run.check_env(folder, work) == 1
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'check_env'
_________ test_a_case_that_cannot_run_is_named_with_its_reason[limit] __________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:223: in test_a_case_that_cannot_run_is_named_with_its_reason
    assert run.check_env(folder, work) == 1
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'check_env'
_______ test_a_case_that_cannot_run_is_named_with_its_reason[bad report] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:223: in test_a_case_that_cannot_run_is_named_with_its_reason
    assert run.check_env(folder, work) == 1
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'check_env'
______ test_a_case_that_cannot_run_is_named_with_its_reason[nothing ran] _______
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:223: in test_a_case_that_cannot_run_is_named_with_its_reason
    assert run.check_env(folder, work) == 1
           ^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'check_env'
_________________________ test_check_env_is_a_command __________________________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:230: in test_check_env_is_a_command
    monkeypatch.setattr(run, "check_env", lambda **given: seen.append(given) or 0)
E   AttributeError: <module 'run' from '/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/run.py'> has no attribute 'check_env'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_check_env_runs_the_old_tests_placed_in_each_snapshot_and_starts_no_model
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_that_cannot_run_is_named_with_its_reason[installed copy]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_that_cannot_run_is_named_with_its_reason[package not imported]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_that_cannot_run_is_named_with_its_reason[error on accepted]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_that_cannot_run_is_named_with_its_reason[outside dependency]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_that_cannot_run_is_named_with_its_reason[limit]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_that_cannot_run_is_named_with_its_reason[bad report]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_case_that_cannot_run_is_named_with_its_reason[nothing ran]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_check_env_is_a_command
9 failed, 17 passed, 1 skipped in 2.78s
