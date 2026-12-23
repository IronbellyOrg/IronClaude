583457fedcae53c5f940b94baa1c285f9a9c3d89
A1 r1-1 F1.1 note tests/sweep/test_git_config_hole.py:314 ac=T4.AC1 n,n,n,n Test 1 sets the clean command to sh -c touch marker; cat, as the existing filter tests do, not hook(marker); the outcome does not depend on the command.
A1 r1-1 F1.2 note tests/sweep/test_git_config_hole.py:304 ac=scope n,n,n,n The helper uses 87 x characters so each whole path is 100 bytes; the size guard at line 316 shows the repository is over 8 MiB.
A1 r1-1 F1.3 note tests/sweep/test_git_config_hole.py:304 ac=scope n,n,n,n The index lines carry an explicit stage field (100644 blob 0 TAB path); the index-info form of update-index accepts it and the run passed.
