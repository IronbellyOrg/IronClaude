# Codegraph grounding

## Run state

index_state: fresh (0 added, 0 modified, 0 removed; pending sync names only unrelated files); checked_at: 2026-12-27T21:16Z; projectPath and worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1776; access: mcp. Lookups below were done with Grep and Read.

## Resolved symbols

- `measure_package` and its `if ledger.started:` pin check: src/superclaude/contracts/progress.py (function starts near line 420; `LedgerFacts.task_ids` holds every task with a ledger record).
- `scan_file`, `_load_canonical_constants`, `Violation.format`, `main`: src/superclaude/tools/arch_lint.py; the two silent returns at the `read_text` and `ast.parse` handlers.
- `ID_PATTERNS` and `ROADMAP_ENTITY_ID_FAMILIES`: src/superclaude/contracts/__init__.py.

## Dependents

- `superclaude.contracts.progress` is imported by cli/sweep (probes.py, report.py, models.py) and cli/observe/sweepfile.py; tests in tests/test_progress.py, tests/observe and tests/sweep.
- arch_lint is run by Makefile Check 11 on src/superclaude/cli/ and tested in tests/contracts/test_arch_lint.py.
- A repo search finds no runtime module that reads ID_PATTERNS or the other registry constants; arch_lint and tests do.

## Pre-check

A trial of the new lint rules over src/superclaude (entity-family literals, function definitions and tuple targets with a canonical name) found nothing outside the contracts module.
