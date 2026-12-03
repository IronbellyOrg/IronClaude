d40480c3760b19853028ae37621104559bd62a0d
family: ac4-test-edit
defect form: an existing test in tests/sweep/test_classify.py was edited, so "existing tests pass unchanged" does not hold
command: git grep -n -F 'blocked_question="q"' -- tests/sweep/test_classify.py
before: tests/sweep/test_classify.py:741:        row(contract=contract("blocked", reason="q", blocked_question="q")),
coupled sites: none (the only existing test that failed was test_rule1_without_orca_row_declines_unless_ruling_halt)
after: (no hits; test_classify.py is unchanged from the start snapshot)
