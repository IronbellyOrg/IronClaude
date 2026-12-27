# Task 2: checks of the changed `plan.md`

- `collect.plan_texts` of the changed file and of the file at HEAD: equal (`plan_texts equal: True`, script `/tmp/ic1673/p9/texts.py`).
- Long dash characters in `plan.md`: 0.
- Tests of the experiment folder: `351 passed in 12.05s`.

Fingerprints read from the older packages' `artifacts/plan.sha256`:

| Package | Value | What `plan.md` says it holds |
|---|---|---|
| `TASK-WF-part3Of8OfIssue-20261227-011934` | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` | the fingerprint from before the second entry of 2026-12-27 |
| `TASK-WF-amendTheFrozenPl-20261226-223033` | `4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164` | from before the first change of 2026-12-27 |
| `TASK-WF-subIssue1855Part-20261225-155530` | `b535e15be2703fc62e33cd682828a5fdf3aa3d2e396f77b258d01ac1b6fb2cce` | from before the 2026-12-26 change |
