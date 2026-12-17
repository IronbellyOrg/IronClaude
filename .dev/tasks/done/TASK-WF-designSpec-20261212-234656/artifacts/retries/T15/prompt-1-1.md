42ac6fc5cc5bdcba2730a028bdcbfec7d218b411
Review one task for spec compliance.

Task brief: ## Task 15: Reword the test comments that call the checkout the worker's folder

Depends on: Task 4

Edit comments only in `tests/engine/test_worker.py`, at the lines found by searching the file for `cwd`: line 371 ("The worker runs with cwd = the scanned checkout"), line 381, lines 422-423 ("the child's cwd (the checkout)"), line 493 ("with the checkout as cwd"), line 577 ("the worker's cwd") and line 707 ("an empty PATH would mean the cwd"). Each becomes a statement of what would happen if the worker's folder were the checkout ("would resolve inside the checkout if the worker's folder were there"), so the test keeps its meaning as a guard. No assertion changes.

Acceptance criteria:
- No comment in `tests/engine/test_worker.py` says the worker's cwd is the checkout.
- `git diff` of this task shows comment lines only.
- `uv run pytest tests/engine/test_worker.py -q` passes.

AC ids (Ti.ACk):
T15.AC1: No comment in `tests/engine/test_worker.py` says the worker's cwd is the checkout.
T15.AC2: `git diff` of this task shows comment lines only.
T15.AC3: `uv run pytest tests/engine/test_worker.py -q` passes.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: 42ac6fc5cc5bdcba2730a028bdcbfec7d218b411
Diff against the start snapshot: 
--- file tests/engine/test_worker.py ---
--- a/tests/engine/test_worker.py
+++ b/tests/engine/test_worker.py
@@ -369,7 +369,8 @@
 
 
 def test_a_checkout_cannot_shadow_the_workers_own_imports(where, tmp_path):
-    # The worker runs with cwd = the scanned checkout; nothing in it may load before the engine's own code.
+    # Would resolve inside the checkout if the worker's folder were there: nothing in it may load before the
+    # engine's own code.
     ran = tmp_path / "shadow-ran"
     code = f"open({str(ran)!r}, 'a').write('x')\n"
     (where.root / "superclaude").mkdir()
@@ -379,7 +380,8 @@
         code
     )  # runs during start-up, before any boot code
 
-    # a trailing separator is an empty element, which CPython resolves to the cwd
+    # a trailing separator is an empty element, which CPython resolves to the process's folder (it would
+    # be the checkout if the worker's folder were there)
     result = tick_with(where, f"{HERE}{os.pathsep}")
 
     assert not ran.exists()
@@ -420,8 +422,9 @@
 
 
 def test_a_relative_pythonhome_cannot_reach_into_the_checkout(where, tmp_path):
-    # CPython resolves a relative PYTHONHOME against the child's cwd (the checkout) before any boot code
-    # runs; the worker ignores it (python -I), so it still starts and nothing from the checkout loads.
+    # CPython resolves a relative PYTHONHOME against the child's folder before any boot code runs (inside
+    # the checkout, if the worker's folder were there); the worker ignores it (python -I), so it still
+    # starts and nothing from the checkout loads.
     ran = tmp_path / "shadow-ran"
     ver = f"python{sys.version_info.major}.{sys.version_info.minor}"
     for layout in (("h", "lib"), ("hlib",)):
@@ -628,7 +631,8 @@
 def test_a_relative_loader_variable_cannot_reach_into_the_checkout(
     where, tmp_path, monkeypatch
 ):
-    # the dynamic loader reads these before any Python code runs, with the checkout as cwd
+    # the dynamic loader reads these before any Python code runs; a relative entry would resolve inside the
+    # checkout if the worker's folder were there
     seen = tools_seen(
         where,
         tmp_path,
@@ -712,7 +716,8 @@
 
 
 def test_worker_env_drops_node_options(tmp_path):
-    # Node loads --require=./x.js from the checkout (the worker's cwd) before it reads its argv
+    # Node loads --require=./x.js from its own folder before it reads its argv (the checkout, if the
+    # worker's folder were there)
     given = {"NODE_OPTIONS": "--require=./pwn.js", "X": "1"}
 
     out = worker._worker_env(given, tmp_path)
@@ -842,7 +847,8 @@
 
 
 def test_worker_env_filters_the_default_path_too_and_never_leaves_it_empty():
-    # a root of "/" holds /bin and /usr/bin: nothing may be left, and an empty PATH would mean the cwd
+    # a root of "/" holds /bin and /usr/bin: nothing may be left, and an empty PATH would mean the process's
+    # own folder
     out = worker._worker_env({"PATH": "/usr/local/bin"}, "/")
 
     assert out["PATH"] == os.devnull

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b: comments only; no symbol changed. The orchestrator checked that no non-comment line is in the diff and that the phrase search finds nothing; both and the tests/engine/test_worker.py run are in ./artifacts/t15-run.log (package evidence folder /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/; you may read it, cite it as ./artifacts/t15-run.log:<line>). The line numbers named in the task text (371, 381, 422-423, 493, 577, 707) are the numbers before earlier tasks added lines; the plan tells the editor to find the lines by searching for `cwd`.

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
