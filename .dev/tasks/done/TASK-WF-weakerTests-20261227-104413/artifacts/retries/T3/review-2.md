cb041e1e6148dca3aa6e1b2a917da2f9eee403af tree=none
F1.1 resolved
T3.AC1 met cases.json:3; T3.AC2 unmet F2.1; T3.AC3 met results/weaker_tests.pilot.jsonl:1; T3.AC4 met tests/test_weaker_tests.py:22
F2.1 sev=blocking trigger=B1 ac=T3.AC2 at=.dev/eval-workspaces/exp-proof-checks/weaker_tests/PLAN.md:16 anchor=.dev/eval-workspaces/exp-proof-checks/weaker_tests/check.py:165 chk=n,y,n,n family=plan-limit-overstated fix=say the removed check is one written nowhere else in the same file, and that a check moved to another file is flagged origin=late: the plan says "nowhere else in the change", the code looks only at the same file.
F2.2 sev=minor ac=T3.AC2 at=.dev/eval-workspaces/exp-proof-checks/weaker_tests/PLAN.md:24 anchor=.dev/eval-workspaces/exp-proof-checks/weaker_tests/check.py:270 chk=n,n,n,n family=pool-description-incomplete fix=say the 373 are the merged pull requests that change something a rule can read.
