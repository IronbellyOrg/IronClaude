b4e9f33109384b92321ac2a278391e5a24e988ff
Review one task for spec compliance.

Task brief: ## Task 8: Make the three state and ledger variables absolute in `_worker_env`

Depends on: Task 4

Edit `src/superclaude/cli/engine/worker.py`: add `_CWD_RELATIVE_VARS = ("XDG_STATE_HOME", "SUPERCLAUDE_RUN_LEDGER", "SUPERCLAUDE_ASK_LEDGER")` beside `_LOADER_LIB_VARS` (line 382) and one loop in `_worker_env` (lines 328-366) before `return out`. Source: design spec sections 4.1 and DR-5, DR-6.

For each name: a non-empty value of `XDG_STATE_HOME` becomes `os.path.abspath(value)` against the controller's cwd, the caller's value being kept and not replaced by the state base; a non-empty value of the two ledger names becomes absolute the same way unless it starts with `~` (the worker expands those itself with its own `HOME`, `src/superclaude/cli/sweep/ledger.py:370`, `src/superclaude/cli/asks/store.py:43`); empty and absent values are left untouched; the mapping passed in is never changed (the existing rule of the docstring at lines 331-339). The names are literals because `tests/engine/test_import_boundaries.py:18-23` forbids `engine/` from importing `sweep` or `asks`.

Add unit tests to `tests/engine/test_worker.py` next to the other `test_worker_env_*` tests (lines 506-764): `XDG_STATE_HOME="s"` becomes absolute against the controller cwd (set with `monkeypatch.chdir`); `SUPERCLAUDE_RUN_LEDGER="~/l.json"` is unchanged; `SUPERCLAUDE_ASK_LEDGER=""` is unchanged; a literal `XDG_STATE_HOME="~/x"` becomes absolute against the controller cwd; the argument mapping is not changed; and `_CWD_RELATIVE_VARS` equals `("XDG_STATE_HOME", superclaude.cli.sweep.ledger.LEDGER_ENV, superclaude.cli.asks.store.LEDGER_ENV)` (tests may import both modules).

Acceptance criteria:
- The new rule touches only the three names, on the copy, and every existing test whose name starts `test_worker_env_` in `tests/engine/test_worker.py` (13 at this writing, lines 506-764) passes with its assertions unchanged.
- A rename of either ledger variable fails the literal-tuple test.
- The `worker.py` diff of Task 4 and this task together stays within 25 counted added lines.

AC ids (Ti.ACk):
T8.AC1: The new rule touches only the three names, on the copy, and every existing test whose name starts `test_worker_env_` in `tests/engine/test_worker.py` (13 at this writing, lines 506-764) passes with its assertions unchanged.
T8.AC2: A rename of either ledger variable fails the literal-tuple test.
T8.AC3: The `worker.py` diff of Task 4 and this task together stays within 25 counted added lines.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: b4e9f33109384b92321ac2a278391e5a24e988ff
Diff against the start snapshot: 
--- file src/superclaude/cli/engine/worker.py ---
--- a/src/superclaude/cli/engine/worker.py
+++ b/src/superclaude/cli/engine/worker.py
@@ -365,6 +365,10 @@
     # Node (the Orca launcher) loads the files named by NODE_OPTIONS (``--require=./x.js``) before it reads
     # its argv, with the checkout as cwd; nothing the worker needs is carried in it.
     out.pop("NODE_OPTIONS", None)
+    for name in _CWD_RELATIVE_VARS:
+        value = out.get(name)
+        if value and (name == "XDG_STATE_HOME" or not value.startswith("~")):
+            out[name] = os.path.abspath(value)
     return out
 
 
@@ -382,6 +386,11 @@
     "DYLD_FALLBACK_FRAMEWORK_PATH",
 )
 _LOADER_LIB_VARS = ("LD_PRELOAD", "LD_AUDIT", "DYLD_INSERT_LIBRARIES")
+# The state home and the two ledger paths are read by the worker, which has another cwd than the
+# controller: a relative value is made absolute here. A ledger value that starts with ``~`` is left to
+# the worker, which expands it with its own HOME. The names are literals: engine/ may not import sweep
+# or asks (tests/engine/test_import_boundaries.py).
+_CWD_RELATIVE_VARS = ("XDG_STATE_HOME", "SUPERCLAUDE_RUN_LEDGER", "SUPERCLAUDE_ASK_LEDGER")  # fmt: skip
 
 
 def _clean_loader_vars(out: dict[str, str], root: str | os.PathLike | None) -> None:
@@ -447,12 +456,7 @@
 
 
 def worker_cwd(root: str | os.PathLike) -> str:
-    """``WORKER_CWD`` when the worker may start there, else ``UntrustedCwd``.
-
-    Refused: a ``root`` that holds ``/`` (``root_holds_cwd``), a ``/`` that is neither root's nor the
-    engine user's (``cwd_not_owned``) and a ``/`` that group or others can write
-    (``cwd_group_or_other_writable``). One ``stat``; an unreadable ``/`` raises its ``OSError``.
-    """
+    """``WORKER_CWD``, or ``UntrustedCwd`` when ``root`` holds it or its owner or mode is wrong (one ``stat``)."""
     if _inside(WORKER_CWD, root):
         raise UntrustedCwd("root_holds_cwd")
     top = os.stat(WORKER_CWD)

--- file tests/engine/test_worker.py ---
--- a/tests/engine/test_worker.py
+++ b/tests/engine/test_worker.py
@@ -1279,3 +1279,66 @@
 
     assert ran_ok(result)
     assert where_pwd.read_text().strip() == "/"
+
+
+# --- the state home and the ledger paths are made absolute for the worker (issue 1330) -------------
+
+
+def test_worker_env_makes_a_relative_state_home_absolute(monkeypatch, tmp_path):
+    monkeypatch.chdir(tmp_path)
+
+    assert worker._worker_env({"XDG_STATE_HOME": "s"})["XDG_STATE_HOME"] == str(
+        tmp_path / "s"
+    )
+
+
+def test_worker_env_makes_a_literal_tilde_state_home_absolute(monkeypatch, tmp_path):
+    monkeypatch.chdir(tmp_path)  # no reader of XDG_STATE_HOME expands a tilde
+
+    out = worker._worker_env({"XDG_STATE_HOME": "~/x"})
+
+    assert out["XDG_STATE_HOME"] == str(tmp_path / "~" / "x")
+
+
+@pytest.mark.parametrize("name", ["SUPERCLAUDE_RUN_LEDGER", "SUPERCLAUDE_ASK_LEDGER"])
+def test_worker_env_makes_a_relative_ledger_path_absolute(monkeypatch, tmp_path, name):
+    monkeypatch.chdir(tmp_path)
+
+    assert worker._worker_env({name: "l.json"})[name] == str(tmp_path / "l.json")
+
+
+def test_worker_env_leaves_a_tilde_ledger_path_to_the_worker():
+    env = {"SUPERCLAUDE_RUN_LEDGER": "~/l.json", "SUPERCLAUDE_ASK_LEDGER": "~a/l.json"}
+
+    out = worker._worker_env(env)
+
+    assert out["SUPERCLAUDE_RUN_LEDGER"] == "~/l.json"
+    assert out["SUPERCLAUDE_ASK_LEDGER"] == "~a/l.json"
+
+
+def test_worker_env_leaves_empty_and_absent_state_values_alone():
+    out = worker._worker_env({"SUPERCLAUDE_ASK_LEDGER": "", "XDG_STATE_HOME": ""})
+
+    assert out["SUPERCLAUDE_ASK_LEDGER"] == ""
+    assert out["XDG_STATE_HOME"] == ""
+    assert "SUPERCLAUDE_RUN_LEDGER" not in out
+
+
+def test_worker_env_does_not_change_the_mapping_it_is_given(monkeypatch, tmp_path):
+    monkeypatch.chdir(tmp_path)
+    env = {"XDG_STATE_HOME": "s", "SUPERCLAUDE_RUN_LEDGER": "l.json"}
+
+    worker._worker_env(env)
+
+    assert env == {"XDG_STATE_HOME": "s", "SUPERCLAUDE_RUN_LEDGER": "l.json"}
+
+
+def test_the_cwd_relative_names_are_the_state_home_and_the_two_ledger_variables():
+    from superclaude.cli.asks import store
+    from superclaude.cli.sweep import ledger
+
+    assert worker._CWD_RELATIVE_VARS == (
+        "XDG_STATE_HOME",
+        ledger.LEDGER_ENV,
+        store.LEDGER_ENV,
+    )

Codegraph context
index_state: fresh
checked_at: 2026-12-12T23:59:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1330
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1330
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of the changed symbol _worker_env (rows are leads): run_tick (src/superclaude/cli/engine/worker.py, Popen call) and the test_worker_env_* tests of tests/engine/test_worker.py (13 existing, assertions unchanged). The whole tests/engine run is ./artifacts/t8-run.log (348 passed); the evidence folder is /home/coder/workspaces/worktrees/IronClaude/issue-1330/.dev/tasks/to-do/TASK-WF-designSpec-20261212-234656/artifacts/ (you may read that log, cite it as ./artifacts/t8-run.log:<line>).
Orchestrator note on scope: the diff also shortens the docstring of worker_cwd (added by Task 4) to one line. That is a deliberate change to keep the worker.py diff of Task 4 and Task 8 together within the 25 counted added lines (Task 8 acceptance criterion 3); the orchestrator counted 22 added non-comment, non-blank lines of `git diff` against the pre-task-4 tree.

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
