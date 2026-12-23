74e5d03ce3c01bef01ca2f4321e0162f8c896766
Review one task for spec compliance.

Task brief: 
## Task 12: Find the sweep folder from a linked worktree and correct the stale texts

Depends on: Task 11

Edit `find_sweep_dir` in `src/superclaude/cli/observe/sweepfile.py` (line 120): keep `--sweep-dir` first, then the nearest ancestor holding `.dev/sweeps`, then, when none is found, the main checkout of the current repository read from the worktree's `.git` pointer file with a 4096-byte cap, running no process and no git. `src/superclaude/cli/observe/` imports nothing from `src/superclaude/cli/sweep/`, so write a small own helper and add a parity test against `project_scope` in `src/superclaude/cli/sweep/scope.py` (line 73, cap at line 15). In `src/superclaude/cli/observe/commands.py` correct the `--sweep-dir` help text so it names the worktree case, and correct the comments that call the sweep a ten minute job to the 300 second module cadence (open the file and locate them with a search for `10 minute`; the stale-limit default is near line 102).

Covers: REQ-1099003

Acceptance criteria:
- T12.AC1: An observer started in a linked worktree whose own folders hold no `.dev/sweeps` finds the main checkout's `.dev/sweeps`; a `.git` pointer file longer than 4096 bytes or of an unexpected shape gives not-configured, not an error.
- T12.AC2: The parity test shows the helper and `project_scope` find the same main checkout on the same fixture.
- T12.AC3: `tests/observe/test_sweepfile.py:685` (nearest-ancestor search) and `tests/observe/test_collector.py:874` pass unchanged.
- T12.AC4: The help text for `--sweep-dir` mentions running inside a worktree, and no comment in `observe/commands.py` says the sweep runs every ten minutes.
- T12.AC5: Start state: none, reads no runtime id at start: src/superclaude/cli/observe/sweepfile.py:120
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: 74e5d03ce3c01bef01ca2f4321e0162f8c896766
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/observe/commands.py b/src/superclaude/cli/observe/commands.py
index fee7189ff..e28aa54bc 100644
--- a/src/superclaude/cli/observe/commands.py
+++ b/src/superclaude/cli/observe/commands.py
@@ -100,7 +100,8 @@ subject and n and p select a question; it is not written to the record or snapsh
 
 
 # Only the click option takes this default (the ``Options`` field stays None, and so does
-# ``build_view``'s, so the no-limit path stays testable): two intervals of the 10 minute sweep job.
+# ``build_view``'s, so the no-limit path stays testable): four intervals of the 300 second
+# cadence of the sweep module (``sweep/module.py``), which republishes ``latest.json`` every tick.
 SWEEP_MAX_AGE_DEFAULT = 1200.0
 
 # -- the real clock ------------------------------------------------------------------------------
@@ -518,7 +519,8 @@ def _check_run(
     type=click.Path(file_okay=False),
     default=None,
     help="Read latest.json (the sweep's current file) from this folder (default: "
-    ".dev/sweeps of the nearest parent folder, live only).",
+    ".dev/sweeps of the nearest parent folder, live only; when the observer runs inside "
+    "a linked worktree that has none, the main checkout's .dev/sweeps).",
 )
 @click.option(
     "--sweep-max-age",
@@ -527,8 +529,8 @@ def _check_run(
     default=SWEEP_MAX_AGE_DEFAULT,
     show_default=True,
     help="Seconds after which the sweep file counts as stale. The default, 1200 (20 minutes), "
-    "is two intervals of the 10 minute sweep job; raise it with a larger number (0 is "
-    "refused, so the limit cannot be switched off).",
+    "is four intervals of the 300 second sweep module cadence; raise it with a larger "
+    "number (0 is refused, so the limit cannot be switched off).",
 )
 @click.pass_context
 def observe_group(
diff --git a/src/superclaude/cli/observe/sweepfile.py b/src/superclaude/cli/observe/sweepfile.py
index fa3f6b588..dddb64f12 100644
--- a/src/superclaude/cli/observe/sweepfile.py
+++ b/src/superclaude/cli/observe/sweepfile.py
@@ -126,11 +126,68 @@ def _fail(state: str, reason: str, file_name: str | None = None) -> SweepRead:
     return SweepRead(state=state, reason=reason, file_name=file_name)
 
 
+GIT_POINTER_LIMIT = 4096  # bytes read from a worktree's ``.git`` pointer file
+
+
+def _main_checkout(start: Path) -> Path | None:
+    """The main checkout of the repository that holds ``start``, or None.
+
+    The nearest ancestor of ``start`` with a ``.git`` entry is the worktree. A ``.git`` folder
+    means it is the main checkout itself (nothing more to find). A ``.git`` pointer file
+    (``gitdir: <main>/.git/worktrees/<name>``, at most 4096 bytes, a regular file) names the
+    main checkout. Any other shape gives None. A filesystem read only: no process, no git. The
+    same rule as ``superclaude.cli.sweep.scope.project_scope`` (this package may not import it;
+    a test compares the two).
+    """
+    for folder in (start, *start.parents):
+        git = folder / ".git"
+        try:
+            if git.is_dir():
+                return None
+            fd = os.open(git, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
+        except FileNotFoundError:
+            continue
+        except OSError:
+            return None
+        try:
+            if not stat.S_ISREG(os.fstat(fd).st_mode):
+                return None
+            raw = os.read(fd, GIT_POINTER_LIMIT + 1)
+        except OSError:
+            return None
+        finally:
+            os.close(fd)
+        if len(raw) > GIT_POINTER_LIMIT:
+            return None
+        lines = raw.decode("utf-8", "replace").splitlines()
+        first = lines[0] if lines else ""
+        if not first.startswith("gitdir:"):
+            return None
+        text = first[len("gitdir:") :].strip()
+        if not text or "\x00" in text:
+            return None
+        target = Path(text)
+        try:
+            target = (target if target.is_absolute() else folder / target).resolve()
+        except (OSError, RuntimeError, ValueError):
+            return None
+        if target.parent.name != "worktrees" or target.parent.parent.name != ".git":
+            return None
+        main = target.parent.parent.parent
+        try:
+            return main if (main / ".git").is_dir() else None
+        except OSError:
+            return None
+    return None
+
+
 def find_sweep_dir(
     sweep_dir: str | os.PathLike[str] | None, auto_search: bool, cwd: str | None = None
 ) -> Path | None:
     """``--sweep-dir`` if given; else, only when allowed, the nearest ancestor of ``cwd``
-    holding ``.dev/sweeps`` (a filesystem check, no git); else None."""
+    holding ``.dev/sweeps``; else, for a linked worktree, the ``.dev/sweeps`` of its main
+    checkout (read from the worktree's ``.git`` pointer file: a filesystem check, no git);
+    else None."""
     if sweep_dir is not None and str(sweep_dir) != "":
         return Path(sweep_dir)
     if not auto_search:
@@ -143,6 +200,9 @@ def find_sweep_dir(
         candidate = folder / ".dev" / "sweeps"
         if candidate.is_dir():
             return candidate
+    main = _main_checkout(start)
+    if main is not None and (main / ".dev" / "sweeps").is_dir():
+        return main / ".dev" / "sweeps"
     return None
 
 
diff --git a/tests/observe/test_sweep_dir_worktree.py b/tests/observe/test_sweep_dir_worktree.py
new file mode 100644
index 000000000..e4ab2924e
--- /dev/null
+++ b/tests/observe/test_sweep_dir_worktree.py
@@ -0,0 +1,158 @@
+"""The observer finds the sweep folder from a linked worktree (issue 1099, Task 12).
+
+``find_sweep_dir`` keeps ``--sweep-dir`` first, then the nearest ancestor holding ``.dev/sweeps``,
+then the ``.dev/sweeps`` of the main checkout named by the worktree's ``.git`` pointer file. The
+observer may not import ``cli/sweep``, so ``_main_checkout`` is its own helper; the parity tests
+compare it with ``project_scope`` on the same fixtures.
+"""
+
+from __future__ import annotations
+
+import json
+import subprocess
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.observe import commands, sweepfile
+from superclaude.cli.observe.sweepfile import find_sweep_dir, read_sweep
+from superclaude.cli.sweep.scope import GIT_POINTER_LIMIT, project_scope
+
+
+def make_main(base: Path, *, sweeps: bool = True) -> Path:
+    main = base / "IronClaude"
+    (main / ".git" / "worktrees" / "wt1").mkdir(parents=True)
+    if sweeps:
+        (main / ".dev" / "sweeps").mkdir(parents=True)
+    return main
+
+
+def make_worktree(base: Path, main: Path, pointer: str | None = None) -> Path:
+    """A linked worktree under Orca's folder; ``pointer`` replaces the ``.git`` file text."""
+    wt = base / "worktrees" / main.name / "wt1"
+    (wt / "src" / "deep").mkdir(parents=True)
+    text = pointer if pointer is not None else f"gitdir: {main}/.git/worktrees/wt1\n"
+    (wt / ".git").write_text(text, encoding="utf-8")
+    return wt
+
+
+def test_a_linked_worktree_without_its_own_sweeps_finds_the_main_checkouts(tmp_path):
+    main = make_main(tmp_path)
+    wt = make_worktree(tmp_path, main)
+
+    found = find_sweep_dir(None, True, str(wt / "src" / "deep"))
+
+    assert found == main / ".dev" / "sweeps"
+
+
+def test_the_nearest_ancestor_still_wins_and_the_explicit_folder_stays_first(tmp_path):
+    main = make_main(tmp_path)
+    wt = make_worktree(tmp_path, main)
+    own = wt / ".dev" / "sweeps"
+    own.mkdir(parents=True)
+    explicit = tmp_path / "explicit"
+
+    assert find_sweep_dir(None, True, str(wt)) == own
+    assert find_sweep_dir(explicit, True, str(wt)) == explicit
+    assert find_sweep_dir(None, False, str(wt)) is None  # a search needs the permission
+
+
+def test_a_main_checkout_without_sweeps_gives_nothing(tmp_path):
+    main = make_main(tmp_path, sweeps=False)
+    wt = make_worktree(tmp_path, main)
+
+    assert find_sweep_dir(None, True, str(wt)) is None
+
+
+def test_the_reader_reads_the_main_checkouts_file_from_the_worktree(tmp_path):
+    main = make_main(tmp_path)
+    wt = make_worktree(tmp_path, main)
+    (main / ".dev" / "sweeps" / "latest.json").write_text(
+        json.dumps(
+            {
+                "schema_version": 1,
+                "observed_at": "2026-12-03T12:00:06Z",
+                "collected": {"end": "2026-12-03T12:00:05Z"},
+                "scope": {"runs": [], "root": "/repo"},
+                "rows": [],
+            }
+        ),
+        encoding="utf-8",
+    )
+
+    read = read_sweep(None, True, str(wt))
+
+    assert read.state == "OK" and read.folder == str(main / ".dev" / "sweeps")
+
+
+BAD_POINTERS = {
+    "no gitdir": "not a pointer\n",
+    "empty": "",
+    "empty target": "gitdir:\n",
+    "nul in target": "gitdir: /x\x00y\n",
+    "wrong shape": "gitdir: /somewhere/else\n",
+    "not a worktrees entry": "gitdir: {main}/.git/modules/wt1\n",
+    "too long": "gitdir: {main}/.git/worktrees/wt1\n" + "x" * (GIT_POINTER_LIMIT + 1),
+}
+
+
+@pytest.mark.parametrize("name", sorted(BAD_POINTERS))
+def test_a_pointer_of_an_unexpected_shape_or_size_gives_not_configured(tmp_path, name):
+    main = make_main(tmp_path)
+    wt = make_worktree(tmp_path, main, BAD_POINTERS[name].replace("{main}", str(main)))
+
+    assert find_sweep_dir(None, True, str(wt)) is None  # no error
+    assert sweepfile._main_checkout(wt) is None
+    assert read_sweep(None, True, str(wt)).state == "NOT_CONFIGURED"
+    assert project_scope(wt).known is False  # the sweep side agrees
+
+
+def test_a_pointer_to_a_folder_that_is_not_a_main_checkout_gives_nothing(tmp_path):
+    main = make_main(tmp_path)
+    (main / ".git").rename(main / ".gitx")  # the target has no .git folder any more
+    wt = make_worktree(tmp_path, main, f"gitdir: {main}/.git/worktrees/wt1\n")
+
+    assert sweepfile._main_checkout(wt) is None
+    assert find_sweep_dir(None, True, str(wt)) is None
+
+
+def test_the_helper_and_project_scope_find_the_same_main_checkout(tmp_path):
+    main = make_main(tmp_path)
+    relative = make_worktree(tmp_path, main)
+    absolute = make_worktree(tmp_path / "other", main)
+    # a relative pointer, as git writes with ``worktree.useRelativePaths``
+    relative_wt = tmp_path / "rel"
+    relative_wt.mkdir()
+    (relative_wt / ".git").write_text(
+        "gitdir: ../IronClaude/.git/worktrees/wt1\n", encoding="utf-8"
+    )
+
+    for wt in (relative, absolute, relative_wt):
+        scope = project_scope(wt)
+        assert scope.known is True
+        assert sweepfile._main_checkout(wt) == scope.main
+
+
+def test_the_pointer_cap_is_the_one_the_sweep_uses():
+    assert sweepfile.GIT_POINTER_LIMIT == GIT_POINTER_LIMIT == 4096
+
+
+def test_the_search_runs_no_process(tmp_path, monkeypatch):
+    main = make_main(tmp_path)
+    wt = make_worktree(tmp_path, main)
+
+    def forbidden(*args, **kwargs):
+        raise AssertionError("a process was started")
+
+    monkeypatch.setattr(subprocess, "run", forbidden)
+    monkeypatch.setattr(subprocess, "Popen", forbidden)
+
+    assert find_sweep_dir(None, True, str(wt)) == main / ".dev" / "sweeps"
+
+
+def test_the_help_names_the_worktree_case_and_no_text_says_ten_minutes():
+    sweep_dir = next(p for p in commands.observe_group.params if p.name == "sweep_dir")
+    assert "worktree" in sweep_dir.help
+    source = Path(commands.__file__).read_text(encoding="utf-8")
+    assert "10 minute" not in source and "ten minute" not in source.lower()
+    assert "300 second" in source


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Task 12 edits src/superclaude/cli/observe/sweepfile.py (new GIT_POINTER_LIMIT, new _main_checkout, find_sweep_dir gains the main-checkout step after the nearest-ancestor search) and src/superclaude/cli/observe/commands.py (the `--sweep-dir` help, the help of `--sweep-max-age`, and the comment above SWEEP_MAX_AGE_DEFAULT; the only two texts in observe/ that said "10 minute" (grep over src/superclaude/cli/observe)), plus a new test file tests/observe/test_sweep_dir_worktree.py. No existing test is edited. The observer package imports nothing from cli/sweep (make lint-architecture passes: PKG/artifacts/t12-lint-architecture.log); the new test file, not the package, imports project_scope for the parity check. PKG = .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711.
Dependents of find_sweep_dir: read_sweep (sweepfile.py), Collector._read_sweep (collector.py, two calls) and tests/observe/test_sweepfile.py:685 and tests/observe/test_collector.py:874, which pass unchanged: `uv run pytest tests/observe` gives 1786 passed (PKG/artifacts/t12-observe-tests.log line 69).
The 300 second cadence named in the new texts is SPEC.cadence_s in src/superclaude/cli/sweep/module.py:410. The default stale limit (1200 seconds) is unchanged.
Where each AC clause is shown (tests/observe/test_sweep_dir_worktree.py): AC1 linked worktree finds the main checkout: test_a_linked_worktree_without_its_own_sweeps_finds_the_main_checkouts (line 39), and the reader reads the file; a pointer over 4096 bytes or of an unexpected shape gives not-configured: test_a_pointer_of_an_unexpected_shape_or_size_gives_not_configured (line 100, parametrized over seven shapes). AC2 parity with project_scope: test_the_helper_and_project_scope_find_the_same_main_checkout (line 119; absolute and relative pointers) and the same bad shapes agree in line 100. AC3 the two named tests pass unchanged: the log. AC4 help and comments: test_the_help_names_the_worktree_case_and_no_text_says_ten_minutes (line 153). AC5 start state: reads no runtime id at start (sweepfile.py find_sweep_dir only reads the filesystem; test_the_search_runs_no_process).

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
