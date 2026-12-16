# The `superclaude` command groups

This page lists every `superclaude` command group at `master` (checked against commit `51f0c9a1`, whose version metadata reads 6.1.0; `superclaude --version` prints `SuperClaude, version 6.1.0`), what it is for, who it is for, and where it is documented. `master` is ahead of the `v6.1.0` tag: the groups `asks`, `contract` and `estimate`, the command `sweep ledger`, and the other items marked "master only" below are not in the `v6.1.0` tag. Every description comes from the command's own `--help` text; run `superclaude <group> --help` for the full list of options. The slash commands (`/sc:...`) are in the [commands reference](commands.md).

## The groups

The Audience column has two values. **User** means you type it in an ordinary session. **Operator only** means it belongs to the Orca supervised-work setup (a coordinator session, a scheduled job or the owner), or a skill calls it for you; most people never type it.

| Group | Audience | What it does | More |
|-------|----------|--------------|------|
| `install`, `update`, `install-skill` | User | Copy the framework into `~/.claude/` (`install`), refresh it (`update`), or install one skill (`install-skill <name>`). | [Installation](../getting-started/installation.md), [Upgrading](../getting-started/upgrading.md) |
| `doctor` | User | Check the installation health. | [Installation](../getting-started/installation.md#-verification) |
| `version` (and `--version`) | User | Show the version. | |
| `mcp` | User | Install and manage MCP servers for Claude Code. | [MCP installation](mcp-installation.md) |
| `init-lite` | User | Safely audit project-local SuperClaude context surfaces. | [commands reference](commands.md) (`/sc:init-lite`) |
| `eval` | User | Run and inspect the cliEval real-eval harness (`list`, `describe`, `doctor`, `run`). | [Eval pipeline](eval-pipeline.md) |
| `reflect` | User | Run the post-execution reflect gate as a top-level subprocess. | [commands reference](commands.md) (`superclaude reflect run`) |
| `swarm` | User | Orchestrate multi-model swarm execution. | [Swarm guide](../swarm/README.md) |
| `recommend` | Operator only (called by the `sc-recommend` skill) | Deterministic helpers behind the `sc-recommend` skill (lookup cache, telemetry, eval). | [commands reference](commands.md) (`/sc:recommend`) |
| `sweep` | Operator only | Read-only sweep of Orca Runs, worktrees and sessions; `sweep ledger` builds the Run ledger it reads. | [below](#superclaude-sweep), `/sc:sweep` in the [commands reference](commands.md), [Orchestrator mode guide](orchestrator-mode.md), [Run ledger](run-ledger.md) |
| `observe` | Operator only | Read-only terminal dashboard for Orca workers and coordinator questions. | [below](#superclaude-observe), [Observer guide](observer.md) |
| `asks` (master only) | Operator only | Relay open worker asks to the coordinator, and remove the old ask-net Orca job. | [below](#superclaude-asks), [Orchestrator mode guide](orchestrator-mode.md#ask-relay) |
| `contract` (master only) | Operator only | Keep a worker's return contract before its worktree is removed. | [below](#superclaude-contract), [Orchestrator mode guide](orchestrator-mode.md#keeping-the-return-contract) |
| `issue-watch` | Operator only | Poll GitHub for approved issues and start one Orca claim session each. | [below](#superclaude-issue-watch), [design](../designs/issue-watcher.md) |
| `issue-pipeline` | Operator only | Approval core for a coordinator-started plan-writing worker. | [below](#superclaude-issue-pipeline-and-superclaude-review) |
| `review` | Operator only (called by review skills) | Deterministic helpers for document review loops. | [below](#superclaude-issue-pipeline-and-superclaude-review), [review panel](../reference/review-panel-live7.md) |
| `estimate` (master only) | Operator only | Build and read the evidence behind the claim estimate. | [below](#superclaude-estimate) |

The groups `prd`, `cleanup-audit`, `cli-portify`, `roadmap`, `tasklist` and `sprint` were removed in 6.0.0. `superclaude <group>` now answers "No such command"; see the [6.0.0 release notes](../releases/v6.0.0.md#command-line-groups-and-their-flags) for the replacements.

`sweep`, `observe`, `issue-watch`, `issue-pipeline` and `review` are new since 5.0.0. `asks`, `contract` and `estimate` are new since the `v6.1.0` tag.

## `superclaude sweep`

`sweep` has two subcommands: `run` and `ledger` (`ledger` is master only). `superclaude sweep run` collects, classifies and publishes one read-only report and prints one JSON object. It reads Orca Runs, the worktrees of the checkout and the Claude Code sessions in an activity window; it changes nothing in Orca, in git or in any worktree. The report is one dated file under `.dev/sweeps/`, with a JSON pair; in the default folder the same JSON is also written into `latest.json` in place (the old content is first copied to `latest.json.bak`) and the sweep's own reports older than one hour are deleted.

| Option | Meaning |
|--------|---------|
| `--run TEXT` | Orca Run id to read; repeat for several. Default: the Run bound to this terminal; with none bound, the Runs listed in the [Run ledger](run-ledger.md) (it stops only when no ledger exists). |
| `--window TEXT` | Activity window, `<N>h` or `<N>d`, at most `720h` or `30d`. Default `6h`. |
| `--root TEXT` | Checkout root. Default: found from the current folder. |
| `--output TEXT` | Report folder, `<root>/.dev/sweeps/` or below. Default `<root>/.dev/sweeps/`. |

`/sc:sweep` runs it once, reads the report and prints the session counts and the report path.

`superclaude sweep ledger` (master only) rebuilds the Run ledger that `sweep run` reads, or appends one Run to it. It makes read-only Orca calls and runs no model. Options: `--ledger TEXT` (ledger file; default is the `SUPERCLAUDE_RUN_LEDGER` environment variable, else `${XDG_STATE_HOME:-~/.local/state}/superclaude/run-ledger.json`), `--dry-run` (build and print, write nothing), `--json` (print one JSON object instead of the summary), `--accept-empty` (allow a ledger with 0 Runs; overrides that one guard only) and `--add TEXT` (append one Run id with no Orca call). On a failed or implausible build it leaves the old ledger as it was and exits 1; exit 3 means the ledger lock timed out. The schedule, the hook and the reset steps are in the [Run ledger guide](run-ledger.md).

## `superclaude observe`

A read-only terminal dashboard for Orca workers. It shows the worker ledger Orca reports for its workers (the next-action kind as Orca gives it, freshness, collected and reported counts) and, with `--questions --run <runId>`, the coordinator's questions with a Decision Desk for the selected one. It adapts to 160, 116 and 80 columns, uses colour only where the terminal supports it (`NO_COLOR` and `--ascii` give plain output) and can write a plain-text record and a versioned JSON snapshot. It never writes to Orca: no key and no option maps to an Orca call. Keys, screens and limits are in the [Observer guide](observer.md).

| Option | Meaning |
|--------|---------|
| `--once` | Read once, print the plain-text record to standard output and exit. |
| `--width 160\|116\|80` | Bind the output to 160, 116 or 80 columns. With `--once` it prints the screen text instead of the record. |
| `--ascii` | Use ASCII only (also chosen for a terminal that is not UTF-8). |
| `--fixture TEXT` | Replay a synthetic fixture variant instead of calling Orca (for example `base`). |
| `--run TEXT` | Read one Run only (an Orca run id). |
| `--snapshot FILE` | Write the JSON snapshot to this file. Default in live mode: the per-user state directory. |
| `--questions` | List the coordinator questions (messages of type `question`) of the one Run named by `--run`. Needs `--run` and a live source. |
| `--sweep-dir DIRECTORY` | Read `latest.json` (the sweep's current file) from this folder. Default: `.dev/sweeps` of the nearest parent folder, live only. Master only. |
| `--sweep-max-age FLOAT` | Seconds after which the sweep file counts as stale. Default `1200` (20 minutes); must be greater than 0. Master only. See [Keeping the sweep file fresh](observer.md#keeping-the-sweep-file-fresh). |

The observer polls Orca once every 15 seconds with at most 5 calls per read. The caps are per observer process, so several observers running at once multiply the load on Orca. With `--questions` it never runs `run-use` and never binds to a Run: start it from the terminal that already holds the Run. The question list is best effort: coverage is unknown and bursts of more than 100 rows between reads may be lost. With the question link on, the question text is shown on screen only (never in the record or the snapshot), `n` and `p` select a question and the Decision Desk shows the one linked session. Remote hosts (`--include-remote`) are not built; see issue [#604](https://github.com/IronbellyOrg/IronClaude/issues/604).

## `superclaude issue-watch`

Polls GitHub for approved issues and starts one Orca claim session for each. Run `once` from a timer. The configuration file defaults to `~/.config/superclaude/issue-watch.json` (`--config PATH` on every single-repository subcommand: `check-config`, `init-state`, `once`, `reset`, `slo` and `status`; `run-all` takes `--config-dir` and `--state-dir` instead).

| Subcommand | What it does |
|------------|--------------|
| `check-config` | Validates the configuration, the worktree and the approvers list (a local file, or with `approvers_source` the list file read once from the IronClaude repo on GitHub); writes nothing. `--roles` (master only) also reads the repository roster from GitHub and reports who gains or loses authority. |
| `init-state` | Creates the state directory, store and lock; refuses if a store exists. |
| `once` | Runs one poll cycle and exits with its code. `--dry-run` reads and decides but writes no store and never calls Orca. |
| `status` | Reports health, counts, stale entries and retry commands (read-only). `--json` prints JSON. |
| `reset` | Forfeits the launch guarantee of one issue (`reset ISSUE --forfeit-guarantee`, only for an abandoned or unknown issue) or clears the rate limit (`reset --rate-limit`). Never both, never neither. |
| `slo` (master only) | Reports the four service-level numbers over every audit file (read-only). `--json` prints JSON. Exit `0` whenever the report could be computed (it is a report, not an alert), `2` for an invalid configuration, `6` for an unreadable or missing store. |
| `run-all` (master only) | Runs one sweep over every Orca repository: one `once` child per enabled repository. `--dry-run` lists the repositories and the decision for each, takes no lock and writes or starts nothing. Other options: `--config-dir PATH` (holds `issue-watch-defaults.json` and `issue-watch.d/`; default `~/.config/superclaude`), `--state-dir PATH` (loop lock, rotation file and account rate wait; default `~/.local/state/superclaude`), `--worktrees-dir PATH` (holds `<repo>/Coordinator` for each repository; the default is the fixed path `/home/coder/workspaces/worktrees`, so pass your own on any other host), `--orca TEXT` and `--superclaude TEXT` (absolute paths, for a timer that has no `PATH`). |

A first run looks like this (all from the command's own examples):

```bash
superclaude issue-watch check-config
superclaude issue-watch init-state
superclaude issue-watch once --dry-run
superclaude issue-watch status --json
```

The design and the setup steps are in [issue-watcher.md](../designs/issue-watcher.md) and [issue-watcher-setup.md](../designs/issue-watcher-setup.md).

## `superclaude issue-pipeline` and `superclaude review`

Both have their own subcommands; `superclaude <group> <subcommand> --help` shows the options of each.

- `issue-pipeline` is the approval core for a coordinator-started plan-writing worker. At `master` it has 19 subcommands and one subgroup. The ten that `v6.0.0` and the `v6.1.0` tag already have are `init`, `adopt-create`, `adopt-mark`, `check-approval`, `plan-hash`, `record-create`, `record-mark`, `record-show`, `release-worker` and `stage-status`. The master-only additions, each described by its own `--help`, are:

  | Subcommand | What it does |
  |---|---|
  | `advance` | Moves the issue's Status one allowed step, only from the expected Status (coordinator only; needs `--repo`, `--issue`, `--project-id`, `--from`, `--to`). |
  | `claim-status` | Prints the claim-time approval, assignee, labels, edits and Status of `ISSUE` as closed words; writes nothing. Exits 1 when approval, assignee, labels or edits fail. |
  | `complete` | Posts the run's result comment and, for outcome `succeeded`, moves the Status (coordinator only). A failed, blocked or partial outcome never moves the Status. |
  | `handoff-create` | Writes the handoff record of an issue folder (`ISSUE_DIR`); never replaces one. |
  | `handoff-mark` | Moves one handoff record forward and/or writes its closed progress keys. |
  | `handoff-show` | Prints every handoff record of `ISSUE_DIR` with its inputs, outcome, level and state. |
  | `pending-list` | Read-only: lists the unadopted level-none claims and the new result and stage files, as one JSON line. It is data, never an approval. |
  | `publish-ok` | Records the owner's order to publish a failed plan, or ends it with `--revoke` (coordinator only). Prints `recorded`, `revoked` or `refused:<reason>`. |
  | `steps-check` | Prints `ok sha256=<hex>` of a NEXT-STEPS file, or `refused:<reason>`; writes nothing. |
  | `route-floor check` | Judges a NEXT-STEPS file against the route floor (brainstorm and design come before the build steps). Offline. Exit `0` held or not applicable, `1` violated, `2` bad input. Needs `--summary PATH` and `--next-steps PATH`. |

  `release-worker` is run as `release-worker SESSION_ID APPROVALS_DIR --issue N --plan-hash H [--store DIR]` and releases the worker only when a live approval row exists for that issue and plan hash. It prints `released` or `already-released`, or refuses with one of `no-approval`, `approval-invalid`, `approval-revoked` and `bad-approval-key`; a call without the approvals directory, `--issue` or `--plan-hash` is a usage error (exit 2).
- `review` holds deterministic helpers for document review loops. Its subcommands are `cluster`, `fixcheck`, `ledger`, `manifest`, `merge`, `panel`, `safety-scan`, `telemetry` and `verify-citations`. The reviewer panel it resolves is described in [review-panel-live7.md](../reference/review-panel-live7.md).

## `superclaude asks`

Master only. Operator only. It relays the questions that worker terminals leave open (the engine tick runs the same relay on its own, with no paid session), and removes the old recurring Orca job if one is left. What the relay is and how it reaches the coordinator is in the [Ask relay](orchestrator-mode.md#ask-relay) section of the Orchestrator mode guide.

| Subcommand | What it does | Options |
|---|---|---|
| `relay` | Scans the sweep for open asks. `--check` is a manual precheck; `--send` relays each unrelayed ask once. Pass one of the two, or it is a usage error. | `--check`, `--send`, `--ledger TEXT` (ask ledger file), `--run TEXT` (Orca Run id to scan and send to; default: the Run bound to this terminal) |
| `retire-net` | Removes the old recurring Orca automation (`ironclaude-ask-net`) if it is still listed. Safe to run again. Run it only after the engine build that holds the relay is installed and `engine status` shows `asks` with a recent complete scan. | `--dry-run` (list what it would remove, remove nothing) |
| `net-status` | Says whether an old job is still listed, whether it is enabled, and when the last complete scan was. | none |

Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.

## `superclaude contract`

Master only. Operator only. It has one subcommand, `keep`, which copies a worker's return contract and a receipt into `.dev/run-contracts/<dispatch id>/` so the sweep can still read the contract after the worker's worktree is removed. Only the coordinator writes a kept copy; the sweep stays read-only. The step in the coordinator's routine is in [Keeping the return contract](orchestrator-mode.md#keeping-the-return-contract).

| Option | Meaning |
|---|---|
| `--dispatch TEXT` | Orca dispatch id (`ctx_` plus 12 hex digits). |
| `--run TEXT` | Orca Run id (`run_` plus 12 hex digits). |
| `--from TEXT` | Absolute path of the worker's `return-contract.yaml`, built from the brief. |
| `--root TEXT` | The coordinator's checkout. Always pass it: the default walks up to the first `.git`, which is a file inside a child worktree. |
| `--task TEXT` | Orca task id, recorded in the receipt (optional). |
| `--check` | Read-only gate: exit `0` only when the kept copy and its receipt are sound. Run it before removing the worktree. A pass is necessary and not sufficient for the sweep to accept the copy. It takes only `--dispatch` and `--root`. |

Keeping a contract needs `--dispatch`, `--run` and `--from`; a missing one is a usage error. Exit codes beyond that were not run: UNVERIFIED.

## `superclaude estimate`

Master only. Operator only: it builds the evidence table behind the claim estimate that `/sc:issue` reads, from GitHub (read-only) and from local session transcripts. The estimation root is `.dev/estimation` under the folder you run it in. Most people never run it.

| Subcommand | What it does | Options |
|---|---|---|
| `survey` | Surveys the owner's repositories for claim comments (read-only GitHub). | none |
| `acquire` | Acquires the raw pages of every in-scope repository (read-only GitHub). | none |
| `build-dataset` | Builds the dataset from the pending pages, then finalizes the snapshot. | none |
| `collect` | Copies the shadow records of claims into `<root>/shadow/`; never overwrites. | `--root DIRECTORY` (default `.dev/estimation`), `--checkout DIRECTORY` (another checkout to read, repeatable) |
| `rebuild FIRST_SNAPSHOT_ID` | Rebuilds that snapshot with the subsystem registry; no network. | `--rescan-transcripts` (scan the session transcripts again instead of reading the interval file of the first snapshot), `--projects DIRECTORY` (transcript folder, read only with `--rescan-transcripts`; default `$HOME/.claude/projects`) |
| `table FOLDER` | Writes `table.json` and `table-report.md` into the snapshot folder. | none |
| `build-table` | Writes the shipped reference table from a finalized snapshot. | `--snapshot DIRECTORY` and `--source-commit TEXT` (both required), `--out FILE` (default `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`), `--definitions FILE` (default `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`; its hash goes into the header), `--adopted-arm TEXT` (text for the header; default none) |

`build-table` defaults to writing inside a SuperClaude source checkout, so run it only there. Output and exit codes of the `estimate` verbs were not run for this page (they read GitHub and the owner's session transcripts): UNVERIFIED.
