argv: uv run pytest .dev/eval-workspaces/exp-claim-preflight/test_collect.py -q -p no:cacheprovider -k check_sample
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=103 of=104 truncated=no
raw: .dev/evidence/TASK-WF-part3Of8OfIssue-20261227-011934/t1-test-1-20261227T013450Z-48ce8dec.log sha256=48ce8decf22d109641fde2584bdf5d5d318af7125470760c2caa22a4ace8af9f bytes=7838 lines=104 redactions=0
@@ raw 2-104 sha256=384b12805dd0594b71cc889ef0fabe65d9184e384cfc74a44aa9d6138137dc0d
=================================== FAILURES ===================================
_ test_check_sample_takes_the_first_30_presumed_good_claims_of_the_seeded_order _
.dev/eval-workspaces/exp-claim-preflight/test_collect.py:3554: in test_check_sample_takes_the_first_30_presumed_good_claims_of_the_seeded_order
    picked = c.check_sample_of(cases, 1673)
             ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect_under_test' has no attribute 'check_sample_of'
________ test_check_sample_ignores_the_line_order_and_follows_the_seed _________
.dev/eval-workspaces/exp-claim-preflight/test_collect.py:3572: in test_check_sample_ignores_the_line_order_and_follows_the_seed
    first = c.check_sample_of(cases, 1673)
            ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'collect_under_test' has no attribute 'check_sample_of'
__________ test_check_sample_command_prints_the_count_and_the_numbers __________
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:1907: in parse_known_args
    namespace, args = self._parse_known_args(args, namespace)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2110: in _parse_known_args
    positionals_end_index = consume_positionals(start_index)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2087: in consume_positionals
    take_action(action, args)
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:1967: in take_action
    argument_values = self._get_values(action, argument_strings)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2516: in _get_values
    self._check_value(action, value[0])
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2563: in _check_value
    raise ArgumentError(action, msg % args)
E   argparse.ArgumentError: argument command: invalid choice: 'check-sample' (choose from 'derive', 'round1', 'round2', 'trial-unmerged', 'check-counts', 'check-labels', 'draw')

During handling of the above exception, another exception occurred:
.dev/eval-workspaces/exp-claim-preflight/test_collect.py:3589: in test_check_sample_command_prints_the_count_and_the_numbers
    assert command("check-sample", out) == 0
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-claim-preflight/test_collect.py:2794: in command
    return (module or C()).main([str(a) for a in args])
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-claim-preflight/collect.py:2255: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:1874: in parse_args
    args, argv = self.parse_known_args(args, namespace)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:1909: in parse_known_args
    self.error(str(err))
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2640: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2627: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: collect.py [-h]
                  {derive,round1,round2,trial-unmerged,check-counts,check-labels,draw}
                  ...
collect.py: error: argument command: invalid choice: 'check-sample' (choose from 'derive', 'round1', 'round2', 'trial-unmerged', 'check-counts', 'check-labels', 'draw')
_________ test_check_sample_command_stops_when_there_is_no_cases_file __________
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:1907: in parse_known_args
    namespace, args = self._parse_known_args(args, namespace)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2110: in _parse_known_args
    positionals_end_index = consume_positionals(start_index)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2087: in consume_positionals
    take_action(action, args)
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:1967: in take_action
    argument_values = self._get_values(action, argument_strings)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2516: in _get_values
    self._check_value(action, value[0])
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2563: in _check_value
    raise ArgumentError(action, msg % args)
E   argparse.ArgumentError: argument command: invalid choice: 'check-sample' (choose from 'derive', 'round1', 'round2', 'trial-unmerged', 'check-counts', 'check-labels', 'draw')

During handling of the above exception, another exception occurred:
.dev/eval-workspaces/exp-claim-preflight/test_collect.py:3612: in test_check_sample_command_stops_when_there_is_no_cases_file
    assert command("check-sample", out) == 1
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-claim-preflight/test_collect.py:2794: in command
    return (module or C()).main([str(a) for a in args])
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-claim-preflight/collect.py:2255: in main
    args = parser.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:1874: in parse_args
    args, argv = self.parse_known_args(args, namespace)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:1909: in parse_known_args
    self.error(str(err))
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2640: in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/argparse.py:2627: in exit
    _sys.exit(status)
E   SystemExit: 2
----------------------------- Captured stderr call -----------------------------
usage: collect.py [-h]
                  {derive,round1,round2,trial-unmerged,check-counts,check-labels,draw}
                  ...
collect.py: error: argument command: invalid choice: 'check-sample' (choose from 'derive', 'round1', 'round2', 'trial-unmerged', 'check-counts', 'check-labels', 'draw')
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-claim-preflight/test_collect.py::test_check_sample_takes_the_first_30_presumed_good_claims_of_the_seeded_order
FAILED .dev/eval-workspaces/exp-claim-preflight/test_collect.py::test_check_sample_ignores_the_line_order_and_follows_the_seed
FAILED .dev/eval-workspaces/exp-claim-preflight/test_collect.py::test_check_sample_command_prints_the_count_and_the_numbers
FAILED .dev/eval-workspaces/exp-claim-preflight/test_collect.py::test_check_sample_command_stops_when_there_is_no_cases_file
4 failed, 343 deselected in 64.20s (0:01:04)
