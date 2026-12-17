92f0d96fc800e2dcd67f467016fa4c6fc1a2cfae
Review one task for spec compliance.

Task brief: ## Task 9: Add the test that controller and worker use one state folder

Depends on: Task 3, Task 8

Add `test_a_relative_state_home_names_one_folder_in_both_processes` to `tests/engine/test_worker.py` (design spec sections 5.4 and 8.3, F6), parametrized over four cases, each run with `monkeypatch.chdir(tmp_path)` and each calling `trusted_root_or_skip()` of Task 2 first: an explicit relative `state_home="rel"` passed to `worker.run_tick`; a relative controller `XDG_STATE_HOME="rel"` with `state_home=None`; the default home (`HOME` moved under `tmp_path`, `XDG_STATE_HOME` unset); and a caller `env` whose `XDG_STATE_HOME` conflicts with an explicit absolute `state_home`. Use the `where` fixture (line 49) and the `tick` helper (line 84) or `worker.run_tick` directly with `spec_for("ok")`.

Acceptance criteria:
- In every case there is exactly one lock tree under the expected absolute base (`tmp_path/"rel"` for the first two cases), `ran_ok(result)` holds, and the summary status read from the controller's result equals the record read from that same file.
- In the conflicting-env case the engine state is under the explicit `state_home`, not under the caller's `XDG_STATE_HOME`.
- `uv run pytest tests/engine/test_worker.py -k one_folder -q` passes.

AC ids (Ti.ACk):
T9.AC1: In every case there is exactly one lock tree under the expected absolute base (`tmp_path/"rel"` for the first two cases), `ran_ok(result)` holds, and the summary status read from the controller's result equals the record read from that same file.
T9.AC2: In the conflicting-env case the engine state is under the explicit `state_home`, not under the caller's `XDG_STATE_HOME`.
T9.AC3: `uv run pytest tests/engine/test_worker.py -k one_folder -q` passes.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: 92f0d96fc800e2dcd67f467016fa4c6fc1a2cfae
Diff against the start snapshot: 
--- file tests/engine/test_worker.py ---
--- a/tests/engine/test_worker.py
+++ b/tests/engine/test_worker.py
@@ -1342,3 +1342,43 @@
         ledger.LEDGER_ENV,
         store.LEDGER_ENV,
     )
+
+
+@pytest.mark.parametrize(
+    "case", ["explicit_relative", "relative_xdg", "default_home", "conflicting_env"]
+)
+def test_a_relative_state_home_names_one_folder_in_both_processes(
+    where, tmp_path, monkeypatch, case
+):
+    trusted_root_or_skip()
+    monkeypatch.chdir(tmp_path)
+    env = {k: v for k, v in ENV.items() if k != "XDG_STATE_HOME"}
+    state_home = None
+    if case == "explicit_relative":
+        state_home, base = "rel", tmp_path / "rel"
+    elif case == "relative_xdg":
+        monkeypatch.setenv("XDG_STATE_HOME", "rel")
+        env["XDG_STATE_HOME"], base = "rel", tmp_path / "rel"
+    elif case == "default_home":
+        monkeypatch.setenv("HOME", str(tmp_path / "h"))
+        monkeypatch.delenv("XDG_STATE_HOME", raising=False)
+        env["HOME"], base = str(tmp_path / "h"), tmp_path / "h" / ".local" / "state"
+    else:  # the caller's environment names another folder than the explicit state home
+        state_home, base = where.home, where.home
+        env["XDG_STATE_HOME"] = "conflict"
+
+    result = worker.run_tick(
+        where.root,
+        specs=[spec_for("ok")],
+        refs=["fake_modules:S_ok"],
+        state_home=state_home,
+        env=env,
+    )
+
+    folder = base / "superclaude" / "engine" / where.key
+    record = state.read_module_state(folder / "fake" / "state.json")[0]
+    assert ran_ok(result)
+    assert list(tmp_path.glob("**/superclaude/engine/*")) == [folder]  # one lock tree
+    assert record is not None
+    assert result.modules[0]["status"] == record.status == "success"
+    assert not (tmp_path / "conflict").exists()

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b: tests only; no production symbol changed. The code under test is run_tick, state_base (Tasks 3 and 4) and _worker_env (Task 8), all already reviewed. The saved run is ./artifacts/t9-run.log under /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/ (you may read it; cite it as ./artifacts/t9-run.log:<line>).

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
