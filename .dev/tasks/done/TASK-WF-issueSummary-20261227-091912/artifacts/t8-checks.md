# T8 checks, pull request 2004, head ae2b0a6484cc3a2104dceb3c532d07694acf5923

No local `uv run pytest -q`: the coordinator made the hosted checks the full gate (decision run 20261227T080304Z-hosted-gate-1789-1854).

Hosted checks (`gh pr checks 2004`, all 21):

- pass: Evidence guard
- pass: Lint, Plugin, Sync and Dependency Checks
- pass: Plan the shards
- pass: SuperClaude Doctor Check
- pass: Swarm imm acceptance lane
- pass: Swarm inv acceptance lane
- pass: Test Summary
- pass: Test on Python 3.10
- pass: Test shard 0 to 12 of 13 (13 checks)

Local run after the first join with the development branch (recorded then in `.dev/issues/1786/gate.md`): changed test files plus `tests/core`, `tests/docs`, `tests/commands`, `tests/cli/test_verify_sync_hooks.py`: 12510 passed, 15 skipped, 2 xfailed.

Local: `make lint` exit 0, `make verify-sync` exit 0, `ruff format --check src tests` clean.

`git diff --name-only origin/integration...HEAD`: no path under `.claude/`.

`git grep -l plugins/superclaude` outside `.dev`, `docs/testing/v*` and `CHANGELOG.md`: CLAUDE.md, docs/architecture, docs/designs, docs/developer-guide/agent-dispositions.md, docs/generated, docs/memory, docs/reference/pm-agent-autonomous-reflection.md, docs/testing/master-51f0c9a1 and tests/. Each is covered by a line of t8-pr-notes.md.
