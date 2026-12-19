890a827ef3c4c6dcdcadfed324daebcb6da47e7a
Implementer claims (not evidence). Attempt A4 = brief 4 (adviser A, tie with adviser B) followed from a rebuilt tree; no repair was possible (two repairs already spent on this task).
1. Built: baseline.py with no cut anywhere (`slim` keeps whole records), full-source T8 text per settled form, per-ask option and field loss, and the sweep's own backward read (`_read_backward`, `_tail_from_bytes`) at every labelled ask and at each log boundary; summary.py with two new miss columns, sections 4.6, 4.7 and 10, a reason-code table and self-checks; baseline-results.json and summary.md.
2. Why: brief 4 asked for every miss kind to be measured on whole records, with a reason code on every dash or rule-made zero, and a generated audit.
3. Believed met: T4.AC1 (tables, precision, recall, T8 share, hash result, verdict line), T4.AC2 (route or failed criterion for every form), T4.AC3 (blocked if a prefix hash changed).
4. Known weaknesses the A4 review found: the section 6 cross-check gives a wrong reason for the 87 versus 57 gap; the section 10.2 count of `[:8]` uses includes three string literals of the checker itself.
