argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py -q -p no:cacheprovider
exit code: 2
result: fail
complete: yes
summary: kind=pytest kept=13 of=14 truncated=no
raw: .dev/evidence/TASK-WF-part10C2Request-20261227-181649/t2-red-20261227T183113Z-7fe58f99.log sha256=7fe58f99c511735ce58b662faeee66c0a3005ec129b80f1dcb1c273c8b656e51 bytes=855 lines=14 redactions=0
@@ raw 2-14 sha256=905b4dd7272cbf0c78fe24168c01ad88330a404455528e05ac7e43059622cedb
==================================== ERRORS ====================================
_ ERROR collecting .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:58: in <module>
    @pytest.mark.parametrize("given", [case(places=(3,)), case(clean("c1"))])
                                       ^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:29: in case
    return rows.Case(record, TASK, DIFF)
           ^^^^^^^^^
E   AttributeError: module 'ftd.rows' has no attribute 'Case'
=========================== short test summary info ============================
ERROR .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 1.19s
