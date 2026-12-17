3e509a4d07392565ae65e5123646211ee7812e29
Review one task for spec compliance.

Task brief: ## Task 8: Normalize a copy of the scan before the quiet fingerprint is taken

Edit `fingerprint` in `src/superclaude/cli/sweep/contract.py` (and add a private helper there). Before `field_values` runs, build a copy of `data` in which `rows` is stably sorted by `row_id`, each row's `notes` list is sorted and has `NOTE_FUTURE` (from `src/superclaude/cli/sweep/classify.py`, which imports only the standard library and `.models`) removed, and `sources` is stably sorted by `(name, unscanned)`. Sort whole rows and whole sources, never each path alone, so two rows that swap their classes still change the hash. Sort keys use only fields in `QUIET_FINGERPRINT_FIELDS`, so a change outside them still cannot change the result. Do not change `QUIET_FINGERPRINT_FIELDS`, `WATCH_CONSUMED_FIELDS` or `field_values`, and do not mutate the input.

Acceptance criteria:
- Tests in `tests/sweep/test_quiet_publication.py` (it already holds the fingerprint tests `test_the_real_to_json_gives_equal_quiet_fingerprints_for_two_scans_at_different_times` and `test_the_fingerprint_reads_only_the_listed_paths`, both still passing): the same scan with `sources` and `rows` reordered and the note "timestamp in the future" moved to another row gives equal fingerprints; two rows swapping their classes give different fingerprints; a row gaining `NOTE_CONTRACT_UNREADABLE` gives a different fingerprint; a changed `sources[].unscanned` text gives a different fingerprint; six shuffled copies of one scan give six equal fingerprints (the LC3 shape).
- A test in `tests/sweep/test_watch_contract.py` or `tests/coord_watch/test_observation.py` pins that `NOTE_FUTURE` is not in the watcher's `UNREAD_NOTES` (`src/superclaude/cli/coord_watch/observation.py`), so dropping it hides nothing the watcher acts on; the pin at `tests/sweep/test_watch_contract.py` that the quiet paths are a subset of the watcher's paths stays green.
- The input is not changed (a test compares it before and after). `uv run pytest tests/sweep tests/engine -q` passes. Mutation check: remove the sort and the reorder test fails.
Global constraints: 
- Keep the 90 s sweep budget and its pins unchanged: `Budget` in `src/superclaude/cli/sweep/probes.py`, `tests/sweep/test_probes_allowlist.py` (the two 90 s assertions), and `tests/engine/test_registry_modules.py` (the 190 s sum). Do not touch `QUIET_FINGERPRINT_FIELDS` or `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py`; their pin in `tests/sweep/test_watch_contract.py` stays green.
- The cutoff never drops a ledger entry that has the reason `live_worktree` or `hook_added`. The first is the owner-approved exception for a live worktree. The second is an addition that the source does not state: `add_run` in `src/superclaude/cli/sweep/ledger.py` gives a Run that was just restarted by the hook the reason `hook_added` and a fresh `added_at` but keeps its old `last_active_at`, so without the exception a restarted Run would drop. Report it as a deviation from the source text.
- The age check is the function `entry_recent` in `src/superclaude/cli/sweep/ledger.py`, not `ledger_entry_recent` in `src/superclaude/cli/sweep/scope.py` as the source note names it: `scope.py` imports only the standard library, while the check needs `STALE_TASK_DAYS` and `_as_dt` from `ledger.py` (which imports `click` and the engine modules). Report it as a deviation from the source text, with this reason.
- The source note says `observe()` takes the Run id as an argument. The plan instead leaves the Run out of `observe` and sets it in the module's `process` stage, so the payload checks still run before the Run lookup (an invalid scan stays `input_unusable` whatever the lookup says, as today) and `Observation` keeps its shape for `src/superclaude/cli/coord_watch/pending.py` and `changes.py`. Report it as a deviation from the source text, with this reason.
- A ledger entry with no usable `last_active_at` (a ledger written before this change, or a Run added by hand) is dropped only when its existing flag `stale_open_tasks_only` is true. Worker times (`worker-show`) are not part of "last active".
- The watcher's lookup of the coordinator Run adds exactly two read-only argvs to its allowlist: `orchestration run-list --json` and `git -C <root> remote get-url origin`. Nothing else is added, and the send argv of `WATCH_SEND` is unchanged. Missing, ambiguous and unreadable all end the tick with the existing token `run_mismatch`: no send, no state change.
- Existing pins change only where the design changes on purpose, and only in the files the tasks name. Tests that pin the old exactly-one-Run rule are rewritten, not deleted.
- Out of scope: the cron line, the host, X-006, switching the wake on, the 90 s budget, reading `git status` in parallel, a timing record in the report, and `/usr/local/bin/superclaude`. The documents keep saying that stage two (the wake) is not switched on.
- Use `uv run` for every Python command and `uvx ruff@0.15.20` for lint and format checks (the version CI uses).
Start sha: 3e509a4d07392565ae65e5123646211ee7812e29
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/contract.py b/src/superclaude/cli/sweep/contract.py
index bf3df48de..1b6012e8a 100644
--- a/src/superclaude/cli/sweep/contract.py
+++ b/src/superclaude/cli/sweep/contract.py
@@ -2,8 +2,9 @@
 
 ``superclaude asks relay`` (``cli/asks/relay.py``) reads a few paths of the JSON that
 ``superclaude sweep run`` prints. This module is the one place that names them, so a change to
-either side shows up in ``tests/sweep/test_relay_contract.py``. It imports only ``report``, which
-imports only ``models``, so ``cli/asks/relay.py`` can import it at load time without a cycle.
+either side shows up in ``tests/sweep/test_relay_contract.py``. It imports only ``report`` (which
+imports only ``models``) and the note constant of ``classify`` (which imports only ``models``), so
+``cli/asks/relay.py`` can import it at load time without a cycle.
 """
 
 from __future__ import annotations
@@ -11,6 +12,8 @@ from __future__ import annotations
 import hashlib
 import json
 
+from .classify import NOTE_FUTURE
+
 # The constant stays defined in ``report``: ``tests/sweep/test_classify.py`` allows ``report.py``
 # to import only ``models`` from this package, so ``report`` cannot import it back from here, and
 # that test is not edited. This is the same object. Follow-up FU-5 (section 11 of the issue 1210 design) moves the definition here.
@@ -80,8 +83,58 @@ def field_values(data: object, path: str) -> list:
     return nodes
 
 
+def _text(value: object) -> str:
+    return value if isinstance(value, str) else ""
+
+
+def _normalized(data: object) -> object:
+    """A copy of ``data`` in a fixed order, so the order of the scan never decides the fingerprint.
+
+    ``rows`` are stably sorted by ``row_id``, each row's ``notes`` are sorted without ``NOTE_FUTURE``
+    (the note "timestamp in the future" moves between rows from scan to scan, and the watcher acts on
+    no such note), and ``sources`` are stably sorted by ``(name, unscanned)``. Whole rows and whole
+    sources are sorted, never one path alone, so two rows that swap their classes still change the
+    hash. The sort keys read only fields that are in ``QUIET_FINGERPRINT_FIELDS``. A value that is
+    not a list, or a row that is not a dict, passes through unchanged; the input is not changed.
+    """
+    if not isinstance(data, dict):
+        return data
+    out = dict(data)
+    rows = data.get("rows")
+    if isinstance(rows, list):
+        out["rows"] = sorted(
+            (_normal_row(row) for row in rows),
+            key=lambda row: _text(row.get("row_id")) if isinstance(row, dict) else "",
+        )
+    sources = data.get("sources")
+    if isinstance(sources, list):
+        out["sources"] = sorted(
+            sources,
+            key=lambda src: (
+                (_text(src.get("name")), _text(src.get("unscanned")))
+                if isinstance(src, dict)
+                else ("", "")
+            ),
+        )
+    return out
+
+
+def _normal_row(row: object) -> object:
+    notes = row.get("notes") if isinstance(row, dict) else None
+    if not isinstance(notes, list):
+        return row
+    kept = [note for note in notes if note != NOTE_FUTURE]
+    # str() as the key: a malformed, non-text note sorts by its text and never raises
+    return {**row, "notes": sorted(kept, key=str)}
+
+
 def fingerprint(data: object, paths: tuple[str, ...] = QUIET_FINGERPRINT_FIELDS) -> str:
-    """The SHA-256 of the values at ``paths``: equal for two scans that differ only elsewhere."""
+    """The SHA-256 of the values at ``paths``: equal for two scans that differ only elsewhere.
+
+    The values are read from ``_normalized(data)``: the order of ``rows``, of each row's ``notes``
+    and of ``sources``, and the note "timestamp in the future", do not change the result.
+    """
+    data = _normalized(data)
     values = {path: field_values(data, path) for path in paths}
     text = json.dumps(values, sort_keys=True, separators=(",", ":"), default=str)
     return hashlib.sha256(text.encode("utf-8")).hexdigest()
diff --git a/tests/coord_watch/test_observation.py b/tests/coord_watch/test_observation.py
index 2862d267a..054f4d57a 100644
--- a/tests/coord_watch/test_observation.py
+++ b/tests/coord_watch/test_observation.py
@@ -334,3 +334,11 @@ def test_the_fold_never_changes_its_inputs(tmp_path):
     fold(record, as_row(tmp_path, rule="terminal_ask"), T0)
 
     assert record == frozen
+
+
+def test_the_future_note_is_not_an_unread_note_so_the_quiet_fingerprint_may_drop_it():
+    """The quiet fingerprint ignores ``NOTE_FUTURE`` (issue 1347); that hides nothing the watcher acts on."""
+    from superclaude.cli.sweep.classify import NOTE_FUTURE
+
+    assert not any(NOTE_FUTURE.startswith(note) for note in observation.UNREAD_NOTES)
+    assert not any(note.startswith(NOTE_FUTURE) for note in observation.UNREAD_NOTES)
diff --git a/tests/sweep/test_quiet_publication.py b/tests/sweep/test_quiet_publication.py
index 43c53a061..3ba6e91b2 100644
--- a/tests/sweep/test_quiet_publication.py
+++ b/tests/sweep/test_quiet_publication.py
@@ -284,3 +284,140 @@ def test_the_fingerprint_reads_only_the_listed_paths():
 
     assert contract.fingerprint(data) == contract.fingerprint(changed)
     assert contract.fingerprint(data) != contract.fingerprint({**data, "window": "4h"})
+
+
+# --- the fingerprint ignores order and the future note (issue 1347, follow-up) -----------------
+
+
+def quiet_scan() -> dict:
+    """A small scan with the paths of ``QUIET_FINGERPRINT_FIELDS`` filled."""
+
+    def row(row_id, cls, notes=()):
+        return {
+            "row_id": row_id,
+            "class": cls,
+            "waiting_kind": None,
+            "rule": "running",
+            "policy": None,
+            "person_started": False,
+            "detail": {"dimensions": {"result": None}},
+            "notes": list(notes),
+        }
+
+    return {
+        "schema_version": 1,
+        "observed_at": "2026-12-14T10:00:00Z",
+        "window": "6h",
+        "scope": {"root": "/x", "runs": ["run_aaaaaaaaaaaa"]},
+        "rows": [
+            row("orca:d1", "working"),
+            row("orca:d2", "idle", ["note b", "note a"]),
+            row("orca:d3", "waiting"),
+        ],
+        "sources": [
+            {"name": "git status a", "unscanned": None},
+            {"name": "git status b", "unscanned": None},
+            {"name": "orca worker-list", "unscanned": "timed out"},
+        ],
+        "ask_coverage": {"complete": True},
+    }
+
+
+def test_the_same_scan_in_another_order_with_the_future_note_elsewhere_has_an_equal_fingerprint():
+    one = quiet_scan()
+    one["rows"][0]["notes"] = [
+        classify_future()
+    ]  # the note sits on row d1 in one scan ...
+    two = quiet_scan()
+    two["rows"].reverse()
+    two["sources"].reverse()
+    by_id = {row["row_id"]: row for row in two["rows"]}
+    by_id["orca:d2"]["notes"] = [
+        "note a",
+        classify_future(),
+        "note b",
+    ]  # ... on d2 here
+
+    assert contract.fingerprint(one) == contract.fingerprint(two)
+
+
+def classify_future() -> str:
+    from superclaude.cli.sweep.classify import NOTE_FUTURE
+
+    return NOTE_FUTURE
+
+
+def test_two_rows_that_swap_their_classes_have_different_fingerprints():
+    one, two = quiet_scan(), quiet_scan()
+    one["rows"][0]["class"], one["rows"][1]["class"] = "idle", "working"
+
+    assert contract.fingerprint(one) != contract.fingerprint(two)
+
+
+def test_a_row_gaining_an_unreadable_note_has_a_different_fingerprint():
+    from superclaude.cli.sweep.classify import NOTE_CONTRACT_UNREADABLE
+
+    one, two = quiet_scan(), quiet_scan()
+    one["rows"][2]["notes"].append(NOTE_CONTRACT_UNREADABLE)
+
+    assert contract.fingerprint(one) != contract.fingerprint(two)
+
+
+def test_a_changed_unscanned_text_has_a_different_fingerprint():
+    one, two = quiet_scan(), quiet_scan()
+    one["sources"][2]["unscanned"] = "cut by the time budget"
+
+    assert contract.fingerprint(one) != contract.fingerprint(two)
+
+
+def test_six_shuffled_copies_of_one_scan_give_six_equal_fingerprints():
+    """The LC3 shape: six quiet ticks of one state, listed in six different orders."""
+    import random
+
+    prints = set()
+    for seed in range(6):
+        scan = quiet_scan()
+        rng = random.Random(seed)
+        rng.shuffle(scan["rows"])
+        rng.shuffle(scan["sources"])
+        scan["rows"][seed % 3]["notes"].append(
+            classify_future()
+        )  # it moves about as well
+        prints.add(contract.fingerprint(scan))
+
+    assert len(prints) == 1
+
+
+def test_the_fingerprint_does_not_change_its_input():
+    import copy
+
+    scan = quiet_scan()
+    scan["rows"].reverse()
+    scan["rows"][0]["notes"] = [classify_future(), "z", "a"]
+    before = copy.deepcopy(scan)
+
+    contract.fingerprint(scan)
+
+    assert scan == before
+
+
+@pytest.mark.parametrize(
+    "data",
+    [
+        {},
+        {"rows": None, "sources": "x"},
+        {"rows": ["not a row", {"row_id": None, "notes": "x"}, {"notes": [1, None]}]},
+        {
+            "sources": [
+                None,
+                {"name": None, "unscanned": 3},
+                {"name": "b"},
+                {"name": "a"},
+            ]
+        },
+        [1, 2],
+        None,
+    ],
+)
+def test_a_malformed_scan_is_fingerprinted_without_an_exception(data):
+    assert len(contract.fingerprint(data)) == 64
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
