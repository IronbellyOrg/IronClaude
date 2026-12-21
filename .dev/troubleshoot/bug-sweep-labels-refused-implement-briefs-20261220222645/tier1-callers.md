# Tier 1 callers (index_state: fresh, graph:unresolved; rows are leads, confirmed by Grep + Read)

| Symbol | Caller (file:line) | resolution |
|---|---|---|
| `_freeze_codes` | src/superclaude/cli/sweep/classify.py:305 (`_rule_waiting_signal`) | grep-confirmed |
| `_freeze_codes` | src/superclaude/cli/sweep/classify.py:533 (`policy_of`) | grep-confirmed |
| `policy_of` | src/superclaude/cli/sweep/classify.py:1111 (frozen worktree set) | grep-confirmed |
| `policy_of` | src/superclaude/cli/sweep/classify.py:1140 (ClassifiedRow.policy) | grep-confirmed |
| `policy_of` | tests/sweep/test_classify.py:447, :462, tests/sweep/test_report.py:35 (import) | grep-confirmed |
| `ClassifiedRow.policy` | src/superclaude/cli/sweep/report.py:652, :1028; src/superclaude/cli/observe/view.py:766; src/superclaude/cli/coord_watch/observation.py:109 | grep-confirmed |

No other source file calls `_freeze_codes`; one shared filter feeds both rule 4 and `policy_of`.
