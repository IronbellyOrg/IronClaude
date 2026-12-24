a9c9e751aceaa2728dfc0ee88aaa167143834f42
family: overbroad-refusal-claim
defect form: a text says no candidate-only test that did not pass is accepted, although the new id of a rename line with an unchanged result is.
search: grep -n -E 'did not pass|accepts|neither|Neither' scripts/ci_selection.py
before:
scripts/ci_selection.py:1074-1075 check_compare docstring
scripts/ci_selection.py:1166 comment (already states the exception)
scripts/ci_selection.py:1196 problem line (lists refused tests only)
scripts/ci_selection.py:1318-1319 CHECK_EPILOG compare paragraph
scripts/ci_selection.py:2114 --expected help
coupled sites: the developer guide sentence on compare (Task 4 writes it)
after:
scripts/ci_selection.py:1074-1076 check_compare docstring (states the exception)
scripts/ci_selection.py:1167 comment; :1197 problem line
scripts/ci_selection.py:1319-1321 CHECK_EPILOG (states the exception)
scripts/ci_selection.py:2116-2117 --expected help (states the exception)
