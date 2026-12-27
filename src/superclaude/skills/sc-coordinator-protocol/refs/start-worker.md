# Wave 2: Start the worker

Scaffolding: this file is a placeholder. The wave body was moved out of issue 716: its first version is owned by issue 1158 and its full design by issue 1159.

Purpose: start one supervised worker for one issue and check that its launch was bound.
Commands: `orca orchestration worker-start`, `superclaude coordinator state` (SPEC lines 144 to 149; the coordinator verb is not built yet).
Names: the issue worktree is named as `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", says; a child worktree keeps its generated name, an exception that section lists under "Also allowed as named".
Template: none
Ends when: the worker is running and its pending launch file is gone; otherwise the coordinator stops and escalates.
