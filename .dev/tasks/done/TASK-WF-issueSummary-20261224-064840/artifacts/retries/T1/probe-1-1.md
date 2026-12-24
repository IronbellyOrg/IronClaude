2941c6f8452fabe6ba41e4bd1e5698f843cbf3bb
family: rename-split-inside-parameter
defect form: a split at " -> " inside a test's parameter is accepted as two whole node ids, and a comment says it is not.
search: grep -n -E '_NODE_ID|RENAME_LINE|_rename' scripts/ci_selection.py tests/ci_support/test_selection_check.py
before:
scripts/ci_selection.py:970 _NODE_ID definition
scripts/ci_selection.py:972 RENAME_LINE
scripts/ci_selection.py:975 _rename (977 fullmatch)
scripts/ci_selection.py:998 load_expected uses _rename
tests/ci_support/test_selection_check.py:1143-1145, 1149
coupled sites: the comment at scripts/ci_selection.py:971; the plain example at tests/ci_support/test_selection_check.py:1132
after:
scripts/ci_selection.py:970 NODE_ID; :973 _rename (:982 bracket check); :1006 load_expected uses _rename
tests/ci_support/test_selection_check.py:1145-1148 (nested example at :1147)
