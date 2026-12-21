Review target (UC-1, pre-execution): the plan `/home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/TASK-WF-issue1479Release-20261220-155944.md` against its source `/home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/source.md`, which names the design `/home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/issues/1479/design.md` as the build target. reviewer_grounding_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (read only). There is no diff: audit the plan's tasks against the source and the design. Return your findings in the Output Format of your agent file; write no file.

persona_lens: qa (coverage and acceptance: every source requirement has a task whose acceptance criteria prove it). Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

## T1 card excerpt

## Coverage

Pass 1 parsed 0 requirement ids; Pass 2 inferred 18 quote-pinned rows (all `source.md:1`). Containment matched 15 of 18 (`coverage_pct_union` 0.8333); `coverage_pct` null (no parsed ids). Unmapped union rows: INF-002 ("Build small: the issue's 'Build small' section binds the plan"), INF-003 ("never follow sc-iteration-plan or sc-iteration-clickup"), INF-018 ("read gh issue 1479 ... correction comments win over the body"). INF-002 and INF-018 are restated in the plan's `## Constraints` (plan lines 19-20), which is not a task item, so containment cannot match them. `coverage_degraded: parsed-sparse` (inferred 18 > parsed 0).

## Findings

- C-01 (coverage / acceptance). INF-003 is not stated anywhere in the plan: `grep -n iteration` on the plan finds no line. The plan does not follow those skills, so nothing wrong is built; a reader of the plan alone loses the rule. Grade: Note (form only).
- C-02 (coverage / acceptance). The source asks for "one implementation task that proves the new script end to end on the test workspace ... recording commands and outputs under .dev/issues/1479/proof/" (`source.md:1`). The plan spreads the proof over Tasks 8, 9, 10 (each records under `.dev/issues/1479/proof/`, plan lines 125, 136, 147) and Task 12, whose `ready` and G06 entry evidence goes only to `./artifacts/t12-proof.md` (plan line 169), not under `.dev/issues/1479/proof/`. Grade: Medium (the evidence exists; its location differs from the source).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-20T15:59:59Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1479 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1479

### .dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/source.md:1-1

```markdown
issue 1479: Release testing: run the live-session tests itself; read gh issue 1479 on IronbellyOrg/IronClaude with --comments (correction comments win over the body). Build exactly the design in .dev/issues/1479/design.md (written by /sc:design on this branch; its proofs are in .dev/issues/1479/proof/). Build small: the issue's 'Build small' section binds the plan; models for shape are sc-closeout-protocol, sc-workflow-protocol, sc-implement-protocol and sc-release-protocol; never follow sc-iteration-plan or sc-iteration-clickup. Files: src/superclaude/skills/sc-release-testing-protocol/ (SKILL.md, refs/run.md, refs/helpers.md, refs/result.md, scripts/common.sh, scripts/file-tests.sh, scripts/run-test.sh, new scripts/live-session.sh, templates/catalogue.md), docs/testing/release/ (README.md, G01-routing-help.md, G06-pr-git-closeout.md, G17-session-ccsession.md, XC-cross-cutting.md, rehearsal.md line 79), CHANGELOG.md [Unreleased], and the tests named in design section 4.5. One small test per behaviour, script behaviour only; no prose-pinning tests. Include one implementation task that proves the new script end to end on the test workspace clay/rt-staging-1478 (environment rt-staging-1478): ready, one G06 Tier C entry, the G01 Step 13 and G06 Step 5 rewrites, and A5 Part 2 then Part 3 with the step-file fixes, recording commands and outputs under .dev/issues/1479/proof/.
```

### .dev/tasks/to-do/TASK-WF-issue1479Release-20261220-155944/TASK-WF-issue1479Release-20261220-155944.md:17-26

```markdown
## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. When a changed or removed text was pinned by a prose-pinning test, that test, or the asserts that pin the changed text, are deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session runs the template version move itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`, never `orca terminal create` except the shell of G17 Step 14. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal (coordinator answer of 20 Dec, relaying Clay).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open.
- Plain English, no em or en dashes in every changed text. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

## Phase 1: One test issue per group
```

### .dev/issues/1479/design.md:102-112

```markdown
- Kept as is: `human_rows` and the `human` Runner. No group row is human today, and removing that rule is not listed in the issue; a row whose every step is `[PERSON]` would still hold the verdict. Follow-up candidate, Medium.
- Not listed in the issue but needed by its own rules, each named in the pull request: G17's scripted tiers move to the test workspace (its Step 14 refuses to run unless Tier B made `/tmp/d08/home` on the same machine: the issue's "same machine as the fixture" rule); A5 Part 3's tree hash moves to right before the session, and its `gh` stand-in answers `issue view` (section 8 hands both to this issue); `rehearsal.md` line 79 (it names the deleted rows; sub-issue 11 also edits this file).
- `docs/designs/sc-release-testing.md` section 8 still describes the stand-in and the activation step as of 19 Dec: not changed here (not in the issue's file list).

## 7. Validation against the acceptance criteria

| Criterion | Where it is met |
|---|---|
| Every live entry of every group and A5 parts 2 and 3 get a posted result with no person typing | `open`/`send`/`check`/`close` and the helpers.md method; multi-line entries (G02, G04, G15, G17) by `send`; G01 Step 13 and G06 Step 5 rewritten as live steps; results posted with `record.sh result` |
| Every session is started with `orca worktree create --agent` or `orca agent launch`; only G17 Step 14 differs | `open` uses `agent launch --surface terminal`; `--shell` only for G17 Step 14 (prose rule); a test pins the launch call |
| The installed commit on the test workspace equals the staging head before any live entry | `ready` (test) and Wave 2's order |
```

## Coverage slice

| Requirement | Quote | Matched task | Method |
|---|---|---|---|
| INF-001 | Build exactly the design in .dev/issues/1479/design.md (written by /sc:design on this branch; its proofs are in .dev/issues/1479/proof/). | T9 | containment (ratio 0.6667) |
| INF-002 | Build small: the issue's 'Build small' section binds the plan | none | none (ratio 0.5714) |
| INF-003 | never follow sc-iteration-plan or sc-iteration-clickup | none | none (ratio 0.3333) |
| INF-004 | scripts/common.sh, scripts/file-tests.sh, scripts/run-test.sh | T1 | containment (ratio 1.0) |
| INF-005 | new scripts/live-session.sh | T9 | containment (ratio 1.0) |
| INF-006 | SKILL.md, refs/run.md, refs/helpers.md, refs/result.md | T5 | containment (ratio 1.0) |
| INF-007 | templates/catalogue.md | T1 | containment (ratio 1.0) |
| INF-008 | docs/testing/release/ (README.md | T7 | containment (ratio 1.0) |
| INF-009 | G01-routing-help.md | T8 | containment (ratio 1.0) |
| INF-010 | G06-pr-git-closeout.md | T9 | containment (ratio 1.0) |
| INF-011 | G17-session-ccsession.md | T7 | containment (ratio 1.0) |
| INF-012 | XC-cross-cutting.md | T2 | containment (ratio 1.0) |
| INF-013 | rehearsal.md line 79 | T3 | containment (ratio 1.0) |
| INF-014 | CHANGELOG.md [Unreleased] | T11 | containment (ratio 1.0) |
| INF-015 | the tests named in design section 4.5 | T6 | containment (ratio 0.8333) |
| INF-016 | One small test per behaviour, script behaviour only; no prose-pinning tests. | T4 | containment (ratio 0.8182) |
| INF-017 | Include one implementation task that proves the new script end to end on the test workspace clay/rt-staging-1478 (environment rt-staging-1478): ready, one G06 T | T9 | containment (ratio 0.6316) |
| INF-018 | read gh issue 1479 on IronbellyOrg/IronClaude with --comments (correction comments win over the body). | none | none (ratio 0.5) |
