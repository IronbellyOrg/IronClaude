# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-15T05:51:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-release-prep
- projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-release-prep
- access: mcp
- tokens: none (python is indexed; markdown and shell files are not, so the skill text, release.sh and promote.sh are read with Read and Grep)

## Resolved symbols

Read with Read before the plan named them (scripts/release_prep.py, 722 lines):

- _context (shared refusals and the fetch), _tree_step (role branch, ancestry, release_pending, status, dirty), _dirty, _NOTES_PATH, PREP_PATHS, _pr_step, _find_prep_pr, _merge_commit, LEGS with eight legs, _leg_source_tags, _leg_entries_kept, _leg_notes, _tags, _allowed, GIT_READS, cmd_propose, cmd_check.
- scripts/gen_retired_install_data.py: generate, _shipped_files, _shipped_skills, main (no --ref option today).
- tests: tests/release_prep/{conftest,test_check,test_propose,test_script_rules}.py, tests/skills/test_release_prep_protocol.py, tests/commands/test_release_prep_command.py, tests/skills/test_worker_contract.py (pins of the stage and commit bullets), tests/docs/test_release_procedure.py (stage and commit line equality), tests/cli/test_install_retired_files.py (names gen_retired_install_data).
- Sibling copies: release.sh newest_remote_tag, notes_token_line and the SOURCE_TAGS read; promote.sh check_version_files (promote.sh has no BASH_SOURCE guard, so a test runs `promote.sh check` end to end); branch_roles.py BRANCH_NAME and _GIT_REJECTS.

## Dependents

- _tags: callers cmd_propose (scripts/release_prep.py:410) and cmd_check (:635). Task 5 changes its empty result to None, so both callers already handle None (refusal token tag_list_failed in propose, failing tag legs in check).
- _dirty: one caller, _tree_step (:321). Task 3 adds a version parameter.
- LEGS, GIT_READS and the SHAPE pattern are read by tests/release_prep/test_check.py and tests/release_prep/test_script_rules.py; they move with Tasks 1 to 4.
- SKILL.md stage and commit bullets: pinned by tests/skills/test_worker_contract.py and compared by tests/docs/test_release_procedure.py; they stay byte for byte.

## Pre-check

All 18 files named by the tasks exist; every function and constant named in Tasks 1 to 7 resolves in scripts/release_prep.py. Findings: promote.sh is not source-safe (Task 9 runs it end to end); the generator's own tests live in tests/cli/test_install_retired_files.py (Task 6). No dependent of a changed symbol is left unnamed by a task.
