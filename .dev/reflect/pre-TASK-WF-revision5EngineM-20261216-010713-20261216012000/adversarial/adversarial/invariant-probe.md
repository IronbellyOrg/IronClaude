# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

One independent fault-finder agent (general-purpose, not an advocate) probed the Round 2 consensus over the six categories. Its full entries, with every file:line citation, are verbatim in `invariant-probe-raw.md` beside this file; the table below is the assembled form. The orchestrator re-read the two HIGH entries (`src/superclaude/core/WORKER-CONTRACT.md:165`, `tests/skills/test_worker_contract.py:389-398` and `:2258-2268`) and they hold.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | The working-tree draft masks Task 5 and Task 6's missing `Depends on:` entries | ADDRESSED | LOW | plan:20, :83, :96; test_sentinel_pins.py:56; harness.py:66; A-001 QUALIFY in both Round 2 statements |
| INV-002 | state_variables | The `last_scan_at` the cron tick writes is the one `net-status` reads | UNADDRESSED | MEDIUM | worker.py:156 (`params={}`); module.py:107; sweep/ledger.py:414-420, :514-519; relay.py:438 (`last_scan_recorded` unchecked); sweep-engine-runbook.md:21 |
| INV-003 | state_variables | The G08 `cli: asks` step runs against an empty state | ADDRESSED | LOW | G08:45; ledger.py:414-420; round2-advocate-2.md New evidence 4 |
| INV-004 | guard_conditions | Removing the old job with `retire-net` leaves relaying intact | UNADDRESSED | MEDIUM | sweep-engine-runbook.md:22, :24 (frozen engine build); HEAD asks SPEC trigger `orca-automation`; plan:128, :155 state no order |
| INV-005 | guard_conditions | After Task 9 the longer needle is gone and line 38 stays | ADDRESSED | LOW | interface doc :38, :163; test_coordinator_standing_interface_doc.py:124-126; plan:145 |
| INV-006 | guard_conditions | Apart from an unreadable list, net-status meets "exits 0 only when no enabled old job is listed" | UNADDRESSED | MEDIUM | net.py:42-43, :105, :110 (`find_net` takes the first row only); commands.py:159-162; plan:33, :90; test_asks.py:656-665 (no two-job row) |
| INV-007 | count_divergence | The `cli: engine` step of G08 still holds | UNADDRESSED | MEDIUM | G08:90 "one line per module (`sweep`, `asks`)"; registry.py:13-17 (three modules); engine/cli.py:125-137 |
| INV-008 | count_divergence | 45 s leaves room to relay, so a time skip is retried next tick | UNADDRESSED | MEDIUM | coord_watch/target.py:31, :39-42, :68-76; module.py:108, :117, :121-128; orca.py:12; relay.py:437-438; sweep-engine-runbook.md:24 |
| INV-009 | count_divergence | The 235 s budget is stated the same everywhere | UNADDRESSED | LOW | test_registry_modules.py:62-66; sweep-engine.md:51 (covered by Task 10); coord_watch/module.py:150 "190 s" (no task) |
| INV-010 | count_divergence | 3 leaves; net-status prints 5 keys | ADDRESSED | LOW | test_asks.py:637-638; net.py:97-107 (optional `problem`) |
| INV-011 | collection_boundaries | Unreadable list and no-scan cases are settled | ADDRESSED | LOW | commands.py:159-162; net.py:104-107; test_asks.py:663 |
| INV-012 | collection_boundaries | With zero asks the two status reads agree | UNADDRESSED | LOW | module.py:121-124; engine/state.py:253-278; engine/cli.py:72-83; relay.py:437-438; matches plan:60 (design consequence) |
| INV-013 | collection_boundaries | `scan_failed` reports a failed sweep hand-off | UNADDRESSED | LOW | worker.py:226-227 (module not run when a need failed); plan:60, :74, :77 |
| INV-014 | interaction_effects | Task 8's catch-alls cover every old-meaning contract sentence and pin, so only `_RESTART_RULES` is unflagged | UNADDRESSED | HIGH | WORKER-CONTRACT.md:165 ("reports the job missing, disabled or the last scan older than 10 minutes ... runs `install-net`"); test_worker_contract.py:389-398 (pin at :397), :2258-2268 (key must stay); commands.py:159-162; plan:126-133 |
| INV-015 | interaction_effects | After the fixes the documents all say the same about net-status | UNADDRESSED | MEDIUM | plan:155 (five keys, no `problem`), plan:167 (omits no-scan exit 1), plan:170; commands.py:159-162; test_asks.py:663 |
| INV-016 | interaction_effects | Stale "installed" wording sits only in files the cards named | UNADDRESSED | LOW | sweep/report.py:106-109 NO_SCAN_LINE "it is not installed"; orchestrator-mode.md:15 (covered by Task 11) |
| INV-017 | interaction_effects | The `_RESTART_RULES` KeyError fails only its own file | UNADDRESSED | LOW | tests/engine/test_runbook.py:28 imports from test_worker_contract.py; :7165-7168 |
| INV-018 | interaction_effects | Task 8 and Task 11 edits cannot fail an unrelated guard test | UNADDRESSED | LOW | test_implement_unattended.py:805-814, :830-834, :866-877 (skipped in this checkout; falsifier ruled out) |
| INV-019 | sufficiency_challenge | The R1-F1 fix alone makes Task 9's check passable | ADDRESSED | LOW | interface doc :38, :163 only; test_coordinator_standing_interface_doc.py:113-128 |
| INV-020 | sufficiency_challenge | The merged G08 fix makes a G08 release run pass | UNADDRESSED | MEDIUM | holds for G08:34-53; false for the document because of G08:90 (INV-007); G08:51 should name `retire-net` as never run here |
| INV-021 | sufficiency_challenge | The R1-F2 fix is only the `Files:` line | UNADDRESSED | LOW | plan:48 (`-k "send or relay"`), plan:49; source.md:47; store.py:83, :153 |
| INV-022 | sufficiency_challenge | The R1-F4 fix is to edit the `_RESTART_RULES` tuple | UNADDRESSED | HIGH | test_worker_contract.py:7153-7162; :397 and :2258-2268 (INV-014); :375, :377, :378; :1428-1439, :1882-1889 (ident rule) |
| INV-023 | sufficiency_challenge | Stubbing `worker.run_tick` is enough for Task 3's tick check | UNADDRESSED | LOW | plan:64 "(it also runs `sweep`, its need)"; engine/cli.py:57; worker.py:343, :368-380 |
| INV-024 | sufficiency_challenge | The test runs named in Tasks 10 and 11 read the edited guides | UNADDRESSED | LOW | no test under tests/ reads sweep-engine.md, orchestration-cli-internals.md, cli-groups.md or orchestrator-mode.md; plan:158-159, :170-171 |

## Summary

- **Total findings**: 24
- **ADDRESSED**: 6 (INV-001, INV-003, INV-005, INV-010, INV-011, INV-019)
- **UNADDRESSED**: 18
  - HIGH: 2 (INV-014, INV-022)
  - MEDIUM: 7 (INV-002, INV-004, INV-006, INV-007, INV-008, INV-015, INV-020)
  - LOW: 9 (INV-009, INV-012, INV-013, INV-016, INV-017, INV-018, INV-021, INV-023, INV-024; INV-018 is a falsifier the probe itself ruled out)
- Count note: the fault-finder's closing message said 7 ADDRESSED; its file marks 6, and this table follows the file.

Gate result after Round 2.5: CONVERGENCE BLOCKED: 2 HIGH-severity UNADDRESSED invariant(s) detected. Blocking items: INV-014, INV-022. Action taken: a targeted post-probe debate round (both advocates, in parallel) on the HIGH items and the MEDIUM items that could change a merged verdict; its outcome is recorded in `debate-transcript.md` and below.

## Post-probe resolution

- INV-014 and INV-022 (HIGH): both advocates confirmed them and graded the defect Blocking. The merged card carries it as R1-F4(b) (card 1 had named contract line 165 in F4). With an agreed Blocking finding in the merged card, no HIGH item remains UNADDRESSED; the gate clears.
- MEDIUM items carried into the merged card as findings: INV-006 (Medium), INV-015 (Medium), INV-004 (Medium). INV-007 (Note, pre-existing) and INV-002 (Note) are carried as Notes. INV-020 is reflected in the merged G08 finding's scope (per step, not per document) and in INV-007. INV-008 is the subject of the one remaining split (R1-F10: Note against Medium).
- LOW items folded into existing findings: INV-016 and INV-024 into R1-F7, INV-021 into R1-F2, INV-023 into R1-F8, INV-017 into R1-F4(a). INV-009, INV-012, INV-013 and INV-018 are recorded here only (no merged verdict changes).
