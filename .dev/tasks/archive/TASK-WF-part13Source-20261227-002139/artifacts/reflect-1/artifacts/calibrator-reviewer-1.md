# Blind calibration of reviewer 1's card

Helper: p13b-cal-r1 (agent type confidence-calibrator, model alias sonnet). Reply received 2026-12-27T00:35:05Z, saved word for word below.

Card score: 0.79
Escalate: yes

- Citation grounding: 0.90. Both findings cite real plan and source lines with the right content, though F1 also relies on guide lines 486 and 488 to 490, which it names in text but does not list as citations.
- Coverage completeness: 0.70. The card says it checked code, tests, defaults and guide, but gives nothing per requirement point or acceptance check, and does not discuss the changelog task or the closing search.
- Clarity of severity and category: 0.65. F1 is labelled MAJOR in the findings block while the summary calls it "one Medium guide gap", and its category is only "other"; F2's "contradiction" fits.
- Risk surface coverage: 0.85. It weighs the change to the install work list, the failing-test predictions, the rename removal and uninstall behaviour, but says nothing about existing users' settings or keeping a `false` value.
- Actionable recommendations: 0.85. Both claims point to the exact sentences at fault, but neither states a concrete replacement or plan edit (F2 only says the approver "should know").

F1 (confidence 0.82): plan line 111 orders the existing sentences on removal to be kept and drops "and no longer adds the pinned copy" beside them, so guide lines 486 and 488 to 490 would mislead a user who has only the unpinned copy, since installer lines 492 to 504 print the advice only when both are on; the unsure part is whether "existing sentences on what it removes" covers the "Run it only after" sentence, which the plan never mentions either way.

F2 (confidence 0.92): defaults line 58 does say "Third-party plugins IronClaude installs by default", the plan allows only line 41 to change (lines 20 and 54), and neither the kept-places list (plan lines 86 to 90) nor any task records that sentence.

Per finding: F1 0.82, F2 0.92

Missed: nothing blocking found; the card does not note that plan line 141's and line 122's "Start state" lines are boilerplate, which has no effect on the outcome.

I ran nothing and did not check the tests, the changelog or the card's predictions about which tests fail.
