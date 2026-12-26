Implementer claims for attempt 2 of Task 3 (not verified text; the review is in review-2.md).
1. Moved the pattern-building half of discover_succeeded_slots (commands.py) into preflight.worker_file_patterns, unchanged, and made the resume code call it (T3.AC1, T3.AC2).
2. Added check_filename_template in preflight.py with the rule name output.filename_template; run_preflight calls it after the worker count is lowered (T3.AC3, T3.AC4).
3. The check builds the patterns with the moved helper, then adds two tests of its own: two workers must not share a file name, and no worker's name may fit another worker's pattern.
4. For the second test it samples two names per worker pair: the name with the model name "slot", and the name with a model name that starts with the other worker's two-digit number and a hyphen.
5. After review r1-1: names are compared after the path is resolved inside the folder (for x/../ templates), and the comment about the sampling limit was reworded.
6. After review r2-1 (the repair): the pattern test also uses the resolved names (for ./ templates).
7. What stayed wrong: the patterns themselves keep the literal ./ or x/../ text, so a resolved name is only ever compared with unresolved patterns; and the comment still promises that resume refuses every clash the sampling misses.
8. Why this route: it reuses resume's own pattern builder, so the check and resume cannot disagree on the plain cases.
9. Each fix was local to the case the review named; the family (names seen two ways: as written and as resolved) was never closed in one design.
