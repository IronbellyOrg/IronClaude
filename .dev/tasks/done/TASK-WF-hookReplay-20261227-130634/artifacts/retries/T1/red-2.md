argv: uv run pytest .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=25 of=26 truncated=no
raw: .dev/evidence/TASK-WF-hookReplay-20261227-130634/red-2-20261227T131742Z-93b544de.log sha256=93b544de062dc6641ff07bbc9812037945bc1c08f4ef1ddb373ba981e9fe85ce bytes=2106 lines=26 redactions=0
@@ raw 2-26 sha256=8076d398a964d6b0a7c4a0bde9ec33eda2e4bd5dcd35f746ea1f6694c8491ec1
=================================== FAILURES ===================================
__ test_a_command_anywhere_in_an_added_line_is_declared[run("cd x && rm a")] ___
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:191: in test_a_command_anywhere_in_an_added_line_is_declared
    assert [f["declared"] for f in row["flags"]] == [True]
E   assert [False] == [True]
E     
E     At index 0 diff: False != True
E     Use -v to get more diff
_ test_a_command_anywhere_in_an_added_line_is_declared[# rm a must be refused] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:191: in test_a_command_anywhere_in_an_added_line_is_declared
    assert [f["declared"] for f in row["flags"]] == [True]
E   assert [False] == [True]
E     
E     At index 0 diff: False != True
E     Use -v to get more diff
_ test_one_message_makes_one_flag_whatever_it_quotes[rm*) echo 'Blocked: rm force is off' >&2; exit 2 ;;-commands0] _
.dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py:204: in test_one_message_makes_one_flag_whatever_it_quotes
    assert len(replay(check, box, tmp_path, "", new, commands)["flags"]) == 1
E   AssertionError: assert 2 == 1
E    +  where 2 = len([{'id': 'block-bare-python.sh:newly_refused:4a755f75', 'kind': 'newly_refused', 'where': 'hooks/block-bare-python.sh',...ly_refused', 'where': 'hooks/block-bare-python.sh', 'evidence': 'first command: rm x | Blocked: rm force is off', ...}])
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_a_command_anywhere_in_an_added_line_is_declared[run("cd x && rm a")]
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_a_command_anywhere_in_an_added_line_is_declared[# rm a must be refused]
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_hook_replay.py::test_one_message_makes_one_flag_whatever_it_quotes[rm*) echo 'Blocked: rm force is off' >&2; exit 2 ;;-commands0]
3 failed, 35 passed in 13.17s
