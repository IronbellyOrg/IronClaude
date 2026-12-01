# Remediation source: issue 755, add a Run rule to the coordinator contract

## Summary

The coordinator contract has no rule on when to create, reuse or switch an Orca Run (only "one Run inbox" at lines 106 and 219). Add the rule and pin it with a test. Full diagnosis: /home/coder/workspaces/worktrees/IronClaude/issue-755/.dev/troubleshoot/bug-coordinator-created-several-orca-runs-20261201051852/REPORT.md

## Files to change

- /home/coder/workspaces/worktrees/IronClaude/issue-755/src/superclaude/core/WORKER-CONTRACT.md (new `### Run rule` subsection in section 4, before "What the coordinator owes each worker")
- /home/coder/workspaces/worktrees/IronClaude/issue-755/tests/skills/test_worker_contract.py (new `"run-rule"` entry in `RULE_PHRASES`, line 25)
- Written comparison file (one Run per project versus many, plus the owner question on the three Runs): /home/coder/workspaces/worktrees/IronClaude/issue-755/.dev/issues/755/run-policy-comparison.md
- Do not hand-edit `.claude/` copies; run `make sync-dev` then `make verify-sync` after editing `src/`.

## The rule text (content, in the contract's own style)

1. One Run per project is the default.
2. Before any `task-create` or `worker-start`, run `orca orchestration run-current`; reuse the bound Run.
3. `run-create` only when the person's instruction in the coordinator's live conversation names that step; record the reason and the new Run id in run notes.
4. `run-use` only on the person's instruction, after the old Run's inbox is read and acked to empty; then `/sc:sweep` covers both Runs.
5. A worker or launched agent never runs `run-create` or `run-use` (extends WC-13).

## Acceptance

- `uv run pytest tests/skills/test_worker_contract.py -q` passes, including the new rule key in `test_contract_states_rule` and `test_rule_check_fails_when_rule_removed`.
- The contract names `run-current`, `run-create` and `run-use` in the new subsection.
- `make verify-sync` passes.
- No other contract rule text changes.

## References

- /home/coder/workspaces/worktrees/IronClaude/issue-755/.dev/issues/755/issue-summary.md
- /home/coder/workspaces/worktrees/IronClaude/issue-755/.dev/issues/755/analysis/analyze-sweep.md
- Impact warning: not run (the fix changes documentation text and one test table; no code symbol changes).

## Pipeline Hardening

Not applicable: no runtime, generated-artifact or shared-contract boundary in code changes (verdict not_applicable, waiver_status none).

## Out of scope

- Reading every Run's messages (blocked by Orca `consumer_fenced`).
- The `run-use` disposable test and the owner's decision on the three existing Runs: need the owner's grant; the plan only records them as pending.
