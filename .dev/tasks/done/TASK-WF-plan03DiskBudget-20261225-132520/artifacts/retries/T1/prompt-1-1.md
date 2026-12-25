385960acc0d37ae2ed2331aa1043a0818a2cde40
Review one task for spec compliance.

Task brief: 
## Task 1: Make `_compute_usage` in `src/superclaude/cli/eval/disk_budget.py` walk with `os.walk` and read each file inside one `try`

Audit finding C-0424. `DiskBudgetPoller._compute_usage` walks with `root.rglob("*")` and calls `entry.is_symlink()` outside the `try`. When a folder vanishes during the walk the exception leaves `_compute_usage`, and `_poll_loop` (its only caller, which has no `try`) ends the watcher thread, so the budget is no longer enforced.

First add two tests to `tests/cli/eval/test_disk_budget.py` (it already has the helpers `_write_bytes` and `_wait_for_breach`; add `import os`), run the file and save the failing output:

- `test_usage_skips_only_the_vanished_folder(tmp_path, monkeypatch)`: a run folder with `gone/a.bin` (1000 bytes), `kept/b.bin` (2000 bytes) and `c.bin` (500 bytes). `os.scandir` is replaced by a function that raises `FileNotFoundError` when it is called for the folder `gone` and calls the real `os.scandir` for every other path. `DiskBudgetPoller(run, max_disk_mb=1)._compute_usage()` returns 2500.
- `test_poller_survives_a_vanished_folder_and_still_reports_a_later_breach(tmp_path, monkeypatch)`: a run folder with the subfolder `gone` holding one small file. `os.scandir` is replaced by a function that raises `FileNotFoundError` the first time it is called for `gone`, sets a `threading.Event` at that moment, and calls the real `os.scandir` otherwise. `Path.rglob` is replaced by a function that raises `FileNotFoundError` and sets the same event. A real `DiskBudgetPoller(run, max_disk_mb=1, tick_sec=0.02)` is started. The test waits for the event (at most 2 seconds, and asserts it was set), only then writes a file larger than 1 MB into the run folder with `_write_bytes`, and asserts `_wait_for_breach(poller)` is true and `poller.breach_detail()["usage_bytes"]` is larger than the budget. The poller is stopped in a `finally`.

Then change `_compute_usage`: keep the early `return 0` when the folder is missing; walk with `os.walk(root)` (links to folders are not followed, and a folder that cannot be listed is skipped, which is the default of `os.walk`); for each file name call `os.lstat` on the joined path inside one `try` that skips the entry on `OSError`, and add `st_size` only when `stat.S_ISREG(st_mode)` is true (a link is never a regular file under `lstat`, so the link check and the size read are the same call). Add `import os` and `import stat`. Correct the function's docstring and comments and the two sentences in the class docstring's "Notes" that name `Path.rglob`, so they describe the new walk.

Acceptance criteria:
- `./artifacts/t1-red.log` holds the output of `uv run pytest tests/cli/eval/test_disk_budget.py -q` taken after adding the two tests and before changing `_compute_usage`; it shows `test_poller_survives_a_vanished_folder_and_still_reports_a_later_breach` failing. The result of `test_usage_skips_only_the_vanished_folder` in that log is recorded as it is (it depends on the Python version).
- `./artifacts/t1-green.log` holds the output of `uv run pytest tests/cli/eval/test_disk_budget.py -q` after the change, with every test in the file passing.
- `_compute_usage` contains no call to `rglob`, and no file-system call on an entry outside a `try`.
- A link inside the run folder adds nothing to the result and regular files in nested folders are counted, as before: the existing test `test_symlinks_are_skipped` and the breach tests of the file pass without an edit.
- `_poll_loop` is not edited and `git diff --stat` shows no change to `src/superclaude/cli/eval/orchestrator.py` or `src/superclaude/cli/eval/commands.py`.
(AC ids: T1.AC1..T1.ACk, the bullets under 'Acceptance criteria:' in order.)

Global constraints: 
## Constraints

- Only these files change: `src/superclaude/cli/eval/disk_budget.py`, `tests/cli/eval/test_disk_budget.py`, `docs/eval/retention.md`. Evidence goes under `./artifacts/`.
- `src/superclaude/cli/eval/commands.py`, `src/superclaude/cli/eval/coverage.py` and `tests/cli/eval/test_retention_policy.py` are not edited.
- `_compute_usage` keeps its name, its signature and its only caller `_poll_loop`. It still counts regular files only and does not follow links.
- No real evaluation run and no model call.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run once, before the commit.
- Not part of this plan: a run that goes over the budget and ends before the next measurement still exits 0.
- Use `uv` for every Python command.

Start sha: 385960acc0d37ae2ed2331aa1043a0818a2cde40
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/eval/disk_budget.py b/src/superclaude/cli/eval/disk_budget.py
index 4d0dd109a..08140078a 100644
--- a/src/superclaude/cli/eval/disk_budget.py
+++ b/src/superclaude/cli/eval/disk_budget.py
@@ -81,6 +81,8 @@ through the event without explicit locking.
 from __future__ import annotations
 
 import json
+import os
+import stat
 import threading
 import time
 from dataclasses import dataclass
@@ -239,13 +241,13 @@ class DiskBudgetPoller:
 
     Notes
     -----
-    The recursive size walk uses :meth:`pathlib.Path.rglob` and
-    :meth:`pathlib.Path.stat` with ``follow_symlinks=False`` so the
-    poller cannot be tricked into double-counting via a symlink into a
-    sibling tree. Files that disappear between the directory walk and
-    the ``stat()`` call (eg. an in-flight runner cleaning up its scratch
-    HOME) are silently ignored — a transient OS error must not crash the
-    poller thread.
+    The recursive size walk uses :func:`os.walk` and :func:`os.lstat`,
+    neither of which follows a symlink, so the poller cannot be tricked
+    into double-counting via a symlink into a sibling tree. Directories
+    that disappear during the walk and files that disappear between the
+    directory walk and the ``lstat()`` call (eg. an in-flight runner
+    cleaning up its scratch HOME) are silently ignored — a transient OS
+    error must not crash the poller thread.
     """
 
     DEFAULT_TICK_SEC = DEFAULT_DISK_POLL_TICK_SEC
@@ -416,34 +418,34 @@ class DiskBudgetPoller:
                 return
 
     def _compute_usage(self) -> int:
-        """Sum every regular file under ``output_dir`` non-recursively-of-symlinks.
+        """Sum every regular file under ``output_dir`` without following symlinks.
 
         Returns ``0`` when the directory does not exist yet; lets the
         poller run before the orchestrator has created its run
-        directory without raising. Per-file ``OSError`` is swallowed so
-        a vanishing in-flight scratch file does not crash the poller.
+        directory without raising. A directory that cannot be listed
+        and a file that cannot be read are skipped, so a vanishing
+        in-flight scratch tree does not crash the poller.
         """
         root = self._output_dir
         if not root.is_dir():
             return 0
         total = 0
-        # ``rglob('*')`` returns every entry including directories and
-        # symlinks. We only count regular files (``is_file()`` returns
-        # ``False`` for symlinks to files thanks to ``follow_symlinks``
-        # behaviour of the underlying ``stat`` — but we also guard with
-        # ``is_symlink()`` to be explicit about the policy).
-        for entry in root.rglob("*"):
-            if entry.is_symlink():
-                continue
-            try:
-                if not entry.is_file():
+        # ``os.walk`` does not follow symlinks to directories and skips
+        # a directory whose listing raises ``OSError`` (its default).
+        for dirpath, _dirnames, filenames in os.walk(root):
+            for name in filenames:
+                try:
+                    # ``lstat`` never follows a link, so a symlink is
+                    # never a regular file here: one call is both the
+                    # link check and the size read.
+                    info = os.lstat(os.path.join(dirpath, name))
+                except OSError:
+                    # Transient: the file was reaped between the listing
+                    # and ``lstat``. Skip — the next tick will catch any
+                    # persistent growth.
                     continue
-                total += entry.stat().st_size
-            except (OSError, FileNotFoundError):
-                # Transient: file was reaped between ``rglob`` and
-                # ``stat``. Skip — the next tick will catch any
-                # persistent growth.
-                continue
+                if stat.S_ISREG(info.st_mode):
+                    total += info.st_size
         return total
 
     def _record_breach(self, usage_bytes: int) -> None:
diff --git a/tests/cli/eval/test_disk_budget.py b/tests/cli/eval/test_disk_budget.py
index 3a65376bd..03a775361 100644
--- a/tests/cli/eval/test_disk_budget.py
+++ b/tests/cli/eval/test_disk_budget.py
@@ -25,6 +25,7 @@ exercised separately via the constants the poller publishes.
 from __future__ import annotations
 
 import json
+import os
 import threading
 import time
 from pathlib import Path
@@ -315,6 +316,78 @@ class TestSymlinkHandling:
             outside.rmdir()
 
 
+# ---------------------------------------------------------------------------
+# A folder that vanishes during a measurement (audit finding C-0424)
+# ---------------------------------------------------------------------------
+
+
+def _is_gone_folder(path: object) -> bool:
+    try:
+        return Path(os.fspath(path)).name == "gone"  # type: ignore[arg-type]
+    except TypeError:
+        return False
+
+
+def test_usage_skips_only_the_vanished_folder(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    """A folder that cannot be listed is skipped; the rest is still counted."""
+    run = tmp_path / "run"
+    _write_bytes(run / "gone" / "a.bin", 1000)
+    _write_bytes(run / "kept" / "b.bin", 2000)
+    _write_bytes(run / "c.bin", 500)
+    real_scandir = os.scandir
+
+    def fake_scandir(path: object = ".") -> object:
+        if _is_gone_folder(path):
+            raise FileNotFoundError(path)
+        return real_scandir(path)  # type: ignore[arg-type]
+
+    monkeypatch.setattr(os, "scandir", fake_scandir)
+
+    assert DiskBudgetPoller(run, max_disk_mb=1)._compute_usage() == 2500
+
+
+def test_poller_survives_a_vanished_folder_and_still_reports_a_later_breach(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    """The watcher thread outlives one failed listing and still sees a breach.
+
+    Both ``os.scandir`` and ``Path.rglob`` are replaced: on Python 3.10
+    ``pathlib`` keeps its own reference to ``scandir``, so a patch of
+    ``os.scandir`` alone would not notice a return to the ``rglob`` walk.
+    """
+    run = tmp_path / "run"
+    _write_bytes(run / "gone" / "small.bin", 10)
+    failed_once = threading.Event()
+    real_scandir = os.scandir
+
+    def fake_scandir(path: object = ".") -> object:
+        if _is_gone_folder(path) and not failed_once.is_set():
+            failed_once.set()
+            raise FileNotFoundError(path)
+        return real_scandir(path)  # type: ignore[arg-type]
+
+    def fake_rglob(self: Path, pattern: str) -> object:
+        failed_once.set()
+        raise FileNotFoundError(self)
+
+    monkeypatch.setattr(os, "scandir", fake_scandir)
+    monkeypatch.setattr(Path, "rglob", fake_rglob)
+
+    poller = DiskBudgetPoller(run, max_disk_mb=1, tick_sec=0.02)
+    poller.start()
+    try:
+        assert failed_once.wait(2.0), "the first measurement never hit the failure"
+        _write_bytes(run / "payload.bin", int(1.5 * 1024 * 1024))
+        assert _wait_for_breach(poller)
+        detail = poller.breach_detail()
+        assert detail is not None
+        assert detail["usage_bytes"] > 1024 * 1024
+    finally:
+        poller.stop()
+
+
 # ---------------------------------------------------------------------------
 # BreachDetail dataclass
 # ---------------------------------------------------------------------------

--- output of: git diff --stat 385960acc0d37ae2ed2331aa1043a0818a2cde40 -- src/superclaude/cli/eval/orchestrator.py src/superclaude/cli/eval/commands.py (nothing between this line and the end line means no change) ---
--- end ---

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan03DiskBudget-20261225-132520/artifacts/t1-red.log ---
$ uv run pytest tests/cli/eval/test_disk_budget.py -q   (two new tests added, _compute_usage unchanged)
........................FF.........                                      [100%]
=================================== FAILURES ===================================
__________________ test_usage_skips_only_the_vanished_folder ___________________
tests/cli/eval/test_disk_budget.py:348: in test_usage_skips_only_the_vanished_folder
    assert DiskBudgetPoller(run, max_disk_mb=1)._compute_usage() == 2500
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/superclaude/cli/eval/disk_budget.py:435: in _compute_usage
    for entry in root.rglob("*"):
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:968: in rglob
    for p in selector.select_from(self):
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:408: in _select_from
    for p in successor_select(starting_point, is_dir, exists, scandir):
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:355: in _select_from
    with scandir(parent_path) as scandir_it:
         ^^^^^^^^^^^^^^^^^^^^
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/pathlib.py:938: in _scandir
    return os.scandir(self)
           ^^^^^^^^^^^^^^^^
tests/cli/eval/test_disk_budget.py:343: in fake_scandir
    raise FileNotFoundError(path)
E   FileNotFoundError: /tmp/pytest-of-coder/pytest-1124/test_usage_skips_only_the_vani0/run/gone
___ test_poller_survives_a_vanished_folder_and_still_reports_a_later_breach ____
tests/cli/eval/test_disk_budget.py:383: in test_poller_survives_a_vanished_folder_and_still_reports_a_later_breach
    assert _wait_for_breach(poller)
E   assert False
E    +  where False = _wait_for_breach(<superclaude.cli.eval.disk_budget.DiskBudgetPoller object at 0x74f7f2485250>)
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

tests/cli/eval/test_disk_budget.py::test_poller_survives_a_vanished_folder_and_still_reports_a_later_breach
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/.venv/lib/python3.11/site-packages/_pytest/threadexception.py:54: PytestUnhandledThreadExceptionWarning: Exception in thread cliEval-disk-budget-1MB
  
  Traceback (most recent call last):
    File "/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/threading.py", line 1045, in _bootstrap_inner
      self.run()
    File "/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/threading.py", line 982, in run
      self._target(*self._args, **self._kwargs)
    File "/home/coder/workspaces/worktrees/IronClaude/issue-1763/src/superclaude/cli/eval/disk_budget.py", line 413, in _poll_loop
      usage_bytes = self._compute_usage()
                    ^^^^^^^^^^^^^^^^^^^^^
    File "/home/coder/workspaces/worktrees/IronClaude/issue-1763/src/superclaude/cli/eval/disk_budget.py", line 435, in _compute_usage
      for entry in root.rglob("*"):
                   ^^^^^^^^^^^^^^^
    File "/home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/cli/eval/test_disk_budget.py", line 373, in fake_rglob
      raise FileNotFoundError(self)
  FileNotFoundError: /tmp/pytest-of-coder/pytest-1124/test_poller_survives_a_vanishe0/run
  
  Enable tracemalloc to get traceback where the object was allocated.
  See https://docs.pytest.org/en/stable/how-to/capture-warnings.html#resource-warnings for more info.
    warnings.warn(pytest.PytestUnhandledThreadExceptionWarning(msg))

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/cli/eval/test_disk_budget.py::test_usage_skips_only_the_vanished_folder
FAILED tests/cli/eval/test_disk_budget.py::test_poller_survives_a_vanished_folder_and_still_reports_a_later_breach
2 failed, 33 passed, 2 warnings in 4.91s
rc=1

--- untracked file, full contents: .dev/tasks/to-do/TASK-WF-plan03DiskBudget-20261225-132520/artifacts/t1-green.log ---
$ uv run pytest tests/cli/eval/test_disk_budget.py -q   (after the change to _compute_usage)
...................................                                      [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
35 passed, 1 warning in 3.01s
rc=0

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
