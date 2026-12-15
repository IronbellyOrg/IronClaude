d45bf049faa667a4ff4f55deca2c1a0433b527eb
# probe-1-1
## family run-resume-blocked-clause
- defect form: a check of a told sentence that tests a phrase and not the cause the phrase is about
- command: grep -n -E 'new run' tests/skills/iteration_clickup/test_data_files.py
- coupled sites: check_run_resume, the failing cases RUN_RESUME_BREAKS, driver_blocked_cause
- before:
532:        if code == blocked and "new run" not in told:
534:                f"{code}: told says {RUN_RESUME!r} and not that a blocked run needs a new run"
579:    "blocked code told to run resume with no new run": lambda codes: _find(
