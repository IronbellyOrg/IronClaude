argv: timeout 200 uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=49 of=50 truncated=no
raw: .dev/evidence/TASK-WF-part07Source-20261227-142155/t4-red-2-20261227T145156Z-b71d9a5b.log sha256=b71d9a5b97ee5cb8948c283289e1961c2d10f25b603d0671cdeb88d3a46d3e1a bytes=4441 lines=50 redactions=0
@@ raw 2-50 sha256=7e6ffc80c5a6596c9245e6f89bc613039121b055501bd2be81ff9fa672870491
=================================== FAILURES ===================================
____ test_a_file_changed_between_two_sides_stops_the_run_before_the_second _____
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:135: in test_a_file_changed_between_two_sides_stops_the_run_before_the_second
    assert not list((folder / "private/held/scored").glob("*.json"))  # the side ran on changed files: it runs again
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AssertionError: assert not [PosixPath('/tmp/pytest-of-coder/pytest-4734/test_a_file_changed_between_tw0/folder/private/held/scored/d58c1f8999c0eb81.json')]
E    +  where [PosixPath('/tmp/pytest-of-coder/pytest-4734/test_a_file_changed_between_tw0/folder/private/held/scored/d58c1f8999c0eb81.json')] = list(<generator object Path.glob at 0x7720adaca240>)
E    +    where <generator object Path.glob at 0x7720adaca240> = glob('*.json')
E    +      where glob = (PosixPath('/tmp/pytest-of-coder/pytest-4734/test_a_file_changed_between_tw0/folder') / 'private/held/scored').glob
---------------------------- Captured stdout setup -----------------------------
frozen: 16 inputs, overall 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
____________ test_a_freeze_rewritten_while_the_run_goes_on_stops_it ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:150: in test_a_freeze_rewritten_while_the_run_goes_on_stops_it
    assert code == 2 and len(started) == 1 and "rewritten" in out.err
E   assert (0 == 2)
---------------------------- Captured stdout setup -----------------------------
frozen: 16 inputs, overall 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
____ test_no_second_judge_call_starts_after_a_file_changed_during_the_first ____
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:164: in test_no_second_judge_call_starts_after_a_file_changed_during_the_first
    code, _, out = bench(pilot=False, judge=run.judge_held(folder, scored=True))
                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: judge_held() got an unexpected keyword argument 'scored'
---------------------------- Captured stdout setup -----------------------------
frozen: 16 inputs, overall 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
_ test_the_run_command_checks_the_freeze_before_each_judge_call_of_a_scored_run[flags0-True] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:174: in test_the_run_command_checks_the_freeze_before_each_judge_call_of_a_scored_run
    assert run.main(["run", *flags]) == 0 and seen == [{"scored": scored}]
E   AssertionError: assert (0 == 0 and [{}] == [{'scored': True}]
E    +  where 0 = <function main at 0x7720adab53a0>(['run'])
E    +    where <function main at 0x7720adab53a0> = run.main
E     
E     At index 0 diff: {} != {'scored': True}
E     Use -v to get more diff)
_ test_the_run_command_checks_the_freeze_before_each_judge_call_of_a_scored_run[flags1-False] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:174: in test_the_run_command_checks_the_freeze_before_each_judge_call_of_a_scored_run
    assert run.main(["run", *flags]) == 0 and seen == [{"scored": scored}]
E   AssertionError: assert (0 == 0 and [{}] == [{'scored': False}]
E    +  where 0 = <function main at 0x7720adab53a0>(['run', '--pilot'])
E    +    where <function main at 0x7720adab53a0> = run.main
E     
E     At index 0 diff: {} != {'scored': False}
E     Use -v to get more diff)
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_file_changed_between_two_sides_stops_the_run_before_the_second
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_freeze_rewritten_while_the_run_goes_on_stops_it
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_no_second_judge_call_starts_after_a_file_changed_during_the_first
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_the_run_command_checks_the_freeze_before_each_judge_call_of_a_scored_run[flags0-True]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_the_run_command_checks_the_freeze_before_each_judge_call_of_a_scored_run[flags1-False]
5 failed, 51 passed in 11.39s
