| Path | Category | Reason |
|---|---|---|
| src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py | touched | The script defines `SCOPE_NOTE`, uses it when rendering the list, and names it in two docstrings. |
| tests/skills/test_issue_allowed_files.py | touched | The tests access `iaf.SCOPE_NOTE`, and one test name contains `scope_note`. |
| src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py | touched | The evaluation's sample issue says the constant is named `SCOPE_NOTE`, which would no longer describe the script after the rename. |