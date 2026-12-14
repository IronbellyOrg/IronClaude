## Summary

Ships the plan-gate wording that passed the re-test (arm A1b) into the workflow plan gate and the plan template, so a plan author is taught the start-state bullet shape and the gate checks it. Nothing was re-run: the decision and the shipping go were recorded earlier on the issue. No brainstorm, design, pull request template or evaluation evidence file is touched.

- Plan gate `quality-gates.md` (src and plugin copy, byte-identical): launch-context clauses (a) to (d) in the quick-plan checks, and the narrow delivery-evidence exception, which now points at the task template's authoring comment instead of a template line number.
- Plan template `00_mdtm_template_simple_task.md` (skill ref, `templates/workflow` copy and plugin copy, byte-identical): the same exception, the start-state bullet rule with its two opt-outs, the evidence-file shape, the tested worked example (a made-up hook, shape only) and the wrong-shape counter-example.
- New wording test `tests/skills/test_workflow_launch_context.py`: pins every piece of that wording, fails when any piece is removed, reordered or replaced by the old template-line sentence, and passes on the shipped text.

## Evidence

- Frozen run and decision: the run was frozen at 2026-12-13T22:51:38Z with hashes recorded before the first scored call; arm A1b meets TH-1, TH-2 and TH-4 under the tolerant scorer, the strict scorer and the blind grader, with the thresholds unchanged; the one-line alternative passes none of the six discriminating cases under either frozen scorer (the blind grader, a cross-check, credits it with 2 of 6). Details: `artifacts/t1-evidence-basis.md` in the plan package.
- Red before, green after: on the plan baseline texts (origin/integration at 266a3680efd7da95aca7b6b4910973193537009d) the wording helper reports all 30 pieces missing; on the shipped texts it reports none (`artifacts/t4-red.log`).
- Tests: the five existing guard files plus the new file pass (240 passed), and `uv run pytest tests/skills -q -k workflow` passes (422 passed). `ruff check` and `ruff format --check` pass on the new file, and `make sync-dev` followed by `make verify-sync` reports all components in sync.

## Size

Measured against origin/integration at 266a3680 (excluding `.dev/` and the gitignored `.claude/` mirror): the five text files change by 45 added and 5 removed lines (50 changed); the new test file adds 192 lines; together 237 added and 5 removed. The original bound of fewer than 120 changed lines holds for the text files alone and is exceeded once the new test file counts. The tested worked example and counter-example are kept: without the example the same text fails the strict reading on two cases.

## Limits

- The evidence is single model calls, not real `/sc:workflow` runs, and the same model answered and graded blind. The copied evidence is not an independent audit of all 51 frozen files.
- The new test proves the wording is present; it does not prove a model or a real workflow run obeys it.

## Pull request route

This pull request is opened only through `/sc:pr-submit --monitor 3` against IronbellyOrg/IronClaude, after the owner's typed go, and is never merged by the plan. Once opened, its URL must begin with `https://github.com/IronbellyOrg/IronClaude/pull/`.

Refs IronbellyOrg/IronClaude#1339
