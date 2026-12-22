Refs IronbellyOrg/IronClaude#821

## What this change does

The issue watcher keeps one file, `dispatch.json`, with one entry per issue it has looked at. Nothing bounded that file. This change adds a size bound: when a saving cycle ends with the saved file above 1,048,576 bytes (1 MiB), the watcher drops the entries that carry no launch history, and writes one `store_size_limit` warning line to the audit log with the new size (`store_bytes`) and the number of entries removed (`trimmed_entries`). The exit code of the cycle does not change.

This change removes only launch-free `failed` entries that are past their backoff and absent from a complete discovery read. It does not bound a store made of `claimed`, `launched`, `unknown` or `abandoned` entries (the `attempts_exhausted` tombstone included), which keeps growing and is reported by the `store_size_limit` warning. The 1 MiB acceptance test passes on a synthetic mixed store, not on any real store.

## Limits the owner should know

- Removing a `failed` entry restarts its attempt count, which can postpone a later `attempts_exhausted` block.
- Safety holds at the moment of removal and assumes the clock does not go backwards. If it does, an issue that comes back can make its first launch inside what would have been its backoff (a first launch, not a repeat).
- The audit line carries only the count of removed entries, not their issue numbers.

## Not delivered by this change

The issue body also holds two sibling items that this change does not deliver, and they stay with their own work: the check that refuses a state folder that is not on a local disk, and the owner runbook update after the live test.

Two follow-ups are named here and not filed: a durable completion record written by the coordinator (the only way to bound `claimed` entries), and per-issue audit lines if the owner wants them.

## What changed

- `src/superclaude/cli/issue_watch/record.py`: `STORE_SIZE_LIMIT`, `serialize_store` (the exact bytes `save` writes), `trim_eligible` and `trim_store`.
- `src/superclaude/cli/issue_watch/cycle.py`: the trim and the warning in the cycle's final save step, after the consumed-log pruning, never in a dry run.
- `src/superclaude/cli/issue_watch/audit.py`: the new reason `store_size_limit` (warning, exit 0) with its two integer keys.
- Tests in `tests/issue_watch/` and `tests/issue_pipeline/test_discover.py`: byte-exact size boundaries, every entry state, the discovery guard, the warning, launch safety, re-arm, replay, and that the coordinator's claim listing is the same before and after a trim.
- `docs/designs/issue-watcher.md` (transition T-16, follow-up FU-11) and `docs/designs/issue-watcher-setup.md` (the reason-table row and the count of names).

## Checks

`make lint` passes. The tests of `tests/issue_watch` and `tests/issue_pipeline` pass (5634, in a scratch copy that holds the change in a commit). A full `make test` in the working tree, after `make sync-dev`, the dev dependency sync and mode 755 on the scripts, leaves one failure. That test, `test_the_watcher_record_module_is_not_edited`, compares `record.py` with the last saved version and so fails on any working tree where that file is edited and not yet saved in a commit; this change edits that file by design, and the test passes once the change is in a commit.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
