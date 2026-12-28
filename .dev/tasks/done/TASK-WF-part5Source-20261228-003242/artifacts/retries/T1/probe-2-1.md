96ee162c1982ca927d7d0796fe8a6eb18bbbe747
family: repo-view-guard
defect form: the whole-file pattern's whitespace class also matches a line break
search: grep -n -F 'repo view' tests/pr_submit/test_static_grep.py
before: one whole-file pattern at line 546; the per-line pattern at line 36 is not affected
coupled sites: none
