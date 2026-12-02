35f9db540f9e60ab84e27e28df2719183caae63f
Implementer claims (not evidence):
- Built the G-Q1 rule file (8 sections) and the analysis script rp-10-gq1-analyze.py (schedule, anonymize, analyze, selftest).
- Chose a non-inferiority rule with margin 0.10 and an interval-width condition (the minimum detectable effect 0.176), because the earlier confirming test's spread (n=25 per arm) only resolves differences near 0.10 to 0.18.
- Derived s = 0.221 from 20261117-confirm/RESULTS.md; cited BRIEF.md line 34 and set it aside as a different quantity.
- Chose 27 runs per arm (3 blocks x 9 inputs) from the input list, not from a runs-per-arm formula.
- Believed T5.AC1 and the "no result in the file" part of T5.AC2 are met; T5.AC3 needs the commit before Task 6.
