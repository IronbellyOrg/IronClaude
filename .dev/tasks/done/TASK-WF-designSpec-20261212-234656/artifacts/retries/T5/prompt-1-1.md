4487e9e5403a6e51371995b79876bd839eb7ba03
Review one task for spec compliance.

Task brief: ## Task 5: Print the refusal reason and test the exit code of a refused tick

Depends on: Task 4

Covers: REQ-1330001

Edit `src/superclaude/cli/engine/cli.py`: in `tick_command` (lines 45-59) import `UntrustedCwd` next to `run_tick` (line 48) and make the handler at lines 57-59 print `[engine tick] <class name>` as today and, for an `UntrustedCwd`, append `: <message>` (one of the three fixed tokens). The exit code stays 1 and nothing is printed on stdout. Source: design spec sections 4.3 and 5.2, F1.

Add `test_engine_tick_with_root_slash_exits_1` to `tests/engine/test_cli.py`, using the `run`/`tick` helpers (lines 61-66): `run("tick", "--root", "/")` exits 1, stdout is empty, stderr is `[engine tick] UntrustedCwd: root_holds_cwd`, and the engine state folder (`where.xdg`) holds no `superclaude` folder afterwards. Dependents: `status_command` (`cli.py:117`) is not touched.

Acceptance criteria:
- A tick whose root is `/` exits 1 with `[engine tick] UntrustedCwd: root_holds_cwd` on stderr and nothing on stdout.
- No engine folder and no lock file exist after the refused tick.
- A failure of any other kind still prints only its class name, as before (the existing test for the controller-failure case, if present, keeps its assertion).

AC ids (Ti.ACk):
T5.AC1: A tick whose root is `/` exits 1 with `[engine tick] UntrustedCwd: root_holds_cwd` on stderr and nothing on stdout.
T5.AC2: No engine folder and no lock file exist after the refused tick.
T5.AC3: A failure of any other kind still prints only its class name, as before (the existing test for the controller-failure case, if present, keeps its assertion).
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: 4487e9e5403a6e51371995b79876bd839eb7ba03
Diff against the start snapshot: 
--- file src/superclaude/cli/engine/cli.py ---
--- a/src/superclaude/cli/engine/cli.py
+++ b/src/superclaude/cli/engine/cli.py
@@ -45,7 +45,7 @@
 def tick_command(root: str, only: str | None) -> None:
     """Run every due module once (exit 0 also when a module's own attempt failed)."""
     from . import registry
-    from .worker import run_tick
+    from .worker import UntrustedCwd, run_tick
 
     specs = list(registry.modules())
     if only is not None and only not in {
@@ -55,7 +55,8 @@
     try:
         result = run_tick(root, specs=specs, refs=list(registry.MODULES), only=only)
     except Exception as exc:  # the controller itself failed: the one case of exit 1
-        click.echo(f"[engine tick] {type(exc).__name__}", err=True)
+        why = f": {exc}" if isinstance(exc, UntrustedCwd) else ""  # a fixed token
+        click.echo(f"[engine tick] {type(exc).__name__}{why}", err=True)
         sys.exit(1)
     _emit(
         {

--- file tests/engine/test_cli.py ---
--- a/tests/engine/test_cli.py
+++ b/tests/engine/test_cli.py
@@ -200,6 +200,15 @@
     assert result.stderr == "[engine tick] OSError\n"
 
 
+def test_engine_tick_with_root_slash_exits_1(where, fake):
+    result = run("tick", "--root", "/")
+
+    assert result.exit_code == 1
+    assert result.stdout == ""
+    assert result.stderr == "[engine tick] UntrustedCwd: root_holds_cwd\n"
+    assert not (where.xdg / "superclaude").exists()  # no engine folder, no lock file
+
+
 # --- status --------------------------------------------------------------------------------------
 
 

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed symbol is the handler tick_command (engine tick); its only dependents are the click group registration and the tests of tests/engine/test_cli.py, whose full run is in ./artifacts/t5-run.log (package evidence file under /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/; you may read it, cite it as ./artifacts/t5-run.log:<line>). The UntrustedCwd class and worker_cwd come from Task 4 (already reviewed) in src/superclaude/cli/engine/worker.py.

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
