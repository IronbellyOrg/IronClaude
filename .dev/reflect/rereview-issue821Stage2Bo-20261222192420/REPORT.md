review: 2 of 4

The guard on this session that limits what it may start (the launch-level guard) blocked my message to the team lead, so the report is returned here instead.

| Status | Result |
|---|---|
| DONE | Re-reviewed the regenerated plan against the prior review, the diff and the real code. Verdict FAIL: one new blocking finding. |
| NEXT | The coordinator reads this reply, because the message could not be sent. The plan goes to repair for R2-1. |

## Evidence (diff-w.txt, abridged)
- 15c15 Goal: "A row is never dropped ... the coordinator's listing, its result and stage file scan and the `status` counts read rows as the entries they stand for".
- 19,22c19,22: discover.py in scope; "Fourth, a row is never dropped"; invariant "no row is ever removed except by `reset` of a tombstone row or by a transition that writes the full entry back".
- 49c49, 54,55c54,55 (Task 2): adds `expand_completed`; "`mark_retry_closed` and `mark_claimed` refuse it as they refuse a missing entry today".
- 68c68 (Task 3): "There is no retention constant and no function that removes a row".
- 79-104: the eviction task is removed; the rehydrate task (now Task 5, `Depends on: Task 2`) comes before compaction is wired in (Task 6).
- 116c120 (Task 6): the 1611 test is reseeded `claimed=(500,), in_backoff=(600,), over=1`; the tombstone case moves to a new test.
- 131c136 / 149c153: `expand_completed` in `status_report` and after discover.py:396.

## Prior blocking findings
| Finding | Status | Evidence |
|---|---|---|
| B-1 | resolved | The old seed is at tests/issue_watch/test_cycle.py:10659. The new seed holds a 2-day claim (`_W13_PAST`, :10556) and an entry still in backoff, and neither can be trimmed (src/superclaude/cli/issue_watch/record.py:934-945) or compacted, so :10667 and :10669 still hold. The other 1611 tests trim under the limit first (:10604, :10637-10653). |
| B-2 | resolved | One `doc` feeds `claims` (src/superclaude/cli/issue_pipeline/discover.py:401), the claimed set and `scan_files` (:402-403) and the counts (:411). Status counts come from cycle.py:2544-2549. `claim_file` and `_read_next_steps` accept a missing cwd (:72-73, :93-95). The tests can fail: they check that `counts["claimed"]` is 2 and that issue 9's files rows are listed. |
| B-3 | resolved | No eviction, no retention constant, no `evicted_rows`. A row is removed only by `reset` of an exhausted row, by `_with_entry` and by `rehydrate`. R2-1 covers a gap in `_with_entry`. |

**Medium findings:** M-1 answered, M-2 answered, M-3 partly (see R2-1), M-4 partly (see R2-4), M-5 answered, M-6 answered, M-7 answered, M-8 answered, M-9 answered, M-10 answered.

**Notes:** N-1 not answered (Task 12 still says `Covers: REQ-821002, REQ-821003`), N-2 partly, N-3 answered, N-4 answered, N-5 answered, N-6 answered.

## New findings
- **R2-1 Blocking (Decision), origin=changed.** The Task 2 test text runs `fail` and `mark_pending` "from no entry" on a document that holds a row, so the issue has only a row. It then asserts "entry and no row". The acceptance line says the verbs are never asked to act on a row-only issue, and that `mark_claimed` refuses one "as they refuse a missing entry today". But `mark_claimed` accepts a missing entry (T-11, record.py:884-886).
  - An implementer who follows the stated text as written builds a test that treats "`fail` on an issue that has only an exhausted row replaces the tombstone with a failed entry at attempts 1" as correct, plus a refusal check that cannot pass.
  - This is wrong because the change removes a row that refuses a second launch, against the plan's own invariant (plan line 21).
  - No code guards it. The cycle is safe today only because `_candidates` calls `rehydrate` before every verb (cycle.py:1348).
- **R2-2 Medium, origin=changed:** the Task 5, 7 and 8 tests call `record.compact_store`, which Task 3 writes, but these tasks declare only `Depends on: Task 2`.
- **R2-3 Medium, origin=changed:** `rehydrate` sets `approver_id` and `approved_at` to None.
  - The `already_dispatched` line for a compacted claim then has null approver fields (cycle.py:1104-1105), and plan line 22 does not list this loss.
  - Task 9's "decision lines equal" holds only when lines are compared as (issue, reason) pairs, the way `_decisions` does (test_cycle.py:3093-3094).
- **R2-4 Medium, origin=changed:** Task 9's re-arm test reuses `_claimed_run`, whose claim is 10 minutes old (test_cycle.py:6336-6343), so nothing is compacted. That contradicts the new `_aged_claimed_run` and the "really holds a row" check.
- **R2-5 Medium, origin=changed:** Task 7's status test never says the store holds an aged claim or a tombstone, so it can pass when nothing was compacted.
- **R2-6 Note:** test_cycle.py:10681 monkeypatches `atomic.write_prepared_bytes` (:10690). It does not use `FailingStore` as the plan says.
- **R2-7 Note:** the `store` helper (tests/issue_pipeline/test_discover.py:693-695) builds through `doc_of` and cannot write rows.

**Checked with no defect found:**
- The rehydrated floor matches cycle.py:1566, and a rehydrated tombstone reaches `_reclaim` (:1643-1644).
- Every verb call uses `c.n` after `_candidates` (:1470, :1575, :1772, :1957, :2047, :2115, :2127).
- The replay pass reads only `unknown` entries (:1999).
- `DryRunDoc` holds no entries (record.py:1143-1147).
- The stale and retry lists skip rows (cycle.py:2290-2298, :2569).
- I found no path to a second launch or lost claimed work while the cycle is in control.

## Verdict
verdict: FAIL

## Follow-up candidates
R2-2, R2-3, R2-4, R2-5.

## Findings block
```findings-v1
{"id": "R2-1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "`mark_claimed` refuse it as they refuse a missing entry today", "refs": [], "claim": "Task 2 tests fail and mark_pending on a row-only issue as dropping the row, while its acceptance says such calls never happen and that mark_claimed refuses them, which record.py:884-886 contradicts."}
{"id": "R2-2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "building the compacted store with `record.compact_store(doc_of(...), frozenset(), NOW, 0)`", "refs": [], "claim": "Tasks 5, 7 and 8 use compact_store from Task 3 but depend only on Task 2."}
{"id": "R2-3", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "it keeps the approval event id, the claim time and the re-arm floor", "refs": [], "claim": "A compacted claim loses approver_id and approved_at, which then disappear from its decision lines, and the plan does not name this loss."}
{"id": "R2-4", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "reuse `_world`, `_status` and `_claimed_run`, `:6320-6345`", "refs": [], "claim": "The re-arm test reuses a 10-minute claim that compaction cannot touch."}
{"id": "R2-5", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "a store compacted with `record.compact_store(doc, frozenset(), CYCLE_NOW, 0)`", "refs": [], "claim": "The status test can pass when nothing was compacted."}
{"id": "R2-6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "use `FailingStore(tmp_state, fail_saves=(1,))` as", "refs": [], "claim": "The cited test monkeypatches the atomic write and does not use FailingStore."}
{"id": "R2-7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`store` (`:693`), `put` (`:698`)", "refs": [], "claim": "The store helper cannot write a document that holds rows."}
{"prior": "B-1", "status": "resolved"}
{"prior": "B-2", "status": "resolved"}
{"prior": "B-3", "status": "resolved"}
```

**Not checked:** I did not re-check the line numbers of Task 1's schema test pins or Task 11's design-document lines. Codegraph was not used because the brief gave no `index_state`.
