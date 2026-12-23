f9de09736ec535a1c15654748b400c2ba3061cbd
family stale-line-cites
defect form: a line number into tests/paid/test_terminal_asks_real.py that was taken from the plan or from a read before the Task 3 docstring edit (2 lines added at 9 and 10), so it is 2 too small.
command: grep -nE "165 to 169|line 85|lines 165|lines 187|line 326" .dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/results.md
before-output: 23 ("lines 165 to 169"), 26 ("line 85"); the other cited lines of that file (187 to 193 and 326) were read after the edit and are live.
coupled sites: the C2 row (results.md line 23) and the C5 row (line 26) of the table; the diagnosis section cites test lines 187 to 193 and 326, already live.
after: 23 now reads "lines 167 to 171; 165 to 169 before the Task 3 docstring edit"; 26 now reads "line 87; line 85 before the Task 3 docstring edit". The old numbers remain only as the labelled pre-edit values; every live citation is current.
