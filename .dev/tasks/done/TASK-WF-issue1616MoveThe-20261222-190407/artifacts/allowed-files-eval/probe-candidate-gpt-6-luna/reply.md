| Path | Category | Reason |
|---|---|---|
| src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py | touched | The search finds `SCOPE_NOTE` in the constant definition, the rendered block, and two docstrings; rename each use to `LIST_NOTE`. |
| tests/skills/test_issue_allowed_files.py | touched | The search finds four references to `iaf.SCOPE_NOTE` and a test named `test_scope_note_names_the_exception_and_holds_no_pause_phrase`; update them for the renamed constant. |