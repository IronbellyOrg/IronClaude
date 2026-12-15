# T1 reflection card (UC-1, pre-execution)

Subject: plan `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/TASK-WF-designSpecRegen1-20261213-071027.md` (21 tasks, 6 phases) against its spec `.dev/tasks/to-do/TASK-WF-designSpecRegen1-20261213-071027/source.md` (255 lines: the design for issue 1319, lines 1-232, plus the regeneration notes of lines 233-255). This is the regenerated plan; the first plan (`.dev/tasks/archive/TASK-WF-designSpec-20261213-055531/`) had 8 blocking findings.
Self-reported confidence: 0.78 (to be re-graded blind).

## Coverage / acceptance

- Parsed requirements: REQ-1319001 to REQ-1319010 (source.md:222-231). All 10 appear on `Covers:` lines of the plan (tasks 1 to 21); `coverage_pct` 1.0 (exact match, deterministic). Evidence: `artifacts/coverage-matrix.json`, rows with `source: parsed`.
- Inferred requirements (Pass 2, quote-pinned, `artifacts/inferred-requirements.json`): 152 rows (the 135 rows of the first run, valid because source.md lines 1-232 are byte-equal to the first source, plus 17 rows on the new lines 233-255), 133 matched by containment (>= 0.6), 19 unmatched. `coverage_pct_union` 0.8827, `S_dev_density` 0.1173. `inferred_count > parsed_count`, so `coverage_degraded: parsed-sparse`.
- All 19 unmatched rows are matcher noise: the plan covers each in a task or in its Constraints or Risks sections with other words (source.md:75 `first_review` keyword-only is plan:42 and :119; source.md:85 removed flags is plan:132; source.md:106 archived package refusal is plan:106; source.md:118 fix-map ids equal brief ids is plan:173; source.md:138 the five sequences is plan:42; source.md:159 scan hazards is plan:25; source.md:195 and 216 scope clearance is plan:23; source.md:207 verification and order is plan:24 and :313-315; source.md:211 risks is plan:28-34; source.md:236 OQ-6 is plan:23; source.md:244 risks section is plan:28; source.md:251 red phase is plan:36; source.md:252 verification in the last task is plan:312-315; source.md:255 ValueError conversion is plan:55 and :132; source.md:5, 36 and 40 are document-shape rows).
- The eight first-review blocking findings (source.md:240-247) map to the new plan: F1 route line only for `--route medium` and a golden guard (plan:68, :145-148); F2 wording test sits in task 4 and passes only after tasks 14 and 16 (plan:79, :248); F3 twin copied in the task that edits the agent (plan:228, :232); F4 `medium-ids` reads both fences and block-less reports (plan:158, :161); F5 `## Risks` section (plan:28-34); F6 `./artifacts/pr-notes.md` in task 21 (plan:310); F7 four body-hash pins and the issue 769 yes (plan:34, :289-300); F8 the order of `R<k>` ids and the several-reports sentence (plan:158, :173).

## Gap registry (deviations of plan from spec)

- G1. Task 19 acceptance names a result that a later task writes. plan:287 says every other copy of the old wording "has a recorded disposition in `./artifacts/pr-notes.md` (task 21)", but task 19 depends only on task 16 (plan:280) and `pr-notes.md` is written in task 21 (plan:310). The plan's own rule (plan:24) says no acceptance bullet may name a result that an earlier task cannot reach, which is the fault class of first-review finding F2.
- G2. Task 10 may need task 9 and does not say so. The `medium-ids` fixtures of task 3 include "a loop whose first review had two blockers and five Medium findings and whose scoped re-review shows none" (plan:68). If that loop is built with `place` (which writes `artifacts/prior-findings.md`), the fixture needs task 9, but task 10 depends on tasks 3, 5 and 6 only (plan:156). Task 3's text does not say whether the fixture is built by `place` or written by hand.
- G3 (note). Task 21 acceptance has `git diff --stat origin/integration -- <four test files>` empty (plan:315). In a checkout whose `origin/integration` has moved on, that diff can show other authors' changes; the check is copied from the design (source.md section 10) and states no merge base.
- G4 (note). The red-run evidence files (`./artifacts/red-run-route.txt`, `red-run-cli.txt`, `red-run-place.txt`, `red-run-text.txt`) are written by tasks 1 to 4; the plan does not say they are listed or kept, but a later reader of `./artifacts/` only needs them to exist.

## Risk register (blast radius)

- `route()` has one production caller, `_cmd_route` (remediate.py:125), and the tests load it through `importlib` (tests/skills/test_workflow_remediation.py:15-17); tasks 7 and 8 rewrite both, task 1 and 2 rewrite the tests first.
- `_read_regenerations` (remediate.py:587) has two callers, `mark` (:659) and `place` (:736); task 5 keeps a wrapper, so both stay valid.
- Eleven verbatim copies of rule S2 are pinned by `tests/skills/test_review_severity_rule.py:181-204`; a miss in any copy fails that test (task 17 lists the eleven files). Four agent body hashes in `tests/agents/test_agent_frontmatter_policy.py` need the issue 769 owner's yes (task 20, plan:23 and :34).
- Rule O8 and its pin (`tests/skills/test_worker_contract.py:4592-4601`, `:4632-4642`) change together in tasks 4 and 18.
- Plugin twins exist only for the skill files, `remediate.py`, `workflow-reviser.md` and `commands/workflow.md`; `rf-qa.md`, `pragmatic.md` and the other S2 copies have none (checked by listing), so task 21's six pairs are the complete set.
- `medium-ids` parses review reports (the design's highest risk); task 3 and 10 cover `findings-v1`, `findings-v2`, clean and block-less reports.

## Recommendations

- Task 19: move the `pr-notes.md` disposition bullet (plan:287) into task 21's acceptance (task 21 writes the file), and leave task 19 with its two note-or-paragraph bullets.
- Task 3 or 10: say how the five-Medium loop fixture is built, and add `Depends on: Task 9` to task 10 if it uses `place`.

## Routing inputs

S_scope 21 tasks; S_domains 4 (code, tests, docs, config-like agent and style files); S_dev_density 0.1173; `coverage_degraded: parsed-sparse`.
