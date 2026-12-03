# Codegraph grounding: TASK-WF-issueSummary-20261203-222116

## Run state

- index_state: absent
- checked_at: 2026-12-03T22:21Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-823
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-823
- access: none (no `codegraph_*` tool is listed in this session; `codegraph_status` returned "No such tool available")
- tokens: graph:absent
- Floor used: Read, Grep (the Grep tool failed with `EACCES` on `rg`, so `grep` through Bash was used), Glob. The target of this plan is a Markdown runbook, so the floor is the normal evidence.

## Resolved symbols

Resolved by Read of the live files in this worktree (branch `ironbelly/issue-823`, base d06928211):

| Named in the source | Resolved to |
|---|---|
| Runbook | `docs/designs/issue-watcher-setup.md`: section 0 (line 3), 8.5 (382), 8.6 (388), 11.4 (653), 13 (738), 14.1 (758, gate sentence at line 760), 14.1.2 (799), 14.2 (829, contradiction sentence at line 838), 15.3 FU-8 (886), 16 (896), 17 (912, step 2 at line 917) |
| Live-test record | `docs/designs/issue-watcher-live-test.md`: Part A (line 101), Part B (118), U2 PASS line (132), "Still NOT RUN: U5, U9 and U11" (134), "Not observed" (136) |
| First-run check | `src/superclaude/cli/issue_watch/first_run.py`: `_enable` (line 157) rewrites the config with `enabled: true`; the already-enabled early return is at line 196; the result type `FirstRunResult` has status `enabled`, `failed` or `already_enabled` (line 61) |
| Owner decision of 2026-11-18 | `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 106 and 107 |
| Plan gate for "PR E" | `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` lines 69 and 569 (named in the accuracy check; not re-read by this run) |
| Retry gate | `src/superclaude/cli/issue_watch/launch.py` `AUTO_RETRY_ALLOWED` (False); `tests/issue_watch/test_auto_retry_gate.py` requires a recorded PASS for U1, U2 and U9 in the live-test record |

## Dependents

Files that cite the runbook or the live-test record by section number or anchor (found with `grep -n "issue-watcher-setup"`; the Grep tool was unavailable):

- `docs/designs/issue-pipeline-fu1.md` line 5 (cites sections 8.5 and 14.1) and line 86 (cites section 14.1.2).
- `docs/designs/issue-watcher-status-pipelines.md` line 137 (names the runbook in a file list) and line 170 (cites a runbook section).
- `docs/designs/issue-watcher.md` lines 3, 30, 160, 687, 734, 796, 891 and 969 (cites by path and by section).
- `docs/designs/issue-watcher-zero-setup-coder-handoff.md` line 62 (cites approvers text).
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 1077, 1743 and 1991 (mentions by path).
- `docs/user-guide/cli-groups.md` line 78 (links the file by path only).
- `docs/designs/issue-watcher-live-test.md` cites runbook sections 8.5, 14.1, 14.1.2, 14.2, 15.1 and 15.3 inside its own text.
- `tests/issue_watch/test_auto_retry_gate.py` reads the live-test record and needs a line that starts with the step id and records PASS (U1, U2, U9).
- `tests/docs/test_watcher_docs_wording.py` is the existing pin-test pattern for watcher docs (reused by the plan's last task).
- `tests/issue_watch/test_first_run.py` covers `first_run.py` (touched only if the owner picks the "check in first_run" option of decision 2).

## Pre-check

Run 2026-12-03 (Grep and Read floor, no codegraph; `graph:absent`):

- All 17 files the tasks name exist (runbook, live-test record, five citing docs, `first_run.py`, `launch.py`, five test files, `requirements.md`).
- Symbols resolve: `_enable` (`first_run.py:157`), `already_enabled` early return (`first_run.py:196`), `AUTO_RETRY_ALLOWED = False` (`launch.py:107`), `run-all` command (`cli.py:468`), headings 8.5 (line 382), 8.6 (388), 14.1 (758) and 14.2 (829) of the runbook.
- Listed dependents are real: `test_dispatch.py` (14 mentions of `first_run`) and `test_cycle.py` (1) cover the callers of `first_run`; the citing docs hit by `grep -n "issue-watcher-setup"` are the ones Task 7 names.
- Correction made during the pre-check: `first-run.txt` is already named at runbook line 177 (section 3.3), so the Task 9 pin test checks the position of the automatic-path heading before `## 2. The configuration file`, not the first mention of `init-state`.
- Dependents of the touched files that no task names: none found. The Grep tool failed (`EACCES` on `rg`), so the dependents of `first_run.py` outside `tests/issue_watch/` were not enumerated; Task 4 is skipped unless the owner picks option (b), and its acceptance runs the three test files that call `first_run`.
