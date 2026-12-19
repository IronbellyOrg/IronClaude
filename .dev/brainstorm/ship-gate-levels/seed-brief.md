---
topic: "Enable Worktree and Full launch levels in the issue watcher without the blanket GOVERNED_LEVELS_ALLOWED gate, keeping guardrails"
domain: architecture
strategy: systematic
depth: quick
proposals_target: 2
handoff_target: none
created: 2026-11-24
---

# Seed Brief: ship-gate-levels

## Problem Statement
The watcher's ship gate is one boolean, `GOVERNED_LEVELS_ALLOWED = False`
(`src/superclaude/cli/issue_watch/launch.py:48`), checked once in `cycle.py:1031-1036`.
While False, Pipeline Worktree, Full and Full Submit end `level_gated`. The owner wants
Worktree and Full launched for automated workflows without the blanket gate, and keeping
every guardrail the gate protects. Full Submit is out of scope unless trivially safe.

## Known Context (verified by reading the files, see enrichment/codebase-context.md)
- The gate is a code constant by design: the config folder is not tamper-protected.
- A coupling test (`tests/hooks/test_launch_level_observations.py:82-104`) forbids
  flipping it while OB-H1 item 1, OB-H1 item 5, OB-H2 or OB-H3 are pending (all skipped).
- The design docs already say a per-level split "stays an owner option"
  (`docs/designs/issue-watcher-status-pipelines.md:104`).
- The watcher does not launch the governed agent itself. It launches an ungoverned claim
  session (`/sc:issue --claim N --pipeline <level> --stage <s>`), which creates a worktree
  and launches the governed agent through `orca_worktree.py`.
- The launch-level guard grid blocks commit, push, PR, issue/label/project write, merge,
  escape (orca, claude, tmux) and tamper at Worktree and Full. It does NOT gate local
  Edit/Write (design O-8, default "no").

## Constraints
- No config key or environment variable may be the switch.
- No outward action without the typed go in chat; no self-approval.
- Guard observations must be run, not waived.
- Full Submit stays closed.

## Success Criteria
- One recommended option, with exact files for a later change and the tests that prove it.
- Unverified claims marked.

## Open Questions
- Does the owner accept running OB-H1/H2/H3 once on a test issue as the price of opening?
- Is the docs drift on "Full makes one local commit" to be fixed in docs or in the guard?
