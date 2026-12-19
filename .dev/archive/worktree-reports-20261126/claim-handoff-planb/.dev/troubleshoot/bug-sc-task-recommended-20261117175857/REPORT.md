# Troubleshoot report: why a worker's approval ask recommends /sc:task

Run mode: condensed Tier 1 (no subagents, no calibrator, no evidence-validator). Citations were read this session.
Status: partial. Tier: 1. Cause: two verified inputs; which one the worker used is UNVERIFIED (no worker transcript read).

## Evidence
- Guard release rule: src/superclaude/hooks/scripts/launch-level-guard.sh:343-347 releases a bound worker when a prompt's first line starts /sc:implement, /sc:task or /task.
- Guard block text names only two: :43-45 "type /sc:implement or /task".
- Design note states all three: docs/designs/issue-pipeline-guard-g2.md:24 and docs/designs/sc-issue-launch-level-hook.md:58.
- Workflow table recommends /sc:task for a small one-file change: ~/.claude/CLAUDE.md:78 and ~/.claude/HOW-WE-WORK.md:16 (source: src/superclaude/core/).
- Nothing in WC-17 (WORKER-CONTRACT.md:59) or the brief (worker-brief.txt) says what the person's approval looks like or forbids naming a command.
- Output style requires "RECOMMENDED ACTION ... exact steps/commands".

## Proposed changes (not applied)
1. WC-17 + brief: the worker's ask names no command; approval is the person's reply to the ask.
2. Level-2 row of src/superclaude/core/CLAUDE.md and HOW-WE-WORK.md: drop /sc:task, then re-sync; update pinning tests.
3. Guard: owner decision whether to also remove /sc:task from the release regex (:347) and docs.
4. Add a test that worker-facing text contains no /sc:task recommendation.
