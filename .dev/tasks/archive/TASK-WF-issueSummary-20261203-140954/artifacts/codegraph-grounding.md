# Codegraph grounding for TASK-WF-issueSummary-20261203-140954

## Run state

- index_state: not fresh. `codegraph_status` reported "1033 added" files since the last index and 172699 unresolved references from an interrupted index run, so no codegraph lookup was used for citations.
- token: graph:stale (floor used: Grep, Read and Bash grep, each range read before it is cited).
- checked_at: 2026-12-03T14:09Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1143
- checkout HEAD: 27e91dc2d3e70d3da4e1c62e165f54983313793e (same commit the issue's accuracy check used)

## Resolved symbols

| Symbol or path | Where (read in this run) |
|---|---|
| level record read (`read -r -N 13`) | src/superclaude/hooks/scripts/launch-level-guard.sh:264-277 |
| record hard-link at bind (`ll_link_take`) | src/superclaude/hooks/scripts/launch-level-guard.sh:303-317 |
| git subcommand table (`add` in the no-class list) | src/superclaude/hooks/scripts/launch-level-guard.sh:718-732 |
| canonical push check (`LL_RE`, protected names) | src/superclaude/hooks/scripts/launch-level-guard.sh:736-747 |
| class x level decision loop | src/superclaude/hooks/scripts/launch-level-guard.sh:807-830 |
| guard version stamp | src/superclaude/hooks/scripts/launch-level-guard.sh:10 |
| L2 protected refs, record check, decision | src/superclaude/hooks/scripts/launch-level-pre-push.sh:17, 116-137, 144-162, 187-208 |
| L2 version stamp | src/superclaude/hooks/scripts/launch-level-pre-push.sh:2 |
| identity reader of the level word | src/superclaude/hooks/scripts/launch-job-identity.sh:74, 177-186 |
| `publish_pending`, `cmd_pending` | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1664-1699 |
| launch writes the record | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1995-2011 |
| `pending` and `launch` parsers | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2119-2132 |
| required version stamps | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1015-1016 (checks at 1162-1163 and 1380) |
| handoff keeps the branch; SUBMIT_AUTHORIZED | src/superclaude/cli/issue_pipeline/handoff.py:167-176, 528, 623-624 |
| coordinator step H7 (`pending --level <level>`) | src/superclaude/core/WORKER-CONTRACT.md:417 |

## Dependents

- Tests that build records or pin the message ids: tests/hooks/test_launch_level_guard.py (IDS, `_pending`, class x level matrix near lines 783-872, design table comparison against docs/designs/sc-issue-launch-level-hook.md section 9), tests/hooks/test_launch_level_guard_worker.py (pending-nonce tests near lines 338-417), tests/hooks/test_launch_level_guard_with_identity.py, tests/hooks/test_launch_job_identity.py, tests/hooks/test_launch_level_pre_push.py, tests/hooks/test_launch_level_pre_push_records.py, tests/skills/test_issue_orca_worktree.py.
- Docs that must match: docs/designs/sc-issue-launch-level-hook.md (message table around lines 242-243, push-form example near 287), src/superclaude/core/WORKER-CONTRACT.md (H7 at line 417; the full-submit worker exception).

## Pre-check

Floor lookups (Read, Grep), no codegraph. Every file and line range the 7 tasks name was read in this run and exists. Dependents of the touched symbols that no task names: src/superclaude/cli/issue_pipeline/release.py (reads only the existence of `sessions/<id>` and writes `.ok`, lines 73-101, so a second record line does not reach it) and src/superclaude/cli/install_hooks.py (copies the scripts; it has no version text). Not verified: which tests read WORKER-CONTRACT.md text (Task 6 tells the executor to search `tests/`).
