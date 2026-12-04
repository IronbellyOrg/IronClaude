# Reviewer card 2 (persona: qa; requested class: haiku; reviewer_model_self_report: GPT-5.2)

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-231929/TASK-WF-issueSummary-20261203-231929.md` (plan:N = line N). Source: same folder, `source.md`.

## Findings

| id | grade | label | location (file:line) | claim | consequence if corrected |
|---|---|---|---|---|---|
| QA-1 | Blocking (Decision) | HIGH | plan:141; docs/designs/issue-watcher-live-test.md:93 | Task 9's whole-record count cannot pass after the required addition. It requires "exactly one line naming a pull request", but `docs/designs/issue-watcher-live-test.md:93` already names pull request 1027 as evidence for an unrelated owner decision. Adding the required runbook-rewrite line produces at least two such lines. Task 9 authorizes adding a line, not deleting that evidence. | Scope the count to the runbook-rewrite reference for issue 823, not every pull-request reference in the record. |
| QA-2 | Blocking (Decision) | MEDIUM | plan:106; tests/issue_watch/test_auto_retry_gate.py:47-59 | Task 6 attributes record verification to a test that does not perform it while the gate is closed. The acceptance bullet says passing the retry-gate test "shows `AUTO_RETRY_ALLOWED` and the record agree"; the coupling check returns immediately when the gate is false, so the record is not read; the test can pass with a missing or contradictory record, so the stated reason for this acceptance check is unsupported. | Describe this test as checking that the retry gate remains closed. Keep record accuracy as a separate, explicit comparison against the latest captured results. |
| QA-3 | Note | LOW | .dev/reflect/pre-TASK-WF-issueSummary-20261203-231929-20261203232217/t1-card.md:14-21 | The eight-row coverage matrix omits separate entries for the corrected contradiction location and U2's existing PASS in source.md:11, and the twelve regeneration requirements M-5 to M-16 at source.md lines 42-53. They are covered in the plan but not represented individually in the matrix. | Add those coverage entries; changes the coverage record and its denominator, not the planned work. |

## Coverage verdict

- INF-001 covered; acceptance caveat QA-2 (plan:61-105). INF-002 covered (plan:87-92). INF-003 covered in substance; acceptance defect QA-1; merge verification is explicitly assigned to coordinator closeout, as the revised source permits (plan:24, :138-143). INF-004 covered (plan:19-23, :32-39, :100-103). INF-005 covered (plan:21, :100-103). INF-006 covered: early absence checks are section-scoped and the whole-file check follows the relevant rewrites (plan:64, :85-91). INF-007 covered (plan:114-117). INF-008 covered: the changed-file membership check is explicit (plan:138-141).
- Adherence summary: 22 spec units audited (8 matrix rows, 2 accuracy requirements, 12 regeneration requirements); fully adherent 20; Drift 2; no Regression.

## Scope checked

The complete source, all nine tasks and their acceptance blocks, the first review's merged findings and the current coverage card; the runbook, live-test record, first-run implementation, dispatch retry handling, command implementation, the existing wording test and the module-boundary test. Confirmed that all named existing test targets, the CLI entry point and the lint target exist; the new wording test is correctly a file to create. Six edited documents plus one checked document count is correct. No legitimate retained occurrence of Task 5's forbidden strings was established. The suspected truncation of `gh pr view --json files` for large pull requests was not verified. No commands or tests were run (static review).
