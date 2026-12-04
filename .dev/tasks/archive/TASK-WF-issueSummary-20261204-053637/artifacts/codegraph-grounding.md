# Codegraph grounding: TASK-WF-issueSummary-20261204-053637

## Run state

- index_state: fresh (MCP `codegraph_status`: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-04T05:40:03Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-954
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-954
- access: mcp (lookup tools listed)
- tokens: graph:stale was NOT set. The status answer carried a warning ("Pending resolution: 183336 references from an interrupted index run; some caller/impact edges are missing"). A startup `codegraph init` was still running when the run began; it was waited out (ended within the first 5 s poll) before the status above. Because caller edges may be incomplete, every graph row below is a lead only and was confirmed with Grep or Read.
- Source paths: the source (`source.md`) names files under the `Coordinator` checkout. This run reads the same repository in its own worktree, so each path below is repo-relative and was read here.

## Resolved symbols

| Symbol / file | Location (this worktree) | How resolved |
|---|---|---|
| `main.add_command(sweep_group, name="sweep")` | src/superclaude/cli/main.py:585-587 (deferred import with `# noqa: E402,I001` comment) | Grep + Read |
| `_read_contracts` | src/superclaude/cli/sweep/probes.py:2015 | codegraph_search, Read |
| `WORKTREE_GONE_REASON = "worktree removed: contract gone"` | src/superclaude/cli/sweep/probes.py:2001 | codegraph_search, Read |
| `_outside_reason` | src/superclaude/cli/sweep/probes.py:2004 | Read |
| `_contract_candidates` | src/superclaude/cli/sweep/probes.py:1251 | Read |
| `_contract`, `_contract_from_text`, `_yaml_top`, `_inside`, `_check_inside`, `_stable` | src/superclaude/cli/sweep/probes.py:868, 839, 824, 674, 682, 692 | Read |
| `CONTRACT_LIMIT`, `RUN_ID_RE = r"run_[0-9a-f]{12}"`, `DISPATCH_ID_RE = r"ctx_[0-9a-f]{12}"` | src/superclaude/cli/sweep/probes.py:108, 54, 55 | Grep |
| `collect` call of `_read_contracts` | src/superclaude/cli/sweep/probes.py:1901 (root is `paths[0]` from `_worktree_paths`, line 1754-1763) | Read |
| `ContractRecord`, `OrcaObservation` (fields `dispatch`, `run`, `dispatch_started`, `dispatch_ended`, `worktree_path`, `task_spec_text`, `body_text`), `SourceCoverage`, `CONTRACT_FILE`, `WC4_KEYS` | src/superclaude/cli/sweep/models.py:174, 142, 326, 24, 27 | Read |
| `_contract_for`, `_rule_finished`, `contract_problems`, `classify`, `_SETTLED_OUTCOMES`, `_source_flags` | src/superclaude/cli/sweep/classify.py:663, 359, 134, 457, 103, 916 | codegraph_node, Read |
| Source coverage rendering (`coverage`, `unscanned`) | src/superclaude/cli/sweep/report.py:305-315 (text), 915-917 (JSON) | Read via Grep |
| `_check_root`, `_find_root`, `--root` option | src/superclaude/cli/sweep/commands.py:91, 82, 352 | Grep |
| Worker contract removal rule | src/superclaude/core/WORKER-CONTRACT.md:292 (and guard sentence at 293) | Read |
| Rule-phrase tests for that file | tests/skills/test_worker_contract.py (`RULE_PHRASES`, `test_contract_states_rule`) | Read |
| `.dev/sweeps/` ignore rule (pattern for the new rule) | .gitignore:256 | Read; `git check-ignore` shows `.dev/run-contracts/...` is not ignored today |

## Dependents

Confirmed by Grep/Read (graph rows were leads only).

- `ContractRecord` (codegraph_impact: 14 symbols, leads): constructed in src/superclaude/cli/sweep/probes.py:851 and in tests/sweep/test_report.py (many sites, for example lines 299, 471, 958, 1988-1990) and tests/sweep/test_classify.py:157 (`contract(...)` helper passes `**kw`). Read by classify.py (`_blocked_contract`, `_rule_finished`, `_health`, `_result`, `policy_of`, `contract_problems`) and report.py:179. A new field with a default breaks none of these.
- `_read_contracts`: one production caller, `collect` (probes.py:1901); tests call it positionally with `(rows, (root,), NOW_T, sources[, budget])` at tests/sweep/test_probes_allowlist.py:2547 and 2569. The positional signature must stay valid.
- `WORKTREE_GONE_REASON` and its row: asserted by `test_a_contract_in_a_removed_worktree_says_the_worktree_is_gone` (tests/sweep/test_probes_allowlist.py:2551-2570): with no kept copy the row must stay `unscanned == WORKTREE_GONE_REASON`.
- `_contract_candidates`: used by `_read_contracts` and asserted in tests/sweep/test_probes_allowlist.py (lines 2363-2534).
- `tests/sweep/test_probes_allowlist.py:563` `test_probes_source_holds_no_write_verb_even_as_a_string` collects every string constant of probes.py and requires it to be disjoint from `FORBIDDEN_VERBS`; new probes.py strings must respect this.
- `src/superclaude/core/WORKER-CONTRACT.md` is read by tests/skills/test_worker_contract.py (rule phrases), and also referenced by tests/skills/test_coordinator_startup_contract.py and tests/commands/test_worktrees_command.py (not checked line by line; leads).
- No `run-contracts` or `contract keep` string exists in src/ today (Grep): the command group is new.

## Pre-check

Run after Wave 3 passed (advisory; the plan was not edited by this step). Method: `test -e` on each file a task names, Grep/Read for each existing symbol, and a read of each caller listed under Dependents.

- Files: all 17 existing files named by Tasks 1 to 10 exist in this worktree. `src/superclaude/cli/contract.py` does not exist, as planned (Task 2 creates it).
- Symbols that resolve: `_check_root`, `_find_root` (sweep/commands.py:91, 82), `parse_time` (probes.py:484), `_stable` (probes.py:692), `_STATUS_OUTCOME` (classify.py:123), `_force_unknown` (classify.py:446), `NOTE_INCONSISTENT` (classify.py:79), `FORBIDDEN_VERBS` and `NOW_T` (tests/sweep/test_probes_allowlist.py), fixtures `sweep_root`, `patch_orca`, `patch_git` (tests/sweep/conftest.py), `RULE_PHRASES` and `test_contract_states_rule` (tests/skills/test_worker_contract.py), `main.add_command(sweep_group, name="sweep")` (main.py:587).
- Dependents of touched symbols that no task names: `probes._scope_guard` (probes.py:1947) drops any contract whose path is not inside an allowed path; the sweep root is the first allowed path (`_worktree_paths`, probes.py:1763), so a kept copy at `<root>/.dev/run-contracts/...` survives it. Task 5's accepted-copy test goes through `_read_contracts` only; it does not prove the guard keeps the copy, which the end-to-end read-only run in Task 8 does exercise (lead, not a missing task).
- Unverified (carried from the source, not checkable offline): whether Orca fills `dispatch_ended` for every settled worker; whether `worker-start` results carry the Run id. Task 6 and Task 10 handle the first; the second only affects which `--run` value the coordinator passes.
- Unresolved graph rows: none cited without a Read.
