---
name: sweep
description: "Read Orca Runs, worktrees and sessions once and publish one report that says what each session is doing, which ones wait on a person, and what could not be read"
category: utility
complexity: basic
mcp-servers: []
personas: []
argument-hint: "[--run <id>]... [--window <N>h|<N>d] [--root <dir>] [--output <dir>]"
allowed-tools: Skill
---

# /sc:sweep: Read-only Report on Orca Runs, Worktrees and Sessions

Reads the Orca Runs you name (or the Run bound to this terminal), the worktrees of this checkout and the Claude Code sessions in the activity window, and publishes one Markdown report under `<root>/.dev/sweeps/`. The report puts every session into one of nine classes (for example working, waiting on a person, idle, finished, stalled (proved), live but silent, or could not determine), lists what waits on a person and why, and lists every source it could not read. Workers that settled in Orca, have no readable contract and match no other rule are listed under "Settled workers with no contract read" inside could not determine; having no readable contract never makes a worker finished or safe to close. The one exception is a worker whose Orca body starts with `guard refused:`: its own rule can class it as finished without a contract, and it is not in this group. It only reads: it changes nothing in Orca, in git or in any worktree. It adds the dated report and its JSON pair; in the default folder `<root>/.dev/sweeps/` it also rewrites `latest.json` in place with the same JSON (the file `superclaude observe` reads; the old content is first copied to `latest.json.bak`, so a tab kept open on the file follows it) and deletes its own reports older than one hour.

`working` rests first on the session's own log: a reply, its own or a helper's, in the last 45 minutes can make a session `working`, even when Orca reports its job as succeeded, partial, failed or stopped (a closed job). The rules for `waiting on a person` are tried before it and can take the row. `live but silent` is a request to look at a worker, never a stall verdict. Only a worker with an Orca row and a readable log joined to it can get it, when the sweep read no reply from the session in the last 45 minutes and either Orca still calls the worker live, or a reply, its own or a helper's, came after Orca closed the job. One exception to the 45 minutes: when the session's log shows that its turn ended with nothing left to wait for (no unfinished background job or helper, no wakeup, cron, scheduled task or `worker-start`) and no helper log is newer, a live worker whose job is not closed, or one that replied after the close as above, is reported `live but silent` at once. When the log cannot show that, the 45 minutes apply. One command that runs longer than 45 minutes can look the same. A silent session with no Orca row, a doubtful join between a row and its log, or a job that is not closed and that Orca does not call live is not reported silent.

A row's retry state is `hung` or `helper_hung` when the sweep read a loop of repeated model requests with no reply for 15 minutes or more, in the session's own log (`hung`) or in the log of one of its helpers (`helper_hung`), except that a row that waits on a person, has an open ask or is settled is never marked and a helper's loop counts only while the session itself has written nothing since, so `none` does not rule out a loop; the report lists the marked rows under "Sessions in a request loop". The mark is a request to look, never proof of a stall and never permission to type into the session, interrupt it, restart it or settle it.

The report also states, as facts to review, `Safe to close`, `Removable` and `Next inspection` (what to read next); these are observations, not advice, and the coordinator or person decides. In Phase 1 the classes stalled (proved) and fenced are not observed, so a zero count there means nothing; the report says so.

`/sc:sweep` is coordinator or person only. It is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`, so a dispatched worker never runs it.

## Triggers

Explicit only: the coordinator runs `/sc:sweep` in its liveness sweep pass when the sweep report `latest.json` is not fresh and scoped to its Run, at most once every 5 minutes (WC-16 in `~/.claude/WORKER-CONTRACT.md`), or a person types it. Nothing starts it automatically. The sweep module's interval is set by the engine: its declared cadence is 300 seconds (`cadence_s`), and `superclaude engine status` shows it. The engine tick starts on a timer only where a host cron line was installed; no `superclaude` command installs one. The coordinator's five-minute rule above stays the live rule.

## Usage

```text
/sc:sweep                                  # the bound Run, else the Run ledger, window 6h
/sc:sweep --run run_0123456789ab           # one named Run
/sc:sweep --run run_0123456789ab --run run_fedcba987654 --window 2d
/sc:sweep --root /path/to/checkout --output /path/to/checkout/.dev/sweeps/archive
```

## Options

| Flag | Default | Meaning |
|---|---|---|
| `--run <id>` | the Run bound to this terminal, else the Runs of the Run ledger | An Orca Run id (`run_` plus 12 lowercase hex digits). Repeat the flag to read several Runs; duplicates are read once. When no Run is bound and none is named, the Run ids come from the Run ledger that `superclaude sweep ledger` builds (the report header says so, and adds the ledger's age when it is over 90 minutes old). If there is no usable ledger, the command exits 2 with a message that asks for `--run <id>` and says to run `superclaude sweep ledger` first. |
| `--window <N>h\|<N>d` | `6h` | How far back a session counts as active. `<N>` is 1 to 9999, at most `720h` or `30d`. |
| `--root <dir>` | the checkout found by walking up from the current folder | The checkout root; it must hold `.git`. It also decides which project is read. |
| `--output <dir>` | `<root>/.dev/sweeps/` | The report folder. It must be `<root>/.dev/sweeps/` or a folder below it, and must not overlap the folders the sweep reads. |

**Which project it reads.** The sweep reads only the project of `--root`: that project's main checkout and the worktrees Orca keeps for it under `<workspaces>/worktrees/<Repo>/`. It reads no other project's worktrees, transcripts or Runs, and its report names none of them. It opens each ccsession tab file to see which folder the tab was launched in (a file name does not name a project), and keeps only the entries of this project. There is no flag to read every project; to sweep another project, run it with that project's `--root`. When the checkout is not recognised, the sweep reads the root alone and the report says `Project folders: <root> only`. A Run found only through the ledger is kept when one of its workers works inside the project; a ledger Run with no worker rows is not listed, and the ready Tasks of ledger Runs are not shown. A Run named with `--run` is always listed, but its ready Tasks that no worker holds are not shown (the report counts the ones it hides); to see them, leave out `--run` so the sweep reads the Run bound to this terminal. The ledger lists Runs by their worker identifiers, so the sweep still asks Orca about a ledger Run that has no worker identifiers (it publishes nothing from it unless one of its workers works inside the project). The ready Tasks of the bound Run are shown without an ownership check, because the bound Run is the project's own.

There is no worker mode and no flag for one.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:sweep-protocol

Pass the user's flags unchanged. Do NOT proceed using only this command file. The installed skill is:

- `~/.claude/skills/sc-sweep-protocol/SKILL.md`

When a project checkout holds its own copy (a dev checkout that ran `make sync-dev`), the dual surface is:

- `.claude/skills/sc-sweep-protocol/SKILL.md`

Skills read `~/.claude/skills/` first. The skill runs the `superclaude sweep run` command, reads the report it names, and prints the counts and the report path. It adds no recommendation and takes no action.

## Boundaries

**Will:**

- Run `superclaude sweep run` with the flags you gave and print the session counts and the report path
- Read the published report so the counts and the report agree

**Will Not:**

- Change anything in Orca, git or a worktree, or write or delete any file other than its own report files and their temporary files: the dated report and JSON pair, and in the default folder `latest.json`, `latest.json.bak` and leftover `.latest.json*.tmp` files; it deletes its own reports older than one hour
- Add advice or a next step of its own to the report or to the reply
- Run as a dispatched worker
