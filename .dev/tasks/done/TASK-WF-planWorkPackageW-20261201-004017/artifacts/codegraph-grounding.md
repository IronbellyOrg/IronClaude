# Codegraph grounding for TASK-WF-planWorkPackageW-20261201-004017

## Run state

- index_state: fresh (codegraph_status: "Changes since index: 0 added, 0 modified, 0 removed", 4465 files)
- checked_at: 2026-12-01T00:38:07Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
- access: mcp (lookup tools listed)
- tokens: none (`SUPERCLAUDE_CODEGRAPH_PRIMITIVES` not set, no init or index running)
- Note: the contract file is Markdown, which codegraph does not index; every contract fact below comes from Read. Codegraph covered the Python test module only.

## Resolved symbols

| Name | Where | How resolved |
|---|---|---|
| `RULE_PHRASES` (dict) | `tests/skills/test_worker_contract.py:25` | `codegraph_search`, Read of lines 1-50 and 160-246 |
| `_check_rule` | `tests/skills/test_worker_contract.py:856-867` | `codegraph_callers`, Read |
| `_contract` | `tests/skills/test_worker_contract.py:852-853` | Read |
| `_patched_copy` | `tests/skills/test_worker_contract.py:1172-1175` | `codegraph_callers`, Read |
| `test_contract_states_rule` | `tests/skills/test_worker_contract.py:1012-1014` | Read |
| `test_rule_check_fails_when_rule_removed` | `tests/skills/test_worker_contract.py:1241-1248` | Read |
| S12 row (last row of the liveness table) | `src/superclaude/core/WORKER-CONTRACT.md:133`, table header at `:119` | Read |
| WC-16 coordinator-loop paragraph (the "sweep paragraph") | `src/superclaude/core/WORKER-CONTRACT.md:305-307` | Read |
| WC-7 | `src/superclaude/core/WORKER-CONTRACT.md:61`; pinned at `tests/skills/test_worker_contract.py:144` and `:456` | Read |
| Messages-carry-no-`--to` rule | `src/superclaude/core/WORKER-CONTRACT.md:67`; pinned at `tests/skills/test_worker_contract.py:554` | Read |

## Dependents

| Symbol | Dependents (call sites confirmed by Read unless marked lead) |
|---|---|
| `RULE_PHRASES` | `_check_rule` (`:856`), `test_rule_check_fails_when_rule_removed` (`:1242`), `test_api_error_check_fails_when_authoritative_cap_removed` (`:1178`), `_check_repo_setup_gated` (`:918`, reads one key), `test_api_error_check_fails_when_individual_clause_removed` (`:1201`, filters `api-error-` keys only) |
| `_check_rule` | `test_contract_states_rule` (`:1013`), `test_rule_check_fails_when_rule_removed` (`:1242`), `test_api_error_*` tests (`:1178`, `:1201`, `:1231`) |
| `_patched_copy` | nine negative tests (`:1178`, `:1201`, `:1231`, `:1242`, `:1272`, `:1279`, `:1290`, `:1302`, `:3581`); the new placement tests reuse it |
| Contract file `WORKER-CONTRACT.md` | Python readers: `tests/skills/test_worker_contract.py` (`CONTRACT_PATH`, `:19`), `tests/commands/test_worktrees_command.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_implement_commit_rules.py` (not read: lead, run in the executor's final check); installer `src/superclaude/cli/install_core.py:28` lists it for install; no plugin mirror found (`find plugins -iname WORKER-CONTRACT*` returned nothing) |
| S-row count text | No test or file counts the S rows. `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:486` says "liveness states `S0` to `S11`", already stale before S13 (S12 exists); not in this plan's scope |
| Write-verb audit | `AUDIT_ROOTS` (`tests/skills/test_worker_contract.py:2054-2058`) scans skills, commands and agents only, not `src/superclaude/core/`, so the new contract text needs no classification entry |

## Pre-check

Run 2026-12-01 after the plan was gated. Read-only; the plan was not edited by this step. Result: 6 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents found.

| Check | Result |
|---|---|
| Files named by tasks exist | `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py`, `tests/commands/test_worktrees_command.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_implement_commit_rules.py`, `src/superclaude/hooks/scripts/launch-level-guard.sh`, `.dev/issues/950/worker-design/design-addendum-answer4.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: all exist |
| Contract anchors Task 1 and Task 2 rely on | Each occurs once: the row `| S12 API-error halt |` (line 133, the table's last row), `**Answers and acks.**`, `### WC-16. Coordinator loop`, `### Issue pipeline duties`, `anything else it cannot prove is could not determine.`, `A missing heartbeat is absence, never death.`, `` `/sc:sweep` recommends nothing ``, `- A semantic change is` |
| New text absent today | `S13` and `cap_reached` occur 0 times in the contract; `liveness-cap-row` and `S13` occur 0 times in the test module; no helper name of Tasks 4 to 6 exists |
| Test anchors Tasks 3 to 6 rely on | `_check_rule`, `_patched_copy`, `_contract`, `test_rule_check_fails_when_rule_removed` and the RULE_PHRASES keys `liveness-sweep-and-states`, `WC-7`, `wc7-skill-invocation`, `messages-carry-no-to`, `WC-16` each occur once; `import pytest` is present |
| Baseline | `uv run pytest tests/skills/test_worker_contract.py` gives 808 passed; the new `-k` selectors select 0 tests today (so each Task's acceptance run is a real before and after); `uv run ruff check tests/skills/test_worker_contract.py` passes |
| Dependents of the touched symbols that no task names | None for the Python symbols (RULE_PHRASES, `_check_rule`, `_patched_copy`: listed under Dependents above, all unaffected by one added key). Contract readers outside the module (`tests/commands/test_worktrees_command.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_implement_commit_rules.py`) are named in Task 6's acceptance run. Not read: those three files' assertions (lead). Out of scope and named in Constraints: the `S0` to `S11` line of the technical reference |
| Plan edits by this step | None |
