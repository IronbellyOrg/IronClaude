# Follow-up fixes after the FINAL pass (issue 1347)

Made after the package was archived, on the coordinator's order under the owner's words of 2026-12-14
("1347 - fix mediums" and the standing order for surgical remediation). The plan is frozen; this file
records what changed and where the proof is. None of it changes an acceptance criterion of T1 to T14.

| Item | What was wrong | Fix | Proof |
|---|---|---|---|
| Medium (T8 F1.4) | A run that died between state (b) and `mark_recovered` left `watch.json.invalid-*` in place for good | `pending.tick` renames the siblings on any tick that finds a valid state with no recovery bootstrap still waiting | `test_a_run_that_died_before_the_sibling_rename_finishes_it_on_the_next_tick`, `test_the_sibling_stays_while_the_recovery_bootstrap_is_still_waiting` in `tests/coord_watch/test_pending.py` |
| Medium (T8 F1.5) | At the obligation bound each failed send could flip `degraded` and add one more `watch_degraded` | While over the bound the watcher stays degraded, holds back `watch_recovered`, and adds `watch_degraded` only when the event does not carry one | `test_at_the_bound_more_failed_sends_add_no_second_watch_degraded_and_no_recovered` |
| Medium (T8 F1.6) | A hand-damaged candidate, obligation or slot entry raised in `detect` or the resend | `state._from_json` checks the shape of candidates, obligations and slot changes, so the file ends as `state_invalid` and is left untouched | the new cases in `BAD` of `tests/coord_watch/test_state.py`; `test_a_hand_damaged_candidate_ends_as_state_invalid_and_is_left_alone` |
| Residual F-B | A host whose scans never complete never seeded and looked healthy | `pending.tick` returns the outcome `not_seeded` for a scan that was read but is not complete while `watch.json` is missing; the module reports it as the reason token, so the record is `degraded` and `last_complete_scan_at` is not written | `test_a_first_scan_that_is_read_but_not_complete_is_not_seeded_and_says_so` (`tests/coord_watch/test_module.py`), `test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy` (`tests/engine/test_quiet_tick.py`) |

Each new test was shown to fail when the matching line of code is broken (eight breaks, all caught).
