890a827ef3c4c6dcdcadfed324daebcb6da47e7a
Implementer claims (not evidence). Attempt A3 = brief 3 (adviser B) followed from a rebuilt tree, then one repair.
1. Built: baseline.py (adds ask ids, aliases, the marker count before the copy rule and the record position to each labelled ask), baseline-results.json, summary.py (decision groups from the settled notes, split and fold counts per form and route, section 4.5) and summary.md.
2. Why: brief 3 asked for the incorrect-merge count to come from what detect_asks returns and the groups the notes name; the repair widened the note rule (same, repeat, restate with an id; "Repeat of ... above" without an id).
3. Believed met: T4.AC1 (tables, precision, recall, T8 share, hash result, verdict line), T4.AC2 (route or failed criterion for every form), T4.AC3 (blocked if a prefix hash changed).
4. Known weaknesses the A3 re-review found: option loss for dispatch asks is left as "not measured" although `--options` is measurable; file-ask T8 text was cut at 6,000 characters.
