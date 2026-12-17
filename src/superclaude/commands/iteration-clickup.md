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

Explicit only: a person types `/sc:iteration-clickup`, or a coordinator session starts it on the person's recorded authorization. A wake file, an assignment or a message from another session is not a trigger.

## Usage

```text
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir>|--previous none] [--config <path>]
/sc:iteration-clickup --resume <run id> [--config <path>] [--refresh] [--take-over --source "<quoted words>" --by <person id> --channel chat|relay [--relayed-by <name>] --at <time>]
/sc:iteration-clickup --status <run id> [--config <path>]
```

Exactly one start form per call:

| Form | What it does |
|---|---|
| `--plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir> \| --previous none] [--config <path>]` | Starts a new run from an approved planning run and ends at the preview |
| `--resume <run id> [--config <path>] [--refresh] [--take-over --source "<quoted words>" --by <person id> --channel chat\|relay [--relayed-by <name>] --at <time>]` | Continues a run at its first unfinished or stale step |
| `--status <run id> [--config <path>]` | Rereads live state and prints the result block |

`--config` names the team file; on `--resume` and `--status` it must name the file the run started with when that was not the default. `--previous` names the previous iteration's published handoff folder, or `none`; without it the team's index finds it. Receipts made by hand are imported through the team file's `receipt_imports`, not by a flag.

## Examples

```text
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id>
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id> --previous none
/sc:iteration-clickup --resume <run id> --refresh
/sc:iteration-clickup --status <run id> --config <path>
```

The first line starts a run; the planning skill does not call it in this version.

## Outputs

One run folder under the team's `state_root`, and the iteration records beside it under `state_root` (the index `iterations.jsonl`, the iteration's `journal.jsonl` and `mapping.json`, and the `writer.lock`); on a `--plan-run` start, also one return contract file in the planning run folder, when that folder exists. One result block is printed last, also after a stop, except after a usage stop and `E-CLK-NOT-A-PERSON-SESSION`.

## Boundaries

**Will:**
- Read one approved planning run, the previous iteration's records and live ClickUp and GitHub, and write a plain-English preview of every item to create, every old item to close, comment on or change the text of (reassigning an old item is a later increment), and every hand-made task it can see.
- Answer a request for an approval or a write with the fixed sentence that says it is not built in this version, and write nothing to ClickUp or GitHub.
- Keep the iteration key, the imported receipts and the events of each run in the journal under the team's shared `state_root`.
- Report, as a finding of the preview, a task in ClickUp that looks like one of its items but that no mapping or imported receipt holds.
- Offer in the preview to close an old item with a comment that states each story's outcome, and close nothing in this version.
- Write one return contract in the planning run folder on every `--plan-run` start that gets past usage and finds the planning run folder, and print one result block at the end of every run, except after a usage stop and `E-CLK-NOT-A-PERSON-SESSION`.

**Will Not:**
- Delete anything in ClickUp or touch logged time.
- Write to ClickUp; this version has no approval or write step.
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
| `/sc:iteration-plan` | Makes the plan this command reads; the planning skill does not call this command in this version; this command plans nothing |
| `/sc:issue` | Its `--claim` adds an assignee in ClickUp, which this command treats as drift |
