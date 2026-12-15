# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-15T04:55:31Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-release-testing
- projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-release-testing
- access: mcp (codegraph_status, codegraph_search, codegraph_callers listed)
- tokens: graph:empty (the unit is shell scripts and Markdown, which the index does not hold; only the Python tests and `scripts/release_prep.py` are indexed)

## Resolved symbols

- Python: `tests/release_prep/test_check.py:196` `test_the_prep_tree_meets_the_three_conditions_of_the_release_testing_line_4` and its inner `line_4` (line 200), found with `codegraph_search`.
- Python: `scripts/release_prep.py` `_leg_unreleased_empty` (counting line 511), read with Read.
- Python: `tests/pr_submit/test_autonomy_gates.py:225` `test_frozen_head_requested_at_l3_never_edits_pushes_or_replies`, found with Grep.
- Shell and Markdown files (`SK/scripts/*.sh`, `SK/SKILL.md`, `SK/refs/*.md`, `SK/templates/*.md`, `docs/testing/release/*.md`, `docs/designs/sc-release-testing.md`) were resolved with Grep, Glob and Read (the floor).

## Dependents

- `_leg_unreleased_empty`: `codegraph_callers` returned no callers (graph:empty); an empty answer is not absence. It is reached through a leg table of `scripts/release_prep.py` (Read); Grep confirms the only test that exercises it is `tests/release_prep/test_check.py`.
- Dependents of the three scripts that no task would otherwise name: `tests/skills/test_worker_contract.py` pins 56 lines of this unit (lines 3241 to 3262, 4669 to 4700, 5044 to 5056), `tests/commands/test_release_testing_command.py` pins Will and Will Not parity with `SK/SKILL.md`, and `src/superclaude/skills/sc-release-protocol/scripts/release.sh` calls `record.sh check` (so Task 1 must keep its output and exit codes). Tasks 1, 6 and 7 name these.

## Pre-check

- Every repo path named in the plan exists on this checkout (a batch `test -e` over 36 paths printed no MISSING line).
- Every finding R-01 to R-27 and the two extras A-01 and A-02 appear on a `Findings:` line of some task.
- One dependent no task named before the pre-check: the pr-submit test already covers an ordinary finding at the frozen-head ceiling, so Task 15 extends that pattern with a planted body instead of rebuilding the fixture (the plan text was changed accordingly).
