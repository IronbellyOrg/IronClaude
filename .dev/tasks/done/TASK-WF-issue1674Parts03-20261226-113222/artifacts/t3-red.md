argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=54 of=56 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/t3-red-20261226T122053Z-5532cd5c.log sha256=5532cd5c8c3b80abe6c1fb836ff7f64788d1a3badd7c8ec68f62253b5ad1b47d bytes=4267 lines=56 redactions=0
@@ raw 3-56 sha256=55f89f1da206c96a265e6542b7e604642f7056319f79b361dc5bfd50a8ec88f4
=================================== FAILURES ===================================
___________________________ test_fixed_after_landing ___________________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:345: in test_fixed_after_landing
    assert check("after-landing", fix, GOOD) == ("passed", "after-landing")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:343: in check
    return answer.check_fixed(repo, fix, row, fixed(*item, **more))
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_fixed'
____________ test_fixed_by_the_eleventh_newest_commit_is_not_shown _____________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:363: in test_fixed_by_the_eleventh_newest_commit_is_not_shown
    assert answer.check_fixed(repo, ids[-1], row, fixed("after-landing", ids[1], GOOD)) == ("failed:commit not shown", "")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_fixed'
__________________________ test_fixed_before_landing ___________________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:371: in test_fixed_before_landing
    assert answer.check_fixed(repo, fix, row, fixed("before-landing", landing, GUARD)) == ("passed", "before-landing")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_fixed'
___________________________ test_fixed_code_removed ____________________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:399: in test_fixed_code_removed
    assert check(1, LONG.strip()) == PASSED_REMOVED
           ^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:391: in <lambda>
    return lambda named, quote: answer.check_fixed(
                                ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_fixed'
_________________ test_code_removed_looks_at_every_cited_line __________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:413: in test_code_removed_looks_at_every_cited_line
    assert check(1, LONG.strip()) == STILL
           ^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:391: in <lambda>
    return lambda named, quote: answer.check_fixed(
                                ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_fixed'
______________ test_code_removed_never_accepts_the_landing_commit ______________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:432: in test_code_removed_never_accepts_the_landing_commit
    assert answer.check_fixed(repo, later, row, fixed("code-removed", landing, LONG.strip())) == (
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_fixed'
_______ test_fixed_never_passes_for_an_unresolved_path_or_without_proof ________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:443: in test_fixed_never_passes_for_an_unresolved_path_or_without_proof
    assert answer.check_fixed(repo, fix, lost, fixed(kind, named, GOOD)) == ("failed:unresolved path", "")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_fixed'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_fixed_after_landing
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_fixed_by_the_eleventh_newest_commit_is_not_shown
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_fixed_before_landing
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_fixed_code_removed
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_code_removed_looks_at_every_cited_line
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_code_removed_never_accepts_the_landing_commit
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_fixed_never_passes_for_an_unresolved_path_or_without_proof
7 failed, 101 passed in 28.45s
