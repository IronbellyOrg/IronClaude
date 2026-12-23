| Path | Category | Reason |
|---|---|---|
| `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md` | touched | The feature-simple template uses `Acceptance Criteria` and ends with the three plan sections the issue asks to align. |
| `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md` | touched | The feature-complex template uses `Acceptance Criteria` and ends with the same three plan sections. |
| `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md` | touched | The bug-simple template uses `Acceptance Criteria` and ends with the three plan sections the issue asks to align. |
| `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md` | touched | The bug-complex template uses `Acceptance Criteria` and ends with the same three plan sections. |
| `src/superclaude/core/ISSUE-HANDOFF.md` | touched | The handoff template uses a bold Priority line and a `Done when` heading. |
| `src/superclaude/core/ISSUE-BACKLOG.md` | touched | The backlog template uses a bold Priority line and a `Done when` heading. |
| `src/superclaude/core/ISSUE-STANDARD.md` | touched | The standard template uses `Done when` and a bold Priority line. |
| `src/superclaude/core/ISSUE-FULL.md` | touched | The full template uses `Done when` and a bold Priority line. |
| `tests/skills/test_issue_criteria.py` | touched | The issue requests regression coverage for both existing criteria headings, and this test already includes both forms. |
| `tests/skills/test_issue_template_consistency.py` | touched | The issue requests a new comparison test for the eight template layouts. |
| `tests/cli/test_issue_body_templates.py` | wording-pin-test | The test fixes the lite templates' exact heading order, checks `Done when` in the standard and full templates, and quotes the shared bridge phrase. |
| `tests/skills/test_issue_protocol.py` | wording-pin-test | The test fixes the create templates' heading order, including `Acceptance Criteria`, `Priority`, `Fix approach`, and `Test plan`. |
| `tests/skills/test_issue_worker_agents.py` | wording-pin-test | The test quotes the three required plan headings in worker instructions, which could need updating if those headings change. |
| `src/superclaude/skills/sc-issue-protocol/SKILL.md` | wording-pin-doc | Its template table says each create template ends with Priority, Fix approach, and Test plan. |
| `src/superclaude/skills/sc-issue-protocol/refs/create.md` | wording-pin-doc | It states that `## Priority`, `## Fix approach`, and `## Test plan` are the final three headings of every create template. |
| `src/superclaude/skills/sc-issue-protocol/refs/chains.md` | wording-pin-doc | It describes the issue body's Fix approach as a proposal rather than an approved plan. |
| `src/superclaude/agents/issue-worker-t1.md` | wording-pin-doc | Its drafting instructions name the three required plan headings. |
| `src/superclaude/agents/issue-worker-t2.md` | wording-pin-doc | Its drafting instructions name the three required plan headings. |
| `src/superclaude/agents/issue-worker-t3.md` | wording-pin-doc | Its drafting instructions name the three required plan headings. |
| `docs/designs/sc-issue-command.md` | wording-pin-doc | Its template table lists the create templates' existing headings and their order. |
| `docs/testing/master-51f0c9a1/user/D04-routing-help-recommend.md` | wording-pin-doc | It records the lite templates' existing heading names and order. |
| `docs/testing/master-51f0c9a1/sysop/E05-sc-issue-claim-create-criteria.md` | wording-pin-doc | It says the create issue ends with the three existing plan headings. |
| `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md` | wording-pin-doc | It records the lite templates' existing headings and expects the backlog headings in that order. |