# Tier 1 reflection card (UC-1, orchestrator inline pass)

Mode: pre. Spec: `.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/source.md` (1 line). Tasklist: `.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-004017/TASK-WF-planWorkPackageW-20261201-004017.md` (6 tasks, 4 phases).

## Coverage and acceptance (qa slice)

Pass 1 found 0 parsed ids (the regex looks for R-, REQ-, SPEC- and T- ids; the source has none). Pass 2 inferred 6 rows, each quote-pinned to `source.md:1`:

| Row | Quote (verbatim, shortened here only by the table) | Containment match | Ratio |
|---|---|---|---|
| INF-001 | edit src/superclaude/core/WORKER-CONTRACT.md to add row S13 (hook cap reached) after the S12 row | Task 1 | 0.8889 |
| INF-002 | one sentence in the sweep paragraph making a cap_reached row a trigger for one L1 probe, repeated only after 15 minutes | Task 2 | 0.9231 |
| INF-003 | add the pinned test group liveness-cap-row in tests/skills/test_worker_contract.py | Task 3 | 0.8333 |
| INF-004 | WC-7 and the launch guard stay unchanged. | none | 0.4 |
| INF-005 | Follow .dev/issues/950/worker-design/design-addendum-answer4.md sections 3, 6.3, 6.4 and 7. | none | 0.0 |
| INF-006 | Plan only: no code edit, no commit, no push. | none | 0.2 |

coverage_pct (parsed-only) is null; coverage_pct_union is 0.5 (3 of 6). The three unmapped rows are constraints, not deliverables. Content-level reading of each: INF-004 is carried by the plan's Constraints bullet 2 (plan line 20) and by Task 6's test (plan lines 117 to 127); INF-005 is carried by Constraints bullet 4 (plan line 22) and by the addendum-derived texts of Tasks 1 to 3; INF-006 is carried by Constraints bullet 1 (plan line 19) and bullet 7 (plan line 25). `inferred_count` (6) is greater than `parsed_count` (0), so the parse-density guard sets `coverage_degraded: parsed-sparse` and forbids the Tier 1 stop.

## Findings (orchestrator self-review; a self-review is the biased path, so each is a lead for the reviewers)

- F1 (Medium). Plan lines 40 and 55 give per-task `git diff -U0` acceptance lines ("shows one added line for this task"). The plan commits nothing, and Tasks 1 and 2 edit the same file, so after Task 2 the diff against HEAD shows Task 1's added line as well; the criterion can only be read as "the increment since the previous task".
- F2 (Medium). Plan lines 100, 111 and 124 select tests with `-k s13_placement`, `-k cap_sentence` and `-k s13_read_only`, but Tasks 4 to 6 name no test functions, so nothing guarantees those substrings occur in the names the executor chooses.
- F3 (Note). Plan line 87 says `-k liveness-cap-row` "selects exactly two tests"; the two parametrized tests exist at `tests/skills/test_worker_contract.py:1012` and `:1241`, and the baseline run with the new selectors selects 0 today, so the count is checkable.
- F4 (Medium). The S13 row (plan line 34) names the rule `cap_reached` of the `/sc:sweep` report, which no code prints yet (addendum section 7, package W8). The plan states this in its Constraints (plan line 23), so the contract text is inert until W8.
- F5 (Note). The S13 row also names the kind `retry_cap` (StopFailure retries), for which no code or design exists; Constraints bullet 5 (plan line 23) flags it for the owner.

## Risk surface (analyzer slice)

Blast radius of the two edits: `RULE_PHRASES` has five dependents inside the one test module (`tests/skills/test_worker_contract.py:25`, `:856`, `:918`, `:1178`, `:1242`); the contract file has three other readers (`tests/commands/test_worktrees_command.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_implement_commit_rules.py`), which Task 6 runs. The baseline `uv run pytest tests/skills/test_worker_contract.py` gives 808 passed. No test counts the S rows and the write-verb audit does not scan `src/superclaude/core/`, so one added row breaks nothing known. Untested invariant: the sweep sentence is inserted into a one-line paragraph, and an editor that wraps the line would break the single-line check of Task 5.

## Recommendations (actionability slice)

- Name the test functions of Tasks 4 to 6 and make the `-k` selectors match them (plan lines 93 to 126).
- Restate the per-task diff criteria of Tasks 1 and 2 relative to the previous task's state, or drop them in favour of the pinned tests (plan lines 40 and 55).
- Keep Constraints bullet 5 (plan line 23) as the owner decision about the `retry_cap` clause.
