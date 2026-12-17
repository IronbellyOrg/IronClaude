# Fix proposal 2 (from system-architect, tier2-system-architect-hypothesis.md; calibrated 0.30)

## Problem statement

No component stores which session is the standing coordinator of a project or which Run it owns, so three independent actors each decide alone: the script launches a new session after 600 s (P1, `coordinator-ensure:155`), the ask-net automation opens its own session (P3, `src/superclaude/cli/asks/net.py:44`, `--fresh-session`), and Orca restores old tabs late (M1, mechanism, inferred). The owner's further demand, that the coordinator owns ALL worktrees under its Run, has no Orca verb behind it: `orca orchestration --help` lists none that attaches a worktree or its agent to a Run, and `worker-start --worktree path:<existing>` allows only one agent per worktree (`WORKER-CONTRACT.md:447, :453`).

## Proposed change

A new module `superclaude coordinator-ensure decide --project <repo> --state-dir <dir>` (name provisional) that reads Orca JSON (terminal, worktree and `worker-list --run`) and the ccsession tab files and prints, per project:

- `session`: `keep | extras:[handles] | wait-restore:<id> | create`;
- `standing_id`: set the first time exactly one connected coordinator is seen; `create` is allowed only while no standing id exists (limit 1, then re-use);
- `owned`: `under_run:[..]` and `not_under_run:[..]`, measured from `worker-list` and the worktree list.

The one write is the standing-id file in `--state-dir`. The command never launches, closes or binds anything and fails closed on any read error. Paired Coder change replaces `coordinator-ensure:117-157` with a call to the verb (`keep` nothing, `extras` log, `wait-restore` log loudly after a bound and never launch, `create` keeps the P1 launch). Ownership is delivered in levels: L0 a read-only consolidation report; L1 the resumed coordinator runs `run-current` then `run-use` and records the worktrees it adopts in its run note (existing duty, `:103`); L2 a takeover of a worktree that already has an agent uses the handoff precedent and needs the owner's go per worktree and the closure clause at `WORKER-CONTRACT.md:463`; L3 attaching an existing agent or terminal to a Run without a new agent is not possible with today's Orca CLI and is an owner decision. Ask-net stays out of this fix: finish Sweep Engine cutover step 2 (FU-7), and until then do not re-enable the job (if re-enabled earlier, recreate it with `--reuse-session`).

Files: new module under `src/superclaude/cli/`, `tests/coordinator_ensure/`, `src/superclaude/core/WORKER-CONTRACT.md` (restart and ownership rule), and the Coder script (paired change, outside this repo).

## Evidence

- `coordinator-ensure:65, :123-126, :140-142, :155`; `net.py:44, :87-88`; `relay.py:231-241, :254`; `ccsession:734, :813-839`; `src/superclaude/cli/sweep/ledger.py:75-83`; `WORKER-CONTRACT.md:99-103, 442, 447, 453, 463, 464`; tier1-observation O4, O10, O11.

## Risks

- `wait-restore` can leave a host with no coordinator if Orca never restores the pane; mitigation is an alert after a bound, never a silent launch.
- A wrong standing id pins the wrong session (the Coordinator folder holds hundreds of session files); key on the pane's tab file and the saved session, never on the title.
- Run discovery by `COORD-<RepoName>` misses Runs titled "Standing Ironbrain/Ironeye"; take the Run from `run-current`, fall back to `discover_project_run`, report unknown instead of guessing.
- Version skew: the Coder image may run before `superclaude` is installed; a missing verb must mean no launch.

## Test plan

`tests/coordinator_ensure/`: one case per `session` answer, the 2026-12-13 shape (zero connected, standing id present gives `wait-restore`, never `create`), the `under_run` measurement on a fake `worker-list`, and a contract test that an unparseable Orca answer yields no launch.

## Documented constraints to honor

- `~/.claude/WORKER-CONTRACT.md:431`: "Each project (repository) has one coordinator".
- `/usr/local/bin/coordinator-ensure:125`: extras are logged, "close the extras by hand"; no automatic close.
- `~/.claude/WORKER-CONTRACT.md:326`: the coordinator never uses the terminal close command (except the post-merge finish order). (The repo copy reads the same rule at `src/superclaude/core/WORKER-CONTRACT.md:330`, the closure clause at `:463`.)
- `~/.claude/WORKER-CONTRACT.md:103`: after restart or resume the coordinator rebinds with `run-current` / `run-use`.
- Owner memory `orca-restart-only-when-all-work-done.md:11`: "We restart once all work is done. Stop asking me about that."

Re-frame signals:
- The design assumes Orca reopens old coordinator tabs within 600 s of boot; when it reopens them later (or a person reopens them), the cron launch and the reopened tabs are both live, and the script only logs it.
- Coder 531 (resume instead of fresh start) and Coder 552 (duplicate sessions, follow-up of 516) are the open issues that own this behaviour.
- Each live coordinator session carries its own session-only wake cron, so duplicates repeat the same wake messages.
