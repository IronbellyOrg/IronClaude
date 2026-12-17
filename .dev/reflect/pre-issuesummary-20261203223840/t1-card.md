# Tier 1 reflection card (UC-1, pre-execution)

- Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-222101/source.md
- Tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-222101/TASK-WF-issueSummary-20261203-222101.md (13 tasks, 8 phases)
- Self-reported confidence: 0.80 (a signal only; the calibrator re-grades it)

## Coverage / acceptance

The coverage matrix is `.dev/reflect/pre-issuesummary-20261203223840/artifacts/coverage-matrix.json`. The spec has no labeled requirement ids (parsed_count 0), so Pass 2 inferred 11 quote-pinned rows (INF-001 to INF-011); all 11 quotes matched their cited spec lines. Ten rows map to a task by containment. INF-006 ("it must build on the combined list", source.md:13) has no containment match (ratio 0.5556), but it is covered in substance by the plan's Constraints (plan:20) and by Task 6, which passes `allow_empty=config.approver_roles` (plan:94). coverage_pct_union 0.9091; S_dev_density 0.0909; coverage_degraded parsed-sparse.

The deterministic matches are loose in places: INF-001 maps to Task 1 (ratio 0.6) although the CODEOWNERS and ruleset work is in Tasks 10 and 11 (plan:140-155); INF-010 maps to Task 5 although tests are spread over every task.

The summary points to the issue's own text for the "Done when" list, which is not in source.md. Against that list the plan covers: repo-branch read (Tasks 3, 6, 7), reviewed list changes (Tasks 1, 10, 11), fail-closed tests (Task 6, plan:97-98), generator change (Task 9), migration written down (Task 12), Coder issue (Task 13, draft only, plan:180).

## Deviation / risk findings

F1 (Medium). Task 4 makes `Config.approvers_file` optional (plan:73) but leaves every consumer of it unchanged until Tasks 6 to 8. In between, `validate_setup` (src/superclaude/cli/issue_watch/cycle.py:422) passes `None` to `validate_approvers`, whose first call is `os.lstat(path)` (cycle.py:350), so a source-mode config raises a TypeError, not a closed `ConfigError`. The plan says "a source-mode config only loads" (plan:73) but gives no acceptance check that keeps the tasks independently green.

F2 (Medium). Task 8 contradicts itself. The prose prints `approvers_source: <repo>@<branch>:<path>` (plan:117) while the acceptance says the output carries "only ids and closed words" (plan:120). The repo, branch and path are config strings, not closed words, and `roster_report` states its output rule as "Only ids and closed words appear (NFR-005)" (cycle.py:455-456).

F3 (Medium, decision). The plan narrows the issue's fail-closed rule: with `approver_roles` on, a valid empty list is accepted and role holders still approve (plan:20, plan:97). The issue text says an empty list means no approval is accepted. The narrowing follows issue 753 but is an interpretation, and it is not one of the three open owner decisions listed in plan:19.

F4 (Medium). The issue's "Done when" asks for a live cycle that accepts and refuses approvals, a pull request that GitHub refuses to merge, and "a short Coder issue exists". The plan turns these into runbook text and a draft (plan:26, plan:169, plan:180). That is honest, but no task in the plan produces evidence that the live checks passed, so the plan alone cannot show the issue done.

F5 (Note). Task 3 reads the branch tip commit and the file blob in one request, but the two are resolved separately inside that request (plan:59), so the recorded SHA is the branch tip, not the commit that last changed the file. This is acceptable for an audit marker and should be stated.

F6 (Note). Task 12 cites doc line numbers in a file the same task edits (plan:169); the numbers will drift.

## Best-practice grade

4 of 5: the plan is grounded in real symbols and callers, orders by blast radius and names owner-gated outward actions. It loses a point for F1 and F2.

## Recommendations

R1. Add to Task 4 an acceptance check that `validate_setup` on a source-mode config raises `ConfigError("config_invalid")` until Task 6 lands (File: plan Task 4; Verifier: a test in tests/issue_watch/test_cycle.py).
R2. Reword the Task 8 acceptance to "ids, closed words and the validated repo, branch and path" (File: plan:120; Verifier: re-read the line).
R3. Add the F3 interpretation to the owner decisions printed after the plan (File: plan:19-21; Verifier: the DECISION NEEDED lines in the final report).
