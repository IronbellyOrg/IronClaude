# Reviewer 2 brief (persona: qa; UC-1 pre-execution plan review)

Task: audit the PLAN against its SPEC and the real code. Read-only. Return a card as text; do not write files, do not run shell or git. Plan: .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-072416/TASK-WF-implementIssue10-20261202-072416.md. Spec: .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-072416/source.md. Report only defects whose consequence is a wrong decision, a missing required step, or a safety/data-loss risk (blocking), or real weaknesses that change nothing named (medium); wording is a note. Each finding needs a file:line citation you have Read. Say so plainly if you find nothing. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

## T1 card excerpt

Coverage / acceptance slice (verbatim from t1-card.md):

Pass 1 (labeled IDs): 0 parsed rows. Pass 2 (inferred, quote-pinned, source.md:1): INF-001 "Implement issue 1002 (RP-5, one shared finding model in code)"; INF-002 "Code change in src/superclaude/cli/review/ only"; INF-003 "the reflect code and contract stay untouched"; INF-004 "the RP-4 plan (sections 3, 6.4, 6.5 and Convergence C1 to C3)".
Deterministic containment match (threshold 0.6, task items only): INF-001 none (best Task 2, 0.44); INF-002 MATCH Task 2 (0.83); INF-003 none (best Task 4, 0.40); INF-004 none (best Task 4, 0.50).
coverage_pct_union: 0.25. S_dev_density: 0.75. Reading: INF-002 and INF-003 are stated in Constraints and Task 7 acceptance, not in a task body, so the task-only matcher under-reports.

Acceptance question for you: the spec points at the issue's Done-when list and RP-4 plan sections 3 (rows 1, 2, 4, 5), 6.4, 6.5 and C1 to C3. Read the plan's 7 tasks and decide whether any item those sources require is missing from the plan or has no acceptance check. The RP-4 plan is readable with `git show` only by shell, which you cannot run; its relevant text is quoted in the grounding hunk below.

## Grounding hunks

codegraph run state: index_state=stale checked_at=2026-12-02T07:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1002 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1002 (do not call codegraph; use Read, Grep and Glob)

### .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-072416/source.md:1-1

```text
Implement issue 1002 (RP-5, one shared finding model in code) as scoped in @.dev/issues/1002/issue-summary.md, the issue's Done when list and the RP-4 plan read with git show origin/ironbelly/issue-1001:.dev/research/review-panel-unify/rp-4-unification-plan.md (sections 3, 6.4, 6.5 and Convergence C1 to C3). Code change in src/superclaude/cli/review/ only; the reflect code and contract stay untouched.
```

### .dev/issues/1002/issue-summary.md:11-11 (the issue scope, as the coordinator wrote it)

```text
Make the review kernel hold one shared finding model, as the owner chose in card D1 (D1-a: `findings-v1` plus `review-ledger/1` shared, `findings-v2` as reflect's extension). In code this means: add a digest field and a status map to the ledger so a stoprule report round-trips into `review-ledger/1` (with a named refusal when it cannot); move the citation check out of `verify_cmd._check` into one shared function that core findings use (G4); and write one grading statement that places each of the 4 rule differences between v1 and v2, with one test each (G5). Reflect code and contract stay untouched. The body is out of date: RP-4's plan (PR 1067, unmerged) names the fixture, narrows the rules and adds tests and a test edit the body does not list.
```

### RP-4 plan section 3 rows 1, 2, 4, 5 (quoted from origin/ironbelly/issue-1001, rp-4-unification-plan.md lines 55-59)

```text
1 owner counting-rule metrics: Port only the critical and major counts, as values computed from ledger rows (no new field). The outside-scope count stays in stoprule's count command. RP-5 round-trip test compares the derivable counts.
2 fail-closed parsing: No port. RP-5 adds one refusal test for each case stoprule refuses that ledger.py:150-157 does not cover; which cases that is, RP-5 reads from stoprule.py.
4 sealed ledger: Add one optional digest field to review-ledger/1, plus a map from stoprule's prior statuses to the shared statuses. Additive only: a ledger without the field still loads, and only scripts write statuses. RP-5 chooses the field name and what the digest covers.
5 review cap: No new code. RP-5 adds a test that the shared cap (cap_reviews, ledger.py:38, decided at _decision, ledger.py:93-96) and stoprule's cap (3 reviews, 2 fix cycles) agree. Do not mix in reflect's _REFLECT_MAX_REVIEWERS = 3.
```

### RP-4 plan 6.4 and 6.5 (lines 156-166)

```text
6.4 fixture: tests/skills/fixtures/stoprule/ctl-r1/ wrapped like scaffold_review2_report. All 8 claims have prior null, so RP-5 adds scaffolded prior records, marked as scaffolding.
6.5 (D5-A): RP-5 changes tests/review/test_review_default_template.py:41 to check only that the default pointer resolves (== name). Other tests naming wonsol (test_review_default_template.py:74, test_review_panel.py:360, test_review_panel_live7.py:44) RP-5 reads and decides which still serve the owner's answer, and records the result in its pull request.
```

### Issue Done-when list (from the issue body, the lines the plan must satisfy)

```text
Round-trip test: the recorded stoprule report maps into review-ledger/1 with the digest field (tests/review/test_review_stoprule_roundtrip.py).
Paired negative test: a report that cannot map is refused with a named error (same file).
G4: one shared citation check exists, review verify-citations output is unchanged on its fixtures, and a core finding with a bad citation is flagged by it (paired test).
G5: each of the 4 rule differences has a test that pins where it applies (four tests, named in the pull request).
Reflect diff is empty; G-contract shows no change to src/superclaude/cli/reflect/contract.py.
G-A baseline gate passes: make sync-dev, make verify-sync, make lint, the pytest list, grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py at least 38.
Only the allowed files changed: git diff --cached --name-only.
The pull request goes through /sc:pr-submit --monitor 3.
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 one shared finding model in code | F-A..F-D | covered by Tasks 1-7 (matcher: none) | source.md:1 |
| INF-002 code change in src/superclaude/cli/review/ only | F-A | Constraints; Task 2 matched 0.83 | source.md:1 |
| INF-003 reflect code and contract stay untouched | F-A | Constraints and Task 7 acceptance; matcher none | source.md:1 |
| INF-004 RP-4 plan sections 3, 6.4, 6.5, C1 to C3 | F-D | Tasks 4, 5, 6, 7; matcher none | source.md:1 |
