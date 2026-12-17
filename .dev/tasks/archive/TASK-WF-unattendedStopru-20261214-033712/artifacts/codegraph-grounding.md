# Codegraph grounding

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-14T02:53:56Z (the one readiness check of this /sc:workflow run, made for the first package and reused by this regenerated package; no second check)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-734
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-734
- tokens: none for the Python symbols; the command, skill and contract files are Markdown and are not indexed, so they were read with Read and Grep (floor, normal evidence)

## Resolved symbols

Same as the first package's note (superseded package `TASK-WF-buildAnUnattende-20261214-025341`, now in the archive): test_worker_contract.py P1_COMMANDS (997), P2_COMMANDS (1015), UNATTENDED_EXPECT (1032), UNATTENDED_COMMANDS (1254), _check_no_unattended_sections (1343), _unattended_section (1365), _check_unattended_section (1381), _check_p1_set (2302), _check_p2_set (2500), P2_NEW_BRIEF_ROWS (1463), P2_GATES (2604), the F1 artifacts test (2731); test_spec_panel_stoprule.py expected_lines (89), drift (160), INSERTED_AFTER_TITLE (44), SECOND_USAGE (78), test_variant_has_no_unattended_mode (248); stoprule.py cmd_begin (401), cmd_apply_grades (833), compute_verdict (1162), render_reviser_brief (1358), cmd_finalize (1547), cmd_check_disposition (1823). New in this revision (from the review): test_stoprule_script.py prior_report (97), finalize (1056), graded_report (1586); Makefile command size check (439-442).

## Dependents

Same as the first package's note; one addition from the review: the tests that compare the plugin mirrors (new file in Task 8) depend on the copy of Task 5, which is why Task 5 now precedes the tests.

## Pre-check

- Date: 2026-12-14, advisory, read-only.
- Files named by the tasks all exist except the one new test file (tests/skills/test_spec_panel_stoprule_unattended.py), as planned; the helper names and line numbers cited in Task 8 were read from tests/skills/test_stoprule_script.py in the review (prior_report 97, finalize 1056, graded_report 1586).
- Counts: 8 tasks, 4 phases, 8 of 8 tasks with acceptance criteria.
