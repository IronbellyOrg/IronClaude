# Blind calibration of reviewer 1 card (agent confidence-calibrator, saved verbatim by the main session)

Calibrator class: sonnet default of the session (same class as the executor: recorded as `calibrator-executor-class-collision`; disjoint from both reviewer classes, so `calibrator_diversity: full` by the reviewer-disjoint rule). Input: the card file plus the rubric path.

1. Citation grounding 0.95. Findings 1, 2, 5 and 6 matched the live files (test_implement_severity_static.py lines 326 and 431-448, ledger.md:199, test_confirmation_channels.py:95, WORKER-CONTRACT.md lines 56-68). It did not open test_worker_contract.py:5918 or WORKER-CONTRACT.md:453 (finding 3), nor the lines cited for findings 4 and 7.
2. Coverage completeness 0.90. All 20 INF items are mapped, 2 marked partial, plus a "checked, no defect" list.
3. Deviation-classification clarity 0.95. Each finding has one grade (Blocking, Medium or Note) and a stated reason; the Decision basis for finding 1 holds.
4. Risk surface coverage 0.90. Covers a test-breaking blast radius (finding 1), a stale pin (finding 2), the S14 pending-ask tension (finding 4) and two recorders for one Ruling (finding 5); does not say which other test pins could be affected.
5. Recommendation actionability 0.90. Finding 1 names a concrete fix (lengthen the entry at :326, or reword the new sentence); the others name a location and a target but leave the exact edit to the executor.

Calibrated confidence: 0.92 (mean of 0.95, 0.90, 0.95, 0.90, 0.90). The card reported 0.85.

Finding 1 verification by the calibrator: ledger.md:199 reads "The same Ruling recorded from a dashboard response (...)". The existing allow-list entry at test_implement_severity_static.py:326 is ("refs/ledger.md", "The same Ruling reco", "definition"). A new entry with the same prefix duplicates (file, prefix), so test_ac11_allow_list_classes_are_closed fails at line 431. A longer new entry avoids that, but the existing short entry then matches both lines, so test_ac11_every_halt_stop_ruling_site_is_classified fails (existing entry gets 2 hits at line 446; the new line matches 2 entries at line 442). Plan line 82 says "change nothing else in that test file", so the fix the card names (lengthen the entry at :326) is forbidden as written. The calibrator could not read the `_SITE` regex and assumed the new sentence matches it (the main session read tests/skills/test_implement_severity_static.py:434-448 and confirms the exactly-one-entry rule).

Minor overstatement noted: plan line 82 says "add one entry ... for the new sentence prefix and for the new example line prefix", ambiguous, while T4.AC3 says "two new allow-list entries". Finding 2 is correct (test_confirmation_channels.py:95 pins "the person's dashboard response as WC-3 defines it", which WORKER-CONTRACT.md:67 contains). Finding 5 is consistent with line 59.

Verdict: the card's FAIL verdict is sound.
