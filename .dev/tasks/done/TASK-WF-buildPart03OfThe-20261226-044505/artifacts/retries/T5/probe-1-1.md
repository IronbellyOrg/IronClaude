088e667e8036a0bf3923fe0016bd3f1055236d93

## family stop-rule-wording
defect form: a sentence that says the run stops whenever PASS cannot be reached, or that incomplete means PASS can still be reached, while the stop tests the size line only
command: grep -n -E 'PASS can|PASS cannot|[Tt]he stop|stop test|stops with' .dev/eval-workspaces/exp-subtract-first/PLAN.md .dev/eval-workspaces/exp-subtract-first/run.py .dev/eval-workspaces/exp-subtract-first/tests/test_score.py .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
before:
.dev/eval-workspaces/exp-subtract-first/PLAN.md:15:stop test was checked by hand only (see "Limits").
.dev/eval-workspaces/exp-subtract-first/PLAN.md:42:The stop. There is no early PASS. When PASS can no longer be reached, even if every pair not yet run to the end
.dev/eval-workspaces/exp-subtract-first/PLAN.md:43:went as well as it still can, the run stops with FAIL. All four lines are still reported over the pairs that ran,
.dev/eval-workspaces/exp-subtract-first/PLAN.md:53:- FAIL: the same, and at least one line does not hold; or the stop was reached.
.dev/eval-workspaces/exp-subtract-first/PLAN.md:54:- incomplete: planned pairs have not run to the end and PASS can still be reached, or more than 3 pairs are left
.dev/eval-workspaces/exp-subtract-first/PLAN.md:75:- The stop test (`reachable` in `score.py`) was checked by hand only: its formula was worked through by hand and is
.dev/eval-workspaces/exp-subtract-first/PLAN.md:163:Limits of the figures: they hold only for the assumed values; left-out pairs and the stop are not simulated; the
.dev/eval-workspaces/exp-subtract-first/run.py:209:        *([] if score.reachable(lines, plan, drawn) else ["stop: PASS cannot be reached"]),
.dev/eval-workspaces/exp-subtract-first/run.py:235:        "Limits: the figures hold only for the assumed values; left-out pairs and the stop are not simulated. "
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:637:    assert "stop: PASS cannot be reached" in out.splitlines() and last(out) == "FAIL"
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:665:    assert "hold only for the assumed values" in out and "left-out pairs and the stop are not simulated" in out
coupled sites: PLAN.md paragraph The stop and the entries FAIL and incomplete of the three last words; PLAN.md In plain words and Limits name the stop test without stating its rule; run.py prints the line stop: PASS cannot be reached, which the task text fixes word for word and which is true whenever it is printed; tests read that line

after (stop-rule-wording):
.dev/eval-workspaces/exp-subtract-first/PLAN.md:15:stop test was checked by hand only (see "Limits").
.dev/eval-workspaces/exp-subtract-first/PLAN.md:42:The stop. There is no early PASS. The run stops with FAIL when the size line can no longer hold, even if every
.dev/eval-workspaces/exp-subtract-first/PLAN.md:54:- FAIL: the same, and at least one line does not hold; or the stop was reached.
.dev/eval-workspaces/exp-subtract-first/PLAN.md:55:- incomplete: planned pairs have not run to the end and the stop is not reached, or more than 3 pairs are left
.dev/eval-workspaces/exp-subtract-first/PLAN.md:76:- The stop test (`reachable` in `score.py`) was checked by hand only: its formula was worked through by hand and is
.dev/eval-workspaces/exp-subtract-first/PLAN.md:164:Limits of the figures: they hold only for the assumed values; left-out pairs and the stop are not simulated; the
.dev/eval-workspaces/exp-subtract-first/run.py:209:        *([] if score.reachable(lines, plan, drawn) else ["stop: PASS cannot be reached"]),
.dev/eval-workspaces/exp-subtract-first/run.py:235:        "Limits: the figures hold only for the assumed values; left-out pairs and the stop are not simulated. "
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:637:    assert "stop: PASS cannot be reached" in out.splitlines() and last(out) == "FAIL"
.dev/eval-workspaces/exp-subtract-first/tests/test_score.py:665:    assert "hold only for the assumed values" in out and "left-out pairs and the stop are not simulated" in out
