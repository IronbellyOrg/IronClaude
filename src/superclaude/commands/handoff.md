---
name: handoff
description: "Temporary v0: turn one session log into a handoff document for the agent that resumes the work"
category: workflow
complexity: basic
---

# /sc:handoff - Session log to handoff document (temporary v0)

## Purpose

The coordinator restarts an agent in a worktree and gives the new agent a handoff document made from the prior agent's session log. This command is the small first version of that step. The full command (several logs, scoring, an unattended mode) is a separate issue and is not part of this file.

## Usage

```
/sc:handoff <session-log-path> [--output <file>]
```

- `<session-log-path>` is one session log: a Claude transcript (`.jsonl`) or any text log. Read the whole log, not a summary of it.
- `--output <file>` is where the handoff document is written. Without it the document goes to `.dev/handoffs/<log file name>.md` under the current directory. The command prints the path it wrote, as an absolute path.

## Prompt

Read the session log at the given path and write one handoff document for the agent that will resume this work. Put in it, concisely and in order of importance: the goal and current status, the decisions made and why, the files and branches touched, the commands and tests run with their results, the open problems, and the exact next steps.
State only what the log shows. Never copy a token, password, key or credential into the document: name where one is used, never its value.

## Boundaries

**Will:**

- Read one session log and write one handoff document, then print the path of the document.
- Create the output folder when it does not exist.

**Will Not:**

- Change the log, the code, git or any file other than the handoff document.
- Merge several logs, score a log or pick the most relevant one: the caller picks one log before it calls the command.
- Write a document when the log cannot be read or holds nothing about the work: it says so and writes nothing.
