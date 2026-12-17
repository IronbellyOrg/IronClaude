# Invariant Probe (Round 2.5)

Run by the orchestrator in the fault-finder role (not an advocate); no separate agent call, to bound cost.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | A dry-run replay writes nothing | ADDRESSED | HIGH | M-01: cycle.py:1407-1419 saves the shadow file when `would_launch` is set |
| INV-002 | guard_conditions | Migration input is a well-formed store | ADDRESSED | HIGH | M-04: record.py:399-400 only catches ValueError and RecursionError |
| INV-003 | state_variables | `seen_status` still holds the source Status when a retained entry is replayed | UNADDRESSED | MEDIUM | record.py:794-799 prunes undiscovered issues; predicates.py:349-355 then gives `implement_source_unknown`; carried as M-12 (reachability unread) |
| INV-004 | count_divergence | Nine audit rows, as the source says | ADDRESSED | MEDIUM | M-07: Task 7 adds 11 (source.md:71, :324) |
| INV-005 | collection_boundaries | The stop-after-first-entry rule applies to every list outcome | ADDRESSED | MEDIUM | M-08: source.md:143-145 vs Task 9 text |
| INV-006 | interaction_effects | Task 3's re-arm refusal and Task 9's replay agree on the launch time used as `since` | UNADDRESSED | LOW | `since` is `pending_at` plus skew (source.md:292); a successful T-15 sets `updated_at` but not `pending_at`, so a person's move made between the first launch and the replay is newer than `since`. Not raised by any card; probe-only, not a merged finding |
| INV-007 | sufficiency_challenge | Fixing the shadow-file save alone makes plan:128 pass | ADDRESSED | HIGH | No: plan:128 also needs the "would retry" text, which cli.py:147-148 does not print. Kept as two findings (M-01, M-02) |
| INV-008 | sufficiency_challenge | Adding a damaged-store pass-through alone makes Task 4's acceptance run pass | ADDRESSED | MEDIUM | Task 4's test-edit list is also incomplete (M-10); both are carried |

HIGH items UNADDRESSED: none. `unaddressed_invariants: []`.
