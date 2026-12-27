# Task 8: the test files that read the worker contract

Found on 2026-12-27 by searching `tests/**/*.py` for the file name `WORKER-CONTRACT` and for the helper that reads it (`api_error_coordinator_sim`); the table lists every hit, the new test included.

Loaded through helpers: `tests/skills/api_error_coordinator_sim.py` and `tests/paid/harness.py` / `tests/paid/overlay.py` read it for their callers.

| Folder | Files | Run for this task |
|---|---|---|
| `tests/core` | `test_how_we_work_routing_table.py`, `test_how_we_work_worktree_policy.py`, `test_request_loop_recovery_contract.py` (new) | yes |
| `tests/skills` | `test_worker_contract.py`, `test_worker_contract_decide.py`, `test_spec_panel_stoprule.py`, `test_spec_panel_stoprule_unattended.py`, `test_launch_prompt_handoff.py`, `test_issue_protocol.py`, `test_issue_handoff_agreement.py`, `test_run_use_procedure.py`, `test_implement_unattended.py`, `test_implement_commit_rules.py`, `test_coordinator_startup_contract.py`, `test_closeout_protocol.py`, `test_confirmation_channels.py`, `test_api_error_detection_run.py`, `test_api_error_recovery_run.py`, `api_error_coordinator_sim.py` | yes |
| `tests/sweep` | `test_report.py`, `test_cli_contract.py`, `test_asks.py` | yes |
| `tests/docs` | `test_post_release_docs.py` | yes |
| `tests/commands` | `test_worktrees_command.py` | yes |
| `tests/issue_pipeline` | `test_brief.py`, `test_start_fault.py` | no: the launch guard refused the combined command that listed this folder; left to the hosted checks |
| `tests/paid` | `test_harness.py`, `test_terminal_asks_real.py`, `harness.py`, `overlay.py` | no: paid folder, not run from this session |
