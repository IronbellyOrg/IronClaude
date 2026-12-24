Implementer claims.
- Built two one-seat templates (grader-a tier5a, grader-b tier5c), the evaluated-arms file and the decision note, plus tests in tests/review/test_review_panel.py.
- AC1: decision note quotes the branch and numbers; evaluated file lists the passing arms (fix pass added qwen4-max).
- AC2: validate, resolve and grader selection tested per judge model. AC3: review tests and alias-policy test pass.
- Why this way: templates only for setups a plain panel resolve returns; wording in the note about where qwen4-max can be seated was written from the single-judge case.
