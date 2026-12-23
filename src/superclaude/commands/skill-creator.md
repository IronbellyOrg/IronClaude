---
name: skill-creator
description: "Create a new IronClaude command and protocol skill pair from an idea or from work done by hand again and again: capture it, rate its complexity, then run brainstorm, design, workflow and implement, commit and push the feature branch and open the pull request with /sc:pr-submit --monitor 3, with no pause after the intake questions"
category: workflow
complexity: advanced
mcp-servers: []
personas: []
argument-hint: "<what the skill should do> [--capture] [--from <file>]..."
---

# /sc:skill-creator: Create a New Skill

`/sc:skill-creator` takes an idea, or work a person did by hand again and again, and creates a new IronClaude command and protocol skill pair: it captures the need, rates its complexity, runs brainstorm, design, workflow and implement, commits and pushes the feature branch, opens the pull request with `/sc:pr-submit --monitor 3` and prints one result block last, with no pause after the intake questions. A new run needs a dedicated, clean IronClaude checkout on a feature branch with no unrelated commits, and nobody else may edit, stage or commit in it until completion, including during an interruption or a transfer.

## Triggers

Explicit only: a person or worker invokes `/sc:skill-creator ...`.

## Usage

```text
/sc:skill-creator "<what the skill should do>" [--capture] [--from <file>]...
```

## Options

| Argument | Required | Meaning |
|---|---|---|
| `"<what the skill should do>"` | yes | One quoted sentence, not empty. For repeated work it says which job to capture. Flag-like text inside it is data. |
| `--capture` | no | Start from repeated work visible in this chat. At most once. |
| `--from <file>` | no | A file that holds evidence of the repeated work (an exported conversation, notes, a runbook, a shell history excerpt, an earlier `.dev/` report). Repeatable, one file per flag. Implies `--capture`. |

## STOP rules (checked before Activation)

Print the usage block and stop, with no write, for: no description; a description that is empty or only spaces; a second description; an unknown flag; `--capture` given twice; `--from` with no value, or with another flag as its value; a standalone `--unattended` token outside the quoted description (this command has no unattended mode). Flag-like text inside the quoted description is data, not a flag. A `--from` file that is missing, unreadable, a folder or too large is checked by the skill in wave 0, because the command reads no file.

## Examples

```text
/sc:skill-creator "summarize the review threads of a pull request into a checklist"
/sc:skill-creator "turn the release-notes routine I just did by hand into a skill" --capture
/sc:skill-creator "turn this runbook into a skill" --from <exported-notes.md>
```

## Outputs

One result block, printed last and also after a stop of the skill; a usage stop prints only the usage block. A stop prints three lines before the block. The skill writes `.dev/skill-creator/<key>/` (`preflight.md`, `baseline.txt`, `intake.md`, `design-input.md`, the build records, `conflict.md` when an ownership check stops, `stage.txt`, `gate.json`, `commit.md`); its callees write their own folders there and the task package under `.dev/tasks/`; the build changes the repository files the plan names; wave 6 stages all of `.dev/tasks`, commits only the approved plan's files and this run's task package, and pushes the current feature branch; wave 7 opens one pull request on the fork, or attaches to the one that already exists for the branch.

## Boundaries

**Will:** capture the need, rate complexity, run brainstorm, design, workflow and implement without a pause after intake, then commit, push and open the pull request with /sc:pr-submit --monitor 3. Workers may start the same run. The authorized coordinator automatically continues from its files before any step the worker cannot perform.

**Will Not:** grant permissions, proceed without an authorized session, create a worktree, use a shared checkout or a branch named by a role of the roles file or by the shared protected-branch list, publish unrelated work, open a second pull request, merge, force anything, or edit an existing skill.

The full lists are the skill's `## Will Do` and `## Will Not Do`; this section never adds an item they lack.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:skill-creator-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-skill-creator-protocol/SKILL.md` (the project `.claude/skills/sc-skill-creator-protocol/SKILL.md` copy in a dev checkout).

## Related Commands

| Command | Difference |
|---|---|
| `/sc:workflow` | Plans a change to an existing skill, or a command-only file; the creator prints its planning line when the result is not a new pair |
| `/sc:brainstorm` | Stops at merged requirements; the creator runs it as one step |
| `/sc:design` | Writes a spec only; the creator runs it as one step |
| `/sc:pr-submit` | Opens and watches a pull request for a branch that is already pushed; the creator runs it last |
