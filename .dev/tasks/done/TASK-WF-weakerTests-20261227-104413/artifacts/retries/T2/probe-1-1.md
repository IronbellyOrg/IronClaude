ccdfb7e7d627eb3c8b6f9a4d847e97155151c39c
family flaky-prepare-test
search: grep -n "draw" .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py
before: the prepare test used the real draw over clock-dependent commit ids
after: common.draw is replaced by a fixed order in that test
