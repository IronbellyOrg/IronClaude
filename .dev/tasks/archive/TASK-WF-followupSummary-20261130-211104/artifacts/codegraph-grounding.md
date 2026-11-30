# Codegraph grounding: TASK-WF-followupSummary-20261130-211104

## Run state

- index_state: fresh
- checked_at: 2026-11-30T21:12:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-901
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-901
- access: mcp (`codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed"; 4474 files)
- tokens: none
- note: the source names only Markdown, test, fixture and evidence files plus one Python test file; codegraph indexes Python and YAML only, so the lookups below fall to the floor (Read, Grep) with no token needed.

## Resolved symbols

- `CONTRACT_PATH` (tests/skills/test_worker_contract.py:19): module-level path to `src/superclaude/core/WORKER-CONTRACT.md`; read by `_contract()` (line 852).
- `_contract()` (tests/skills/test_worker_contract.py:852): returns the contract text.
- `_check_rule(text, rule)` (tests/skills/test_worker_contract.py:856): splits the text at `**API-error continuation.**` and `**The resume note.**` for `api-error-*` rules.
- `src/superclaude/core/WORKER-CONTRACT.md`: S3 and S12 rows (lines 124 and 133), L2 row (156), L3 row (157), API-error continuation subsection (171-183) with the fenced retry message (181-183), sweep and W definitions (lines 111-122 area).
- `tests/skills/fixtures/` exists; no `api_error_halt` folder yet.
- Retained evidence (tracked since PR 933): `.dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/` holds `halt-before.pty`, `halt-after.pty`, `failover-inflight.pty`, the halt transcript (error record at line 11, `isApiErrorMessage: true`, `apiErrorStatus: 500`, stop_reason `stop_sequence`) and the failover transcript (no error record).

## Dependents

- New files only: `tests/skills/api_error_coordinator_sim.py`, `tests/skills/api_error_fake_worker.py`, `tests/skills/test_api_error_detection_run.py`, `tests/skills/test_api_error_recovery_run.py`, `tests/skills/fixtures/api_error_halt/*`.
- `WORKER-CONTRACT.md` is read (not changed) by the new tests; its existing dependents are `tests/skills/test_worker_contract.py` (CONTRACT_PATH) and the installed copy under `~/.claude/`. No contract edit is planned; if one becomes necessary the existing pins in `RULE_PHRASES` keys `api-error-*` must keep passing.
- Not touched: `src/superclaude/cli/observe/`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `tests/unit/test_ccsession_tiers.py`.

## Pre-check

Checked 2026-11-30 with Bash `test -e` and Grep (floor; the named files are Markdown, fixtures or tests that the index does not cover):

- All 6 task-named existing inputs resolve: `WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py`, `tests/skills/fixtures`, `.dev/issues/901/evidence/screen_probe.py`, `.dev/issues/392/e2e/run.py` (has `success()`), and the 5 retained evidence files under `.dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/`.
- The contract anchors `**API-error continuation.**` (line 171) and `**The resume note.**` (line 185) each occur once, so the helper can slice the subsection and its fenced message the same way `_check_rule` does.
- Not-touched files named in Constraints exist (`local-gateway-alias-proxy.py`, `src/superclaude/cli/observe`, `tests/unit/test_ccsession_tiers.py`).
- Dependents of touched code that no task names: none. The plan adds new files and reads the contract; the only existing dependent of the contract path is `tests/skills/test_worker_contract.py`, which Task 6 runs.
- Count: 0 missing, 0 unnamed dependents.
