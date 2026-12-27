argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider -k 'patterns_of_a_written_file or its_own_limit or no_timer_running'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=50 of=51 truncated=no
raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/t2-fails-first-20261226T221659Z-5ba0a85e.log sha256=5ba0a85e5d7b9c2b4d1faef6c19f95de232323460768cfbf74048a05a97c1b2f bytes=3758 lines=51 redactions=0
@@ raw 2-51 sha256=6359e0cdcefa0cbd3c0ac87eee90110e2fbf8c51a8cd76a00e27988d934addf9
=================================== FAILURES ===================================
__ test_the_check_stops_at_its_own_limit_with_one_line_and_its_own_exit_code ___
.dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:92: in test_the_check_stops_at_its_own_limit_with_one_line_and_its_own_exit_code
    code = realcheck.main([str(done), str(projects), "--limit-seconds", "0.05"])
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:71: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: expcost.realcheck [-h] [--max MAX] [--name NAME]
                         done_folder projects_folder
expcost.realcheck: error: unrecognized arguments: --limit-seconds 0.05
____________ test_a_check_that_ends_in_time_leaves_no_timer_running ____________
.dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:99: in test_a_check_that_ends_in_time_leaves_no_timer_running
    code, lines = run(tmp_path, capsys, extra=("--limit-seconds", "60"))
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py:48: in run
    code = realcheck.main([str(done), str(projects), *extra])
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:71: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:1908: in parse_args
    self.error(msg)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2650: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/argparse.py:2637: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: expcost.realcheck [-h] [--max MAX] [--name NAME]
                         done_folder projects_folder
expcost.realcheck: error: unrecognized arguments: --limit-seconds 60
_ test_the_patterns_of_a_written_file_are_built_once_and_only_when_a_command_names_it _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:477: in test_the_patterns_of_a_written_file_are_built_once_and_only_when_a_command_names_it
    sessions._use_patterns.cache_clear()
    ^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute '_use_patterns'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py::test_the_check_stops_at_its_own_limit_with_one_line_and_its_own_exit_code
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_realcheck.py::test_a_check_that_ends_in_time_leaves_no_timer_running
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_the_patterns_of_a_written_file_are_built_once_and_only_when_a_command_names_it
3 failed, 257 deselected in 2.44s
