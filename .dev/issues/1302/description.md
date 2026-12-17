# Description given to /sc:issue --create

Reword the two WC-18 rule lines that issue 1091's research found unverified (follow-up of 1091). Issue 1091 is documentation only and forbids changes to rule text, scripts and tests, so the rewording is a separate issue. The two lines are 'list sessions (Orca or ListAgents)' and 'after a reasonable wait'; they sit in three files, and four tests quote them word for word: tests/skills/test_worker_contract.py:729,788 and tests/core/test_how_we_work_routing_table.py:1005,1018.
