# Codegraph grounding

## Run state

- index_state: stale (status reported "Changes since index: unknown")
- checked_at: 2026-12-27
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1764
- access: none (floor: Grep and Read)
- token: graph:stale

## Resolved symbols

- commands.py: run, _is_tmux_available, _build_inner_command, _launch_tmux, _write_exit_sentinel
- ensemble.py: run_adversarial_scorer, parse_adversarial_contract, build_reflect_contract
- runner.py: write_reflect_post, _read_existing_reflect_post, preflight, ReflectRunner.run, _uses_ensemble_route
- config.py: _git, _resolve_base, _audit_tree_dirty, create_review_snapshot, teardown_review_snapshot
- contract.py: _extract_deviations, derive_verdict
- _diversity.py: _vendor_from_model_id

## Dependents

- _vendor_from_model_id: _diversity.py:32, ensemble.py:225, fallback.py:356, test_ensemble_unit.py:148, test_ensemble_fallback_stub.py:336
- patched runner.ClaudeProcess: 11 files under tests/cli/reflect (conftest, fix_loop, runner_e2e, cli_smoke, preview_matches_process, marker_suppression, promote_plumbing, reviewer_isolation_gate, reviewer_swarm_target_grounding, base_precedence, claudeprocess_reflect_children_restricted)

## Pre-check

- Named files and symbols exist (read this run). No missing dependent found by Grep.
