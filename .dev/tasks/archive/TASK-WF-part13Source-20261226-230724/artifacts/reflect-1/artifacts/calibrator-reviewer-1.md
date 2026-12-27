# Blind calibration of reviewer 1's card

Helper: p13-cal-r1 (agent type confidence-calibrator, model alias sonnet). Reply received 2026-12-26T23:28:31Z, saved word for word below.

The message to team-lead was blocked by the launch-level guard hook (this session may not message other agents), so I did not retry and the result is here.

Reviewer 1 card score: 0.74. That is under the rubric's 0.85 floor, so I recommend escalation. The score is low because the card is thin, not because its two blocking findings are wrong.

Citation grounding 0.85: all six findings cite relevant plan or source lines, but the header's verdicts on the first-pass card give no evidence (I did not read that card).
Coverage completeness 0.75: no list of what was checked and no requirement-by-requirement coverage.
Deviation-classification clarity 0.80: each finding has one severity and category, but two are only "other". F3 looks under-graded: taken literally, the plan's required failing test run (line 100) cannot happen.
Risk surface coverage 0.70: covers failing checks, empty tests and a wrong guide sentence; says little about what else could break for users.
Recommendation actionability 0.60: only F1 and F5 name a clear fix, and neither says how to confirm it. F5's suggested search pattern finds nothing if the plan's literal-text flag (-F) is kept.

Confidence that each finding is correct:
F1: the old two-copies test fails after Task 1, because the advice then prints at test line 944.
F2: inside that function only installer line 274 reads the rename map; line 276 does not.
F3: confirmed by the guard at installer line 509; a quiet second run also needs install records.
F4: confirmed by installer lines 451 and 509.
F5: the hyphen search cannot match the underscore names.
F6: no new test reads the message, but plan line 78 already fixes the three return messages, so the gap is weak.

```yaml
calibration:
  per_finding:
    F1: 0.97
    F2: 0.90
    F3: 0.95
    F4: 0.93
    F5: 0.90
    F6: 0.45
```

Nothing was run; these checks come from reading the plan, source, installer, defaults file and tests.
