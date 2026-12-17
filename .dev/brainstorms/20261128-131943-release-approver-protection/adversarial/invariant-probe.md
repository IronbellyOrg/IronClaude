# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Source: `invariant-probe-raw.md` (agent `adv-r25-fault-finder`, sonnet; read-only, no code run). The orchestrator verified INV-001 against the source (`issue_watch/cycle.py:950`, `:1083`; `issue_pipeline/cli.py:266-276`) and kept every finding as reported.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | count_divergence | "Only the numeric id in the approvers file counts" gives the same approver set on the watcher and the pipeline | UNADDRESSED | HIGH | Watcher passes `excluded_ids=cfg.approval_excluded_ids` (`cycle.py:950`, `:1083`); pipeline loads the raw file (`cli.py:266-276`), `evaluate` has no excluded-ids input (`stage_predicates.py:247-258`) |
| INV-002 | interaction_effects | A row in the store means an approver approved under the new rule | UNADDRESSED | MEDIUM | `record_create` checks only patterns and an adoption row (`approval_record.py:313-371`); rows written under the old rule still pass |
| INV-003 | collection_boundaries | Every refusal from the row check is a closed `refused:<word>` | UNADDRESSED | MEDIUM | `record_show` raises `bad-hash`, `bad-issue`, `bad-stage`, `row-invalid`, `no-row`; the verb catches only `ReleaseError` (`cli.py:209-215`); `--plan-hash` has no click check |
| INV-004 | collection_boundaries | The approvals directory handed to `release()` is trusted | UNADDRESSED | MEDIUM | Symlink and not-a-directory test lives in `_locked` (`approval_record.py:101-105`), which `record_show` never calls |
| INV-005 | state_variables | The supplied (issue, plan hash) is the current pair for the session | UNADDRESSED (documented limit only) | MEDIUM | `release()` never recomputes the hash or binds session to issue (`release.py:38-66`); accepted in `debate-r2-v3.md` |
| INV-006 | guard_conditions | Check runs before `already-released`; revoke/reopen behave as stated | ADDRESSED | LOW | `release.py:63-64`; `approval_record.py:408-410`, `:362-368` |
| INV-007 | collection_boundaries | An empty or zero-id approvers set approves no one | ADDRESSED | LOW | `validate_approvers` refuses an empty file (`cycle.py:384-385`); existing tests that approve through the assignee need fixtures (`test_stage_predicates.py:108-109`, `:203-204`, `:298`, `:353-354`, `:461-473`, `:517-518`) |
| INV-008 | interaction_effects | Dropping the assignee clause breaks no other reader | ADDRESSED | LOW | `_is_allowed_actor` called only at `stage_predicates.py:180`, `:208`; `evaluate` only at `cli.py:344` and tests |
| INV-009 | interaction_effects | The `release()` signature change reaches all callers | ADDRESSED | LOW | Callers: `tests/issue_pipeline/test_release.py`, `tests/hooks/test_launch_level_guard_worker.py:254`, the CLI verb; no skill or runbook runs it |
| INV-010 | sufficiency_challenge | Claim 4: the change alone makes both problems unexploitable by a worker that is not running arbitrary code as the coordinator's OS user and not sharing the approver's GitHub account | UNADDRESSED | HIGH | The guard only reads existence of `sessions/<id>.ok`; a same-user worker creates it directly (`launch-level-guard.sh:451-454`, `release.py:34-35`); the deployed single-account setup is the excluded case (`first_run.py:242-245`); problem 2 is closed by removing the assignee clause (`stage_predicates.py:136-138`) |

## Summary

- **Total findings**: 10
- **ADDRESSED**: 4
- **UNADDRESSED**: 6
  - HIGH: 2 (INV-001, INV-010)
  - MEDIUM: 4 (INV-002, INV-003, INV-004, INV-005)
  - LOW: 0

## Gate result

CONVERGENCE BLOCKED: 2 HIGH-severity UNADDRESSED invariants (INV-001, INV-010).
Resolution used (orchestrator, not a further debate round; standard depth has no Round 3): both are folded into `refactor-plan.md` as requirements (R-9 for INV-001, R-12 for INV-010 wording), and the four MEDIUM items as R-6, R-7, R-10, R-11. No advocate re-argued them. The merged output is therefore marked `adversarial_status: partial`.
