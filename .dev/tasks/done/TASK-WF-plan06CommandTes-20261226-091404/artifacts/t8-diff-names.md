argv: git diff --name-only HEAD -- . ':(exclude).dev/tasks'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=6 of=6 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t8-diff-names-20261226T100108Z-60dec74e.log sha256=60dec74e34f42965302fda166e4ae860d1563632d91303e1fd77da3079a53165 bytes=214 lines=6 redactions=0
@@ raw 1-6 sha256=60dec74e34f42965302fda166e4ae860d1563632d91303e1fd77da3079a53165
tests/cli/eval/conftest.py
tests/cli/eval/test_exit_codes.py
tests/cli/eval/test_no_mcp_skip.py
tests/cli/eval/test_no_pty_exclusion.py
tests/cli/eval/test_retention_policy.py
tests/cli/eval/test_single_command.py
