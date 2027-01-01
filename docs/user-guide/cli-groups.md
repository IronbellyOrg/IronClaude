# The `superclaude` command groups

This page lists every `superclaude` command group in 6.5.0 (21 groups, the same 21 as in 6.4.1: `src/superclaude/cli/main.py` did not change between the tags; the page was last checked group by group against the `v6.4.1` tag, commit `34ce1fded`, and the `asks` section was updated for 6.5.0 from the source at the release-prep commit `52558486a`; `superclaude --version` prints `SuperClaude, version 6.5.0` on that commit), and the group `preflight`, added after 6.5.0, so the table below holds 22 names. For each it says what it is for, who it is for, and where it is documented. Since the `v6.1.0` tag it gained the groups `asks`, `contract`, `estimate` and `engine` (all four in `v6.4.0`), the group `coordinator-standing` (new in 6.4.1, the only group 6.4.1 adds), the command `sweep ledger` and the other items marked "new since 6.1.0" below. No 6.2.0 or 6.3.0 was tagged, so the step from `v6.1.0` goes straight to `v6.4.0`, and `v6.4.1` follows it. Every description comes from the command's own `--help` text; run `superclaude <group> --help` for the full list of options. The slash commands (`/sc:...`) are in the [commands reference](commands.md).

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
| `asks` (new since 6.1.0) | Operator only | Relay open worker asks to the coordinator, and remove the old ask-net Orca job. | [below](#superclaude-asks), [Orchestrator mode guide](orchestrator-mode.md#ask-relay) |
| `contract` (new since 6.1.0) | Operator only | Keep a worker's return contract before its worktree is removed. | [below](#superclaude-contract), [Orchestrator mode guide](orchestrator-mode.md#keeping-the-return-contract) |
| `engine` (new since 6.1.0) | Operator only | Run the periodic modules of the sweep engine and show their state (`engine tick`, `engine status`). | [below](#superclaude-engine), [Sweep Engine](../developer-guide/sweep-engine.md), [runbook](../developer-guide/sweep-engine-runbook.md) |
| `issue-watch` | Operator only | Poll GitHub for approved issues and start one Orca claim session each. | [below](#superclaude-issue-watch), [design](../designs/issue-watcher.md) |
| `issue-pipeline` | Operator only | Approval core for a coordinator-started plan-writing worker. | [below](#superclaude-issue-pipeline-and-superclaude-review) |
| `review` | Operator only (called by review skills) | Deterministic helpers for document review loops. | [below](#superclaude-issue-pipeline-and-superclaude-review), [review panel](../reference/review-panel-live7.md) |
| `estimate` (new since 6.1.0) | Operator only | Build and read the evidence behind the claim estimate. | [below](#superclaude-estimate) |
| `coordinator-standing` (new in 6.4.1) | Operator only | Decide which coordinator session is the standing one after a restart (`decide`, `begin-create`, `record`, `clear`, `owned`), and report or move forward the Coordinator checkout's branch (`branch-status`, `branch-update`). | [below](#superclaude-coordinator-standing), [interface page](../developer-guide/coordinator-standing-interface.md) |
| `preflight` (new since 6.5.0) | User | Checks that run before a command starts. `preflight troubleshoot` prints the problem type of a description for `/sc:troubleshoot` as one line of JSON. | [below](#superclaude-preflight) |

The groups `prd`, `cleanup-audit`, `cli-portify`, `roadmap`, `tasklist` and `sprint` were removed in 6.0.0. `superclaude <group>` now answers "No such command"; see the [6.0.0 release notes](../releases/v6.0.0.md#command-line-groups-and-their-flags) for the replacements.

`sweep`, `observe`, `issue-watch`, `issue-pipeline` and `review` are new since 5.0.0. `asks`, `contract`, `estimate` and `engine` are new since 6.1.0, and `coordinator-standing` is new in 6.4.1. `preflight` is new since 6.5.0.

## `superclaude sweep`

`sweep` has two subcommands: `run` and `ledger` (`ledger` is new since 6.1.0). `superclaude sweep run` collects, classifies and publishes one read-only report and prints one compact JSON object (`schema_version` 2, `report_path` and `summary`); `--json-version 1` prints the full one. It reads Orca Runs, the worktrees of the checkout and the Claude Code sessions in an activity window; it changes nothing in Orca, in git or in any worktree. The report is one dated file under `.dev/sweeps/`, with a JSON pair; in the default folder the full JSON object is also written into `latest.json` in place (the old content is first copied to `latest.json.bak`) and the sweep's own reports older than one hour are deleted. The same collect, classify and publish steps also run inside `superclaude engine tick` (the `sweep` module, every 300 seconds); see [`superclaude engine`](#superclaude-engine) and [Sweep Engine](../developer-guide/sweep-engine.md).

| Option | Meaning |
|--------|---------|
| `--run TEXT` | Orca Run id to read; repeat for several. Default: the Run bound to this terminal; with none bound, the Runs listed in the [Run ledger](run-ledger.md) (it stops only when no ledger exists). It leaves out Runs idle for more than 7 days unless one holds a live worktree, was just added by the hook or is a `COORD-` Run, and the report header says how many it left out. |
| `--window TEXT` | Activity window, `<N>h` or `<N>d`, at most `720h` or `30d`. Default `6h`. |
| `--root TEXT` | Checkout root. Default: found from the current folder. |
| `--output TEXT` | Report folder, `<root>/.dev/sweeps/` or below. Default `<root>/.dev/sweeps/`. |
| `--json-version [1\|2]` | Object printed on standard output: `2` (default) is compact, `1` is full. Standard output only; saved files stay version 1. |

`/sc:sweep` runs it once, reads the report and prints the session counts and the report path.

`superclaude sweep ledger` (new since 6.1.0) rebuilds the Run ledger that `sweep run` reads, or appends one Run to it. It makes read-only Orca calls and runs no model. Options: `--ledger TEXT` (ledger file; default is the `SUPERCLAUDE_RUN_LEDGER` environment variable, else `${XDG_STATE_HOME:-~/.local/state}/superclaude/run-ledger.json`), `--dry-run` (build and print, write nothing), `--json` (print one JSON object instead of the summary), `--accept-empty` (allow a ledger with 0 Runs; overrides that one guard only) and `--add TEXT` (append one Run id with no Orca call). On a failed or implausible build it leaves the old ledger as it was and exits 1; exit 3 means the ledger lock timed out. The schedule, the hook and the reset steps are in the [Run ledger guide](run-ledger.md).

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
| `--sweep-dir DIRECTORY` | Read `latest.json` (the sweep's current file) from this folder. Default: `.dev/sweeps` of the nearest parent folder, live only. New since 6.1.0. |
| `--sweep-max-age FLOAT` | Seconds after which the sweep file counts as stale. Default `1200` (20 minutes); must be greater than 0. New since 6.1.0. See [Keeping the sweep file fresh](observer.md#keeping-the-sweep-file-fresh). |

The observer polls Orca once every 15 seconds with at most 5 calls per read. The caps are per observer process, so several observers running at once multiply the load on Orca. With `--questions` it never runs `run-use` and never binds to a Run: start it from the terminal that already holds the Run. The question list is best effort: coverage is unknown and bursts of more than 100 rows between reads may be lost. With the question link on, the question text is shown on screen only (never in the record or the snapshot), `n` and `p` select a question and the Decision Desk shows the one linked session. Remote hosts (`--include-remote`) are not built; see issue [#604](https://github.com/IronbellyOrg/IronClaude/issues/604).

## `superclaude issue-watch`

Polls GitHub for approved issues and starts one Orca claim session for each. Run `once` from a timer. The configuration file defaults to `~/.config/superclaude/issue-watch.json` (`--config PATH` on every single-repository subcommand: `check-config`, `init-state`, `once`, `reset`, `slo` and `status`; `run-all` takes `--config-dir` and `--state-dir` instead). With `approver_roles` set to `"on"`, a launch account that holds the maintain or admin role approves; set `approval_launch_account_allowed` to `false` in the configuration to stop that (it defaults to `true`; both keys are new since 6.1.0). With `approver_roles` off (the default) nobody approves by role. Before the first launch of an issue the watcher makes the Orca operation id itself, saves it in the pending entry and sends it as `--retry-launch <id>`; a launch that the host refuses locally or answers with a different id is recorded as unknown (`replay_refused_locally`, `operation_id_mismatch`).

| Subcommand | What it does |
|------------|--------------|
| `check-config` | Validates the configuration, the worktree and any approvers list (a local file; or, with `approver_roles` off, the retired `approvers_source` list read once from the IronClaude repo on GitHub); writes nothing. With `approver_roles` on a config needs no list: one with no list prints `approvers: maintain and admin role holders only`, and a retired `approvers_source` still named there is ignored with a note. `--roles` (new since 6.1.0) also reads the repository roster from GitHub and reports who gains or loses authority. |
| `init-state` | Creates the state directory, store and lock; refuses if a store exists. |
| `once` | Runs one poll cycle and exits with its code. `--dry-run` reads and decides but writes no store and never calls Orca. |
| `status` | Reports health, counts, stale entries and retry commands (read-only). It also prints the newest discovery count (`last discovery:`, with a warning at 80 or more issues) and the skip decisions in the audit tail per reason (`skips in audit tail:`), each with an evidence word (`complete`, `limited`, `partial`, `missing` or `error`). `--json` prints JSON and adds `last_discovery` and `skip_counts`. |
| `reset` | Forfeits the launch guarantee of one issue (`reset ISSUE --forfeit-guarantee`, only for an abandoned or unknown issue) or clears the rate limit (`reset --rate-limit`). Never both, never neither. |
| `slo` (new since 6.1.0) | Reports the four service-level numbers over every audit file (read-only). `--json` prints JSON. Exit `0` whenever the report could be computed (it is a report, not an alert), `2` for an invalid configuration, `6` for an unreadable or missing store. |
| `run-all` (new since 6.1.0) | Runs one sweep over every Orca repository: one `once` child per enabled repository. `--dry-run` lists the repositories and the decision for each, takes no lock and writes or starts nothing. Other options: `--config-dir PATH` (holds `issue-watch-defaults.json` and `issue-watch.d/`; default `~/.config/superclaude`), `--state-dir PATH` (loop lock, rotation file and account rate wait; default `~/.local/state/superclaude`), `--worktrees-dir PATH` (holds `<repo>/Coordinator` for each repository; the default is the fixed path `/home/coder/workspaces/worktrees`, so pass your own on any other host), `--orca TEXT` and `--superclaude TEXT` (absolute paths, for a timer that has no `PATH`). |

**Which projects are served, and what stops them.** Only repositories of `IronbellyOrg` and `IronbellyGroup` are served. A configuration that `run-all` generates has no approvers list: `approver_roles` is `"on"`, and the people with the maintain or admin role approve. The only `approvers_source` still accepted is the retired list in the IronClaude repository; any other is `config_invalid`. Before `run-all` switches a new project on, its first run has an `approvers` step that fails when nobody can be shown to be able to approve. `check-config` warns `approver_is_launch_account (role)` when, on a configuration with no list, the account in `owner_account_id` can approve through its own role. On a configuration with no list, a cycle that cannot read the role list looks for no issue and ends with exit 3 (`approvers_unreadable`), or exit 5 for a rate limit. A sweep that skips a refused configuration ends `sweep: unhealthy (a config was refused)`, exit 1.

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

- `issue-pipeline` is the approval core for a coordinator-started plan-writing worker. In 6.4.0 it has 19 subcommands and one subgroup. The ten that `v6.0.0` and the `v6.1.0` tag already have are `init`, `adopt-create`, `adopt-mark`, `check-approval`, `plan-hash`, `record-create`, `record-mark`, `record-show`, `release-worker` and `stage-status`. The additions since `v6.1.0`, each described by its own `--help`, are:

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
- `review combo-eval` compares single models and parallel model combinations at reviewing specifications and task plans (`freeze`, `preflight`, `run`, `check-keys`, `score`). `preflight`, `run`, `check-keys` and `score` call models; `score --replies-only` does not. One study's table and the commands to rerun it are in [model-combination-results.md](../reference/model-combination-results.md).
- `review` holds deterministic helpers for document review loops. Its subcommands are `cluster`, `combo-eval`, `decide`, `fixcheck`, `grader-eval`, `ledger`, `manifest`, `merge`, `panel`, `safety-scan`, `telemetry` and `verify-citations`. The reviewer panel it resolves is described in [review-panel-live7.md](../reference/review-panel-live7.md), as are the [grader commands](../reference/review-panel-live7.md#graders) (`review panel grader` and `aggregate`) and the rule for [seating models in tests and evals](../reference/review-panel-live7.md#seating-models-in-tests-and-evals). `review merge` caps a review loop at 4 reviews by default (`--cap`, default 4; `--round` takes 1 to 4, and a round past the cap is refused); until 6.4.0 the default cap was 3. `review merge` takes exactly one of `--doc FILE` (one document) and `--files LIST` (several files, one `path<TAB>content file` line each, written to a `review-ledger/2` ledger). `review ledger revise` takes `--old` and `--new` for one document, or `--old-files` and `--new-files` for several (`-` as the content file means deleted). The rules are in [review-panel-callers.md](../reference/review-panel-callers.md#review-ledger-for-several-files).

## `superclaude coordinator-standing`

New in 6.4.1. Operator only, interface version 1. After a workspace restart it answers for one project: which Claude session is the standing coordinator, and may a script create one? The five commands for that question read files and write only their own small state files (by default in `~/.aidev/coordinator-ensure`, option `--state-dir`). Two more commands, `branch-status` and `branch-update`, look at the branch of a Coordinator checkout; they run git in that checkout and are described in their rows below. No command of the group launches a session, resumes a session by id or closes a tab. The calling script and the exact output are in the [interface page](../developer-guide/coordinator-standing-interface.md).

| Subcommand | What it does | Main options |
|---|---|---|
| `decide` | Prints one JSON object (schema `coordinator-standing/1`) whose `answer` is `keep`, `wait`, `ambiguous`, `unknown` or `create`. It exits `0` for every answer, `unknown` included. `create` is the only answer that lets the script launch a session, and only after `begin-create` exits `0`. | `--repo` (required), `--worktree-path`, `--worktree-id`, `--worktree-missing`, `--terminals-json`, `--worktrees-json`, `--state-dir`, `--tab-records-dir`, `--projects-dir` |
| `begin-create` | Writes the creation marker. Exit `0` when this call wrote it, `4` when it already exists. A failed launch keeps the marker spent. | `--repo` (required), `--state-dir` |
| `record` | Names the standing coordinator session; a person runs it, for example before a restart. It refuses (exit `2`) a session id with no saved conversation for the Coordinator folder unless `--force` is given. | `--repo`, `--session` (both required), `--force`, `--worktree-path`, `--state-dir`, `--projects-dir` |
| `clear` | Removes the record (`--record`), the marker (`--marker`), or both when both are named; with neither it is a usage error. After you have looked at a spent marker, `clear --marker` allows one more automatic creation. | `--repo` (required), `--record`, `--marker`, `--state-dir` |
| `owned` | Read-only report of which worktrees of the project have a worker under the Run (`under_run` and `not_under_run`). It never gates `decide`; a failed Orca read exits `3` with a message. | `--repo` (required) |
| `branch-status` | Prints one JSON object (schema `coordinator-branch/1`) that reports whether a Coordinator checkout holds every commit of a named target branch of `origin`: its `state` is `contains-target`, `fast-forward-possible`, `diverged`, `wrong-branch`, `not-a-checkout` or `fetch-failed`, with the `behind` and `ahead` counts. Unless `--no-fetch` is given it fetches the target from `origin`; it moves no branch and changes no working file. Nothing calls it yet, because two owner questions are open. | `--worktree-path`, `--target` (both required), `--no-fetch` |
| `branch-update` | Moves the `Coordinator` branch of the checkout forward to the target and prints the same object with `updated`, `reason`, `from`, `to`, `starts` and `engine_root` added. It only moves the branch forward and never makes a merge commit: a diverged branch, a wrong branch, a busy engine lock or local work that git would overwrite ends with `"updated": false` and a reason, and the checkout stays as it was. While it moves the branch it holds the engine tick lock of the `--engine-root` folder and the run-ledger lock. After a move it checks in a new process, with the `--python` interpreter, that superclaude still loads (`starts`). Exit `6` means the branch was moved but that start check failed, or the update was interrupted; both need a person. Nothing calls it yet, because two owner questions are open (what "follow master" means, and whether an update may change code that scheduled jobs run). | `--worktree-path`, `--target`, `--engine-root` (all three required), `--no-fetch`, `--python`, `--state-home`, `--ledger` |

Exit codes of the group, from the module text: `0` an answer was printed, `2` usage error or refused argument, `3` internal error or state folder not writable, `4` `begin-create` found the marker already spent, `5` a person-run command found the script's lock busy (`record` and `clear` take the same lock as the cron script), `6` `branch-update` moved the branch but the engine start check failed, or the update was interrupted. The behaviour against a live Orca and a real Coder script was not run for this page: UNVERIFIED.

## `superclaude asks`

New since 6.1.0. Operator only. It relays the questions that worker terminals leave open (the engine tick runs the same relay on its own, with no paid session), and removes the old recurring Orca job if one is left. The `v6.4.0` tag still had a subcommand `install-net` that created that job; 6.4.1 removed it and added `retire-net`, so a script that called `asks install-net` now gets "No such command". What the relay is and how it reaches the coordinator is in the [Ask relay](orchestrator-mode.md#ask-relay) section of the Orchestrator mode guide.

| Subcommand | What it does | Options |
|---|---|---|
| `relay` | Scans the sweep for open asks. `--check` is a manual precheck; `--send` relays each unrelayed ask once. Pass one of the two, or it is a usage error. | `--check`, `--send`, `--ledger TEXT` (ask ledger file), `--run TEXT` (Orca Run id to scan and send to. Default: the Run bound to this terminal, else the one Run whose objective starts with `COORD-<repo>` (the repo name from the origin remote); with none or several, nothing is sent) |
| `retire-net` | Removes the old recurring Orca automation (`ironclaude-ask-net`) if it is still listed. Safe to run again. Run it only after the engine build that holds the relay is installed and `engine status` shows `asks` with a recent complete scan. | `--dry-run` (list what it would remove, remove nothing) |
| `net-status` | Says whether an old job is still listed, whether it is enabled, and when the last complete scan was. | none |
| `check` | New in 6.5.0. Checks that a question for a person is written as one ask block (the `DECISION NEEDED:` form of the output style). It reads the text from standard input and prints one JSON line with `result`, `findings`, `first_line`, `blocks` and `refusal`; it exits `0` whenever the check completed or could not run (`result` is then `unavailable`) and `2` on a usage error. The `ask-format-check.sh` hook runs it; you rarely call it yourself. | `--stdin` (required), `--source` (required: `stop`, `subagent-stop`, `bash`, `ask-user`, `write` or `edit`; the first three read raw text, the last three read the tool input JSON) |
| `repair` | Operator repair of a damaged decision-ledger source file (issue 989). Takes `SOURCE` (the `.dev/decisions/<worktree>.jsonl` file) and `EVIDENCE_DIR`. It keeps a private copy of the original bytes in `EVIDENCE_DIR`, rewrites the source to the lines before the first damaged one, puts the later valid lines back with their old event ids, and appends a `repaired` line. Nothing runs it automatically. | the two arguments only |
| `retire-copy` | Copies a worktree's decision-ledger sources to their mirrors in the Coordinator checkout and says whether they are equal (issue 989). `scripts/worktree_cleanup.py` runs it before it removes a worktree, so a worktree whose source and mirror differ is never removed. Takes `WORKTREE` (an absolute path). | `--annotate` (after the removal: write one `source_retired` line per still-open ask of that worktree to `Coordinator.jsonl`, once each) |
| `halt-code` | Prints one JSON line with a code (`h-` and 8 hex digits) for each halted `/sc:implement` task, made from the run ledger alone (issue 1323). The question that asks the owner for a Ruling shows it in its `reply:` line. It writes nothing. Exit `0`; `2` with `reason` `not_halted` or `bad_request`; `3` when the ledger cannot be read. | `--ledger PATH` (the halted run's `progress.md`), `--task ID` (repeatable) |
| `verify-relay` | Checks a relayed Ruling before a worker records it (issue 1323): the named message in the Coordinator checkout's saved conversation is marked as a person's, every non-blank line of it is `accept <task> <code> <scope>`, which is a `reply:` line the coordinator showed without the `reply:` word, with one line for the current stop of each checked task (another line passes only if the coordinator also showed it, and no line may stand twice), and the quote equals the whole message. It prints one JSON line; on success `what` is the piece to copy into the Ruling line. It writes nothing and starts only read-only git calls. It does not authenticate a person, and does not stop a program of the same system user. Run it from a checkout of the project. Exit `0` proven, `2` refused, `3` could not tell. | `--session ID`, `--record UUID`, `--ledger PATH`, `--task ID` (repeatable), `--quote-file PATH` |
| `outstanding` | Prints the decisions the owner has not made yet (issue 989): one line per open question, oldest first, with its options, after a first line `scan: <time of the last complete scan> <coverage labels>`. With no option it always prints the current list, or `No outstanding decisions.`, and never reads or writes the last-shown state. | `--if-changed` (print the list only when it changed since the last time it was printed for this Coordinator checkout, else one line `outstanding: unchanged <8 hex>`; an empty list that just became empty, or is empty on the first run, prints `outstanding: empty <8 hex>`; it takes no other option), `--json` (print the `decisions-view/1` read model), `--all` (with `--json`: add answered and withdrawn entries), `--with-decide` (with `--json`: add the Decide results of open entries) |
| `create-ledger` | Creates the empty Coordinator ledger `.dev/decisions/Coordinator.jsonl` and its creation marker once (issue 1558). Workspace setup is meant to call it when it creates a Coordinator checkout; it is safe to run again. It prints one JSON object with a `status` (`created`, `exists` or `marked`), the `ledger` path and the `marker` path, and exits `0`. Run it in the Coordinator checkout, else it exits `2` `not_coordinator_checkout`. A ledger that was created and then deleted is never recreated: the command exits `3` `missing_source`, and `detail` of that failure line is the path of the creation marker. A `Coordinator.jsonl` that is a directory or another special file exits `3` `not_a_regular_file` (its path is `detail`) and nothing is written. It takes no option. | none |
| `answer` | Records the owner's words from the coordinator's chat as the one closing line of a decision (issue 989). Takes `TARGET` (a short code such as `q-ab12cd`, or an ask id). The answer text is never an argument: the command reads the record `--record` from the coordinator's own transcript `--transcript` and appends `answered` (or `withdrawn`, or `corrected`) to `Coordinator.jsonl`. Run it in the Coordinator checkout. | `--channel chat` (required; `relay` exits 2 `relay_deferred`, `dashboard` exits 2 `dashboard_not_released`), `--transcript PATH`, `--record UUID`, `--withdraw` (record a withdrawal), `--corrects EVENT_ID` (correct an earlier closing line; it excludes `--withdraw`) |
| `decided` | Records one Decide recommendation for a decision as a `decided` line in `Coordinator.jsonl` (issue 989). Takes `ASK_ID` (the full ask id). It is only an annotation: it never closes the decision, never changes the owner's time to answer and never changes the `outstanding --if-changed` list or its stored fingerprint, so it may arrive after the owner has answered. The same pipeline, config and attempt again adds nothing; the same attempt with a different body is refused, and the ledger writer then records one `flagged` line `event_conflict` for the ask (a flag is shown like any other). A value you leave out is stored as null, never zero. `outstanding --json` shows the result of an open decision only with `--with-decide`, and always for an answered one; plain `outstanding` never shows it. | `--pipeline quick\|standard\|deep` (required), `--config NAME` (required), `--attempt ID` (required), `--answer-file PATH` (the recommendation text, a regular file of at most 262144 bytes of UTF-8; never printed), `--status succeeded\|failed\|cancelled\|timed_out`, `--tokens N`, `--seconds S`, `--result-ref PATH` |

Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. When no Run can be chosen (none is bound and there are zero or several `COORD-<repo>` Runs, or the binding could not be read), `relay --check` prints the reason on standard error and exits `0`, and `relay --send` prints a JSON summary with `scan` set to `failed` and a `reason`, and exits `1`. The precheck gives its sweep child the smaller of 110 seconds and what is left of a 90 second budget (never less than 30 seconds); `--send` keeps 110 seconds. A scan closes only the ledger rows of the Claude project folders it could see, and an ask whose session was left out of ask coverage (a transcript that was cut, is idle past the window and joins no Orca worker) is resolved as `coverage_excluded`, which is not an answer. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. `repair` and `retire-copy` print one JSON object with a `status` and a `reason` token. `repair` exits `0` when it repaired the source, `2` when it refused and changed nothing (the source is not damaged or does not exist, holds a line of a newer format, or is a symlink; the exit code is the refusal's, not a usage error), and `3` when it failed (an evidence directory that cannot be written, a lock held past ten seconds, or an error after the source was replaced, in which case `changed` is `true` and `evidence_copy` names the file that holds the original bytes). `retire-copy` exits `0` when every source of the worktree equals its mirror (every byte through the source's last line feed; an unfinished last line is neither copied nor compared) or the worktree has no source, `2` when a source and its mirror differ, and `3` when it could not tell (no single Coordinator checkout, a busy lock, an I/O error). `outstanding --if-changed` exits `0` in three cases only: it printed a changed nonempty list (and then stored its fingerprint), it printed `outstanding: unchanged <8 hex>`, or it printed `outstanding: empty <8 hex>` (and stored it). Every other outcome exits `3` and prints one line `outstanding: failed <reason>`, where the reason is `exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source` (a registered source that cannot be read, or a `Coordinator.jsonl` that existed and was deleted; a `Coordinator.jsonl` that was never created reads as an empty ledger), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` or `state_write_failed` (a failed write of the stored fingerprint, also after the list was printed). A damaged source never advances the stored fingerprint. Run `asks create-ledger` once in each existing Coordinator checkout so that a ledger written before this change gets its creation marker (the status is then `marked`). A Coordinator append whose creation marker cannot be written (for example a full or read-only state folder) still succeeds, and a later append writes the marker; until then, deleting that ledger reads as empty, not `missing_source`. `asks create-ledger` closes that window only before a deletion: it reports `marked` (or exits `3` `io_error` while the state folder still cannot be written), but after a deletion it creates a new empty ledger (status `created`) and the loss goes unseen. If the Coordinator checkout was recreated at the same path and the command reports `missing_source`, delete the marker file named in `detail` of that line. Without `--if-changed`, `outstanding` uses the same exit `3` on any failure; on damage it first prints `ledger damaged: <n> unreadable lines in <path>`, then the list built from the readable lines. Exit `1` is never produced on purpose, and a process killed by a signal prints no sentinel. `answer` prints one JSON object with a `status` and a `reason` token and exits `0` when it applied the line or the same line was already there, `2` when it refused and wrote nothing (or only a `flagged` line, for `hash_mismatch`, `context_request` and `event_conflict`), and `3` when it failed (a busy lock, a damaged or missing source that hides the question or the open entries, no single Coordinator checkout). `decided` prints one JSON object with a `status` and a `reason` token too and exits `0` when it applied the line or the same line was already there, `2` when it refused and wrote no `decided` line (an `event_conflict` leaves the one `flagged` line described above; `unmatched` for an ask id the ledger does not hold, `answer_file_invalid`, `event_conflict`, `oversized`; a usage error such as a missing `--pipeline` also exits `2`), and `3` when it failed (the same tokens as `answer`). The tokens are listed in [Exit tokens of the commands](../reference/decision-ledger.md#exit-tokens-of-the-commands). The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.

## `superclaude contract`

New since 6.1.0. Operator only. It has one subcommand, `keep`, which copies a worker's return contract and a receipt into `.dev/run-contracts/<dispatch id>/` so the sweep can still read the contract after the worker's worktree is removed. Only the coordinator writes a kept copy; the sweep stays read-only. The step in the coordinator's routine is in [Keeping the return contract](orchestrator-mode.md#keeping-the-return-contract).

| Option | Meaning |
|---|---|
| `--dispatch TEXT` | Orca dispatch id (`ctx_` plus 12 hex digits). |
| `--run TEXT` | Orca Run id (`run_` plus 12 hex digits). |
| `--from TEXT` | Absolute path of the worker's `return-contract.yaml`, built from the brief. |
| `--root TEXT` | The coordinator's checkout. Always pass it: the default walks up to the first `.git`, which is a file inside a child worktree. |
| `--task TEXT` | Orca task id, recorded in the receipt (optional). |
| `--check` | Read-only gate: exit `0` only when the kept copy and its receipt are sound. Run it before removing the worktree. A pass is necessary and not sufficient for the sweep to accept the copy. It takes only `--dispatch` and `--root`. |

Keeping a contract needs `--dispatch`, `--run` and `--from`; a missing one is a usage error. Exit codes, read from `contract.py`: `2` for a missing or misused option (for example `--check` with `--run`), `1` for a refusal (`contract keep refused: <reason>`) or a failed `--check` (`contract keep --check failed: <reason>`), `0` otherwise; `--check` prints `ok` when the kept copy is sound. Not run against a live checkout: UNVERIFIED.

## `superclaude engine`

New since 6.1.0. Operator only. It runs the periodic modules of the sweep engine and shows their state. It is meant to be started by a person's cron line, once a minute; nothing in the package installs that line (the cron line and the host results are in the [Sweep Engine runbook](../developer-guide/sweep-engine-runbook.md), and the design is in [Sweep Engine](../developer-guide/sweep-engine.md)). Most people never run it.

| Subcommand | What it does | Options |
|---|---|---|
| `tick` | Runs every due module once and prints one JSON object. | `--root DIRECTORY` (required; the checkout to scan; it must exist), `--module TEXT` (run only this tick module) |
| `status` | Shows each module's trigger, cadence, last record and health. Writes nothing and takes no lock. | `--root DIRECTORY` (default: the current folder), `--json` (print one JSON object) |

**The modules.** `engine status` lists three, from the registry in `engine/registry.py`:

| Module | Trigger | Cadence | What it does |
|---|---|---|---|
| `sweep` | `engine-tick` | 300 seconds (time limit 100 seconds) | The same collect, classify and publish steps as [`sweep run`](#superclaude-sweep): it writes the dated report and `latest.json`. |
| `asks` | `orca-automation` | 300 seconds (time limit 120 seconds) | The ask precheck (`asks relay --check`). It is started by its Orca automation, never by the tick, so `engine tick` leaves it alone. |
| `coord_watch` | `engine-tick` | runs in each tick where `sweep` ran (it needs `sweep`; time limit 60 seconds) | The change watcher. It reads the sweep scan in process and compares it with the last state it delivered. When something changed, it sends one `[SWEEP-CHANGE]` wake (an Orca `status` message, sent `--from coord-watch`; outstanding decisions are shown by `superclaude asks outstanding --if-changed`, never by a wake) to the one Run whose objective starts with `COORD-<RepoName>`. Its own state is `watch.json` in the module's state folder. |

**`engine tick`.**

- It takes a non-waiting lock. A tick that finds the lock held prints `status` `skipped_overlap` and exits `0`; a tick with nothing due prints `nothing_due` and starts no worker; otherwise it starts one worker, in its own process group, runs the due modules in it and prints `ran`.
- The object holds `schema_version`, `status`, `root` and `modules`: for each module that ran, its `name`, `status`, `reason_code` and `duration_s`. A tick is stopped at 300 seconds.
- `--module NAME` runs that module and the modules it needs, so `--module coord_watch` also runs `sweep`, and `--module sweep` runs `sweep` alone. A name that is not a registered engine-tick module, such as `asks`, is a usage error (exit `2`).
- Exit codes: `0` also when a module's own attempt failed (so cron does not mail on every failed attempt); `2` for a usage error; `1` only when the controller itself fails, with the exception class on standard error.

**The root rules.** The worker starts in `/`, never in the checkout, under `python -I`, and with a cleaned environment: `PATH` entries, an `ORCA_CLI_COMMAND` path and the dynamic-loader variables that lie inside the checkout are dropped, other paths are made absolute, and `NODE_OPTIONS` is removed. Cron has no `PATH`, so a cron line names the Orca CLI in `ORCA_CLI_COMMAND`. `engine tick` exits `1` with one fixed word on standard error when `/` cannot be trusted: `root_holds_cwd` (the `--root` is `/` itself), `cwd_not_owned` (`/` is owned by neither root nor the user running the tick) or `cwd_group_or_other_writable` (`/` can be written by its group or others). A tick that has no Orca identity (cron gives it none) reads the Run ids from the [Run ledger](run-ledger.md) instead of asking Orca for a bound Run, so keep the ledger job running.

**The quiet tick.** When the sweep scan has the same fingerprint as the last published report pair and that pair is younger than 1800 seconds, the `sweep` module publishes no new report pair. It rewrites `latest.json` to name the newest pair, and the engine's cleanup keeps the newest pair whatever its age.

**`engine status`.** For each module it prints `trigger` and `cadence_s`. For the `engine-tick` modules it also prints health and the last record (`status` and `reason_code`). A module is unhealthy when it has no record, or when its last complete scan is absent or older than 600 seconds. The `asks` module keeps no engine record, so it prints no health. Real output on a checkout that no tick has ever run on (this is what a new checkout shows):

```text
$ superclaude engine status --root <checkout>
sweep: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)
asks: trigger=orca-automation cadence_s=300
coord_watch: trigger=engine-tick cadence_s=300 UNHEALTHY (no state file)
```

`engine status --json` prints the same facts as one object with `schema_version`, `root`, `checked_at` and a `modules` list. A missing checkout folder is refused with exit `2` and a usage message by both `engine status` and `engine tick`; an unknown `--module` name is refused the same way, but only by `engine tick` (`engine status` has no `--module` option; `engine/cli.py:38-55,111-118`). `engine tick` itself was not run for this page, because it can send a real wake to a Run: its output and its exit codes are read from `engine/cli.py` and `engine/worker.py` (UNVERIFIED against a live Orca).

## `superclaude estimate`

New since 6.1.0. Operator only: it builds the evidence table behind the claim estimate that `/sc:issue` reads, from GitHub (read-only) and from local session transcripts. The estimation root is `.dev/estimation` under the folder you run it in. Most people never run it.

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

## `superclaude preflight`

`preflight` asks Jev, a small decision model run by TypeSafe, which kind of problem a description is, so that `/sc:troubleshoot` can start with a type. In the [issue 611 comparison](https://github.com/IronbellyOrg/IronClaude/issues/611#issuecomment-7388192555), Jev beat the keyword list that troubleshoot uses.

This path is **not yet confirmed live**. No live call to Jev has been made with this command, and its hook has never run in the app. Treat it as unproven until one typed run that the owner approved first records an answered or abstained result in a real audit header.

```
superclaude preflight troubleshoot "<description>" [--type TYPE]
superclaude preflight troubleshoot --hook
```

Without `--hook`, the command prints one line of JSON with ten keys (`status`, `type`, `candidate`, `probability`, `fit_probability`, `abstain`, `use_keyword_list`, `reason`, `audit`, `sent`). It exits 1 when the status is `error` and 0 for every other status. Wrong usage prints no JSON and exits 2. The `--hook` form is for the app's hook. It takes no description and no `--type`, and it prints a reply for the app when there is one.

### What is sent, to whom, and by which callers

When a description is sent, it goes to TypeSafe through the company gateway, whose address is `JEV_API_URL`. The request body holds the description, a model name and two fixed questions.

- **A typed `/sc:troubleshoot`:** a hook passes on the text after the command, trimmed and otherwise unchanged, so other flags, quotes and paths are included. The preflight opens no file that the text names. Nothing is sent when the text holds `--type`, `--no-mcp` or `--unattended` as a separate word (`--type=...` counts too).
- **Anyone who runs `superclaude preflight troubleshoot "<description>"`:** the description is sent only if it passes the text, address and key checks below. With the `--type` option nothing is sent. The typed run's check for flag words is not made here.
- **An agent's Skill-tool run of `/sc:troubleshoot`:** the hook is for typed commands only, so this run has no preflight result. Without a `--type` it uses the keyword list.

There is no limit for public repositories or private content: the preflight does not check whether a repository or a text is private. Each typed run whose text and settings pass the checks sends one request, with no retry. Count on one paid call for each such run.

### Settings and how to turn it off

The address and key come from `JEV_API_URL` and `JEV_API_KEY` in the environment. `TYPESAFE_API_KEY` is not read. To turn the feature off, leave `JEV_API_KEY` unset, which `superclaude install` never sets. That also stops the Jev trial of the issue command, which uses the same key. Removing the hook entry from your settings is not an off switch, because the next install adds it back.

Use an `https` address in `JEV_API_URL` whenever the gateway offers it. The preflight also accepts a plain `http` address when its host is an IP address of this machine or of a private network. With an `http` address on a private network, the access key and the typed text travel unencrypted, and anyone who can watch that network could read them.

### The secret check

When this check holds a text, nothing is sent. In a typed run the keyword list is then used. The two lists are the check's own words.

Held:

- Any of these, ignoring case: `password`, `passwd`, `passphrase`, `secret`, `credential`, `api key`, `access key` or `private key` (apart, joined, or with `_` or `-`), `authorization` not followed by a letter, `bearer`, `cookie`, and `_token`, `_pass`, `_pwd` or `_auth` not followed by a letter.
- An address written `://:`, then a password that holds no white space and does not start with `@`, then `@`.
- `-u`, a short-flag group of letters and digits ending in `u` (such as `-su` or `-4su`) or `--user`, not right after a letter, digit, `_` or `-`, followed by `name:password` (after `-u` or the group spaces, tabs, `=` or nothing; after `--user` spaces, tabs or `=`), where the name has at least one character and holds no white space or colon, and the password has at least one character and does not start with white space.
- An XML element with at most 200 characters before `pass` inside its opening tag and no `>` among them, at most 200 characters after it with no `/>` or `<` among them, `pass` not followed by a letter, holding at most 2,000 characters of text with no `<` (the closing `]]>` of a CDATA value counts among them) and a closing tag.
- `Basic` not right after a letter, digit or `_`, then spaces or tabs, then at least 8 base64 characters (a login of six bytes or more) that decode as UTF-8 to text holding a colon.
- An `AccountKey=` style setting: `account key`, `access key` or `private key` joined or with `_` or `-`, then an optional quote, any spaces or tabs, and `=` or `:`.
- Whatever the repository's three existing checks report: the handoff redactor, the evidence masker and the issue comment scan.

Known misses:

- `log in as admin with <word>`
- `the pass <word>`
- `token <word>`
- `pass: <word>`
- `"pass": "<word>"`
- `DBPASS=<word>`
- `--pass <word>`
- `--token <word>`
- `<token><word></token>`
- `<pwd><word></pwd>`
- A name field `token` with a value field.
- `mysql -p<word>`
- A `Basic` value that does not decode.
- `https://<word>@host`
- An address password that holds a space or starts with `@`.
- A `-u` login whose name holds a space, whose password starts with one, or that stands on the line after the flag.
- A `-u` login with an empty user name where the colon comes straight after the flag or after spaces or tabs.
- A `--user` login with an empty user name where the colon comes straight after `--user=` or after `--user` and spaces or tabs.
- A `-u` or `--user` login with an empty password where white space or nothing follows the colon.
- An XML element with more than 200 characters before or after `pass` inside its tag, or with a `>` inside an attribute before `pass`, or with `/>` or `<` inside an attribute after `pass`.
- An element value (a CDATA value included) whose first character other than white space is `<`, or whose first `<` does not begin `</`.
- A CDATA value that starts with white space.
- A `Basic` value on the line after the word, a `Basic` login under six bytes or one in a character set other than UTF-8.
- The check holds only what the first list says, and any other secret is sent.

Held or not, the typed text is still recorded. The app keeps it in its transcript. Troubleshoot itself copies all or part of the description into its header `issue:` line, the folder name, the report and the evidence card, and can send part of it to code search and, in Tier 2, web search. The preflight causes none of this and does not screen it. Running the command yourself can also leave the description in your shell history, or in the transcript when an agent runs it.

### Statuses and reasons

Read each row from the reason to its meaning. The first check that stops a run gives the reason, so a text or an address can have other problems that the result does not name.

In the `sent` column, `no` means no request was started, `yes` means the address answered, and `unknown` means a request may have started and nothing shows whether it arrived.

| Status | Reason | What it tells you | `sent` |
|--------|--------|-------------------|--------|
| `answered` | none | Jev's answer to "does any type fit?" is above 0.7, and `type` holds its choice | `yes` |
| `abstained` | `unsure` | That answer is above 0.3 and at most 0.7, and `type` is empty | `yes` |
| `abstained` | `none_fit` | That answer is 0.3 or lower, and `type` is empty | `yes` |
| `overridden` | none | The command was given `--type`, and `type` holds it | `no` |
| `fallback` | `type_given` | Hook only: the typed text holds `--type` | `no` |
| `fallback` | `no_mcp` | Hook only: the typed text holds `--no-mcp` | `no` |
| `fallback` | `unattended` | Hook only: the typed text holds `--unattended` | `no` |
| `fallback` | `no_description` | The text is empty or blank | `no` |
| `fallback` | `too_long` | The text is over 2,000 characters, or the hook input is over 1,048,576 bytes | `no` |
| `fallback` | `secret_like` | The secret check held the text | `no` |
| `fallback` | `no_key` | `JEV_API_URL` or `JEV_API_KEY` is missing or empty | `no` |
| `fallback` | `unsafe_address` | The preflight will not send the key to the address in `JEV_API_URL`. Use a plain `https://<host>/<path>` address with no login in it | `no` |
| `error` | `timeout` | The request did not finish in time | `unknown` |
| `error` | `connection_failed` | The request failed in a way that no other row names, for example a refused connection | `unknown` |
| `error` | `http_<code>` | The answer had an HTTP status outside 200 to 299, for example a redirect | `yes` |
| `error` | `connection_lost` | The reply looks cut off | `yes` |
| `error` | `bad_reply` | A reply arrived but could not be used, for example because it was too large | `yes` |
| `error` | `internal` | The preflight itself had a fault, for example a damaged question file | `no` or `unknown` |

Troubleshoot sets the type by the first rule that matches:

1. A `--type` you gave is used.
2. An `answered` result gives its type.
3. An `abstained` result leaves the type unset.
4. In every other case, a missing result included, the keyword list is used.

The `type:` line of the audit header says where the type came from.
