fb1948cff42ec93213cacdfad2645513aaa777a1
Review one task for spec compliance.

Task brief: ## Task 1: Write `last_active_at` on every built ledger entry

Edit `decide()` in `src/superclaude/cli/sweep/ledger.py`. It already holds each Run row (`run-list`: `created_at`, `updated_at`) and that Run's Tasks (`task-list`: `created_at`, `completed_at`), and it already has the parser `_as_dt` and `iso_utc`. Add a small helper that returns the latest parsed time among the Run's `updated_at`, the Run's `created_at` (only when `updated_at` is missing or unparseable), and every Task's `created_at` and `completed_at`; a value that does not parse is ignored. `decide()` writes the result into each entry as `last_active_at` (an ISO UTC string through `iso_utc`), or leaves the key out when nothing parses. Make no new Orca call: `build_ledger` already passes the Runs and Tasks. Entries from `merge_hook_entries` and `add_run` are not changed.

Acceptance criteria:
- Every entry that `decide()` returns carries `last_active_at` equal to the latest of the Run's `updated_at` and its Tasks' `created_at` and `completed_at`; with no `updated_at` it uses `created_at`; with nothing parseable the key is absent and no exception is raised.
- Tests in `tests/run_ledger/test_rules.py` (it already builds entries through `decide_one`): the latest time wins when a Task completed after the Run's `updated_at`; an unparseable Task time is ignored; a Run with a live worktree and no Tasks still gets a value; the existing tests in that file stay green.
- `merge_hook_entries` and `add_run` keep working on an entry that has `last_active_at` (a rebuilt row keeps it and gains `hook_added`); a test in `tests/run_ledger/` shows the field survives that merge.
- `uv run pytest tests/run_ledger tests/sweep -q` passes. Mutation check: make `decide()` stop writing the field and the first new test fails.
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
Start sha: fb1948cff42ec93213cacdfad2645513aaa777a1
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/ledger.py b/src/superclaude/cli/sweep/ledger.py
index f378248be..e751fbc6e 100644
--- a/src/superclaude/cli/sweep/ledger.py
+++ b/src/superclaude/cli/sweep/ledger.py
@@ -97,6 +97,19 @@ def _stale_flag(
     return all(stamp < cutoff for stamp in stamps)  # type: ignore[operator]
 
 
+def _last_active(run: dict, tasks: list[dict]) -> datetime | None:
+    """Latest of the Run's ``updated_at`` (``created_at`` when that is missing or unparseable) and
+    every Task's ``created_at`` and ``completed_at``; times that do not parse are ignored."""
+    stamps = [_as_dt(run.get("updated_at"))]
+    if stamps[0] is None:
+        stamps = [_as_dt(run.get("created_at"))]
+    for task in tasks:
+        if isinstance(task, dict):
+            stamps += [_as_dt(task.get("created_at")), _as_dt(task.get("completed_at"))]
+    usable = [stamp for stamp in stamps if stamp is not None]
+    return max(usable) if usable else None
+
+
 def decide(
     runs: list,
     workers_by_run: dict,
@@ -138,6 +151,7 @@ def decide(
             reasons.append("new")
         if not reasons:
             continue
+        last_active = _last_active(run, tasks)
         entries.append(
             {
                 "id": run_id,
@@ -146,6 +160,8 @@ def decide(
                 "reasons": reasons,
                 "source": "build",
                 "added_at": iso_utc(generated),
+                # absent when no time parses: `entry_recent` then follows `stale_open_tasks_only`
+                **({"last_active_at": iso_utc(last_active)} if last_active else {}),
                 "live_worktree_ids": matched,
                 "unfinished_task_count": len(unfinished),
                 "main_checkout_only": reasons == ["live_worktree"]
diff --git a/tests/run_ledger/test_rules.py b/tests/run_ledger/test_rules.py
index 2ef0c7d26..9559a304c 100644
--- a/tests/run_ledger/test_rules.py
+++ b/tests/run_ledger/test_rules.py
@@ -165,3 +165,46 @@ def test_stale_flag_true_for_old_ready_or_blocked_and_blocked_only_counted():
     assert fresh["stale_open_tasks_only"] is False
     busy, _ = decide_one(run(), tasks=[task("in_progress")])
     assert busy["stale_open_tasks_only"] is False
+
+
+# --- last_active_at (issue 1347): the latest Run or Task time, for the 7-day cutoff -----
+
+
+def test_last_active_is_the_latest_task_time_when_it_is_after_the_run_update():
+    entry, _ = decide_one(
+        run(updated_at="2026-11-10 08:00:00"),
+        tasks=[
+            {
+                "status": "ready",
+                "created_at": "2026-11-12 09:00:00",
+                "completed_at": "2026-11-20T10:30:00Z",
+            }
+        ],
+    )
+    assert entry["last_active_at"] == "2026-11-20T10:30:00Z"
+
+
+def test_last_active_ignores_a_time_that_does_not_parse():
+    entry, _ = decide_one(
+        run(updated_at="2026-11-10 08:00:00"),
+        tasks=[{"status": "ready", "created_at": "not a time", "completed_at": None}],
+    )
+    assert entry["last_active_at"] == "2026-11-10T08:00:00Z"
+
+
+def test_last_active_of_a_live_worktree_run_without_tasks_is_the_run_update():
+    entry, _ = decide_one(
+        run(updated_at="2026-11-25 07:00:00"), workers=[worker(WT_FEATURE["id"])]
+    )
+    assert entry["reasons"] == ["live_worktree"]
+    assert entry["last_active_at"] == "2026-11-25T07:00:00Z"
+
+
+def test_last_active_falls_back_to_the_run_creation_without_an_update_time():
+    entry, _ = decide_one(run(), tasks=[task("ready")])
+    assert entry["last_active_at"] == "2026-11-01T10:00:00Z"
+
+
+def test_last_active_is_left_out_when_nothing_parses():
+    entry, _ = decide_one(run(created="x"), tasks=[{"status": "ready"}])
+    assert "last_active_at" not in entry
diff --git a/tests/run_ledger/test_store.py b/tests/run_ledger/test_store.py
index 6692a98bc..1172dee19 100644
--- a/tests/run_ledger/test_store.py
+++ b/tests/run_ledger/test_store.py
@@ -252,3 +252,22 @@ def test_restart_during_a_rebuild_is_kept_by_the_merge(tmp_path):
     assert {r["id"] for r in merge_hook_entries(rebuild_new, stale, GEN)["runs"]} == {
         rid(2)
     }
+
+
+def test_a_rebuilt_row_keeps_last_active_at_and_gains_hook_added_through_a_merge_and_add_run(
+    tmp_path,
+):
+    stamped = dict(
+        entry(1, reasons=["unfinished_task"]), last_active_at="2026-11-20T10:30:00Z"
+    )
+    current = make_ledger(
+        [entry(1, source="hook", reasons=["hook_added"], added="2026-11-26T18:05:00Z")]
+    )
+    merged = merge_hook_entries(make_ledger([stamped]), current, GEN)
+    row = merged["runs"][0]
+    assert row["last_active_at"] == "2026-11-20T10:30:00Z"
+    assert row["reasons"] == ["unfinished_task", "hook_added"]
+    path = tmp_path / "run-ledger.json"
+    write_atomic(path, make_ledger([stamped]))
+    add_run(path, rid(1), GEN)
+    assert read_ledger(path)["runs"][0]["last_active_at"] == "2026-11-20T10:30:00Z"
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
