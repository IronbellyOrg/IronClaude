review: 2 of 4

Verdict: FAIL. One independent read-only reviewer on `TASK-WF-removeFixCore-20261227-192709`.

F1 Blocking (Decision): at plan line 65, a run without the fix that writes no result file is not marked broken, although source line 49 says any such run is `broken`; line 62 sends its tests to `inconclusive`, and `proof.py:99` then treats the case as finished. Fix: at line 65 write "any run, with or without the fix, that writes no result file and was not stopped by the time limit is `broken`; the reason holds the exit code"; at line 62 limit "a file that cannot load" to a file whose result file exists and holds the load error; add an acceptance check for a run without the fix that writes no report.

F2 Medium: plan line 36 sets `since` without a time of day, so git would fill in the current time. Fix: `"2026-11-27 00:00:00 +0000"`.
F3 Medium: the rule file has no `frozen_extra` list, which `common.py:3-4` requires of a check that imports from `src/`. Fix: the same list as `rules/weaker_tests.json`.
F4 Medium: plan line 32 does not cover a change of file type (`T`). Fix: `git rm` for status `A`, `git checkout` for every other status, removals first.
F5 Medium: tests before code is stated only for Task 1. Fix: add the sentence to Task 2.
N1 Note: say that `tests/**/test_*.py` includes files directly under `tests/`.
N2 Note: use `git --literal-pathspecs`.
N3 Note: say that the flag evidence and the broken reason go through `redact`.
N4 Note: Task 1 names state `broken` before a row exists.
