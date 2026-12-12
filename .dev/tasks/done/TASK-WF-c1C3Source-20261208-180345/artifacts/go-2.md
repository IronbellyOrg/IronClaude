# Second go: C4 to C6 with doubled spend limits

From the user, typed in this session (2026-12-08, about 19:43Z), quoted:

> yes, open the PR
> double all spend limites,
> Proceed wiht C4 to C6

What this changes, and nothing more: the repo default spend limits of `tests/paid/budget.py` are doubled for this one second run only, through four of the five documented environment overrides (the fifth, `IRONCLAUDE_PAID_MAX_FAILED_CASES`, was not set): `IRONCLAUDE_PAID_CAP_USD=50` (was 25), `IRONCLAUDE_PAID_ADMIT_USD=44` (was 22), `IRONCLAUDE_PAID_CAP_CALLS=1200` (was 600), `IRONCLAUDE_PAID_ADMIT_CALLS=1080` (was 540). The limit on failed cases (2) is not a spend limit and stays; no Opus model is used (`budget.py` refuses it). The run is C4, C5 and C6 only (`-k "c4 or c5 or c6"`), with its own evidence folder `./evidence-c4-c6`; C0 to C3 are not repeated and C3 is not retried. The budget of the new pytest process starts at zero, so the 50 USD cap is for this second run alone; the first run's spend was 21.31 USD (see rerun-report.md).
