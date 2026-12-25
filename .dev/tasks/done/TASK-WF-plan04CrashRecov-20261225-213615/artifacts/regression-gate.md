# Regression gate of issue 1779, part 04 (check record)

## In plain words

Background: this is the record of the one full test run made before the commit of part 04, of the nine failures the owner accepted, and of one sentence added to the skill text after the final review.
What each answer does: No answer needed.
Risks: the full run was not repeated after the added sentence; only the four affected test files were.

## Full test run

- Command: `make test`, once, in the session's normal environment, started 2026-12-25 22:19 UTC, on base `ce74bee50` plus the uncommitted changes of part 04.
- Result: 10 failed, 54156 passed, 93 skipped, 10 expected failures, 45 warnings, 4556.99 s.
- Log: 2086 lines, kept outside the repository (session scratch folder, file `full04.log`), sha256 `2b4ba799aa93075e7bc47088ad26252929abf846dd43957f82f6e83d003f8e6d`.

## The nine accepted failures

Ruling: the owner, in chat to the coordinator on 2026-12-25 at 21:43 UTC, in his own words: "Accept all open work". The coordinator's question was: "Do you accept the nine named session-settings test failures in the full local test run, so the work can go on?" (relayed in coordinator message msg_6681a86c32e6).

The nine that failed in this run, exactly the accepted ones:

- `tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases`
- `tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[ordinary]`
- `tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[show-all]`
- `tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[member-models]`
- `tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[restricted]`
- `tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[compact-override]`
- `tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[individual]`
- `tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids`
- `tests/unit/test_ccsession_tiers.py::test_show_all_window_map_names_the_ids_the_picker_shows`

## The tenth failure and the change made after the final review

- Failure: `tests/skills/test_turn_end_marker.py::test_every_pause_in_a_skill_or_command_ends_with_the_marker_or_is_exempt`. Message: `src/superclaude/skills/sc-crash-recovery/SKILL.md:26: pause 'stop and ask' with no 'DECISION NEEDED:' in its window`. Cause: the time-value sentence that Task 6 of the plan gives word for word.
- Coordinator decision (not the owner's, not a Ruling), message msg_e38ac9a47c43 of 2026-12-25 23:40 UTC: "Add the sentence."
- Change: one sentence added right after the time-value sentence of `src/superclaude/skills/sc-crash-recovery/SKILL.md` line 26: "End that question with a line that starts `DECISION NEEDED:`." The plan sentence is unchanged. This change was made after the `FINAL: pass` line of the ledger, so the final review did not see it and the state digest on that line describes the files before it.
- Checks after the change (2026-12-25 23:41 UTC): `tests/skills/test_turn_end_marker.py`, `tests/unit/test_crash_recovery_bootstrap.py`, `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_worker_agents.py` in one run: 1952 passed, 0 failed. `make sync-dev` run, `make verify-sync`: all components in sync. `make lint`: all checks passed.
- The coordinator then moved the worktree forward to `d2291fb38` and reported for the marker test file plus the crash recovery test file on the new base: 67 passed.
- The full run was not repeated, on the coordinator's order.
