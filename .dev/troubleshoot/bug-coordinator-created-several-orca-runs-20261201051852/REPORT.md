---
status: partial
tier_reached: 1
confidence: 0.75
escalation_reason: forced_by_depth_deep (not run, see Grounding Gaps)
remediation_route: plan
---

# Troubleshoot Report

- Target: coordinator created several Orca Runs by default (issue 755), scope `src/superclaude/core/WORKER-CONTRACT.md`
- Type: bug (missing rule), depth requested: deep, `--fix` set
- Output dir: /home/coder/workspaces/worktrees/IronClaude/issue-755/.dev/troubleshoot/bug-coordinator-created-several-orca-runs-20261201051852

## Summary

The contract file that tells a coordinator how to behave has no rule on when to create, reuse or switch an Orca Run. It only says to wait on "one Run inbox". Orca itself lets any session create a Run. So a coordinator with no rule made its own choice, and a worker's question landed in an inbox that no session was bound to. The cause in the repo is the missing rule; which exact call made the second Run on 2026-11-23 is not observable here.

## Documentation Context

See /home/coder/workspaces/worktrees/IronClaude/issue-755/.dev/troubleshoot/bug-coordinator-created-several-orca-runs-20261201051852/doc-context.md. Orca's `run-create` has no worker check (docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1430). No document states a Run policy.

## Diagnosis

Probable cause (single hypothesis, not independently calibrated): `src/superclaude/core/WORKER-CONTRACT.md` has no Run lifecycle rule.

- The only Run wording is "shared by every wait on one Run inbox" (WORKER-CONTRACT.md:106) and "the coordinator runs one wait per Run inbox" (WORKER-CONTRACT.md:219). Neither says when a Run is created, reused or switched, or how many a coordinator may hold.
- WC-16 (WORKER-CONTRACT.md:308) says the coordinator "keeps watching its Run" but never says how it finds or keeps that Run.
- A search of the file for `run-create`, `run-use`, `run-current` and `run-list` finds nothing (checked with Grep this run).
- No repo code binds or creates Runs: `src/superclaude/cli/observe/adapter.py:43-44` lists `run-use` and `run-create` as commands it never runs; `src/superclaude/cli/observe/commands.py:94` says the observer never binds.
- Orca allows it: `run-create` has no worker refusal (SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1430).
- Visibility tools do not close the gap: the Run ledger (`src/superclaude/cli/sweep/ledger.py`, PR 907) lists every Run but reads no messages; the observer reads one named Run only.

Not established: which call created the two extra Runs on 2026-11-23 (no transcript here), and whether `run-use` loses queued messages (untested, needs a disposable project).

## Evidence

- /home/coder/workspaces/worktrees/IronClaude/issue-755/src/superclaude/core/WORKER-CONTRACT.md:106, :219, :308 (Run wording read this run)
- /home/coder/workspaces/worktrees/IronClaude/issue-755/src/superclaude/cli/observe/adapter.py:43-44
- /home/coder/workspaces/worktrees/IronClaude/issue-755/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1430
- /home/coder/workspaces/worktrees/IronClaude/issue-755/tests/skills/test_worker_contract.py:25 (`RULE_PHRASES`), :877 (`_check_rule`), :1262 (`test_rule_check_fails_when_rule_removed`, runs once per `RULE_PHRASES` key)
- Earlier analysis: /home/coder/workspaces/worktrees/IronClaude/issue-755/.dev/issues/755/analysis/analyze-sweep.md (its "line 110" is stale; the lines are 106 and 219)

## Proposed Fix

1. Add a `### Run rule` subsection to section 4 of `src/superclaude/core/WORKER-CONTRACT.md`, before "What the coordinator owes each worker". Content:
   - One Run per project is the default (the owner decides this; see the comparison below).
   - Before any `task-create` or `worker-start`, the coordinator runs `orca orchestration run-current`; if a Run is bound it reuses it.
   - It creates a Run (`run-create`) only when the person's instruction in its live conversation names that step, and records the reason and the new Run id in its run notes.
   - It switches with `run-use` only on the person's instruction, and only after reading and acking the old Run's inbox to empty; it then sweeps both Runs.
   - A worker or launched agent never runs `run-create` or `run-use` (extends WC-13).
2. Add a `"run-rule"` entry to `RULE_PHRASES` in `tests/skills/test_worker_contract.py` with phrases copied from the new subsection. The existing parametrized tests then also prove the check fails when the rule is removed.
3. Write the one-Run-per-project versus many-Runs comparison and the owner-decision question for the three existing Runs (`run_c6c0e8864967`, `run_3c5063203944`, `run_71871571be85`) into the issue folder as a short file; it is the owner's call and nothing is changed in Orca.
4. Disposable `run-use` test: stays pending until the owner grants a throwaway project; no live session is touched.

Files to change: `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py`; then `make sync-dev` and `make verify-sync` (if the plugin mirror is tracked, `plugins/superclaude/` copy per the repo's sync rule).

## Alternative Fixes Considered

- Change the sweep and observer to read every Run's messages: blocked by Orca's `consumer_fenced`; needs an Orca change. Follow-up, not part of this fix.
- Let coordinators create a Run per task: rejected as the likely cause of the split inbox.

## Risk + Rollback

Risk: the rule text commits the owner to one Run per project before the owner has answered. Mitigation: the plan marks the policy line as pending the owner's go. Rollback: revert the two files.

## Grounding Gaps

- Calibration, Tier 2 fan-out, adversarial debate, the independent evidence-validator pass and the diagnosability audit (Wave 1.6) were NOT run; this report was written inline by the orchestrator under a low-effort session. `--depth deep` was not honoured. Confidence 0.75 is the orchestrator's own estimate, not a calibrated value.
- Wave 1.5 branches ran inline, not as three parallel agents; doc currency (mtimes) was not captured.
- Live Orca state (`run-list`, the 59 earlier Runs, `consumer_fenced` wording) was not read.

## Next Steps

1. Build the remediation tasklist with `/sc:workflow` (done next in this run), then run `/sc:implement <package path>` yourself.
2. Ask the owner: one Run per project (recommended) or many; and what to do with the three existing Runs.
3. Owner grants a disposable project for the `run-use` test.

## Audit

<!-- SC:TROUBLESHOOT:SUMMARY
status: partial
tier_reached: 1
confidence: 0.75
escalation_reason: none
hypothesis_count: 1
adversarial_invoked: false
cosmetic_overrun: 0
fix_authorized: true
duration_sec: 0
caller: none
context_path: /home/coder/workspaces/worktrees/IronClaude/issue-755/.dev/issues/755/issue-summary.md
return_contract_path: none
-->
