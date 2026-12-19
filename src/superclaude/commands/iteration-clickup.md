---
name: iteration-clickup
version: "2.0.0"
description: "Turn one approved iteration plan into ClickUp feature and task items on the approver's exact line, read each back, and settle the previous iteration's items only as approved"
category: workflow
complexity: advanced
mcp-servers: []
personas: []
argument-hint: "--plan-run <dir> --iteration <id> | --resume <run id>"
allowed-tools: Skill
---

# /sc:iteration-clickup: Build and settle an iteration's ClickUp items

`/sc:iteration-clickup` reads one approved iteration plan, live ClickUp and live GitHub, and writes a plain-English preview. When the approver sends the exact line, it creates one feature item per feature and one task item per person and feature (one assignee, the iteration's due date), reads each back, and settles the previous iteration's items as approved. It is for a person, or for a coordinator session on the person's recorded authorization. It is never a worker.

## Triggers

Explicit only: a person types `/sc:iteration-clickup`, or a coordinator session starts it on the person's recorded authorization. A wake file, an assignment or a message from another session is not a trigger.

## Usage

```text
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir>|--previous none] [--config <path>]
/sc:iteration-clickup --resume <run id> [--config <path>]
```

| Form | What it does |
|---|---|
| `--plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir> \| --previous none] [--config <path>]` | Starts a run from an approved planning run and ends at the preview, which waits for the approver |
| `--resume <run id> [--config <path>]` | Says which steps of a run ended and which comes next, and the run carries on from there, including the approver's line |

`--config` names the team file (default `~/.config/superclaude/iteration-clickup.json`). `--previous` names the previous iteration's published handoff folder, or `none`; without it the previous iteration is the newest earlier run of this command whose apply ended.

## Examples

```text
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id>
/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id> --previous none
/sc:iteration-clickup --resume <run id>
```

## Outputs

One run folder `<state_root>/<run id>/` (the team file's `state_root`): the plan and live reads, the wanted items, the review, `preview.md`, the approval, `record.jsonl` (one line before and one after each write) and `result.md`. One result block is printed last by the preview, by `apply` and after any stop.

## Boundaries

**Will:**
- Read one approved planning run, live ClickUp and live GitHub, and write a plain-English preview of every item to create, every old item to close or comment on, and every hand-made task it can see.
- On the approver's exact line, create the feature and task items, read each back and report anything that did not read back as planned.
- Settle the previous iteration's items only as approved, and change a hand-made task only when its action id is in the approval line.

**Will Not:**
- Delete anything in ClickUp or touch logged time.
- Write to ClickUp before the approver's exact line, or write to GitHub, commit, push, open a pull request or call Orca.
- Create a ClickUp list, status, tag or custom field, or move an item to another list.
- Print, log, store or put the ClickUp token in a prompt.
- Run as a worker.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:iteration-clickup-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-iteration-clickup-protocol/SKILL.md` (the project `.claude/skills/sc-iteration-clickup-protocol/SKILL.md` copy in a dev checkout). Pass the arguments unchanged.

## STOP rules (checked after Activation)

The skill is loaded first, so no output comes before it. Then:

- Started as a worker: stop with `E-CLK-NOT-A-PERSON-SESSION`, print no block.
- Any flag not in the table (including `--unattended`), no start form or two of them, `--plan-run` without `--iteration`, `--iteration` or `--previous` without `--plan-run`, or a relative `--plan-run` or `--previous` path: print the usage block and stop, with no write and no block.
- A run id with no run folder under the team's `state_root`: stop with `E-CLK-RUN-NOT-FOUND`.

## Related Commands

| Command | Difference |
|---|---|
| `/sc:iteration-plan` | Makes the plan this command reads and calls this command at its close; this command plans nothing |
| `/sc:issue` | Its `--claim` adds an assignee in ClickUp; this command leaves an assignee another tool added alone |
