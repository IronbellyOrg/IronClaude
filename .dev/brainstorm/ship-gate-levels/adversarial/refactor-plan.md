# Refactoring Plan (auto-approved)

Base: Variant 2 (tiebreaker). Incorporated: Variant 1.

## Planned changes
| # | Change | Source | Integration | Risk |
|---|---|---|---|---|
| 1 | Remove the runtime `guard_ready` layer, `level_guard_absent` and the hash pin; keep its honest limit statement as the reason | C-002 (V1 wins) | rewrite "Recommendation", "Why not" | Low |
| 2 | Keep the check after `_revalidate` but as the same `level_gated` skip on the open set | C-003 (V2) | `cycle.py` row | Low |
| 3 | Add V1's tests: Full Submit never in the set; set is a subset of {Worktree, Full} | U-003 | Tests | Low |
| 4 | Add the L2 pre-push observation to the Full list | C-004 | Evidence | Low |
| 5 | Add the negative run (guard absent) to OB-H2 | A-001 | Evidence | Low |
| 6 | Add the self-approval condition (approver equals the launch account stays gated) | A-003 | new element, test | Medium |
| 7 | Add the guard facts the orchestrator read first-hand | orchestrator | Confinement | Low |
| 8 | Drop `audit.py` from the files list (no new reason) | C-005 | Files | Low |

## Not made
- `guard_ready` in the watcher; the hash pin (breaks on every legitimate guard upgrade; same-user state cannot prove readiness).

## Review status: auto-approved
