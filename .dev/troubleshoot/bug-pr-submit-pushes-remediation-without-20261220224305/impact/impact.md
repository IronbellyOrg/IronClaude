---
status: partial
caller: sc-troubleshoot-protocol
index_state: stale
checked_at: 2026-12-20T23:39:48Z
advisory: false
degraded: [graph:stale]
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/impact/return-contract.yaml
---

# Impact report

## Summary

Two symbols named in the proposed fix were looked up in the codegraph index: `pr_head_ok` (the head guard that the new check sits beside) and `HALT_REASONS` (the halt-reason set that gains `pr_not_open`). The index reports an interrupted indexing run, so every count is a floor and an empty list proves nothing.

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| pr_head_ok | src/superclaude/pr_submit/fsm.py:665-689 | 0/0 | 15/15 | 3 (depth 2) | false |
| HALT_REASONS | src/superclaude/pr_submit/conflicts.py:151-178 | 0/0 | 0/0 | 0 (depth 2) | false |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict (here `advisory` is false).

## Readiness

| field | value |
|---|---|
| access | mcp |
| index_state | stale (the status call reports 106396 references left unresolved by an interrupted index run; 0 added, 0 modified, 0 removed files since the index) |
| checked_at | 2026-12-20T23:39:48Z |
| cli_version | 1.6.2 |
| pin | 1.6.2 |
| pin_match | true |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/issue-1153 |
| project_path | /home/coder/workspaces/worktrees/IronClaude/issue-1153 |
| worktree_relation | own |

## Input

Symbols: `pr_head_ok`, `HALT_REASONS`. Depth 2, limit 20.

## Definitions

| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| pr_head_ok | src/superclaude/pr_submit/fsm.py:665-689 | function | name |
| HALT_REASONS | src/superclaude/pr_submit/conflicts.py:151-178 | variable (frozenset) | name |

## Production dependents

None found in the index for either symbol. For `pr_head_ok` this matches the docstring of `fsm.py` (it has "no caller in code, only in the SKILL prose"); the SKILL prose is not in the call graph, so the list says nothing about it.

## Test dependents

`pr_head_ok` (hop 1, resolution `def-line`, source `callers`):

| caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|
| test_head_binding_reads_the_named_folder | tests/pr_submit/test_worktree_binding.py | 76 | null | def-line | 1 | callers |
| test_unpublished_commit_in_the_named_folder_breaks_the_binding | tests/pr_submit/test_worktree_binding.py | 89 | null | def-line | 1 | callers |
| test_head_binding_matches_pr_head | tests/pr_submit/test_pre_pr_checks.py | 143 | null | def-line | 1 | callers |
| test_head_binding_requires_exact_branch | tests/pr_submit/test_pre_pr_checks.py | 153 | null | def-line | 1 | callers |
| test_head_binding_rejects_local_commit_ahead_or_behind | tests/pr_submit/test_pre_pr_checks.py | 159 | null | def-line | 1 | callers |
| test_head_binding_fails_closed_on_missing_or_detached_branch | tests/pr_submit/test_pre_pr_checks.py | 164 | null | def-line | 1 | callers |
| test_head_binding_fails_closed_on_bad_commit_ids | tests/pr_submit/test_pre_pr_checks.py | 173 | null | def-line | 1 | callers |
| test_head_binding_cross_repo_rule | tests/pr_submit/test_pre_pr_checks.py | 180 | null | def-line | 1 | callers |
| head_check | tests/pr_submit/test_conflict_e2e.py | 203 | null | def-line | 1 | callers |
| pre_push_guard | tests/pr_submit/test_conflict_e2e.py | 309 | null | def-line | 1 | callers |
| test_head_guard_accepts_merged_pr_with_deleted_branch_inputs | .dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/repro/test_repro_unchecked_state.py | 19 | null | def-line | 1 | callers |
| (file rows via import, 4) | test_worktree_binding.py, test_pre_pr_checks.py, test_conflict_e2e.py, the throwaway repro file | 1 | null | def-line | 1 | callers |

Transitive rows (from the impact lookup, hop 2 meaning "two or more", `def-line`, source `impact`): `start_tier2_cycle` (tests/pr_submit/test_conflict_e2e.py:777), `run_tier1_sync_cycle` (:522), `test_x3_tier2_merge_with_a_scripted_resolution` (:888).

`HALT_REASONS`: no callers found; the index also shows `test_report_and_halt_reasons_overlap_in_exactly_eight` (tests/pr_submit/test_conflicts_core.py:1304) by name search, which reads the set but is not recorded as a caller edge.

## Limits

`pr_head_ok`: 15 of 15 callers shown (11 function rows plus 4 file-level import rows); no truncation. `HALT_REASONS`: 0 of 0. Call-site budget: 0 verified, 0 unresolved, 0 dropped (no production hop-1 row exists to confirm).

## Degraded and fallbacks

- `graph:stale`: the index reports an interrupted run with unresolved references; rows are kept as leads and no count feeds a gate.
