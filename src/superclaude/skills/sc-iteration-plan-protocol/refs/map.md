# Wave 7: Work map and producer self-check

Two verbs, no worker, both pure functions of the run's files:

1. `build map --run <run dir>`: refuses unless wave 6 ended. It writes `plan/map.json`, `PLAN.md` (the plan record at the run root) and one `overview/<person id>.md` for each owner. Nothing is written when any of them fails.
2. `check map --run <run dir>`: the producer self-check, run before any review. It refuses when `plan/map.json` or `PLAN.md` is missing or the map is older than the run's files (run `build map` again), then runs the `MAP-` checks of `scripts/lib/mapcheck.py` over the map and the two owner-facing texts. A failed check prints the number of problems and the first one, which starts with its check id; every problem is in the `errors` list of the call's receipt.

Fix the cause in an earlier wave, rerun from there, then `build map` again. Never edit `plan/map.json` or `PLAN.md`.

## Rulings that change it

A ruling is recorded with `ruling add`; `data/vocabulary.json` lists the kinds and who may record each, and a ruling the approver records carries the approver's quoted words. A `task-merge` ruling names the small task and the host that the last `build map` proposed.
