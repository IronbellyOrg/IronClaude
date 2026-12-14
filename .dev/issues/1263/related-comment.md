New work was described with `/sc:issue --create` that overlaps with item C5 of this issue: the ask relay cannot find the project's Orca Run from a fresh, unbound session, and the coordinator's restart rule never says how to find that Run.

What the new description adds:

- Reported failure (2026-12-09): `superclaude asks relay --send` exited 1 with scan `coverage-unknown` and two failed rows saying "no single Run to send to"; `orca orchestration run-current` printed "No Run is bound to this terminal."; the same command with `--run <project Run id>` relayed both asks. These live observations are reported, not re-run.
- Verified in source: with no `--run` and no bound terminal, the sweep falls back to the Run ledger (`src/superclaude/cli/sweep/commands.py:548-566`), and the relay sends only when exactly one Run was read (`src/superclaude/cli/asks/relay.py:128-132`, `:235-242`).
- The recurring automation `ironclaude-ask-net` is defined with a fresh session every five minutes and no `--run` (`src/superclaude/cli/asks/net.py:17-25`, `:31-54`), so each of its sessions takes the same path.
- `src/superclaude/core/WORKER-CONTRACT.md:101-108` binds a Run only when `run-list` shows exactly one, and says to rebind "the project's existing Run" after a restart without saying how to find it.
- Proposed fix: when `--run` is absent and no Run is bound, take the one Run whose objective starts with `COORD-<RepoName>` (RepoName from the `origin` remote), pass it to both the sweep and the send, and refuse with a clear message on zero or several matches; put the same lookup in the contract's Run rule; add a mocked test that fails on today's code.
- Not checked: whether Orca binds a Run automatically on some launch paths, Orca's run history for the automation, and whether the paid precheck starts every five minutes.

What this issue already covers: item C5 covers the coordinator creating or reusing one Run for its repo at start and recovering it after a restart; it does not name a project lookup for fresh relay sessions.

Source: /sc:issue --create 0a3c39509875eafd

<!-- sc:issue:create-related -->
