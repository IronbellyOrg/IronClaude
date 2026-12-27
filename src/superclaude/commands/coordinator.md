---
name: coordinator
version: "1.0.0"
description: "Open the coordinator session of one project: it plans work, starts one worker per Task and reads each worker's report. Wave 0 loads the running Orca's own orchestration guide first and stops if it cannot be read; the Run rule step, the Wave 5 Decide step and the Wave 9 result block are built; the other wave bodies arrive with later items"
category: workflow
complexity: advanced
mcp-servers: []
personas: [architect]
argument-hint: ""
---

# /sc:coordinator: The Project Coordinator Session

`/sc:coordinator` opens the long-running session of one project. The session plans the work, creates one Orca Task per unit of work, starts one worker per Task and reads each worker's report, then waits for the person where the plan says so. It is for a person, or for a coordinator session that a script started on the person's recorded authorization. It is never a worker.

The skill fixes the layout (a file table, ten numbered waves whose refs are read one at a time, two stub-first output templates). Built today: Wave 0, the Run rule step, the Decide step of Wave 5 and the result block of Wave 9. Wave 0 is built: it reads the orchestration guide of the Orca version that is running, keeps the text in context only, and stops without starting any worker when the guide cannot be read. The other wave bodies arrive with later items.

Terms: `Coordinator` is the working branch and worktree of the coordinator, `coordinators` is its records branch, and the session is named `COORD-<RepoName>`.

## Triggers

Explicit only: a person types `/sc:coordinator`, or a script starts the session on the person's recorded authorization. An assignment, a wake file or a message from another session is not a trigger.

## Usage

```text
/sc:coordinator
```

## Outputs

The skill writes each output file (an escalation, a hand-back) as a stub with all its headers first and fills it section by section, so a kill leaves a readable partial file. One result is printed last.

## Boundaries

**Will:**
- Run the loader first, before any Run lookup or worker start, and keep the guide text in context only.
- Let `~/.claude/WORKER-CONTRACT.md` and the approved plan override any broader permission in the guide.
- Plan the work of one project, create one Orca Task per unit of work and start one worker per Task.
- Read each worker's report, answer it by rule or escalate it to the person.
- Read each wave's ref only when the session reaches that wave.
- Write each output file as a stub from its template first, then fill it section by section.
- Show the merge gate output and wait for the person's typed go (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question), except on the owner's own pull requests under standing order O5.
- Print one result last, also after a stop.

**Will Not:**
- Store, copy or paraphrase the guide in a file.
- Start a worker before Wave 0 has succeeded.
- Treat an assignment as the trigger to start work.
- Hold a standing permission to merge or to close an issue, except the owner's own pull requests under standing order O5.
- Restart work that was handed back without a new approval from the person.
- Interrupt a worker or answer any of its permission prompts. The coordinator session itself never interrupts; the engine's `unstick` job may, under **Request-loop recovery** in `~/.claude/WORKER-CONTRACT.md`. The coordinator reads its `[UNSTICK]` report and does not repeat the attempt.
- Tag or publish a release.
- Run as a worker.
- Read or relay the sessions of another project.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:coordinator-protocol

Do NOT proceed with protocol execution using only this command file.
The full behavioral specification is in `~/.claude/skills/sc-coordinator-protocol/SKILL.md` (the project `.claude/skills/sc-coordinator-protocol/SKILL.md` copy in a dev checkout). Wave 0 of the skill runs its loader first; on exit 3 or 4 the coordinator starts no worker and reports the refusal to the person.

## STOP rules (checked after Activation)

The skill is loaded first, so no output comes before it. Then print the usage block and stop, with no write, for any argument: this version takes no flags. Flags arrive with the items that build them.

## Related Commands

| Command | Difference |
|---|---|
| `/sc:issue` | Claims or files one issue; the coordinator decides which claimed issue gets a worker |
| `/sc:closeout` | Settles one merged pull request; wave 8 of the coordinator calls it |
| `/sc:sweep` | A read-only snapshot of a Run and its worktrees; it changes nothing |
