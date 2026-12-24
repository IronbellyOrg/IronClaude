# Codegraph grounding: TASK-WF-designSpec-20261224-051809

## Run state

- index_state: fresh
- checked_at: 2026-12-24T05:18:09Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1720
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1720
- access: MCP
- graph tokens: none

## Resolved symbols

Paths under src/superclaude/.

- skills/ccsession-tag/local-gateway-alias-proxy.py: audit 151, _post 671, _forward_stand_in 732, _forward_tier 876, _stream 1088
- cli/review/decide/pipeline/models.py: _same_model 341, read_served 347, finish 422, models_ledger_main 630
- cli/review/decide/pipeline/quick.py: _transcript 311, _proxy_slice 330, measure 353
- cli/review/decide/pipeline/preflight.py: smoke_plan 235, grade_smoke 263, preflight_main 501
- cli/review/decide/pipeline/debate.py: advocate_brief 118, rebuttal_brief 237, judge_brief 270, validate_judge 362, _keep_unshown 214
- cli/review/decide/pipeline/sensitivity.py: to_vary 21, sensitivity_brief 30, validate_sensitivity 50
- cli/review/decide/commands.py: _NEW_COMMANDS 119, _forward_new 207
- cli/asks/decide_commands.py: _built 909, route 357, _option_ids 833, shadow-record 958
- cli/asks/decision_decide.py: build_request 232, _pick 372
- cli/asks/decision_shadow.py: short_hash 47, run_of 68, result_line 90

## Dependents

- read_served: models_ledger_main; quick.measure; decide_arm._smoke (554); tests/review/decide/test_models_writer.py
- _same_model: read_served only
- measure: quick._close_call (417) only
- _transcript, _proxy_slice: measure only
- build_request: decide_commands build (283); tests/asks/test_decision_decide_build.py, test_decision_decide_route.py, test_decision_decide_commands.py; tests/review/decide/test_contract_amendments.py
- _option_ids: decide_commands (883) only
- run_of: decide_commands shadow-record (991); decision_shadow.not_built
- short_hash: result_line only
- readers of the two existing log lines: decide/eval/evidence.py:56-57, grader_eval/validity.py:27-29, skills/sc-issue-protocol/scripts/eval_allowed_files.py:620-622, pipeline/models.py:59-60

## Pre-check

- Files named by tasks exist, except the two new test files (tests/review/decide/test_debate_command.py, test_sensitivity_command.py).
- Symbols resolve (list above). `numbered_options`, `served`, `measure_agent` are new names.
- Dependents named by no task: none found for the changed symbols. .dev/research/jev-vs-keyword-table-611 imports build_request; its signature does not change.
