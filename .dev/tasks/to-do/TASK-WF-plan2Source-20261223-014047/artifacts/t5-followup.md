# Task 5 follow-up: a policy test that Task 5 broke (fixed after Task 6 closed)

Written 2026-12-23 by the executor.

- Found by retry adviser B of Task 6 (`artifacts/retries/T6/advice-3-b.md`) and confirmed by running it: `tests/skills/test_model_alias_policy.py::test_tier_ids_appear_only_in_allowed_paths` failed. It listed `src/superclaude/cli/review/decide/pipeline/models.py` (Task 5) and `pipeline/preflight.py` (Task 6, never recorded in that state).
- Cause: both files wrote the literal gateway id prefix. The plan's Constraints say picker ids appear only in the agent files. Task 5 was recorded complete without this test being run, and its reviewer did not catch it.
- Fix in `models.py`: `read_served` now tells a tier picker id from a named one by the last part of the id (`picker_id.split("-", 2)[-1].startswith("tier")`), and the docstring no longer writes the prefix. Behaviour is unchanged for every picker id.
- Evidence after the fix: `uv run pytest tests/skills/test_model_alias_policy.py tests/review/decide/test_models_writer.py -q` gives 209 passed (run by the executor); ruff is clean.
- The Task 5 ledger lines are unchanged; its verdict stands for its acceptance criteria. The final whole-list review reads the current `models.py`.
