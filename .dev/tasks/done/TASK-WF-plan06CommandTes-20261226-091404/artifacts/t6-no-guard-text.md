argv: grep -n -i 'T04\.10\|_eval_run_body_incomplete\|forward_deps\|forward-dep\|t04_11_' tests/cli/eval/test_single_command.py tests/cli/eval/test_no_pty_exclusion.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=1 of=1 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t6-no-guard-text-20261226T095312Z-13a1deff.log sha256=13a1deffed7edfd4dcdf0556ebf4e3c5fc1308abefac8a87eac2a2ce5981fc33 bytes=95 lines=1 redactions=0
@@ raw 1-1 sha256=13a1deffed7edfd4dcdf0556ebf4e3c5fc1308abefac8a87eac2a2ce5981fc33
tests/cli/eval/test_single_command.py:253:    assert "t04_11_" not in inspect.getsource(smoke)
