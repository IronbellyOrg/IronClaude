# Task 6 red-green record

Tests added to `tests/coord_watch/test_pending.py` (all use real files through `pending.tick` and the recording `Sender`).

## RED: temporary mutation of `src/superclaude/cli/coord_watch/pending.py`

Mutation (sed, reverted afterwards; `md5sum -c` printed `pending.py: OK` against the saved copy): `MAX_WIRE_CHANGES = 10**9`, `MAX_WIRE_BYTES = 10**12`, the `"full_event"` payload line deleted, `_keep_event` returns at once, `ordered = list(changes)` instead of `urgent_first(changes)`. This stands in for the code before Task 6 (no caps, no urgent-first order, no saved event).

Command: `uv run pytest tests/coord_watch/test_pending.py -p no:cacheprovider -q --tb=line -k "wire_byte or overflow or oversized or same_caps or newest_twenty"`
Exit code 1, `5 failed, 56 deselected`. Key line per test:

| Test | Failing line |
|---|---|
| `test_wire_byte_bounds_and_priority` | `assert 3000 == 1000000000` (the payload keeps all 3000 changes) |
| `test_overflow_remains_readable_after_acceptance` | `KeyError: 'full_event'` |
| `test_a_single_oversized_change_is_left_to_the_saved_event` | `assert ([{'kind': 'ne...] == [])` (the oversized change is still on the wire) |
| `test_a_retry_and_a_superseding_event_carry_the_same_caps` | `KeyError: 'full_event'` |
| `test_only_the_newest_twenty_saved_events_are_kept` | `assert (25 == 25 and 0 == 20)` (no saved events) |

Priority half of `test_wire_byte_bounds_and_priority`, with only `ordered = list(changes)` mutated: exit 1, `1 failed, 60 deselected`,
`assert ['new_row', 'new_row'] == ['result_changed', 'row_gone']`.

## GREEN: real code

Command: `uv run pytest tests/coord_watch/test_pending.py -p no:cacheprovider -v -k "wire_byte or overflow or oversized or same_caps or newest_twenty"`
Exit code 0, `5 passed, 56 deselected`: the five tests above each `PASSED`.

## Other runs

- `uv run pytest tests/coord_watch/test_pending.py -q -p no:cacheprovider`: 61 passed.
- `uv run pytest tests/coord_watch tests/engine -q -p no:cacheprovider`: exit 0, `950 passed` (945 before the five new tests).
- `uv run ruff check` and `uv run ruff format --check` on `pending.py` and `tests/coord_watch/test_pending.py`: exit 0, clean.

## Existing test changed

`test_a_new_epoch_after_a_quarantined_file_sends_one_full_state_bootstrap` (`tests/coord_watch/test_pending.py`) lists the state folder; it now expects the new `events` folder next to `watch.json` and the recovered sibling. The `tests/engine/test_quiet_tick.py` folder comparisons (lines 265 to 285) run after quiet ticks only, so no `events/` folder exists there and they pass unchanged.
