d5f73f37f5c71baa5474630efcac74a7c7c97aa5
Review one task for spec compliance.

Task brief: ## Task 11: Add the identity guard tests and the ledger pinning test

Depends on: Task 10

Covers: REQ-1330001

Add tests to part 2 of `tests/sweep/test_module_stages.py` (lines 164 onward), reusing `world` (line 27), `RUN` (line 23), `module_context` and `run_module` (lines 167-181) and the `patch_orca` fixture of `tests/sweep/conftest.py` (line 160). The existing `module_context` hard-codes `params={"runs": (RUN,)}`, so the guard tests build their own context with `params={}` (a variant of `module_context`, so that no run list is given) and call the module's stages as `run_module` does. Every test pins both identity variables with `monkeypatch.setenv` or `monkeypatch.delenv`, because a developer's Orca terminal sets `ORCA_TERMINAL_HANDLE` and CI does not. Write the Run ledger with a small local helper that follows `put_ledger` in `tests/sweep/test_ledger_input.py` (lines 83-103: version 1, `generated_at`, the `orca` and `counts` blocks and `runs` entries with `id`, `source` and `reasons`) and sets `SUPERCLAUDE_RUN_LEDGER`. The helper takes an optional `live_worktree_ids` per entry, because a Run is out of scope only when it names a worktree outside the project: `ledger_entry_in_scope` (`src/superclaude/cli/sweep/scope.py:123-134`) keeps an entry that has no usable `live_worktree_ids`. Each id has the shape `<id>::<absolute path>` (`scope.py:113-120`); an out-of-scope fixture Run names a path outside every folder of the project scope of `world.root`, and an in-scope Run names a path inside it. Source: design spec section 8.3 and F7, F8.
- No identity: zero `run-current` calls reach `patch_orca` and the in-scope ledger Runs are used.
- No identity and no ledger: `probes.BindingError` is raised, so the failure shows and is never an empty success.
- `ORCA_TERMINAL_HANDLE` set: exactly one `run-current` call (`("orchestration", "run-current")`).
- A whitespace-only `ORCA_AGENT_SESSION_ID` counts as absent.
- A canned answer for `run-current` that names a foreign Run, with no identity: zero binding calls, so that Run is never used.
- Pinning test: no identity and a ledger whose Runs all carry `live_worktree_ids` outside the project: the module returns `success` with the ledger source line, as `--run` does today, so a later change to that behavior is deliberate.

Acceptance criteria:
- The tests fail if `SweepModule.gather` passes `guess_terminal=True` again.
- The pinning test's ledger holds at least one Run that `ledger_entry_in_scope` rejects (asserted in the test), so the all-out-of-scope case is really exercised.
- `uv run pytest tests/sweep/test_module_stages.py -q` passes, and so does `uv run pytest tests/sweep tests/asks -q`.
- No test depends on the identity variables of the machine that runs it.

AC ids (Ti.ACk):
T11.AC1: The tests fail if `SweepModule.gather` passes `guess_terminal=True` again.
T11.AC2: The pinning test's ledger holds at least one Run that `ledger_entry_in_scope` rejects (asserted in the test), so the all-out-of-scope case is really exercised.
T11.AC3: `uv run pytest tests/sweep/test_module_stages.py -q` passes, and so does `uv run pytest tests/sweep tests/asks -q`.
T11.AC4: No test depends on the identity variables of the machine that runs it.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: d5f73f37f5c71baa5474630efcac74a7c7c97aa5
Diff against the start snapshot: 
--- file tests/sweep/test_module_stages.py ---
--- a/tests/sweep/test_module_stages.py
+++ b/tests/sweep/test_module_stages.py
@@ -8,6 +8,7 @@
 
 from __future__ import annotations
 
+import json
 from datetime import datetime
 from pathlib import Path
 from types import SimpleNamespace
@@ -18,6 +19,7 @@
 from superclaude.cli.engine.contract import ModuleContext
 from superclaude.cli.sweep import commands, probes, sweep_group
 from superclaude.cli.sweep import module as sweep_module
+from superclaude.cli.sweep.ledger import compute_counts
 from superclaude.cli.sweep.models import SourceCoverage, SweepInput
 
 RUN = "run_aaaaaaaaaaaa"
@@ -319,6 +321,169 @@
     assert (captured.out, captured.err) == ("", "")
 
 
+# --- no Orca identity: the module takes the Run ledger and never asks Orca (issue 1330) ----------
+
+RUN_CURRENT = ("orchestration", "run-current")
+OTHER_RUN = "run_bbbbbbbbbbbb"
+FOREIGN_RUN = "run_cccccccccccc"
+
+
+def module_context_without_runs(world) -> ModuleContext:
+    return ModuleContext(
+        now=world.now,
+        deadline=0.0,
+        root=world.root,
+        state_dir=world.root / ".dev" / "state-unused",
+        params={},
+    )
+
+
+def set_identity(monkeypatch, session=None, handle=None):
+    """Pin both identity variables: a developer's Orca terminal sets them and CI does not."""
+    for name, value in (
+        ("ORCA_AGENT_SESSION_ID", session),
+        ("ORCA_TERMINAL_HANDLE", handle),
+    ):
+        if value is None:
+            monkeypatch.delenv(name, raising=False)
+        else:
+            monkeypatch.setenv(name, value)
+
+
+def put_run_ledger(monkeypatch, tmp_path, entries):
+    """Write a Run ledger of ``(id, live_worktree_ids or None)`` entries and point the env at it."""
+    runs = []
+    for run_id, worktree_ids in entries:
+        entry = {"id": run_id, "source": "build", "reasons": ["new"]}
+        if worktree_ids is not None:
+            entry["live_worktree_ids"] = worktree_ids
+        runs.append(entry)
+    path = tmp_path / "run-ledger.json"
+    path.write_text(
+        json.dumps(
+            {
+                "version": 1,
+                "generated_at": "2026-11-08T11:30:00Z",
+                "orca": {"runs_listed": 0, "worktrees_listed": 0},
+                "counts": compute_counts(runs),
+                "runs": runs,
+            }
+        ),
+        encoding="utf-8",
+    )
+    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(path))
+    return runs
+
+
+def run_current_calls(patch_orca):
+    return [c for c in patch_orca.calls if c["args"] == RUN_CURRENT]
+
+
+def gather_runs(world, monkeypatch):
+    """Run ``gather`` with ``collect`` recording the Run ids the module scans; return the ``SweepContext``."""
+    seen = []
+
+    def collect(ctx, runs, root, budget):
+        seen.append(runs)
+        return collected_input(ctx.now)
+
+    monkeypatch.setattr(probes, "collect", collect)
+    gathered = sweep_module.SweepModule().gather(module_context_without_runs(world))
+    assert len(seen) == 1
+    return seen[0], gathered.ctx
+
+
+def test_with_no_identity_the_module_takes_the_in_scope_ledger_runs(
+    world, patch_orca, monkeypatch, tmp_path
+):
+    set_identity(monkeypatch)
+    put_run_ledger(
+        monkeypatch,
+        tmp_path,
+        [
+            (RUN, [f"wt::{world.root}/inside"]),  # a worktree of this project
+            (OTHER_RUN, ["wt::/elsewhere/not/this/project"]),  # another project's
+        ],
+    )
+
+    scanned, ctx = gather_runs(world, monkeypatch)
+
+    assert run_current_calls(patch_orca) == []
+    assert scanned == (RUN,)
+    assert ctx.bound_runs == ()
+    assert "Run ledger" in ctx.run_source
+
+
+def test_with_no_identity_and_no_ledger_the_failure_shows(
+    world, patch_orca, monkeypatch, tmp_path
+):
+    set_identity(monkeypatch)
+    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(tmp_path / "none.json"))
+
+    with pytest.raises(probes.BindingError, match="no Orca identity"):
+        sweep_module.SweepModule().gather(module_context_without_runs(world))
+
+    assert run_current_calls(patch_orca) == []
+
+
+def test_a_terminal_handle_lets_the_module_ask_orca_once(
+    world, patch_orca, monkeypatch, tmp_path
+):
+    set_identity(monkeypatch, handle="term_handle_1")
+    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(tmp_path / "none.json"))
+    patch_orca.respond(RUN_CURRENT, RUN)
+
+    scanned, ctx = gather_runs(world, monkeypatch)
+
+    assert len(run_current_calls(patch_orca)) == 1
+    assert (scanned, ctx.bound_runs) == ((RUN,), (RUN,))
+
+
+def test_a_blank_session_id_counts_as_no_identity(
+    world, patch_orca, monkeypatch, tmp_path
+):
+    set_identity(monkeypatch, session="   ")
+    put_run_ledger(monkeypatch, tmp_path, [(RUN, None)])
+
+    scanned, _ = gather_runs(world, monkeypatch)
+
+    assert run_current_calls(patch_orca) == []
+    assert scanned == (RUN,)
+
+
+def test_a_foreign_run_answer_is_never_asked_for_without_identity(
+    world, patch_orca, monkeypatch, tmp_path
+):
+    set_identity(monkeypatch)
+    put_run_ledger(monkeypatch, tmp_path, [(RUN, None)])
+    patch_orca.respond(RUN_CURRENT, FOREIGN_RUN)  # the lone terminal Orca would guess
+
+    scanned, _ = gather_runs(world, monkeypatch)
+
+    assert run_current_calls(patch_orca) == []
+    assert scanned == (RUN,)  # the ledger Run, never the foreign one
+
+
+def test_a_ledger_of_only_out_of_scope_runs_still_gives_a_success(
+    world, patch_orca, monkeypatch, tmp_path
+):
+    # Pinning test: this is what --run does today; a later change must be deliberate.
+    set_identity(monkeypatch)
+    runs = put_run_ledger(
+        monkeypatch, tmp_path, [(RUN, ["wt::/elsewhere/a"]), (OTHER_RUN, ["wt::/b"])]
+    )
+    scope = commands.project_scope(world.root)
+    assert not any(commands.ledger_entry_in_scope(entry, scope) for entry in runs)
+    mod = sweep_module.SweepModule()
+    ctx = module_context_without_runs(world)
+
+    out = mod.output(mod.process(mod.ingest(mod.gather(ctx), ctx), ctx), ctx)
+
+    assert (out.ok, out.exit_code) == (True, 0)
+    assert "Run ids from the Run ledger" in Path(out.payload["report_path"]).read_text()
+    assert run_current_calls(patch_orca) == []
+
+
 def test_the_module_never_reads_the_current_folder(world, monkeypatch, tmp_path):
     monkeypatch.setattr(
         probes, "collect", lambda ctx, runs, root, budget: collected_input(ctx.now)

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b: tests only; no production symbol changed. The code under test is _build_context and SweepModule.gather (Task 10, already reviewed). The saved runs are in ./artifacts/t11-run.log under /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/ (you may read it; cite it as ./artifacts/t11-run.log:<line>): the module file alone, then tests/sweep and tests/asks together, and the result of a mutation check the orchestrator did by hand (module.py temporarily passing guess_terminal=True made 5 tests fail; restored afterwards).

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
