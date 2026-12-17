# Blind calibration of reviewer card 1 (class opus)

C = 0.84 (citation grounding 0.90, coverage completeness 0.85, deviation-classification clarity 0.80, risk surface coverage 0.85, recommendation actionability 0.80). Per finding: F1 0.85, F2 0.75, F3 0.80, F4 0.75, F5 0.85, F6 0.70, F7 0.85, F8 0.75, F9 0.85, F10 0.85, F11 0.90.

Calibrator notes: citations checked and matched; F4's `KeyError` at collection is the strongest concrete risk; F1's "cannot pass without breaking correct text" goes a little too far (an implementer can reword line 38); F2 and F6 claims of absence were not confirmed with a search tool.
