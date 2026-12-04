# Invariant Probe (Round 2.5)

Run by the orchestrator in session (fallback; see debate-transcript.md). Each row probes a state, guard or boundary assumption the three cards share or leave unstated, against the plan text and the code.

| ID | Category | Assumption probed | Evidence | Status | Severity |
|---|---|---|---|---|---|
| INV-P-01 | boundary (persistence) | "Role data never reaches disk" (plan:23) is compatible with every task. | Task 12 puts role-holder ids in first-run.txt (plan:246; first_run.py:225, :240); Task 10 writes decision lines with `approver_source: role` to the audit log (plan:200). NFR-006 forbids only new files, caches or state keys (merged-requirements.md:457). | ADDRESSED by finding B1 | HIGH (resolved in merged verdict) |
| INV-P-02 | transition (task order) | Each task's acceptance checks can pass when that task completes. | Task 11 grep (plan:234) needs Task 12's edit of first_run.py:242-245 (plan:242). | ADDRESSED by finding QA-01 | HIGH (resolved in merged verdict) |
| INV-P-03 | guard (time floor) | Every gh call gets a timeout of at least 5 s. | `Deadline.timeout_for` floor at cycle.py:450; `bounded_timeout_for` has none (plan:107); `gh_world` asserts 5-20 s (conftest.py:1137-1143). | ADDRESSED by finding M1 | MEDIUM |
| INV-P-04 | state (first launch vs retry) | `_Transient` for `roles_unreadable` in `_revalidate` is only reached on the retry path. | First-launch `_launch` maps `_Transient` to `record.fail` (cycle.py:1402-1405, :1298-1304); a newer role-only approval event reaches `_revalidate` (cycle.py:1260-1268). | ADDRESSED by finding M2 | MEDIUM |
| INV-P-05 | guard (launch set) | Verbs and watcher must use the same launch set. | FR-005 defines different sets on purpose and accepts the difference (merged-requirements.md:182). | NOT A DEFECT (N-01 rejected) | none |
| INV-P-06 | state (status warning) | Pre-snapshot stop cycles keep the roster warning visible. | They write a cycle line (cycle.py:740-760, :807-809) and so clear it under the rule of source:449. | ADDRESSED by finding M3 (Note) | LOW |
| INV-P-07 | boundary (fail closed) | A wrong `--include`/`--jq` layout (U-10) cannot grant approval. | `non_json` (github.py:486-492) maps to `unreadable`, which denies role-only actors (plan:39, :106). | ADDRESSED | none |

unaddressed_invariants: [] (no HIGH item is left unaddressed; both HIGH items are blocking findings in the merged verdict).
