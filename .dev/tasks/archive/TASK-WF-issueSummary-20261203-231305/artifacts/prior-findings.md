```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.73   # mean of the two blind reviewer-card calibrations (0.70, 0.75); the Tier 1 card calibrated 0.67
citations_total: 71
citations_revalidated: 71
citations_dropped: 0
citations_inferred: 6
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): plan TASK-WF-issueSummary-20261203-222101 against its source summary of issue 900

- Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222101/source.md`
- Tasklist: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222101/TASK-WF-issueSummary-20261203-222101.md` (13 tasks, 8 phases)
- Run folder: `.dev/reflect/pre-issuesummary-20261203223840/`
- Tier: 2. The source has no labelled requirement ids (parsed 0), so the parse-density guard (Step 1B.2b) forbade the Tier 1 stop. The Tier 1 card calibrated at 0.67, below the 0.85 floor (rule 6).
- Reviewers: haiku (analyzer brief) and opus (qa brief); executor class sonnet (this session) excluded; calibrator and judge sonnet class. `t2_model_class_diversity: degraded` (2 reviewers), `calibrator_diversity: full` against the reviewers.
- Merge: `sc-adversarial-protocol`, depth quick, convergence 0.73 (8 of 11 points; threshold 0.80 not met; partial); merge method adversarial; judge ruled the 3 open points. Details in `adversarial/return-contract.yaml`.

## Coverage (UC-1)

Matrix: `.dev/reflect/pre-issuesummary-20261203223840/artifacts/coverage-matrix.json`. `coverage_pct` null (no parsed ids); `coverage_pct_union` 0.9091 (10 of 11 inferred rows matched by containment); `unmapped_requirements_union` INF-006 ("it must build on the combined list", source.md:13), which the plan covers in substance at plan:20 and plan:94. `S_dev_density` 0.0909. Several containment matches are loose (INF-001, INF-002, INF-008, INF-010, INF-011); the findings below, not the matrix, carry the real coverage verdict.

## Inferred requirements (Pass 2)

Eleven rows INF-001 to INF-011, each quote-pinned to a cited line of source.md (lines 7, 11, 13, 25, 27, 29, 30); all 11 quotes matched their cited lines at emission and none was dropped. The rows and match results are in `artifacts/coverage-matrix.json`.

## Findings (merged register: `adversarial/merged-findings.md`)

Final grades after the merge and the evidence check: 3 Blocking, 5 Medium, 5 Note.

### Blocking

- **MF-1 Blocking (Decision).** The owner-run ruleset application in Tasks 11 and 12 cannot update the existing IronClaude rulesets. `scripts/apply_org_rulesets.py:640-642` and `:682-683` refuse any repo that lists the protected IronClaude ruleset ids, `:699-701` refuses a differing same-name ruleset, and `:859-860` stops the apply on any problem; the script has no update path. The only supported update route is the manual `gh api --method PUT repos/IronbellyOrg/IronClaude/rulesets/<id> --input <file>` in `docs/developer-guide/branch-protection.md:204`, which the plan does not name (plan:155, plan:158-159, plan:169). Affected: Task 11 deliverable `./artifacts/t11-dry-run.txt` and the Task 12 runbook order. The live ids are inferred from the script comment, not read from GitHub.
- **MF-2 Blocking (Safety).** Under Form A, Task 10 puts one owner line on the list directory only (plan:144); `.github/CODEOWNERS` has no owner for itself and the rulesets require 0 reviews (plan:32; `.github/rulesets/protect-master.json:15`), so a first pull request can delete the ownership line with no code-owner review and a second can then change the list. Task 1 and Task 10 test only direct list changes (plan:38, plan:148). The GitHub-side effect is inferred; Task 1 never tests a pull request that edits CODEOWNERS.
- **MF-3 Blocking (Missing).** Form A (the plan default, plan:19) changes `protect-master.json`, but `tests/docs/test_branch_protection_rulesets.py:140-144` requires `.github/rulesets/other-repos/protect-main.json` to equal `protect-master` apart from name and ref, and `:98`, `:152` pin a review count of 0. That test fails under Form A and is outside Task 11's acceptance, which runs only `tests/org_rulesets` (plan:158). Fixing it needs an unplanned choice (change other owners' repository rulesets, or break the pinned inheritance); `docs/developer-guide/branch-protection.md:204` says a ruleset, its guide and that test change together.

### Medium (follow-up candidates, never repaired by the plan repair)

- MF-4. plan:22 says "The stale limit bounds that exposure", but it bounds only the cache; Task 4 accepts any repo and plain branch, and the audit records only the commit SHA (plan:22, :73, :81, :94). The same-user local-config limit is a documented scope-out.
- MF-6. Task 9 deletes the launch-account discard (generate.py:217-219) and replaces it with nothing; static ids are checked before the launch-account refusal (predicates.py:273-276); hand-listing is documented and warned (cycle.py:467-468, issue-watcher-setup.md:138, :169).
- MF-7. Task 3 asks the blob `text` and Task 6 stores it; `tests/issue_watch/test_no_text.py:137`, `:166` flag `text` in a `query=` argument (fixed builder list, pinned count at :831).
- MF-8. plan:172 depends on issue 900's "Done when" list, which is in neither source.md nor the plan.
- MF-9. `approvers_unreadable` exit 3 (plan:81) vs `check-config` always exit 2 (cli.py:84-88, :248-249); Task 8 pins only `approvers_invalid` exit 2 (plan:120).

### Notes

MF-5 (plan:15 narrows "both projects are migrated" to a written migration; documented), MF-10 (test_audit.py pin starts at :254, tables at :42 and :123), MF-11 (`resolve_exit` takes exit codes, plan:86), MF-12 (Form B misses `test_plan_bodies_does_not_repeat_a_branch`), MF-13 (three spec spans have no matrix row; covered in substance).

## Grounding Gaps

None written. Two PARTIAL citations from the evidence check, neither load-bearing: MF-1's `tests/docs/test_branch_protection_rulesets.py:125-128` (shows the guide's POST command, not the PUT route, which is at `branch-protection.md:204`) and MF-13's "no matrix row" half (the matrix is in this run's artifacts, not the package).

## Inferred-claim audit

- `citations_inferred: 6` (the live IronClaude ruleset ids; GitHub's no-review behaviour for an un-owned CODEOWNERS edit; the unplanned choice in MF-3; the swap-back-to-file point in MF-4; the "plan never says issue 900 stays open" absence in MF-5; the free-text comment lines in MF-7).
- Inferred-fraction: 6 / 71 = 0.08.

## Recommendations

### Recommendation R-001: Name the owner's update route for the existing rulesets
- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222101/TASK-WF-issueSummary-20261203-222101.md` (Task 11 and Task 12)
- **Change:** replace the apply-script step with the manual `gh api --method PUT .../rulesets/<id>` route from `docs/developer-guide/branch-protection.md:204`, produced by Task 11 as owner-run commands with the exact payload files.
- **Verifier:** re-Read Task 11 and Task 12 text; the runbook names the PUT route and no step relies on `--apply`.
- **Linked deviation(s):** MF-1
- **Priority:** P0

### Recommendation R-002: Put CODEOWNERS under its own owner
- **File:** same plan (Task 10, Task 1)
- **Change:** add `/.github/CODEOWNERS @ironbelly` to the file Task 10 creates, extend its test, and add a Task 1 case that a pull request editing CODEOWNERS is also blocked without the owner's review.
- **Verifier:** Task 10's test fails when either line is removed; `./artifacts/t1-ruleset-test.md` reports the CODEOWNERS case.
- **Linked deviation(s):** MF-2
- **Priority:** P0

### Recommendation R-003: Cover the docs test in Task 11
- **File:** same plan (Task 11)
- **Change:** add `tests/docs/test_branch_protection_rulesets.py` to the Task 11 acceptance, and state which of the two ways to keep `other-repos/` consistent applies (a ruleset form that leaves `protect-master` unchanged, or updating the other-repos templates and that test together under the owner's gate).
- **Verifier:** `uv run pytest tests/org_rulesets tests/docs/test_branch_protection_rulesets.py -v` passes.
- **Linked deviation(s):** MF-3
- **Priority:** P0

## Decisions for the owner (surfaced, not reflect findings)

The plan's three open owner decisions (trusted branch, stale limit, ruleset form) stay open (plan:19). The review adds one interpretation to confirm: with `approver_roles` on, a valid empty list is accepted and role holders still approve (plan:20, plan:97); the issue's own wording says an empty list refuses all approvals.
