# Task

Add `STORE_SIZE_LIMIT` and `serialize_store`, and make `FileStore.save` use it

In `src/superclaude/cli/issue_watch/record.py` add the module constant `STORE_SIZE_LIMIT = 1_048_576` and the function `serialize_store(doc: StoreDoc) -> bytes`, which returns exactly the bytes `FileStore.save` writes today: `json.dumps(_to_raw(doc), sort_keys=True, indent=2, ensure_ascii=True)` encoded, plus a final newline (`record.py:452-454`). Change `FileStore.save` (`record.py:448-456`) to call it. Keep the write order `write_prepared_bytes`, then `os.chmod(path, 0o600)`, then `_fsync_dir`. See `./source.md` section 3.2. In `tests/issue_watch/test_record.py` add `test_serialize_store_is_the_exact_saved_bytes__w13` and `test_store_size_limit_is_one_mib__w13`, reusing `entry_raw` (line 88), `store_raw` (line 133), `doc_of` (line 1017) and the `tmp_state` fixture (`tests/issue_watch/conftest.py:250`).

Constraints:
- Scope is the watcher only: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, their tests, `tests/issue_pipeline/test_discover.py` and two design documents. No schema change, no new entry field, no compaction, no `status` key, no stored throttle, no per-issue audit line, no in-flight cap, no state-folder filesystem check and no runbook rewrite.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Requirement numbers 001 to 021 in the tables of `./source.md` are the merged requirements of the brainstorm; test names carry the suffix `__w13`.

Acceptance criteria:
- After `FileStore.save(doc)` the bytes of `dispatch.json` equal `serialize_store(doc)`, checked for the `store_raw()` document and for a document whose entry holds a non-ASCII `launch_login`, so the escaping is covered.
- `STORE_SIZE_LIMIT` equals 1,048,576 and is pinned by a test.
- `FileStore.save` keeps its signature and its write order; the `Store` Protocol (`record.py:396-409`) is unchanged.
