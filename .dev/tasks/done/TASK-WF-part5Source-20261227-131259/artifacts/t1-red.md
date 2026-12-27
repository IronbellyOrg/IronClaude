argv: uv run pytest tests/skills/test_release_testing_step_files.py -q -k reuse_lines
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=18 truncated=no
raw: .dev/evidence/TASK-WF-part5Source-20261227-131259/t1-red-20261227T131552Z-587b02d3.log sha256=587b02d3d6f3d1e893af1dfff9b84ae9f2e6a2039132fbb990960bd531f059fb bytes=1451 lines=18 redactions=0
@@ raw 2-9 sha256=764bf6bddf32d2fe9e2bc8dcef5e2b416044e884b9334d563c8c36e9887d35c3
=================================== FAILURES ===================================
_____ test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy ______
tests/skills/test_release_testing_step_files.py:530: in test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy
    assert [t for t in targets if "/v5.0.0/" in t] == []
E   AssertionError: assert ['docs/testin...ccsession.md'] == []
E     
E     Left contains 5 more items, first extra item: 'docs/testing/v5.0.0/user/D08-ccsession.md'
E     Use -v to get more diff
@@ raw 16-18 sha256=2e1a9984cf33bc3ca4df906ce12ef0f38c228ee3321f7e304f1727ad59a2319c
=========================== short test summary info ============================
FAILED tests/skills/test_release_testing_step_files.py::test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy
1 failed, 92 deselected, 1 warning in 0.23s
