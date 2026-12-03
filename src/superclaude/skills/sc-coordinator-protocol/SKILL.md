---
name: sc:coordinator-protocol
description: "Coordinator startup: load the running Orca's own orchestration guide at run time, stop if it cannot be read, and let the worker contract and the approved plan win over it"
allowed-tools: Bash(bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh:*), Bash(bash .claude/skills/sc-coordinator-protocol/scripts/load-guide.sh:*), Read
---

# sc:coordinator-protocol

Startup protocol for the Orca coordinator session. It reads the orchestration guide of the Orca version that is actually running, keeps the text in context only, and refuses to go on when the guide cannot be read. It holds no copy of that guide. The wave filenames and the refusal code are provisional until the skill-layout and STOP-code issues land.

## Wave 0 — Load the orchestration guide

Run the loader once, first, before any other step of this skill:

```bash
bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh
```

In a development checkout, run `bash .claude/skills/sc-coordinator-protocol/scripts/load-guide.sh` instead. The full rules, the exit codes and the precedence rule are in `refs/wave-0-load-guide.md` (installed at `~/.claude/skills/sc-coordinator-protocol/refs/wave-0-load-guide.md`; project copy `.claude/skills/sc-coordinator-protocol/refs/wave-0-load-guide.md`). Read that file now.

- Exit 0: the guide text is on standard output; keep it in context only and go to Wave 1.
- Exit 3 or 4: stop here. Do not start any worker. Report the refusal code named in the reference, with the reason, to the person.

## Wave 1 — Follow the guide under the precedence rule

Starts only after Wave 0 succeeded.

Follow the supervised loop, the task-spec requirements and the completion accounting of the loaded guide. Where the guide allows more than `~/.claude/WORKER-CONTRACT.md` or the approved plan allows, the contract and the plan win. This wave adds no Run lookup and no per-step verb list; those belong to other coordinator steps.

## Boundaries

**Will:**

- Run the loader first, and stop on exit 3 or 4 without starting any worker
- Keep the guide text in context only
- Let the worker contract and the approved plan override any broader permission in the guide

**Will Not:**

- Store, copy or paraphrase the guide in a file
- Retry a failed load in a loop
- Start a worker before Wave 0 has succeeded
