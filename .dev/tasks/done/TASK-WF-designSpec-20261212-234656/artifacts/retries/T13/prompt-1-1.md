b3bbaca63ca2ef6b45a403f9f348b98c5d2b1c7a
Review one task for spec compliance.

Task brief: ## Task 13: Add the one-row change detector

Depends on: Task 4

Add one test to `tests/engine/test_callsite_inventory.py` (design spec section 8.3 and DR-8) with its own direct `ast` walk over `src/superclaude/cli/engine/*.py`, `src/superclaude/cli/sweep/*.py` and `src/superclaude/cli/asks/*.py`. Do not reuse the module's `FILES` list (lines 43-44), which holds the `asks` files plus `sweep/ledger.py` and `engine/orca.py` and omits `engine/worker.py` and `sweep/probes.py`. The test fails on any `cwd=` keyword argument or any `os.chdir(...)` call except the one allowed site, the `Popen` call in `run_tick` of `engine/worker.py`; it asserts a floor on the number of files walked; and a second test, the rogue-site self-check, writes a temporary source file with a `cwd=` keyword and proves the walk reports it. It is a change detector; the real-worker tests remain the proof.

Acceptance criteria:
- The walk finds exactly one site today (the spawn in `run_tick`) and fails when a second `cwd=` keyword or an `os.chdir` call is added in any of the three folders.
- The rogue-site self-check passes only when the walk flags the planted site.
- `uv run pytest tests/engine/test_callsite_inventory.py -q` passes, with its existing tests unchanged.

AC ids (Ti.ACk):
T13.AC1: The walk finds exactly one site today (the spawn in `run_tick`) and fails when a second `cwd=` keyword or an `os.chdir` call is added in any of the three folders.
T13.AC2: The rogue-site self-check passes only when the walk flags the planted site.
T13.AC3: `uv run pytest tests/engine/test_callsite_inventory.py -q` passes, with its existing tests unchanged.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: b3bbaca63ca2ef6b45a403f9f348b98c5d2b1c7a
Diff against the start snapshot: 
--- file tests/engine/test_callsite_inventory.py ---
--- a/tests/engine/test_callsite_inventory.py
+++ b/tests/engine/test_callsite_inventory.py
@@ -12,6 +12,7 @@
 
 from __future__ import annotations
 
+import ast
 import json
 from collections import Counter
 from datetime import datetime, timezone
@@ -291,6 +292,71 @@
     assert bad_id.exit_code == 2
 
 
+# --- working-folder sites (issue 1330) ------------------------------------------------------------
+# A change detector, not the proof (the real-worker tests are): the one place that picks a working
+# folder for a child is the worker's ``Popen``; a module never passes ``cwd=root``.
+# shortcut: it sees a literal ``cwd=`` keyword and an ``os.chdir`` call only (not ``**kwargs``).
+
+CWD_SITE = [("engine/worker.py", "run_tick", "cwd=")]
+CWD_FLOOR = 20  # the three folders hold 28 modules; a drop below this means the walk lost its input
+
+
+class _CwdSites(ast.NodeVisitor):
+    def __init__(self, path: str) -> None:
+        self.path, self.stack, self.found = path, [], []
+
+    def _function(self, node) -> None:
+        self.stack.append(node.name)
+        self.generic_visit(node)
+        self.stack.pop()
+
+    visit_FunctionDef = visit_AsyncFunctionDef = _function  # noqa: N815
+
+    def visit_Call(self, node: ast.Call) -> None:
+        func = self.stack[-1] if self.stack else "<module>"
+        if ast.unparse(node.func) in ("os.chdir", "chdir"):
+            self.found.append((self.path, func, "os.chdir"))
+        self.found += [
+            (self.path, func, "cwd=") for k in node.keywords if k.arg == "cwd"
+        ]
+        self.generic_visit(node)
+
+
+def cwd_sites(files, base) -> list[tuple[str, str, str]]:
+    """``(path, function, what)`` of every ``cwd=`` keyword and ``os.chdir`` call in ``files``."""
+    found = []
+    for f in files:
+        walker = _CwdSites(str(f.relative_to(base)))
+        walker.visit(ast.parse(f.read_text(encoding="utf-8")))
+        found += walker.found
+    return found
+
+
+def test_only_the_workers_spawn_picks_a_working_folder():
+    files = [
+        p for d in ("engine", "sweep", "asks") for p in sorted((CLI / d).glob("*.py"))
+    ]
+
+    assert len(files) >= CWD_FLOOR
+    assert cwd_sites(files, CLI) == CWD_SITE
+
+
+def test_the_working_folder_walk_flags_a_planted_site(tmp_path):
+    rogue = tmp_path / "rogue.py"
+    rogue.write_text(
+        "import os, subprocess\n"
+        "def scan(root):\n"
+        "    subprocess.run(['git', 'status'], cwd=root)\n"
+        "    os.chdir(root)\n"
+        "    subprocess.run(['git', 'status'], check=False)\n"
+    )
+
+    assert cwd_sites([rogue], tmp_path) == [
+        ("rogue.py", "scan", "cwd="),
+        ("rogue.py", "scan", "os.chdir"),
+    ]
+
+
 # --- the paid harness -----------------------------------------------------------------------------
 
 

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b: tests only; no production symbol changed. The detector reads source files of src/superclaude/cli/{engine,sweep,asks}; a Grep of `cwd=\|chdir` over those folders finds one site today, src/superclaude/cli/engine/worker.py (the Popen call in run_tick). The saved run is ./artifacts/t13-run.log under /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/ (you may read it; cite it as ./artifacts/t13-run.log:<line>). The three folders hold 28 modules (10 engine, 11 sweep, 7 asks).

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
