08bede40394330b6467125f4476859943129858c
Implementer claims, not evidence.
Built: one AGENT line per answered helper request, written in the one reply function of the proxy, in a finally block.
Why: every reply goes through that function; the finally block also covers a reply that breaks off.
AC1: tests appended to tests/unit/test_ccsession_tiers.py. AC2: rotation test at 10 MB. AC3: old log lines untouched, decide and allowed-files tests pass.
AC4: assert in tests/review/decide/test_quick_pipeline.py. AC5: launch path untouched.
