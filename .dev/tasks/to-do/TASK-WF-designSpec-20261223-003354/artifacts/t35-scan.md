# Task 35: hash-only study files

Gate: `owner-od13.md` (option A: hash-only study files and aggregate scores may be committed; no case text, no key).

Copied to `.dev/handoff-eval/studies/handoff-1402-20261224e/` (12 files, 120K): `study.json`, `arms.json`, `analysis-plan.md`, `freeze.json`, and `scores.json` with `report-public.md` for each of the four scored rounds (A screen, A, B screen, B). The study has no study-level `scores.json` because Stage C was not run, and the review-only round writes only `reviewers.md`, whose table is copied into `t33-stage-abc.md`. No post-study lock exists (Stage P was not run).

Grep over the copied folder for case text (`NEEDLE-`, `/work/project`, three synthetic branch and task names that occur in the case logs: `cobalt-plover`, `amber-marten`, `russet-marten`): no match. No raw stream, case, key or log was copied.

Secret guard: `uv run pytest tests/review/test_review_handoff_no_secret_files.py` (the folder is in its scope).
