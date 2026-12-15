---
name: iteration-plan
version: "1.0.0"
description: "Plan the next iteration of a team from its GitHub issues: the driver script reads GitHub and the team file, fixed-prompt workers judge each issue, a fresh reviewer checks the plan against live GitHub, and the person approves one brief. This version also writes the approved rows to the board with read-back (`apply --approved`, then `ready-check`), only after the approver's exact line is recorded"
category: workflow
complexity: advanced
mcp-servers: []
personas: [architect]
argument-hint: "[--config <path>] [--iteration \"<title>\"] | --resume <run-id> [--take-over] [--amend-config] [--refresh] | --status <run-id>"
---

# /sc:iteration-plan: Plan the Next Iteration

`/sc:iteration-plan` plans one iteration of a team. It reads the team file and live GitHub, has workers write one judgment card per issue, groups the issues into themes and features, selects and assigns the stories, builds a work map, has a fresh reviewer check the plan, and ends with an approval brief for the person. It is for a person, or for a coordinator session on the person's recorded authorization. It is never a worker.

This version builds waves 0 to 7, the plan review, the live check, the approval brief, the board write (`apply --approved`, then `ready-check`) and the close. Waves 8 and 12 and the refresh are not built. Nothing is written to GitHub until the approver's exact line is recorded.

## Triggers

Explicit only: a person types `/sc:iteration-plan`, or a coordinator session starts it on the person's recorded authorization. A wake file, an assignment or a message from another session is not a trigger.

## Usage

```text
/sc:iteration-plan [--config <path>] [--iteration "<title>"]
/sc:iteration-plan --resume <run-id> [--take-over] [--amend-config] [--refresh]
/sc:iteration-plan --status <run-id>
```

## Options

| Flag | Takes | Default | Meaning | Needs or refuses |
|---|---|---|---|---|
| `--config` | a path | the install default team file | names the team file | start form only; refused with `--resume` |
| `--iteration` | a title in quotes | the next iteration by start date | names the target iteration | start form only |
| `--resume` | a run id | none | continues that run at its first unfinished or stale wave | refused with `--config`; the run id is the name of the run folder, which a start creates under the `run_root` of its team file, or under `~/.local/state/superclaude/iteration-plan/runs` when the file names none (the folder is `<run root>/<run-id>`); no rule is stated for finding, from the run id alone, a run started with a team file whose `run_root` differs; an unknown run id is `E-ITER-RUN-NOT-FOUND`; every built verb with a run prints the absolute run folder as `dir=` |
| `--take-over` | nothing | off | moves the run lock to this session | needs `--resume` |
| `--amend-config` | nothing | off | loads an edited team file into the run | needs `--resume` |
| `--refresh` | nothing | off | not built in this version | needs `--resume` |
| `--status` | a run id | none | read-only report of the run | needs a run id; the run folder is found as for `--resume` and printed as `dir=` |

## Examples

```text
/sc:iteration-plan
/sc:iteration-plan --iteration "<title>"
/sc:iteration-plan --config <path> --iteration "<title>"
/sc:iteration-plan --resume <run-id>
/sc:iteration-plan --resume <run-id> --take-over
/sc:iteration-plan --resume <run-id> --amend-config
/sc:iteration-plan --status <run-id>
```

## Outputs

A run folder with a record, the plan files, the review ledgers and `approval-brief.md`. Every run file starts as a stub with all its headers. One result block is printed last, also after a stop.

## Boundaries

**Will:**
- Read the team file and live GitHub, and record every fact in the run folder.
- Start one `iterplan-worker` per job and read only the stub it filled.
- Let the checker verbs, not the session, decide whether a wave ended.
- Record every person's ruling as an appended row with their own words.
- Build the approval brief from run files and show it with the plan code.
- After a yes, write the approved rows with `apply --approved`, read each back, and run `ready-check` to see that the watcher would start every approved story.
- End each wait with one `DECISION NEEDED:` line.
- Print the result block last on every stop.

**Will Not:**
- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names), or write to ClickUp or any other board.
- Run an Orca command, a git write or a pull request command.
- Edit a worker's stub, a script, a hook or the team file.
- Approve a plan, set `Approved` or answer a wait in the person's place.
- Start a worker for a wave whose preflight refused.
- Name a person, repository, organization or branch in any file of the skill.
- Run as a worker or read another session's run.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:iteration-plan-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-iteration-plan-protocol/SKILL.md` (the project `.claude/skills/sc-iteration-plan-protocol/SKILL.md` copy in a dev checkout). The skill's waves run in order and each ref is read only when its wave starts.

## STOP rules (checked after Activation)

The skill is loaded first, so no output comes before it. Then:

- Started as a worker: stop with `E-ITER-NOT-A-PERSON-SESSION`, print no block.
- Any other flag, `--refresh` or `--status` without a run id, `--resume` with `--config`, `--take-over` or `--amend-config` without `--resume`: print the usage block and stop, with no write and no block.
- An unknown run id: stop with `E-ITER-RUN-NOT-FOUND`.

## Related Commands

| Command | Difference |
|---|---|
| `/sc:coordinator` | Opens the session of one project that starts workers; this command plans an iteration and starts none of that |
| `/sc:issue` | Claims or files one issue; this command plans many issues at once |
| `/sc:closeout` | Settles one merged pull request; its not-done note is read here as carry-over |
