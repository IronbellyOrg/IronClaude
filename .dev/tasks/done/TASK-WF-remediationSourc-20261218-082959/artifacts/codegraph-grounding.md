# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-18T08:29:59Z (the same second as the package id; `codegraph_status` showed 0 added, 0 modified, 0 removed since the last index, latest file indexed 2026-12-18T08:19:17Z)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command
- projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-1448-prep-no-relayed-command
- access: MCP tools
- graph tokens: none for the tool calls made; the two instruction files are Markdown, which the index does not hold as code symbols, so their ranges are read with Read (floor, normal evidence)

## Resolved symbols

- src/superclaude/skills/sc-release-prep-protocol/SKILL.md (Markdown, read directly): Wave 3 line 75 (stop sentence, pinned), Return contract line 80, Error handling heading after it, Will Not Do section lines 115-123 (last bullet line 123)
- src/superclaude/commands/release-prep.md (Markdown, read directly): Outputs paragraph line 40, Boundaries Will Not list lines 64-71 (last bullet line 71), Activation lines 73-78
- tests/skills/test_release_prep_ends_at_open_pr.py (codegraph `codegraph_node` with `symbolsOnly`): constants `PREP_SKILL` (:13), `PREP_COMMAND` (:14); helpers `_flat` (:25) and `_lines` (:29); existing tests in the section "release prep: no run after the merge" are `test_the_prep_skill_has_no_wave_after_the_pull_request` (:36), `test_the_prep_skill_ends_at_the_open_clean_pull_request_and_prints_no_command` (:50), `test_a_merged_prep_pr_in_wave_1_is_printed_and_ends_the_run` (:64) and `test_the_prep_command_says_prep_is_not_run_after_the_merge` (:73); the next section starts at the comment "release testing: the moved check" (:86). The module docstring is lines 1-7 and its sentence "Every case failed on the text before the change." is on lines 5-6.

## Dependents

Files that read the two instruction files and so must keep passing (found with Grep, confirmed by Read in the troubleshoot run): tests/skills/test_release_prep_protocol.py, tests/skills/test_release_prep_ends_at_open_pr.py, tests/skills/test_release_prep_runs_post_release.py, tests/skills/test_release_prep_recovery.py, tests/commands/test_release_prep_command.py, tests/docs/test_release_procedure.py, tests/release_prep/test_parity.py and tests/skills/test_worker_contract.py (a scan that classifies write verbs in skill text). No other indexed file depends on the test file being changed.

## Pre-check

Run in Wave 4 before the reflect call (Grep, Glob and Read; codegraph for the test file symbols above; no second readiness check). Result: 4 tasks checked, 0 problems.

- Task 1: tests/skills/test_release_prep_ends_at_open_pr.py exists; `_flat`, `PREP_SKILL`, `PREP_COMMAND` and `test_the_prep_command_says_prep_is_not_run_after_the_merge` resolve; the section comment "release testing: the moved check" exists as the insertion point; the docstring sentence "Every case failed on the text before the change." exists (it wraps across lines 5 and 6); the strings pr ready, --merge-guard and --resume occur 0 times in the skill and 0 times in the command today, so case four passes before the change.
- Task 2: the Wave 3 marker "**Wave 3, pull request.**" and the Exit bullet "- Exit: `propose` prints `PREP_PR_OPEN`" exist in SKILL.md; `test_the_prep_skill_ends_at_the_open_clean_pull_request_and_prints_no_command` resolves.
- Task 3: the headings "## Return contract" and "## Error handling" and the paragraph start "One line, printed last" exist in SKILL.md; `test_the_stopped_line_of_the_skill_matches_the_script_shape_for_every_code` resolves in tests/skills/test_release_prep_recovery.py.
- Task 4: "## Will Not Do" with its last bullet "Write a status or escalation sentence of its own" exists in SKILL.md; "**Will Not:**", "## Activation", "## Outputs", "## Boundaries" and the Outputs paragraph start "One line, printed last and also after a stop" exist in release-prep.md, whose last Will Not bullet is the same "Write a status or escalation sentence of its own"; the Activation line 74 cited by the Start state bullets exists; the eight dependent test files all exist and the three make targets sync-dev, verify-sync and lint exist.

Dependents of the touched files that no task names: none (the two test files the earlier research found, tests/release_prep/test_parity.py and tests/skills/test_worker_contract.py, are named in Task 4).
