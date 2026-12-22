# Task 3: which payload field proves a worker ended

Finding: the payload already carries the proof. No new source note in `src/superclaude/cli/sweep/` and no new read in the watcher were needed.

The proof is two payload fields read together (line numbers are in `src/superclaude/cli/coord_watch/observation.py` after this task):

1. The row field `rows[].detail.dimensions.lifecycle` equal to `"settled"`.
   - Read by `observe` through `_parse_row` at line 179 (`"lifecycle": dims.get("lifecycle")`), and tested for `"settled"` in `_ended` at line 239 (`r.get("lifecycle") == SETTLED`) and in `_unread_rows` at line 302.
   - Where the sweep sets it: `src/superclaude/cli/sweep/report.py` line 919 (`"lifecycle": r.row.lifecycle`), from `classify._lifecycle` (`src/superclaude/cli/sweep/classify.py` lines 956 to 961), which gives `"settled"` only when the Orca outcome of that worker is `succeeded`, `partial` or `failed` (`_SETTLED_OUTCOMES`, line 108; `_settled`, lines 123 to 124). The outcome is `projection.outcome` of the worker-show (`src/superclaude/cli/sweep/probes.py` line 579). A live worker has no settled outcome, so its lifecycle is `running` or `unknown`.

2. The source field `sources[]` entries named `orca worker-list ...` with `unscanned` equal to `None` (a Run worker list read without a gap), and no `orca worker-list ...` entry with an `unscanned` reason.
   - Read by `observe` through `_ended(rows, sources)`, called at `observation.py` lines 378 to 380 (the `sources` list is checked at lines 229 to 235 of `_ended`).
   - Where the sweep sets it: `src/superclaude/cli/sweep/probes.py` line 1541 (`list_name = f"orca worker-list {run}"`) and lines 1556 to 1557 (`record(list_name, listing, buf)`, a `read` entry with `unscanned` None); the gap entries are `orca worker-list <run> page N`, `... rows`, `... row N` (`probes.py` lines 1427, 1468, 1707) and `orca worker-list (ledger Run)` (line 1533), each with an `unscanned` reason. `report.to_json` writes every source with `name`, `coverage`, `age_seconds` and `unscanned` (`src/superclaude/cli/sweep/report.py` lines 1011 to 1019).

Why the two together are the proof: a row `orca:<dispatch>` exists only because the Run worker list named that dispatch (`probes._run_rows`), the settled lifecycle says Orca reports the worker's outcome as final, and the list read in full says no worker was left out or cut. Not a proof: a settled row with no worker-list source in the payload, or with any worker-list gap (`_ended` returns the empty set), or a row whose lifecycle is anything but exactly `settled`.

The predicate is `_ended` (one place). `observe` builds it next to `_contracts_read` and passes it to `_unread_rows` as `ended`. The blockers kept even for an ended dispatch are in `_blocks_ended` (`outside root`, `kept copy refused: ...`, a show-cap or time-budget text) and in `_unread_rows` (a cut `orca worker-show`, a transcript gap for a transcript row); a worker-list or ask-transcript gap still makes `observe` return `complete=False` through `gap`.

Example payload used for the check: the one in `tests/coord_watch/test_observation.py` (`payload()` and `settled()` helpers) and the host-shaped fixture of `test_host_shape_seeds_through_run_tick` in `tests/engine/test_quiet_tick.py`.
