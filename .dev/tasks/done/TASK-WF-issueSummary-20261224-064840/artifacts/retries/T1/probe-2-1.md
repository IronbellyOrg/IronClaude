2941c6f8452fabe6ba41e4bd1e5698f843cbf3bb
family: rename-bracket-count
defect form: a rename check that counts brackets refuses a real id whose parameter holds a lone bracket, so its rename line is not read and a reused id raises nothing.
search: grep -n -E '_NODE_ID|RENAME_LINE|_rename' scripts/ci_selection.py tests/ci_support/test_selection_check.py
before (attempt 2 tree):
scripts/ci_selection.py:970 NODE_ID; :973 _rename with the bracket count at :982; :1006 load_expected
tests/ci_support/test_selection_check.py:1145-1148
coupled sites: the _rename docstring; the reuse check in load_expected
after:
scripts/ci_selection.py:971 _NODE_ID; :972 RENAME_LINE; :975 _rename (no bracket count); :1002 load_expected
tests/ci_support/test_selection_check.py:1145-1148, 1155, 1160
