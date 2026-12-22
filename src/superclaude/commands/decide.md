---
name: decide
description: "Baseline v0: one prompt makes a recommendation for each open decision of a decide-request/1 file (or one question with options) and writes request.json, result.json and models.jsonl"
category: utility
complexity: basic
mcp-servers: []
personas: []
argument-hint: "<absolute path of a decide-request/1 file> | \"<question>\" --option \"<text>\" [--option \"<text>\" ...]"
allowed-tools: Skill
---

# /sc:decide: v0 baseline recommendation

Takes a `decide-request/1` file, or one free-text question with its options, and returns a recommendation for each open decision. The answer is a recommendation, never an owner decision. It reads no GitHub state and writes none.

## Usage

```text
/sc:decide <absolute path of a decide-request/1 file>
/sc:decide "<question>" --option "<text>" ...
```

Repeat `--option` once for each option.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:decide-protocol

Pass the user's arguments unchanged. Do NOT proceed using only this command file. The installed skill is:

- `~/.claude/skills/sc-decide-protocol/SKILL.md`

When a project checkout holds its own copy (a dev checkout that ran `make sync-dev`), the dual surface is:

- `.claude/skills/sc-decide-protocol/SKILL.md`

Skills read `~/.claude/skills/` first.

## Boundaries

**Will:**

- Run the intake and finalize checks of `superclaude review decide` and write the three run files
- Pick one option by id for each decision, and say the pick is a recommendation

**Will Not:**

- Ask the person questions, or write a pick that is not one of the request's option ids
- Accept a request that carries an answer, a pick or a recommendation
