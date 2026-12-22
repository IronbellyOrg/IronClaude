# Tier 1 reflection card (UC-1, pre-execution)

Run: reflect-pre-designSpec-20261222T083349Z. Spec: `source.md` (the design spec, 135 lines). Plan: `TASK-WF-designSpec-20261222-082824.md` (13 tasks, 7 phases, 206 lines).

## Coverage (deterministic matcher; `artifacts/coverage-matrix.json`)

- Parsed requirements (Pass 1, regex): 5 (REQ-1301001 to REQ-1301005). All 5 match a `Covers:` line in a task (source.md:130-134 against plan lines 36, 50, 63, 77, 92, 105, 120, 133, 148, 161, 200). `coverage_pct` = 1.0.
- Inferred requirements (Pass 2): 70 rows INF-001 to INF-070, each a verbatim quote of one source line with a citation (all quotes re-checked as substrings of their cited line by the matcher; 0 dropped).
- Union coverage: 55 of 75 rows matched by containment (ratio of at least 0.6 against one task body), `coverage_pct_union` = 0.7333. 20 rows are unmapped by the string rule: INF-001, 002, 003, 016, 018, 024, 031, 036, 037, 038, 040, 041, 050, 051, 058, 062, 063, 065, 068, 070.
- `inferred_count` (70) is above `parsed_count` (5), so the parse-density guard fires: `coverage_degraded: parsed-sparse`. `S_dev_density` = 20/75 = 0.2667 (above 0.20).

## Reading of the 20 unmapped rows (each re-read against the plan)

- Covered in substance, lexical match too low (wording differs from the task text): INF-016 (rule L6, plan Constraints line 21 and Tasks 5 to 8 acceptance), INF-024 (checker messages, Task 1 body), INF-036, 037, 038 (edit lists for the standard and full templates, Tasks 7 and 8), INF-041 (sentence moves up, Task 7 acceptance), INF-050 and INF-051 (pinned wording and no loosened assertion, Task 10), INF-058 (SHAPES rows, Task 4), INF-062 (red-run evidence of counts plus the five ids, Task 3 acceptance), INF-031 (locate each edit by quoted text, Constraints line 24).
- Summary or scope statements with no separate obligation: INF-001, 002, 003, 018 (the decision D-1 is carried by Task 1's body), 040, 070.
- Carried by Constraints or Task 13 notes rather than by a task body: INF-063 and INF-065 (owner decisions; plan Constraints line 19 and Task 13), INF-068 (issue 971 coordination, Task 13 notes).
- No requirement found that the plan drops.

## Findings

- F1 (Medium, contradiction with the launch rule): Constraints (plan line 26) say "The new test is committed red before any template edit". The source (source.md:97) says only to write the test first and run it alone. The worker launch rule allows one commit only after every task, so "committed" asks for a commit the launch does not allow. Suggested change: "written and run red before any template edit".
- F2 (Note): Tasks 5 to 8 acceptance names only the new test's per-file case; `tests/cli/test_issue_body_templates.py` stays red until Task 10, which the plan says (Task 10 depends on Task 9 and names Tasks 5 to 8). Order is consistent.
- F3 (Note): the 28-item and 5-failure counts are predictions from the design (source.md:126); Task 3 turns them into a stop rule.
- F4 (Note): `Start state:` bullets are not present; no task changes a CLI command, hook, automation or session-start rule, so none is required.

## Risks

- Priority leaves the top of two core templates (source.md:20); owner decision 1 carries it.
- Scope exceeds the issue's allowed-file list (source.md:106); owner decision 3 carries it.
- The new test depends on three private reader functions (source.md:52); Task 1 names the fallback.

## Recommendations

- Reword plan line 26 as in F1 (file: the plan; verifier: grep the line for "committed").
- Keep the owner-decision precondition in Constraints; verify it by reading Task 13's notes file before any pull request.

reviewer_model_self_report: not applicable (orchestrator inline card)
