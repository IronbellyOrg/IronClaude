# Wave 7: Work map and producer self-check

Two verbs, no worker, both pure functions of the run's files:

1. `build map --run <run dir>`: builds the work map and `PLAN.md`.
2. `check map --run <run dir>`: the producer self-check, run before any review.

Fix the cause in an earlier wave, rerun from there, then `build map` again. Never edit `plan/map.json` or `PLAN.md`. The owner files are wave 8 (`refs/handoffs.md`).

## Rulings that change it

A ruling is recorded with `ruling add`; `data/vocabulary.json` lists the kinds and who may record each. A `task-merge` ruling names the small task and the host that the last `build map` proposed.
