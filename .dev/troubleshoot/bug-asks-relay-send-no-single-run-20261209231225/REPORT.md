# Troubleshoot report: `superclaude asks relay --send` fails with "no single Run to send to"

- Tier reached: 1 (single grounded pass; no Tier 2 fan-out)
- Status: success for the diagnosis; the validation gates below were done inline, not by the restricted agents
- Output dir: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-asks-relay-send-no-single-run-20261209231225

## Summary

The relay cannot send because this terminal has no Orca Run bound to it, and the Run ledger names 14 Runs, so the relay cannot pick one. It is not a fault of the two waiting questions, and it does not come from the session being new.

## Diagnosis

1. `asks relay --send` is called with no `--run`, so `relay.run_sweep(None)` runs `superclaude sweep run` with no `--run` (/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/asks/commands.py:53, /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/asks/relay.py:43).
2. With no `--run`, the sweep asks Orca for the Run bound to this terminal (/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/commands.py:548-551). On `BindingError` it falls back to every in-scope Run in the Run ledger (commands.py:553-566).
3. `single_run` returns None unless exactly one Run was read (relay.py:128-132). `send` then records "no single Run to send to" for each pending ask (relay.py:238-242).
4. Observed in this terminal: `orca orchestration run-current` printed "No Run is bound to this terminal."; the ledger /home/coder/.local/state/superclaude/run-ledger.json (generated 2026-12-09T23:00:01Z) lists 14 Run ids. That is the fallback case.
5. The scan status "coverage-unknown" is a separate, smaller effect: the sweep's `ask_coverage.complete` was not true (relay.py:63-72). It does not cause the send failure.

## Your question: does a new session hit the same error each time?

Yes, for any session that is not bound to the Run. Nothing in this code binds a Run at session start. Binding comes only from `orca orchestration run-use` or `run-create` (`src/superclaude/core/WORKER-CONTRACT.md:103`, `:108`). A new coordinator session with no `run-use` has no binding, falls back to the 14-Run ledger, and fails the same way. A worker session never runs `run-use` (WORKER-CONTRACT.md:108). UNVERIFIED: whether Orca or ccsession binds a Run automatically on some launch paths. I did not read Orca's own code.

## Proposed fix (conditional, nothing applied)

- Immediate: `superclaude asks relay --send --run <id of the project's existing Run>`. The relay then reads that one Run and sends to `run:<id>`.
- Durable: `run-use <that Run id>` once at coordinator start, as WORKER-CONTRACT.md:103 already prescribes after every restart or resume.
- Which of the 14 Runs is the project's own Run is NOT established here.

## Grounding gaps and what was skipped

- Documentation grounding (Wave 1.5), the diagnosability audit (Wave 1.6) and the independent calibrator and evidence-validator agents did not run. Every cited `file:line` was read directly in this session.
- I did not run `superclaude sweep run` (it writes a report under .dev/sweeps/) or any command that changes the Run binding.
- Whether the two ask ids belong to a worker in this project's Run: not checked.
