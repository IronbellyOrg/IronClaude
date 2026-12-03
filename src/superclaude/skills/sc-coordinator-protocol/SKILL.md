---
name: sc:coordinator-protocol
description: "Behavioral protocol skeleton for /sc:coordinator: the long-running session of one project that plans work, starts one worker per Task and reads each worker's report. This version holds the layout only: a file table, a table of numbered waves whose refs are read one at a time, and three stub-first output templates; the wave bodies arrive with later items."
allowed-tools: Read, Write, Edit, Bash
---

<!-- Extended metadata (for documentation, not parsed):
category: workflow
complexity: advanced
mcp-servers: []
-->

# /sc:coordinator protocol

The command (`~/.claude/commands/sc/coordinator.md`) holds the Activation section that makes the session load this skill before any other output; the project `.claude/commands/sc/coordinator.md` copy serves a dev checkout. This skill is a skeleton: it fixes the layout of the coordinator's runtime workflow and leaves each wave's body to a later item. Every ref below says so in its own text.

`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-coordinator-protocol/` when installed; the project `.claude/skills/sc-coordinator-protocol/` copy in a dev checkout). Read other skill files from the installed copy first and from the project copy second.

## Files of this skill

| Path (skill-relative) | Loaded or used |
|---|---|
| `refs/orca-guide.md` | wave 0 only: the slot where Orca's own orchestration guide is learned |
| `refs/wake.md` | wave 1 only: read the wake, save the state, then answer it |
| `refs/start-worker.md` | wave 2 only: start one worker for one issue |
| `refs/plan-approval.md` | wave 3 only: the person's approval of the worker's plan |
| `refs/chain.md` | wave 4 only: the chain of commands handed to the worker |
| `refs/watch.md` | wave 5 only: answer worker questions by rule or escalate |
| `refs/pull-request.md` | wave 6 only: open the pull request through the person's session and watch it |
| `refs/merge-gate.md` | wave 7 only: show the gate output and wait for the person's go |
| `refs/closeout.md` | wave 8 only: settle the merged pull request, hand back work that is not done |
| `refs/return-contract.md` | wave 9 only: write the report entry and print the result |
| `templates/entry.md` | wave 9: the stub of the work report entry |
| `templates/escalation.md` | wave 5: the stub of an escalation to the person |
| `templates/handoff.md` | wave 8: the stub of a hand-back of work that is not done |

## Waves

Run the waves in order. Each ref is read only when the session reaches that wave; no wave body lives in this file. The commands named in a wave row are the planned ones; a verb marked "not built" in its ref does not exist yet.

| Wave | Name | Ref | Commands | Template | Ends when |
|---|---|---|---|---|---|
| 0 | Orca guide slot | `refs/orca-guide.md` | none yet (issue 785 names them) | none | Orca's orchestration guide has been read and its commands are known |
| 1 | Wake and adopt | `refs/wake.md` | `superclaude coordinator wake-check`, `state`, `wake-ack` | none | the issue state is saved and the ack is written after it |
| 2 | Start the worker | `refs/start-worker.md` | `orca orchestration worker-start`, `superclaude coordinator state` | none | the worker is running and its pending launch file is gone |
| 3 | Plan approval | `refs/plan-approval.md` | `superclaude coordinator plan-check`, `state` | none | the person's own approval is recorded, then the worker goes on |
| 4 | Hand the worker its chain | `refs/chain.md` | `superclaude coordinator plan-check` | none | the worker holds a chain that names the filed plan |
| 5 | Watch the worker | `refs/watch.md` | `superclaude coordinator answer-check`, `escalate` | `templates/escalation.md` | every worker question is answered by rule or sits in a filed escalation |
| 6 | Pull request | `refs/pull-request.md` | `/sc:pr-submit --monitor 3` in a person-opened session, `superclaude coordinator state` | none | the person's go is recorded and the pull request is open and watched |
| 7 | Merge gate | `refs/merge-gate.md` | `superclaude coordinator merge-gate`, `merge` | none | the gate output is shown and the person's typed go for that one pull request is recorded |
| 8 | Closeout and hand-back | `refs/closeout.md` | `/sc:closeout`, `superclaude coordinator audit`, `handback` | `templates/handoff.md` | closeout ran only under a go that names the close and every not-done issue is handed back for re-approval |
| 9 | Return contract | `refs/return-contract.md` | `superclaude coordinator report-entry` | `templates/entry.md` | the entry is complete and one result is printed last |

The wave names are labels taken from the plan flow; a later item may rename a wave as long as its row still names an existing ref, a template or `none`, and an ending check.

## Stub-first output files

Every output file (entry, escalation, hand-back) is written as a copy of its template first, with the first line `Status: incomplete` and every section header in place. The session fills the sections one by one and changes the first line to `Status: complete` last. A kill leaves a readable partial file whose first line says it is incomplete; a re-run finishes that file in place and never starts a second one.

## Error handling

| Code | When | What the session does next |
|---|---|---|
| `E-COORD-NOT-A-PERSON-SESSION` | the session was started as a worker by Orca | stop before any wave and print that the coordinator is never a worker |
| `E-COORD-REF-MISSING` | a ref named in the wave table cannot be read at its wave | stop at that wave, name the file and escalate |
| `E-COORD-TEMPLATE-MISSING` | a template named in the wave table cannot be read when its wave writes a file | stop at that wave, name the file and escalate |

## Will Do

- Plan the work of one project, create one Orca Task per unit of work and start one worker per Task.
- Read each worker's report, answer it by rule or escalate it to the person.
- Read each wave's ref only when the session reaches that wave.
- Write each output file as a stub from its template first, then fill it section by section.
- Show the merge gate output and wait for the person's typed go.
- Print one result last, also after a stop.

## Will Not Do

- Treat an assignment as the trigger to start work.
- Hold a standing permission to merge or to close an issue.
- Restart work that was handed back without a new approval from the person.
- Interrupt a worker or answer any of its permission prompts.
- Tag or publish a release.
- Run as a worker.
- Read or relay the sessions of another project.
