# Observation: no worker row carried a session log

- File read: `/home/coder/workspaces/IronClaude/.dev/sweeps/latest.json`, `observed_at` 2026-12-27T11:07:03Z, published by the build installed for the cron tick, not by this branch.
- Script: a count over `rows[]` whose `row_id` starts with `orca:`.
- Result: 647 rows in all, 647 of them worker rows, so the report held no row built from a session log. 18 worker rows had lifecycle `running`; all 18 had `person_started` null, which the classifier gives a worker row only when no log is joined to it (`src/superclaude/cli/sweep/classify.py`, `person_started=False if tail is not None else None`).
- An earlier reading the same day showed the same for 13 running worker rows.
- Not checked: why no log is joined.
