# Codegraph grounding

## Run state
index_state: fresh by codegraph_status (0 changes), with a warning of pending unresolved references from an interrupted index run
checked_at: 2026-12-27T06:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1969
projectPath: same
access: MCP status; the change is Makefile, TOML, YAML and Markdown, so Read and git grep were used for lookups

## Resolved symbols
Makefile target test (Makefile:14-16); dev extra (pyproject.toml); SerialOnlyError guard (tests/cli/test_verify_sync_hooks.py); serial-only entry (tests/ci_support/lanes.yaml); shard install step (.github/workflows/test.yml, ci-trial.yml)

## Dependents
`make test` callers: README.md, CLAUDE.md, developer guides, sc-pr-submit and sc-implement protocol text (they name the target only; the name and exit-code meaning stay). No workflow calls it.

## Pre-check
4 tasks; named files read or grepped; no unnamed dependent of a changed symbol found.
