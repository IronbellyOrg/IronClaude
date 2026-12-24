Implementer claims, not evidence.
Built: ALLOWED_ORGS in cycle.py, load_config refusal (AC3); BUILTIN_ALLOWED_OWNERS and a narrow-only _owners check in defaults.py (AC1, AC4).
dispatch.py: helper _owner_left_out loads the config and runs before generation, the first-run retry and the run (AC5, F1 addition); longer foreign_owner text.
cli.py _report appends that text on a foreign_owner line (AC2). Tests extended in the existing files; OWNERS compared through ast (AC6).
Why: one check at the top of the loop covers the retry and the run, so there is no second check after load.
Missed: a case-only difference in the sweep skip (AC5) and one more test using an outside owner, test_cycle.py:9957 (AC8).
