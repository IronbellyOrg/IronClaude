b96b661fd2c36db3911e543acd2312560c315b34
A1 r1-1 F5.1 note src/superclaude/cli/issue_pipeline/cli.py:442 ac=T5.AC1 n,n,n,n --began-at is a free string and a bad value is refused with refused:bad_began_at (exit 1) instead of a click usage error
A1 r1-1 F5.2 note src/superclaude/cli/issue_pipeline/complete.py:58 ac=scope n,n,n,n the comment above END_STATUS does not name began_at (the module docstring does)
A1 r1-1 F5.3 minor tests/issue_pipeline/test_complete.py:154 ac=scope n,n,n,n no test runs failed, blocked and partial outcomes with began_at="ready"; the code path is outcome-independent
