# Codegraph grounding: TASK-WF-issueSummary-20261203-234545

Carried over unchanged from the package this one repairs (`TASK-WF-issueSummary-20261203-231929`, archived); the repair changed only Task 9 and the slug line, so the resolved symbols and the pre-check below still hold.

## Run state

Copied from the first package of this run (`TASK-WF-issueSummary-20261203-222116`, archived and superseded); the readiness check runs once per run and was not repeated for the regenerated or the repaired package.

- index_state: absent
- checked_at: 2026-12-03T22:21Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-823
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-823
- access: none (no `codegraph_*` tool listed in this session)
- tokens: graph:absent
- Floor used: Read, grep through Bash (the Grep tool failed with `EACCES` on `rg`), Glob. The target is a Markdown runbook, so the floor is normal evidence.

## Resolved symbols

Resolved by Read of live files in this worktree (branch `ironbelly/issue-823`), re-confirmed by the evidence-validator of the first review:

| Named in the source | Resolved to |
|---|---|
| Runbook | `docs/designs/issue-watcher-setup.md`: section 0 (line 3), 1.4 (heading line 51; "five commands" line 59), 8.5 (382, text 384), 8.6 (388, text 390), 11.4 (653, state paragraph 655), 14.1 (758; gate sentence line 760), 14.1.1 (line 797 "only in section 8.6"), 14.1.2 (799), 14.2 (829; contradiction sentence line 838), 15.3 FU-8 (886), 16 (896; live-test item 903), 17 (912; step 2 line 917) |
| Live-test record | `docs/designs/issue-watcher-live-test.md`: Part A (101), Part B (118), `U5/U9/U11: NOT RUN` (112-114), U2 PASS line (132), "Still NOT RUN" (134) |
| First-run check | `src/superclaude/cli/issue_watch/first_run.py`: `_enable` (157), `already_enabled` early return (196), status values `enabled`, `failed`, `already_enabled` (61) |
| First-run caller | `src/superclaude/cli/issue_watch/dispatch.py` imports `first_run` at line 47 and calls it at 429 and 443; `cycle.py` is not a caller |
| CLI commands | `src/superclaude/cli/issue_watch/cli.py`: `once` (118), `status` (204), `check-config` (229), `init-state` (263), `reset` (344), `run-all` (468) |
| Retry gate | `src/superclaude/cli/issue_watch/launch.py` `AUTO_RETRY_ALLOWED = False` (107); `tests/issue_watch/test_auto_retry_gate.py` needs recorded PASS lines for U1, U2, U9 |
| Owner decision of 2026-11-18 | `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 106 and 107 |
| Design-amendment gate | `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` lines 69 and 569 (line 389 says the `orchestrator.md` file is gone, superseded by PR 700; binding force is the owner's to confirm) |

## Dependents

Files that cite the runbook or the live-test record (found with `grep -n "issue-watcher-setup"`):

- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 1077, 1743, 1991 cite runbook line numbers (`:5`, `:202`, `:282`, `:384`); the file is a living document (lines 62, 88-95).
- `docs/designs/issue-pipeline-fu1.md` lines 5 and 86; `docs/designs/issue-watcher-status-pipelines.md` lines 137 and 170; `docs/designs/issue-watcher.md` lines 3, 30, 160, 687, 734, 796, 891, 969; `docs/designs/issue-watcher-zero-setup-coder-handoff.md` line 62; `docs/designs/issue-watcher-live-test.md` (cites runbook sections inside its own text).
- `docs/user-guide/cli-groups.md` line 78 links the file by path only.
- Tests: `tests/issue_watch/test_auto_retry_gate.py` (reads the record), `tests/docs/test_watcher_docs_wording.py` (pin-test pattern), `tests/issue_watch/test_first_run.py`, `test_dispatch.py`, `test_cycle.py`, `test_module_boundaries.py` (only under option (b)).

## Pre-check

Run 2026-12-03 (grep and Read floor, `graph:absent`), read-only, on the regenerated plan:

- Every repo path the plan names in full exists (the runbook, the live-test record, the six citing documents, `first_run.py`, `dispatch.py`, `cli.py`, `launch.py`, `requirements.md`, SPEC.md, the existing tests). The only paths a bare pattern search reported missing are package-relative artifacts a task writes (`decisions.md`, `option-b-rule.md`, `gate.md`), the pin test Task 8 creates (`tests/docs/test_watcher_runbook_unified.py`) and bare file names used in prose.
- Symbols and lines resolve: `_enable` (`first_run.py:157`), `already_enabled` early return (`:196`), `AUTO_RETRY_ALLOWED = False` (`launch.py:107`), `first_run` import and calls (`dispatch.py:47`, `:429`, `:443`), six commands in `cli.py` (118, 204, 229, 263, 344, 468). Runbook lines 51, 59, 384, 390, 655, 760, 797, 838, 886, 896, 903, 912 hold the text the tasks name. Live-test record lines 112-114 are the three NOT RUN lines, 132 the U2 PASS, 134 the "Still NOT RUN" line.
- Dependents are real: the architecture reference lines 1077, 1743, 1991 cite `issue-watcher-setup.md:5`, `:5,202,282` and `:384`.
- Dependents of the touched symbols that no task names: none found. Not enumerated: other callers of `first_run` outside `src/superclaude/cli/issue_watch/` (the Grep tool was unavailable; grep through Bash found only `dispatch.py` importing it).
