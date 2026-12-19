# Reviewer brief 2 (persona: qa, model class: haiku)

Mode: UC-1 (pre-execution). Driving spec: /home/coder/workspaces/worktrees/IronClaude/issue-788/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/source.md. Tasklist under review: /home/coder/workspaces/worktrees/IronClaude/issue-788/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md. You are read-only: return findings, write no file, run no command. Audit the supplied hunks and what you can Read, Grep or Glob.

Task for the qa lens: check coverage and acceptance. Does every requirement in the spec have a task whose acceptance criteria would observably fail if the behaviour were absent? Are any acceptance criteria vacuous or unpassable? Grade each finding: blocking (decision, missing, safety) or medium or note, and cite file:line you Read.

## T1 card excerpt

## Coverage and acceptance section

Requirement extraction: Pass 1 found 0 labeled IDs (the spec has no R-/REQ-/SPEC- tokens). Pass 2 found 4 quote-pinned requirement-shaped rows (INF-001 to INF-004). Parsed 0, inferred 4, so the parse-density guard fires: `coverage_degraded: parsed-sparse`.

| Row | Source | Quote (verbatim, spec line) | Match (containment >= 0.6) |
|---|---|---|---|
| INF-001 | inferred | "The test drives the handoff and adoption helpers through a lost `worker-start` reply (the adoption row is marked `uncertain`) and then a second coordinator wake." (source.md:11) | Task 1, plan lines 30-35 (ratio about 0.8) |
| INF-002 | inferred | "It must show that no second start happens for the issue and that recovery finds the Dispatch through the adoption row and the `by-dispatch/<dispatch_id>` pointer." (source.md:11) | Task 2, plan lines 49-54 (ratio about 0.7) |
| INF-003 | inferred | "No new code is added unless the test finds a gap, and no second per-issue store may be added (the adoption row is the one record)." (source.md:11) | none by the rule (best: Task 1, about 0.58, just under 0.6). The plan's Constraints carry it (plan lines 19-20), but Constraints is not a task item |
| INF-004 | inferred | "simple, with a stated acceptance criterion (the test shows no second start and recovery through the adoption row and the by-dispatch pointer)" (source.md:7) | Task 2, plan lines 56-60 (ratio about 0.8) |

- coverage_pct (parsed-only): null (no parsed rows).
- coverage_pct_union: 0.7500 (3 of 4). unmapped_requirements_union: [INF-003] (a matcher-threshold miss; the plan's Constraints section states the same requirement).
- S_scope: 2 tasks. S_domains: 1 (tests). S_dev_density: 0.25 (1 of 4 unmapped; no missing implementations, no abstract symbols).

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

## Grounding hunks

codegraph run state: index_state=error checked_at=2026-12-03T22:18Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-788 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-788

### .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/source.md:1-25

```markdown
# Summary: #788 [FEATURE] Coordinator C7: Worker start: Task, worker-start, issue link, Dispatch id, worktree check, unknown-outcome handling

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/788
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`)
- Effort estimate: 3 hours
- spec-route: design — simple, with a stated acceptance criterion (the test shows no second start and recovery through the adoption row and the by-dispatch pointer)

## What the issue asks for

Since the owner's 2026-12-03 ruling the issue is one fault test of the start path that PR 968 already built. The test drives the handoff and adoption helpers through a lost `worker-start` reply (the adoption row is marked `uncertain`) and then a second coordinator wake. It must show that no second start happens for the issue and that recovery finds the Dispatch through the adoption row and the `by-dispatch/<dispatch_id>` pointer. No new code is added unless the test finds a gap, and no second per-issue store may be added (the adoption row is the one record).

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| src/superclaude/cli/issue_pipeline/approval_record.py | Adoption row: `adopt_create`, `adopt_mark`, states reserved / started / uncertain, `uncertain-launch` and `already-started` refusals |
| src/superclaude/cli/issue_pipeline/handoff.py | Handoff record, start intent and the `by-dispatch/<dispatch_id>` pointer (around lines 523-549) |
| src/superclaude/core/WORKER-CONTRACT.md:429-435 | Duties H4 to H10: the steps the test walks (H6 adopt-create, H8 lost reply, H9 read back, never retry uncertain) |
| tests/issue_pipeline/test_approval_record.py | Existing adoption-row tests (line 148); the new fault test sits beside them or in a new file under tests/issue_pipeline/ |
| .dev/issuecleanup/c-items-review-20261203/788.md | The 2026-12-03 review that shrank the issue (Coordinator checkout only) |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001: lost reply then second wake | C-01 | covered by Task 1 | plan lines 30-35 |
| INF-002: no second start; recovery via adoption row and by-dispatch pointer | C-02 | covered by Task 2 | plan lines 49-54 |
| INF-003: no new code unless a gap; no second per-issue store | C-03 | unmapped by the 0.6 rule (about 0.58); stated in Constraints | plan lines 19-20 |
| INF-004: acceptance (no second start; recovery via row and pointer) | C-04 | covered by Task 2 | plan lines 56-60 |
