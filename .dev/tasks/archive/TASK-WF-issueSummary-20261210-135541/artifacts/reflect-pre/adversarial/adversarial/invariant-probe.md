# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: independent sonnet sub-agent. Status and Severity are the fault-finder's; the "Orchestrator resolution" column records what the orchestrator verified by re-reading the cited lines and how each item is handled in the merge.

| ID | Category | Assumption | Status | Severity | Evidence | Orchestrator resolution |
|----|----------|------------|--------|----------|----------|------------------------|
| INV-001 | state_variables / sufficiency_challenge | The B1 fix only has to protect "an existing real ledger", and moving HOME is as good as setting the ledger variable | UNADDRESSED | HIGH | `ledger.py:449-451` (lock folder made and lock file opened before the read), `ledger.py:544-547`, `ledger.py:404,407` (`SUPERCLAUDE_RUN_LEDGER`, then `XDG_STATE_HOME` before HOME), `tests/sweep/conftest.py:45-49` | Verified. Incorporated into merged B1: set `SUPERCLAUDE_RUN_LEDGER` under `tmp_path` in an autouse fixture of the new file; HOME alone is not enough; nothing is created outside `tmp_path`. ADDRESSED in merge. (The fault-finder's statement about a live ledger on this machine was not re-checked and is not cited.) |
| INV-002 | state_variables | Task 1 can patch the "origin lookup" with fakes only | UNADDRESSED | MEDIUM | plan:30 (patches an unnamed origin lookup), plan:33 (red failure reason), plan:43 (Task 2 creates the resolver later) | Verified. Merged as M6. |
| INV-003 | guard_conditions | Plan:66 "never exit 1 for a discovery problem" holds under `--check` | UNADDRESSED | MEDIUM | `commands.py:53-55` (discovery will sit before `check`), `relay.py:207-216` (fail-open only inside `check`), `relay.py:3-6`, `ledger.py:215-217` (`FileNotFoundError` when no binary), plan:46 | Verified. Merged as M5. |
| INV-004 | interaction_effects / sufficiency_challenge | Leaving `run_opt` None when a Run is bound keeps the bound-Run precedence | UNADDRESSED | HIGH | `sweep/commands.py:548-566` (the sweep binds again and, on `BindingError`, takes Runs from the Run ledger), `relay.py:128-132,235` (`single_run` accepts any one id), plan:64 | Verified. Pre-existing path that the plan keeps on purpose (plan:22, 64), so graded Medium, not Blocking; merged as M4 with a send-side guard. ADDRESSED in merge. |
| INV-005 | sufficiency_challenge | "Unreadable binding" can be told apart from "no binding" | UNADDRESSED | MEDIUM | `probes.py:466-468,472-482`; plan:19 forbids editing `probes.py` | Verified. Folded into merged B2's fix (the plan must name how the two cases are told apart). |
| INV-006 | collection_boundaries | Row validation and several matches are fully specified | UNADDRESSED | MEDIUM | plan:46, plan:47, `WORKER-CONTRACT.md:105` | Partly verified. The rollover case (old and new COORD Run both match, so "ambiguous") is the fail-safe outcome plan:15 and plan:47 require: dropped. The plan:46 wording ("every row ... fully matches" against "a matching row with a bad id is an error") is real: merged as N4. |
| INV-007 | count_divergence | Discovery fits the precheck time limit | UNADDRESSED | MEDIUM | `probes.py:176-177` (10 s per call), `ledger.py:176,222` (30 s), `relay.py:28-30` (110 s), `net.py:20` (120 s) | Verified: worst case 10 + 30 + 110 = 150 s against 120 s. Merged as M7. |
| INV-008 | count_divergence | Plan counts match the source | ADDRESSED | LOW | plan:19, plan:109 | No action. |

## Summary

- **Total findings**: 8
- **ADDRESSED** (by the debate): 1
- **UNADDRESSED** (by the debate): 7
  - HIGH: 2 (INV-001, INV-004) — both verified and resolved by incorporation into the merged card
  - MEDIUM: 5 (INV-002, INV-003, INV-005, INV-006, INV-007) — warnings; all but the rollover half of INV-006 merged
  - LOW: 0
- HIGH items remaining unaddressed after the merge: 0
