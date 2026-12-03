# Codegraph grounding

## Run state
index_state: not fresh (codegraph_status reports 187619 unresolved references from an interrupted index run; caller edges incomplete). Floor used: Grep and Read.
checked_at: 2026-12-03
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-792
token: graph:stale

## Resolved symbols
ContractRecord (src/superclaude/cli/sweep/models.py), _contract_from_text and _contract and _read_contracts (src/superclaude/cli/sweep/probes.py), classify and _contract_for and _rule_finished and _blocked_contract (src/superclaude/cli/sweep/classify.py), _could_not_determine and NO_CONTRACT_HEADING (src/superclaude/cli/sweep/report.py).

## Dependents
ContractRecord is built in tests/sweep (conftest, test_classify, test_probes_allowlist, test_report, test_project_scope, test_cli_contract); classify.py and report.py read worker_status and blocked_question. Found by Grep.

## Pre-check
Pending: see Wave 4 line.
