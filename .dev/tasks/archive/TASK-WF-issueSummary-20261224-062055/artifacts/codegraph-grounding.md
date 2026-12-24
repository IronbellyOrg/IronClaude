# Codegraph grounding

## Run state

- index_state: error
- checked_at: 2026-12-24T06:21:28Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1694
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1694
- access: mcp
- degraded: graph:parse_failed (status answered "Changes since index: unknown"), so Grep and Read were used

## Resolved symbols

Under `src/superclaude/skills/sc-issue-protocol/`:

- `scripts/eval_allowed_files.py`: `redact_gateway`, `stop_call_proxy`, `score_rows`, `_parse`, `build_gold`, `accepted`, `plan_pairs`, `make_row`, `check_reply`, `main`
- `scripts/issue_allowed_files.py`: `render_block`, `merge_into_summary`, `_atomic_write`, `parse_list`, `_cells`, `cmd_append`, `main`
- `refs/claim.md`: Wave 4, the "Allowed files (the claim-time finder)" paragraph
- `SKILL.md`: `allowed-tools` line and the finder paragraph

## Dependents

- `redact_gateway`: called by `stop_call_proxy` (same file); tested in `tests/skills/test_allowed_files_eval.py`
- `score_rows`: called by `summarize` and `cmd_score`
- `build_gold`: called by `main` (`build-gold`)
- `accepted`: called by `plan_pairs`
- `render_block`: called by `merge_into_summary`
- `_atomic_write` (of `issue_allowed_files.py`): called by `cmd_append` only; the other scripts have their own functions of the same name
- `parse_list`: imported by `eval_allowed_files.py`
- `refs/claim.md` finder text: pinned by `tests/skills/test_issue_protocol.py` (`claim_finder_problems`)
- `ISSUE-STANDARD.md`, `ISSUE-FULL.md`: read by `tests/cli/test_issue_body_templates.py`, `tests/skills/test_issue_template_consistency.py`, `tests/cli/test_ask_format.py`

## Pre-check

All seven tasks: the named files exist and the named symbols were read in them (Grep and Read floor). Listed dependents are real. Dependents of touched text that no task names: `tests/skills/test_issue_estimate_claim_wiring.py`, `tests/skills/test_issue_t1_fallback.py` and `tests/skills/test_model_alias_policy.py` also mention the claim's list builder; none was found to pin a sentence a task changes, and the full test run covers them.
