540ab9898ae9011dbc35e0d8b7893dfdc25fd8ef
A1 r1-1 F1.1 minor tests/issue_pipeline/test_handoff_cli.py:236 ac=T8.AC2 n,n,n,n In test_handoff_create_makes_no_network_call the refusing call asserts only exit code 1; the patched network function raises AssertionError, which CliRunner also turns into exit 1, so a network call on the refusing path would not be caught there (the held-path call above it does catch the same call).
A1 r1-1 F1.2 note tests/issue_pipeline/test_handoff_cli.py:161 ac=scope n,n,n,n The test named for a failed or blocked outcome only exercises failed; blocked is not run.
