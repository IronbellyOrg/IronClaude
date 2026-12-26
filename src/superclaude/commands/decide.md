---
name: decide
description: "Recommends a pick for each open decision of a decide-request/1 file (or one question with options) with the standard pipeline, or the configuration named, and writes the run files"
category: utility
complexity: basic
mcp-servers: []
personas: []
argument-hint: "<absolute path of a decide-request/1 file> | --request <path> | \"<question>\" --option \"<text>\" [--option \"<text>\" ...] [--depth quick|standard|deep] [--config <name>]"
allowed-tools: Skill
---

# /sc:decide: recommendation for open decisions

Takes a `decide-request/1` file, or one free-text question with its options, and returns a recommendation for each open decision. The answer is a recommendation, never an owner decision. It reads no GitHub state and writes none.

## Usage

```text
/sc:decide <absolute path of a decide-request/1 file>
/sc:decide "<question>" --option "<text>" ...
/sc:decide "<question>" --option "<text>" ... --depth quick|standard|deep
/sc:decide "<question>" --option "<text>" ... --config <name>
/sc:decide --request <absolute path of a decide-request/1 file>
```

Repeat `--option` once for each option.

- Without `--depth` and `--config`, free text runs `standard`, the full pipeline, which makes many model calls. `--config v0` runs the single-model baseline prompt, one call.
- `v0`, `quick-t3`, `standard` and `deep` run. `--depth quick` is `quick-t3`. Every other `--config` ends with exit 2 before any model call.
- With a request file, the file sets `config` and `depth`; a file whose two values disagree is refused (exit 2).
- `--request` is the worker form: it also writes `return-contract.yaml` in the run's output folder.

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

- Run the intake and finalize checks of `superclaude review decide` and write the run files
- Pick one option by id for each decision, and say the pick is a recommendation

**Will Not:**

- Ask the person questions, or write a pick that is not one of the request's option ids
- Accept a request that carries an answer, a pick or a recommendation
