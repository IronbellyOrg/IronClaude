# Orchestration CLI Internals: `contract`, `asks` and `estimate`

This page explains how three `superclaude` command groups work inside: `contract`, `asks` and `estimate`. They are new since the `v6.1.0` tag: none of their files is in that tag (checked with `git ls-tree`), and all three ship in 6.4.0. A fourth group added in the same period, `engine`, is covered in the [Sweep Engine](sweep-engine.md) guide. It is for maintainers who change these groups or call them from a command, skill or hook.

Every statement comes from the code at tag `v6.4.0` (commit `f06c16c61`) or from `superclaude <group> --help` run there. The worker rules these groups serve are in `~/.claude/WORKER-CONTRACT.md`; this page does not repeat them. For the related `sweep` group see [section 7.7 of the developer guide](SuperClaude-Developer-Guide-Commands-Skills-Agents.md#77-orca-orchestration-commands-as-workers) and the [Run ledger](../user-guide/run-ledger.md) page.

Terms used here:

- **Orca** is the desktop tool that runs agent sessions in worktrees. A **Run** is one Orca orchestration run, a **dispatch** is one task handed to a worker, and a **coordinator** is the session that plans work and starts workers.
- A **return contract** is the `return-contract.yaml` file a worker writes when it finishes (`worker_status` is one of its fields).
- A **sweep** is one run of `superclaude sweep run`, the read-only report on Runs, worktrees and sessions.

The three groups are registered in `src/superclaude/cli/main.py` (`contract` at line 591, `asks` at line 595, `estimate` at line 612; the fourth group, `engine`, is at line 599).

## Contents

1. [`superclaude contract keep`](#superclaude-contract-keep)
2. [`superclaude asks`](#superclaude-asks)
3. [`superclaude estimate`](#superclaude-estimate)

## `superclaude contract keep`

Code: `src/superclaude/cli/contract.py`. The command exists so the sweep can still read a worker's return contract after the worker's worktree has been removed. Only the coordinator writes a kept copy; the sweep stays read-only.

`superclaude contract keep --help` shows these options: `--dispatch` (an Orca dispatch id, `ctx_` plus 12 hex digits), `--run` (a Run id, `run_` plus 12 hex digits), `--from` (absolute path of the worker's `return-contract.yaml`), `--root` (the coordinator checkout; always pass it), `--task` (an Orca task id, optional) and `--check`.

What a keep does:

1. It checks the root with the sweep's own root check, then prints `root: <path>`.
2. It refuses (`contract keep refused: <reason>`) when the dispatch id or Run id has the wrong shape, the source path is not absolute, the source is a symlink, is not a regular file, is not named `return-contract.yaml`, is larger than 1 MiB (`probes.CONTRACT_LIMIT`), is not UTF-8, or holds no usable `worker_status`.
3. It copies the file byte for byte to `<root>/.dev/run-contracts/<dispatch id>/return-contract.yaml` (the folder is created with mode 0700) and writes `receipt.yaml` beside it last. The destination must be inside the root with no symlink on the way. Both files are written through a temporary name in the same folder and moved into place.
4. The receipt holds `dispatch_id`, `run_id`, `task_id`, `source_path`, `sha256`, `source_mtime_ns`, `kept_at` and `admitted_status`. Identity comes from the arguments, never from fields inside the contract file.
5. It is safe to repeat: when a kept copy with the same bytes and a complete receipt exists, it prints `unchanged: <path>`. A kept copy with different bytes is refused, so a kept copy is never overwritten.

`--check` is the read-only gate. It takes only `--dispatch` and `--root` and prints `ok` only when the kept folder, the copy and the receipt are regular files (no symlinks), the receipt names the same dispatch, the copy's hash equals the receipt's `sha256`, and the original file at `source_path` still has that hash. Each failure is a fixed phrase, for example `copy hash differs from the receipt` or `original changed after admit`. A pass is necessary but not sufficient: the sweep also checks the Run id, that `source_path` is named in the worker's brief and the dispatch window, and only the sweep can make those checks.

## `superclaude asks`

Code: `src/superclaude/cli/asks/` (`commands.py`, `relay.py`, `store.py`, `net.py`, plus `policy.py` and `module.py`: `policy.py` holds the argv allowlists of the group, `ASK_READ_ORCA`, `ASK_READ_GIT`, `ASK_ROOT_GIT`, `ASK_CONTROL` and `ASK_SEND`, and `module.py` is the engine-module form of the relay). An **ask** is a question a worker has left open: a line that starts `DECISION NEEDED:`, an `AskUserQuestion` that nobody answered, or an `orca orchestration ask` that nobody answered. The sweep finds them (`superclaude sweep run`, module `cli/sweep/asks.py`); this group relays each one to the Run's coordinator once. The relay that keeps doing that is the `asks` module of the Sweep Engine tick (`module.py`, see [Sweep Engine](sweep-engine.md)), which runs in process with no Claude session and no model; the old Orca automation that did it is retired (issue 1399).

It is the one command group of the three that sends Orca messages. `asks relay --send` runs `orca orchestration send --to run:<run id> --type status --subject "Ask relay" --body <text> --from ask-relay --json` (`relay.py`, `orca_send`). The sender name is fixed because the engine tick has no terminal, and Orca refuses a send that names no sender. The message type is `status` because the code records that an `escalation` is refused for a sender that is not an active dispatch.

### `asks relay`

`superclaude asks relay` needs `--check` or `--send` (neither is a usage error). Options: `--ledger` (the ask ledger file) and `--run` (the Run to scan and send to). The Run is chosen by `_resolve_run` in `commands.py`: an explicit `--run` wins and makes no Orca call; else the Run bound to this terminal (the sweep binds it itself, so no id is passed); else, only when no Run is bound, the one Run whose objective starts with `COORD-<repo>` (the repo name from the `origin` remote; `relay.discover_project_run`, read-only, case-sensitive). With no such Run or several, or when the binding could not be read, nothing is scanned or sent. A discovered Run id is passed on to the sweep child as `--run`.

- Both modes first run `superclaude sweep run --json-version 1` (with `--run <id>` when a Run was chosen) as a subprocess and read its JSON: the relay asks for version 1, the full object, and any other `schema_version` is a failed scan. `--send` gives it a 110 second timeout (`relay.SWEEP_TIMEOUT_S`); `--check` gives it the smaller of 110 s and what is left of the check budget `CHECK_BUDGET_S` (90 s: the 120 s precheck limit less a 10 s start-up allowance and two 10 s lock waits), never below 30 s (`MIN_SWEEP_S`).
- **Own project only.** Only asks of the destination project are kept, matched by the Claude project folder of the checkout, its sibling folders and the folders in the sweep's worktree folder `<main.parent>/worktrees/<main.name>` (the workers of a main-checkout root, which the engine tick uses; rule WC-19 of the worker contract). A dropped ask stays in the sweep report and is never recorded or relayed here. Ledger rows keep that folder key (`project_key`), and a scan closes only rows whose key it could see (`own_project_keys` in `relay.py`; `store.py`), so a relay run from another checkout cannot close this root's transcript asks.
- **`--check`** is a manual precheck a person can run; nothing schedules it any more. Exit 0 means "something may need relaying": something is pending, coverage of the scan is unknown, the scan failed, or no Run could be chosen (the reason goes to standard error). Exit 1 means a complete scan found nothing to relay. Every error exits 0, so a broken scan is never read as "nothing to relay".
- **`--send`** relays every unrelayed ask once and prints a JSON summary with `scan` (`complete`, `coverage-unknown` or `failed`), `relayed`, `failed`, `skipped` (held by another pass or already delivered) and `deferred` (no time left for its send; it stays open); after a complete scan it also has `last_scan_recorded`, and when the scan is not complete it has `unknown_rows` (a count). When no Run could be chosen it prints `scan` `failed` with a `reason` and exits 1. Otherwise exit 0 when the scan did not fail and nothing failed, 1 otherwise, and 3 (message `lock-timeout: ...` on stderr) when the ledger lock is not free. When the sweep read no single Run, each ask is reported as failed with "no single Run to send to".
- The body of a message starts with `[ASK-RELAY] <ask id>`, then `Kind`, `Handle` and `First seen`, then the question and numbered options word for word. It adds a line saying a copy may already have been sent when a send is uncertain.
- A complete scan records its time as `last_scan_at` in the Run ledger (see [Run ledger](../user-guide/run-ledger.md)). `--check` records it only when it finds nothing to relay; `--send` records it after a complete scan. A payload without a usable `scope.root` is unknown coverage, never a complete scan, so it records nothing. The sweep report shows that time and flags it when it is older than the delivery limit.

### The ask ledger (`store.py`)

One JSON file outside the repository: `--ledger`, else the environment variable `SUPERCLAUDE_ASK_LEDGER`, else `$XDG_STATE_HOME/superclaude/asks.json` (with `~/.local/state` when `XDG_STATE_HOME` is unset). Its own lock file is `asks.lock`; the Run ledger's lock is never taken. It keeps two separate fields per ask:

- **delivery**: `open` (seen, not sent), `relaying` (a pass is sending it), `delivered` (the send was accepted) or `uncertain` (a send failed, or a `relaying` pass never finished). A `relaying` pass older than 300 seconds counts as dead. An `uncertain` ask is retried with the same id.
- **resolution**: `pending`, `reply_observed` (the ask left the sweep after a complete scan), `coverage_excluded` (the ask's session was left out of ask coverage by the stale rule, see `excluded_rows` in [Sweep Engine](sweep-engine.md); not an answer, and no longer tracked), `cancelled` or `closed_unanswered`.

The same ask id with a different payload (kind, question or options) is quarantined as a `conflict` and is never sent again.

### The ask relay module, `asks retire-net` and `asks net-status`

The relay is the `asks` module of `superclaude engine tick` (`module.py`: `SPEC`, trigger `engine-tick`, `needs` the `sweep` module, so it is due in each tick where the sweep ran, every 5 minutes; time budget 45 seconds). It does the work of `asks relay --send` on the scan the sweep module of the same tick just made: it finds the coordinator Run named `COORD-<RepoName>` (`coord_watch/target.py`, reading `git -C <root>`, because a host process has no terminal), observes the asks, records the time of a complete scan in the Run ledger and sends each unrelayed ask once with `--from ask-relay`. Before every send it checks that the module still has the 30 seconds an Orca call can take. Its reason tokens, shown by `superclaude engine status`, are `scan_failed` and `lock_timeout` (state `failed`) and `run_mismatch`, `send_failed` and `coverage_unknown` (state `degraded`). The host cron line that starts the tick is not installed by this repository.

The old Orca automation named `ironclaude-ask-net` (a fresh Claude session every 5 minutes) is retired, and no code creates it any more (`net.py` keeps the job's name, `NET_NAME`, the 600 second delivery limit, `STALE_AFTER_S`, the manual `--check` time budget `PRECHECK_TIMEOUT_S`, the list read, and the two functions below, `retire_net` and `net_status`).

- `asks retire-net [--dry-run]` lists Orca automations and removes every job of that name with `automations remove <id>`. It prints JSON with `status` `absent` (none listed), `would-remove` (with `--dry-run`, which removes nothing), `removed` (a second list shows none left) or `failed` (an unreadable list, a row with no usable id, or a job still listed), with the `ids`. It is safe to run again, and exits 1 only on `failed`. Run it only after the engine build that holds the `asks` module is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay.
- `asks net-status` prints JSON with `engine_module` (`asks`), `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled` (true when any listed old job is enabled, false when every listed one is disabled, null when none is listed or the state is unknown), `last_scan_at`, `lapsed`, and `problem` only when the list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan time exists that is 600 seconds old or less (the delivery limit). Otherwise it exits 1. A missing old job is the normal state and is not a lapse.

## `superclaude estimate`

Code: `src/superclaude/cli/estimate/` (15 files). The group builds and reads the evidence behind the claim estimate (the `--help` wording; the `issue-estimator` agent is described as the "Estimate agent for /sc:issue claim"). `cli.py` says each verb calls the entry point of one promoted evidence module with that module's defaults, and the estimation root is `.dev/estimation` under the working directory (`visibility.py`, `ROOT`). Run it from the repository root.

`superclaude estimate --help` lists seven subcommands:

| Subcommand | What it does (from `--help` and the module text) | Network |
|---|---|---|
| `survey` | Surveys the owner's repositories for claim comments. Writes `survey.json` (public repositories by name plus one aggregate for non-public ones) and `survey-local.json` | read-only GitHub |
| `acquire` | Stores the raw pages (issues, comments, pull requests, commits, edit history) of every in-scope repository | read-only GitHub |
| `build-dataset` | Builds `dataset.jsonl`, `rejects.jsonl` and `manifest.json` from the pending pages, then finalizes the snapshot. It refuses to run unless `policy.json` still matches the last line of `policy-hash.txt` | none |
| `rebuild <first snapshot id>` | Rebuilds a finished snapshot with the subsystem registry and runs the table on the new snapshot; `--rescan-transcripts` reads session transcripts again from `--projects` (default `~/.claude/projects`) | none |
| `table <folder>` | Writes `table.json` and `table-report.md` into a snapshot folder from its `dataset.jsonl`; only public records go into the tables | none |
| `collect` | Copies the shadow records of claims (`<issue folder>/estimate/<run id>/result.json`) into `<root>/shadow/` and never overwrites one. Reads this checkout, every Orca worktree listed by `orca worktree list --json` and each `--checkout` | none for GitHub; one Orca read |
| `build-table` | Writes the shipped reference table from a finalized snapshot (`--snapshot`, `--source-commit`, with `--out`, `--definitions` and `--adopted-arm` optional) | none |

Facts that matter when you change the group:

- **Privacy gate.** `visibility.py` asks GitHub whether a repository is public. Anything other than a clear "public, not archived" counts as non-public, so a failure never puts private data in a committed path. Public records go to `dataset/pending/` (committed). Non-public records go to `local/pending/` and are never committed.
- **Transcripts.** `transcripts.py` keeps only the `timestamp`, `sessionId`, `cwd`, `gitBranch` and `type` values of a transcript line, never message text, and writes only under `.dev/estimation/local/`.
- **Path classes.** `classify_paths.py` maps changed paths to entries of the registry `.dev/estimation/subsystems.json` by longest prefix (a path no prefix matches is `unmapped:<top folder>`).
- **The shipped table.** `build-table` defaults to writing `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` and hashes `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` into the header. It turns `EstimateTableError` and `PolicyMismatch` into a normal command error.
- **The agent side.** The `issue-estimator` agent is a separate piece: it runs only with the guard hook `estimate-agent-guard.sh` (see [agent dispositions](agent-dispositions.md) and the hook list in [technical architecture](technical-architecture.md#context-file-architecture)).

UNVERIFIED: how the estimate is used in a `/sc:issue --claim` run end to end, and the contents of `.dev/estimation/`, which is not in the anchor checkout. This page covers only what the code of the three groups shows.
