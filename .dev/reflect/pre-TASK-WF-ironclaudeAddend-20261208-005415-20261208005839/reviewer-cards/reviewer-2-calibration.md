# Blind calibration of reviewer 2 card (agent confidence-calibrator, saved verbatim by the main session)

Calibrator class: sonnet default of the session (same class as the executor: `calibrator-executor-class-collision`; disjoint from both reviewer classes, `calibrator_diversity: full` by the reviewer-disjoint rule). The calibrator did not use the card's self-reported 0.92.

| Dimension | Score | Why |
|---|---|---|
| Citation grounding | 0.95 | Every line number opened matched: plan lines 19, 82, 115, 138 and 143; test_confirmation_channels.py lines 47-48 and 173-179; test_implement_severity_static.py lines 326, 429-431 and 441-448. The matrix and INF- coverage references were not checked. |
| Coverage completeness | 0.90 | All 20 requirements are mapped, the two partial ones are flagged. The card ran no commands, and its note 5 admits the matrix is only a sample. |
| Deviation-classification clarity | 0.90 | Each finding has one grade and one stated affected action. Finding 3's "Missing" label is debatable. |
| Risk surface coverage | 0.85 | Found two real test-interaction failures and a self-dirtying evidence step. Missed that Task 4 says "add one entry" in its body but "two new allow-list entries" in T4.AC3. |
| Recommendation actionability | 0.85 | Each finding names a location and the action it blocks. Findings 1 and 2 say what must change but give no concrete fix such as the new prefix text or the exact exemption rule. |

Calibrated confidence: 0.89 (mean 4.45 over 5). That is 0.03 below the self-reported 0.92.

Blocking findings, checked against the files:

1. Confirmed. ledger.md line 199 starts "The same Ruling recorded from a dashboard response". The existing allow-list entry "The same Ruling reco" (test_implement_severity_static.py:326) is a substring match. A new sentence with the same opening would match that entry too (2 hits; the test requires exactly 1 hit per entry, lines 441-448). A longer distinct entry would make the new line match 2 entries (the test requires exactly 1 entry per line). Either way the test fails unless the old entry is narrowed, and Task 4 says "change nothing else in that test file".
2. Confirmed, with one caveat. The Task 4 sentence contains "coordinator's relay", which matches the RELAY regex at test_confirmation_channels.py:47. It has none of "never", "not acceptance", "is not" or "not count", so test_no_rule_text_lets_a_coordinator_relay_count fails on ledger.md. Caveat: Task 7 exempts "a line that defines clause (c)"; a broad reading could cover this sentence, but the plan does not say so. The other relay lines traced (WC-17, the Plan approval bullet, the Scope bullet, qa.md line 254) each contain "never".
3. Confirmed as a gap in the plan text. source.md:30 requires independent per-task reviews plus a final review covering merge commit 9f048cc63 and the follow-up together. Plan line 19 mentions only "the independent final review", with no per-task reviews and no combined scope. Per-task review may happen inside the /sc:implement machinery, but the plan never states it, so "Missing" is defensible but not certain.
4. Confirmed. Task 9 says to stage, then write ./artifacts/final-state.log, then show `git status --porcelain -- .dev/tasks` with no untracked or unstaged entry. Writing that log after staging creates an untracked entry under the task package. The plan gives no re-stage step, so T9.AC3 cannot be met as written.

Not checked by the calibrator: the card's coverage rows INF-001 to INF-020 against source.md; no tests were run.
