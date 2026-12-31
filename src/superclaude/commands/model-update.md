---
name: model-update
description: "Apply one decided model update to IronClaude and Coder, test both, and submit both for monitored review, IronClaude first"
category: workflow
complexity: advanced
mcp-servers: []
personas: []
argument-hint: "--issue <IronClaude issue number> | --model <exact upstream ID> [--decision <record.json>] [--coder <Coder checkout>]"
allowed-tools: Skill
---

# /sc:model-update: Paired Model Update

Applies one already-decided model update to IronClaude and Coder. It edits both checkouts with their own updaters, tests and reviews both changes together, then submits IronClaude first and Coder second, each with `/sc:pr-submit --monitor 3`. A person merges.

Run it from an IronClaude checkout. It does not watch for new models, file or claim issues, or start workers.

## Never as a worker

`/sc:model-update` is for a person's own session or the coordinator. It is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`. If this session was dispatched as a worker, stop before doing anything and say so.

## Triggers

Explicit only: a person or the coordinator types it, or follows the line an update issue carries. Nothing starts it automatically.

## Usage

```text
/sc:model-update --issue <IronClaude issue number> [--decision <record.json>] [--coder <Coder checkout>]
/sc:model-update --model <exact upstream ID> [--decision <record.json>] [--coder <Coder checkout>]
```

## Options

| Flag | Default | Meaning |
|---|---|---|
| `--issue <number>` | one of `--issue` or `--model` | The IronClaude update issue. Its pair markers name the models. |
| `--model <id>` | one of `--issue` or `--model` | A named manual update of one exact upstream model ID. |
| `--decision <record.json>` | the saved record | A `model-decisions/1` record to apply instead of looking one up. |
| `--coder <dir>` | asked for | The Coder checkout to edit. |

There is no worker mode and no flag for one.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:model-update-protocol

Pass the user's flags unchanged. Do NOT proceed using only this command file. The installed skill is:

- `~/.claude/skills/sc-model-update-protocol/SKILL.md`

When a project checkout holds its own copy (a dev checkout that ran `make sync-dev`), the dual surface is:

- `.claude/skills/sc-model-update-protocol/SKILL.md`

Skills read `~/.claude/skills/` first.

## Boundaries

**Will:**

- Apply one decided update to both checkouts, or change nothing when an updater refuses or holds
- Make the required test and text edits the IronClaude updater lists, and check them with the updater again
- Open both pull requests in order and link them

**Will Not:**

- Discover models, create or claim issues, acknowledge queues or send notifications
- Start a worker, write a planning or task file, or merge
- Repeat a successful availability probe, score a model again, or reorder models on its own
- Put private catalog or evidence details into an issue, pull request or commit
