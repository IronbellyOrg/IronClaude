# Emerging consensus after Round 2 (input to the Round 2.5 invariant probe)

Grades held by the three advocates after Round 2 (V1 / V2 / V3), by the severity rule (Blocking = changes a named decision, required behaviour, acceptance check or number, or a required step is absent, or loses data or acts outside scope; Medium = real defect nothing named rests on; Note = form only).

| Point | V1 | V2 | V3 | Consensus |
|---|---|---|---|---|
| S-001 to S-004 (card form) | Note | Note | Note | Note (unanimous) |
| C-001 / X-002 Task 6 slack evidence is the worker-report time, not the admit time | Blocking | Blocking | Blocking | Blocking, unanimous |
| X-003 Task 6 skips the window check when only the start time is missing | Blocking | Blocking | Blocking | Blocking, unanimous |
| C-002 Task 7 `_contract_for` fallbacks attach kept copies to the wrong row | Blocking | Blocking | Blocking | Blocking, unanimous |
| C-003 Task 5 parse check enforces nothing (bad YAML becomes an empty record) | Blocking | Blocking | Blocking | Blocking, unanimous |
| C-006 / X-001 Task 9 breaks the pinned phrase in tests/skills/test_worker_contract.py:494 | Blocking | Blocking | Blocking | Blocking, unanimous |
| C-007 / X-004 Task 5 leaves the "worktree removed: contract gone" row beside an accepted copy | Blocking | Blocking | Blocking | Blocking, unanimous |
| C-009 guard-refused branch of `_rule_finished` ignores a kept failed/blocked copy | Medium | Blocking | Blocking | Blocking by 2 of 3 (V1 dissents: Medium) |
| C-008 "sweep writes no file" vs the sweep's own report | Medium | Blocking | Medium | Medium by 2 of 3; all agree the plan must state its reading |
| C-005 Task 8 lacks `Depends on: Task 6` | Medium | Medium | Medium | Medium, unanimous |
| C-004 unquoted `kept_at` loads as a datetime | Medium | Medium | Medium | Medium, unanimous |
| C-010 discarded child vs unconditional `--check` | Medium | Note | Medium | Medium by 2 of 3 |
| C-011 vacuous "bound to" phrase | Medium | Medium | Medium | Medium, unanimous |
| C-014 kept copy mtime sets blocked wait age | Medium | Medium | Medium | Medium, unanimous |
| C-012 Task 10 dependency field | Note | Note | Note | Note, unanimous |
| C-013, C-015 | Note | Note | Note | Note, unanimous |
| A-001 numeric order is safe | QUALIFY | REJECT | QUALIFY | QUALIFY by 2 of 3 |
| A-002 sweep's own report is compatible with "writes no file" | QUALIFY | REJECT | QUALIFY | QUALIFY by 2 of 3 |
| A-003 plan lines unchanged since the briefs | ACCEPT | QUALIFY | ACCEPT | ACCEPT by 2 of 3 |

Claim under test by the probe: "Correcting the seven Blocking points listed above (and stating the C-008 reading) is enough to make the plan safe to execute."
