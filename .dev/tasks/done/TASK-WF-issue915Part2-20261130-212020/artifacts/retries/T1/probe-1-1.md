61f7f5a380fabf0b42957d0c9f40447b4dfd935a
Family attribution-window: defect form = a fixed seconds cap between the REQUEST line and the served line.
 command: grep -n -E "seconds=3|within 3 s" .dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py
 before: score.py:76 (the cap) and score.py:78 (its message)
 coupled sites: the selftest case "INVALID substituted" (served opus) must still be INVALID; the module docstring.
Family format-invalid: defect form = FORMAT-INVALID decided inline in main and with score None.
 command: grep -n -E "FORMAT-INVALID|score = None" .dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py
 before: score.py:102 (outcome) and the totals line that needs a score of 0 to count
 coupled sites: the totals computation and the selftest FORMAT-INVALID case.
Family table-columns: defect form = results table without the columns the plan names.
 command: grep -n -E "\| type|effort|context" .dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py
 before: score.py:113 (header) and the effort/context footer
 coupled sites: results.json rows (observed field), the md row builder.
Family baseline-rule: defect form = the baseline row rejected on a REQUEST line.
 command: grep -n -E "reqs:|named REQUEST line is in the baseline" .dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py
 before: score.py:62
 coupled sites: the selftest case "VALID weak baseline".
after: attribution-window
(no hits)
after: format-invalid
91:    """One result row. An INVALID attribution stays INVALID; a bad answer shape is FORMAT-INVALID with score 0."""
94:    score = None
100:                outcome, reason = "FORMAT-INVALID", "answer is not nine lines Q1..Q9: PASS|FAIL"
159:        ("FORMAT-INVALID outcome", grade(sol, "cardA", "Q1: PASS\nQ2: PASS", gold, t(2), t(6), good)["outcome"], "FORMAT-INVALID"),
160:        ("FORMAT-INVALID score is 0", grade(sol, "cardA", "Q1: PASS\nQ2: PASS", gold, t(2), t(6), good)["score"], 0),
after: table-columns
57:    """Return (outcome, reason, evidence lines, observed served ids) for one call."""
105:            "score": score, "effort": "inherited, not set", "context": "inherited, not set"}
123:    md = ["| type | card | requested id | expected native | observed served id | evidence source | outcome | score of 9 | effort | context | evidence |",
129:                  f"{r['outcome']} | {r['score']} | {r['effort']} | {r['context']} | {ev} |")
after: baseline-rule
(no hits)
