# Reflect pre-check (advisory, Tier 1 inline, partial)

Mode: pre. Spec: ./source.md. Tasklist: ./TASK-WF-remediationSourc-20261201-052014.md.

Scope of this run: a single-agent coverage check by the orchestrator. The Tier 2 reviewer ensemble, blind calibration and evidence-validator of the full protocol were NOT run (low-effort session), so this is not a calibrated or independently validated review. Status: partial.

## Coverage of source requirements

| Source item | Covered by |
|---|---|
| Rule text points 1 to 5 (one Run per project, run-current first, run-create only on the person's instruction, run-use after the inbox is acked, workers never create or switch) | Task 1 body |
| Contract edit in section 4 before "What the coordinator owes each worker" | Task 1 |
| `run-rule` entry in `RULE_PHRASES` | Task 2 |
| `pytest` passes, new key covered | Task 2 acceptance |
| `make verify-sync` passes | Task 2 acceptance (added after this check found it missing) |
| Contract names run-current, run-create, run-use | Task 1 acceptance |
| No other contract rule text changes | Constraints, Task 1 acceptance |
| Comparison file | Task 3 |
| Owner question on the three Runs and the pending `run-use` test | Task 4 |

coverage_pct: 1.0 (9 of 9 items, after the one added acceptance bullet).

## Findings

- Medium: none graded blocking. One gap (missing `make verify-sync` check) was fixed in the plan before this report was written.
- Note: `make sync-dev` is not named as a task step; `WORKER-CONTRACT.md` has no tracked mirror (see ../codegraph-grounding.md), so `make verify-sync` is expected to pass without it.
- Unverified: whether `RULE_PHRASES` phrases must sit on one line for `_check_rule` (it matches by substring over the whole text, so line breaks inside a phrase would fail). Task 2 says to copy phrases word for word; the implementer should keep each phrase on one line in the contract.
