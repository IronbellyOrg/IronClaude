---
name: sc:coordinator-protocol
description: "Behavioral protocol skeleton for /sc:coordinator: the long-running session of one project that plans work, starts one worker per Task and reads each worker's report. This version holds the layout (a file table, a table of numbered waves whose refs are read one at a time, three stub-first output templates) the built Wave 0, which loads the running Orca's own orchestration guide and stops if it cannot be read, the built Decide step of Wave 5, and the built result block of Wave 9; the other wave bodies arrive with later items."
allowed-tools: Read, Write, Edit, Bash
---

<!-- Extended metadata (for documentation, not parsed):
category: workflow
complexity: advanced
mcp-servers: []
-->

# /sc:coordinator protocol

The command (`~/.claude/commands/sc/coordinator.md`) holds the Activation section that makes the session load this skill before any other output; the project `.claude/commands/sc/coordinator.md` copy serves a dev checkout. This skill fixes the layout of the coordinator's runtime workflow. Waves 0, 5 and 9 are built (the guide loader, the Decide step for relayed worker questions, and the result block printed last); every other wave's body is left to a later item, and its ref says so in its own text.

`<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-coordinator-protocol/` when installed; the project `.claude/skills/sc-coordinator-protocol/` copy in a dev checkout). Read other skill files from the installed copy first and from the project copy second.

## Files of this skill

| Path (skill-relative) | Loaded or used |
|---|---|
| `refs/orca-guide.md` | wave 0 only: how the guide is loaded, the refusal rule and the precedence rule |
| `scripts/load-guide.sh` | wave 0: prints the running Orca's orchestration guide to standard output only |
| `refs/wake.md` | wave 1 only: read the wake, save the state, then answer it |
| `refs/start-worker.md` | wave 2 only: start one worker for one issue |
| `refs/plan-approval.md` | wave 3 only: the person's approval of the worker's plan |
| `refs/chain.md` | wave 4 only: the chain of commands handed to the worker |
| `refs/watch.md` | wave 5 only: answer worker questions by rule or escalate |
| `refs/pull-request.md` | wave 6 only: open the pull request through the person's session and watch it |
| `refs/merge-gate.md` | wave 7 only: show the gate output and wait for the person's go (the waiting message ends with a `DECISION NEEDED:` line) |
| `refs/closeout.md` | wave 8 only: settle the merged pull request, hand back work that is not done |
| `refs/return-contract.md` | wave 9, and on any stop of the session: write the report entry and print the result |
| `templates/entry.md` | wave 9: the stub of the work report entry |
| `templates/escalation.md` | wave 5: the stub of an escalation to the person |
| `templates/handoff.md` | wave 8: the stub of a hand-back of work that is not done |

## Wave 0: Load the orchestration guide

Run the loader once, first, before any other step of this skill:

```bash
bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh
```

Run only this installed copy. A checkout's own copy of the loader is never run, because a repository contributor controls it. Read `refs/orca-guide.md` now for the exit codes, the refusal and the precedence rule.

- Exit 0: the guide text is on standard output; keep it in context only and go to Wave 1.
- Exit 3 or 4: stop here. Do not start any worker. Report `E-COORD-NO-GUIDE` and its reason to the person, then read `refs/return-contract.md` (the one ref read outside its own wave) and print its result block last with `outcome: stopped` and `stop: E-COORD-NO-GUIDE`.

Waves 1 to 9 start only after Wave 0 succeeded. Where the loaded guide allows more than `~/.claude/WORKER-CONTRACT.md` or the approved plan allows, the contract and the plan win.

## Waves

Run the waves in order. Each ref is read only when the session reaches that wave; no wave body lives in this file. The commands named in a wave row are the planned ones; a verb marked "not built" in its ref does not exist yet.

| Wave | Name | Ref | Commands | Template | Ends when |
|---|---|---|---|---|---|
| 0 | Load the orchestration guide | `refs/orca-guide.md` | `bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh` | none | the loader exited 0 and the guide text is in context, or startup stopped on exit 3 or 4 |
| 1 | Wake and adopt | `refs/wake.md` | `superclaude coordinator wake-check`, `state`, `wake-ack` | none | the issue state is saved and the ack is written after it |
| 2 | Start the worker | `refs/start-worker.md` | `orca orchestration worker-start`, `superclaude coordinator state` | none | the worker is running and its pending launch file is gone |
| 3 | Plan approval | `refs/plan-approval.md` | `superclaude coordinator plan-check`, `state` | none | the plan passed review on disk and the worker is sent on (O1), a failed review runs the automatic fix cycle first, and the person's own answer is recorded only after a missing review or an escalation |
| 4 | Hand the worker its chain | `refs/chain.md` | `superclaude coordinator plan-check` | none | the worker holds a chain that names the filed plan |
| 5 | Watch the worker | `refs/watch.md` | `superclaude asks decide build`, `route`, `reply-text`, `type-answer`, `delivered`, `sent`, `shadow-status`, `shadow-pair`, `shadow-map`, `shadow-record`, `orca orchestration reply` | `templates/escalation.md` | every worker question is answered by rule, shown to the person with its draft, or sits in a filed escalation |
| 6 | Pull request | `refs/pull-request.md` | `/sc:pr-submit --monitor 3` in the worker's session or by the coordinator when the launch guard blocks it (O2, O3), `superclaude coordinator state` | none | the pull request is open and watched |
| 7 | Merge gate | `refs/merge-gate.md` | `superclaude coordinator merge-gate`, `merge` | none | the gate output is shown and either the owner's own pull request meets the conditions of standing order O5, or the person's typed go for that one pull request is recorded |
| 8 | Closeout and hand-back | `refs/closeout.md` | `/sc:closeout`, `superclaude coordinator audit`, `handback` | `templates/handoff.md` | closeout ran only under a go that names the close (or, on the owner's own pull requests, standing order O5) and every not-done issue is handed back for re-approval |
| 9 | Return contract | `refs/return-contract.md` | `superclaude coordinator report-entry` | `templates/entry.md` | the entry is complete and one result is printed last |

The wave names are labels taken from the plan flow; a later item may rename a wave as long as its row still names an existing ref, a template or `none`, and an ending check.

## Allowed Orca commands

Every Orca command named anywhere in this skill folder (this file, `refs/`, `templates/` and `scripts/`) must be a row of this table, and a test checks it. A command found in text matches a row when it starts with the row's words. `orca` and `orca-ide` count as the same command. A command in text is a lowercase `orca` followed by a space, so prose says "Orca". The short deny list is kept in the test, not written out here. Run commands that issue 786 adds become rows when they land.

| Command | Run by | Where | Condition |
|---|---|---|---|
| `orca skills get orchestration` | coordinator | Wave 0 and `scripts/load-guide.sh` | none |
| `orca orchestration worker-start` | coordinator | Wave 2 and `refs/start-worker.md` | only after Wave 0 succeeded |
| `orca orchestration reply` | coordinator | Wave 5 and `refs/watch.md` | only after `asks decide route --live` printed `answer` with `delivery` `reply`, or for a fact or owner reply built by `asks decide reply-text` |

## Stub-first output files

Every output file (entry, escalation, hand-back) is written as a copy of its template first, with the first line `Status: incomplete` and every section header in place. The session fills the sections one by one and changes the first line to `Status: complete` last. A kill leaves a readable partial file whose first line says it is incomplete; a re-run finishes that file in place and never starts a second one.

## Error handling

Every stop below ends the same way, except `E-COORD-NOT-A-PERSON-SESSION` (a worker is not a coordinator and prints no block): read `refs/return-contract.md` and print its result block last with `outcome: stopped` and `stop` set to the code. When that ref is the file that cannot be read, say so and print the five keys `issue`, `pr`, `outcome`, `escalations` and `stop` as plain text.

| Code | When | What the session does next |
|---|---|---|
| `E-COORD-NO-GUIDE` | the loader exits 3 or 4 (the guide command is missing, failed, timed out or returned empty text) | stop before any other wave, start no worker, report the reason once and print the result block of `refs/return-contract.md` last; no retry loop |
| `E-COORD-NOT-A-PERSON-SESSION` | the session was started as a worker by Orca | stop before any wave and print that the coordinator is never a worker |
| `E-COORD-REF-MISSING` | a ref named in the wave table cannot be read at its wave | stop at that wave, name the file and escalate |
| `E-COORD-TEMPLATE-MISSING` | a template named in the wave table cannot be read when its wave writes a file | stop at that wave, name the file and escalate |

## Will Do

- Run the loader first, before any Run lookup or worker start, and keep the guide text in context only.
- Let `~/.claude/WORKER-CONTRACT.md` and the approved plan override any broader permission in the guide.
- Plan the work of one project, create one Orca Task per unit of work and start one worker per Task.
- Read each worker's report, answer it by rule or escalate it to the person.
- Read each wave's ref only when the session reaches that wave.
- Write each output file as a stub from its template first, then fill it section by section.
- Show the merge gate output and wait for the person's typed go (end that message with one line that starts exactly `DECISION NEEDED:` followed by the question), except on the owner's own pull requests under standing order O5.
- Print one result last, also after a stop.

## Will Not Do

- Store, copy or paraphrase the guide in a file.
- Start a worker before Wave 0 has succeeded.
- Treat an assignment as the trigger to start work.
- Hold a standing permission to merge or to close an issue, except the owner's own pull requests under standing order O5.
- Restart work that was handed back without a new approval from the person.
- Interrupt a worker or answer any of its permission prompts. The coordinator session itself never interrupts; the engine's `unstick` job may, under **Request-loop recovery** in `~/.claude/WORKER-CONTRACT.md`. The coordinator reads its `[UNSTICK]` report and does not repeat the attempt.
- Tag or publish a release.
- Run as a worker.
- Read or relay the sessions of another project.
