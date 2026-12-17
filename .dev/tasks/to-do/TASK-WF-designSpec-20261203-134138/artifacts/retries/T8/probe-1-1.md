6a18f54f114dc0106476bec5ece5ffc276547b93
family=reader-list
defect: a list of readers of the sweep JSON omits a file that parses it
command: grep -rln -F -e _payload -e run_sweep -- tests/sweep tests/asks src/superclaude/cli/asks
before-output: tests/sweep/test_report.py;tests/sweep/test_ledger_input.py;tests/sweep/test_cli_contract.py;tests/sweep/test_project_scope.py;tests/sweep/__pycache__/test_cli_contract.cpython-311-pytest-9.2.0.pyc;tests/sweep/__pycache__/test_project_scope.cpython-311-pytest-9.2.0.pyc;tests/sweep/__pycache__/test_ledger_input.cpython-311-pytest-9.2.0.pyc;tests/sweep/__pycache__/test_report.cpython-311-pytest-9.2.0.pyc;tests/asks/test_asks.py;tests/asks/__pycache__/test_asks.cpython-311-pytest-9.2.0.pyc;src/superclaude/cli/asks/commands.py;src/superclaude/cli/asks/relay.py;src/superclaude/cli/asks/__pycache__/commands.cpython-311-pytest-9.2.0.pyc;src/superclaude/cli/asks/__pycache__/commands.cpython-311.pyc;src/superclaude/cli/asks/__pycache__/relay.cpython-311-pytest-9.2.0.pyc;src/superclaude/cli/asks/__pycache__/relay.cpython-311.pyc;
coupled sites: the artifact file sweep-json-readers.md
after: 14 lines
