argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=29 truncated=no
raw: .dev/evidence/TASK-WF-part10C2Request-20261227-181649/t4-red-20261227T185812Z-614d6e6d.log sha256=614d6e6d84b7a1e30e5834cec15ce38344eec0dc8a8eefe2c45196416cf9e252 bytes=2242 lines=29 redactions=0
@@ raw 19-29 sha256=75bb18b1584d92e518b3fb6ec33a5e752ba6fa4e8162669fef0e0223250e81e8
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
1 failed, 1276 passed in 38.34s
