# T1 reflection card (UC-1, pre-execution)

Subject: plan `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md` (18 tasks, 8 phases) against its spec `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md` (232 lines, design for issue 1319).
Self-reported confidence: 0.80 (to be re-graded blind).

## Coverage / acceptance

- Parsed requirements: REQ-1319001 to REQ-1319010 (source.md:222-231). All 10 appear on `Covers:` lines of the plan; `coverage_pct` 1.0 (exact match, deterministic). Evidence: `artifacts/coverage-matrix.json` rows with `source: parsed`.
- Inferred requirements (Pass 2, quote-pinned, `artifacts/inferred-requirements.json`): 135 rows, 113 matched by containment (>= 0.6), 22 unmatched. `coverage_pct_union` 0.8483, `S_dev_density` 0.1517. `inferred_count > parsed_count`, so `coverage_degraded: parsed-sparse`.
- Of the 22 unmatched rows, 16 are matcher noise: the plan covers them in a task or in its Constraints section with different words (for example source.md:36 gate and mark unchanged is plan:21; source.md:195 scope clearance is plan:23; source.md:159 scan hazards is plan:24).
- Unmatched rows that point at real content absent from the plan: source.md:207 (order: tests first), source.md:211 (risks the plan must carry), source.md:213 and 214 (open questions OQ-1 and OQ-2 named in the pull request), source.md:16 and 217 (follow-up issue for the gate gap), source.md:218 (issue 905).

## Gap registry (deviations of plan from spec)

- G1. Task 5 contradicts itself. plan:91 says "The revision log line gains `- route: <surgical|medium>`" for `place` in general, while plan:94 requires `place` with the default route to write package files "byte-identical to what it writes today". The spec says the same as plan:94 (source.md:24 "writes today's bytes", source.md:185 "`--route surgical` output byte-equal to today's"). Today's `place` writes the new `source.md` revision block and `artifacts/revision-log.md` with no route line (src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:739-757), so adding the line for the surgical route changes those bytes and fails the byte-equal test. The same sentence is in merged-requirements.md:184, which also says "`--route surgical` writes exactly what `place` writes today". The spec itself (source.md) never asks for a route line.
- G2. Task 12 has an acceptance check that cannot pass where it stands. plan:194 says the whole test file passes after Tasks 3 to 11. Task 12 adds `test_workflow_wording_states_the_medium_pass` (plan:191), which asserts new clauses in `src/superclaude/output-styles/pragmatic.md`, written only by Task 14 (plan:215-224, Phase 7). Task 12 depends on Tasks 8 to 11 only (plan:189), not on Task 14. An executor running Task 12 in order sees a failing test, with no stated way out other than weakening the test.
- G3. The spec's order "tests first (red), then remediate.py ..." (source.md:207) is not followed: the plan edits remediate.py in Phases 1 to 3 and puts the scenario and failure-injection tests in Phase 4 (plan:113-127). Task 7's acceptance (plan:124) needs the tests to fail on the old code, which only holds if they are written and run before Tasks 3 to 6.
- G4. The plan carries none of the spec's risks (source.md:211), none of the pull-request notes (OQ-1, OQ-2 at source.md:213-214; follow-up issue for the `gate` gap at source.md:217; issue 905 at source.md:218). Task 17 only records dispositions of wording copies in the pull request (plan:261).
- G5. Task 7 omits one failure-injection case of the spec: "an all-ids-rejected pass runs `release` with no placement and no final review" (source.md:188 versus plan:121). The spec's final verification list (source.md:207) includes `make lint` and `uv run pytest tests/skills tests/agents -q`; the plan's Task 18 runs only three test files, `make sync-dev` and `make verify-sync` (plan:272-274).
- G6 (note). Task 18 has no `Covers:` line (plan:263-274); it maps to no REQ.

## Risk register (blast radius)

- `route()` has one production caller, `_cmd_route` (remediate.py:125), and the tests load it through `importlib` (tests/skills/test_workflow_remediation.py:15-17); the plan rewrites both and the 22-row test oracle (Task 3, 4).
- Eleven verbatim copies of rule S2 are pinned by `tests/skills/test_review_severity_rule.py:181-204`; a miss in any copy fails that test (Task 15 lists the eleven files).
- Rule O8 and its pin (`tests/skills/test_worker_contract.py:4592-4601`, `:4632-4642`) change together in Task 16.
- Plugin twins exist only for four edited files plus the skill refs; `rf-qa.md`, `pragmatic.md` and the other S2 copies have no twin under `plugins/superclaude/` (checked by listing), so Task 18's six pairs are the complete set.
- `medium-ids` parses review reports (spec's own highest risk, source.md:211); Task 6 has acceptance cases for missing blocks and stale anchors.

## Recommendations

- Task 5: drop the revision-log sentence at plan:91, or limit it to `--route medium`, so plan:94 holds; verify with the byte-equal place test.
- Task 12: add `Depends on: Task 14` and change plan:194 to "after Tasks 3 to 11 and 14", or move `test_workflow_wording_states_the_medium_pass` into Task 14.
- Phase order: put the red tests (Task 7) before Task 3, or add to Tasks 3 to 6 that their tests are written and run red first.
- Add a short closing task or Constraints lines that carry the spec's risks and the pull-request notes, and add `make lint` and the wide pytest run to the final verification.

## Routing inputs

S_scope 18 tasks; S_domains 4 (code, tests, docs, config-like agent and style files); S_dev_density 0.1517; `coverage_degraded: parsed-sparse`.
