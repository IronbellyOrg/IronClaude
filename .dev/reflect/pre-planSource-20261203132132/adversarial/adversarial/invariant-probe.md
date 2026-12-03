# Invariant Probe (Round 2.5, AD-1)

- Fault-finder: one independent read-only agent (not an advocate), given the Round 1 and Round 2 transcripts, the diff analysis and the emerging consensus (FAIL; BLOCKING F-01, F-02, R1-01, R2-02=R3-01, R2-03, R2-08).
- Six categories probed, including sufficiency_challenge on every agreed BLOCKING fix. No Stage 1 branch-trace.md exists, so sufficiency evidence is inline source enumeration.
- Orchestrator verified INV-001's code facts in this run: `cycle.py:1474-1490` (`_recover_unknown` returns while `launch.AUTO_RETRY_ALLOWED` is False), `launch.py:107` (`AUTO_RETRY_ALLOWED = False`), `tests/issue_watch/test_auto_retry_gate.py:57-59` (pinned False unless the live-test doc records PASS), `tests/issue_watch/test_cycle.py:6750-6815`, `:7470` (retry tests monkeypatch the gate True).

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables / sufficiency_challenge | R1-01's Safety basis assumes an unreadable roster can reach `_close_unspent` in a cycle that runs | UNADDRESSED -> resolved in follow-up (see below) | HIGH | Only route is `_recover_unknown` -> `_replay` (`cycle.py:1567-1568`, `:1576-1578`, `:1601-1603`); `_recover_unknown` returns at once while the gate is False (`cycle.py:1480-1481`, `launch.py:107`, pinned by `test_auto_retry_gate.py:57-59`); first-launch `_revalidate` (`cycle.py:1403`) uses the snapshot `_approve` already passed, and static rows precede `roles_unreadable` (plan:38) |
| INV-002 | sufficiency_challenge | The R1-01 fix "defer, e.g. `_Transient`" is safe wherever raised | UNADDRESSED | MEDIUM | `_launch` turns `_Transient` from `_revalidate` into `_fail("revalidation_transient")` (`cycle.py:1403-1405`), counting toward abandonment (`:1298-1304`); a deferred replay ends the pass (`:1529-1531`) over a sorted list (`:1487`), so a permanent `cannot_list` blocks later unknown entries (D-2). Key the defer on verdict reason `roles_unreadable`, only inside `_replay` |
| INV-003 | sufficiency_challenge (F-02) | Adding `--include` makes `wait_s` 120 reachable | UNADDRESSED | MEDIUM | `_rest_read` calls `_call` without `include_headers` (`github.py:743-745`); `_body` returns raw stdout unless set (`:446-451`), so every ok page with headers classifies `non_json` (`:493-494`); argv scan requires `argv[-2] == "--jq"` (`test_security_invariants.py:312`). F-02's fix needs an `include_headers` path through `_rest_read` and the argv order fixed |
| INV-004 | sufficiency_challenge (F-01) | The F-01 kind table can live in the `on_fail` mapper | UNADDRESSED | MEDIUM | `on_fail` sees only non-ok replies (plan:88); `_NO_CALL`, `incomplete`, `_Malformed`->`non_json` return before it (`github.py:725`, `:746-747`, `:756`, `:761-765`); `scope_missing` (`:499-500`) also unmapped. The table must wrap the finished `Read` in `repo_role_holders` and name `_NO_CALL`'s word (plan:105 `gh_timeout`) |
| INV-005 | interaction_effects / guard_conditions | The role read before discovery cannot change "every other step runs as today" (FR-018) | UNADDRESSED | MEDIUM | Verbs get a 60 s total (plan:140), the watcher none; `_tf_shared` allows 20 s per call (`cycle.py:37`, `:637-642`), so 10 calls can take up to 200 s before `_discover`, past `LAUNCH_CUTOFF_S` 120 (`cycle.py:43`, `:454-456`) |
| INV-006 | sufficiency_challenge (R2-08) | Showing "the latest such line" from the audit tail is enough | UNADDRESSED | MEDIUM | Readable cycles write no warning (plan:190, :197), so a stale warning persists; compare against the newest cycle line (`cycle.py:1953-1956`, `:1966`). NFR-005 holds: typed scalars only (`cycle.py:1884-1885`) |
| INV-007 | count_divergence | plan:112 "stops after 10" matches merged:423/428 "at most 10" | UNADDRESSED | LOW | Fail-fast after five `incomplete` pages (plan:111; `github.py:765`) is forbidden by the wording; say "at most 10". plan:177 "exactly 2 more calls" unaffected |
| INV-008 | guard_conditions | Unreadable roster on first-approval or re-arm writes nothing | ADDRESSED | LOW | `_approve` raises `_Skip` with no entry (`cycle.py:996-997`, `:885-887`); `_rearm` checks before `record.rearm` (`:1086-1092` vs `:1105`) |
| INV-009 | state_variables | Snapshot survives between cycles or is used by dry-run retry | ADDRESSED | LOW | New `_Cycle` per run (`cycle.py:596-623`); dry-run replay returns before `_revalidate` (`:1558-1562`) |
| INV-010 | collection_boundaries | jq projection keeps one row per API row | UNADDRESSED | LOW | A `select` makes a full page look short (`github.py:763-764`); fails closed. Same as R3-07 |
| INV-011 | interaction_effects (F-01/F-03) | F-03 fix is "add four keys" | ADDRESSED (wording) | LOW | Five entries across two kinds: decision gets `approver_source`, `approver_detail`, `role_read_kind`; warning gets `role_read_kind`, `wait_s` (`test_no_text.py:76-82`) |

## Summary
- Total findings: 11 (ADDRESSED 3, UNADDRESSED 8)
- HIGH: 1 (INV-001); MEDIUM: 5 (INV-002..INV-006); LOW: 5
- New BLOCKING defects: none.
- Grade change proposed: R1-01 BLOCKING -> Medium (INV-001).
- Fix-sufficiency additions carried into the merged verdict: INV-002 (R1-01 fix), INV-003 (F-02 fix), INV-004 (F-01 fix), INV-006 (R2-08 fix). INV-005 is recorded as a new Medium finding (watcher role read has no total time budget).

## INV-001 follow-up (HIGH item, convergence gate)

INV-001 is HIGH and UNADDRESSED, so it blocks convergence until answered. The orchestrator verified its code facts, then put it to Advocate 1, R1-01's author and strongest proponent.

Advocate 1 REVISED R1-01 from BLOCKING to Medium and could not name a shipped-code path. Its evidence, re-read in that turn:
- Every `_close_unspent` call is inside `_replay` (`cycle.py:1568`, `:1575`, `:1578`, `:1590`, `:1603`).
- `_replay`'s only caller is `_recover_unknown` (`:1526`), which returns at once while the gate is False (`:1480-1481`).
- The first-launch `_revalidate` (`:1403`) uses the snapshot that `_approve` already accepted.

The defect stays Medium, not Note. It is real and latent: Task 9 (plan:173) wires the snapshot into both replay re-checks with no deferral, so a reviewed gate flip would expose it, and the only recovery is `reset N --forfeit-guarantee` (`cli.py:349-355`).

Advocates 2 and 3 were not polled again. Both had graded R1-01 BLOCKING on the Safety (data loss) basis, and that basis needs the path to run in shipped code; it does not, per verified `launch.py:107` and `test_auto_retry_gate.py:57-59`. Adjudication: R1-01 is **Medium**, status **PARTLY**. The mechanism is confirmed; the consequence cannot be reached while the gate is closed.

INV-001 status after follow-up: ADDRESSED. No HIGH item remains UNADDRESSED, so `unaddressed_invariants` is empty.

INV-005 orchestrator check: `GH_TIMEOUT_S = 20.0`, `DEADLINE_TOTAL_S = 240.0`, `LAUNCH_CUTOFF_S = 120.0` (`cycle.py:37-43`); `_tf_shared` gives each call up to 20 s inside the deadline (`:637-642`); `launch_allowed` is false after 120 s (`:454-456`). The finding holds. DD-7 (spec:71) only bounds each call by the cycle deadline, so this is a robustness gap that nothing named rests on: **Medium**.
