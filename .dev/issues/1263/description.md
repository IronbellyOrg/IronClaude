# Description given to /sc:issue --create

The ask relay cannot find which Orca Run to send to. `superclaude asks relay --send` printed "no single Run to send to" for both waiting asks, and the recurring automation that runs it (`ironclaude-ask-net`) hits the same failure in every session it starts, because a fresh session is never bound to a Run. A restarted coordinator also has no written way to find the project's Run again.

## What happened

- On 2026-12-09 `superclaude asks relay --send` exited 1 with scan `coverage-unknown`, `relayed: []` and two `failed` rows, each with reason "no single Run to send to".
- `orca orchestration run-current` in that terminal printed "No Run is bound to this terminal."
- The same command with `--run run_194a4f5c4a71` relayed both asks (exit 0, `failed: []`).

## Diagnosis (read from the code and observed on the host; every line was read, not recalled)

1. `superclaude asks relay` passes `--run` to the sweep only when the caller gave it (`src/superclaude/cli/asks/commands.py:53`, `src/superclaude/cli/asks/relay.py:38-60`).
2. With no `--run`, `superclaude sweep run` asks Orca for the Run bound to the terminal. When none is bound it falls back to every in-scope Run in the Run ledger (`src/superclaude/cli/sweep/commands.py:548-566`). The ledger at `~/.local/state/superclaude/run-ledger.json` held 14 Runs, with no worktree ids on any entry, so the scope filter keeps all of them.
3. `single_run()` returns None unless the sweep read exactly one Run (`src/superclaude/cli/asks/relay.py:128-132`). `send()` then records "no single Run to send to" for every pending ask (`relay.py:238-242`).
4. The relay is run by an Orca automation, `ironclaude-ask-net`, enabled, trigger `*/5 * * * *`, created with `--fresh-session` and the prompt "Run: superclaude asks relay --send ..." with no `--run` (`src/superclaude/cli/asks/net.py:17-25`, `:31-54`; `orca automations list --json` shows it). Every run is a new Claude session with no Run binding, so every run takes the failing path above. Binding one terminal by hand (`orca orchestration run-use`) does not help these sessions.
5. The written rule has a gap. `src/superclaude/core/WORKER-CONTRACT.md:102` says: bind with `run-use` when `run-list` shows exactly one Run. `run-list` is host-wide (92 Runs on this host, from every project), so that case never occurs. Line 103 says to rebind "to the project's existing Run" after every restart or resume but never says how to find it. Nothing records which Run is the project's: `src/superclaude/hooks/scripts/run-ledger-record.sh` only adds Run ids to the ledger on `run-create` and `worker-start`, and its log (`~/.local/state/superclaude/run-ledger-hook.log`) shows it often finds no id.
6. The project's Run is identifiable by its objective. The session naming convention is `COORD-<RepoName>` (`src/superclaude/commands/coordinator.md:18`). On this host exactly one Run's objective starts with `COORD-IronClaude`: `run_194a4f5c4a71` ("COORD-IronClaude: take over the agents in issue-468, issue-766 and issue-891 via handoff"), updated 2026-12-09, with 16 workers, all in IronClaude issue worktrees.
7. Cost note, NOT verified against Orca's run history: `relay.check()` returns 0 ("run the paid agent") whenever the scan is `coverage-unknown` (`relay.py:214`), and both scans seen were `coverage-unknown`. The paid Sonnet session may therefore start every 5 minutes even when nothing is waiting.

## Proposed fix

- Make the relay find the project's Run without a terminal binding. When `--run` is not given and no Run is bound, read `orca orchestration run-list --json` and take the one Run whose objective starts with `COORD-<RepoName>` (RepoName from the `origin` remote). Exactly one match: use it for the sweep (`--run`) and for the send. Zero or several: fail with a message that names the problem and the fix, not "no single Run to send to".
- Update the Run rule in `src/superclaude/core/WORKER-CONTRACT.md` (lines 102-103) so a restarted coordinator uses the same lookup before `run-use`, and so every project Run is created with an objective that starts `COORD-<RepoName>`.
- Add a test for the lookup (one match, none, several, a Run of another project).
- Out of scope, unless the owner decides otherwise: the automation's precheck cost (point 7), and recreating the automation.

## Not checked

- Whether Orca or ccsession binds a Run automatically on some launch paths (Orca's own code was not read).
- Orca's run history for the automation (how often the paid session actually started).
- Whether `ask_coverage` ever reports complete on this host.

## Evidence

- Diagnosis report (in the coordinator checkout, not committed): `.dev/troubleshoot/bug-asks-relay-send-no-single-run-20261209231225/REPORT.md`.
- Workaround used: `superclaude asks relay --send --run run_194a4f5c4a71`, then `orca orchestration run-use --id run_194a4f5c4a71` in the coordinator terminal.
