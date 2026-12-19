---
name: iteration-plan
version: "1.0.0"
description: "Plan the next iteration of a team from its GitHub issues: the driver script reads GitHub and the team file, fixed-prompt workers judge each issue, a fresh reviewer checks the plan against live GitHub, and the person approves one brief. Nothing is written to GitHub until the approver's exact line is recorded"
category: workflow
complexity: advanced
mcp-servers: []
personas: [architect]
argument-hint: "[--config <path>] [--iteration \"<title>\"] | --resume <run-id> [--refresh] | --status <run-id>"
---

# /sc:iteration-plan: Plan the Next Iteration

`/sc:iteration-plan` plans one iteration of a team. It reads the team file and live GitHub, has workers write one judgment card per open issue of an in-scope repository, groups the issues into themes and features, selects and assigns the stories, builds a work map, has a fresh reviewer check the plan, and ends with an approval brief for the person. It is for a person, or for a coordinator session on the person's recorded authorization. It is never a worker.

## Triggers

Explicit only: a person types `/sc:iteration-plan`, or a coordinator session starts it on the person's recorded authorization. A wake file, an assignment or a message from another session is not a trigger.

## Usage

```text
/sc:iteration-plan [--config <path>] [--iteration "<title>"]
/sc:iteration-plan --resume <run-id> [--refresh]
/sc:iteration-plan --status <run-id>
```

## Options

| Flag | Takes | Default | Meaning |
|---|---|---|---|
| `--config` | a path | the install default team file | names the team file |
| `--iteration` | a title in quotes | the first iteration that starts after today | names the target iteration by its exact title |
| `--resume` | a run id | none | continues that run at the first wave not marked ended in its `state.json`; a run closed with `status --final` is not continued |
| `--refresh` | nothing | off | with `--resume`: reads GitHub again, writes `refresh.md` and reruns from the cards, so only new and changed issues get workers |
| `--status` | a run id | none | prints the first wave not ended and the result block of the run |

## Examples

```text
/sc:iteration-plan
/sc:iteration-plan --iteration "<title>"
/sc:iteration-plan --config <path> --iteration "<title>"
/sc:iteration-plan --resume <run-id>
/sc:iteration-plan --status <run-id>
```

## Outputs

A run folder with a record, the plan files, the owner, feature and story handoff files, the plan review report and `approval-brief.md`. One result block is printed last, also after a stop; a wait prints one `DECISION NEEDED:` line instead, and a usage stop prints no block. After the board write the session runs the ClickUp skill's call and relays its result.

## Boundaries

**Will:**
- Read the team file and live GitHub, and record every fact in the run folder.
- Start one `iterplan-worker` per job and read only the stub it filled.
- Let the checker verbs decide whether a wave ended, and end each wait with one `DECISION NEEDED:` line.
- Build the approval brief from run files and show it with the plan code.
- After the approver's recorded line, write the approved rows with `apply --approved` and read each back.
- Print the result block last on every stop except a usage stop and a wait.

**Will Not:**
- Write to GitHub outside `apply --approved`, write over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names; a Status of `Backlog` counts as not set), or write to ClickUp or any other board.
- Run an Orca command, a git write or a pull request command.
- Edit a worker's stub, a script or the team file.
- Approve a plan or answer a wait in the person's place, or set `Approved` other than through `apply --approved`.
- Name a person, repository, organization or branch in any file of the skill, or fix the name of another skill: the ClickUp skill comes from the config field `clickup_skill`.
- Run as a worker.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:iteration-plan-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-iteration-plan-protocol/SKILL.md` (the project `.claude/skills/sc-iteration-plan-protocol/SKILL.md` copy in a dev checkout). The skill's waves run in order and each ref is read only when its wave starts.

## STOP rules (checked after Activation)

The skill is loaded first, so no output comes before it. Then:

- Started as a worker: stop and print no block.
- Any other flag, `--refresh` or `--status` without a run id, `--resume` with `--config`, or `--refresh` without `--resume`: print the usage block and stop, with no write and no block.
- An unknown run id: stop with `E-ITER-USAGE`.

## Related Commands

| Command | Difference |
|---|---|
| `/sc:coordinator` | Opens the session of one project that starts workers; this command plans an iteration and starts none of that |
| `/sc:issue` | Claims or files one issue; this command plans many issues at once |
| `/sc:closeout` | Settles one merged pull request; its not-done note is read here as carry-over |
