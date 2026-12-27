8d1f6c2cec5201ea18a595357c5cd06615d20ca5

## family: duplicate-count
defect form: the per-method stand-in token sum written outside `ftd/robustness.py`
command: grep -n -E 'or 0 for s in' ftd/result.py ftd/robustness.py
before: ftd/result.py:102, ftd/robustness.py:226
coupled sites: `numbers` in ftd/robustness.py (token totals TA and TB)
after: ftd/robustness.py, one line, in `stand_in_tokens`
