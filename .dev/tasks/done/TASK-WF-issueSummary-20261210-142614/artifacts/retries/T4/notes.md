eecf290a52216405e7f5f9ed3e55cbbdb028d844
A1 r1-1 F1.1 note tests/asks/test_run_discovery.py:307 ac=T4.AC1 n,n,n,n The --check diagnostics are asserted on result.output (stdout and stderr mixed), so the test does not prove they go to stderr (the code does at commands.py:83)
A1 r1-1 F1.2 note tests/asks/test_run_discovery.py:1 ac=scope n,n,n,n The new test module is 367 lines, over the soft "near 300 changed lines" sizing note of the plan; Task 4 requires the full matrix
