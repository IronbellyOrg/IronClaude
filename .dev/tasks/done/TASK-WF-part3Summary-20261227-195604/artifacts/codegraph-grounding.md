# Codegraph grounding

## Run state

- index_state: fresh at Wave 1 (status later reported pending sync for unrelated files)
- checked_at: 2026-12-27T19:48Z
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1777
- ranges read with grep and sed

## Resolved symbols

`_finish`, `write_record`, `apply_estimate`, `preflight` (estimate_lookup.py); `cmd_report`, `cmd_select`, `start_call_proxy`, `call_model` (eval_allowed_files.py); `_atomic_write`, `find_blocks` (issue_criteria.py); `_atomic_write`, `derive_entry`, `revert_program`, `revert_search` (precedent_lookup.py); watcher config and field reads (issue_prepare.py); `run`, `cmd_enforce`, the L2 report line (orca_worktree.py).

## Dependents

- `preflight`: claim.md step and tests test_issue_estimate_preflight.py, test_issue_estimate_claim_wiring.py.
- `cmd_enforce`: coordinator step H6; test_issue_orca_worktree.py.
- `estimate_lookup.py` text and import limits: test_issue_estimate_apply.py, test_issue_estimate_lookup.py, test_issue_protocol.py.

## Pre-check

Named files and lines exist. Tasks checked: 6, problems: 0 after review.
