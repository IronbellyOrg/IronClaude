6aa74226d56bc85cf00c94759b094bcdf218dab8
family=scan-exception-width
defect: the flag-table exception accepts any table row
command: grep -n -E "startswith\(\"\|\"\)" tests/pr_submit/test_static_grep.py
coupled: tests/pr_submit/test_static_grep.py _commands and the accepted and rejected self-checks

family=scan-loose-exemption
defect: an excuse matches letters or a word anywhere
command: grep -n -E "_ID_SLOT|def _assigns" tests/pr_submit/test_static_grep.py
coupled: tests/pr_submit/test_static_grep.py _ID_SLOT, _assigns and the rejected self-check
