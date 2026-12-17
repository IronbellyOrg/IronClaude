6a18f54f114dc0106476bec5ece5ffc276547b93 tree=0364f7ad9cee072e15357d9f3e350e544af5f0ba
T8.AC1 met T8.AC1@tests/sweep/test_report.py:1717
T8.AC2 met T8.AC2@src/superclaude/cli/sweep/report.py:846
T8.AC3 met T8.AC3@src/superclaude/cli/sweep/report.py:860
T8.AC4 met T8.AC4@tests/sweep/test_report.py:1668
T8.AC5 met T8.AC5@tests/sweep/test_cli_contract.py:1110
T8.AC6 met T8.AC6@src/superclaude/cli/asks/relay.py:37
T8.AC7 unmet (F1.1) T8.AC7@tests/sweep/test_ledger_input.py:115
F1.1 sev=blocking trigger=B1 ac=T8.AC7 at=tests/sweep/test_ledger_input.py:115 anchor=The task result lists every reader found by search chk=y,n,n,n family=reader-list fix=add test_ledger_input.py and test_project_scope.py and write the list as a file first=A1 origin=new: the implementer's reader list omitted two test files that parse the sweep JSON through the cli contract helpers.
