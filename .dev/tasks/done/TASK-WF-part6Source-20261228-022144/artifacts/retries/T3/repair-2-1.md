65b0b62517164331ad305d3eeb5f9c5a134800f1
reviewed=5f9319e409aa132000f223ad2d4401d2e923f92f ref=r2-1
F2.1 sev=blocking trigger=B1 ac=T3.AC2 at=tests/pr_submit/test_static_grep.py:34 anchor="fails when a `scripts/*.sh` with a `gh` command line is missing from `_RESOLUTION_SCRIPTS`" chk=y,n,n,n family=gh-subcommand-list fix=match any gh subcommand in that test and add a self-check first=A1 origin=late: a script with only gh issue or gh label would not be counted.
applied tree=81c8af3cd4bab2b096a08b89141159e2c0ae2beb
