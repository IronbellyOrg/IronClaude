---
name: triage
description: "Sort incoming issues into queues."
---

# Triage

Maintainers: edit src/superclaude/skills/triage/SKILL.md, then run `make sync-dev`.

## Steps

1. Read the helper definition at src/superclaude/agents/triage-helper.md to confirm it exists before dispatching it.
2. Send each new issue to the helper with its title and body.
3. Place the issue in the queue the helper names and record the choice.
