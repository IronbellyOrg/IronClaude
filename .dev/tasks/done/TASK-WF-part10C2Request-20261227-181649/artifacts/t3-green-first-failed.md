argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=28 of=46 truncated=no
raw: .dev/evidence/TASK-WF-part10C2Request-20261227-181649/t3-green-20261227T183758Z-fcc4a4e4.log sha256=fcc4a4e4afd98e841b835e492d8fce62c3b9c97748f357ce52febe3b1420a194 bytes=3578 lines=46 redactions=0
@@ raw 19-46 sha256=47d2abb42e5050b1dc3ede99b6a7984371d217f8e3dcd302799c9c172afe106a
=================================== FAILURES ===================================
_______________ test_the_scorer_accepts_the_rows_of_both_methods _______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:240: in test_the_scorer_accepts_the_rows_of_both_methods
    assert scored(cases, made)["verdict"] in ("PASS", "FAIL")
           ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:235: in scored
    return robustness.verdict(built, labels, given, CHECKS, passrule.RULE, STUDY, ROOT)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:39: in verdict
    records = summaries(cases, rows, labels, study, root_hash)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:80: in summaries
    return [
.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:81: in <listcomp>
    _summary(scored[c], [kept[c, a, n] for a in _ARMS for n in _REPEATS], answers, largest) for c in sorted(scored)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:164: in _summary
    asked = [answer("catch", f) for f in today if valid and catch.in_place(f, places)]
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:164: in <listcomp>
    asked = [answer("catch", f) for f in today if valid and catch.in_place(f, places)]
             ^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:150: in answer
    raise NoVerdict(f"a missing {question} label: {identifier} {finding['id']}")
E   ftd.robustness.NoVerdict: a missing catch label: s1 F1.1
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_the_scorer_accepts_the_rows_of_both_methods
1 failed, 1275 passed in 55.45s
