---
name: {{x}}
description: "{{fill: one sentence: what the command does, for whom, and the one result it ends with}}"
category: workflow
complexity: standard
mcp-servers: []
personas: []
argument-hint: "{{fill: the arguments and every flag of the Options table, exactly as the Usage line writes them}}"
---

# /sc:{{x}}: {{fill: a short title of what the command does}}

{{fill: one or two sentences: what the command does, who runs it, and the one result block it prints last}}

## Triggers

Explicit only: the user types `/sc:{{x}} ...`.

## Usage

```text
/sc:{{x}} {{fill: the arguments and flags, the same as argument-hint}}
```

## Options

| Argument | Required | Meaning |
|---|---|---|
| {{fill: `<argument>` or `--flag <value>`, one row per argument and per flag}} | {{fill: yes or no}} | {{fill: what it means, its default, and what it may not hold}} |

## STOP rules (checked before Activation)

Print the usage block and stop, with no write, for: {{fill: the command's own causes, for example a missing or malformed argument}}; an unknown flag; a flag with no value; a flag given twice that the Options table does not mark repeatable; a standalone `--unattended` token outside any quoted argument (this command has no unattended mode). Flag-like text inside a quoted argument is data, not a flag.

## Examples

```text
/sc:{{x}} {{fill: a realistic first example}}
/sc:{{x}} {{fill: a second example that uses a flag}}
```

## Outputs

One result block, printed last and also after a stop of the skill; a usage stop prints only the usage block. {{fill: what the block holds, and every file the skill writes, by path}}

## Boundaries

**Will:** {{fill: the main actions in one line, as the skill's Will Do names them}}

**Will Not:** {{fill: the main limits in one line, as the skill's Will Not Do names them}}

The full lists are the skill's `## Will Do` and `## Will Not Do`; this section never adds an item they lack.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:{{x}}-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-{{x}}-protocol/SKILL.md` (the project `.claude/skills/sc-{{x}}-protocol/SKILL.md` copy in a dev checkout).

## Related Commands

| Command | Difference |
|---|---|
| {{fill: `/sc:<a nearby command>`, one row per command a person might confuse with this one}} | {{fill: what it does that this command does not}} |
