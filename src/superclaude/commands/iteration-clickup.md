---
name: iteration-clickup
version: "1.0.0"
description: "Turn one approved iteration plan into ClickUp items and settle the previous iteration's items, under the owner's exact approval lines; this version is read only and ends at the preview"
category: workflow
complexity: advanced
mcp-servers: []
personas: []
argument-hint: "--plan-run <dir> --iteration <id> | --resume <run id> | --status <run id>"
allowed-tools: Skill
---

# /sc:iteration-clickup: Build and settle an iteration's ClickUp items

`/sc:iteration-clickup` reads one approved iteration plan, the previous iteration's records and live ClickUp and GitHub, and writes a plain-English preview of the items to create and the old items to settle. It is for a person, or for a coordinator session on the person's recorded authorization. It is never a worker.

This version is read only: it builds steps S0 to S4, S9 and `--status`, and it sends no write to ClickUp. Steps S5 to S8 are not built.

## Triggers

Explicit only: a person types `/sc:iteration-clickup`, a coordinator session starts it on the person's recorded authorization, or the planning skill's wave 13 calls it through the Skill tool. A wake file, an assignment or a message from another session is not a trigger.

## Usage

```text
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir>|--previous none] [--config <path>]
/sc:iteration-clickup --resume <run id> [--config <path>] [--refresh] [--take-over]
/sc:iteration-clickup --status <run id> [--config <path>]
```

Exactly one start form per call:

| Form | What it does |
|---|---|
| `--plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir> \| --previous none] [--config <path>]` | Starts a new run from a planning run that passes the intake test. Reads live state, writes the preview and the contract `<planning run dir>/clickup/return-contract.yaml`, and ends at the preview. Never writes to ClickUp and never resumes an earlier run. The planning skill's wave 13 uses it with `--plan-run` and `--iteration` only. The one ruling it accepts is `iteration-key <iteration id> <key>`, in the person's own words |
| `--resume <run id> [--config <path>] [--refresh] [--take-over]` | Continues a run at its first unfinished or stale step. Writes nothing to ClickUp in this version: an approval line or any ruling is answered with "not built in this version" (the iteration-key ruling is given with the `--plan-run` start, not here). `--refresh` takes fresh live snapshots and builds a new preview. `--take-over` takes the run's locks from a session that ended without releasing them, and needs the person's quoted words |
| `--status <run id> [--config <path>]` | Read only toward ClickUp and GitHub: rereads live state, writes `status/<stamp>.md`, prints the result block |

`--config` names the team file; on `--resume` and `--status` it must name the file the run started with when that was not the default. `--previous` names the previous iteration's published handoff folder, or `none`; without it the team's index finds it. Receipts made by hand are imported through the team file's `receipt_imports`, not by a flag.

## Examples

```text
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id>
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id> --previous none
/sc:iteration-clickup --resume <run id> --refresh
/sc:iteration-clickup --status <run id> --config <path>
```

The first line is the call the planning skill's wave 13 makes.

## Outputs

One run folder under the team's `state_root`, and the iteration records beside it under `state_root` (the index `iterations.jsonl`, the iteration's `journal.jsonl` and `mapping.json`, and the `writer.lock`); on a `--plan-run` start, also one return contract file in the planning run folder, when that folder exists. Only the run record and the texts file start as stubs with their headers; every other run file is written whole. One result block is printed last, also after a stop, except after a usage stop and `E-CLK-NOT-A-PERSON-SESSION`.

## Boundaries

**Will:**
- Read one approved planning run, the previous iteration's records and live ClickUp and GitHub, and write a plain-English preview of every item to create, every old item to close, comment on or change the text of (reassigning an old item is a later increment), and every hand-made task it can see.
- Write to ClickUp only under `--resume`, only what the approver's exact line for that part approved, and read every write back.
- Record each write in the iteration's journal under the team's shared `state_root` before sending it, so a half-finished push resumes without creating anything twice.
- Refuse every create while a task in ClickUp looks like one of its items but no mapping or imported receipt holds it.
- Close an old item only by a verified comment that states each story's outcome, then the closed status.
- Write one return contract in the planning run folder on every `--plan-run` start that gets past usage and finds the planning run folder, and print one result block at the end of every run, except after a usage stop and `E-CLK-NOT-A-PERSON-SESSION`.

**Will Not:**
- Delete anything in ClickUp, except the one scratch task of the build's first probe after the owner's own `probe-delete` line, or touch logged time.
- Write to ClickUp during a `--plan-run` start, or before the matching approval line is recorded.
- Change a hand-made task without a named approval, or remove an assignee another tool added.
- Create a ClickUp list, status, tag, custom field or option, or move or re-parent an item.
- Write to GitHub, commit, push, open a pull request or call Orca.
- Print, log, store or put the ClickUp token in a prompt.
- Write inside the planning run folder except its one return contract, or inside any checkout.
- Resend a create whose outcome is unknown, except after the approver's `recreate` ruling.
- Run as a worker.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:iteration-clickup-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-iteration-clickup-protocol/SKILL.md` (the project `.claude/skills/sc-iteration-clickup-protocol/SKILL.md` copy in a dev checkout). Pass the arguments unchanged.

## STOP rules (checked after Activation)

The skill is loaded first, so no output comes before it. Then:

- Started as a worker: stop with `E-CLK-NOT-A-PERSON-SESSION`, print no block.
- Any flag not in the table (including `--unattended`, `--import-receipt`, `--default-repo`, `--due`, `--list`, `--caller` and `--output-dir`), no start form or two of them, `--plan-run` without `--iteration`, `--iteration` or `--previous` without `--plan-run`, `--refresh` or `--take-over` without `--resume`, or a relative `--plan-run` or `--previous` path: print the usage block and stop, with no write and no block.
- A run id with no run folder under the team's `state_root`: stop with `E-CLK-RUN-NOT-FOUND`.

## Related Commands

| Command | Difference |
|---|---|
| `/sc:iteration-plan` | Makes the plan this command reads, and calls it at wave 13; this command plans nothing |
| `/sc:issue` | Its `--claim` adds an assignee in ClickUp, which this command treats as drift |
