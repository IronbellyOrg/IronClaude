argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=29 truncated=no
raw: .dev/evidence/TASK-WF-part10C2Request-20261227-181649/t4-red-20261227T184427Z-db5692cd.log sha256=db5692cd9d6cb79d9d35a08956bc5a522018c669a560e6a910a6c3b285298189 bytes=2242 lines=29 redactions=0
@@ raw 19-29 sha256=51caa3da525f75e6c6a0d70bc2040eeaca381894cce5e172d32d2e15d6cf9e8f
=================================== FAILURES ===================================
_____ test_the_row_files_name_no_model_family_and_the_documents_name_them ______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py:269: in test_the_row_files_name_no_model_family_and_the_documents_name_them
    assert [path for path in new if f"`{path}`" not in source("README.md")] == []
E   AssertionError: assert ['ftd/rows.py...ws_review.py'] == []
E     
E     Left contains 3 more items, first extra item: 'ftd/rows.py'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows.py::test_the_row_files_name_no_model_family_and_the_documents_name_them
1 failed, 1276 passed in 38.96s
