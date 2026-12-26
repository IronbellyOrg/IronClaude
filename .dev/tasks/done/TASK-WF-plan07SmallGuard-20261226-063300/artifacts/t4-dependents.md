argv: pytest tests/unit/test_cli_install.py tests/cli/test_install_failures.py tests/cli/test_update_command.py -q -p no:cacheprovider --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=9 truncated=no
raw: .dev/evidence/TASK-WF-plan07SmallGuard-20261226-063300/t4-dependents-20261226T070617Z-7a7ab181.log sha256=7a7ab18116e264c0684b44ea4978b03cbe9f48642d1e828f4df91593545f8296 bytes=787 lines=9 redactions=0
@@ raw 9-9 sha256=320eb6f5301a6f043bd19fd8c179639fa3305f63d7bfd9cf234b420783f520fb
138 passed, 1 deselected, 1 warning in 8.51s
