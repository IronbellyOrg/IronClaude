b882e81c3e7d3654a70349a1be2c03256719125c
A1 r1-1 F1.1 minor src/superclaude/cli/engine/cli.py:58-62 ac=scope n,n,n,n the overall status word is nothing_due when every project is controller_failed (the exit is still 1), and stays ran when candidates exist but every one was deferred; every word printed is in the allowed set
A1 r1-1 F1.2 minor src/superclaude/cli/engine/cli.py:55-57 ac=scope n,n,n,n an exception raised by run_workspace itself (for example PermissionError from the folder scan of an unreadable workspace) prints one stderr line, no JSON, and exits 1; an unlisted edge, not tested
