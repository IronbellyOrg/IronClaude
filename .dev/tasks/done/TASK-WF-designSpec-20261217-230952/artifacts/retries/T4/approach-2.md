890a827ef3c4c6dcdcadfed324daebcb6da47e7a
Implementer claims (not evidence). Attempt A2 = the fix pass and one repair after the A1 review.
1. Built: baseline.py (reads each log up to its frozen boundary and runs detect_asks over each labelled ask's exchange), baseline-results.json (its output) and summary.py (writes summary.md from the settled files and the results).
2. Why: the task asks for per-form and per-route misses against the unedited detectors, heuristic precision and recall, the T8 share, the hash comparison and a verdict, all from the settled files.
3. A2 fix pass: the miss columns now count not reported, invented and wrongly settled asks; the route table has measured heuristic hits; T8 covers all 233 asks. Repair: two file asks that the settled notes name as the same decision as a reported marker count as reported.
4. Believed met: T4.AC1 (tables, precision, recall, T8 share, hash result, verdict line), T4.AC2 (every observed form has a route or a failed-criteria entry), T4.AC3 (proof blocked if a prefix hash changed).
5. Known weakness the A2 re-review found: the incorrect-merge row prints 0 for a measurement that cannot be non-zero, while the settled notes name decisions that the sweep reports as several asks.
