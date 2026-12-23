| Path | Category | Reason |
|---|---|---|
| `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md` | touched | This is one of the four `/sc:issue --create` templates whose shared layout must be aligned. |
| `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md` | touched | This is one of the four `/sc:issue --create` templates whose shared layout must be aligned. |
| `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md` | touched | This is one of the four `/sc:issue --create` templates whose shared layout must be aligned. |
| `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md` | touched | This is one of the four `/sc:issue --create` templates whose shared layout must be aligned. |
| `src/superclaude/core/ISSUE-HANDOFF.md` | touched | This rule-10 template is part of the four-template family whose shared layout must be aligned. |
| `src/superclaude/core/ISSUE-BACKLOG.md` | touched | This rule-10 template is part of the four-template family whose shared layout must be aligned. |
| `src/superclaude/core/ISSUE-STANDARD.md` | touched | This rule-10 template is part of the four-template family whose shared layout must be aligned. |
| `src/superclaude/core/ISSUE-FULL.md` | touched | This rule-10 template is part of the four-template family whose shared layout must be aligned. |
| `tests/skills/test_issue_criteria.py` | touched | This test contains fixtures for both `Acceptance Criteria` and `Done when`; the issue requires regression coverage preserving both forms. |
| `tests/skills/test_issue_template_consistency.py` | touched | The issue explicitly calls for this new test to compare the eight template layouts and catch the current mismatch. |
| `tests/skills/test_issue_protocol.py` | touched | Its template heading constants include `Acceptance Criteria`, and its assertions check the create templates’ heading order and plan sections. |
| `tests/cli/test_issue_body_templates.py` | touched | Its expectations pin rule-10 headings including `Done when`, and its tests compare shared content between the two lite templates. |
| `docs/designs/sc-issue-command.md` | wording-pin-doc | The document says rule 10’s files are “Different templates” from the four create templates, and states that rule 10 remains separate; that wording may need revision if the shared layout changes. |