0ce2d7d2ae75fcc4210740677f7fcd644294543c
Review one task for spec compliance.

Task brief: ## Task 3: Apply the cutoff in the sweep's Run selection and say how many Runs it left out

Depends on: Task 2

Edit `_build_context` in `src/superclaude/cli/sweep/commands.py` (the ledger fallback that builds `runs` from `data["runs"]`) so an entry is kept only when `ledger_entry_in_scope(entry, scope)` and `ledger.entry_recent(entry, now)` both hold, and count the entries that were in scope but not recent. Give `ledger.source_line(data, now)` in `src/superclaude/cli/sweep/ledger.py` a third argument, the number left out (default 0), and append " . N Runs idle over 7 days left out" only when N is above 0, so the cut is never silent and existing header text is unchanged when nothing is dropped. `source_line` has one caller, `_build_context`. Do not change `ledger_entry_in_scope` or `src/superclaude/cli/sweep/scope.py`.

Acceptance criteria:
- Tests in `tests/sweep/test_module_stages.py`, next to the existing pin that says what `--run` does today (its fallback test): with no Orca identity and a 16-entry ledger fixture shaped like the live one (2 entries with a live worktree and recent activity, 3 with no worktree id and recent Tasks, 11 idle for more than 7 days), `scope.runs` holds exactly the 5 recent Runs and the header line says "11 Runs idle over 7 days left out".
- The existing pins stay green unchanged: `tests/sweep/test_scope.py` (an entry with an empty `live_worktree_ids` list is still kept by `ledger_entry_in_scope`) and the ledger-fallback test in `tests/sweep/test_module_stages.py`; a ledger with entries that have no `last_active_at` behaves as before except for entries whose `stale_open_tasks_only` is True.
- A test in `tests/sweep/test_report.py` or `tests/run_ledger/` for `source_line`: unchanged text when the count is 0, the extra clause when it is above 0, no exception when `generated_at` does not parse.
- `uv run pytest tests/sweep tests/run_ledger -q` passes. Mutation check: remove the `entry_recent` call from `_build_context` and the 16-entry test fails.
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
Start sha: 0ce2d7d2ae75fcc4210740677f7fcd644294543c
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/commands.py b/src/superclaude/cli/sweep/commands.py
index a989f8e25..d3463c551 100644
--- a/src/superclaude/cli/sweep/commands.py
+++ b/src/superclaude/cli/sweep/commands.py
@@ -577,13 +577,12 @@ def _build_context(
                     raise probes.BindingError(
                         f'{exc} run "superclaude sweep ledger" first'
                     ) from None
-                # Keep a ledger Run unless every worktree id it names lies outside the project.
-                runs = tuple(
-                    entry["id"]
-                    for entry in data["runs"]
-                    if ledger_entry_in_scope(entry, scope)
-                )
-                run_source = ledger.source_line(data, now)
+                # Keep a ledger Run unless every worktree id it names lies outside the project, and
+                # leave out a Run idle for more than 7 days (`entry_recent`; the header counts them).
+                in_scope = [e for e in data["runs"] if ledger_entry_in_scope(e, scope)]
+                recent = [e for e in in_scope if ledger.entry_recent(e, now)]
+                runs = tuple(entry["id"] for entry in recent)
+                run_source = ledger.source_line(data, now, len(in_scope) - len(recent))
         last_scan = ledger.last_scan(
             ledger.ledger_path(None)
         )  # read only; None if unknown
diff --git a/src/superclaude/cli/sweep/ledger.py b/src/superclaude/cli/sweep/ledger.py
index 0dea1585b..55ec9382e 100644
--- a/src/superclaude/cli/sweep/ledger.py
+++ b/src/superclaude/cli/sweep/ledger.py
@@ -670,13 +670,17 @@ def ledger_command(ledger_opt, dry_run, as_json, accept_empty, add_id):
             click.echo("Runs: " + " ".join(r["id"] for r in merged["runs"]))
 
 
-def source_line(data: dict, now: datetime) -> str:
+def source_line(data: dict, now: datetime, idle_left_out: int = 0) -> str:
     """Sweep header line saying the Run ids came from the ledger, plus its age when it is stale.
 
     ``generated_at`` that does not parse (``parse_time`` gives None) adds no age and never raises.
+    ``idle_left_out`` is the number of in-scope Runs the 7-day cutoff left out; the clause is added
+    only when it is above 0, so the cut is never silent.
     """
     text = f"Run ids from the Run ledger built {data['generated_at']}"
     built = parse_time(data["generated_at"])
     if built is not None and now - built > timedelta(minutes=LEDGER_STALE_MINUTES):
         text += f" . ledger is {int((now - built).total_seconds() // 60)} min old"
+    if idle_left_out > 0:
+        text += f" . {idle_left_out} Runs idle over {STALE_TASK_DAYS} days left out"
     return text
diff --git a/tests/run_ledger/test_recent.py b/tests/run_ledger/test_recent.py
index 41239ffa5..e9473c7da 100644
--- a/tests/run_ledger/test_recent.py
+++ b/tests/run_ledger/test_recent.py
@@ -81,3 +81,23 @@ def test_an_entry_held_in_by_an_unfinished_task_has_no_live_worktree_reason_and_
     (finding F-17 of the plan review); the 7-day rule applies to it as to any other entry."""
     row = entry(ago(9), reasons=["unfinished_task"], live_worktree_ids=[])
     assert entry_recent(row, NOW) is False
+
+
+def test_source_line_is_unchanged_without_a_count_and_names_the_idle_runs_with_one():
+    from superclaude.cli.sweep.ledger import source_line
+
+    data = {"generated_at": "2026-12-14T11:50:00Z"}
+    base = "Run ids from the Run ledger built 2026-12-14T11:50:00Z"
+    assert source_line(data, NOW) == base
+    assert source_line(data, NOW, 0) == base
+    assert source_line(data, NOW, 11) == base + " . 11 Runs idle over 7 days left out"
+
+
+def test_source_line_does_not_raise_when_generated_at_does_not_parse():
+    from superclaude.cli.sweep.ledger import source_line
+
+    text = source_line({"generated_at": "garbage"}, NOW, 2)
+    assert (
+        text
+        == "Run ids from the Run ledger built garbage . 2 Runs idle over 7 days left out"
+    )
diff --git a/tests/sweep/test_module_stages.py b/tests/sweep/test_module_stages.py
index c1ed25258..1992f12ff 100644
--- a/tests/sweep/test_module_stages.py
+++ b/tests/sweep/test_module_stages.py
@@ -504,3 +504,71 @@ def test_the_module_stage_names_match_the_run_command(world, monkeypatch):
     with pytest.raises(commands.StageError) as caught:
         run_module(world)
     assert (caught.value.stage, str(caught.value.cause)) == ("classify", "boom")
+
+
+# --- the 7-day inactivity cutoff of the ledger fallback (issue 1347) ---------------------------
+
+
+def put_entries_ledger(monkeypatch, tmp_path, entries):
+    """Write a Run ledger of full entry dicts (the sweep clock of the ``world`` fixture is 2026-11-08 12:00Z)."""
+    path = tmp_path / "run-ledger.json"
+    path.write_text(
+        json.dumps(
+            {
+                "version": 1,
+                "generated_at": "2026-11-08T11:30:00Z",
+                "orca": {"runs_listed": 0, "worktrees_listed": 0},
+                "counts": compute_counts(entries),
+                "runs": entries,
+            }
+        ),
+        encoding="utf-8",
+    )
+    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(path))
+
+
+def test_with_no_identity_the_ledger_fallback_leaves_out_runs_idle_over_seven_days(
+    world, patch_orca, monkeypatch, tmp_path
+):
+    """A ledger shaped like the live one: 16 entries, 11 of them idle for more than 7 days."""
+    set_identity(monkeypatch)
+    inside = [f"wt::{world.root}/inside"]
+
+    def entry(n, reasons, last_active, worktree_ids):
+        return {
+            "id": f"run_{n:012x}",
+            "source": "build",
+            "reasons": reasons,
+            "last_active_at": last_active,
+            "live_worktree_ids": worktree_ids,
+        }
+
+    recent = [
+        entry(1, ["live_worktree"], "2026-11-08T09:00:00Z", inside),
+        entry(2, ["live_worktree"], "2026-11-07T09:00:00Z", inside),
+        *(entry(n, ["unfinished_task"], "2026-11-06T09:00:00Z", []) for n in (3, 4, 5)),
+    ]
+    idle = [
+        entry(n, ["unfinished_task"], f"2026-10-{10 + n:02d}T09:00:00Z", [])
+        for n in range(6, 17)
+    ]
+    put_entries_ledger(monkeypatch, tmp_path, [*idle[:5], *recent, *idle[5:]])
+
+    scanned, ctx = gather_runs(world, monkeypatch)
+
+    assert scanned == tuple(e["id"] for e in recent)
+    assert len(scanned) == 5
+    assert "11 Runs idle over 7 days left out" in ctx.run_source
+    assert run_current_calls(patch_orca) == []
+
+
+def test_the_ledger_fallback_header_is_unchanged_when_no_run_is_left_out(
+    world, patch_orca, monkeypatch, tmp_path
+):
+    set_identity(monkeypatch)
+    put_run_ledger(monkeypatch, tmp_path, [(RUN, None)])  # no last_active_at: as before
+
+    scanned, ctx = gather_runs(world, monkeypatch)
+
+    assert scanned == (RUN,)
+    assert "left out" not in ctx.run_source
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
