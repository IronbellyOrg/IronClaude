## Accuracy check for #823

**Verdict:** out_of_date

Checked against `origin/integration` at d06928211, and the pull requests merged since the issue was opened (194, list truncated: no).

The issue body already carries a 2026-12-03 relevance note. Two of its present-tense statements are still stale: the line number of the contradiction, and the status of step U2. The work itself (the full runbook rewrite) is still needed and not built.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "The full rewrite in this item is not built yet." | still true | `docs/designs/issue-watcher-setup.md` still opens with "`enabled` stays `false` until a live test ... has passed" (line 5); sections 14.1 and 17 still disagree. |
| 2 | "The contradiction between section 14.1 / 14.2 ... and section 17 ... is still in the runbook (section 14.2, line 753 on `origin/integration`)" | changed (the contradiction is still there; the line number is wrong) | Line 753 now falls inside section 13 ("While enabled", lines 738 to 755). Section 14.2 starts at line 829 and holds the contradiction sentence at line 838; section 14.1 states the manual gate at line 760; section 17 starts at line 912 (step 2 at line 917 sets `enabled` to true). |
| 3 | "steps U5, U9 and U11 wait for an Orca restart and U2 has no PASS yet" | changed (U2 now has a PASS; U5, U9, U11 still wait) | `docs/designs/issue-watcher-live-test.md` Part B records "U2: PASS (normal launch, 2026-12-02 19:28 to 19:30 UTC, disposable issue 1098 ...)" (line 132) and "Still NOT RUN: U5, U9 and U11" (line 134). PRs #1092, #1097 and #1116 ("Record the U2 PASS from a normal watcher launch", merged 2026-12-03T06:10:58Z). |
| 4 | "it ... says that the live test of section 14.1 'has NOT been run', and marks most permission-mode rows `unobserved`" | still true | `docs/designs/issue-watcher-live-test.md:3` ("has NOT been run"). |
| 5 | "The retry live test (issue 819, closed) is recorded in it as Part A and Part B" | still true | live-test record lines 101 (Part A) and 118 (Part B); #819 is CLOSED. |
| 6 | "The runbook sections that point at that record are 8.5, 14.1, 14.2 and 16, and section 17 is the automatic path." | still true | Setup doc headings: 8.5 line 382, 14.1 line 758, 14.2 line 829, 16 line 896, 17 line 912. |
| 7 | "Issue #774 (open) leaves that contradiction to this item." | still true | #774 is OPEN. |
| 8 | "Issue #818 (W10 ...) is closed as completed" | still true | #818 is CLOSED, COMPLETED. |
| 9 | "The work report entry ... (issue #795) was closed as not planned on 2026-12-02" | still true | #795 is CLOSED, NOT_PLANNED. |
| 10 | "No file with that name [issue 442 runbook] exists in `docs/designs` on `integration`" | still true | `git ls-tree` of `docs/designs` on `origin/integration` has no path containing "442". |
| 11 | Plan files exist on `integration`: SPEC.md, DECISIONS.md, FOLLOW-UPS.md, `debates/*/VERDICT.md`, `sections/section-01.md` to `section-14.md` | still true (existence checked for SPEC.md, DECISIONS.md, FOLLOW-UPS.md, section-01.md and section-14.md; the debates folder and the other twelve section files were not listed) | `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`, `.../DECISIONS.md`, `.../spec/FOLLOW-UPS.md`, `.dev/implement/reference-our-research-a-3463b8ef/sections/section-01.md`, `section-14.md` all present. The count "43 recorded decisions" was not re-counted. |
| 12 | "S13-F22: SPEC.md:69 'PR B (coordinator skill) and PR E (runbook rewrite) are unbuilt.'" | still true | `SPEC.md:69` ends with that sentence. |
| 13 | "S13-F22: SPEC.md:569 gates PR E on the design amendment" | still true | `SPEC.md:569`: "no builder starts PR B or PR E before it merges". The amendment is the `docs/designs/orchestrator.md` one; FR-68 (line 325) and line 389 add that PR 700 superseded PR 681 and that restoring it needs an owner-reviewed amendment. |
| 14 | "The runbook has been updated piece by piece since this item was written (... PRs 968, 1015, 1027, 1031, 1066, 1097)" | changed (more edits since) | Further runbook PRs listed in the scout: #1092 and #1116 (live-test record and setup doc). 21 commits touch `docs/designs/issue-watcher-setup.md` since 2026-11-24. |
| 15 | Owner decision of 2026-11-18: switching on is automatic, live-test record stays an owner check | still true | `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 106 and 107; `src/superclaude/cli/issue_watch/first_run.py` exists. |
| 16 | Comment of 2026-11-26: findings file permalink under `.dev/issuecleanup/b/12/823/findings.md` (PR 860) | not checked | Permalink by commit SHA; not read. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1116 | Record the U2 PASS from a normal watcher launch | `docs/designs/issue-watcher-live-test.md`, `docs/designs/issue-watcher-setup.md` | The issue says U2 has no PASS; it now has one. |
| #1097 | Record the retry live test, Part B | `docs/designs/issue-watcher-live-test.md`, `docs/designs/issue-watcher-setup.md` | Adds Part B; the runbook text it changed shifts line numbers. |
| #1092 | Read operation id and record live test Part A | `docs/designs/issue-watcher-live-test.md`, `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher.md`, issue-watch launch code and tests | Adds Part A; the operation-id path is fixed to `result.operationId`. |

<!-- sc:issue:accuracy-check -->
