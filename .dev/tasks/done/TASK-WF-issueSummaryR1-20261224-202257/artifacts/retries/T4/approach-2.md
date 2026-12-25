Implementer claims (attempt 2).
Built: TranscriptTail.turn_ended_ts; probes._Jobs (starts, ends, notices, wakeups), _turn_end, _turn_end_cut (full read of a cut log, under 45 minutes, within the budget), _helper_ids (file names only); _notice accepts the expiry words only at the start of the event.
Why: the plan lists start and end markers of the main log; helper logs were added by name only so that a nested helper counts as pending.
Met: AC1 tests/sweep/test_turn_end.py; AC2 field default; AC3 launch path untouched.
Not covered: background shell or monitor starts recorded only inside a helper log (helper logs are not opened).
