# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Source: reply of the fault-finder agent (sonnet class, read-only). Its reply was truncated in the teammate message inside INV-005; the table keeps what arrived. The agent could not run Grep/Glob (permission error) and used read-only `grep`/`sed` through Bash plus Read; it ran no tests.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | "once" and "noting it in the run note" refer to a defined run-note field | UNADDRESSED | LOW | `src/superclaude/core/WORKER-CONTRACT.md:452` (design note line 196): the Run note lists the last Status written, its time and the Status step 2 cleaned for; no "reported" mark. Other duties name marks explicitly (notice-sent and merge-asked at lines 447 to 448, cleanup-pending at 451). "Once" is undefined if an issue is reassigned, cleared, then reassigned again. Run-note pins at `test_worker_contract.py:4957-4962` are substring checks. |
| INV-002 | interaction_effects | A closed issue with a live worker is an exceptional state worth one report | UNADDRESSED | MEDIUM | `claim_status.py:195` sets state closed for any closed issue and `ok` is false when closed (line 86). A closed issue with a live worker is the normal post-merge state (cleanup-pending at contract line 451; a closing keyword does the same). The sentence reports "closed" unconditionally, adds a notice beside the Merge check question (line 448) and suppresses steps 3 and 4 for that issue. Merge check, Notice and Cleanup are not Wake order steps 3 or 4, so nothing breaks; it is noise, and the plan does not say whether post-merge or closeout is exempt. |
| INV-003 | guard_conditions | The reported claim-status output is distinguishable from a failed read at step (1) | UNADDRESSED | LOW | `cli.py:877-925`: exit 1 (`_EXIT_REFUSED = 1`, line 37) both for a refused read (`refused:<reason>`) and for `not result.ok` (closed words, then exit 1). A coordinator keying on exit 1 would treat closed, reassigned and edited as a failed read. The sentence's "that read shows" avoids this because it needs the printed `state`, `assignee`, `edited_since_approval` words; the plan does not say the words print on exit 1. |
| INV-004 | guard_conditions | Claim-status terms map cleanly onto the sentence's three conditions | PARTLY ADDRESSED | LOW | `predicates.py:285-297`: `assignee: other` also covers an unassigned or multi-assignee issue; `edited_since_approval` is `n/a` when there is no approval (`claim_status.py:168`). The sentence is slightly narrower than the signal; harmless because the stop is conservative and step 3 already gates on assignment. |
| INV-005 | sufficiency_challenge | No other reader of the Wake order, the contract's length or a copy can break; Task 1 plus Task 2 make the listed pytest commands pass | ADDRESSED | LOW (delivery caveat only) | Only `tests/skills/test_worker_contract.py` references "wake order" or `_WO_*` (grep over `tests/`); only the contract and the design note carry the Wake order text (grep over `src/` and `docs/`); no test reads `_src`, `site-packages` or `importlib.resources` in the two test files named in the plan. (rest of the entry lost to truncation) |

No category 3 (count_divergence) or 4 (collection_boundaries) finding reached the orchestrator; the agent's verdict was "the plan holds, no HIGH findings".

## Summary

- **Total findings**: 5
- **ADDRESSED**: 1 (plus 1 partly)
- **UNADDRESSED**: 3
  - HIGH: 0
  - MEDIUM: 1 (INV-002)
  - LOW: 2 (INV-001, INV-003)

Gate: no HIGH + UNADDRESSED item, so the invariant probe does not block convergence. INV-002 is MEDIUM: logged as a warning.
