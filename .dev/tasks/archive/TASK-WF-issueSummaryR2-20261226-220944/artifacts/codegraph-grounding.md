# Codegraph grounding: TASK-WF-issueSummaryR2-20261226-220944

## Run state

- index_state: fresh (MCP `codegraph_status`: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-26T22:10:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1413
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1413
- access: mcp
- tokens: none
- Note: 11 of the 13 delivery files are Markdown, which codegraph does not index, and the change in the two Python test files is to a string literal and a dict of hashes, not to a called symbol. Grep and Read (the floor, normal evidence) located every line below.

## Resolved symbols

Found by `git grep` for "outside the cap of 2 fix cycles" and for the two census patterns of Task 2, then by reading each cited range (2026-12-26, 22:08 to 22:10 UTC).

- `src/superclaude/output-styles/pragmatic.md:356` (canonical bullet; line 357 already says 3)
- `src/superclaude/agents/rf-qa.md:109`, `src/superclaude/agents/rf-qa-qualitative.md:109`, `src/superclaude/agents/reflect-reviewer.md:120`
- `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md:12`, `doc_code_analyst_qa_prompt.md:28`, `documentation_expert_qa_prompt.md:29`, `recruiting_expert_qa_prompt.md:28`
- `src/superclaude/templates/documents/agent_template_qa.md:162`, `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:645`, `02_mdtm_template_complex_task.md:656`
- `tests/skills/test_workflow_remediation.py:3107-3124`, function `test_workflow_wording_states_the_medium_pass`; the old sentence is split over lines 3115-3116 (read)
- `tests/agents/test_agent_frontmatter_policy.py:326-336` (`_BODY_SHA256` entries and the comment above `reflect-reviewer`, read), `:50` (`_OWNER_YES`, read), `:361-367` (`test_agent_body_is_unchanged`, read)
- The words "outside the fix-cycle cap" appear in no tracked file under `src`, `tests` or `docs` today (`git grep -n "fix-cycle cap"` finds only `remediate.py:948`, "below the fix-cycle cap", and a hyphenated "3-fix-cycle cap" in `docs/developer-guide/test-suite-and-ci.md:39`), so the acceptance count of 11 starts from zero.
- First search of Task 2: 31 files outside `.dev`, `CHANGELOG.md` and `docs/testing`, equal to the coordinator's count.
- Stale-looking hits read for the judgment calls: `docs/designs/surgical-remediation.md:1-12,14,67` (status "proposed design", owner order of 2026-11-17), `docs/designs/sc-release-testing.md:538,549,552`, `tests/audit/test_severity_floor_unweakened.py:44-52` (dated re-pin notes), `src/superclaude/commands/spec-panel.md:259` (the spec panel cap is 3 fix cycles today), `src/superclaude/agents/rf-qa.md:551` and `rf-qa-qualitative.md:996` (rule 10 says 3 today).

## Dependents

- `tests/skills/test_review_severity_rule.py:181-192` (`S1_S3_FILES`, ten files) and `:203-210` (`test_c_s1_s3_copied_verbatim`): reads the bullets live from `pragmatic.md`, so every copy must match it.
- `tests/skills/test_review_severity_mapping.py` and `tests/skills/test_implement_severity_static.py`: read the same bullets; they pin other fragments of the bullet, which this change keeps.
- Other tests that read `pragmatic.md`: `tests/cli/test_pragmatic_helper.py`, `tests/commands/test_pragmatic_plain_english.py`, `tests/hooks/test_pragmatic_subagent.py`.
- `tests/skills/test_workflow_remediation.py:2989`: a guard that some text holds none of "2 fix cycles", "2nd fix cycle", "N of 3", "3-review cap"; the new clause holds none of them.
- `docs/user-guide/commands.md:1099` (already 3) and `:863` (release testing, 2 on purpose): verified in the first run, not edited.

## Pre-check

- Files named by tasks: 13 delivery files, all exist; the census artifact and the owner-answers artifact are new files inside the package.
- Symbols: `test_workflow_wording_states_the_medium_pass`, `_BODY_SHA256`, `_body_sha256`, `test_agent_body_is_unchanged`, `test_c_s1_s3_copied_verbatim` found at the cited lines.
- Dependents no task names: none found beyond the list above. Not checked in this run: whether any test asserts the exact number of words or a sha256 of the whole of `pragmatic.md`; the first run's reviewers found no such pin.
- Count: 6 tasks, 13 delivery files, 0 missing files, 0 unresolved symbols.
