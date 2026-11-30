61f7f5a380fabf0b42957d0c9f40447b4dfd935a
Implementer claims (A2): rewrote score.py so attribute() accepts the served line from the request to the window end (no 3 s cap),
the baseline ignores REQUEST lines, grade() holds the outcome and score decision and gives FORMAT-INVALID a score 0,
results.md carries observed served id, evidence source, effort and context columns, and the selftest has 13 cases.
Chose a single grade() function so the selftest can assert the FORMAT-INVALID outcome and score.
Believed met: T1.AC1 (six files plus gold.json, 18 values), T1.AC2 (selftest, 13 ok lines), T1.AC3 (8 differing questions).
Not believed met: nothing known; the format-invalid family was fixed twice in the same function.
