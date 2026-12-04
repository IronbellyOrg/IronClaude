# Codegraph grounding

## Run state

- index_state: fresh (4943 files at the earlier check), with a degraded note: the index reported 108173 unresolved references from an interrupted index run. Token: graph:degraded
- checked_at: 2026-12-03T13:41Z (the one readiness check of the run that built the first package; this regenerated package reuses it, Wave 0 to 3 ran again only on the plan text)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774
- access: mcp
- Decision: the scope is documentation prose, so lookups used Grep and Read (the floor).

## Resolved symbols

- `src/superclaude/core/WORKER-CONTRACT.md`: lines 77 (coordinator sentence), 188 (lineage), 194 (nudge cap), 196 (L4 row), 201 (restart budget), 406 and 416 (claimed-issue relaunch rules), 442 (Never bullet), 463 (default brief line), 468-473 (full-submit brief lines).
- `src/superclaude/cli/issue_pipeline/brief.py:121-127` swaps the exact string of line 463; `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:26` holds the same line; `tests/issue_pipeline/test_brief.py:388-408` requires them to match word for word.
- `tests/skills/test_worker_contract.py:443-449` pins the old restart budget and the same-class rule; `tests/commands/test_routing_plugin_parity.py:38` already checks the plugin copy of HOW-WE-WORK.md.
- `docs/designs/sc-issue-claim-pipeline-flag.md:162` repeats the stops-after-implementation sentence of `claim.md:191`.

## Dependents

- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` must stay byte-identical to `src/superclaude/core/HOW-WE-WORK.md`.
- `src/superclaude/core/CLAUDE.md` holds a copy of the HOW-WE-WORK level table.

## Pre-check

All 16 tasks name files that exist at the baseline (checked in the first package's pre-check and by the first review's validator). New in this package: Task 2 no longer edits line 463; Task 15 adds the design-doc line 162; Task 16 replaces the pin at test_worker_contract.py:443-447. `tests/docs` may not exist; Task 16 allows creating the new test file there. Floor used (Grep, Glob, Read).
