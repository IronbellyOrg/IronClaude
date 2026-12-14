## T1 card excerpt

### Findings (Tier 1, grounded)

- T1-F1 (Medium). Task 12 says `Depends on: Task 3` (plan line 174), but its test T2 asserts that `refs/additive-diff.md` contains `git show <tag>:CHANGELOG.md` (plan line 178), and that text is added by Task 7 (design row E9; plan lines 111 to 121). Its acceptance criterion "Both tests pass on the edited tree" (plan line 181) cannot hold until Task 7 is done. Plain task order (7 before 12) hides the gap; the declared dependency is incomplete.
- T1-F2 (Medium). Task 13 says `Depends on: Task 11` (plan line 187). Its sweep T3 reads the command file (Task 6), `refs/additive-diff.md` (Task 7), `refs/workstream-playbook.md` (Task 8), the manifest template (Task 10) and the report template (Task 11) (plan lines 191 and 194). Only Task 11 is declared. Same reason as T1-F1: order hides it.
- T1-F3 (Note). Task 18 (plan line 256) tells the executor to remove two stale guide template copies from the gitignored local mirror. In this worktree the folder `.claude/skills/sc-post-release-protocol/templates` does not exist (checked 2026-12-12), so the step has nothing to remove. The task does not say "if present", and its acceptance criteria (plan lines 259 to 261) do not check the removal.
- T1-F4 (Note). The spec says "Branch is clayphi/issue-1270 from the development tip." Nothing in the tasklist checks or states the branch (no task or constraint names it); the branch exists and is checked out.
- T1-F5 (Note). The design's section 9 (cut or deferred items, for example no `--base`, no `schema_version` bump, no edit to `refs/fan-out-pattern.md`) is only partly echoed in the plan: the constraints at plan lines 24 and 26 name some; the others are not listed, so an executor could add one without a rule against it.

### Tier signals

- S_scope: 18 tasks, 16 product files (2 deleted).
- S_domains: 4 (skill and command text, tests, JSON config and templates, user docs and changelog).
- S_dev_density (union): 2 of 7 requirement rows unmapped = 0.2857.
- Parse density: parsed 0, inferred 7, so `coverage_degraded: parsed-sparse` (Step 1B.2b).

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-12T15:57:04Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/release-post-release-update projectPath=/home/coder/workspaces/worktrees/IronClaude/release-post-release-update

The whole plan, the one-line source and the design are readable at the paths below; audit them in full, not only the hunks:

- plan: `.dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md`
- source: `.dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/source.md`
- design: `.dev/designs/20261210-post-release-update/design.md`

### .dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md:172-176

```text
## Task 12: Add the exact-tag test and the baseline test

Depends on: Task 3

Covers design section 2.5 rows T1 and T2 in `tests/skills/test_post_release_base_branch.py`.
```

### .dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md:185-189

```text
## Task 13: Add the guide-removal sweep and the manifest-template test

Depends on: Task 11

Covers design section 2.5 rows T3 and T4 and the sweep of section 3 in `tests/skills/test_post_release_base_branch.py`.
```

### .dev/tasks/to-do/TASK-WF-planTheBuildOfTh-20261212-155110/TASK-WF-planTheBuildOfTh-20261212-155110.md:250-252

```text
## Task 18: Refresh the local mirror and run the design's run line and last check

Depends on: Task 17
```

## Coverage slice

Rows this reviewer is responsible for: the declared dependency chain and the ordering of the 18 tasks against the design's delivery order (design section 4.2).

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| Design section 4.2 delivery order (deletions, E1 to E15 and E19, tests, E20 to E24, sync and run line) | T1 card, QA slice | covered by task order | plan lines 28 to 261 |
| Task 12 depends on the task that adds `git show <tag>:CHANGELOG.md` (Task 7) | T1-F1 | partial (dependency not declared) | plan lines 174 and 178 |
| Task 13 depends on every task its sweep reads (Tasks 6, 7, 8, 10, 11) | T1-F2 | partial (only Task 11 declared) | plan lines 187 and 191 |
| Task 18 mirror cleanup | T1-F3 | covered with a note | plan line 256 |
