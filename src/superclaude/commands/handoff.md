---
name: handoff
description: "Turn one session log into a handoff document for the agent that resumes the work"
category: workflow
complexity: advanced
---

# /sc:handoff - Session log to handoff document

## Purpose

The coordinator restarts an agent in a worktree and gives the new agent a handoff document made from the prior agent's session log. Merging several logs, scoring and an unattended mode are a separate issue and are not part of this command.

## Usage

```
/sc:handoff <session-log-path> [--output <file>]
```

- `<session-log-path>` is one session log: a Claude transcript (`.jsonl`) or any text log. The log is read in chunks by the handoff skill; the calling session does not read it.
- `--output <file>` is where the handoff document is written. Without it the document goes to `.dev/handoffs/<log file name>.md` under the current directory. The command prints the path it wrote, as an absolute path.

## Prompt

Do not open or read the session log yourself: follow the Activation section, which hands the log to the handoff skill and its helper program, and relay only the result line it prints.
The handoff document it writes for the agent that will resume this work holds, concisely and in order of importance: the goal and current status, the decisions made and why, the files and branches touched, the commands and tests run with their results, the open problems, and the exact next steps.
State only what the log shows. Never copy a token, password, key or credential into the document: name where one is used, never its value.

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:handoff-protocol

Do NOT proceed using only this command file. The full behavioral specification is in the protocol skill at `~/.claude/skills/sc-handoff-protocol/SKILL.md` (in a development checkout also `.claude/skills/sc-handoff-protocol/SKILL.md`).

## Boundaries

**Will:**

- Read one session log through the handoff skill, write one handoff document, then print the result line.
- Create the output folder when it does not exist, and the hidden run folder `.handoff-runs/` beside the output.

**Will Not:**

- Read the log in the calling session.
- Change the log, the code or git, or write any other file at the output path.
- Accept `--unattended`, or name a path inside the package source tree.
- Merge several logs, score a log or pick the most relevant one: the caller picks one log before it calls the command.
- Write a document when the log cannot be read or holds nothing about the work: it says so and writes nothing.
