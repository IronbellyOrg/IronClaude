c628a9fd50f0286d89b7329f2ec325453e68b7c3
Review one task for spec compliance.

Task brief: ## Task 1: Add the large Git read bound and the `limit` keyword to `_git`

Covers: REQ-1443003

In `src/superclaude/cli/sweep/probes.py`, directly after `OUTPUT_LIMIT` (line 118), add three module constants with the same `# proposed` comment style as their neighbours: `GIT_LARGE_LIMIT = 64 * 1024 * 1024` (the bound for the tracked-path list and the status output of one worktree; 64 MiB is about 700,000 tracked paths of 90 bytes), `ATTR_BATCH_BYTES = 1 * 1024 * 1024` and `ATTR_BATCH_PATHS = 20_000` (the most tracked-path bytes and paths one `check-attr` call receives, so one reply stays near 1.4 MiB and far below `OUTPUT_LIMIT`). Give `_git` (line 411) a keyword-only parameter `limit: int = OUTPUT_LIMIT`, compare `len(proc.stdout) + len(proc.stderr)` against `limit` instead of `OUTPUT_LIMIT`, and raise `GitCallFailed(f"output over {limit} bytes")`, so the default message stays `output over 8388608 bytes`. Replace the shortcut comment above the `subprocess.run` call with one that says the output is buffered and checked after the child exits, that the 10 s call timeout and the `limit` bound it, and that the upgrade (Popen with a chunked read and a kill at the limit) is due only when a call is seen to exceed `GIT_LARGE_LIMIT`.

In `tests/sweep/conftest.py`, let `GitFake.__call__` (line 78) accept `limit=None` (a default of `probes.OUTPUT_LIMIT` would fail when the file loads, F1), map `None` to `probes.OUTPUT_LIMIT` after the import the method already does, store that value in the call record under the key `limit`, and let a canned response be a callable: when `out` is callable, replace it by `out(stdin)` before the bytes or text conversion. A response that is not callable behaves as before.

In `tests/sweep/test_probes_allowlist.py`, extend `test_byte_limits_are_pinned` (line 1981) with `probes.GIT_LARGE_LIMIT == 64 * MIB`, `probes.ATTR_BATCH_BYTES == MIB` and `probes.ATTR_BATCH_PATHS == 20_000`, and add `test_subprocess_output_boundary_for_git_with_the_large_limit` next to `test_subprocess_output_boundary_for_git` (line 2161), parametrized with the same `BOUNDARY` cases: with `fake_run.git` sized to `GIT_LARGE_LIMIT + delta`, `probes._git(..., limit=probes.GIT_LARGE_LIMIT)` returns the output for the two non-failing cases and raises `GitCallFailed` with the text `output over 67108864 bytes` for the third.

Acceptance criteria (ids):
T1.AC1: `probes._git(path, *GIT_STATUS, timeout=5.0)` with no `limit` still raises `output over 8388608 bytes` for a reply of 8 MiB plus 1 byte and returns a reply of exactly 8 MiB, so `test_subprocess_output_boundary_for_git` passes unchanged.
T1.AC2: With `limit=probes.GIT_LARGE_LIMIT` a reply of 64 MiB is returned and one of 64 MiB plus 1 byte raises `GitCallFailed`, shown by the new boundary test.
T1.AC3: `grep -n "limit=" src/superclaude/cli/sweep/commands.py` prints nothing: the history cleanup caller keeps the default bound.
T1.AC4: `uv run pytest tests/sweep/test_probes_allowlist.py tests/sweep/test_trim_tracked.py tests/sweep/test_pr_source.py -q` passes, so the changed `GitFake` signature still serves every existing test.
Global constraints: - Edit only these files: `src/superclaude/cli/sweep/probes.py`, `tests/sweep/conftest.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_git_config_hole.py` and `tests/coord_watch/test_observation.py`. Do not edit `src/superclaude/cli/sweep/commands.py`, `pr_source.py`, `classify.py`, `report.py`, `contract.py`, `models.py` or anything under `src/superclaude/cli/coord_watch/`: the watcher needs no change, because an unscanned `git status` source already does not stop seeding (PR 1445 and PR 1596 stay as they are).
- Keep `ALLOWED_GIT` exactly as it is (the test `test_allowed_git_is_unchanged_by_issue_706` pins it) and keep every Git call going through `check_git_args` and the `_git` argv prefix (`git --no-optional-locks -C <path> -c core.fsmonitor=false`). Add no Git verb and no flag.
- Do not raise `OUTPUT_LIMIT`. It still bounds the Orca, `gh pr list` and inbox reads and every other `_git` call, and `_trim_history` in `src/superclaude/cli/sweep/commands.py` keeps its 8 MiB protection through the default.
- A read that fails, times out, is malformed or comes back with the wrong number of fields leaves the row unscanned as `worktree not readable` (or the existing time-budget reason when the budget was cut). Never treat an unread reply as read, and never skip the filter check to save size.
- The chosen reading method is a larger separate bound plus attribute reads in batches, not a streaming reader. The cheaper alternative of one Popen with a chunked read and a kill at the limit is left for the day a call is seen to exceed the new bound; `_git` records that trigger in its shortcut comment. `subprocess.run` still buffers all child output and the bound is checked only after the child exits, so the 64 MiB bound caps the replies accepted, not the bytes held while reading (R2:F4).
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. Stage nothing under `.claude/`.
Start sha: c628a9fd50f0286d89b7329f2ec325453e68b7c3
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 5473222fc..62df48f87 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -116,6 +116,12 @@ CONFIG_LIST, LS_FILES, CHECK_ATTR = ALLOWED_GIT[1], ALLOWED_GIT[2], ALLOWED_GIT[
 ORCA_VERSION_FILE = Path("/opt/Orca/resources/app.asar.unpacked/out/package.json")
 # Byte limits; a limit is hit only when a size is over it.
 OUTPUT_LIMIT = 8 * 1024 * 1024  # proposed (DESIGN 17 open item 19)
+# The tracked-path list and the status output of one worktree can pass OUTPUT_LIMIT (issue 1443): about
+# 700,000 tracked paths of 90 bytes fit. One check-attr call gets at most ATTR_BATCH_PATHS paths and
+# ATTR_BATCH_BYTES bytes of paths, so its reply stays near 1.4 MiB, far below OUTPUT_LIMIT.
+GIT_LARGE_LIMIT = 64 * 1024 * 1024  # proposed (issue 1443)
+ATTR_BATCH_BYTES = 1 * 1024 * 1024  # proposed (issue 1443)
+ATTR_BATCH_PATHS = 20_000  # proposed (issue 1443)
 CONTRACT_LIMIT = LEDGER_LIMIT = 1024 * 1024  # proposed (DESIGN 17 open item 19)
 LEDGER_SPLIT = 512 * 1024  # proposed (DESIGN 17 open item 19)
 # A transcript up to 4 MiB is read whole (was 256 KiB, issue 1142): a current session starts with
@@ -414,6 +420,7 @@ def _git(
     timeout: float,
     stdin: bytes | None = None,
     binary: bool = False,
+    limit: int = OUTPUT_LIMIT,
 ) -> str | bytes:
     """Run an allowed git call in ``cwd`` and return its stdout (text, or bytes if ``binary``).
 
@@ -421,7 +428,9 @@ def _git(
     the child runs with ``GIT_OPTIONAL_LOCKS=0``, so a caller cannot build a git argv
     without them. Fsmonitor is always off: a command named by repository configuration or
     by the inherited environment would otherwise run during status (issue 547). ``stdin``
-    is fed to the child; ``binary`` keeps paths that are not valid UTF-8 intact.
+    is fed to the child; ``binary`` keeps paths that are not valid UTF-8 intact. ``limit``
+    bounds stdout plus stderr in bytes (default ``OUTPUT_LIMIT``); the tracked-path list and
+    the status output of a large worktree pass ``GIT_LARGE_LIMIT`` (issue 1443).
     """
     check_git_args(args)
     argv = [
@@ -435,7 +444,10 @@ def _git(
     ]
     env = {**os.environ, "GIT_OPTIONAL_LOCKS": "0"}
     extra = {} if stdin is None else {"input": stdin}
-    # shortcut: same as ``_orca``: run buffers the output; see the note there (owner ruling 2026-11-12).
+    # shortcut: run buffers all the output and ``limit`` is checked after the child exits; the 10 s call
+    # timeout and ``limit`` bound the reply that is accepted, not the bytes held while reading. Upgrade to
+    # Popen with a chunked read and a kill at the limit only when a call is seen to exceed GIT_LARGE_LIMIT
+    # (issue 1443; same rule as ``_orca``, owner ruling 2026-11-12).
     try:
         proc = subprocess.run(
             argv, capture_output=True, timeout=timeout, check=False, env=env, **extra
@@ -444,8 +456,8 @@ def _git(
         raise GitCallFailed(f"timeout after {timeout:g} s") from exc
     except OSError as exc:
         raise GitCallFailed(f"could not start git: {exc}") from exc
-    if len(proc.stdout) + len(proc.stderr) > OUTPUT_LIMIT:
-        raise GitCallFailed(f"output over {OUTPUT_LIMIT} bytes")
+    if len(proc.stdout) + len(proc.stderr) > limit:
+        raise GitCallFailed(f"output over {limit} bytes")
     if proc.returncode != 0:
         detail = proc.stderr.decode("utf-8", "replace").strip().splitlines()
         raise GitCallFailed(
diff --git a/tests/sweep/conftest.py b/tests/sweep/conftest.py
index 89798946a..2efc03256 100644
--- a/tests/sweep/conftest.py
+++ b/tests/sweep/conftest.py
@@ -75,15 +75,18 @@ class GitFake:
     def respond_inspect(self, cwd: Path | str, verb: str, output: object) -> None:
         self.responses[(str(cwd), verb)] = output
 
-    def __call__(self, cwd, *args, timeout=10.0, stdin=None, binary=False):
+    def __call__(self, cwd, *args, timeout=10.0, stdin=None, binary=False, limit=None):
         from superclaude.cli.sweep import probes
 
         probes.check_git_args(args)  # the real seam rejects anything else first
+        # None, not probes.OUTPUT_LIMIT, as the default: ``probes`` is imported here, not at module level.
+        limit = probes.OUTPUT_LIMIT if limit is None else limit
         record = {
             "cwd": Path(cwd),
             "args": tuple(args),
             "timeout": timeout,
             "stdin": stdin,
+            "limit": limit,
             "argv": [
                 "git",
                 "--no-optional-locks",
@@ -103,6 +106,10 @@ class GitFake:
             out = self.responses.get((str(cwd), args[0]), b"")
         if isinstance(out, BaseException):
             raise out
+        if callable(out):  # a canned response may compute its reply from the stdin it receives
+            out = out(stdin)
+        if isinstance(out, BaseException):
+            raise out
         if binary:
             return out.encode() if isinstance(out, str) else out
         return out.decode("utf-8", "replace") if isinstance(out, bytes) else out
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index c48184db6..8d7ed25b2 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -1986,6 +1986,9 @@ def test_byte_limits_are_pinned():
     assert probes.TRANSCRIPT_CHUNK == MIB
     assert probes.TRANSCRIPT_SCAN_CAP == 32 * MIB
     assert probes.OUTPUT_LIMIT == 8 * MIB
+    assert probes.GIT_LARGE_LIMIT == 64 * MIB
+    assert probes.ATTR_BATCH_BYTES == MIB
+    assert probes.ATTR_BATCH_PATHS == 20_000
     assert probes.WORKER_LIST_PAGE == 100
 
 
@@ -2173,6 +2176,27 @@ def test_subprocess_output_boundary_for_git(fake_run, delta, ok):
         assert str(exc.value) == f"output over {8 * MIB} bytes"
 
 
+@pytest.mark.parametrize(("delta", "ok"), BOUNDARY)
+def test_subprocess_output_boundary_for_git_with_the_large_limit(fake_run, delta, ok):
+    size = probes.GIT_LARGE_LIMIT + delta
+    fake_run.git = (0, b"x" * (size - 10), b"0123456789")
+
+    if ok:
+        out = probes._git(
+            Path("/work/tree-a"), *GIT_STATUS, timeout=5.0, limit=probes.GIT_LARGE_LIMIT
+        )
+        assert len(out) == size - 10
+    else:
+        with pytest.raises(probes.GitCallFailed) as exc:
+            probes._git(
+                Path("/work/tree-a"),
+                *GIT_STATUS,
+                timeout=5.0,
+                limit=probes.GIT_LARGE_LIMIT,
+            )
+        assert str(exc.value) == f"output over {64 * MIB} bytes"
+
+
 # ===========================================================================================
 # SPEC section 11 failure modes (DESIGN 7.2 observation rules)
 # ===========================================================================================

Codegraph context
index_state=fresh checked_at=2026-12-22T18:54:28Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1443 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbol `_git` whose file is not in the diff (Q2b, rows confirmed by Read): `_trim_history` (src/superclaude/cli/sweep/commands.py:476 and the `probes._git(output_dir, *probes.LS_FILES, timeout=10.0, binary=True)` call near line 534) passes no `limit`, so it keeps the default OUTPUT_LIMIT. Context only.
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
