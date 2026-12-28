# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-27T15:47:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1782
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1782
- access: mcp
- note: the status also reported unresolved references from an interrupted index run, so callers were taken from Grep and Read (the targets are mostly shell scripts and Markdown).

## Resolved symbols

- repo-inventory.sh: apply_scope, classify_domain, batch loop (read whole file)
- common.sh: find_candidates (lines 281-301), human_rows
- release.sh: cmd_wait, cmd_back, state and open `gh pr list` calls
- branch-landed.sh origin parse; settle.sh origin parse, text_refused, merger_name use, usage line
- vcs.py main; vcs_plan.py GitRunner, private_index, _snapshot, ledger patterns; vcs_submodules.py status parse
- resolve.py finish; build-template.sh dispatch_run; live-session.sh flag reader, installed, SAVE block

## Dependents

- find_candidates: file-tests.sh:351, file-tests.sh:518, record.sh:367, record.sh:988
- removed files: tests/unit/test_cli_install.py installed-file list
- vcs_plan.py ledger patterns: tests/vcs/test_eligibility.py parity test
- role-value sentence: src/superclaude/commands/release-testing.md, tests/commands/test_release_testing_command.py, tests/skills/test_release_testing_protocol.py

## Pre-check

To be filled by the pre-check.
