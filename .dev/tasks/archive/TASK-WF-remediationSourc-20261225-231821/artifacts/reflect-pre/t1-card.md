# Tier 1 reflection card (pre-execution)

Mode: pre. Spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md (103 lines). Tasklist: .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md (4 phases, 4 tasks).

## Coverage

- The spec carries no labelled requirement id (0 parsed rows). A separate requirements pass listed 21 requirement statements, each with a verbatim quote and a line (artifacts/inferred-rows.json); all 21 quotes match their cited lines.
- Word-containment matching (threshold 0.6) against the four tasks and the plan-wide Constraints section treated as one item: 20 of 21 matched (coverage of the union 0.9524). Table: artifacts/coverage-matrix.json.
- Unmatched: INF-001, the Goal line (source.md:3). The plan's own Goal line restates it (plan line 15), but the Goal line is not inside a task or the Constraints section, so the word match does not count it. Form only.
- INF-017 (source.md:79, the full suite runs once after the plan) is matched to the Constraints line that forbids the full run inside the plan (plan line 24). No task runs the full suite; the spec says it is outside the plan, so this is consistent.
- Labelling is sparse (21 inferred rows, 0 parsed), so the rule on sparse labelling applies: this review may not stop at Tier 1.

## Grounding checks made

- The fixture to change is at tests/skills/test_issue_research_runner.py:35-38 and has the four lines the plan says stay unchanged.
- `sys` is imported at tests/skills/test_issue_research_runner.py:13, `Path` at line 15 and `ROOT` is defined at line 20, as Tasks 2 and 3 state.
- The last test of the file starts at tests/skills/test_issue_research_runner.py:1717 and the file ends at line 1746, as Task 3 states.
- tests/skills/test_issue_research_jev.py:24 imports `default_config_dir` by name, as Task 2 states.
- tests/unit/test_ccsession_tag.py:35 and tests/unit/test_ccsession_tiers.py:36 import `models` by bare name at module level. When pytest collects them, the real module is registered before any runner test runs, so in the short selection and the three-file selection the fixture's saved value is the real module and the guard's path comparison holds.

## Observations (candidate findings)

- O1. Task 4 removes the restore lines "from `before = sys.modules.get("models")` to the end of the fixture" (plan line 77). That removes the `yield` too, which is fine for a fixture (it becomes a plain function fixture), and the put-back is checked by two equal sha256 values. No defect seen.
- O2. Task 3's guard check depends on the runner file running before the two session tool files in the three-file selection; pytest keeps command-line order, and the command lists the runner file first (plan line 27). No defect seen.
- O3. [INFERRED] In Task 4's run of the runner file alone, the saved value is None for every test, so the fixture pops the entry; with the restore removed the leaked temporary copy stays and the guard fails. This is the behaviour the task expects; it is not yet observed.
- O4. The plan saves Task 4's failing log outside the package, under .dev/troubleshoot/ (plan line 77), because the spec names that path (source.md:80). Consistent with the spec.
- O5. The spec's section on the search for other leaking test files (source.md:17-24) lists six shared names as follow-up candidates and out of scope; the plan correctly has no task for them.

## Risks

- The guard proves something only when it runs last in its file in the same process as the leaking tests (source.md:87). The plan runs it that way in Tasks 3 and 4.
- The full suite is not run inside the plan; a failure there (for example the tenth test, source.md:89) is found only after the plan.

## Recommendation

- Proceed to execution of the plan as written; no change to the plan is recommended by this card. Verifier: the three-file selection of Task 3 exits 0 with 0 failed (plan line 65).
