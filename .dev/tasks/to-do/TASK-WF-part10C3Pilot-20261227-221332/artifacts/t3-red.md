argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=990 of=1089 truncated=yes
raw: .dev/evidence/TASK-WF-part10C3Pilot-20261227-221332/t3-red-20261227T224721Z-da838c70.log sha256=da838c702bb2b24e572c1e8d54822c1c9ea3c24c448e740cc8f5ccf9c246452b bytes=65711 lines=1089 redactions=0
@@ raw 3-958 sha256=ddd738edf69efb56db8daf822d80cce5248fd5675c71bb69796e9cb678716b55
=================================== FAILURES ===================================
_ test_the_scored_run_takes_a_real_pilot_report_and_prints_its_forecast_first __
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:377: in test_the_scored_run_takes_a_real_pilot_report_and_prints_its_forecast_first
    assert scored_command(piloted, brain) == 1 and len(brain.sent) == 1
E   assert (2 == 1)
E    +  where 2 = scored_command(<test_freeze.Tree object at 0x7410ce9fc250>, <test_pilot.AnyCase object at 0x7410ceb2c290>)
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_ test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[missing] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:394: in test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written
    assert scored_command(piloted, brain) == 1
E   assert 2 == 1
E    +  where 2 = scored_command(<test_freeze.Tree object at 0x7410cebf5f50>, <test_pilot.AnyCase object at 0x7410ce9cff90>)
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_ test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[unreadable] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:394: in test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written
    assert scored_command(piloted, brain) == 1
E   assert 2 == 1
E    +  where 2 = scored_command(<test_freeze.Tree object at 0x7410cea41c50>, <test_pilot.AnyCase object at 0x7410ce99b410>)
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_ test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change2] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:394: in test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written
    assert scored_command(piloted, brain) == 1
E   assert 2 == 1
E    +  where 2 = scored_command(<test_freeze.Tree object at 0x7410ceb10290>, <test_pilot.AnyCase object at 0x7410ceb11010>)
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_ test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change3] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:394: in test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written
    assert scored_command(piloted, brain) == 1
E   assert 2 == 1
E    +  where 2 = scored_command(<test_freeze.Tree object at 0x7410d018b650>, <test_pilot.AnyCase object at 0x7410cee0a910>)
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_ test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change4] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:394: in test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written
    assert scored_command(piloted, brain) == 1
E   assert 2 == 1
E    +  where 2 = scored_command(<test_freeze.Tree object at 0x7410ceaf0250>, <test_pilot.AnyCase object at 0x7410ce9a9250>)
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_ test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change5] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:394: in test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written
    assert scored_command(piloted, brain) == 1
E   assert 2 == 1
E    +  where 2 = scored_command(<test_freeze.Tree object at 0x7410d017a190>, <test_pilot.AnyCase object at 0x7410ce9cfc50>)
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_ test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change6] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:394: in test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written
    assert scored_command(piloted, brain) == 1
E   assert 2 == 1
E    +  where 2 = scored_command(<test_freeze.Tree object at 0x7410ce9fd4d0>, <test_pilot.AnyCase object at 0x7410ce9ff410>)
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_ test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change7] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:394: in test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written
    assert scored_command(piloted, brain) == 1
E   assert 2 == 1
E    +  where 2 = scored_command(<test_freeze.Tree object at 0x7410d017a490>, <test_pilot.AnyCase object at 0x7410d0009d50>)
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_ test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change8] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:394: in test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written
    assert scored_command(piloted, brain) == 1
E   assert 2 == 1
E    +  where 2 = scored_command(<test_freeze.Tree object at 0x7410cec12550>, <test_pilot.AnyCase object at 0x7410ceb83c10>)
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_ test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change9] _
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:394: in test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written
    assert scored_command(piloted, brain) == 1
E   assert 2 == 1
E    +  where 2 = scored_command(<test_freeze.Tree object at 0x7410ceb15e10>, <test_pilot.AnyCase object at 0x7410ceb3fc50>)
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
______ test_the_scored_run_needs_a_pilot_and_refuses_the_ruled_out_model _______
.dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py:400: in test_the_scored_run_needs_a_pilot_and_refuses_the_ruled_out_model
    assert scored_command(piloted, brain, pilot_given=()) == 2
E   assert 0 == 2
E    +  where 0 = scored_command(<test_freeze.Tree object at 0x7410d018b450>, <test_pilot.AnyCase object at 0x7410cee0ac90>, pilot_given=())
---------------------------- Captured stdout setup -----------------------------
planned calls: 8, at most 11; worst case: 66
---------------------------- Captured stderr setup -----------------------------
2026-01-01T00:00:00Z start A-p1-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p1-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p1-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start A-p2-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p2-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-p2-r1-disprove-1-a1 slot=1
2026-01-01T00:00:00Z end B-p2-r1-disprove-1-a1 valid
2026-01-01T00:00:00Z start fixed-fixed-r1-fixed-1-a1 slot=1
2026-01-01T00:00:00Z end fixed-fixed-r1-fixed-1-a1 valid
2026-01-01T00:00:00Z start A-p1-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-p1-r2-review-1-a1 valid
----------------------------- Captured stdout call -----------------------------
planned calls: 270; worst case: 1620
done: 180 repeats of 30 cases
----------------------------- Captured stderr call -----------------------------
2026-01-01T00:00:00Z start B-s03-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s03-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s03-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s03-r3-find-2-a1 valid
2026-01-01T00:00:00Z start B-s03-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s03-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s03-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s03-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s03-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s03-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s03-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s03-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s03-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s03-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s03-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s03-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s03-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s03-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s19-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s19-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s19-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s19-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s19-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s19-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s19-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s19-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s19-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s19-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s19-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s19-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s19-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s19-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s19-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s19-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s19-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s19-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s06-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s06-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s06-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s06-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s06-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s06-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s06-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s06-r3-review-1-a1 valid
2026-01-01T00:00:00Z start A-s06-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s06-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s06-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s06-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s06-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s06-r3-find-2-a1 valid
2026-01-01T00:00:00Z start B-s06-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s06-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s06-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s06-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s04-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s04-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s04-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s04-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s04-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s04-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s04-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s04-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s04-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s04-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s04-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s04-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s04-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s04-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s04-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s04-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s04-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s04-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s25-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s25-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s25-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s25-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s25-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s25-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s25-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s25-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s25-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s25-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s25-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s25-r3-review-1-a1 valid
2026-01-01T00:00:00Z start A-s25-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s25-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s25-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s25-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s25-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s25-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s17-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s17-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s17-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s17-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s17-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s17-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s17-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s17-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s17-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s17-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s17-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s17-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s17-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s17-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s17-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s17-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s17-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s17-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s13-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s13-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s13-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s13-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s13-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s13-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s13-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s13-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s13-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s13-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s13-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s13-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s13-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s13-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s13-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s13-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s13-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s13-r3-find-2-a1 valid
2026-01-01T00:00:00Z start B-s20-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s20-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s20-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s20-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s20-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s20-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s20-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s20-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s20-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s20-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s20-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s20-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s20-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s20-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s20-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s20-r3-review-1-a1 valid
2026-01-01T00:00:00Z start A-s20-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s20-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s11-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s11-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s11-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s11-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s11-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s11-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s11-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s11-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s11-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s11-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s11-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s11-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s11-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s11-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s11-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s11-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s11-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s11-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s21-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s21-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s21-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s21-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s21-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s21-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s21-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s21-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s21-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s21-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s21-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s21-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s21-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s21-r3-find-2-a1 valid
2026-01-01T00:00:00Z start B-s21-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s21-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s21-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s21-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s24-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s24-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s24-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s24-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s24-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s24-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s24-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s24-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s24-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s24-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s24-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s24-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s24-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s24-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s24-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s24-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s24-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s24-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s16-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s16-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s16-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s16-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s16-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s16-r3-find-2-a1 valid
2026-01-01T00:00:00Z start B-s16-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s16-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s16-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s16-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s16-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s16-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s16-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s16-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s16-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s16-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s16-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s16-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s14-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s14-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s14-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s14-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s14-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s14-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s14-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s14-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s14-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s14-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s14-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s14-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s14-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s14-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s14-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s14-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s14-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s14-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s23-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s23-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s23-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s23-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s23-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s23-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s23-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s23-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s23-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s23-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s23-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s23-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s23-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s23-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s23-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s23-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s23-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s23-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s22-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s22-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s22-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s22-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s22-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s22-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s22-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s22-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s22-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s22-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s22-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s22-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s22-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s22-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s22-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s22-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s22-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s22-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s26-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s26-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s26-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s26-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s26-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s26-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s26-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s26-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s26-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s26-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s26-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s26-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s26-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s26-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s26-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s26-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s26-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s26-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s15-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s15-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s15-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s15-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s15-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s15-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s15-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s15-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s15-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s15-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s15-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s15-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s15-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s15-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s15-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s15-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s15-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s15-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s27-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s27-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s27-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s27-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s27-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s27-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s27-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s27-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s27-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s27-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s27-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s27-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s27-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s27-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s27-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s27-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s27-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s27-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s10-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s10-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s10-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s10-r3-find-2-a1 valid
2026-01-01T00:00:00Z start B-s10-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s10-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s10-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s10-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s10-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s10-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s10-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s10-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s10-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s10-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s10-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s10-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s10-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s10-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s29-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s29-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s29-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s29-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s29-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s29-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s29-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s29-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s29-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s29-r3-review-1-a1 valid
2026-01-01T00:00:00Z start A-s29-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s29-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s29-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s29-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s29-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s29-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s29-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s29-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s01-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s01-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s01-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s01-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s01-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s01-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s01-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s01-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s01-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s01-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s01-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s01-r3-review-1-a1 valid
2026-01-01T00:00:00Z start A-s01-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s01-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s01-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s01-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s01-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s01-r3-find-2-a1 valid
2026-01-01T00:00:00Z start B-s18-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s18-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s18-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s18-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s18-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s18-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s18-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s18-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s18-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s18-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s18-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s18-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s18-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s18-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s18-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s18-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s18-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s18-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s30-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s30-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s30-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s30-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s30-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s30-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s30-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s30-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s30-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s30-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s30-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s30-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s30-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s30-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s30-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s30-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s30-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s30-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s05-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s05-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s05-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s05-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s05-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s05-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s05-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s05-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s05-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s05-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s05-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s05-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s05-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s05-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s05-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s05-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s05-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s05-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s02-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s02-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s02-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s02-r3-find-2-a1 valid
2026-01-01T00:00:00Z start B-s02-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s02-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s02-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s02-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s02-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s02-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s02-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s02-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s02-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s02-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s02-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s02-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s02-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s02-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s28-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s28-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s28-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s28-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s28-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s28-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s28-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s28-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s28-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s28-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s28-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s28-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s28-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s28-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s28-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s28-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s28-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s28-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s09-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s09-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s09-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s09-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s09-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s09-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s09-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s09-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s09-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s09-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s09-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s09-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s09-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s09-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s09-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s09-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s09-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s09-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s07-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s07-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s07-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s07-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s07-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s07-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s07-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s07-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s07-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s07-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s07-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s07-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s07-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s07-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s07-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s07-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s07-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s07-r1-review-1-a1 valid
2026-01-01T00:00:00Z start A-s12-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s12-r2-review-1-a1 valid
2026-01-01T00:00:00Z start A-s12-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s12-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s12-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s12-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s12-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s12-r1-find-2-a1 valid
2026-01-01T00:00:00Z start B-s12-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s12-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s12-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s12-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s12-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s12-r3-review-1-a1 valid
2026-01-01T00:00:00Z start B-s12-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s12-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s12-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s12-r2-find-2-a1 valid
2026-01-01T00:00:00Z start B-s08-r2-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s08-r2-find-1-a1 valid
2026-01-01T00:00:00Z start B-s08-r2-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s08-r2-find-2-a1 valid
2026-01-01T00:00:00Z start A-s08-r2-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s08-r2-review-1-a1 valid
2026-01-01T00:00:00Z start B-s08-r1-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s08-r1-find-1-a1 valid
2026-01-01T00:00:00Z start B-s08-r1-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s08-r1-find-2-a1 valid
2026-01-01T00:00:00Z start A-s08-r1-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s08-r1-review-1-a1 valid
2026-01-01T00:00:00Z start B-s08-r3-find-1-a1 slot=1
2026-01-01T00:00:00Z end B-s08-r3-find-1-a1 valid
2026-01-01T00:00:00Z start B-s08-r3-find-2-a1 slot=1
2026-01-01T00:00:00Z end B-s08-r3-find-2-a1 valid
2026-01-01T00:00:00Z start A-s08-r3-review-1-a1 slot=1
2026-01-01T00:00:00Z end A-s08-r3-review-1-a1 valid
________ test_a_whole_study_runs_from_its_freeze_to_a_result[True-PASS] ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:306: in test_a_whole_study_runs_from_its_freeze_to_a_result
    assert command(study, brain) == 0
E   assert 2 == 0
E    +  where 2 = command(<test_freeze.Tree object at 0x7410ce9e51d0>, <test_run.Brain object at 0x7410ce9e6a90>)
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_______ test_a_whole_study_runs_from_its_freeze_to_a_result[False-FAIL] ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:306: in test_a_whole_study_runs_from_its_freeze_to_a_result
    assert command(study, brain) == 0
E   assert 2 == 0
E    +  where 2 = command(<test_freeze.Tree object at 0x7410ced2e1d0>, <test_run.Brain object at 0x7410ce9e6090>)
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_____________ test_the_numbers_are_printed_before_the_first_launch _____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:323: in test_the_numbers_are_printed_before_the_first_launch
    assert "planned calls: 45" in seen[0]
                                  ^^^^^^^
E   IndexError: list index out of range
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_____________ test_a_run_stopped_by_hand_goes_on_where_it_stopped ______________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:328: in test_a_run_stopped_by_hand_goes_on_where_it_stopped
    assert command(study, whole) == 0
E   assert 2 == 0
E    +  where 2 = command(<test_freeze.Tree object at 0x7410cec07450>, <test_run.Brain object at 0x7410cec06510>)
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
__ test_a_program_that_does_not_start_stops_the_run_and_a_later_run_finishes ___
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:357: in test_a_program_that_does_not_start_stops_the_run_and_a_later_run_finishes
    assert command(study, brain) == 1
E   assert 2 == 1
E    +  where 2 = command(<test_freeze.Tree object at 0x7410ced58950>, <test_run.Brain object at 0x7410ced58490>)
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_________ test_a_frozen_file_changed_between_two_calls_ends_the_study __________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:396: in test_a_frozen_file_changed_between_two_calls_ends_the_study
    assert command(study, brain) == 1
E   assert 2 == 1
E    +  where 2 = command(<test_freeze.Tree object at 0x7410ceaf0310>, <test_run.Brain object at 0x7410ceaf08d0>)
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
____________ test_a_frozen_file_changed_after_a_stop_ends_the_study ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:406: in test_a_frozen_file_changed_after_a_stop_ends_the_study
    with pytest.raises(KeyboardInterrupt):
E   Failed: DID NOT RAISE KeyboardInterrupt
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
___________ test_a_start_refused_for_another_reason_records_nothing ____________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:422: in test_a_start_refused_for_another_reason_records_nothing
    with pytest.raises(KeyboardInterrupt):
E   Failed: DID NOT RAISE KeyboardInterrupt
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
_________ test_a_marker_with_another_root_hash_after_calls_is_recorded _________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py:438: in test_a_marker_with_another_root_hash_after_calls_is_recorded
    with pytest.raises(KeyboardInterrupt):
E   Failed: DID NOT RAISE KeyboardInterrupt
----------------------------- Captured stderr call -----------------------------
usage: run_study.py [-h] --study STUDY --model MODEL --effort EFFORT
                    [--upstream UPSTREAM]
run_study.py: error: unrecognized arguments: --pilot pilot-1
________ test_a_study_without_a_marker_is_refused_with_nothing_written _________
@@ raw 1056-1089 sha256=66486dc05572807b1a0fd1c40e506f29b90d52203df33ae17b94a55f8a5bd9ae
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_takes_a_real_pilot_report_and_prints_its_forecast_first
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[missing]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[unreadable]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change2]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change3]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change4]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change5]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change6]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change7]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change8]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_refuses_a_bad_pilot_report_with_nothing_written[change9]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_pilot.py::test_the_scored_run_needs_a_pilot_and_refuses_the_ruled_out_model
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_whole_study_runs_from_its_freeze_to_a_result[True-PASS]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_whole_study_runs_from_its_freeze_to_a_result[False-FAIL]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_the_numbers_are_printed_before_the_first_launch
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_run_stopped_by_hand_goes_on_where_it_stopped
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_program_that_does_not_start_stops_the_run_and_a_later_run_finishes
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_frozen_file_changed_between_two_calls_ends_the_study
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_frozen_file_changed_after_a_stop_ends_the_study
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_start_refused_for_another_reason_records_nothing
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_marker_with_another_root_hash_after_calls_is_recorded
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_study_without_a_marker_is_refused_with_nothing_written
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_finished_study_without_its_saved_calls_is_not_run_again[rows.jsonl]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_finished_study_without_its_saved_calls_is_not_run_again[checks.jsonl]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_reply_identifier_of_an_earlier_case_fails_the_later_repeat
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_missing_marker_after_calls_records_only_a_changed_frozen_file[True]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_a_missing_marker_after_calls_records_only_a_changed_frozen_file[False]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_an_emptied_calls_folder_is_refused[True]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_an_emptied_calls_folder_is_refused[False]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_call_evidence_lost_inside_its_folder_is_refused[True]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_call_evidence_lost_inside_its_folder_is_refused[False]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_run.py::test_an_earlier_failed_start_does_not_excuse_a_lost_attempt
32 failed, 59 passed in 23.07s
@@ cut 99 lines; see raw
