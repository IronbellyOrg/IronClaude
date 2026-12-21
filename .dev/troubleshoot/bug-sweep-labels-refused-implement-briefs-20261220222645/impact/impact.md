---
status: partial
caller: sc-troubleshoot-protocol
index_state: fresh
checked_at: 2026-12-20T22:39:22Z
advisory: false
degraded: [graph:ambiguous, graph:unresolved]
contract_path: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/impact/return-contract.yaml
---

# Impact: policy_of, _freeze_codes

## Summary

Two symbols in src/superclaude/cli/sweep/classify.py were looked up at depth 2. `policy_of` has 2 same-named definitions (the second is an unrelated test helper); the sweep one is used for the numbers below. Production dependents are all inside classify.py; the broad transitive set is test code that calls `classify_all` or the sweep run.

| symbol | definition | prod (shown/total) | test (shown/total) | transitive | truncated |
|---|---|---|---|---|---|
| policy_of | src/superclaude/cli/sweep/classify.py:528 | 1/1 (`classify_all`) | 4/4 | 84 at depth 2 | false |
| _freeze_codes | src/superclaude/cli/sweep/classify.py:189 | 2/2 (`_rule_waiting_signal`, `policy_of`) | 0/0 | 12 at depth 2 | false |

## How to read this

Rows locate code and are not citations until marked `call-site-verified`. An empty list never proves there are no dependents. While `advisory: true`, nothing here may change a severity, gate or verdict (here `advisory` is false).

## Readiness

| field | value |
|---|---|
| access | mcp |
| index_state | fresh (changes since index: 0 added, 0 modified, 0 removed) |
| checked_at | 2026-12-20T22:39:22Z |
| cli_version | 1.6.2 |
| pin | 1.6.2 (pin_match true) |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/issue-1363 |
| project_path | /home/coder/workspaces/worktrees/IronClaude/issue-1363 |
| worktree_relation | own |

## Input

Symbols: policy_of, _freeze_codes. Depth 2, limit 20.

## Definitions

| name | file:start-end | kind | mapped_by |
|---|---|---|---|
| policy_of | src/superclaude/cli/sweep/classify.py:528 | function | name |
| _freeze_codes | src/superclaude/cli/sweep/classify.py:189 | function | name |

### Ambiguous

- policy_of: src/superclaude/cli/sweep/classify.py:528 (used) and tests/issue_pipeline/test_membership_parity.py:154 (a test helper that builds an `ApproverPolicy`; unrelated, not queried)

## Production dependents

| symbol | caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|---|
| _freeze_codes | _rule_waiting_signal | src/superclaude/cli/sweep/classify.py | 293 | 305 | call-site-verified | 1 | callers |
| _freeze_codes | policy_of | src/superclaude/cli/sweep/classify.py | 528 | 533 | call-site-verified | 1 | callers |
| policy_of | classify_all | src/superclaude/cli/sweep/classify.py | 1036 | 1111 | call-site-verified | 1 | callers |
| policy_of | classify_all | src/superclaude/cli/sweep/classify.py | 1036 | 1140 | call-site-verified | 1 | callers |
| policy_of | classify_step | src/superclaude/cli/sweep/module.py | 66 | null | def-line | 2 | impact |

## Test dependents

| symbol | caller | file | def_line | call_site_line | resolution | hop | source |
|---|---|---|---|---|---|---|---|
| policy_of | real | tests/sweep/test_report.py | 209 | null | def-line | 1 | callers |
| policy_of | test_policy_of_is_independent_of_the_class | tests/sweep/test_classify.py | 461 | null | def-line | 1 | callers |
| policy_of | test_resume_needed_alone_is_not_a_frozen_plan | tests/sweep/test_classify.py | 444 | null | def-line | 1 | callers |
| policy_of | test_probe_print_policy_for_each_code | .dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_policy.py | 60 | null | def-line | 1 | callers |

The depth-2 impact list for `policy_of` also names about 80 test functions in tests/sweep, tests/engine, tests/issue_watch and other folders that reach `classify_all` through a shared helper; they are not listed row by row (see `dependents_omitted`).

## Limits

shown/total: policy_of callers 8 found (4 functions plus 3 import rows plus the probe file), _freeze_codes callers 3. No truncation. Call-site budget: 4 verified, 0 unresolved, 0 dropped (limit 5 per symbol, 20 per run).

## Degraded and fallbacks

- graph:ambiguous: `policy_of` has two definitions; the sweep one was chosen by `file`.
- graph:unresolved: test rows and the hop-2 row keep `resolution: def-line` and are counted, not cited.
