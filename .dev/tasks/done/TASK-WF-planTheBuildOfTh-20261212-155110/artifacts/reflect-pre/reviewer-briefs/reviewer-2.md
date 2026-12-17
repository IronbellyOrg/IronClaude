## T1 card excerpt

### Coverage matrix (UC-1)

Pass 1 (regex IDs): zero IDs in the spec, so parsed total is 0 and `coverage_pct` is null. Pass 2 (inferred rows, each a verbatim quote of `source.md:1`):

| Row | Quote (verbatim, source.md:1) | Matched to | Method |
|---|---|---|---|
| INF-001 | "Source of truth: @.dev/designs/20261210-post-release-update/design.md (edits E1 to E24, tests T1 to T4, sections 2 to 7.1, 9 and 12; section 4.2 gives the order inside the pull request)." | Constraints bullet (plan line 19), Tasks 1 to 18 "Covers design section ..." | containment |
| INF-002 | "Also read @.dev/designs/20261210-post-release-update/summary.md, the brainstorm @.dev/brainstorms/20261210-post-release-update/merged-requirements.md, @.dev/issues/1270/issue-summary.md and @.dev/issues/1270/accuracy-check.md, and the sibling designs" | none (only summary.md is named, plan line 19) | none |
| INF-003 | "The work is mostly deletion and rewording of text in 16 existing files plus four new tests;" | Goal line and Constraints (plan lines 15 and 20) | containment |
| INF-004 | "cite lines by text, not number (design section 4.5 lists what moved)." | Constraints bullet (plan line 21) | containment |
| INF-005 | "Shared files (never-as-worker sentence, routing rows, changelog, commands.md) are also edited by issues 1267, 1269 and 1321: keep every addition of the others." | Constraints bullet (plan line 25) | containment |
| INF-006 | "Branch is clayphi/issue-1270 from the development tip." | none | none |
| INF-007 | "Do not open a pull request, do not push, do not stage .claude/ mirrors." | Constraints bullet (plan line 24) and Task 18 criteria (plan line 259) | containment |

Union totals: 7 rows, 5 matched, 2 unmapped (INF-002, INF-006). `coverage_pct_union` 0.7143. INF-002 is an instruction to the planner (read these inputs); INF-006 is an environment fact. Neither is a product requirement.

### Design edit-row map (extra grounding for the qa reviewer)

Every design edit row and test appears in a task: E16, E17, E18 in Task 1 (plan lines 30 to 39); E1 to E4 in Task 2 (43 to 55); E5, E6 in Task 3 (57 to 68); E7 in Task 4 (70 to 80); E8 in Task 5 (84 to 95); E19 in Task 6 (97 to 107); E9 to E11 in Task 7 (111 to 121); E12 in Task 8 (123 to 133); E13 in Task 9 (135 to 144); E14 in Task 10 (146 to 156); E15 in Task 11 (158 to 168); T1, T2 in Task 12 (172 to 183); T3, T4 in Task 13 (185 to 196); E20, E21 in Task 14 (200 to 211); E22 in Task 15 (213 to 223); E23 in Task 16 (225 to 234); E24 in Task 17 (236 to 246); design section 4.2 step 5, section 4.3 last sentence and section 5 in Task 18 (250 to 261). The delivery order of design section 4.2 (deletions, then E1 to E15 and E19, then tests, then E20 to E24, then sync and run line) equals the task order.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-12T15:57:04Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/release-post-release-update projectPath=/home/coder/workspaces/worktrees/IronClaude/release-post-release-update

The whole plan, the source and the design are readable at the paths below; audit them in full, not only the hunks:

- plan: `.dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md`
- source (the spec body, whole file): `.dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/source.md`
- design: `.dev/designs/20261210-post-release-update/design.md`

### .dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/source.md:1-1

```text
Plan the build of the post-release update of issue 1270 (IronbellyOrg/IronClaude#1270). Source of truth: @.dev/designs/20261210-post-release-update/design.md (edits E1 to E24, tests T1 to T4, sections 2 to 7.1, 9 and 12; section 4.2 gives the order inside the pull request). Also read @.dev/designs/20261210-post-release-update/summary.md, the brainstorm @.dev/brainstorms/20261210-post-release-update/merged-requirements.md, @.dev/issues/1270/issue-summary.md and @.dev/issues/1270/accuracy-check.md, and the sibling designs: /home/coder/workspaces/worktrees/IronClaude/release-identity-file/.dev/designs/20261210-identity-file/design.md, /home/coder/workspaces/worktrees/IronClaude/release-testing-skill/.dev/designs/20261210-release-testing/design.md (read from commit 7130e21d2), /home/coder/workspaces/worktrees/IronClaude/release-skill/.dev/designs/20261210-release/design.md and /home/coder/workspaces/worktrees/IronClaude/release-packaging/.dev/designs/20261211-release-packaging/design.md. The work is mostly deletion and rewording of text in 16 existing files plus four new tests; cite lines by text, not number (design section 4.5 lists what moved). Shared files (never-as-worker sentence, routing rows, changelog, commands.md) are also edited by issues 1267, 1269 and 1321: keep every addition of the others. Branch is clayphi/issue-1270 from the development tip. Do not open a pull request, do not push, do not stage .claude/ mirrors.
```

## Coverage slice

Rows this reviewer is responsible for: every row of the coverage matrix (INF-001 to INF-007) and the design edit-row map (E1 to E24, T1 to T4, design section 4.2 order).

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 design as source of truth, E1 to E24, T1 to T4, order of 4.2 | C-01 | covered | plan lines 19 to 26 and every task's "Covers" line |
| INF-002 read summary, brainstorm, issue files, sibling designs | C-02 | unmapped (planner instruction) | source.md:1 |
| INF-003 16 existing files plus four new tests | C-03 | covered | plan lines 15 and 20 |
| INF-004 cite lines by text | C-04 | covered | plan line 21 |
| INF-005 keep every addition of issues 1267, 1269, 1321 | C-05 | covered | plan line 25 |
| INF-006 branch clayphi/issue-1270 | C-06 | unmapped (environment fact) | source.md:1 |
| INF-007 no pull request, no push, no `.claude/` staging | C-07 | covered | plan lines 24 and 259 |
