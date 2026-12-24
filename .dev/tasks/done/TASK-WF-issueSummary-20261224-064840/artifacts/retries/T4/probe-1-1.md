dad577c70f8575b867b924ec86638edd2443d657
family: duplicate-rename-claim
defect form: a text says two rename lines that share an old id or a new id are an input error, but the same rename written twice collapses into one dictionary key and is accepted.
search: grep -rn -E 'rename line|more than one rename|_rename' scripts/ci_selection.py tests/ci_support/test_selection_check.py docs/developer-guide/test-suite-and-ci.md
before:
scripts/ci_selection.py:988 load_expected docstring states the rule
scripts/ci_selection.py:1002-1008 the check reads the dictionary keys, so identical lines are seen once
tests/ci_support/test_selection_check.py:1360-1372 reuse test has no identical-line row
docs/developer-guide/test-suite-and-ci.md:90 guide states the rule
coupled sites: scripts/ci_selection.py:996-1001 (how lines are collected)
after:
scripts/ci_selection.py:997-1012 rename pairs are collected per line, so a repeated line raises
scripts/ci_selection.py:988 and docs/developer-guide/test-suite-and-ci.md:90 unchanged and now true
tests/ci_support/test_selection_check.py:1358-1361 has the identical-line row
