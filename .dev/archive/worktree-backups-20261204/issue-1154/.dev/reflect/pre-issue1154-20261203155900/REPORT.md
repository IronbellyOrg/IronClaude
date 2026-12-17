```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.71
citations_total: 11
citations_revalidated: 11
citations_dropped: 3
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect pre-execution review: plan TASK-WF-issueSummary-20261203-155217 (issue 1154)

Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-155217/source.md`
Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-155217/TASK-WF-issueSummary-20261203-155217.md`
Verdict: FAIL (1 blocking finding)

## Coverage matrix (Pass 1 found no ID labels; every row is Pass 2 inferred)

| INF id | Requirement (spec quote) | Citation | Tasks | Result |
|---|---|---|---|---|
| INF-001 | "Put the owner's eight dated standing coordinator orders in one list in section 4 of the worker contract." | source.md:11 | Task 1 | covered |
| INF-002 | "Reconcile the existing plan approval, pull request, cost approval and Git ownership rules with that list" | source.md:11 | Tasks 2, 3 | covered |
| INF-003 | "while keeping the decisions reserved for the owner" | source.md:11 | Task 1 (O4, closing sentence), Constraints | covered |
| INF-004 | "Bring the coordinator references and workflow guide into agreement" | source.md:11 | Tasks 4, 5 | PARTIAL: see F1 |
| INF-005 | "add a rule test that pins each order's key phrase" | source.md:11 | Tasks 6, 7 | covered |
| INF-006 | "This is a text and test change, not permission to change runtime guards" | source.md:11 | Constraints | covered |
| INF-007 | "Preserve the existing narrow full-submit exception and frozen-worktree restrictions where still applicable." | source.md:23 | Task 3 | covered |
| INF-008 | "Check old phrases for contradictions rather than adding new checks beside incompatible old ones." | source.md:29 | Tasks 3, 6 | covered |
| INF-009 | "Keep them valid while changing the conflicting sentences." (coordinator protocol tests) | source.md:30 | Tasks 4, 7 | covered |
| INF-010 | "Keep ordered worker commands distinct from the new risk-based merge order and plan-stage choice." | source.md:26 | Task 4 (chain.md) | covered |

`coverage_pct_union` 0.90 (9 of 10 fully covered; INF-004 partial). `inferred_count` 10 is above `parsed_count` 0, so the parse-density guard fired and routes to Tier 2 unless a pin applies; this run is the `--tier` default of the caller's Tier 1 pass and the verdict below is already FAIL, so the repair loop runs before any Tier 2 spend.

## Findings

### F1 Blocking (Missing): the coordinator skill's own wave table still states the rules the plan rewrites

- **Location:** src/superclaude/skills/sc-coordinator-protocol/SKILL.md:62 and :65
- **Evidence:** row 3 ends `the person's own approval is recorded, then the worker goes on`; row 6 reads `/sc:pr-submit --monitor 3` in a person-opened session ... `the person's go is recorded and the pull request is open and watched`.
- **Why it blocks:** the issue body's "Done when" says "The coordinator skill refs and HOW-WE-WORK.md agree with it" (the issue body, not source.md; source.md:11 has the nearer text "Bring the coordinator references and workflow guide into agreement"). Reading the wave table of the coordinator skill as part of its refs is this review's inference. Task 4 rewrites `refs/plan-approval.md` and `refs/pull-request.md` to the two-branch wording (orders O1, O2, O3) but no task touches these two rows, so the skill would keep saying the opposite of its own refs. Task 7's final check (`git grep ... "person-opened top-level session, never a worker"`) does not match row 6 (`person-opened session`) or row 3, so nothing would catch it. Correcting it changes Task 4's file list and Task 7's agreement check.

### F2 Medium: Task 1's acceptance text is false about the test slicing

- **Location:** plan Task 1 acceptance criterion 3; tests/skills/test_worker_contract.py:4413-4416
- **Evidence:** `_ownership()` slices from `### Git and GitHub ownership` to `### Reading a result`. The new subsection sits between those markers, so the slice does include it. The check still passes (no sentence of it carries both `Pipeline` and `push`), but the stated reason ("no existing slice swallows it") is wrong.

### F3 Medium: the fixed key phrases omit the backticks the contract text will carry

- **Location:** plan Constraints (O1, O2, O6) against Task 1 bullets
- **Evidence:** Constraints pin `sends /sc:implement <plan> without asking`, but Task 1 writes the order as ``sends `/sc:implement <plan>` without asking``; the same gap exists for O2 and O6 (`--stage plan`). A test that matches the Constraint phrase literally fails on the text Task 1 produces.

### F4 Note: O5 limit is the plan's own reading

The plan states that O5 "gives no merge permission by itself" (plan Task 1). The issue body's order 5 says "merge once ready when risk and the value of waiting are low"; source.md says only "risk-based chain merge order" (lines 13 and 26), and merging stays the owner's for O2. It agrees with the summary's "not permission to perform the outward actions" and with the contract line `a merge_ready merges only on the person's instruction` (WORKER-CONTRACT.md:131), so it is kept, but the owner should know it is a reading.

### F5 Note: the brief template wording is left unchanged on purpose

The summary lists "the brief wording" among the rules to reconcile; the plan keeps `Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.` because `tests/issue_pipeline/test_brief.py:28` and :275 pin it and code generates it. The Constraints say so. No action.

## Inferred requirements (Pass 2)

All ten rows above are Pass 2 rows with a verbatim quote and a spec citation; none was dropped.

## Follow-up candidates (Medium)

- F2 and F3 (above), for the plan author. They never start a fix pass.
