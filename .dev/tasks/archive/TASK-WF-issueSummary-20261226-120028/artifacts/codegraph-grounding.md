# Codegraph grounding: TASK-WF-issueSummary-20261226-120028

## Run state

- index_state: fresh (MCP `codegraph_status`: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-26T12:00:28Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1413
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1413
- access: mcp
- tokens: none
- Note: 11 of the 13 delivery files are Markdown, which codegraph does not index (guide section 1), and the change in the two Python test files is to a string literal and a dict of hashes, not to a called symbol. Grep and Read (the floor, normal evidence) located every line below.

## Resolved symbols

Found by Grep for "outside the cap of 2 fix cycles" over src, tests, docs and plugins, then Read of each cited range.

- `src/superclaude/output-styles/pragmatic.md:356` (canonical bullet; line 357 already says 3)
- `src/superclaude/agents/rf-qa.md:109`, `src/superclaude/agents/rf-qa-qualitative.md:109`, `src/superclaude/agents/reflect-reviewer.md:120`
- `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md:12`, `doc_code_analyst_qa_prompt.md:28`, `documentation_expert_qa_prompt.md:29`, `recruiting_expert_qa_prompt.md:28`
- `src/superclaude/templates/documents/agent_template_qa.md:162`, `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:645`, `02_mdtm_template_complex_task.md:656`
- `tests/skills/test_workflow_remediation.py:3107-3124`, function `test_workflow_wording_states_the_medium_pass`; the old sentence is split over lines 3115-3116
- `tests/agents/test_agent_frontmatter_policy.py:326-336` (`_BODY_SHA256` entries of the three agents), `:348-349` (`_body_sha256`), `:361-367` (`test_agent_body_is_unchanged`), `:50` (`_OWNER_YES`)
- No hit under `plugins/` for the old clause; `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md:73` already says 3.
- `src/superclaude/templates/documents/skill_template.md`: absent (deleted by pull request 1625).

## Dependents

- `tests/skills/test_review_severity_rule.py:181-192` (`S1_S3_FILES`, ten files) and `:203-210` (`test_c_s1_s3_copied_verbatim`): reads the bullets live from `pragmatic.md`, so every copy must match it.
- `tests/skills/test_review_severity_mapping.py` and `tests/skills/test_implement_severity_static.py`: read the same bullets through `canonical_rule_bullets`; they pin other fragments of the bullet, which this change keeps.
- Other tests that read `pragmatic.md`: `tests/cli/test_pragmatic_helper.py`, `tests/commands/test_pragmatic_plain_english.py`, `tests/hooks/test_pragmatic_subagent.py` (no hash pin of the file found by Grep for sha256/hashlib).
- `tests/audit/test_severity_floor_unweakened.py`: hashes only the "Critical Rules" block of `rf-qa-qualitative.md`, not line 109 (taken from the source's allowed-files table; not re-read in this run).
- `docs/developer-guide/review-severity-rule.md:30,85,112-118`: describes the sentence without the number 2 for it; the "Changing the rule" recipe names `make sync-dev`, `make verify-sync` and the two severity test files. No edit-table fixture row holds the sentence (Grep of `tests`).
- `docs/user-guide/commands.md:1099` (already 3) and `:863` (release testing, 2 on purpose): verified, not edited.

## Pre-check

- Files named by tasks: 13 delivery files, all exist (Grep hits above; the two test ranges were Read). The one evidence-only file `docs/user-guide/commands.md` exists.
- Symbols: `test_workflow_wording_states_the_medium_pass`, `_BODY_SHA256`, `_body_sha256`, `test_agent_body_is_unchanged`, `test_c_s1_s3_copied_verbatim`, `S1_S3_FILES` all found at the cited lines.
- Dependents no task names: none found beyond the list above. An empty Grep is not proof of absence; the full suite in the worker's regression gate is the backstop.
- Count: 5 tasks, 13 delivery files, 0 missing files, 0 unresolved symbols.
