# One Orca Run per project versus many Runs (issue 755)

Source: `.dev/issues/755/run-policy-debate/merged-recommendation.md` (the debate and the Run analysis behind it). Orca behavior that no file in this repo shows is labelled UNVERIFIED. Facts about this repo cite a file.

## Comparison

| Question | One Run per project | Many Runs |
|---|---|---|
| Where is a worker's question read? | In the one inbox the coordinator waits on (`src/superclaude/core/WORKER-CONTRACT.md`, "one wait per Run inbox") | In the inbox of the Run the terminal is bound to; the questions of every other Run stay unread (the 2026-11-23 failure) |
| What does `consumer_fenced` do? | UNVERIFIED. Issue 755 reports that a read of another Run's inbox from a bound terminal returned `consumer_fenced`; one Run avoids reading another Run | Same report: after the second `run-create` the coordinator could no longer read the first Run's inbox |
| What do the sweep and the Run ledger see? | One `worker-list` and two `task-list` calls; messages are never read (`src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/ledger.py`) | Those calls repeat per Run, and the show budget is split across Runs; messages are still never read |
| Cost of switching with `run-use` | One `run-use` after a restart. UNVERIFIED: whether it loses queued messages (untested) | A `run-use` per switch, and a switch leaves the previous inbox unwatched |
| Risk of a second Run created by mistake | A stray-Run check (planned, not built) would flag it; no hook blocks a coordinator or a person | Higher: each task can start its own Run; the issue reports 59 earlier Runs |

## One Run: gains and risks, each with a mitigation

Gains: one inbox and one wait cover every worker; the contract's one-wait-per-inbox rule holds; the sweep stays simple; a restart needs one `run-use`.

| Risk | Mitigation |
|---|---|
| One inbox mixes unrelated work | Messages are checked against the sender's Task ID and Dispatch ID (`WORKER-CONTRACT.md`); Task titles carry the issue number |
| A fenced or stuck consumer blocks everything | Report it to the person at once and rebind with `run-use`; never create a Run to get past it. `consumer_fenced` behavior is UNVERIFIED |
| Shared message batches let a slow handler delay all workers | The coordinator handles every message of a batch before it acks (existing rule). Proposed, not yet in the contract: a per-message handling limit after which a slow handler is escalated to the person instead of holding the batch. Whether the rest of a batch may be acked while one question waits for the person is not stated in the contract (open item) |
| Per-task history and objective blur | Descriptive Task names with the issue number, and one report directory per Task (the worker contract already gives each Task its own report directory) |
| A large Run is harder to close or archive | A rollover is the owner's decision in chat and never happens while the old Run has open workers; Orca has no known close path (UNVERIFIED, `docs/user-guide/run-ledger.md` was not read) |

## Many Runs: gains and losses

Gains: isolation between objectives and a per-objective record. Losses: the one-bound-Run limit leaves inboxes unread (the 2026-11-23 failure); the sweep, ledger and observer repeat their reads per Run; `/sc:closeout` searches only the bound Run (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`), so a Task in another Run is not found; a done mark that the sweep honors was not found (`src/superclaude/cli/sweep/commands.py` reads every ledger entry).

## Naming, reports, recovery, rollover

- Naming: every open Task title carries its issue number and is unique per issue, because closeout matches by title when it has no dispatch id.
- Per-task reports: each Task has its own report directory, as the worker contract already requires.
- Consumer recovery after a fence: report to the person, then `run-use` rebind to the project's one Run.
- Rollover rule: a second Run only by the owner's decision in chat, never while the old Run has open workers, and never two Runs open for new dispatches at once.

## Decision

The owner answered yes to one Run per project on 2026-12-01 in chat (relayed by the coordinator).
