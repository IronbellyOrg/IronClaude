9d90b6df97805510be1f279839db7253f1eaede7
Review one task for spec compliance.

Task brief: ## Task 1: Add the three fake module behaviors for the proof tests

Add the behaviors `runs`, `runs_control` and `orca_where` to `tests/engine/fake_modules.py`: append the three names to `BEHAVIORS` (lines 26-41) and add one branch each to `Fake.gather` (lines 49-94). The loop at lines 128-130 then exposes `M_runs`, `S_runs`, `M_runs_control`, `S_runs_control`, `M_orca_where` and `S_orca_where` with no further edit. Source: design spec sections 8.2 and 8.3.

Behavior `runs` attempts one case, chosen by the test-selected environment variable `SC1330_CASE` (any equivalent way to pass the case is fine), by `subprocess.run(..., check=False)` with `OSError` caught:
- `relative_executable` runs `["bin/sc1330probe"]`.
- `relative_path_entry` and `empty_path_element` run `["sc1330probe"]`; the test decides the worker's `PATH`.
- `relative_orca_command` calls `superclaude.cli.engine.orca.orca_runner(["x"])` (`src/superclaude/cli/engine/orca.py:30`) and catches `FileNotFoundError`.
- `module_built_path` runs `["sc1330probe"]` with `env={**os.environ, "PATH": "bin"}` built by the module itself, after the controller's cleaning has run.
- `bash_env` runs `["bash", "-c", ":"]` and `node_options` runs `["node", "-e", "0"]`; when the program is missing the attempt is recorded as not attempted with outcome `missing`.

After the attempt `runs` writes `<state_dir>/runs.json` holding the case name, whether it was attempted, the outcome (a return code or an exception class name), `os.getcwd()`, `str(ctx.root)` and the result of `orca_binary_path()` (`orca.py:15`). Behavior `runs_control` runs `["bin/sc1330probe"]` with `cwd=ctx.root` and writes the same record under the case name `control`. Behavior `orca_where` calls `orca_runner(["x"])` and writes `<state_dir>/orca_where.json` with the return code.

Acceptance criteria:
- `tests/engine/fake_modules.py` lists `runs`, `runs_control` and `orca_where` in `BEHAVIORS`, and `fake_modules.M_runs`, `fake_modules.S_runs_control` and `fake_modules.S_orca_where` resolve.
- `uv run pytest tests/engine -q` still passes, because no existing test uses the new behaviors.
- Every record the behaviors write holds the working folder of the process (`os.getcwd()`), so Task 2 and Task 7 can assert on it.

AC ids (Ti.ACk):
T1.AC1: `tests/engine/fake_modules.py` lists `runs`, `runs_control` and `orca_where` in `BEHAVIORS`, and `fake_modules.M_runs`, `fake_modules.S_runs_control` and `fake_modules.S_orca_where` resolve.
T1.AC2: `uv run pytest tests/engine -q` still passes, because no existing test uses the new behaviors.
T1.AC3: Every record the behaviors write holds the working folder of the process (`os.getcwd()`), so Task 2 and Task 7 can assert on it.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: 9d90b6df97805510be1f279839db7253f1eaede7
Diff against the start snapshot: 
--- file tests/engine/fake_modules.py ---
--- a/tests/engine/fake_modules.py
+++ b/tests/engine/fake_modules.py
@@ -38,8 +38,54 @@
     "where",
     "spawns",
     "tools",
+    "runs",
+    "runs_control",
+    "orca_where",
 )
 HANG_S = 600.0
+CASE_ENV = "SC1330_CASE"  # the test names the case of the `runs` behavior here
+
+
+def _attempt(ctx: ModuleContext, case: str) -> None:
+    """Try one way a relative name or startup file in the checkout could run (issue 1330).
+
+    Writes ``<state_dir>/runs.json``: the case, whether it was attempted, the outcome (a return
+    code or an exception class name), the working folder, the root and the resolved Orca path.
+    """
+    from superclaude.cli.engine.orca import orca_binary_path, orca_runner
+
+    argv = ["sc1330probe"]
+    kw: dict = {"stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
+    if case in ("relative_executable", "control"):
+        argv = ["bin/sc1330probe"]
+    if case == "control":
+        kw["cwd"] = ctx.root  # the module's own choice: the plant must be live
+    elif case == "module_built_path":
+        kw["env"] = {**os.environ, "PATH": "bin"}  # built after the controller cleaned
+    elif case == "bash_env":
+        argv = ["bash", "-c", ":"]
+    elif case == "node_options":
+        argv = ["node", "-e", "0"]
+    attempted, outcome = True, None
+    if argv[0] in ("bash", "node") and shutil.which(argv[0]) is None:
+        attempted, outcome = False, "missing"
+    else:
+        try:
+            if case == "relative_orca_command":
+                outcome = orca_runner(["x"])[0]
+            else:
+                outcome = subprocess.run(argv, check=False, **kw).returncode
+        except OSError as exc:
+            outcome = type(exc).__name__
+    record = {
+        "case": case,
+        "attempted": attempted,
+        "outcome": outcome,
+        "cwd": os.getcwd(),
+        "root": str(ctx.root),
+        "orca": orca_binary_path(),
+    }
+    (Path(ctx.state_dir) / "runs.json").write_text(json.dumps(record))
 
 
 class Fake:
@@ -84,6 +130,17 @@
         elif b == "where":
             seen = {"root": str(ctx.root), "cwd": os.getcwd()}
             (Path(ctx.state_dir) / "where.json").write_text(json.dumps(seen))
+        elif b == "runs":
+            _attempt(ctx, os.environ.get(CASE_ENV, ""))
+        elif b == "runs_control":
+            _attempt(ctx, "control")
+        elif b == "orca_where":
+            from superclaude.cli.engine.orca import orca_runner
+
+            code, _ = orca_runner(["x"])
+            (Path(ctx.state_dir) / "orca_where.json").write_text(
+                json.dumps({"returncode": code, "cwd": os.getcwd()})
+            )
         elif b == "caps":
             seen = {
                 "wanted": 100.0,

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
