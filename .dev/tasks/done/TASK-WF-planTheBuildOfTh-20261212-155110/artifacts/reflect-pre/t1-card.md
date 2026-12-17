# T1 reflection card (UC-1, pre-execution)

Run: reflect-pre-planTheBuildOfTh-20261212155506. Spec: `.dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/source.md` (one line, the planning prompt). Tasklist: `.dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md` (7 phases, 18 tasks). Driving design the spec names: `.dev/designs/20261210-post-release-update/design.md` (edits E1 to E24, tests T1 to T4).

## Analyzer slice

### Findings (Tier 1, grounded)

- T1-F1 (Medium). Task 12 says `Depends on: Task 3` (plan line 174), but its test T2 asserts that `refs/additive-diff.md` contains `git show <tag>:CHANGELOG.md` (plan line 178), and that text is added by Task 7 (design row E9; plan lines 111 to 121). Its acceptance criterion "Both tests pass on the edited tree" (plan line 181) cannot hold until Task 7 is done. Plain task order (7 before 12) hides the gap; the declared dependency is incomplete.
- T1-F2 (Medium). Task 13 says `Depends on: Task 11` (plan line 187). Its sweep T3 reads the command file (Task 6), `refs/additive-diff.md` (Task 7), `refs/workstream-playbook.md` (Task 8), the manifest template (Task 10) and the report template (Task 11) (plan lines 191 and 194). Only Task 11 is declared. Same reason as T1-F1: order hides it.
- T1-F3 (Note). Task 18 (plan line 256) tells the executor to remove two stale guide template copies from the gitignored local mirror. In this worktree the folder `.claude/skills/sc-post-release-protocol/templates` does not exist (checked 2026-12-12), so the step has nothing to remove. The task does not say "if present", and its acceptance criteria (plan lines 259 to 261) do not check the removal.
- T1-F4 (Note). The spec says "Branch is clayphi/issue-1270 from the development tip." Nothing in the tasklist checks or states the branch (no task or constraint names it); the branch exists and is checked out.
- T1-F5 (Note). The design's section 9 (cut or deferred items, for example no `--base`, no `schema_version` bump, no edit to `refs/fan-out-pattern.md`) is only partly echoed in the plan: plan line 24 names the `refs/fan-out-pattern.md` exclusion and Task 6 (plan line 103) names the no `--base` rule; the other cut items are not listed (correction after calibration: the first draft also cited line 26, which is about hyphens and does not name a cut item), so an executor could add one without a rule against it.

No finding changes a task's file set, an edit row, or an acceptance check that decides the outcome. Everything the grep checks looked at (strings the tasks say must disappear, such as `release gate`, `pre-tag`, `newest first`) exists exactly where the plan expects it.

### Tier signals

- S_scope: 18 tasks, 16 product files (2 deleted).
- S_domains: 4 (skill and command text, tests, JSON config and templates, user docs and changelog).
- S_dev_density (union): 2 of 7 requirement rows unmapped = 0.2857.
- Parse density: parsed 0, inferred 7, so `coverage_degraded: parsed-sparse` (Step 1B.2b).

## QA slice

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

## Self-reported confidence (before blind calibration)

0.88. Coverage of the design is complete; the open points are two incomplete dependency lines and three notes.
