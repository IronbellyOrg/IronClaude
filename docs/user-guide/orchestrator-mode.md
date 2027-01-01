# Orchestrator Mode Guide: Coordinator, Workers, Sweep and Closeout

Orchestrator mode is how one person supervises many AI sessions without entering each one. One session, the **coordinator**, plans the work and hands each unit to a **worker** through Orca. The person watches from the [observer dashboard](observer.md) and from a dated sweep report, and closes finished work with `/sc:closeout`.

This guide covers what each piece does and how to use it. The rules the coordinator and workers follow are in `~/.claude/WORKER-CONTRACT.md` (installed from `src/superclaude/core/WORKER-CONTRACT.md`); the routing guide is [How We Work](how-we-work.md). The design of the sweep is in `docs/designs/orchestrator-mode.md`.

## The pieces

| Piece | Who uses it | What it does | Writes anything? |
|---|---|---|---|
| Coordinator session | A person opens it, or a script starts it | Plans the work, creates one Orca Task per unit, starts one worker per Task, reads each worker's report, does every push, PR, merge and comment | Yes: outward actions are the coordinator's, except the governed Full Submit agent's own scoped commit, push and pull request (never a merge); the coordinator still needs the person's go for its own push or merge |
| Worker session | Orca starts it for a Task | Runs one IronClaude command and reports with a contract file and a `worker_done` message | Its own report directory, plus any project files its command is allowed to edit (for example `/sc:implement`, or the auto-fix list of `/sc:cleanup`); a local commit only when the brief grants it |
| `superclaude observe` | You | Read-only dashboard of the workers and the coordinator's questions | Only the record and snapshot files you ask for |
| `/sc:sweep` (`superclaude sweep run`) | The coordinator or you | One read-only report on a Run, its worktrees and sessions | One dated report file (and, in the default folder, `latest.json` and its backup `latest.json.bak`; it removes its own reports older than one hour; the engine tick runs the same steps, see [`superclaude engine`](cli-groups.md#superclaude-engine)) |
| `superclaude asks` (new since 6.1.0) | The coordinator, or the engine tick (no paid session) | Relays the questions worker terminals leave open, and removes the old Orca job if one is left (see [Ask relay](#ask-relay)) | The ask ledger file, one status message per ask to the Run, and the time of the last complete scan in the Run ledger; `retire-net` removes the old Orca job |
| `superclaude contract keep` (new since 6.1.0) | The coordinator | Keeps a worker's return contract before its worktree is removed (see [Keeping the return contract](#keeping-the-return-contract)) | `<root>/.dev/run-contracts/<dispatch id>/` |
| `/sc:closeout` | The coordinator or you | Settles a pull request that already merged: the issue and the worker's Orca task | Comments and a close on GitHub; updates the task |

## Roles in one minute

- **The coordinator is an Orca session that a person opened or a script started.** It is never a session that Orca started as a worker. It creates the Orca Tasks and writes each Task's brief from the template in the worker contract, with a guard line first and the command on its own `Command:` line.
- **Each worker runs one command**, at the top level of its own session, never inside a subagent. Commands never call Orca themselves: fan-out is the coordinator's job.
- **Workers run `--unattended`.** The brief gives each command `--unattended` and exactly one report directory. In that mode the command never stops to ask you a question, writes a `return-contract.yaml` on every outcome, and pushes, merges and opens nothing.
- **`/sc:implement` runs as a worker only with a passing plan review:** its brief passes `--unattended`, one `--report-dir` and `--plan-review <report>` (a review-panel report with verdict PASS), or, only after the owner's approval, the coordinator's `--waive-plan-review` (the run then ends `partial` at best); it ends `succeeded`, `partial`, `blocked` or `failed` in its contract, and the coordinator stages `.dev/tasks`.
- **Questions go to the coordinator.** A worker that needs a decision sends one message to the coordinator (once per Task). Those messages are what the observer's questions screen lists.
- **Orca creates the worktrees** at its default location. Do not create them with raw `git worktree add`.
- **Workers that edit project files need their own worktree.** Report-only workers may share the feature worktree, because they write only under `.dev/`. A worker that runs `/sc:implement` while anything else may write outside `.dev/` in the same worktree, or whose brief grants a local commit, or that is a parallel experiment to compare or discard, gets its own child worktree (rule WC-11 in the worker contract). The coordinator decides this when it writes the brief.
- **PRs go through `/sc:pr-submit --monitor 3`**, on `IronbellyOrg/IronClaude` only.
- Some commands are never workers: `/sc:pr-submit`, `/sc:sweep`, `/sc:closeout`, `/sc:coordinator`, `/sc:worktrees`, `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:post-release`, `/sc:release`, `/sc:release-pipeline`, `/sc:release-prep`, `/sc:release-testing` and `/sc:swarm-wizard` stay with the coordinator or the person, except that the governed Full Submit agent runs `/sc:pr-submit --monitor 3` for its own feature branch when its launch prompt names it.

## Watching a run

Open the dashboard from the terminal that holds the coordinator's Run:

```bash
superclaude observe --questions --run <runId>
```

Use the [observer guide](observer.md) for keys and for what each screen means. It shows the workers, how fresh the data is, and the questions waiting on you with the linked worker.

For a written record, run the sweep.

## `/sc:sweep`: one read-only report

```bash
/sc:sweep [--run <id>]... [--window <N>h|<N>d] [--root <dir>] [--output <dir>]
# or without the slash command:
superclaude sweep run [--run <id>]... [--window 6h] [--root <dir>] [--output <dir>] [--json-version 1|2]
```

| Option | Default | Meaning |
|---|---|---|
| `--run <id>` | the Run bound to this terminal; with none bound, the Runs of the [Run ledger](run-ledger.md) | An Orca Run id (`run_` plus 12 lowercase hex digits). Repeat for several Runs. With no `--run` and no bound Run, the sweep reads the Run ids from the Run ledger (no Orca call for that), leaves out the Runs idle for more than 7 days unless one holds a live worktree, was just added by the hook or is a `COORD-` Run (an entry written before the cutoff existed follows its old stale flag; see [Run ledger](run-ledger.md)), and says so in the report header, with how many it left out. It stops, with exit `2` and a message ending `run "superclaude sweep ledger" first`, only when no usable ledger exists. |
| `--window <N>h\|<N>d` | `6h` | How far back a session counts as active (at most `720h` or `30d`). Open Tasks, questions and unread reports are listed whatever their age. |
| `--root <dir>` | the checkout above the current folder | The checkout root; it must hold `.git`. It also decides which project is read. |
| `--output <dir>` | `<root>/.dev/sweeps/` | That folder or one below it. |
| `--json-version 1\|2` | `2` | The object printed on standard output by `superclaude sweep run`: `2` is compact, `1` is full. Saved files stay version 1. |

**Which project it reads.** The sweep reads only the project of `--root`: that project's main checkout and the worktrees Orca keeps for it under `<workspaces>/worktrees/<Repo>/`. It reads no other project's worktrees, transcripts or Runs, and its report names none of them. It opens each ccsession tab file to see which folder the tab was launched in (a file name does not name a project), and keeps only the entries of this project. There is no flag to read every project; to sweep another project, run it with that project's `--root`. When the checkout is not recognised, the sweep reads the root alone and the report says `Project folders: <root> only`. A Run found only through the ledger is kept when one of its workers works inside the project; a ledger Run with no worker rows is not listed, and the ready Tasks of ledger Runs are not shown. A Run named with `--run` is always listed, but its ready Tasks that no worker holds are not shown (the report counts the ones it hides); to see them, leave out `--run` so the sweep reads the Run bound to this terminal. The ledger lists Runs by their worker identifiers, so the sweep still asks Orca about a ledger Run that has no worker identifiers (it publishes nothing from it unless one of its workers works inside the project). The ready Tasks of the bound Run are shown without an ownership check, because the bound Run is the project's own.

**What it reads:** Orca through a fixed allowlist of read-only commands (12 command templates over 7 verbs: `run-current`, `worker-list` including its two paged forms, `worker-show`, `task-list`, `worktree ps`, `worktree list` and `worktree current`), `git status` and three read-only inspections (`config --show-origin --list`, `ls-files` and `check-attr filter`) in each worktree of the project (no optional locks), Claude Code session transcripts, and the `return-contract.yaml` and `progress.md` files of the sessions it finds. It changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder it also rewrites `latest.json` in place with the same JSON (the file `superclaude observe` reads; the old content is first copied to `latest.json.bak`, so a tab kept open on the file follows it) and deletes its own reports older than one hour. The engine tick's `sweep` module never removes the newest report pair, and a tick whose scan did not change publishes no new pair for up to 30 minutes (`latest.json` is still rewritten to name the newest pair).

**What you get:**

- A report at `<root>/.dev/sweeps/<YYYYMMDD-HHMMSS>-sweep.md` ending with `Report complete`. Thirteen sections, in this order: header, source coverage, waiting on a person (a), asks waiting for the owner, waiting on a person (b), could not determine, retained problems, sessions, worktrees, historical, shift brief, what could not be determined, and a footer. The asks section is always printed. It lists each open terminal ask (a worker terminal whose last turn ends in a `DECISION NEEDED:` line, or that stops at a pending interactive selection) with its age, whether it is past the 10 minute delivery limit, and the question printed word for word; with none found it says so and adds that this is not an all-clear. The header says which source the Run ids came from when they came from the Run ledger, and shows `Last complete ask scan: <time>` (with a lapse line when that time is older than the delivery limit) once an ask scan is recorded.
- Every session lands in one of nine classes: `waiting on a person`, `stalled (proved)`, `fenced`, `working`, `finished`, `idle`, `person session (active)`, `could not determine` and `live but silent`.
- One JSON object on standard output. By default it is the compact one: `schema_version` (2), `report_path` and `summary`. With `--json-version 1` it is the full one (schema version, scope, window, rows, worktrees, `summary`, `report_path` and more), which the JSON file beside the report and `latest.json` always hold. In the full object a session row's `detail.links.pull_request` names its open pull request when the run read the list (the scheduled tick does; `sweep run` does not) the row's repository is linkable and exactly one has the row's branch; otherwise it is null.
- Exit codes: `0` published; `1` internal error or publish failure (message starts with `[sweep <stage>]`); `2` usage error, nothing written.

**The coordinator reads it for you.** Rule WC-16 has the coordinator, on a wake and at most once every 5 minutes, read the sweep report `latest.json` when it is fresh and scoped to its Run, and run `/sc:sweep` only when it is not; it reads the report before it acts. The engine tick keeps `latest.json` fresh (see [`superclaude engine`](cli-groups.md#superclaude-engine) and [Sweep Engine](../developer-guide/sweep-engine.md)). No session schedules this pass. You can also type `/sc:sweep` yourself. The sweep adds to the coordinator's own liveness check; it does not replace it.

**Limits to read before you trust a count:**

- `stalled (proved)` and `fenced` are never observed yet, so a zero there means nothing. The counts carry the mark `(not observed in Phase 1)`.
- `working` rests first on the session's own log: a reply, its own or a helper's, in the last 45 minutes can make a session `working`, even when Orca reports its job as succeeded, partial, failed or stopped (a closed job). The rules for `waiting on a person` are tried before it and can take the row. Without such a reply, a worker can still be `working` when Orca's liveness verdict is `live`, its outcome is `in_progress`, and its `agentWait` field is present and null. The names of those fields were captured from a running worker on 2026-11-16. What a non-null `agentWait` means was never captured and stays UNVERIFIED: an earlier rule takes such a row before `working` is tried.
- `live but silent` is a request to look at a worker, never a stall verdict. Only a worker with an Orca row and a readable log joined to it can get it, when the sweep read no reply from the session in the last 45 minutes and either Orca still calls the worker live, or a reply, its own or a helper's, came after Orca closed the job. One exception to the 45 minutes: when the session's log shows that its turn ended with nothing left to wait for (no unfinished background job or helper, no wakeup, cron, scheduled task or `worker-start`) and no helper log is newer, a live worker whose job is not closed, or one that replied after the close as above, is reported `live but silent` at once. When the log cannot show that, the 45 minutes apply. One command that runs longer than 45 minutes can look the same. A silent session with no Orca row, a doubtful join between a row and its log, or a job that is not closed and that Orca does not call live is not reported silent.
- `Safe to close` and `Removable` never say `yes`. `Next inspection` and the other advisory columns are observations, not advice. You or the coordinator decides.
- Remote hosts are never scanned, so every total is a lower bound.
- A transcript up to 4 MiB is read whole. A larger one is read backward from its end, 1 MiB at a time, until a person's reply is found, and stops at 32 MiB. A session that is cut with no person's reply found is `Ask coverage unknown` and keeps the ask scan from being complete, unless it has been idle past the window and no Orca worker joins it: then it is listed in `ask_coverage.excluded_rows` and does not count against `complete`.

The follow-up work is tracked in issue [#534](https://github.com/IronbellyOrg/IronClaude/issues/534).

## Ask relay

New since 6.1.0. A worker sometimes stops and waits for a person: its last turn ends in a `DECISION NEEDED:` line, or it sits at an interactive question with no answer yet. That is a terminal ask. The sweep finds them (the "asks waiting for the owner" section above), and the ask relay passes each one to the coordinator so it reaches you within 10 minutes.

- **What it does.** `superclaude asks relay --send` runs the sweep, then sends each ask that has not been relayed to the Run's inbox once, as a `status` message with the subject `Ask relay` whose first line is `[ASK-RELAY] <ask id>`. The coordinator shows that message to you word for word and never answers it by assumption: only your own answer settles an ask. A session you started yourself is never messaged; its ask goes to you only.
- **The safety net.** The relay is the `asks` module of the engine tick (`superclaude engine tick`), due every 5 minutes together with the sweep. It runs the same work as `asks relay --send` on the tick's own scan, with no paid Claude session and no model. It never reads a failed scan as "nothing to relay". `superclaude asks relay --check` and `--send` remain commands a person can run.
- **Nothing to install.** No job needs creating. The tick itself is started by the host's cron line, which you or an operator put in place (see the [Sweep Engine runbook](../developer-guide/sweep-engine-runbook.md)). If an old Orca automation named `ironclaude-ask-net` is still there, `superclaude asks retire-net` removes it (`--dry-run` only lists it; it is safe to run again). Run it only after the engine build that holds the relay is installed and `superclaude engine status` shows `asks` with a recent complete scan; before that, the old job is the only relay.
- **Seeing a lapse.** `superclaude asks net-status` prints whether an old job is still listed (`legacy_job`), whether it is enabled, and when the last complete scan was. It exits `0` only when the Orca list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 10 minutes old or less. Otherwise it exits `1`: an old job that is on, a scan older than 10 minutes, no scan recorded, or an Orca list it could not read. A missing old job is the normal state, not a lapse. The sweep report prints the same lapse in its header and footer, and [`superclaude observe`](observer.md) shows the relay's last complete scan in the row detail.

The option tables are in [CLI groups](cli-groups.md#superclaude-asks). The rules the coordinator follows are in `~/.claude/WORKER-CONTRACT.md`, section "Terminal asks (S14)" and "Ask safety net".

## Keeping the return contract

New since 6.1.0. A worker's `return-contract.yaml` lives in its worktree, and the worktree is removed later. The sweep can call a worker finished only by reading that contract, so the coordinator keeps a copy first.

- **When the worker is admitted**, the coordinator runs `superclaude contract keep --root <coordinator checkout> --dispatch <dispatch id> --run <run id> --from <absolute path of the contract> --task <task id>`. It copies the contract byte for byte into `<root>/.dev/run-contracts/<dispatch id>/` and writes a receipt beside it last. Only the coordinator writes a kept copy; the sweep stays read-only.
- **Before removing the worktree**, the coordinator runs `superclaude contract keep --check --root <coordinator checkout> --dispatch <dispatch id>` and removes the worktree only when it exits `0`. A pass is necessary and not sufficient: only the sweep can test the run id and the dispatch window.
- **Exempt:** a child worker that was never admitted, or a discarded experiment, has no kept copy.

The option table is in [CLI groups](cli-groups.md#superclaude-contract). The sweep lists settled workers whose contract it could not read, and that match no other rule, under "Settled workers with no contract read".

## `/sc:coordinator`: opening the coordinator session

`/sc:coordinator` is the command that opens a project's coordinator session. It is operator only: a person types it, or a script starts the session on the person's recorded authorization; it is never a worker. It is a skeleton: Wave 0 (the guide loader), the Run rule step, the Decide step of Wave 5 and the result block of Wave 9 are built, and the other steps are placeholders. Wave 0 reads the orchestration guide of the Orca version that is running and stops without starting any worker if it cannot read it. It takes no flags. The command's own entry is in the [commands reference](commands.md).

## `/sc:closeout`: settle a merged pull request

Run it after a pull request merged, whether the coordinator or a person merged it:

```bash
/sc:closeout 673
/sc:closeout #673 --issue 606
/sc:closeout 673 --dispatch <id>
```

| Argument | Required | Meaning |
|---|---|---|
| `<PR>` | yes | A pull request number or its URL on the origin repo; a URL for another repo is refused |
| `--issue <N>` | no | The issue to settle, when the pull request names none or more than one |
| `--dispatch <id>` | no | The worker's Dispatch id, used only to find the worker's task |

What it does, in order:

1. Reads the pull request state first. Only a merged pull request goes on; any other state stops the run with nothing written.
2. Decides whether the issue is done by reading the issue's own criteria (Test plan, acceptance criteria or a "Done when" list; the Fix approach is read for what was planned and is never a criterion) against what the pull request delivered. The words `Fixes`, `Closes` and `Refs` decide nothing. A done issue is closed once with a note saying why and who merged. An issue that is not done stays open with one short note of what remains, and the unmet criteria come back in the result. A case it cannot tell is escalated.
3. Sets the worker's Orca task to completed, after a read. If the Run is missing, that item says so and is escalated, not skipped.

It prints one YAML result block last, with the status of the issue and the task. It never merges, never reopens an issue, never edits or deletes a comment, and never stops or messages a worker. "Completed" means merged: it never says "deployed".

## A typical session

1. Open a coordinator session in the project checkout and bind its Orca Run.
2. In another terminal on the same Run, start `superclaude observe --questions --run <runId>`.
3. The coordinator creates Tasks and workers. Watch the ledger for workers that are not alive or are blocked, and the questions screen for anything waiting on you. Answer questions through the coordinator, not through the observer: the observer cannot send anything.
4. When you want a written snapshot, `/sc:sweep`. Read the report path it prints.
5. When a pull request merges, `/sc:closeout <PR>`.

## What is not built

- **Sub-orchestrator mode** (Orchestrator mode Phase 2) is not planned in detail yet. Later phases recorded in the Phase 1 research (a `/sc:close` cleanup command, resume of timed-out sessions, a trust layer for cross-session messages, an orchestrator of orchestrators) are not scheduled.
- **Remote hosts:** neither the sweep nor the observer reads other hosts. Remote fleet for the observer is backlog issue [#604](https://github.com/IronbellyOrg/IronClaude/issues/604).
- **Acting from the dashboard:** the observer shows and never acts. Approving, dispatching and merging stay with the coordinator and you.

## Related

- [Observer guide](observer.md), [Commands reference: `/sc:sweep` and `/sc:closeout`](commands.md), [CLI groups](cli-groups.md), [How We Work](how-we-work.md)
- Technical background: `docs/designs/orchestrator-mode.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`
