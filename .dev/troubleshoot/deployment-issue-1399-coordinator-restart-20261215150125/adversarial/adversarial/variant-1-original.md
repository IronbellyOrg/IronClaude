# Fix proposal 1 (from devops-architect, tier2-devops-architect-hypothesis.md; calibrated 0.50)

## Problem statement

After a workspace restart `/usr/local/bin/coordinator-ensure` (Coder repo, not in this repo) has only two inputs for "is there a coordinator": the Orca list of connected terminals (`:65`) and a 600 s marker (`:130-142`). With no terminal connected yet it starts a clock and 15 minutes later launches a new session with a prompt (producer P1, `:155`), which never reopens a saved session (`ccsession-orca:164-190`). The creation decision uses elapsed time, not durable evidence of a previous coordinator session, and nothing limits automatic creation. Observed: launch at 2026-12-13T20:40:02Z created session 2471fb62 (tier1-observation O4, O10).

## Proposed change

Add one read-only `superclaude` verb, `superclaude coordinator-ensure decide`, that takes the terminal-list JSON, the worktree-list JSON, a state dir and the ccsession tab-records dir, and prints one JSON verdict per project:

- `keep <session>`: exactly one connected terminal, mapped to a saved session through a tab record whose handle equals the terminal handle; with `--record` the verb writes a pin file for that session.
- `wait <session>`: a pin exists or a tab record names this worktree's folder, and no terminal is connected. The script creates nothing and logs once per run.
- `extras <handles>`: more than one connected terminal. The script logs and closes nothing.
- `create`: no connected terminal, no pin, no tab record for the folder, no saved conversation in the folder's project entry, and no "creation spent" marker. The script writes the marker when it creates, so automatic creation happens at most once per worktree.
- `unknown` / `ambiguous <ids>`: unreadable input, or several candidate records and no pin. The script does nothing and logs.

Paired thin Coder change in `templates/VSCode-AIDev02/image/bin/coordinator-ensure`: replace `:117-157` with a call to the verb (absolute path, fails closed on a missing verb or a non-zero exit). Resume by launching `--resume <id>` is not part of this fix (`orca agent launch` has no resume option, probe AL-ARGS). Closing extras and attaching worktrees to the Run are out of scope.

## Evidence

- `/usr/local/bin/coordinator-ensure:65, :117-157, :130-142, :155`; `src/superclaude/skills/ccsession-tag/ccsession:734-742, :791, :824, :828`; `ccsession-orca:164-190`; tier1-observation O4, O5, O10; behaviour-definitions rows 1 to 3.

## Risks

- A fail-closed script plus a missing or old `superclaude` leaves a new workspace with no coordinator until the verb is installed.
- A wrong pin resumes the wrong session; pinning only from a record-matched single connected terminal limits this.
- With `wait` as the only resume path, a restart whose Orca restore never comes leaves no coordinator; the script must log loudly and never create.
- Tab records are history (pruned only when the conversation is gone), so "a record exists" can block creation forever on a stale record.

## Test plan

Fixture tests of each verdict, including the 2026-12-13 shape (zero connected, a record and a pin present gives `wait`, never `create`) and "create once, then `wait`": `uv run pytest tests/cli/ -v`. Owner check: restart and see 2471fb62 pinned and resumed.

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
