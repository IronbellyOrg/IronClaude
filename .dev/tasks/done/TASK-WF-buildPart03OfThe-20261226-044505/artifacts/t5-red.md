argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=116 of=119 truncated=no
raw: .dev/evidence/TASK-WF-buildPart03OfThe-20261226-044505/t5-red-20261226T061258Z-9522cecb.log sha256=9522cecb32c000f438598bf307abe2b3d3d14cf91759be57f9d7c4e59f74f90d bytes=9099 lines=119 redactions=0
@@ raw 4-119 sha256=04dfa7c245c942bea9303db27b30995ff9014eca04a128ece4c4da524be1cd7d
=================================== FAILURES ===================================
_________________________ test_help_lists_the_commands _________________________
.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:357: in test_help_lists_the_commands
    assert {"prepare", "save", "counts", "score", "report", "chances"} <= set(capsys.readouterr().out.split())
E   assert {'chances', '...ave', 'score'} <= {'"remove', '...'1670).', ...}
E     
E     Extra items in the left set:
E     'chances'
E     'report'
E     'score'
_ test_score_command_prints_the_pass_lines_and_the_verdict_and_writes_nothing __
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:625: in test_score_command_prints_the_pass_lines_and_the_verdict_and_writes_nothing
    assert run.verdict(tmp_path) == 0
           ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'verdict'
________ test_score_command_names_the_stop_when_pass_cannot_be_reached _________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:635: in test_score_command_names_the_stop_when_pass_cannot_be_reached
    assert run.verdict(tmp_path) == 0
           ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'verdict'
____ test_report_command_writes_the_file_with_the_verdict_that_score_prints ____
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:643: in test_report_command_writes_the_file_with_the_verdict_that_score_prints
    assert run.verdict(tmp_path) == 0
           ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'verdict'
_________ test_report_command_writes_an_incomplete_report_for_no_lines _________
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:652: in test_report_command_writes_an_incomplete_report_for_no_lines
    assert run.write_report(tmp_path) == 0
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'write_report'
__ test_chances_command_prints_four_percentages_the_assumption_and_the_limits __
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
E   argparse.ArgumentError: argument command: invalid choice: 'chances' (choose from 'prepare', 'save', 'counts')

During handling of the above exception, another exception occurred:
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:659: in test_chances_command_prints_four_percentages_the_assumption_and_the_limits
    assert run.main(["chances", "--runs", "500"]) == 0  # the real folder: the parser takes the option
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/run.py:178: in main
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
usage: pytest [-h] {prepare,save,counts} ...
pytest: error: argument command: invalid choice: 'chances' (choose from 'prepare', 'save', 'counts')
_ test_commands_return_two_with_a_message_and_write_nothing[None-None-True-results.jsonl] _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:683: in test_commands_return_two_with_a_message_and_write_nothing
    for command in (run.verdict, run.write_report):
                    ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'verdict'
_ test_commands_return_two_with_a_message_and_write_nothing[lines1-None-False-PLAN.md] _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:683: in test_commands_return_two_with_a_message_and_write_nothing
    for command in (run.verdict, run.write_report):
                    ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'verdict'
_ test_commands_return_two_with_a_message_and_write_nothing[lines2-not json\n-True-line 1] _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:683: in test_commands_return_two_with_a_message_and_write_nothing
    for command in (run.verdict, run.write_report):
                    ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'verdict'
_ test_commands_return_two_with_a_message_and_write_nothing[lines3-[1, 2]\n-True-no object] _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:683: in test_commands_return_two_with_a_message_and_write_nothing
    for command in (run.verdict, run.write_report):
                    ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'verdict'
_ test_commands_return_two_with_a_message_and_write_nothing[lines4-None-True-not planned] _
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:683: in test_commands_return_two_with_a_message_and_write_nothing
    for command in (run.verdict, run.write_report):
                    ^^^^^^^^^^^
E   AttributeError: module 'run' has no attribute 'verdict'
____ test_the_real_plan_file_counts_the_cases_that_changed_no_product_file _____
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:718: in test_the_real_plan_file_counts_the_cases_that_changed_no_product_file
    assert plan["no_product_change"] == {"scored": unchanged(score.planned_cases(drawn)),
E   AssertionError: assert {'scored': 0, 'pilot': 0} == {'scored': 1, 'pilot': 1}
E     
E     Differing items:
E     {'pilot': 0} != {'pilot': 1}
E     {'scored': 0} != {'scored': 1}
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_help_lists_the_commands
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_score_command_prints_the_pass_lines_and_the_verdict_and_writes_nothing
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_score_command_names_the_stop_when_pass_cannot_be_reached
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_command_writes_the_file_with_the_verdict_that_score_prints
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_report_command_writes_an_incomplete_report_for_no_lines
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_chances_command_prints_four_percentages_the_assumption_and_the_limits
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_commands_return_two_with_a_message_and_write_nothing[None-None-True-results.jsonl]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_commands_return_two_with_a_message_and_write_nothing[lines1-None-False-PLAN.md]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_commands_return_two_with_a_message_and_write_nothing[lines2-not json\n-True-line 1]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_commands_return_two_with_a_message_and_write_nothing[lines3-[1, 2]\n-True-no object]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_commands_return_two_with_a_message_and_write_nothing[lines4-None-True-not planned]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_score.py::test_the_real_plan_file_counts_the_cases_that_changed_no_product_file
12 failed, 171 passed in 7.17s
