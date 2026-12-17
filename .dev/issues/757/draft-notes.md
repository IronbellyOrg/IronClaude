# Draft notes

Leave a list empty (write "None") when there is nothing to report. The orchestrator asks the user one question only when either list has an item.

## New material

- Assumption: the outside task reuses the sweep package's collectors rather than adding new probes (source: src/superclaude/cli/sweep/commands.py:269 — `probes.collect` is the read step of `sweep run`).
- Assumption: the state file lives under `.dev/`, like the sweep reports (source: src/superclaude/cli/sweep/commands.py:101-103 — output confined to `<root>/.dev/sweeps/`).
- WC-16 assigns the sweep duty to the coordinator and explicitly says "Phase 1 adds this duty, not a scheduler" (src/superclaude/core/WORKER-CONTRACT.md:290).
- The coordinator's wait is `orca orchestration check --wait --types ... --timeout-ms 300000` and it re-arms on expiry (src/superclaude/core/WORKER-CONTRACT.md:102, 290).
- `orca terminal send` exists as a typed wake channel into a session terminal (src/superclaude/core/WORKER-CONTRACT.md:136).
- A cron-entry pattern already exists in the issue watcher: one cron entry runs a sweep, absolute paths because cron has no PATH, `flock -n` skips overlapping ticks (src/superclaude/cli/issue_watch/dispatch.py:3-10, 367, 451).
- `CronCreate` is already allowlisted in sc-issue-protocol's orca_worktree.py (src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:890).
- The sweep package keeps exactly one writing function, `_publish`, writing only report files (src/superclaude/cli/sweep/commands.py:1-9, 153-208).
- Related issues chosen from the scout's duplicate list: #716, #717, #755, #751, #450, #706, #725 (source: <D>/scout.md).

## Contradictions

- None
