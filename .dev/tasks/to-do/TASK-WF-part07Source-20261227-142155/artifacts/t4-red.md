argv: timeout 200 uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=79 of=80 truncated=no
raw: .dev/evidence/TASK-WF-part07Source-20261227-142155/t4-red-20261227T144754Z-cf93822a.log sha256=cf93822a6fc427c86e16731f0812f8a408499b5231cea9a017d47cc60599015a bytes=6613 lines=80 redactions=0
@@ raw 2-80 sha256=d2059bf9e22556ea49305a052127dc170fda9159837196863d28c5c073aef427
=================================== FAILURES ===================================
_____________ test_a_scored_run_starts_no_side_while_verify_fails ______________
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:118: in test_a_scored_run_starts_no_side_while_verify_fails
    code, models, out = bench(pilot=False, judge=judge_of([]))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py:973: in go
    code = run.run_cases(folder, **{"pilot": True, "work": work, **more})
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/run.py:189: in guarded
    return command(folder, **more)
           ^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/run.py:592: in run_cases
    record = sides.run_side(case, side, repeat, plan, folder, place, code)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:117: in <lambda>
    monkeypatch.setattr(sides, "run_side", lambda *a: pytest.fail("a side was started"))
                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: a side was started
---------------------------- Captured stdout setup -----------------------------
frozen: 16 inputs, overall 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
____ test_a_file_changed_between_two_sides_stops_the_run_before_the_second _____
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:134: in test_a_file_changed_between_two_sides_stops_the_run_before_the_second
    assert code == 2 and len(started) == 1 and not seen and "changed: prompts/judge.md" in out.err
E   assert (0 == 2)
---------------------------- Captured stdout setup -----------------------------
frozen: 16 inputs, overall 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
_____ test_a_file_changed_while_the_last_sides_are_judged_refuses_the_run ______
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:147: in test_a_file_changed_while_the_last_sides_are_judged_refuses_the_run
    assert code == 2 and len(seen) == 2 and "changed: prompts/judge.md" in out.err
E   assert (0 == 2)
---------------------------- Captured stdout setup -----------------------------
frozen: 16 inputs, overall 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
_ test_result_lines_of_another_freeze_are_neither_run_scored_nor_reported[another freeze] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:155: in test_result_lines_of_another_freeze_are_neither_run_scored_nor_reported
    assert (folder / "results.freeze").read_text() == used + "\n"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1058: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1044: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-4728/test_result_lines_of_another_f0/folder/results.freeze'
---------------------------- Captured stdout setup -----------------------------
frozen: 16 inputs, overall 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
_ test_result_lines_of_another_freeze_are_neither_run_scored_nor_reported[the record deleted] _
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:155: in test_result_lines_of_another_freeze_are_neither_run_scored_nor_reported
    assert (folder / "results.freeze").read_text() == used + "\n"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1058: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:1044: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-coder/pytest-4728/test_result_lines_of_another_f1/folder/results.freeze'
---------------------------- Captured stdout setup -----------------------------
frozen: 16 inputs, overall 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
___ test_the_report_holds_both_hashes_above_the_verdict_and_prints_as_before ___
.dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py:176: in test_the_report_holds_both_hashes_above_the_verdict_and_prints_as_before
    assert (folder / "results.md").read_text() == (
E   AssertionError: assert '# Result\n\nPASS\n' == '# Result\n\n...713\n\nPASS\n'
E     
E       # Result
E       
E     - Freeze hash recorded before the run: 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
E     - Freeze hash computed now: 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
E     - 
E       PASS
---------------------------- Captured stdout setup -----------------------------
frozen: 16 inputs, overall 0b973a8e37498b67fe2e8cbd5aed32bce008467909070adcbae232b07b73a713
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_scored_run_starts_no_side_while_verify_fails
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_file_changed_between_two_sides_stops_the_run_before_the_second
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_a_file_changed_while_the_last_sides_are_judged_refuses_the_run
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_result_lines_of_another_freeze_are_neither_run_scored_nor_reported[another freeze]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_result_lines_of_another_freeze_are_neither_run_scored_nor_reported[the record deleted]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_freeze.py::test_the_report_holds_both_hashes_above_the_verdict_and_prints_as_before
6 failed, 46 passed in 12.40s
