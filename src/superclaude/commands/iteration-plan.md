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

`/sc:iteration-plan` plans one iteration of a team. It reads the team file and live GitHub, has workers write one judgment card per open issue of an in-scope repository, groups the issues into themes and features, selects and assigns the stories, builds a work map, has a fresh reviewer check the plan, and ends with an approval brief for the person. It is for a person, or for a coordinator session on the person's recorded authorization. It is never a worker.

This version builds waves 0 to 7, the live check and the plan review (the live check comes first: the review reads the write plan), the approval brief, the board write (`apply --approved`, then `ready-check`) and the close. Waves 8 and 12 and the refresh are not built. ClickUp is not called either: `status --final` records `ClickUp: not called (not built in this version)`. Nothing is written to GitHub until the approver's exact line is recorded.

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
| `--iteration` | a title in quotes | the first iteration that starts after today (today in the team file's `time_zone`) | names the target iteration by its exact, case-sensitive title among the active and completed iterations; with none that starts after today, or no title that matches, the run stops with `E-ITER-NO-ITERATION` | start form only |
| `--resume` | a run id | none | continues that run at its first unfinished or stale wave; a run closed with `status --final`, or stopped by an installed-file change (the worker agent, its guard, the `scripts/`, `data/` or `templates/` folder of the skill or the team file found changed at the start or the end of a worker wave, so also a change made between two waves; an `--amend-config` that takes in a changed key moves the baseline of the team file, once a worker wave has recorded one), is not continued or taken over (start a new run) | refused with `--config`; the run id is the name of the run folder, which a start creates under the `run_root` of its team file, or under `~/.local/state/superclaude/iteration-plan/runs` when the file names none (the folder is `<run root>/<run-id>`; a relative `run_root` is taken from the folder the command runs in); no rule is stated for finding, from the run id alone, a run started with a team file whose `run_root` differs; an unknown run id is `E-ITER-RUN-NOT-FOUND`; every built verb that has opened a run prints the absolute run folder as `dir=`, except an `intake --run` call that stops before its live reads end and a `status` call that does not end ok (a refused `--final`, a saved team file that no longer passes its rules, or a `--stop` for a wait code or a code that prints no block) |
| `--take-over` | nothing | off | moves the run lock to this session, marks each job still started as abandoned and removes its pointer file, and puts the stub of each job still started back to what the driver wrote when the wave backup holds it (it starts nothing; with no `HOME` set it moves the lock and then stops with `E-ITER-WORKER-STALLED` before any stub is restored) | needs `--resume` |
| `--amend-config` | nothing | off | loads the edited team file recorded in the run (not another file; when the run was started from a pointer file, which only names the team file, it is the file the pointer names now) into the run; a change to `schema`, `organization`, `project_number`, `iteration_field` or `run_root`, or to the repositories other than a `watched` switch, is refused with `E-ITER-CONFIG-INVALID` (start a new run); the wave 0 checks run again first: a wave 0 stop ends the call before the file is taken in, but a branch-role wait comes after it is taken in; each changed key that is taken in is recorded as a `config-change` ruling, and the first wave that reads it and every later wave become stale; an edit that changes no value (spacing, key order) loads nothing and moves no baseline: once a worker wave has started, the baseline it recorded no longer matches the edited file, so the start of the next worker wave, or the end check of a wave already started, stops the run with `E-ITER-OVERWRITE-REFUSED`; before any worker wave has started there is no baseline, so nothing stops and the edited file becomes the baseline when the first worker wave starts; without the flag, `intake --run` refuses an edited team file with `E-ITER-CONFIG-INVALID` | needs `--resume` |
| `--refresh` | nothing | off | not built in this version | needs `--resume` |
| `--status` | a run id | none | report of the run: it reads GitHub (once `config.lock.json` and `facts.json` can be read and `keys.tsv`, `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` exist in the run folder; a failed read is written into the report and does not fail the call, but a `config.lock.json` that can be read and no longer passes the team file rules stops the call with `E-ITER-CONFIG-INVALID`), writes a new `status/<stamp>.md` in the run folder and takes the group and other permission bits off the folder, and writes nothing to GitHub; it needs no run lock, so it also works on a run another session holds | needs a run id; the run folder is found as for `--resume` and printed as `dir=` when the call ends ok |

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

A run folder with a record, the plan files, the review ledgers and `approval-brief.md`; its name is made from the iteration title and the start time to the minute (UTC), and a folder that already exists is refused with `E-ITER-RUN-LOCKED`. Every run file that a worker or the session fills in place starts as a stub with all its headers (the plan record, the approval brief, the result and the status report are built whole). One result block is printed last, also after a stop; a wait prints one `DECISION NEEDED:` line instead.

## Boundaries

**Will:**
- Read the team file and live GitHub, and record every fact in the run folder.
- Start one `iterplan-worker` per job and read only the stub it filled.
- Let the checker verbs, not the session, decide whether a wave ended.
- Record every ruling as an appended row, with the approver's own words where the rule needs the approver.
- Build the approval brief from run files and show it with the plan code.
- After a yes, and a `live` read later than the approval (which `apply --approved` requires, with a current write plan), write the approved rows with `apply --approved` (it also refuses an approval id with no row in `approvals.tsv`, a plan that holds a blocked-by write kind, a plan that changed since the approval, an unresolved Missing, Safety, Data-loss or unreadable review row as a wait, an account that is not the configured writer and a Project other than the one intake recorded), read each back, and run `ready-check`, which judges the stories whose `approved` row the journal last holds as `verified` (one a repeat `apply --approved` found already set holds `already-correct`, a later repeat journals it `drift` while the issue is still approved, and a story in either state is left to a person) against what it can read of the watcher's rules and for an open blocker or a blocker list it could not read (the watcher's own settings on each owner's machine are not read).
- End each wait with one `DECISION NEEDED:` line.
- Print the result block last on every stop, except a usage stop, a start as a worker and a wait.

**Will Not:**
- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names; a Status of `Backlog` counts as not set), or write to ClickUp or any other board.
- Run an Orca command, a git write or a pull request command.
- Edit a worker's stub, a script, a hook or the team file.
- Approve a plan or answer a wait in the person's place, or set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval) and then the conditions of the story: each other row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing; the time of the trigger label's event and GitHub's own clock are both known and a whole second has passed between them; the issue is not already approved and its approval can be read; the repository's approver rule is `yes` and the owner is not the writer; the `approved` kind is on; the issue has no open blocker, no hard prerequisite is open and the blocker read worked; and the owner is the only assignee. That list is not complete: `apply --approved` also writes no `Approved` value for a closed issue, a row marked restricted, a required row that did not end well, or a story that an earlier run already approved.
- Start a worker for a wave whose preflight refused.
- Name a person, repository, organization or branch in any file of the skill.
- Run as a worker, or work on another session's run without `--take-over` (`--status` alone needs no run lock; sessions are told apart by the `--session` value, else `ITERPLAN_SESSION`, else the word `session`, so two sessions that give no id share one lock).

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
