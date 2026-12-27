argv: uv run pytest tests/hooks/test_shell_scanner_copies.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=19 truncated=no
raw: .dev/evidence/TASK-WF-part09Source-20261227-005639/t1-red-20261227T011809Z-ea29ff99.log sha256=ea29ff995572b94c71694308fcb1d12d7db66160792a42b3142ae22c8021447d bytes=1810 lines=19 redactions=0
@@ raw 2-10 sha256=89571a43766a4398e27c6a0bf279839c21e325d336fdcd930f5b491623ba4daa
=================================== FAILURES ===================================
____________ test_scanner_copies_differ_only_in_the_allowed_places _____________
tests/hooks/test_shell_scanner_copies.py:109: in test_scanner_copies_differ_only_in_the_allowed_places
    assert places == ALLOWED
E   assert [((), ('    i...n(o)',)), ...] == [((), ('    i... }; d-- }',))]
E     
E     At index 1 diff: (('function sep(o) { endword(o); need[o] = !noc[o]; wrap[o] = ""; parg[o] = 0; skn[o] = 0; tst[o] = 0 }',), ('function sep(o) { endword(o); fin(o); need[o] = !noc[o]; wrap[o] = ""; parg[o] = 0; skn[o] = 0; tst[o] = 0 }',)) != (('    if (!need[o]) return',), ('    if (!need[o]) { if (isorca[o]) track(o, w); return }',))
E     Left contains one more item: (('    while (d >= 1) { if (iscmd(ct[d])) endword(d); d-- }',), ('    while (d >= 1) { if (iscmd(ct[d])) { endword(d); fin(d) }; d-- }',))
E     Use -v to get more diff
@@ raw 17-19 sha256=f8e6e797c26a2c08a4bde08c2baa305466bee4c2c778bb3520628a038eb971c7
=========================== short test summary info ============================
FAILED tests/hooks/test_shell_scanner_copies.py::test_scanner_copies_differ_only_in_the_allowed_places
1 failed, 4 passed, 1 warning in 7.91s
