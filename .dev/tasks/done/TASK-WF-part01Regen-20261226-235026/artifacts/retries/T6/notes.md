d7eb33903ca06293187194b36f125e8c97adf7d5
A1 r1-1 F1.1 minor src/superclaude/cli/dev_archive/core.py:325 ac=scope n,n,n,n While Task 6 was open, three failures of the full test run were fixed: `1 << 20` became `1024 * 1024` in core.py and cli.py (a Decide test reserves the number 20 as a result code), and tests/dev_archive/test_cli.py now sets its own umask. The task asks for neither change.
