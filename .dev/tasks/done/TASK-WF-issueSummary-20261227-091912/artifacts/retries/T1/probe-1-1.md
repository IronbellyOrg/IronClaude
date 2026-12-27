edf37a46cb974ef5621ef504fa3717c8690fda6c
family stale-plugin-text: a comment or docstring in a T1 file still describes the removed plugin copy.
search: grep -n -i -E "plugin copy|plugin mirror" tests/skills/test_implement_unattended_report.py tests/skills/test_git_protocol.py
before: test_implement_unattended_report.py:6, test_git_protocol.py:357; coupled: none
after: test_implement_unattended_report.py: no hit
