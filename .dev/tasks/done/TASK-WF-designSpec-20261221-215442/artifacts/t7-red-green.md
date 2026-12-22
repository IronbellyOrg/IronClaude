# Task 7 red-green record

Tests added to `tests/engine/test_quiet_tick.py` (all through `run_tick`, the real worker and the fake Orca) and one to `tests/coord_watch/test_pending.py`. Test helper change: `tests/engine/fake_modules.py` (`SweepStub` reads an optional `scope_root` in its script) and `Lab.tick(scope_root=...)`, so a scan of another checkout makes the payload unusable.

## RED: before the change (no `fault.json` code, no `gaps` field, no `watch_fault` kind)

Command: `uv run pytest tests/engine/test_quiet_tick.py -q -p no:cacheprovider --tb=line -k "three_failing or not_seeded_notice or seeded_tick_drops or notice_body or failed_tick_never or unusable_payload"`
Exit code 1, `5 failed, 1 passed, 25 deselected`.

| Test | Result before | Key line |
|---|---|---|
| `test_three_failing_ticks_with_an_accepting_orca_send_exactly_one_notice` | FAILED | `FileNotFoundError: .../coord_watch/fault.json` |
| `test_not_seeded_notice_replay_across_restart` | FAILED | `ValueError: not enough values to unpack (expected 1, got 0)` (no notice sent) |
| `test_a_seeded_tick_drops_an_unsent_notice_of_the_closed_episode` | FAILED | `FileNotFoundError: .../fault.json` |
| `test_the_notice_body_names_the_unread_count_and_at_most_five_gaps` | FAILED | `ValueError: not enough values to unpack (expected 1, got 0)` |
| `test_failed_tick_never_resets_state_files` | FAILED | `assert (7 == 8)` (the planted fault count never rose) |
| `test_unusable_payload_without_state_is_shown_not_counted` | PASSED | pins behaviour that already exists (the module already ends `input_unusable`, nothing counts it); see the mutation below |

## RED by temporary mutation (for the tests that pin existing or guard behaviour)

Each mutation was made with `sed` or a short `uv run python -I` edit of `src/superclaude/cli/coord_watch/pending.py` and reverted by copying the saved file back (`md5sum -c` printed `pending.py: OK` after each batch).

| Mutation | Test | Result |
|---|---|---|
| `tick` counts an unusable payload too (`if getattr(obs, "run", "x"):` instead of `isinstance(obs, Observation) and obs.run`) | `test_unusable_payload_without_state_is_shown_not_counted` | exit 1, `assert ('failed', 'exception') == ('degraded', 'input_unusable')` |
| `_fault_step` resets the record (`{**fault, "count": 1, "notice": None}`) | `test_failed_tick_never_resets_state_files` | exit 1, `assert (1 == 8)` |
| `_fault_close` runs for an unusable payload too (closes the episode and resets `fault.json`) | `test_failed_tick_never_resets_state_files` | exit 1, `assert b'{\n "versio...e": null\n}\n' == b'{"version":... "tries": 2}}'` (the planted file was rewritten clean) |
| `_fault_step` also counts a tick with no known Run (`isinstance(obs, Observation):` only) | `test_a_not_seeded_tick_without_a_known_run_counts_nothing` (`tests/coord_watch/test_pending.py`) | exit 1, `AssertionError: assert ([('Sweep chan...` (a notice was sent) |

## GREEN: real code

Command: `uv run pytest tests/engine/test_quiet_tick.py -q -p no:cacheprovider --tb=short -v -k "three_failing or not_seeded_notice or seeded_tick_drops or notice_body or failed_tick_never or unusable_payload"`
Exit code 0, `6 passed, 25 deselected`: the six tests above each `PASSED`.
`uv run pytest tests/coord_watch/test_pending.py -q -p no:cacheprovider -k without_a_known_run`: exit 0, `1 passed, 61 deselected`.

## Other runs

- `uv run pytest tests/coord_watch tests/engine -q -p no:cacheprovider`: exit 0, `957 passed` (950 before this task, plus the 7 new tests).
- `uv run ruff check` and `uv run ruff format --check` on `pending.py`, `changes.py`, `observation.py`, `tests/engine/test_quiet_tick.py`, `tests/engine/fake_modules.py`, `tests/coord_watch/test_pending.py`: exit 0, clean.
- `git diff` shows `src/superclaude/cli/coord_watch/policy.py` untouched; the refusal counter (`_after_failure`, `send_refusals`) is untouched; the notice goes through the existing `_wire` and the one send template.
