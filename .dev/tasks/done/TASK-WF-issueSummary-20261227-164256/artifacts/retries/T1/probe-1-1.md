f581af499363b602a6962b4460012033327c13ab
defect form: a failure report the pattern does not match
command: grep -n -E "FAILURE_PATTERN|failed|failures|errors" src/superclaude/pm_agent/self_check.py
before: pattern at self_check.py needs digits directly before failed|failures?|errors?; cross set holds U+274C U+2717 U+2718 only
coupled: the parametrized rejection list in tests/unit/test_self_check.py
after: pattern covers "tests failed", "failures=N", "failing", U+2715, U+2716
