---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261211-015109
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Make the ccsession Orca tab-map writer finish inside its 5 second hook limit

Source: ./source.md
Goal: ccsession --orca-tab-session writes a new Orca session's tab file well inside the 5 second hook limit however many tab files already exist, so new Orca sessions are entered in the tab map again.

## Constraints

- The only product files that change are src/superclaude/skills/ccsession-tag/ccsession (the function orca_tab_session and one new helper beside it) and tests/unit/test_ccsession_tag.py.
- The tab file format stays three lines: session id, launch folder, terminal handle. The functions session_saved and orca_tab_reopen are not changed.
- The repo copy under src/superclaude/ is the source of truth. The installed copy under the home folder is not edited by hand, and nothing under .claude/ is staged.
- The hooks run orca_tab_session under a 5 second limit, so every scan inside it is one process for all tab files, never one process per file.

## Phase 1: Write the own entry before any scan

## Task 1: Write the own tab file first in orca_tab_session

In src/superclaude/skills/ccsession-tag/ccsession, function orca_tab_session (lines 744 to 775): after lock_list succeeds, write the own tab file (the mktemp, printf and mv step now at lines 771 and 772) before any scan of the other tab files, and keep the "already so" early return at line 761 and the lock release at line 773. Remove the per-file loop at lines 764 to 770 from this position; Tasks 2 and 3 replace its two jobs (duplicate removal and dead-entry pruning). The exit status stays 1 when the write fails and 0 otherwise.

Acceptance criteria:
- In orca_tab_session the write of the own file appears before any code that reads another tab file, and the file at the path given by orca_tab_file holds the three lines session id, launch folder and terminal handle exactly as before.
- Running the hook-side command with the shell stopped right after lock_list returns (for example by a test that makes the next command in the function fail or by a timeout of a scan added in later tasks) still leaves the own tab file on disk.
- session_saved (lines 411 to 414) and orca_tab_reopen (lines 777 to 803) are byte-identical to before.

## Phase 2: Remove duplicates in one process

## Task 2: Remove other tabs that hold the same session with one grep

Depends on: Task 1

In orca_tab_session, after the own file is written, remove every other tab file whose first line equals the session id, using one process over all tab files: grep -lxF -- "$session" over the files of the tabs folder, then rm -f of each hit except the own file. The comparison must be exact (no partial match) and must tolerate an empty or missing result. This keeps the rule in the function comment: a session belongs to one tab, so two tabs never reopen it.

Acceptance criteria:
- With a second tab file in the tabs folder whose first line is the same session id, a run of ccsession --orca-tab-session for the own pane removes that second file and keeps the own file.
- A tab file whose session id differs, even by one character or because the id is a prefix of the other, is kept.
- The scan starts one grep process, not one process per tab file (the function contains no per-file head or session_saved call for duplicate detection).

## Phase 3: Throttle the dead-entry prune

## Task 3: Add a throttled one-pass prune of tab files whose session has no transcript

Depends on: Task 1

In src/superclaude/skills/ccsession-tag/ccsession add one helper next to orca_tab_session and call it from orca_tab_session after Task 2's removal, still under the lock. The helper runs at most once per 10 minutes: a stamp file (a dot-named file in the tabs folder, so the tab glob skips it) is checked with find -mmin and touched when the prune runs. When it runs it does one pass: list the transcript ids with one listing of the projects folder (the PROJECTS_DIR variable, files named after the session id with the .jsonl suffix), list each tab file's first line in one process (awk or head -q -n1), and remove the tab files whose id is missing from the transcript ids. It never removes the own file and never removes a tab file modified in the last 10 minutes, because a new session's transcript may not exist yet at the time its hook runs. The helper uses no associative arrays (macOS ships bash 3.2) and starts no process per tab file.

Acceptance criteria:
- With a tab file older than 10 minutes whose session has no transcript under the projects folder, a run removes that tab file; with the same file younger than 10 minutes it is kept.
- A second run within 10 minutes does not scan again: a dead entry added after the first run is still there after the second run, and the stamp file exists in the tabs folder.
- With a tab map of 1500 entries and 700 project folders, ccsession --orca-tab-session finishes in well under the 5 second hook limit (the target on the test machine is under 1 second) and the own tab file exists.

## Phase 4: Regression tests and source-of-truth checks

## Task 4: Add regression tests for the writer in tests/unit/test_ccsession_tag.py

Depends on: Task 1, Task 2, Task 3

In tests/unit/test_ccsession_tag.py, next to test_orca_tab_record_follows_the_launch_folder_and_worktree (around line 2739), add tests for ccsession --orca-tab-session using the helpers that file already has: a large map (1500 generated tab files and 700 generated project folders) that must finish inside a generous time bound (for example 3 seconds) with the own file present; the own file surviving a run that is killed after the lock (the own entry is written before any scan); a duplicate session id on another pane being removed; a dead entry older than 10 minutes being pruned and a younger one kept; and the stamp throttle (no second prune within 10 minutes). The existing test test_orca_two_tabs_never_reopen_the_same_session (lines 2689 to 2712) changes for the new prune and its 10 minute guard (F1): it ages the dead tab file past 10 minutes with os.utime and removes the stamp file before its last _tab_runs call, and its assertion stays unchanged. Then run the whole ccsession test file and the repo checks for the changed skill.

Acceptance criteria:
- The new tests fail on the previous orca_tab_session (the large-map test exceeds its bound there) and pass on the new one.
- uv run pytest tests/unit/test_ccsession_tag.py passes with no previously passing test failing, including test_orca_two_tabs_never_reopen_the_same_session after the change to it (F1).
- ruff check and ruff format --check report nothing for tests/unit/test_ccsession_tag.py.
- make sync-dev followed by make verify-sync reports that src/superclaude/skills/ccsession-tag and its .claude copy agree, and git status shows nothing under .claude/ staged.

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)
