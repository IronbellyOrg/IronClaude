# Codegraph grounding

## Run state

- index_state: fresh for projectPath /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild (read in the first run of this work, package TASK-WF-planTheWorkInThe-20261215-212052; this regeneration did not run a second readiness check)
- checked_at: 2026-12-15T21:21Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild
- access: mcp
- token: graph:not_initialized for every file this plan edits (the scripts and plan files are in the IronFlow repository, which has no codegraph index). Grep, Glob and Read were the floor.

## Resolved symbols

Same as the archived first package, plus these found by its review and re-read here: scripts/check-workmap.py check 2 (lines 60 to 83), check 10 (lines 202 to 212), check 11 (lines 214 to 233), checks 6 and 15 regexes; scripts/check-handoff-regressions.py line 38 (epic count) and line 50 (message); plan/work-map/start-waits.tsv (a row for #869); snapshots/before-william-removal-15dec/ (flat, no handoff folder).

## Dependents

- check 5 of scripts/check-workmap.py reads plan/work-map/start-waits.tsv, so a moved story must leave that file.
- scripts/check-handoff-regressions.py is run on the published handoff and on the rebuilt folder.
- The new check 21 reads every file of plan/work-map/iteration-4/ and depends on the README sentence of templates/ITERATION-README-TEMPLATE-4.md line 3.

## Pre-check

The files, scripts, check numbers and line ranges the tasks name were read in the first review and in the evidence validation of its findings (41 of 41 citations held). Nothing new is claimed here beyond those facts. Review of this package: artifacts/reflect-1/ (review 2 of 3).
