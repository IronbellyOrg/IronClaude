454a5ef710036d7888ee28cb1561a5e388e8c78f
Review one task for spec compliance.

Task brief: ## Task 3: Make the asks module a Sweep Engine tick module

Depends on: Task 2

Files: `src/superclaude/cli/asks/module.py`; check (and edit only if a check fails) `src/superclaude/cli/engine/registry.py`.

`AsksRelayModule` (the object `MODULE`) runs the work of `asks relay --send` on the tick's own scan. `gather` returns `ctx.upstream["sweep"].payload["sweep"]` (None when absent); `ingest` keeps it only when it is a dict with an `asks` list; `process` returns None for no scan, else finds the coordinator Run with `coord_watch.target.find_coordinator_run(ctx)` (imported inside `process`, because `coord_watch.target` imports `asks.relay`) and returns `Prepared(payload, run_id or None)`; `output` calls `relay.send(ctx.now without microseconds, ledger_file, run_ledger_file, lambda: (payload, ""), run_id=..., ready=...)` where `ready` is true while `call_timeout(ctx, orca.ORCA_TIMEOUT_SECONDS)` is at least `orca.ORCA_TIMEOUT_SECONDS`, and the ledger files come from `ctx.params["ledger_file"]` and `ctx.params["run_ledger_file"]` when given, else `store.store_path(None)` and `run_ledger.ledger_path(None)`. Results: no scan gives `ok=False` with reason `scan_failed`; a `LockTimeout` gives `ok=False` with `lock_timeout`; otherwise `ok=True` with payload counts (`scan`, `relayed`, `failed`, `skipped`) and the reason `run_mismatch` when no Run was found and the scan has no single Run, else `send_failed` when a send failed, else `coverage_unknown` when the scan is not complete, else none. `AsksModule` and `run_check` stay for the manual `--check`. `SPEC` is `name="asks"`, `trigger="engine-tick"`, `cadence_s=300.0`, `timeout_s=45.0`, `needs=("sweep",)`, with `allowlist` built from `ASK_ORCA` (the read of `orchestration run-list --json` plus the send) and `ASK_GIT` (the `remote get-url origin` read plus `ASK_ROOT_GIT`). `engine/registry.py` keeps the order sweep, asks, coord_watch and its `validate` accepts it (`timeout_s < cadence_s`; 100 + 45 + 60 + 30 = 235 s of the 240 s tick budget; the need `sweep` is an earlier engine-tick module).

Acceptance criteria:
- A test calls `registry.validate(registry.modules())`, which raises nothing, and `registry.modules()` returns the names `sweep`, `asks`, `coord_watch` in that order.
- `superclaude engine status --json --root <checkout>` (run by a test through `CliRunner`) lists `asks` with trigger `engine-tick`, a `state` and a `health` entry like the other tick modules.
- A test runs `engine tick --module asks` through `CliRunner` with `worker.run_tick` stubbed (as `tests/engine/test_cli.py` does for its failure case, so no worker, sweep or Orca call starts), shows the command is no longer a usage error, and shows that the sweep also runs by asserting the need closure of the asks module (`_with_needs` in `engine/worker.py` returns `sweep` before `asks`) or the arguments the stub receives.
- The module imports no name outside the list `tests/engine/test_import_boundaries.py` allows once Task 7 adds `superclaude.cli.coord_watch.target` to it, and `superclaude.cli.asks` and `superclaude.cli.coord_watch` still import in either order (no import cycle).
- Dependents that must keep working: `asks/commands.py` imports `module` for `run_check`; `engine/worker.py` loads `MODULE` through `SPEC.module`; `coord_watch/module.py` is unchanged and still runs after `asks`.

AC ids (source order): T3.AC1, T3.AC2, T3.AC3, T3.AC4, T3.AC5
Global constraints: ## Constraints

- This is a delta plan on top of the finished package `TASK-WF-planSource-20261215-190732`: only the ask-net parts change. The `coordinator-standing` verb group, the `/sc:handoff` command and the restart and closure rules stay as they are. The `## Revision 2` section of `./source.md` lists the corrections that win over the earlier text of the source.
- A first draft of most source and test changes is already in the working tree (a direct edit made before the order to plan). Each task starts from the files it names, reads them in full, corrects them to its acceptance criteria and adds what is missing; no task throws the draft away wholesale. Because the draft is part of each task's start snapshot, a reviewer reads the named files in full, not only the increment.
- Edit `src/superclaude/`, `tests/` and the documents named in the tasks only. The `.claude/` copies come from `make sync-dev` and are never staged. Use `uv run` for every Python command. Nothing in this plan stages, commits or pushes.
- No task runs a live Orca call, and no task edits the Coder repository or its script `coordinator-ensure`. The removal command is tested with fakes only. No secret is printed or written.
- Text written into an installed primitive (`src/superclaude/core/WORKER-CONTRACT.md`, commands, skills) names installed paths only, never a `src/superclaude/...` path.
- The paid-run case C5 keeps its own copy of the old create argv (`LEGACY_NET_CREATE` in `tests/paid/harness.py`); a new paid case that drives a live engine tick needs a paid run and the owner's go, and is not built here.
- Two failures in `tests/cli/eval/test_claude_process_adapter.py` ("No module named ruff") fail without this branch and are not caused by it; every other failure is a defect.
- The net-status statement, written once and copied word for word by Task 8, Task 10, Task 11 and Task 12: `superclaude asks net-status` prints one JSON object with the keys `engine_module` ("asks"), `legacy_job` ("present", "absent", or null when the Orca list cannot be read), `enabled` (true when any listed job of the name is enabled, false when every listed job is disabled, null when none is listed or the state is unknown), `last_scan_at`, `lapsed`, and `problem` only when the Orca list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 600 seconds old or less. It exits 1 for an enabled or unknown-state old job, for a scan older than 10 minutes, for no scan recorded, and for an unreadable list.
- Order of removal, copied by Task 8 and Task 10: the old job is removed with `retire-net` only after the engine build that holds this branch is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay.
Start sha: 454a5ef710036d7888ee28cb1561a5e388e8c78f
Diff against the start snapshot: 

--- a/tests/engine/test_cli.py
+++ b/tests/engine/test_cli.py
@@ -174,6 +174,40 @@
     assert not (where.xdg / "superclaude" / "engine").exists()  # no folder, so no lock
 
 
+def test_the_real_module_set_passes_validate_and_keeps_its_order():
+    specs = registry.modules()
+
+    registry.validate(
+        specs
+    )  # raises nothing: 100 + 45 + 60 + 30 is within the tick budget
+    assert [s.name for s in specs] == ["sweep", "asks", "coord_watch"]
+
+
+def test_tick_module_asks_is_no_longer_a_usage_error_and_runs_the_sweep_it_needs(
+    where, monkeypatch
+):
+    """Issue 1399: ``asks`` is an engine-tick module. ``worker.run_tick`` is stubbed, so no worker,
+    sweep or Orca call starts; the need closure shows that the sweep runs before the relay."""
+    seen: dict = {}
+
+    def stub(root, *, specs, refs, only=None, **kw):
+        seen["only"] = only
+        seen["wanted"] = worker._with_needs(list(specs), only)
+        return worker.TickResult("nothing_due")
+
+    monkeypatch.setattr(worker, "run_tick", stub)
+
+    result = tick(where, "--module", "asks")
+
+    assert result.exit_code == 0, result.stderr
+    assert json.loads(result.stdout)["status"] == "nothing_due"
+    assert seen["only"] == "asks"
+    assert seen["wanted"] == {
+        "sweep",
+        "asks",
+    }  # the need runs with it; the watcher does not
+
+
 def test_module_restricts_a_tick_to_that_module(where, fake):
     result = tick(where, "--module", "fake")
 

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
