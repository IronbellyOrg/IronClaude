988cf6a7cf6b0fe77edef6ab789b8fbd10a426a5
Review one task for spec compliance.

Task brief: (Task 3 of the plan; AC ids T3.AC1, T3.AC2, ... in order of the Acceptance criteria list)
## Task 3: Store the observed Status and add the re-arm transition

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/record.py`. Add two fields to `StoreDoc`: `seen_status: Mapping[int, tuple[str, datetime]]` (the last observed Status word and its time) and `rearmed: Mapping[int, datetime]`. Raise `SCHEMA_VERSION` (line 31) from 1 to 2 and register `MIGRATIONS[1]` that adds two empty maps. The dry-run file checks `SCHEMA_VERSION` at lines 820 and 856: give it its own constant `DRY_RUN_SCHEMA_VERSION = 1` so a dry-run file written before this change stays valid; leave the config version at `cycle.py:54` alone. Extend `validate`, `_to_raw` and `init_state` (line 753) for the new keys. Add `set_seen_status(doc, n, status, now)` (keeps only closed Project Status words of at most 40 characters, prunes issues no longer discovered, like `set_considered` at line 738) and `rearm(doc, n, now)`: it requires state `claimed` (any other state raises `TransitionError`), removes the entry as `reset_entry` (line 706) does, moves a non-null `consumed_at` into `consumed_log`, prunes the log and sets `rearmed[n] = now`. Add tests to `tests/issue_watch/test_record.py`: migration of a version 1 file, round trip, `rearm` from `claimed` with `day_cap_count` (line 699) equal before and after, refusal from every other state, pruning and a version 1 dry-run file still loading. Find every test that asserts the store version with a search for `SCHEMA_VERSION` and `schema_version` in `tests/issue_watch/` (about 20 sites in `test_cycle.py`, `test_cli.py`, `test_cli_e2e.py`, `test_dispatch.py`, `test_first_run.py`) and update only the store-version ones.

Acceptance criteria:
- A version 1 store loads, is migrated in memory to version 2 with empty maps and is saved at version 2; a version 3 file is still refused with the existing `StoreError`; a version 1 dry-run file still loads.
- After `rearm` the entry is absent and `day_cap_count` is unchanged, so repeated runs of one issue cannot exceed `DAY_CAP` (`cycle.py:36`).
- `FileStore` (line 334) writes the new keys through its existing atomic save; `tests/issue_watch/test_record.py`, `test_concurrency.py` and `test_crash_injection.py` pass.

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: 988cf6a7cf6b0fe77edef6ab789b8fbd10a426a5
Diff against the start snapshot:
diff --git a/src/superclaude/cli/issue_watch/record.py b/src/superclaude/cli/issue_watch/record.py
index b1e8f46e1..0ca01c1fc 100644
--- a/src/superclaude/cli/issue_watch/record.py
+++ b/src/superclaude/cli/issue_watch/record.py
@@ -28,9 +28,12 @@ from superclaude.cli.issue_watch.predicates import (
     valid_operation_id,
 )
 
-SCHEMA_VERSION = 1
+SCHEMA_VERSION = 2
 """Store schema version this module reads and writes."""
 
+DRY_RUN_SCHEMA_VERSION = 1
+"""Version of ``dry-run.json``; separate so an older shadow file stays valid."""
+
 ENTRY_STATES = frozenset(
     {"pending", "launched", "unknown", "failed", "abandoned", "claimed"}
 )
@@ -99,6 +102,8 @@ class StoreDoc:
     considered: Mapping[int, datetime]
     consumed_log: tuple[datetime, ...]
     entries: Mapping[int, Entry]
+    seen_status: Mapping[int, tuple[str, datetime]]
+    rearmed: Mapping[int, datetime]
 
 
 @dataclass(frozen=True)
@@ -126,8 +131,13 @@ _STORE_KEYS = frozenset(
         "considered",
         "consumed_log",
         "entries",
+        "seen_status",
+        "rearmed",
     }
 )
+_STATUS_WORD = re.compile(r"[A-Za-z][A-Za-z0-9 +\-]{0,39}")
+"""A closed Project Status word: at most 40 characters, no text from an issue."""
+_SEEN_KEYS = frozenset({"status", "at"})
 _ENTRY_KEYS = frozenset(Entry.__dataclass_fields__)
 _DECIMAL_KEY = re.compile(r"[1-9][0-9]{0,8}")  # at most 9 digits: int() stays cheap
 
@@ -165,6 +175,15 @@ def _issue_key(key: object) -> int:
     return number
 
 
+def _seen(raw: object) -> tuple[str, datetime]:
+    if not isinstance(raw, dict) or set(raw) != _SEEN_KEYS:
+        raise _invalid()
+    status = raw["status"]
+    if not isinstance(status, str) or _STATUS_WORD.fullmatch(status) is None:
+        raise _invalid()
+    return status, _time(raw["at"])
+
+
 def _entry(key: object, raw: object) -> Entry:
     number = _issue_key(key)
     if not isinstance(raw, dict) or set(raw) != _ENTRY_KEYS:
@@ -229,8 +248,12 @@ def validate(raw: object) -> StoreDoc:
     considered = raw["considered"]
     consumed_log = raw["consumed_log"]
     entries = raw["entries"]
+    seen_status = raw["seen_status"]
+    rearmed = raw["rearmed"]
     if not isinstance(considered, dict) or not isinstance(entries, dict):
         raise _invalid()
+    if not isinstance(seen_status, dict) or not isinstance(rearmed, dict):
+        raise _invalid()
     if not isinstance(consumed_log, list):
         raise _invalid()
     return StoreDoc(
@@ -241,11 +264,18 @@ def validate(raw: object) -> StoreDoc:
         considered={_issue_key(k): _time(v) for k, v in considered.items()},
         consumed_log=tuple(_time(t) for t in consumed_log),
         entries={_issue_key(k): _entry(k, v) for k, v in entries.items()},
+        seen_status={_issue_key(k): _seen(v) for k, v in seen_status.items()},
+        rearmed={_issue_key(k): _time(v) for k, v in rearmed.items()},
     )
 
 
-MIGRATIONS: dict[int, Callable[[dict], dict]] = {}
-"""Version v -> pure function producing the v + 1 document; ships empty."""
+def _migrate_1_to_2(doc: dict) -> dict:
+    """Version 1 to 2: add the empty ``seen_status`` and ``rearmed`` maps."""
+    return {**doc, "schema_version": 2, "seen_status": {}, "rearmed": {}}
+
+
+MIGRATIONS: dict[int, Callable[[dict], dict]] = {1: _migrate_1_to_2}
+"""Version v -> pure function producing the v + 1 document."""
 
 
 def migrate(
@@ -304,6 +334,11 @@ def _to_raw(doc: StoreDoc) -> dict:
         "considered": {str(n): format_utc(t) for n, t in doc.considered.items()},
         "consumed_log": [format_utc(t) for t in doc.consumed_log],
         "entries": {str(n): _entry_raw(e) for n, e in doc.entries.items()},
+        "seen_status": {
+            str(n): {"status": status, "at": format_utc(at)}
+            for n, (status, at) in doc.seen_status.items()
+        },
+        "rearmed": {str(n): format_utc(t) for n, t in doc.rearmed.items()},
     }
 
 
@@ -720,6 +755,51 @@ def reset_entry(doc: StoreDoc, n: int, now: datetime) -> StoreDoc:
     return prune_consumed_log(replace(doc, entries=entries, consumed_log=log), now)
 
 
+def rearm(doc: StoreDoc, n: int, now: datetime) -> StoreDoc:
+    """Re-arm a ``claimed`` entry after a person's move to Implement.
+
+    Removes the entry as ``reset_entry`` does (the old ``consumed_at`` moves to
+    ``consumed_log``, so ``day_cap_count`` is unchanged) and records
+    ``rearmed[n] = now``, the floor the claim-marker check uses. Any other state,
+    or no entry, raises ``TransitionError``.
+    """
+    entry = doc.entries.get(n)
+    if entry is None or entry.state != "claimed":
+        raise _refuse(n, _state_of(doc, n), "rearm")
+    entries = {k: v for k, v in doc.entries.items() if k != n}
+    log = doc.consumed_log
+    if entry.consumed_at is not None:
+        log = (*log, entry.consumed_at)
+    rearmed = {**doc.rearmed, n: now}
+    return prune_consumed_log(
+        replace(doc, entries=entries, consumed_log=log, rearmed=rearmed), now
+    )
+
+
+def set_seen_status(
+    doc: StoreDoc,
+    n: int,
+    status: str,
+    now: datetime,
+    discovered: Iterable[int] | None = None,
+) -> StoreDoc:
+    """Record the Status word observed for issue ``n`` at ``now``.
+
+    Only a closed Status word (at most 40 characters) is kept; anything else
+    leaves ``doc`` unchanged. With ``discovered``, records and re-arm floors of
+    issues no longer discovered are pruned, like ``set_considered``.
+    """
+    if not isinstance(status, str) or _STATUS_WORD.fullmatch(status) is None:
+        return doc
+    seen = {**doc.seen_status, n: (status, now)}
+    rearmed = dict(doc.rearmed)
+    if discovered is not None:
+        keep = set(discovered)
+        seen = {k: v for k, v in seen.items() if k in keep}
+        rearmed = {k: v for k, v in rearmed.items() if k in keep}
+    return replace(doc, seen_status=seen, rearmed=rearmed)
+
+
 def reset_rate_limit(doc: StoreDoc) -> StoreDoc:
     """``reset --rate-limit``: clear ``next_permitted_at``."""
     return replace(doc, next_permitted_at=None)
@@ -767,6 +847,8 @@ def init_state(state_dir: Path, now: datetime) -> FileStore:
         considered={},
         consumed_log=(),
         entries={},
+        seen_status={},
+        rearmed={},
     )
     _to_raw(doc)  # a naive ``now`` raises ValueError before anything is created
     lock_path = state_dir / LOCK_FILE
@@ -817,7 +899,10 @@ class DryRunDoc:
 def _dry_run_doc(raw: object) -> DryRunDoc:
     if not isinstance(raw, dict) or set(raw) != _DRY_RUN_KEYS:
         raise _invalid()
-    if not _is_int(raw["schema_version"]) or raw["schema_version"] != SCHEMA_VERSION:
+    if (
+        not _is_int(raw["schema_version"])
+        or raw["schema_version"] != DRY_RUN_SCHEMA_VERSION
+    ):
         raise _invalid()
     considered, launches = raw["considered"], raw["shadow_launches"]
     if not isinstance(considered, dict) or not isinstance(launches, list):
@@ -853,7 +938,7 @@ def save_dry_run(state_dir: Path, doc: DryRunDoc) -> None:
     from superclaude.cli.swarm.atomic import write_prepared_bytes  # C18
 
     raw = {
-        "schema_version": SCHEMA_VERSION,
+        "schema_version": DRY_RUN_SCHEMA_VERSION,
         "considered": {str(n): format_utc(t) for n, t in doc.considered.items()},
         "shadow_launches": [format_utc(t) for t in doc.shadow_launches],
     }
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index ced7abe83..3adb4b3d4 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -5112,7 +5112,9 @@ def _v0_store(tmp_state) -> record.FileStore:
         next_permitted_at=format_utc(CYCLE_NOW + timedelta(hours=1)),
     )
     path.write_bytes(json.dumps(raw).encode())
-    return record.FileStore(tmp_state.state_dir, migrations={0: _v0_to_v1})
+    return record.FileStore(
+        tmp_state.state_dir, migrations={0: _v0_to_v1, 1: record.MIGRATIONS[1]}
+    )
 
 
 def test_a_real_cycle_saves_a_migrated_store_at_the_current_version__df17_c9(
@@ -5126,7 +5128,7 @@ def test_a_real_cycle_saves_a_migrated_store_at_the_current_version__df17_c9(
     assert (res.exit_code, res.reason) == (5, "rate_limited")
     written = json.loads(path.read_text(encoding="utf-8"))
     assert path.read_bytes() != before
-    assert written["schema_version"] == 1
+    assert written["schema_version"] == record.SCHEMA_VERSION == 2
     assert "legacy_note" not in written
     assert deps.runner.calls == []
 
diff --git a/tests/issue_watch/test_record.py b/tests/issue_watch/test_record.py
index 905d18f43..742698643 100644
--- a/tests/issue_watch/test_record.py
+++ b/tests/issue_watch/test_record.py
@@ -50,6 +50,8 @@ TOP_KEYS = [
     "considered",
     "consumed_log",
     "entries",
+    "seen_status",
+    "rearmed",
 ]
 ENTRY_KEYS = [
     "issue",
@@ -127,13 +129,15 @@ def failed_entry_raw(n: int = 9) -> dict:
 def store_raw(**over: object) -> dict:
     """A valid on-disk document with one ``pending`` and one ``failed`` entry."""
     raw = {
-        "schema_version": 1,
+        "schema_version": 2,
         "created_at": "2026-11-07T10:00:00Z",
         "next_permitted_at": None,
         "last_completed_cycle_at": "2026-11-07T11:30:00Z",
         "considered": {"7": T0, "9": T0},
         "consumed_log": ["2026-11-06T13:00:00Z"],
         "entries": {"7": entry_raw(7), "9": failed_entry_raw(9)},
+        "seen_status": {"7": {"status": "In review", "at": T0}},
+        "rearmed": {"7": T0},
     }
     return _apply(raw, over)
 
@@ -174,7 +178,7 @@ def hold(store: FileStore):
 def test_valid_document_loads_with_int_keys_and_aware_times(tmp_state):
     put(tmp_state, store_raw())
     doc = tmp_state.load()
-    assert doc.schema_version == 1
+    assert doc.schema_version == 2
     assert doc.created_at == datetime(2026, 11, 7, 10, 0, tzinfo=timezone.utc)
     assert sorted(doc.entries) == [7, 9]
     assert sorted(doc.considered) == [7, 9]
@@ -413,8 +417,8 @@ def test_ac22_naive_or_non_z_time_is_store_invalid__nfr011(tmp_state, place, bad
 
 @pytest.mark.parametrize(
     "version",
-    [True, False, "1", 1.0, None, 2, 99, 0, -1],
-    ids=["true", "false", "str", "float", "null", "two", "99", "zero", "minus1"],
+    [True, False, "1", 1.0, None, 3, 99, 0, -1],
+    ids=["true", "false", "str", "float", "null", "three", "99", "zero", "minus1"],
 )
 def test_ac22_bad_schema_version_is_store_invalid__nfr011(tmp_state, version):
     assert_invalid(tmp_state, json.dumps(store_raw(schema_version=version)).encode())
@@ -432,7 +436,9 @@ def test_validate_rejects_non_dict_input_without_touching_files():
 
 def v0_raw() -> dict:
     """A test-only v0 document: version 0 plus a legacy key the step removes."""
-    raw = store_raw(schema_version=0)
+    raw = store_raw(schema_version=0, seen_status={}, rearmed={})
+    for key in ("seen_status", "rearmed"):  # a v0/v1 document has neither map
+        del raw[key]
     raw["legacy_note"] = "kept only in v0"
     return raw
 
@@ -444,15 +450,19 @@ def v0_to_v1(doc: dict) -> dict:
     return new
 
 
+V0_STEPS = {0: v0_to_v1, 1: record.MIGRATIONS[1]}
+EMPTY_MAPS = {"seen_status": {}, "rearmed": {}}
+
+
 def test_ac22_migrate_keeps_every_entry_and_consumed_at__nfr011():
     old = v0_raw()
     snapshot = json.dumps(old, sort_keys=True)
-    moved = migrate(old, migrations={0: v0_to_v1})
-    assert moved["schema_version"] == 1
+    moved = migrate(old, migrations=V0_STEPS)
+    assert moved["schema_version"] == 2
     assert json.dumps(old, sort_keys=True) == snapshot  # input never mutated
     assert moved["entries"] == store_raw()["entries"]
     doc = validate(moved)
-    assert doc == validate(store_raw())
+    assert doc == validate(store_raw(**EMPTY_MAPS))
     assert doc.entries[7].consumed_at == FIXED_NOW
     assert doc.entries[9].consumed_at is None
 
@@ -463,8 +473,8 @@ def test_migrate_current_version_is_returned_as_is():
     assert migrate(raw) is raw
 
 
-def test_migrations_ship_empty_and_default_has_no_step_for_v0():
-    assert record.MIGRATIONS == {}
+def test_migrations_ship_the_v1_step_and_default_has_no_step_for_v0():
+    assert set(record.MIGRATIONS) == {1}
     with pytest.raises(StoreError) as info:
         migrate(v0_raw())
     assert info.value.reason == "store_invalid"
@@ -496,7 +506,7 @@ def test_ac22_migrate_chains_steps_in_order__nfr011(monkeypatch):
         ({}, {}),
         ({"schema_version": True}, {}),
         ({"schema_version": "0"}, {0: v0_to_v1}),
-        ({"schema_version": 2}, {0: v0_to_v1}),
+        ({"schema_version": 3}, {0: v0_to_v1}),
         ({"schema_version": 0}, {}),
         ({"schema_version": 0}, {0: lambda d: {**d, "schema_version": 0}}),
         ({"schema_version": 0}, {0: lambda d: {**d, "schema_version": 2}}),
@@ -529,11 +539,11 @@ def test_ac22_file_store_migrates_in_memory_and_never_writes__nfr011(tmp_state):
     data = put(tmp_state, v0_raw())
     path = tmp_state.state_dir / "dispatch.json"
     os.utime(path, ns=(OLD_NS, OLD_NS))
-    store = FileStore(tmp_state.state_dir, migrations={0: v0_to_v1})
+    store = FileStore(tmp_state.state_dir, migrations=V0_STEPS)
     assert store.migrated is False
     doc = store.load()
     assert store.migrated is True
-    assert doc == validate(store_raw())
+    assert doc == validate(store_raw(**EMPTY_MAPS))
     assert doc.entries[7].consumed_at == FIXED_NOW
     # A dry-run style flow loads (twice) and never saves: the file is untouched.
     assert store.load() == doc
@@ -543,10 +553,10 @@ def test_ac22_file_store_migrates_in_memory_and_never_writes__nfr011(tmp_state):
 
 def test_ac22_saving_a_migrated_store_writes_the_current_version__nfr011(tmp_state):
     put(tmp_state, v0_raw())
-    store = FileStore(tmp_state.state_dir, migrations={0: v0_to_v1})
+    store = FileStore(tmp_state.state_dir, migrations=V0_STEPS)
     store.save(store.load())
     written = json.loads((tmp_state.state_dir / "dispatch.json").read_bytes())
-    assert written["schema_version"] == 1
+    assert written["schema_version"] == 2
     assert "legacy_note" not in written
     assert store.load().entries[7].consumed_at == FIXED_NOW
     assert store.migrated is False
@@ -562,7 +572,7 @@ def test_file_store_without_seam_uses_the_module_migrations(tmp_state):
 
 def test_ac22_a_failed_load_resets_migrated__nfr011(tmp_state):
     put(tmp_state, v0_raw())
-    store = FileStore(tmp_state.state_dir, migrations={0: v0_to_v1})
+    store = FileStore(tmp_state.state_dir, migrations=V0_STEPS)
     store.load()
     assert store.migrated is True
     put(store, store_raw(entries=[]))
@@ -1807,18 +1817,20 @@ def test_ac17_init_state_writes_an_empty_store_stamped_with_now__fr026(tmp_path)
     store = init_state(tmp_path / "state", FIXED_NOW)
     doc = store.load()
     assert doc.created_at == FIXED_NOW
-    assert doc.schema_version == 1
+    assert doc.schema_version == 2
     assert doc.next_permitted_at is None
     assert doc.last_completed_cycle_at is None
     assert (dict(doc.considered), doc.consumed_log, dict(doc.entries)) == ({}, (), {})
     assert json.loads((store.state_dir / "dispatch.json").read_bytes()) == {
-        "schema_version": 1,
+        "schema_version": 2,
         "created_at": T0,
         "next_permitted_at": None,
         "last_completed_cycle_at": None,
         "considered": {},
         "consumed_log": [],
         "entries": {},
+        "seen_status": {},
+        "rearmed": {},
     }
     assert (store.state_dir / "lock").read_bytes() == b""
     later = init_state(tmp_path / "later", NOW_B)
@@ -2375,3 +2387,127 @@ def test_set_last_completed_stamps_exactly_now_and_nothing_else():
         == doc
     )
     assert doc == before
+
+
+# ------------------------------------------------- seen_status, rearmed, rearm (891)
+
+
+def v1_raw() -> dict:
+    """A version 1 store: no ``seen_status`` and no ``rearmed``."""
+    raw = store_raw(schema_version=1)
+    del raw["seen_status"], raw["rearmed"]
+    return raw
+
+
+def test_a_version_1_store_loads_migrated_and_is_saved_at_version_2(tmp_state):
+    put(tmp_state, v1_raw())
+    doc = tmp_state.load()
+    assert tmp_state.migrated is True
+    assert doc.schema_version == 2
+    assert (dict(doc.seen_status), dict(doc.rearmed)) == ({}, {})
+    assert sorted(doc.entries) == [7, 9]
+    tmp_state.save(doc)
+    written = json.loads((tmp_state.state_dir / "dispatch.json").read_bytes())
+    assert written["schema_version"] == 2
+    assert written["seen_status"] == {} and written["rearmed"] == {}
+    assert tmp_state.load() == doc and tmp_state.migrated is False
+
+
+def test_a_version_3_store_is_still_refused(tmp_state):
+    assert_invalid(tmp_state, json.dumps(store_raw(schema_version=3)).encode())
+
+
+def test_seen_status_and_rearmed_round_trip(tmp_state):
+    raw = store_raw(
+        seen_status={"7": {"status": "Backlog", "at": T0}}, rearmed={"9": T0}
+    )
+    doc = validate(raw)
+    assert doc.seen_status == {7: ("Backlog", FIXED_NOW)}
+    assert doc.rearmed == {9: FIXED_NOW}
+    assert record._to_raw(doc) == raw
+    tmp_state.save(doc)
+    assert tmp_state.load() == doc
+
+
+@pytest.mark.parametrize(
+    "bad",
+    [
+        {"7": ["Backlog", T0]},
+        {"7": {"status": "Backlog"}},
+        {"7": {"status": "x" * 41, "at": T0}},
+        {"7": {"status": "", "at": T0}},
+        {"7": {"status": "Back\nlog", "at": T0}},
+        {"7": {"status": 5, "at": T0}},
+        {"7": {"status": "Backlog", "at": "yesterday"}},
+        {"0": {"status": "Backlog", "at": T0}},
+        [],
+    ],
+)
+def test_a_bad_seen_status_is_store_invalid(tmp_state, bad):
+    assert_invalid(tmp_state, json.dumps(store_raw(seen_status=bad)).encode())
+
+
+@pytest.mark.parametrize("bad", [{"7": 5}, {"7": "x"}, {"x": T0}, []])
+def test_a_bad_rearmed_is_store_invalid(tmp_state, bad):
+    assert_invalid(tmp_state, json.dumps(store_raw(rearmed=bad)).encode())
+
+
+def test_set_seen_status_keeps_closed_words_and_prunes_undiscovered():
+    doc = validate(store_raw())
+    later = NOW_B
+    moved = record.set_seen_status(doc, 9, "Ready", later, discovered=[7, 9])
+    assert moved.seen_status == {7: ("In review", FIXED_NOW), 9: ("Ready", later)}
+    for word in ("", "x" * 41, "a\nb", "<b>", 7):
+        assert record.set_seen_status(doc, 9, word, later) == doc
+    pruned = record.set_seen_status(moved, 9, "Done", later, discovered=[9])
+    assert pruned.seen_status == {9: ("Done", later)}
+    assert pruned.rearmed == {}  # issue 7's floor goes with it
+
+
+def claimed_doc() -> StoreDoc:
+    raw = entry_raw(7, state="claimed")
+    return doc_of(raw, consumed_log=("2026-11-07T11:30:00Z",))
+
+
+def test_rearm_removes_the_claimed_entry_and_keeps_the_day_cap_count():
+    doc = claimed_doc()
+    before = record.day_cap_count(doc, NOW_B)
+    after = record.rearm(doc, 7, NOW_B)
+    assert 7 not in after.entries
+    assert after.rearmed[7] == NOW_B
+    assert record.day_cap_count(after, NOW_B) == before == 2
+    assert FIXED_NOW in after.consumed_log
+
+
+def test_rearm_prunes_the_consumed_log():
+    doc = doc_of(entry_raw(7, state="claimed"), consumed_log=("2026-11-01T00:00:00Z",))
+    after = record.rearm(doc, 7, NOW_B)
+    assert datetime(2026, 11, 1, tzinfo=timezone.utc) not in after.consumed_log
+
+
+@pytest.mark.parametrize("state", sorted(record.ENTRY_STATES - {"claimed"}))
+def test_rearm_is_refused_from_every_other_state(state):
+    doc = doc_in(state)
+    with pytest.raises(TransitionError):
+        record.rearm(doc, 7, NOW_B)
+
+
+def test_rearm_is_refused_without_an_entry():
+    with pytest.raises(TransitionError):
+        record.rearm(doc_in(None), 7, NOW_B)
+
+
+def test_a_version_1_dry_run_file_still_loads_and_save_keeps_version_1(tmp_path):
+    assert record.DRY_RUN_SCHEMA_VERSION == 1
+    (tmp_path / record.DRY_RUN_FILE).write_text(
+        json.dumps(
+            {"schema_version": 1, "considered": {"7": T0}, "shadow_launches": [T0]}
+        )
+    )
+    doc, replaced = record.load_dry_run(tmp_path)
+    assert replaced is False
+    assert doc.considered == {7: FIXED_NOW}
+    record.save_dry_run(tmp_path, doc)
+    saved = json.loads((tmp_path / record.DRY_RUN_FILE).read_text())
+    assert saved["schema_version"] == 1
+    assert record.load_dry_run(tmp_path) == (doc, False)
diff --git a/tests/issue_watch/test_slo_helper.py b/tests/issue_watch/test_slo_helper.py
index c2b14cb3b..eb1f7b7e6 100644
--- a/tests/issue_watch/test_slo_helper.py
+++ b/tests/issue_watch/test_slo_helper.py
@@ -118,6 +118,8 @@ def _doc(*entries: record.Entry) -> record.StoreDoc:
         considered={},
         consumed_log=(),
         entries={e.issue: e for e in entries},
+        seen_status={},
+        rearmed={},
     )
 
 

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor): dependents of StoreDoc / SCHEMA_VERSION / record.init_state outside the diff: src/superclaude/cli/issue_watch/cycle.py, cli.py, dispatch code constructing StoreDoc (not edited by this task; later Task 6 wires them). Full tests/issue_watch/ ran 3076 passed per implementer (reviewer may re-run).
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review):
Saved-probe re-check hit locations (may be empty):

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
