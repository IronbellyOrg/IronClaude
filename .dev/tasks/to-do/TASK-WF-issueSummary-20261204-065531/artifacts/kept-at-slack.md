# KEPT_AT_SLACK

- Value: 24 hours (`timedelta(hours=24)`).
- Meaning: a kept copy's `kept_at` may be at most this long after Orca's `dispatch_ended` and still be accepted by the sweep (`dispatch_started <= kept_at <= dispatch_ended + KEPT_AT_SLACK`).
- Evidence: owner decision, 2026-12-04, given in chat to the coordinator and relayed to this session: "KEPT_AT_SLACK is 24 hours."
- Not derived from fixtures. The only times in `tests/sweep/fixtures` are worker report times within 1 ms of `dispatch.completedAt`, which are not coordinator admit times (plan Task 6).
- Task 10 measures a real admit delay on the live check and stops for an owner decision if it contradicts this value.
