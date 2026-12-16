# Codegraph grounding

## Run state

- index_state: fresh for projectPath /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild (codegraph_status: 0 added, 0 modified, 0 removed; one pending-resolution warning about references from an interrupted index run)
- checked_at: 2026-12-15T21:21Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild
- access: mcp
- token: graph:not_initialized for every file this plan edits. The scripts and plan files named by the tasks live in the IronFlow repository (planning folder .dev/research/release-planning-20261127/), which has no codegraph index. The Grep, Glob and Read floor was used for all of them. The IronClaude index covers only the published copy of the handoff (.dev/iterations/iteration-4/), which is Markdown and JSON, not code.

## Resolved symbols

- scripts/split4.sh: variables SHARE (WILLIAM_SHARE), nm (login to name table), the jq filter that drops IB-Lea, rule W block in the awk END section, the final sort into plan/SPLIT-ALL.tsv.
- scripts/mapinputs.sh: writes plan/work-map/story-overrides.tsv; the note of a story starts "In Iteration 4" or "Later, not in Iteration 4".
- scripts/check-workmap.py: names list (check 6), check 10 (William and Leandro), nm table (check 11), regexes of check 15, wnot read from plan/william-not.tsv.
- scripts/epic-files4.py: LOGIN table; scripts/by-owner-table.py: epics dict and the Origin label; scripts/work-map.sh: a comment at the epics overview loop.
- Hand-written inputs naming William: plan/work-map/epics.tsv, xlink/XLINK-04, 05, 08, 15, 16, 19, 20, 21, 22, 23, templates/ITERATION-README-TEMPLATE-4.md.

## Dependents

- plan/SPLIT-ALL.tsv is read by mapinputs.sh, work-map.sh (through plan/min50/SPLIT-S.tsv) and check-workmap.py (check 1).
- plan/work-map/work-map.json is read by overview.sh, epic-files4.py and check-workmap.py.
- plan/work-map/iteration-4/ is read by by-owner-table.py (stories.json) and by scripts/check-handoff-regressions.py, and is the folder copied into IronClaude .dev/iterations/iteration-4/.
- plan/work-map/story-overrides.tsv carries each story's note; the note decides Iteration 4 membership for check-workmap.py and epic-files4.py.
- plan/assignee-exceptions.tsv is read by check 11 of check-workmap.py.
- apply-xlink.sh regenerates plan/work-map/connected.tsv, questions.tsv, plan/xlink-same-owner.tsv and plan/xlink-adjustments.tsv from xlink/XLINK-NN.md; it writes no GitHub data.
- Baseline fact: plan/work-map/iteration-4/ and IronClaude .dev/iterations/iteration-4/ are identical today (diff -rq printed nothing, 129 story files each).

## Pre-check

Checked by Glob and Test-Path loop (floor, no index for the IronFlow folder): all 30 files and folders the tasks name exist in the planning folder, including qa/QA-REFRESH-6dec.md, both PR body examples and snapshots/before-william-removal-15dec.

Findings kept for the executor, none edits the plan:
- snapshots/before-william-removal-15dec/ holds only PLAN.md, assignee-exceptions.tsv, evidence-1210, issues-live, person-overrides.tsv, reassign-rows.tsv and theme-owner.tsv. It has no iteration-4-files folder, so Task 1 must create the second snapshot and Task 9 reads its stories.json from there.
- The only script that names ITERATION-4.html is scripts/check-workmap.py (it reads it); no script was found that writes it, so Task 10 records that outcome.
- Dependents of the touched symbols that no task names: scripts/expand-report.sh and scripts/split.sh also mention William; they belong to earlier steps and are left as history on purpose (Constraints).
