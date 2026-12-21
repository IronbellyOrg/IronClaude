Implementer claims (not verified):
- Attempt 4 followed brief 4 (advice-4-a): it reapplied attempt 3 from the start snapshot and replaced cmd_close so the handle leaves the run file only on a successful close, a terminal_(not_found|exited|gone) error code, or a read whose status line is not running; otherwise LIVE refuse orca_failed and the handle stays.
- It added FAKE_DOWN, FAKE_CLOSE_FAIL and FAKE_STATUS to the fake orca and one close test; the test failed against attempt 3's close and passes now (335 passed).
- wait_and_read was carried over unchanged: a failed screen read is moved into --out, st falls back to the wait's status, and a satisfied wait then prints LIVE idle with no screen. That is F4.1.
