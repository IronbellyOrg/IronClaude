# Codegraph grounding (regenerated package)

## Run state

- index_state: stale (token graph:stale); checked_at 2026-12-01T00:11:29Z in the first run of this workflow, not repeated for this regenerated package
- consequence: Grep, Glob and Read did every lookup; the work is mostly Markdown protocol text and tests.

## Resolved symbols

Read in this run (repo-relative): src/superclaude/skills/sc-issue-protocol/refs/create.md, SKILL.md, templates/scout-report.md, templates/draft-notes.md, refs/labels.md, src/superclaude/agents/issue-worker-t1.md, issue-worker-t2.md, issue-worker-t3.md, src/superclaude/commands/issue.md, docs/designs/sc-issue-command.md, tests/skills/test_issue_protocol.py, test_issue_create_question_scenarios.py, test_issue_worker_agents.py, tests/commands/test_issue_command.py.

## Dependents

Found by the review of the first plan (adversarial merge, all citations re-read) and added to this plan:

- tests/skills/test_worker_contract.py: WRITE_VERB_CLASSIFICATION keyed on exact gh api line text (lines 2119-2126, 3359, 3375, 3383, 3399, 3407, 3490-3499, 3511-3517); Task 15.
- tests/skills/test_issue_worker_agents.py: _TOOL_INPUT_PARAGRAPH and _WORKER_FILES (lines 239-322); Task 18.
- tests/skills/test_issue_protocol.py: test_st10 (lines 667-701), number-pinned lines 1614-1615; Tasks 16 and 9.
- tests/commands/test_issue_command.py: lines 325-331; Task 18.
- docs/designs/sc-issue-command.md lines 201 and 457; Task 14.
- docs/user-guide/commands.md line 357; Task 10.
- src/superclaude/skills/sc-issue-protocol/refs/tiers.md lines 15 and 42; Task 6.

## Pre-check

- Files the tasks name exist today except those the plan creates (scripts/candidate_overlap.py, templates/related-issues.md, templates/related-comment.md, tests/skills/test_issue_candidate_overlap.py, tests/skills/test_issue_create_kinds.py, tests/skills/fixtures/issue_create/).
- Review of the first plan: .dev/reflect/pre-issue963-plan-20261201001649/adversarial/merged-findings.md.
