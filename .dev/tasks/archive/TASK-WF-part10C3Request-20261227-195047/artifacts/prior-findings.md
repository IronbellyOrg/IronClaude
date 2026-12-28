## In plain words

Background: the coordinator reviewed the change 3 plan and found one blocking fault.
What each answer does: No answer needed.
Risks: without the repair a finished study can be run again until it passes.

# Coordinator review of the change 3 plan

## G1. Blocking (Safety): a finished study can be run again from scratch

The coordinator's words (message msg_4775ae7790fa, 2026-12-27): "A finished study can be run again from scratch: saved model replies live only in private/<study>/, which git ignores (.gitignore:169), and the start check (ftd/freeze.py:355) looks at neither that folder nor earlier results (the already-has-a-scored-row refusal at freeze.py:306 applies only to freezing). In another checkout, or with private/ deleted, the command repeats every call and overwrites rows.jsonl, so someone could rerun until it passes. Fix: before any call, refuse if results/<study>/ holds rows or a before-a-call check record but private/<study>/runs/ is missing; add a test; say in the documents to run from one checkout only."

Also decided by the coordinator in the same message: "The start-failure decision is accepted (my decision): it departs from SPEC.md:194, so the analysis plan written before the real run must say so."

What the repair needs:

- A new plan decision, P13: before any call and before anything is written, the run refuses with exit code 1 when `results/<study>/rows.jsonl` is not empty or `results/<study>/checks.jsonl` holds a `before-call` record, and `private/<study>/runs/` is missing. So that a kill cannot leave such a record without the folder, the guard creates `private/<study>/runs/` before it writes a `before-call` record. A study is run from one checkout only.
- A criterion of Task 3 that tests both conditions.
- Task 4: the documents say to run a study from one checkout only, and that the analysis plan written before the real run (part 11) must say that a program that does not start keeps its case in the study, which departs from SPEC.md:194.
