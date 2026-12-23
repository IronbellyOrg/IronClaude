e9e1db054e4ea0bedef24f4d861009523d2b034f
Review one task for spec compliance.

Task brief: 
## Task 9: Publish the progress object through to_json with the size fit

Depends on: Task 7

Edit `src/superclaude/cli/sweep/report.py`: `to_json` (line 1063) builds `build_document(...)` from `result.worktrees[*].progress` (for a worktree whose `progress` is None, once other worktrees carry facts, it builds `unknown_worktree(worktree_key, label, "unread")` from that worktree's path; R2:F8), applies `fit_budget` (step 1) against the byte length of the rest of the scan, and adds the key `progress` beside `worktrees` (block at lines 1119 to 1142) only when at least one worktree carries progress facts: a result with no worktrees, or with every `progress` None, gets no `progress` key and its output stays byte-equal to today. Step 2 of the size fit (section 4.6 of `./source.md`, Revision 1) runs here when `fit_budget` returns `still_over_by` above 0: from the last worktree backwards, `to_json` empties the `packages` list of each `worktrees[]` entry and gives that entry one new key `packages_omitted` (an integer, present only on a cut entry) until the file fits; session rows are never touched. `observedAt` is the sweep's `collected.end` and `generatedAt` is the scan's `observed_at` (R2:F15: that is the sweep run's own `SweepContext.now`, built before collection starts in `src/superclaude/cli/sweep/commands.py`, so it precedes `observedAt` by up to the run's duration; `to_json` is pure and `Module.output` is not edited, so no later publication clock exists, and the plan states this instead of the requirement's wording "publication time"). The module is not edited: `Module.output` in `src/superclaude/cli/sweep/module.py` calls `to_json` once per tick and both `quiet_step` (line 217) and `output_step` (line 99) publish that scan, so the key rides both publications. `src/superclaude/cli/sweep/contract.py` is not edited: `progress` stays out of `WATCH_CONSUMED_FIELDS` (line 50). Edit `tests/sweep/test_cli_contract.py` on purpose: that file drives the real collect, so every worktree carries facts and the exact top-level key set (`test_golden_v1_top_level_key_set_is_fifteen_keys_with_schema_version_1`, lines 1110 to 1132, `len(payload) == 15`) and the exact-key map `GOLDEN_V1` (line 1014) must gain `progress`; rename that test to say sixteen keys, add the key to its set and to `GOLDEN_V1`, in the same additive style as the earlier `asks`, `safety_net` and `ask_coverage` entries (the schema version stays 1). `tests/sweep/test_report.py:2036-2044` builds its worktrees without facts, so it gets no `progress` key and passes unchanged. Add tests: `tests/sweep/test_report.py` (the key is additive and every earlier key is byte-equal when facts are present; absent when no worktree carries facts; step 2 cuts the lists and marks them), `tests/sweep/test_quiet_publication.py` (a changed ledger changes `progress` on a quiet tick and creates no new report pair, and two ticks over unchanged facts stay quiet), `tests/sweep/test_watch_contract.py` (a pin that no `progress` path is in `WATCH_CONSUMED_FIELDS`). Record two timing figures in `./artifacts/t9-timing.md`: `read_progress_inputs` over a synthetic 29-worktree fixture, each listing 105 to-do packages, and the wall time of one real run of the sweep on this checkout after the change (`uv run superclaude sweep run`, all its worktrees).

Covers: REQ-1099003, REQ-1099004, REQ-1099006

Acceptance criteria:
- T9.AC1: `to_json` output for a result with no progress facts (no worktrees, or every `progress` None) is byte-equal to its output before this change; with progress facts and no cut, only the new `progress` key differs; after a step 2 cut, only `progress`, the emptied `packages` lists and the new `packages_omitted` keys of the cut `worktrees[]` entries differ (D-004). The callers that read the sweep JSON pass: `tests/sweep/test_report.py`, `tests/sweep/test_terminal_ask.py`, `tests/sweep/test_classify.py`, `tests/asks/test_asks.py` and `src/superclaude/cli/sweep/module.py`, and `uv run pytest tests/sweep -q` passes with the one edit to `tests/sweep/test_cli_contract.py` named above and no other edited assertion.
- T9.AC2: A 100-worktree sweep file built by the test, each worktree listing 235 package entries of the real entry size (about 86 bytes compact, about 91 bytes as the live file is written), has a scan without `progress` that already exceeds `SWEEP_FILE_BUDGET_BYTES` (1,835,008 bytes, 1.75 MiB; the test asserts this before the cut). After both fit steps (D-001): `progress.omittedWorktrees` is 100, coverage is `partial`, the `worktrees[]` entries cut from the last backwards have an empty `packages` list and an integer `packages_omitted`, the whole file is at or under 1.75 MiB (so under `SWEEP_FILE_MAX_BYTES`, `src/superclaude/cli/observe/sweepfile.py:26`), the session rows are byte-equal to the uncut output and the existing `parse_sweep` returns state ok.
- T9.AC3: A second fixture with shorter package lists, built so that the scan without `progress` is under the budget and with `progress` is over it (the test asserts both before the cut), keeps the first `progress` rows after step 1: `omittedWorktrees` is above 0 and no `worktrees[]` entry has `packages_omitted` (D-001).
- T9.AC4: Stop rule (D-001): when the session rows alone exceed the budget, every list is emptied and the file is published over the budget with coverage `partial` (R1:F1), and the test asserts the file size is above the budget; it is never truncated and session rows are never dropped.
- T9.AC5: A quiet-tick test shows the published `latest.json` carries the new fraction after one appended `complete` line, with no new report pair written.
- T9.AC6: `./artifacts/t9-timing.md` holds the measured seconds and the fixture size of the synthetic read, and the wall time of one real run of `uv run superclaude sweep run` on this checkout after the change; the pass line is under 90 seconds for the real run with no worktree row marked unscanned because of the budget.
- T9.AC7: Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:406
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: e9e1db054e4ea0bedef24f4d861009523d2b034f
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index 4e21f6786..2238f1b2f 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -40,9 +40,14 @@ report's own "Next inspection" sentence for the row's rule, tagged ``derived``)
 
 from __future__ import annotations
 
+import dataclasses
+import json
 import re
 import unicodedata
 
+from superclaude import __version__
+from superclaude.contracts import progress as progress_contract
+
 from .models import (
     CLASSES,
     INBOX_ROW_CLASS,
@@ -1060,6 +1065,95 @@ def _ask_coverage(result: SweepResult) -> dict[str, object]:
     }
 
 
+def _json_len(value: object) -> int:
+    """Bytes of ``value`` as the sweep file writes it (``json.dumps`` with its defaults)."""
+    return len(json.dumps(value).encode("utf-8"))
+
+
+_PROGRESS_KEY_BYTES = len(
+    ', "progress": '
+)  # what the key adds to the object that precedes it
+
+
+def _progress_facts(
+    result: SweepResult,
+) -> list[progress_contract.WorktreeFacts] | None:
+    """One facts row per worktree, or None when no worktree carries progress facts.
+
+    A worktree whose ``progress`` is None (its state was built outside ``read_worktree``) gets an
+    unknown row with reason ``unread``, so it stays in the discovered and unknown counts.
+    """
+    if not any(w.progress is not None for w in result.worktrees):
+        return None
+    rows = []
+    for w in result.worktrees:
+        facts = w.progress
+        if facts is None:
+            key = _norm_path(w.path).rsplit("/", 1)[-1] or w.path
+            facts = progress_contract.unknown_worktree(key, key, "unread")
+        rows.append(
+            dataclasses.replace(
+                facts,
+                worktree_key=sanitize(facts.worktree_key),
+                label=sanitize(facts.label),
+            )
+        )
+    return rows
+
+
+def _cut_package_lists(worktrees: list[dict], over_by: int) -> list[dict]:
+    """Step 2 of the size fit (section 4.6): from the last entry backwards, empty each
+    ``packages`` list and record its length as ``packages_omitted`` until ``over_by`` bytes are
+    saved. Session rows are not touched; with every list empty the rest stays over budget."""
+    cut = list(worktrees)
+    saved = 0
+    for i in range(len(cut) - 1, -1, -1):
+        if saved >= over_by:
+            break
+        entry = cut[i]
+        if not entry["packages"]:
+            continue
+        smaller = {**entry, "packages": [], "packages_omitted": len(entry["packages"])}
+        saved += _json_len(entry) - _json_len(smaller)
+        cut[i] = smaller
+    return cut
+
+
+def _with_progress(
+    scan: dict[str, object], result: SweepResult, ctx: SweepContext
+) -> dict[str, object]:
+    """``scan`` plus the ``progress`` key beside ``worktrees``, fitted to the file budget.
+
+    ``generatedAt`` is the scan's own clock (``ctx.now``, taken before collection starts) and
+    ``observedAt`` is the end of collection: ``to_json`` is pure, so no later publication
+    clock exists here.
+    """
+    facts = _progress_facts(result)
+    if facts is None:
+        return scan
+    document = progress_contract.build_document(
+        facts,
+        producer={"name": "superclaude-sweep", "version": __version__},
+        project_key=sanitize(ctx.root),
+        observed_at=_iso(result.collected_end) or "",
+        generated_at=_iso(ctx.now) or "",
+        discovered=len(result.worktrees),
+        unreadable=0,
+    )
+    rest = _json_len(scan) + _PROGRESS_KEY_BYTES
+    document, over_by = progress_contract.fit_budget(
+        document, rest, progress_contract.SWEEP_FILE_BUDGET_BYTES
+    )
+    if over_by > 0:
+        scan = {**scan, "worktrees": _cut_package_lists(scan["worktrees"], over_by)}  # type: ignore[arg-type]
+    published: dict[str, object] = {}
+    for name, value in scan.items():
+        published[name] = value
+        if name == "worktrees":
+            published["progress"] = document
+    return published
+
+
 def to_json(
     result: SweepResult, ctx: SweepContext, report_path: str
 ) -> dict[str, object]:
@@ -1067,7 +1161,7 @@ def to_json(
     summary = result.summary
     counts = summary["counts"]
     by_path = {_norm_path(w.path): w for w in result.worktrees}
-    return {
+    scan: dict[str, object] = {
         "schema_version": JSON_SCHEMA_VERSION,
         "observed_at": _iso(ctx.now),
         "collected": {
@@ -1206,3 +1300,4 @@ def to_json(
         },
         "report_path": report_path,  # the real path: json.dumps escapes it, and Read needs it as is
     }
+    return _with_progress(scan, result, ctx)
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index 9fdc5c0a8..f5236bb2c 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -1070,6 +1070,32 @@ GOLDEN_V1 = {
         "excluded_rows": [str],
         "unscanned_sources": [str],
     },
+    # Issue 1099, additive: the progress document built from each worktree's ledger (the
+    # schema version stays 1). Its rows are checked by the schema in tests/test_progress.py.
+    "progress": {
+        "schemaVersion": int,
+        "producer": {"name": str, "version": str},
+        "projectKey": str,
+        "revision": str,
+        "generatedAt": str,
+        "observedAt": str,
+        "coverage": str,
+        "project": {
+            "activeWorktrees": int,
+            "unknownWorktrees": int,
+            "omittedWorktrees": int,
+            "finishedOrIdleWorktrees": int,
+            "tasks": {
+                "total": int,
+                "complete": int,
+                "open": int,
+                "blocked": int,
+                "ruled": int,
+            },
+            "stageCounts": dict,
+        },
+        "worktrees": [dict],
+    },
     "summary": {
         "counts": {name: int for name in CLASSES},
         "bound_reached": int,
@@ -1107,7 +1133,7 @@ def _misfits(value: object, spec: object, path: str = "$") -> list[str]:
     return []
 
 
-def test_golden_v1_top_level_key_set_is_fifteen_keys_with_schema_version_1(env):
+def test_golden_v1_top_level_key_set_is_sixteen_keys_with_schema_version_1(env):
     _captured_world(env)
 
     payload = _payload(_run(env, "--run", CAPTURED_RUN))
@@ -1126,10 +1152,11 @@ def test_golden_v1_top_level_key_set_is_fifteen_keys_with_schema_version_1(env):
         "asks",  # issue 980: added after the first twelve; the schema version stays 1
         "safety_net",  # issue 980: the ask safety net's last scan
         "ask_coverage",  # issue 757: added after the first fourteen; the version stays 1
+        "progress",  # issue 1099: added after the first fifteen; the version stays 1
         "summary",
         "report_path",
     }
-    assert len(payload) == 15
+    assert len(payload) == 16
     assert payload["schema_version"] == 1
     assert type(payload["schema_version"]) is int
 
diff --git a/tests/sweep/test_quiet_publication.py b/tests/sweep/test_quiet_publication.py
index 3f6ca96ce..3b15c074e 100644
--- a/tests/sweep/test_quiet_publication.py
+++ b/tests/sweep/test_quiet_publication.py
@@ -421,3 +421,69 @@ def test_the_fingerprint_does_not_change_its_input():
 )
 def test_a_malformed_scan_is_fingerprinted_without_an_exception(data):
     assert len(contract.fingerprint(data)) == 64
+
+
+# --- The progress key on a quiet tick (issue 1099, Task 9) --------------------------------
+
+PROGRESS_PKG = "TASK-WF-quiet-20261223-000000"
+
+
+def _bound_package(world, patch_git, ledger_body: str) -> Path:  # noqa: F811
+    from .test_probes_allowlist import _package_in
+
+    folder = _package_in(world.root, PROGRESS_PKG, ledger_body=ledger_body)
+    patch_git.respond(
+        world.root,
+        f"## main\0?? .dev/tasks/to-do/{PROGRESS_PKG}/progress.md\0",
+    )
+    return folder
+
+
+def _complete_count(payload: dict) -> int:
+    return payload["progress"]["project"]["tasks"]["complete"]
+
+
+def test_a_changed_ledger_changes_progress_on_a_quiet_tick_and_writes_no_new_pair(
+    world,
+    session,
+    state_dir,
+    patch_git,  # noqa: F811
+):
+    from .test_probes_allowlist import _done, _start
+
+    folder = _bound_package(world, patch_git, _start("1"))
+    tick(world, state_dir, world.now)
+    before = latest(world)
+    assert _complete_count(before) == 0
+    with (folder / "progress.md").open("a", encoding="utf-8") as ledger:
+        ledger.write(_done("1"))
+
+    second = tick(world, state_dir, world.now + timedelta(seconds=61))
+
+    after = latest(world)
+    assert len(pairs(world)) == 2  # quiet: the first pair is still the only one
+    assert second.payload["report_path"] == before["report_path"]
+    assert _complete_count(after) == 1
+    assert after["progress"]["revision"] != before["progress"]["revision"]
+
+
+def test_two_ticks_over_unchanged_facts_stay_quiet_with_the_same_progress_revision(
+    world,
+    session,
+    state_dir,
+    patch_git,  # noqa: F811
+):
+    from .test_probes_allowlist import _start
+
+    _bound_package(world, patch_git, _start("1"))
+    tick(world, state_dir, world.now)
+    first = latest(world)
+
+    tick(world, state_dir, world.now + timedelta(seconds=61))
+    second = latest(world)
+
+    assert len(pairs(world)) == 2
+    assert second["progress"]["revision"] == first["progress"]["revision"]
+    # the clock moved (the scan's own ``observed_at`` is the progress ``generatedAt``)
+    assert second["progress"]["generatedAt"] == second["observed_at"]
+    assert second["progress"]["generatedAt"] != first["progress"]["generatedAt"]
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index f95270a6b..aba524ff7 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -16,6 +16,7 @@ are written out as literals taken from DESIGN, so a changed constant in ``report
 
 from __future__ import annotations
 
+import dataclasses
 import json
 import re
 import unicodedata
@@ -25,6 +26,7 @@ from pathlib import Path
 
 import pytest
 
+from superclaude.cli.observe import sweepfile
 from superclaude.cli.sweep import report
 from superclaude.cli.sweep.classify import (
     NOTE_INVALID_CONTRACT,
@@ -52,6 +54,7 @@ from superclaude.cli.sweep.models import (
     TranscriptTail,
     WorktreeState,
 )
+from superclaude.contracts import progress as progress_contract
 
 # --- Class names (models.CLASSES) and fixed strings, byte-exact from DESIGN 7.5 and 7.2 ----
 WAITING = "waiting on a person"
@@ -2375,3 +2378,258 @@ def test_the_kept_copy_labels_reach_the_text_report_and_the_json(ctx):
         in rows["orca:D2"]["notes"]
     )
     assert "conflict: kept copy disagrees with the Orca outcome" in text
+
+
+# --- The progress key (issue 1099, Task 9) ---------------------------------------------------
+
+BEFORE_1099_KEYS = [
+    "schema_version",
+    "observed_at",
+    "collected",
+    "scope",
+    "window",
+    "orca_available",
+    "sources",
+    "rows",
+    "worktrees",
+    "waiting",
+    "asks",
+    "ask_coverage",
+    "summary",
+    "safety_net",
+    "report_path",
+]
+
+
+def _task_facts(key: str, packages: int = 1) -> progress_contract.WorktreeFacts:
+    counts = progress_contract.TaskCounts(
+        total=4, complete=1, open=3, blocked=0, ruled=0, retrying=0, unstarted=2
+    )
+    package = progress_contract.PackageFacts(
+        package_key=f"TASK-WF-{key}-20261223-000000",
+        plan_revision="a" * 16,
+        source_revision="b" * 16,
+        input_revision="c" * 16,
+        stage_index=2,
+        phase="running",
+        state="ok",
+        reason=None,
+        tasks=counts,
+    )
+    return progress_contract.WorktreeFacts(
+        worktree_key=key,
+        label=key,
+        active=True,
+        stage_word="implement",
+        stage_index=2,
+        basis="ledger",
+        retries=0,
+        last_change_at=None,
+        steps=(),
+        packages=tuple(
+            dataclasses.replace(package, package_key=f"{package.package_key}-{n}")
+            for n in range(packages)
+        ),
+    )
+
+
+def _sweep_rows(count: int = 3, evidence: str = "evidence") -> list[ClassifiedRow]:
+    return [
+        crow(
+            f"orca:D{n}",
+            WORKING,
+            "working",
+            evidence=evidence,
+            orca=obs(f"D{n}"),
+            lifecycle="running",
+            health="ok",
+            result="unknown",
+        )
+        for n in range(1, count + 1)
+    ]
+
+
+def _listed(path: str, count: int) -> tuple[PackageRecord, ...]:
+    """``count`` package records of the real entry size (a 28 character id)."""
+    stem = path.rsplit("/", 1)[-1]
+    return tuple(
+        PackageRecord(
+            id=f"TASK-WF-{stem[-5:]}{n:05d}-20261223-000000"[:28],
+            location="to-do",
+            has_final_line=None,
+            archiving_marker=False,
+            active=None,
+            state="open",
+        )
+        for n in range(count)
+    )
+
+
+def _worktrees(count: int, listed: int, *, facts: bool, packages: int = 1):
+    return [
+        wtree(
+            f"/wt/w{n:03d}",
+            packages=_listed(f"/wt/w{n:03d}", listed),
+            progress=_task_facts(f"w{n:03d}", packages) if facts else None,
+        )
+        for n in range(count)
+    ]
+
+
+def _size(payload: dict) -> int:
+    return len(json.dumps(payload).encode("utf-8"))
+
+
+def test_the_old_output_is_unchanged_when_no_worktree_carries_progress_facts(ctx):
+    for worktrees in ([], _worktrees(3, 2, facts=False)):
+        result = result_of(ctx, _sweep_rows(), worktrees=worktrees)
+        payload = report.to_json(result, ctx, "/r.md")
+        assert "progress" not in payload
+        assert list(payload) == BEFORE_1099_KEYS
+
+
+def test_progress_is_one_added_key_beside_worktrees_and_nothing_else_moves(ctx):
+    rows = _sweep_rows()
+    with_facts = result_of(ctx, rows, worktrees=_worktrees(3, 2, facts=True))
+    without = result_of(ctx, rows, worktrees=_worktrees(3, 2, facts=False))
+
+    payload = report.to_json(with_facts, ctx, "/r.md")
+    before = report.to_json(without, ctx, "/r.md")
+
+    keys = list(payload)
+    assert keys[keys.index("worktrees") + 1] == "progress"
+    assert [k for k in keys if k != "progress"] == list(before)
+    assert {k: v for k, v in payload.items() if k != "progress"} == before
+    document = payload["progress"]
+    assert progress_contract.validate_document(document) == []
+    assert document["observedAt"] == report._iso(with_facts.collected_end)
+    assert document["generatedAt"] == report._iso(ctx.now)  # the scan's own clock
+    assert document["producer"]["name"] == "superclaude-sweep"
+    assert document["project"]["activeWorktrees"] == 3
+    assert document["project"]["omittedWorktrees"] == 0
+    assert all("packages_omitted" not in w for w in payload["worktrees"])
+
+
+def test_a_worktree_without_facts_among_others_is_an_unread_unknown_row(ctx):
+    worktrees = _worktrees(2, 1, facts=True) + [wtree("/wt/unread/")]
+    payload = report.to_json(
+        result_of(ctx, _sweep_rows(), worktrees=worktrees), ctx, "/r.md"
+    )
+
+    document = payload["progress"]
+    unread = [w for w in document["worktrees"] if w["worktreeKey"] == "unread"]
+    assert len(unread) == 1 and unread[0]["active"] is None
+    assert unread[0]["reason"] == "unread"
+    assert document["project"]["unknownWorktrees"] == 1
+    assert document["coverage"] == "partial"
+    assert progress_contract.validate_document(document) == []
+
+
+def _hundred_worktrees(ctx, rows=None):
+    """100 worktrees, each listing 235 packages: the sweep section alone is over budget."""
+    return result_of(
+        ctx, rows or _sweep_rows(), worktrees=_worktrees(100, 235, facts=True)
+    )
+
+
+def test_step_two_cuts_the_package_lists_from_the_last_worktree_backwards(ctx):
+    full = _hundred_worktrees(ctx)
+    plain = dataclasses.replace(
+        full,
+        worktrees=tuple(dataclasses.replace(w, progress=None) for w in full.worktrees),
+    )
+    uncut = report.to_json(plain, ctx, "/r.md")
+    assert (
+        _size(uncut) > progress_contract.SWEEP_FILE_BUDGET_BYTES
+    )  # without progress already
+
+    payload = report.to_json(full, ctx, "/r.md")
+
+    document = payload["progress"]
+    assert document["project"]["omittedWorktrees"] == 100
+    assert document["worktrees"] == []
+    assert document["coverage"] == "partial"
+    assert _size(payload) <= progress_contract.SWEEP_FILE_BUDGET_BYTES
+    assert _size(payload) <= sweepfile.SWEEP_FILE_MAX_BYTES
+    entries = payload["worktrees"]
+    cut = [i for i, w in enumerate(entries) if "packages_omitted" in w]
+    assert cut and cut == list(range(cut[0], 100))  # a suffix: the last ones
+    assert cut[0] > 0
+    for i in cut:
+        assert entries[i]["packages"] == [] and entries[i]["packages_omitted"] == 235
+    for i in range(cut[0]):
+        assert entries[i] == uncut["worktrees"][i]  # the earlier entries are untouched
+    # the cut stops as soon as the file fits: one more list restored would not fit
+    restored = {**payload, "worktrees": list(entries)}
+    restored["worktrees"][cut[-1]] = uncut["worktrees"][cut[-1]]
+    assert _size(restored) > progress_contract.SWEEP_FILE_BUDGET_BYTES
+    # only progress and the cut entries differ; session rows are byte-equal
+    assert json.dumps(payload["rows"]) == json.dumps(uncut["rows"])
+    assert {k: v for k, v in payload.items() if k not in ("progress", "worktrees")} == {
+        k: v for k, v in uncut.items() if k != "worktrees"
+    }
+    assert (
+        sweepfile.parse_sweep(json.dumps(payload).encode("utf-8")).state == sweepfile.OK
+    )
+
+
+def test_step_one_alone_fits_when_only_the_progress_rows_are_over(ctx):
+    rows = _sweep_rows()
+    facts = lambda listed: result_of(  # noqa: E731
+        ctx, rows, worktrees=_worktrees(100, listed, facts=True, packages=3)
+    )
+    plain = lambda listed: report.to_json(  # noqa: E731
+        result_of(ctx, rows, worktrees=_worktrees(100, listed, facts=False)),
+        ctx,
+        "/r.md",
+    )
+    # the bytes one listed package adds, and the progress document without any cut
+    unit = _size(plain(2)) - _size(plain(1))
+    document = progress_contract.build_document(
+        [w.progress for w in facts(1).worktrees],
+        producer={"name": "superclaude-sweep", "version": "0"},
+        project_key="/sweep-root",
+        observed_at="2026-11-08T12:00:00Z",
+        generated_at="2026-11-08T12:00:00Z",
+        discovered=100,
+        unreadable=0,
+    )
+    doc_len = len(json.dumps(document).encode("utf-8")) + len(', "progress": ')
+    listed = (
+        progress_contract.SWEEP_FILE_BUDGET_BYTES - doc_len // 2 - _size(plain(0))
+    ) // unit
+    assert _size(plain(listed)) < progress_contract.SWEEP_FILE_BUDGET_BYTES
+    assert _size(plain(listed)) + doc_len > progress_contract.SWEEP_FILE_BUDGET_BYTES
+
+    payload = report.to_json(facts(listed), ctx, "/r.md")
+
+    assert 0 < payload["progress"]["project"]["omittedWorktrees"] < 100
+    assert payload["progress"]["worktrees"]  # the first rows are kept
+    assert all("packages_omitted" not in w for w in payload["worktrees"])
+    assert _size(payload) <= progress_contract.SWEEP_FILE_BUDGET_BYTES
+
+
+def test_session_rows_alone_over_budget_empty_every_list_and_publish_over_budget(ctx):
+    rows = _sweep_rows(3, evidence="x" * 700_000)
+    result = result_of(ctx, rows, worktrees=_worktrees(5, 20, facts=True))
+    plain = dataclasses.replace(
+        result,
+        worktrees=tuple(
+            dataclasses.replace(w, progress=None) for w in result.worktrees
+        ),
+    )
+    uncut = report.to_json(plain, ctx, "/r.md")
+
+    payload = report.to_json(result, ctx, "/r.md")
+
+    assert len(json.dumps(uncut["rows"])) > progress_contract.SWEEP_FILE_BUDGET_BYTES
+    assert _size(payload) > progress_contract.SWEEP_FILE_BUDGET_BYTES  # published over
+    assert all(
+        w["packages"] == [] and w["packages_omitted"] == 20
+        for w in payload["worktrees"]
+    )
+    assert payload["progress"]["project"]["omittedWorktrees"] == 5
+    assert payload["progress"]["coverage"] == "partial"
+    assert json.dumps(payload["rows"]) == json.dumps(
+        uncut["rows"]
+    )  # never dropped or cut
diff --git a/tests/sweep/test_watch_contract.py b/tests/sweep/test_watch_contract.py
index 54c81b5a2..c4a01160f 100644
--- a/tests/sweep/test_watch_contract.py
+++ b/tests/sweep/test_watch_contract.py
@@ -220,3 +220,14 @@ def test_a_key_renamed_in_to_json_fails_the_presence_check(
     out = run_module(world)
 
     assert missing_fields(out.payload["sweep"]) == ["window"]
+
+
+def test_no_progress_path_is_watched_or_part_of_the_quiet_fingerprint():
+    """Issue 1099: ``progress`` rides in every published scan but is read only by the observer,
+    so the watcher neither consumes it nor lets a ledger change end a quiet tick."""
+    for paths in (
+        contract.WATCH_CONSUMED_FIELDS,
+        contract.QUIET_FINGERPRINT_FIELDS,
+        contract.CONSUMED_FIELDS,
+    ):
+        assert not [p for p in paths if p == "progress" or p.startswith("progress.")]


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Task 9 edits src/superclaude/cli/sweep/report.py (to_json now ends in `return _with_progress(scan, result, ctx)`; new helpers _json_len, _progress_facts, _cut_package_lists, _with_progress) and four test files. module.py, contract.py, commands.py are not edited (git diff of them is empty). Dependents of to_json (read with codegraph and Grep): commands.py (the `to_json` call that writes the report pair and latest.json), module.py output_step line 120 and quiet_step line 228 (`json.dumps` of the scan), tests/sweep/test_report.py, test_terminal_ask.py, test_classify.py, test_cli_contract.py, test_watch_contract.py, test_quiet_publication.py, tests/asks. The full run of `tests/sweep tests/asks` passed: 2621 passed (PKG/artifacts/t9-sweep-tests.log line 84, PKG = .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711). make lint-architecture passed (PKG/artifacts/t9-lint-architecture.log), ruff check and ruff format clean.
Where each AC clause is shown (new tests in tests/sweep/test_report.py unless named):
- AC1 no facts means no key and the old key order: test_the_old_output_is_unchanged_when_no_worktree_carries_progress_facts. Facts and no cut means one added key beside worktrees and every other value equal: test_progress_is_one_added_key_beside_worktrees_and_nothing_else_moves. After a cut only progress, the emptied lists and packages_omitted differ: test_step_two_cuts_the_package_lists_from_the_last_worktree_backwards. The one edit of tests/sweep/test_cli_contract.py is the progress entry of GOLDEN_V1, the rename to sixteen keys, the key in the set and len 16; nothing else in that file changed (git diff).
- AC2 the 100-worktree fixture: test_step_two_cuts_the_package_lists_from_the_last_worktree_backwards (asserts the uncut scan is over SWEEP_FILE_BUDGET_BYTES first, omittedWorktrees 100, coverage partial, a suffix of entries cut with packages_omitted 235, file at or under the budget and under SWEEP_FILE_MAX_BYTES, rows byte-equal, parse_sweep state ok, and that restoring the last cut list would not fit).
- AC3 second fixture: test_step_one_alone_fits_when_only_the_progress_rows_are_over.
- AC4 stop rule: test_session_rows_alone_over_budget_empty_every_list_and_publish_over_budget.
- AC5 quiet tick: tests/sweep/test_quiet_publication.py test_a_changed_ledger_changes_progress_on_a_quiet_tick_and_writes_no_new_pair and test_two_ticks_over_unchanged_facts_stay_quiet_with_the_same_progress_revision. The pin that no progress path is watched: tests/sweep/test_watch_contract.py test_no_progress_path_is_watched_or_part_of_the_quiet_fingerprint.
- AC6 PKG/artifacts/t9-timing.md (synthetic 29 x 105 read 0.740 s; real `uv run superclaude sweep run` 33.4 s, 25 worktrees, no source unscanned, no cut).
- AC7 start state: src/superclaude/cli/sweep/module.py is not edited.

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
