96ee162c1982ca927d7d0796fe8a6eb18bbbe747
family: repo-view-guard
defect form: the check for a repository argument, or the file list it reads, lets a bare call through
search: grep -rn "repo view" tests/pr_submit/test_static_grep.py
before: two patterns and one file list
coupled sites: the file docstring still names the fallback
