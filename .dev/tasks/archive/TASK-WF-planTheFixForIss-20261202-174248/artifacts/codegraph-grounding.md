# Codegraph grounding (issue 980 plan)

## Run state

- index_state: partial (status call succeeded: 4793 files, 0 changed; but the index reports "116402 references from an interrupted index run", so caller and impact edges are incomplete)
- checked_at: 2026-12-02T17:43Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-980
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-980
- access mode: MCP `codegraph_status`
- token: graph:stale-edges (caller and impact rows are not trusted; Grep and Read did the lookups; this never changes the package status)

## Resolved symbols

Read directly from the worktree at HEAD 347d0049d (not from the issue's line numbers):

- `src/superclaude/core/WORKER-CONTRACT.md` (417 lines): WC-3 ask rule (:55), WC-14 (:66), Messages carry no `--to` (:69), liveness "The wait" (:118-127), "The sweep" (:129), state table S0 to S13 (:135-150), answers and acks A1 to A4 (:152-165), ladder L0 to L5 (:167-178). Adoption and handoff rows H1 to H9 are near :332-347 (not re-read in this run; the task that edits them reads them first).
- `src/superclaude/cli/sweep/probes.py`: `ALLOWED_ORCA` (:54), `FORBIDDEN_TOKENS` (:81), `check_orca_argv` (:295), `_tail_from_bytes` (:873), `_transcript` (:906), `read_transcript_tail` (:952), `_tab_map` (:957), `collect` (:1565), `_read_transcripts` (:1702).
- `src/superclaude/cli/sweep/models.py`: `TranscriptTail` (:167, fields path, session_id, readable, last_record_ts, first_record_ts, tail_complete, mtime, project_key; no record text), `SessionRow` (:190), `Classification` (:251, `waiting_kind` "a" or "b"), `ClassifiedRow` (:292), `SweepResult` (:300).
- `src/superclaude/cli/sweep/classify.py`: `_rule_waiting_signal` (:227), `RULES` tuple (:346-356, order blocked_contract, orca_exit_proof, fenced, waiting_signal, working, finished, idle, person_active, fallback), `classify` (:370), `classify_all` (:887).
- `src/superclaude/cli/sweep/report.py`: `_waiting_a` (:240), `_waiting_b` (:291), `NO_CONTRACT_HEADING` (:43), `render` (:630), `to_json` (:635).
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (84 lines): blocks common, worktree, full, round, submit, research, spec, plan, planfull, implement*, debug*, result. "Waiting for approval" at :31.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: docstring of `prompt` and `launch` (:35-70), launch via `orca agent launch --surface terminal`.
- `src/superclaude/hooks/scripts/worker-stop-guard.sh`: log-only Stop hook, exits 0 always, registered in hooks.json.
- Tests that pin related text: `tests/skills/test_worker_contract.py` (`RULE_PHRASES`, `test_contract_states_rule`, S13 placement tests), `tests/skills/test_launch_prompt_handoff.py` (block order, secrets line equality), `tests/skills/test_issue_orca_worktree.py` (:1179 "Waiting for approval"), `tests/sweep/` (test_classify.py, test_report.py, test_probes_allowlist.py, test_readonly.py, test_cli_contract.py, conftest.py, fixtures/).
- Paid-run tooling: `tests/skills/test_api_error_recovery_run.py:388` is gated only by `shutil.which("claude")`; `pyproject.toml` has `--strict-markers` and a markers list (no `paid_real`); `tests/conftest.py` exists; `tests/paid/` does not exist; `src/superclaude/cli/eval/suites/real.yaml` is PTY-driven with required binary `claude`.
- No tracked mirror of WORKER-CONTRACT.md or launch-prompt.md exists under `plugins/`; `.claude/` copies are gitignored sync-dev output (`make sync-dev`).
- `git grep 'DECISION NEEDED'` over src and tests: nothing (accuracy check, row 19).

## Dependents

(Grep and Read; codegraph edges stale.)

- WORKER-CONTRACT.md rule text is pinned by `tests/skills/test_worker_contract.py`; any new rule or S-row needs a matching pin there and must keep the S13 placement and read-only tests green.
- `launch-prompt.md` blocks are assembled by `orca_worktree.py prompt`; tests `tests/skills/test_launch_prompt_handoff.py` (`test_c9_block_order_is_pinned`) and `tests/skills/test_issue_orca_worktree.py` must keep passing when a marker rule is added.
- `TranscriptTail` is built in `probes._tail_from_bytes` and consumed by `classify` joins (`_join_transcripts`, `_last_activity`); a new field needs a default so existing constructors in tests/sweep keep working.
- `RULES` order matters: a new ask rule joins before `working` so a live worker with a marker line is not shown only as working.
- `report.render` and `to_json` shape is pinned by `tests/sweep/test_report.py` and `tests/sweep/test_cli_contract.py`.
- The read-only guarantee is pinned by `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` (forbidden-verb scan).

## Pre-check

Grep and Read (codegraph edges stale). All 22 files named by the 15 tasks exist. Named test anchors exist: `RULE_PHRASES` and `test_rule_check_fails_when_rule_removed` in tests/skills/test_worker_contract.py, `test_c9_secrets_line_in_every_prompt_equals_the_contract` and `test_c9_block_order_is_pinned` in tests/skills/test_launch_prompt_handoff.py, the `RULES` name-order assertion at tests/sweep/test_classify.py:379 (Task 6 updates it), `_header` and `_footer` in report.py, previous-sweep handling in ledger.py. New files the plan creates (do not exist yet, by design): tests/paid/__init__.py, tests/paid/budget.py, tests/paid/test_budget.py, tests/paid/test_terminal_asks_real.py. Dependents no task names: none found beyond those in the Dependents section.
