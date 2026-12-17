# Reviewer card 3 (persona: refactorer; requested class: opus; reviewer_model_self_report: claude-gw-tier1a)

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222116/TASK-WF-issueSummary-20261203-222116.md` (plan line numbers below refer to it).

## Findings

| id | grade | label | location (file:line) | claim | consequence if corrected |
|---|---|---|---|---|---|
| F1 | Blocking (Decision) | HIGH | plan:46 | Task 2's check is written against the whole file: "the file has no remaining sentence saying `enabled` stays `false` until the live test has passed". That sentence is also in section 14.1 (docs/designs/issue-watcher-setup.md:760), which plan:79 gives to Task 5, and Task 5 runs after Task 2 (plan:77). Under option (a) Task 2's check fails as written unless Task 2 also edits Task 5's lines. | Limit Task 2's check to sections 0 and 17, or move the whole-file check to Task 5. |
| F2 | Blocking (Decision) | HIGH | plan:115-120 and plan:128 | No task opens the pull request. Task 8 (Phase 5) ends blocked whenever no pull request exists for the branch, and its check needs `gh pr view <number>` to return one. Task 8 is placed before Task 9 (Phase 6), so in a single pass the run predictably stops before Task 9's pin test and its test run. | Move Task 8 to the end, after the pull request is opened, or make Task 9 not wait behind it. INF-003 still depends on Task 8. |
| F3 | Medium | MEDIUM | plan:83, plan:55, docs/designs/issue-watcher-setup.md:903 | Task 5's check requires section 16 to give the same answer on who checks the live-test record, but Task 5's body never names section 16 and `Depends on: Task 2, Task 4` leaves out Task 3. Task 3's checklist (plan:55) leaves out the live-test record item (runbook line 903) and the set-enabled and cron items (lines 909-910). | Add Task 3 to Task 5's dependencies and name section 16 in Task 5, or keep the owner live-test check in Task 3's list. |
| F4 | Medium | MEDIUM | plan:21, plan:30 | The constraint says "Task 1 confirms" that only one item edits the 14.1/17 lines, but neither Task 1's body nor its checks (plan:33-35) say the run ends blocked if issue 774 still claims those lines. | Add a stop rule to Task 1. |
| F5 | Medium | MEDIUM | plan:22, plan:68 | The Scope constraint lists runbook text, citations, one record line and one pin test; under option (b) Task 4 changes `src/superclaude/cli/issue_watch/first_run.py` and `tests/issue_watch/test_first_run.py`, which that list excludes. | Add the option (b) code change to the Scope list. |
| F6 | Medium | MEDIUM | plan:68 | Under option (b) the check is defined only as "until the live-test record records what the owner decision requires"; the plan does not say which result lines or rows the code must read (the manual condition is at runbook line 838) nor how the record file is located at runtime. | Cite the condition at runbook line 838 as the rule to enforce and say how the record is located. |
| F7 | Medium | MEDIUM | docs/designs/issue-watcher-setup.md:59; src/superclaude/cli/issue_watch/cli.py:468 | Runbook section 1.4 says `--help` lists five commands, but the CLI also has `run-all` (six commands: cli.py lines 118, 204, 229, 263, 344, 468). No task rewrites section 1.4 and Task 2's command check (plan:47) covers only the text Task 2 rewrites. | Add section 1.4 to Task 2. |
| F8 | Note | LOW | plan:73 | Task 4 calls `dispatch.py` and `cycle.py` "the callers of `first_run`"; only `dispatch.py` calls it (src/superclaude/cli/issue_watch/dispatch.py:47, :429, :443); `first_run.py:39` imports `cycle`. | Wording fix. |
| F9 | Note | LOW | plan:102, plan:109 | "five documents" versus "the seven files above"; both counts are true. | Wording fix. |
| F10 | Note | LOW | plan:46, plan:48, plan:130 | Task 2 allows two forms for section 17; "sections 0 and 9" and Task 9's "the heading that holds the automatic path" do not say which heading is meant. | Name the target heading once in Task 2. |
| F11 | Note | LOW | plan:22, plan:126-135 | Task 9's pin test is not asked for by the source but is declared in Scope and follows the existing pattern at tests/docs/test_watcher_docs_wording.py:8-17; treated as justified. | None needed. |

## Coverage verdict

- INF-001 covered (Tasks 2, 3, 5, 6; gaps F1, F3, F7).
- INF-002 covered (Tasks 4, 5; gap F6).
- INF-003 covered in substance (Task 8) but order broken (F2).
- INF-004 covered (plan:19-21, Task 1, Task 6 gate line 92); issue 774 stop rule missing (F4). Tasks 2 to 5 may edit the runbook before the live test. This is acceptable because nothing merges before Tasks 8 and 9. (Sentence restored by the orchestrator: it is in the reviewer's returned card and was dropped when the card was first saved.)
- Orchestrator's suspicions answered by this reviewer: Task 4 being conditional is acceptable (it always writes `task4-skipped.md` under option (a), so Task 5's dependency holds); the Constraint "Keep section numbers stable" (plan:24) allows a move as long as citations are updated, so it does not conflict with Task 2.

## Scope checked

Whole plan (lines 1-135), source.md, tests/docs/test_watcher_docs_wording.py; runbook lines 1-99, 330-399, 740-927; first_run.py 1-40 and 150-209; greps for callers of `first_run`, commands in cli.py and "section 17" references; live-test record lines 112, 132, 134; plan-writing rules checked (no status field, no checkboxes, repo-relative paths, no read-only or verify-only tasks, no bulk tasks). Not read: runbook lines 100-329 and 400-739 in full, and the analysis file outside the worktree.
