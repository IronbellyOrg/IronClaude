5a02bfac5d2d3bd9e9bc319c22570d2d346a8477
A1 r1-1 F1.1 note tests/issue_watch/test_cli.py:1699 ac=scope amiss:n,false:n,harm:n,constraint:n the no-mtime check runs through run_readonly and snapshot over a writable state directory, the same pattern as the existing status test; no state directory is actually made read-only (an optional chmod 0o500 variant would add that)
