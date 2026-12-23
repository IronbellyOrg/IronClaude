7757629ccbce02f24c2c4e613551591bb5d5cde0
family: ac1-sessions-fixture
defect form: a test fixture for the three-worktree AC never adds the five sessions the AC names, so the clause "and five sessions" has no evidence.
command: grep -n -E -e 'five sessions|orca_rows' -- tests/sweep/test_probes_allowlist.py
before:
tests/sweep/test_probes_allowlist.py:1096:    by_dispatch = {o.dispatch: o for o in inp.orca_rows}
tests/sweep/test_probes_allowlist.py:1271:    assert len(inp.orca_rows) == 60
coupled sites: the first Task 7 test (three worktrees with bound packages and a finished one); the existing captured-run fixture _stock_captured supplies five sessions through collect.
after:
1096:    by_dispatch = {o.dispatch: o for o in inp.orca_rows}
1271:    assert len(inp.orca_rows) == 60
1288:    assert len(inp.orca_rows) == 60  # a row the cap cut keeps its identity
1361:    assert len(inp.orca_rows) == count
1392:    assert one.orca_rows == many.orca_rows
1394:    assert len(one.orca_rows) == 101
1425:    assert len(inp.orca_rows) == 20
1460:    assert len(inp.orca_rows) == 30  # a row the time budget cut keeps its identity
1510:    assert len(inp.orca_rows) == 6  # every row keeps its identity
1660:    assert len(inp.orca_rows) == count
1661:    assert {o.dispatch for o in inp.orca_rows} == {did(i) for i in range(count)}
1683:    assert {o.dispatch for o in inp.orca_rows if o.run == RUN1} == set(first)
1684:    assert {o.dispatch for o in inp.orca_rows if o.run == RUN2} == set(second)
1709:    assert len(inp.orca_rows) == 6 and inp.truncated is False
1732:    assert len(inp.orca_rows) == 2 and inp.truncated is False
1773:    assert len(inp.orca_rows) == (3 if second == "c1" else 2)  # the pages read stay
1789:    assert len(inp.orca_rows) == 100  # page one stays; page two was not read
1819:    assert len(inp.orca_rows) == probes.WORKER_LIST_MAX_PAGES == 50
1907:    assert len(inp.orca_rows) == 100
4941:    assert len(inp.orca_rows) == 5  # the five sessions of the captured Run
