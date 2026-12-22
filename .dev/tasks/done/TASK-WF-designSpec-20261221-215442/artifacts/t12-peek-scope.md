# Task 12 peek scope: can the coordinator Run's mailbox be peeked from a process that has no terminal?

**Chosen branch: BUILT.** The source `src/superclaude/cli/sweep/inbox_source.py` was built on one non-consuming read,
`orchestration check --peek --run <run_id> --json`. Nothing here is a consuming read.

## How this evidence was gathered (read this first)

The implementing session is blocked by the launch-level guard of its worktree session from running any command that names the
Orca CLI, so it could run neither of the two read-only commands the task names. They were handled like this:

| Command named by the task | What happened |
|---|---|
| `orca orchestration check --help` | **Captured by the orchestrating session**, not by the implementer, and saved in `/tmp/impl-notes/T12-check-help.txt`. Quoted in full below. |
| `orca orchestration run-list --json` | **Could not be run** (the guard blocked it; no output exists). Instead this file quotes how the repository itself finds the coordinator Run (next section). |

No live run of the peek from a process with no terminal was made by anyone for this task. That is stated again under "What is
not proved".

## `orca orchestration check --help` (captured by the orchestrating session)

```text
orca orchestration check

Usage: orca orchestration check [--terminal <handle>] [--run <run_id>] [--ack <delivery_id>] [--unread | --peek | --all] [--types <type,...>] [--format] [--wait] [--timeout-ms <n>] [--retry-request <id>] [--json]
  default: return the bound Run's oldest unread FIFO batch and mark it handled.
  --ack: optional; acknowledges a batch from an older Orca that does not mark it.
  --peek: return only unread messages without marking them read.
  --all: return recent messages for the handle; does not mark read.
  --wait: block until a matching message arrives or --timeout-ms expires.
          Emits JSON keepalive lines to stderr every 15s so the caller can
          tell the process is alive. `_keepalive` is unrelated to heartbeat
          messages; `_heartbeat` remains as a deprecated compatibility alias.
          Filter with `jq "select(._keepalive|not)"` when merging streams.

Check this agent's messages

Options:
  --help                 Show this help message
  --json                 Emit machine-readable JSON
  --pairing-code <code>  Run against a remote Orca server using an orca://pair?... code
  --environment <selector> Run against a saved paired Orca server (id or name), or `local` for this machine's own Orca over ORCA_ENVIRONMENT/ORCA_PAIRING_CODE; terminal handles belong to the server that issued them
  --terminal <handle>  Runtime-issued terminal handle
  --run
  --ack
  --unread
  --peek
  --all
  --types
  --format               Also render the returned rows as local text
  --wait
  --timeout-ms <ms>     Maximum wait time before timing out
  --retry-request <id>  Reissue an earlier request by its ID; replays its result instead of repeating it
  --full                 Print the full record Orca returned instead of the concise view

Notes:
  On Windows PowerShell, quote comma-separated type filters, e.g. --types "worker_done,escalation".
  --types is the wake condition for --wait; a returned Delivery is always the whole FIFO batch, so it is never filtered by type. Without --wait it has no effect on consuming checks. Only --peek and --all filter their rows.
  --format renders the returned rows as local text only; it never writes to another terminal.
  A consuming check marks the batch it returns as handled, so the next check returns newer mail; no --ack is needed. Several --wait calls may wait on one inbox; waiting reserves nothing, listeners woken by the same arrival get the same Delivery, and --ack of a handled Delivery is a no-op. Consuming checks belong to the agent itself. A script that only watches the inbox must use --peek (including --peek --wait) and must never --ack, or it takes mail the agent never sees. If a check response was lost, rerun it with the --retry-request it printed to get the same batch. To find mail after losing context, run orca orchestration inbox --terminal <mailbox> --limit <n> --full and name the mailbox: run:<run_id> for a coordinator's bound Run, or dispatch:<dispatch_id> for a worker, including mail it read before it bound a helper Run.
```

What the help text establishes:

1. `--peek` returns only unread messages and does not mark them read; a plain `check` ("default") marks the batch handled.
2. `--run <run_id>` is a separate option from `--terminal <handle>`: the mailbox can be named by Run, not only by the caller's
   terminal.
3. The text says the script case outright: "A script that only watches the inbox must use --peek ... and must never --ack".
4. The coordinator's mailbox is named `run:<run_id>` (the `inbox --terminal run:<run_id>` sentence).

## How the repository finds the coordinator Run (instead of `run-list --json`)

The change watcher already finds the coordinator Run from a process with no terminal, with two read-only argv checked before any
process starts. Quoted from `src/superclaude/cli/coord_watch/policy.py` (lines 61 to 68):

```python
WATCH_READ_ORCA = Policy((("orchestration", "run-list", "--json"),))
WATCH_READ_GIT = Policy(
    (("-C", "<root>", "remote", "get-url", "origin"),),
    {"<root>": r"/[^\x00]*"},
)
```

and from `src/superclaude/cli/coord_watch/target.py` (`find_coordinator_run`, lines 66 to 85): it reads the origin remote of the
checkout, runs `read_runner(["orchestration", "run-list", "--json"])`, and hands the reply to
`asks.relay.project_run_from_reply(code, out, name)`, which picks the one Run whose objective starts with `COORD-<RepoName>`
(`OBJECTIVE_PREFIX = "COORD-"`, `asks/relay.py` line 49) and returns it as `found` with its id, or `missing`, `ambiguous` or
`unreadable`. The runbook records the live result of that lookup on the host: "the watcher now finds the `COORD-IronClaude` Run
itself (`run_194a4f5c4a71`, exactly one ...)" (`docs/developer-guide/sweep-engine-runbook.md`, the "Wake enabled (G3)" row). The
Run id pattern is `RUN_ID_RE = r"run_[0-9a-f]{12}"` (`sweep/ledger.py`, `sweep/probes.py`).

So the missing piece for a mailbox read is only the read itself, and the help text says it is `check --peek --run <run_id>`.

## Evidence that the peek reply has the shape the source parses

`.dev/issues/468/m1-m2-capture/peek-log.jsonl` and `peek-log-run2.jsonl` hold 180 raw samples of `check --peek --json` (taken for
issue 468; README line 4: "every 60 seconds, the raw output of `orca orchestration check --peek --json` (unfiltered)").
Every sample has the shape `{"id", "ok": true, "result": {"runId", "acknowledged": null, "count", "messages": [...]}, "_meta"}`;
`count` equals the number of messages in all 180 samples and `acknowledged` is `null` in all 180 (a peek acknowledges
nothing). A message has the keys `id`, `run_id`, `delivery_contract`, `from_handle`, `to_handle`, `subject`, `body`, `type`,
`priority`, `thread_id`, `payload`, `created_at`, `delivered_at`. The source reads `result.runId`, `result.messages[].id`,
`from_handle`, `subject`, `body` and `type`, and checks that `runId` is the Run it asked for.

The runbook's X-006 record also used the same read to inspect a Run's mailbox without marking anything read (step 5, line 46:
``orca orchestration check --run <scratch-run-id> --peek --json``; the "Met on 2026-12-14" row says the peek "showed that one
message, with the first body line and payload `source` the pass rule asks for").

## Decision

The peek can be scoped to the coordinator Run's mailbox: `--run <run_id>` names the mailbox, `--peek` makes the read
non-consuming, no `--terminal` is needed, and the repository already finds the Run id without one. **Built branch chosen.**

Template added (`src/superclaude/cli/engine/allowlist.py`, `ORCA_INBOX_PEEK`), the only `check` argv the engine allowlist holds:

```text
orchestration check --peek --run <run> --json        <run> = run_[0-9a-f]{12}; --ack is refused in any position
```

## What is not proved

- Nobody ran `check --peek --run <run_id> --json` live from a process that has no terminal (a cron tick). The help text, the
  earlier peek samples (taken from terminals) and the X-006 step 5 support it; they do not prove it. The X-006 first run showed
  that Orca refuses some commands from cron unless told who is calling (`send` without `--from` gave `no_active_sender_terminal`);
  the peek has no `--from` and the help text does not say it needs a terminal when `--run` is given.
- The built source is safe if the guess is wrong: a peek that Orca refuses ends as `orca exited <code>: <first stderr line>`, the
  source is recorded as unscanned with that reason, the sweep still ends, the first seed is not blocked and no row is ever
  reported gone (tests `test_a_failed_call_or_bad_output_is_an_unscanned_source_with_a_reason` and
  `test_a_failed_inbox_source_never_blocks_the_first_seed_or_makes_a_message_gone`). A live check by the coordinator under the
  owner's go (a host step, outside this plan) would show which case the host is in.
- `orchestration run-list --json` output was not captured in this task (see the table at the top).
