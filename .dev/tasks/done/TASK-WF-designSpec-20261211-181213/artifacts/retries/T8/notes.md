ddc2cc49262017af53742fd83bf827f5a1cb0dda
A1 r1-1 F1.1 note tests/lifecycle/test_launch_paths.py:1089 ac=T8.AC1 n,n,n,n a comment cites commands.py:55 for "the relay passes --run <P>"; the return is at asks/commands.py:54 (line 55 is the bound-case return). Wrong line number on a true statement.
A1 r1-1 F1.2 note tests/lifecycle/test_launch_paths.py:331 ac=T8.AC3 n,n,n,n the sweep drops foreign transcripts first, so own_project_asks never receives a foreign ask in this row; the docstring says the sweep is the guarded layer and ASK_H proves the ledger Run filter.
A1 r1-1 F1.3 note tests/lifecycle/test_launch_paths.py:343 ac=T8.AC1 n,n,n,n R6 parses the --send JSON bare, so a non-JSON output would fail without the row prefix; the other assertions carry row.explain().
