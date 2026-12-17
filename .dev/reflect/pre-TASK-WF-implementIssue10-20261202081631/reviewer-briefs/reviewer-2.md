## T1 card excerpt

persona: qa (coverage and acceptance lens). model class: haiku. mode: UC-1 (pre-execution: audit the tasklist against its spec; there is no diff).

Task: audit the tasklist `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/TASK-WF-implementIssue10-20261202-081159.md` against its spec `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/source.md`. Read both files in full. Return one reviewer card (markdown, no file writes): a short verdict (PASS or FAIL), a findings list where each finding states the wrong outcome an implementer following the plan as written would produce, one `file:line` citation per finding, and a grade (Blocking, Medium or Note) using the rule: Blocking only if following the stated text builds something wrong with no further assumption, or the plan contradicts itself, or a required deliverable is absent; Medium for a real weakness that needs an assumption; Note for form only. Tag any claim without a citation `[INFERRED]`. A zero-finding result is valid if you say what you checked. Do not edit anything and do not run commands.

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

Excerpt of the Tier 1 card for this persona (coverage lens):

- Coverage: parsed ids 0, inferred rows 5, coverage_pct_union 0.20 by string containment only (the tasklist paraphrases the source); coverage_degraded parsed-sparse.
- F3 [Medium]: Task 5 asserts workflow's documented path as "Wave 4 call, defaults, no --t2-engine", but workflow SKILL.md line 91 also documents a Depth clause (`--depth quick` keeps the call in Tier 1); Task 5 does not pin it.
- F4 [Note]: `Depends on: Task 3, Task 5` on one line in Task 6.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-02T08:12:17Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1003 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1003 (not fresh: use Read, Grep and Glob only)

### .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/source.md:1

```text
Implement issue 1003 (RP-6, spec-panel prose folds and the end-to-end loop test) as scoped in @.dev/issues/1003/issue-summary.md and the issue's Done when list. Pull request 1048 already folded the diffgate wording into the command files; do only what the accuracy check says remains: align the shared prompt file and add the one end-to-end loop test. Allowed files per the accuracy check, including the plugin mirror.
```

### src/superclaude/skills/sc-workflow-protocol/SKILL.md:91

```text
Final step of plan generation; runs only after Wave 3 passed, and **before** the Wave 5 contract and any `--handoff` (so an unreflected plan is never implemented). Invoke `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` via Skill (`sc:reflect-protocol`), defaults for every other flag, no `--remediate`. **Depth:** when this run's depth is `quick`, the call also passes `--depth quick`, so the review stays in Tier 1
```

### .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/TASK-WF-implementIssue10-20261202-081159.md:109

```text
Depends on: Task 3, Task 5
```

### .dev/issues/1003/issue-summary.md:34

```text
Acceptance still requires the new test, a fresh issue-specific G-A run with its integration SHA, scope evidence, a PR description locating the contracts, and the issue's authorized PR/final-comment process.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001: implement issue 1003 as scoped | F3 | covered (whole plan) | plan Goal |
| INF-004: allowed files incl. plugin mirror | F4 | covered by Constraints, Task 3, Task 6 | plan Constraints |
| INF-005: do not redo the command fold of 1048 | F3 | covered by Constraints | plan Constraints |
