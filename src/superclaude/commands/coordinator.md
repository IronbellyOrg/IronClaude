---
name: coordinator
description: "Start an Orca coordinator session: load the running Orca's own orchestration guide first, stop if it cannot be read, and let the worker contract and the approved plan win over it"
category: utility
complexity: basic
mcp-servers: []
personas: []
argument-hint: ""
allowed-tools: Skill
---

# /sc:coordinator: Coordinator Startup

Starts the startup steps of an Orca coordinator session. Wave 0 reads the orchestration guide of the Orca version that is actually running, keeps the text in context only, and stops without starting any worker when the guide cannot be read. The skill holds no copy of that guide. The command name and the skill layout are provisional until the skill-layout issue (782) lands.

## Triggers

Explicit only: the coordinator's launch prompt runs `/sc:coordinator` as its first step, or a person types it.

## Usage

```text
/sc:coordinator
```

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:coordinator-protocol

Do NOT proceed using only this command file. The installed skill is:

- `~/.claude/skills/sc-coordinator-protocol/SKILL.md`

When a project checkout holds its own copy (a dev checkout that ran `make sync-dev`), the dual surface is:

- `.claude/skills/sc-coordinator-protocol/SKILL.md`

Skills read `~/.claude/skills/` first. Wave 0 of the skill runs its loader first; on exit 3 or 4 the coordinator starts no worker and reports the refusal to the person.

## Boundaries

**Will:**

- Run the loader first, before any Run lookup or worker start
- Keep the guide text in context only
- Let `~/.claude/WORKER-CONTRACT.md` and the approved plan override any broader permission in the guide

**Will Not:**

- Store, copy or paraphrase the guide in a file
- Start a worker before Wave 0 has succeeded
- Run as a dispatched worker (a worker never starts workers)
