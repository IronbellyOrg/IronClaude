1fdc3be577fe8fe52345458350c340fc2c9e3a5b
Implementer claims (not evidence):
- Rewrote the eleven named scenarios and the full_cycle helper in tests/pr_submit/test_merge_guard_scenarios.py to the held-from-create model: attach path engages with cycle run, the end of the run goes through checkpoint, final_release and post_ready, resume goes through resume_run.
- Chose to keep Guarded.release and decide_resume only for the old-log rebind test, as the brief says; added a whole-run check to that test (a guard held under run never rebinds).
- Believed T6.AC3 met after A1 fix pass (phase held plus no ready call added to the scenarios the first review listed); the second review found more scenarios without the pair.
- Guarded.engage records purpose attach and expected_head on the attach path, Guarded.mutate takes expected_head: helper-only changes the rewritten scenarios need.
