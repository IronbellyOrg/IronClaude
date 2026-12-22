# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 5538 files, 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-21T20:36Z
- worktree_root: the issue-1476 worktree of this checkout
- access mode: MCP tools; the plan edits no symbol, the evidence is shell scripts and skill text read with Grep and Read

## Resolved symbols

- `src/superclaude/skills/sc-release-protocol/scripts/release.sh:37-38` (`REPO`, `FORK_LC`), `:132-145` (origin check), `:735` (`gh pr merge ... --repo`).
- `tests/skills/test_release_protocol.py:2407-2409` pins the `gh pr merge` line of `release.sh`.
- `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:60` (`CODER_REPO` default), `:84` (the build step after `PROMOTED`); `scripts/build-template.sh:223` (the dispatch); `scripts/promote.sh:322-325` (red check refuses), `:367-372` (merge after `APPROVED`); `scripts/file-tests.sh:372`, `:395` (`UNSET` exits).
- `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:27-29` (tag parent issue read), `:54-55` (prep checkout removed on merge), `:60` (test mode pick).
- `.github/workflows/test.yml:1` names the workflow `Tests`; catalogue row C1 is "CI green on the staging head".
- `docs/testing/release/rehearsal.md` blocks 3 to 5 (the stub seed) and the seed paragraph; `tests/skills/test_release_testing_step_files.py` (`rehearsal_problems`, `seed_paragraph`).

## Dependents

- `docs/testing/release/README.md` links the runbook.
- `tests/skills/test_release_testing_step_files.py` reads the runbook text.

## Pre-check

Filled by Wave 4.
