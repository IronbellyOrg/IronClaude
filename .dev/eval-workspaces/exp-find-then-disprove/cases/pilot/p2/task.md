# Task

Count rows in `status`

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/cycle.py`, `status_report` (`cycle.py:2512`) reads the store with `doc = _read_store_doc(store)` (`cycle.py:2544`). Change that line to `doc = record.expand_completed(_read_store_doc(store))`, so the `counts` object (`cycle.py:2547-2549`) counts a claimed row as `claimed` and a tombstone row as `abandoned`, and the stale and retry lists, which look at `unknown` entries and `abandoned` entries with `pending_orphan` only, are unchanged. `slo_report` (`cycle.py:2848`, `stale_count` at `cycle.py:2818`) is not changed: a row is never stale. No `status` key is added.

In `tests/issue_watch/test_cycle.py` add `test_status_counts_rows_as_the_entries_they_stand_for__w13s2` (seed a 40-day-old claim and a tombstone, then compact with `record.compact_store(doc, frozenset(), CYCLE_NOW, 0)`; assert both have rows and no entries before reading status (R2:R2-5): `counts` equals the counts of the same store before compaction, and nothing else in the report differs) and `test_slo_stale_count_ignores_rows__w13s2`.

Constraints:
- Scope is the watcher store, its cycle and the coordinator reader: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, `src/superclaude/cli/issue_pipeline/discover.py`, their tests, and the two design documents `docs/designs/issue-watcher.md` and `docs/designs/issue-watcher-setup.md`. Production code of `src/superclaude/cli/issue_watch/dispatch.py` and `cli.py` is not changed. Out of scope: the state-folder filesystem check, the runbook rewrite, per-issue audit lines, a throttle for the warning, a `status` key, an in-flight cap, and any rule that removes or compacts a `pending`, `launched`, `unknown` or `failed` entry, or an `abandoned` entry that has `pending_at`.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`. Test names carry the suffix `__w13s2`.

Acceptance criteria:
- `status` of a store before and after compaction prints equal `counts`, and equal reports otherwise.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_watch/cycle.py:2544
