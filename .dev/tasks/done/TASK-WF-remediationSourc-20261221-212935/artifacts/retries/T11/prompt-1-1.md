6059aa52cb6b39bb1509215d1678c1553ffbd8f5
Review one task for spec compliance.

Task brief: 
## Task 11: Register dropped paths separately and clear them at retire

Depends on: Task 10

Edit scripts/worktree_cleanup.py. Add Runner.register_dropped(worktree, paths) next to register_saved (line 414); it refuses (raises RefusedCommand) a path that is in the saved set and is called only by archive_worktree or remove_worktree with the dropped set of Task 10 (limit drops, skipped and not-saved paths) (R2:F4). Runner._check_xargs (lines 793 to 810) accepts a path for git clean when it is in the saved set or the dropped set of that worktree; git restore and every other check (line 620 area) accept the saved set only. In remove_worktree (lines 4206 to 4449) register the dropped set next to register_saved (line 4211, after a verified save), change the clear step guard if digests: (line 4412) to if digests or dropped and clear sorted(digests) plus sorted(dropped); dropped paths stay out of digests so the re-check at lines 4256 to 4274 does not hash them. A dropped path that was left in place because dropped_path_ok failed keeps the worktree: add a defaulted field on ArchiveResult (for example left_in_place) and a check before the removal step that stops with a message "N files could not be cleared: <first 3 names>"; the removal helper returns failed through failed_after_restore as for any refused removal. Only regular files and symlinks are ever registered.

Acceptance criteria:
- tests/worktree_cleanup/test_safety.py's Spy (lines 54 to 59) is rewritten with an independent oracle in test_clean_paths_are_saved_or_dropped_and_never_other: the dropped set is the git clean stdin paths minus the union of all saved-paths.txt files; assert the dropped paths are disjoint from saved-paths.txt, each is in the test's own pre-run git status --porcelain --ignored --untracked-files=all listing (files inside a nested repo must lie under a listed nested root), each is untracked or ignored, and each is under .dev or .superclaude or in the run's skip list.
- test_register_dropped_refuses_a_saved_a_tracked_or_a_foreign_path, test_dropped_paths_never_reach_git_restore and test_all_dropped_worktree_is_cleared_and_removed (every candidate dropped or skipped, nothing kept, the worktree is cleared and removed) pass; a retire test with SAVE_MAX_FILES lowered by monkeypatch (--skip comes in Task 13) shows the worktree removed, the xargs stdin paths equal digests plus dropped, and an edit to a dropped file during on_close does not keep the worktree while an edit to a saved file does; the same test also shows a not-saved gate log under .dev/issues is gone after retire (R2:F4; the skipped file is checked in Task 13).
- test_unsafe_dropped_paths_are_left_in_place_and_keep_the_worktree: an untracked file with a newline in its name among 300 dropped files, the save succeeds and the worktree is kept with the could not be cleared message (the test builds the facts for a fifo and a symlink pointing outside directly, because git status does not list a fifo).
- The existing tests/worktree_cleanup/test_removal.py tests (including lines 200 to 204, 392 to 394, 345 to 360 and 559 to 573) pass unchanged.

AC ids (in source order):
T11.AC1: tests/worktree_cleanup/test_safety.py's Spy (lines 54 to 59) is rewritten with an independent oracle in test_clean_paths_are_saved_or_dropped_and_never_other: the dropped set is the git clean stdin paths minus the union of all saved-paths.txt files; assert the dropped paths are disjoint from saved-paths.txt, each is in the test's own pre-run git status --porcelain --ignored --untracked-files=all listing (files inside a nested repo must lie under a listed nested root), each is untracked or ignored, and each is under .dev or .superclaude or in the run's skip list.
T11.AC2: test_register_dropped_refuses_a_saved_a_tracked_or_a_foreign_path, test_dropped_paths_never_reach_git_restore and test_all_dropped_worktree_is_cleared_and_removed (every candidate dropped or skipped, nothing kept, the worktree is cleared and removed) pass; a retire test with SAVE_MAX_FILES lowered by monkeypatch (--skip comes in Task 13) shows the worktree removed, the xargs stdin paths equal digests plus dropped, and an edit to a dropped file during on_close does not keep the worktree while an edit to a saved file does; the same test also shows a not-saved gate log under .dev/issues is gone after retire (R2:F4; the skipped file is checked in Task 13).
T11.AC3: test_unsafe_dropped_paths_are_left_in_place_and_keep_the_worktree: an untracked file with a newline in its name among 300 dropped files, the save succeeds and the worktree is kept with the could not be cleared message (the test builds the facts for a fifo and a symlink pointing outside directly, because git status does not list a fifo).
T11.AC4: The existing tests/worktree_cleanup/test_removal.py tests (including lines 200 to 204, 392 to 394, 345 to 360 and 559 to 573) pass unchanged.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: 6059aa52cb6b39bb1509215d1678c1553ffbd8f5
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 79a7c8719..d38421f50 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -441,6 +441,9 @@ class Runner:
     landed_paths: tuple[str, ...] = field(default_factory=default_landed_paths)
     # Paths saved and verified in the evidence repo, per worktree folder (real path).
     saved_paths: dict[str, set[str]] = field(default_factory=dict)
+    # Paths left out of a verified save (over the limit, skipped or not saved), per worktree
+    # folder (real path). git clean may take them; git restore and every other check may not.
+    dropped_paths: dict[str, set[str]] = field(default_factory=dict)
     # Worktree selectors whose Orca terminals may be closed (every other rule passed
     # and the save is verified).
     close_authorized: set[str] = field(default_factory=set)
@@ -459,6 +462,15 @@ class Runner:
     def register_saved(self, worktree: str, paths: list[str]) -> None:
         self.saved_paths.setdefault(os.path.realpath(worktree), set()).update(paths)
 
+    def register_dropped(self, worktree: str, paths: Sequence[str]) -> None:
+        """Let ``git clean`` take ``paths``: the dropped set a verified save built from its
+        own candidates (``ArchiveResult.dropped``). A path that is also saved is refused."""
+        real = os.path.realpath(worktree)
+        both = sorted(set(paths) & self.saved_paths.get(real, set()))
+        if both:
+            raise RefusedCommand(f"a dropped path is also in the saved list: {both[0]}")
+        self.dropped_paths.setdefault(real, set()).update(paths)
+
     def register_worktree(self, folder: str) -> None:
         self.worktrees.add(os.path.realpath(folder))
 
@@ -844,14 +856,17 @@ class Runner:
             )
         if cwd is None or stdin is None:
             raise RefusedCommand("git clean needs a worktree folder and a path list")
-        allowed = self.saved_paths.get(os.path.realpath(cwd), set())
+        real = os.path.realpath(cwd)
+        allowed = self.saved_paths.get(real, set()) | self.dropped_paths.get(
+            real, set()
+        )
         paths = [p for p in stdin.decode("utf-8", "surrogateescape").split("\0") if p]
         if not paths:
             raise RefusedCommand("git clean with no paths")
         outside = [p for p in paths if p not in allowed]
         if outside:
             raise RefusedCommand(
-                f"git clean refused for a path not in the saved list: {outside[0]}"
+                f"git clean refused for a path not in the saved or dropped list: {outside[0]}"
             )
 
     # -- running ---------------------------------------------------------------
@@ -2653,6 +2668,9 @@ class ArchiveResult:
     # worktree-relative files left out of the save (over the limit, skipped or not saved),
     # each a regular file or a symlink that passed dropped_path_ok; never read or scanned
     dropped: frozenset[str] = frozenset()
+    # files left out of the save that failed dropped_path_ok: never cleared, so the removal
+    # keeps the worktree and names them
+    left_in_place: frozenset[str] = frozenset()
 
 
 def _fail(why: str, scratch: str = "") -> ArchiveResult:
@@ -4284,8 +4302,11 @@ def archive_worktree(
     }
     leave -= {*untracked, *ignored}
     dropped = frozenset(p for p in leave if dropped_path_ok(worktree, p))
+    left = frozenset(leave - dropped)  # never cleared: the removal keeps the worktree
     if not kept and reason is None:
-        return ArchiveResult(True, verified="nothing to save", dropped=dropped)
+        return ArchiveResult(
+            True, verified="nothing to save", dropped=dropped, left_in_place=left
+        )
     # (6) from here on only the kept files are checked, read and scanned
     problem = check_save_paths(worktree, [u.path for u in kept])
     if problem:
@@ -4400,7 +4421,7 @@ def archive_worktree(
             bundle_digest=same[-1][1].get("bundle", "") if same else "",
             tracked_paths=work.paths, tip=work.tip, objects_digest=work.objects_digest,
         )  # fmt: skip
-    extra["dropped"] = dropped
+    extra.update(dropped=dropped, left_in_place=left)
     if reused and not todo_untracked and not todo_ignored:
         n = _count_files(os.path.join(evidence_dir, reused[0]))
         return ArchiveResult(
@@ -4651,6 +4672,7 @@ def remove_worktree(
 
     # 1. save
     verified, digests = "", {}
+    dropped: frozenset[str] = frozenset()  # cleared with the saved files, never hashed
     saved: ArchiveResult | None = None
     local_before: int | None = None
     if reason is not None or _has_dev_files(facts.state):
@@ -4664,7 +4686,8 @@ def remove_worktree(
         if not saved.ok:
             return RemovalResult("failed", saved.reason, tuple(steps))
         runner.register_saved(wt.path, sorted(saved.saved_paths))
-        verified, digests = saved.verified, saved.digests
+        runner.register_dropped(wt.path, sorted(saved.dropped))
+        verified, digests, dropped = saved.verified, saved.digests, saved.dropped
         steps.append(f"saved: {verified}")
         if (
             reason is not None
@@ -4863,9 +4886,16 @@ def remove_worktree(
         )
 
     try:
-        # 4. clear exactly the saved files
-        if digests:
-            paths = sorted(digests)
+        # a left-out file that failed dropped_path_ok is never cleared: keep the worktree
+        left = sorted(saved.left_in_place) if saved is not None else []
+        if left:
+            return failed_after_restore(
+                f"{len(left)} files could not be cleared: "
+                + ", ".join(p if p.isprintable() else repr(p) for p in left[:3])
+            )
+        # 4. clear exactly the saved files and the files left out of the save
+        if digests or dropped:
+            paths = sorted(digests) + sorted(dropped)
             stdin = b"".join(
                 p.encode("utf-8", "surrogateescape") + b"\0" for p in paths
             )
@@ -4878,7 +4908,10 @@ def remove_worktree(
                 return failed_after_restore(
                     f"clearing the saved files failed: {_refusal_text(cleared.stderr)}"
                 )
-            steps.append(f"cleared {len(paths)} saved files")
+            steps.append(
+                f"cleared {len(digests)} saved files"
+                + (f" and {len(dropped)} files left out of the save" if dropped else "")
+            )
 
         # 5. remove the worktree
         if orca is not None:
diff --git a/tests/worktree_cleanup/test_safety.py b/tests/worktree_cleanup/test_safety.py
index c0b3a7530..e179cbbed 100644
--- a/tests/worktree_cleanup/test_safety.py
+++ b/tests/worktree_cleanup/test_safety.py
@@ -31,6 +31,27 @@ WORDS = re.compile(
 )
 
 
+def status_listing(worktree):
+    """The test's own view of a worktree, taken before a run and never from the script:
+    path -> two-letter status, and the nested repository roots git lists as one entry."""
+    out = git_in(
+        worktree, "status", "--porcelain", "-z", "--ignored", "--untracked-files=all"
+    )
+    entries, fields = {}, out.split("\0")
+    while fields:
+        item = fields.pop(0)
+        if not item:
+            continue
+        code, path = item[:2], item[3:]
+        if code[0] in "RC":
+            fields.pop(0)  # a rename or copy carries its old path in the next field
+        entries[path] = code
+    nested = {
+        p for p in entries if p.endswith("/") and os.path.exists(os.path.join(worktree, p, ".git"))
+    }  # fmt: skip
+    return entries, nested
+
+
 @pytest.fixture
 def spy_cls(runner_cls):
     """A recording runner that checks the preconditions of the clear and of the terminal close."""
@@ -40,6 +61,10 @@ def spy_cls(runner_cls):
         ready: frozenset[str] = (
             frozenset()
         )  # worktrees every rule passed for, from the dry run
+        # real worktree path -> status_listing taken by the test right before the run
+        listing: dict | None = None
+        skips: tuple[str, ...] = ()  # the run's --skip paths
+        cleared: list | None = None  # (worktree, dropped paths) of every clear
 
         def _saved_lists(self):
             names = git_in(
@@ -51,12 +76,46 @@ def spy_cls(runner_cls):
                 if n.endswith("/saved-paths.txt")
             ]
 
+        def check_clean(self, cwd, wanted):
+            """The independent oracle: what git clean takes is saved or dropped, nothing else.
+
+            The dropped paths are the clean paths minus every saved-paths.txt; each must be
+            in the pre-run listing (a file in a nested repository under a listed nested
+            root), untracked or ignored, and under .dev or .superclaude or a --skip path.
+            """
+            lists = self._saved_lists()
+            saved = set().union(*lists)
+            dropped = wanted - saved
+            kept = wanted & saved
+            assert not kept or kept in lists, (
+                "git clean was issued before a verified save listed exactly these paths"
+            )
+            assert not dropped & saved, "a dropped path is also in saved-paths.txt"
+            if dropped:
+                assert (self.listing or {}).get(os.path.realpath(cwd)), (
+                    "a path that was not saved is cleared, with no listing taken before the run"
+                )
+                entries, nested = self.listing[os.path.realpath(cwd)]
+            for p in sorted(dropped):
+                root = next((r for r in nested if p.startswith(r)), None)
+                code = entries.get(p) if root is None else entries[root]
+                assert code is not None, (
+                    f"a cleared path is not in the pre-run listing: {p!r}"
+                )
+                assert code in ("??", "!!"), (
+                    f"a cleared path is not untracked or ignored: {p!r}"
+                )
+                under = Path(p).parts[0] in (".dev", ".superclaude") or any(
+                    p == s or p.startswith(s.rstrip("/") + "/") for s in self.skips
+                )
+                assert under, f"a cleared path is outside .dev and .superclaude: {p!r}"
+            if self.cleared is not None:
+                self.cleared.append((os.path.realpath(cwd), dropped))
+
         def _execute(self, argv, cwd, stdin):
             if self.bare is not None and argv[:2] == ["xargs", "-0"]:
-                wanted = {p for p in (stdin or b"").decode().split("\0") if p}
-                assert wanted in self._saved_lists(), (
-                    "git clean was issued before a verified save listed exactly these paths"
-                )
+                raw = (stdin or b"").decode("utf-8", "surrogateescape")
+                self.check_clean(cwd, {p for p in raw.split("\0") if p})
             if self.bare is not None and argv[:3] == ["orca", "terminal", "close"]:
                 name = argv[4].removeprefix("id:id-")
                 assert name in self.ready, (
@@ -293,6 +352,54 @@ def test_every_gh_call_names_its_repo(recorded):
         )
 
 
+def test_clean_paths_are_saved_or_dropped_and_never_other(
+    wc, spy_cls, throwaway_repo, evidence_bare, tmp_path, capsys, monkeypatch
+):
+    world = World(wc, spy_cls, throwaway_repo, evidence_bare, tmp_path)
+    spy = world.runner
+    spy.bare, spy.cleared = evidence_bare, []
+    path = world.add("done")
+    for i in range(4):
+        write(path / ".dev" / "out" / f"f{i}.bin", "x\n")
+    write(path / ".dev" / "issues" / "12" / "gate-a.log", "gate\n")
+    write(path / ".dev" / "local" / "run.log", "ignored\n")
+    write(path / ".superclaude" / "memory" / "n.bin", "a note\n")
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
+    spy.listing = {os.path.realpath(path): status_listing(path)}
+    assert world.run("retire", "done", "--apply") == 0, capsys.readouterr().out
+    assert not path.exists()
+    # the oracle ran on a clear that took dropped files of every kind
+    [(_where, dropped)] = spy.cleared
+    assert {
+        ".dev/issues/12/gate-a.log",
+        ".dev/local/run.log",
+        ".dev/out/f3.bin",
+    } <= dropped
+    assert ".superclaude/memory/n.bin" in dropped
+
+    # the oracle itself refuses a tracked, an unlisted, an outside and a nested stray path
+    other = throwaway_repo.add_worktree("other")
+    write(other / ".dev" / "out" / "a.bin")
+    write(other / "loose.txt")
+    nested = other / ".dev" / "nest"
+    nested.mkdir(parents=True)
+    git_in(nested, "init", "-q", "-b", "main")
+    write(nested / "in.txt")
+    spy.listing = {os.path.realpath(other): status_listing(other)}
+    assert ".dev/nest/" in spy.listing[os.path.realpath(other)][1]
+    spy.check_clean(
+        str(other), {".dev/out/a.bin", ".dev/nest/in.txt", ".dev/nest/.git/HEAD"}
+    )
+    for bad in ("README.md", ".dev/out/new.bin", "loose.txt"):
+        with pytest.raises(AssertionError):
+            spy.check_clean(str(other), {".dev/out/a.bin", bad})
+    spy.skips = ("loose.txt",)  # a person's --skip path outside .dev may be cleared
+    spy.check_clean(str(other), {"loose.txt"})
+    spy.listing = None
+    with pytest.raises(AssertionError, match="no listing"):
+        spy.check_clean(str(other), {".dev/out/a.bin"})
+
+
 # -- outputs and credentials ------------------------------------------------------------------------------
 
 
diff --git a/tests/worktree_cleanup/test_save_limit.py b/tests/worktree_cleanup/test_save_limit.py
index 2978b008b..6ccaf9850 100644
--- a/tests/worktree_cleanup/test_save_limit.py
+++ b/tests/worktree_cleanup/test_save_limit.py
@@ -7,12 +7,14 @@ test_archive.py does.
 
 from __future__ import annotations
 
+import dataclasses
 import os
 import random
 from pathlib import Path
 
 import pytest
 
+from .conftest import git_in
 from .test_archive import (
     BASE,
     Case,
@@ -23,6 +25,9 @@ from .test_archive import (
     token_like,
 )
 from .test_facts import write
+from .test_pipeline import open_terminals
+from .test_removal import Setup, unshared_work
+from .test_verbs import World
 
 
 def unit(wc, path, files=1, size=10, nested=False):
@@ -564,3 +569,164 @@ def test_a_nested_folder_that_cannot_be_listed_ranks_last_and_is_never_cleared(
     assert res.ok, res.reason
     assert res.saved_paths == {".dev/local/run.log", ".dev/tasks/a b.md"}
     assert not any(p.startswith(".dev/nested") for p in res.dropped)
+
+
+# --- the clear at retire (Task 11): dropped paths are registered apart and cleared --------
+
+CLEAN = ["xargs", "-0", "git", "clean", "-f", "-x", "--"]
+
+
+@pytest.fixture
+def removal(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
+    return Setup(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)
+
+
+def clears(runner):
+    return [c for c in runner.commands if c.argv[:2] == ["xargs", "-0"]]
+
+
+def test_register_dropped_refuses_a_saved_a_tracked_or_a_foreign_path(
+    wc, save_case, monkeypatch
+):
+    c = save_case
+    wt, runner = str(c.path), c.runner
+    runner.register_saved(wt, [".dev/tasks/a b.md"])
+    with pytest.raises(wc.RefusedCommand, match="also in the saved list"):
+        runner.register_dropped(wt, [".dev/local/run.log", ".dev/tasks/a b.md"])
+    assert runner.dropped_paths == {}  # nothing of a refused call is registered
+    runner.register_dropped(wt, [".dev/local/run.log"])
+    runner.check_allowed(
+        CLEAN, cwd=wt, stdin=b".dev/local/run.log\0.dev/tasks/a b.md\0"
+    )
+    # a tracked path is never a candidate: the save never drops it, and the clean refuses it
+    (c.path / "README.md").write_text("edited\n", encoding="utf-8")
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 0)
+    res = archive(c)
+    assert res.ok and res.dropped == {".dev/local/run.log", ".dev/tasks/a b.md"}
+    with pytest.raises(wc.RefusedCommand, match="saved or dropped list: README.md"):
+        runner.check_allowed(CLEAN, cwd=wt, stdin=b"README.md\0")
+    # a foreign path: dropped in another worktree, refused in this one
+    other = c.repo.add_worktree("other")
+    write(other / ".dev" / "x.bin")
+    runner.register_dropped(str(other), [".dev/x.bin"])
+    runner.check_allowed(CLEAN, cwd=str(other), stdin=b".dev/x.bin\0")
+    with pytest.raises(wc.RefusedCommand, match="saved or dropped list: .dev/x.bin"):
+        runner.check_allowed(CLEAN, cwd=wt, stdin=b".dev/x.bin\0")
+
+
+def test_dropped_paths_never_reach_git_restore(wc, removal, monkeypatch):
+    wt, runner = str(removal.case.path), removal.runner
+    runner.register_worktree(wt)
+    runner.register_dropped(wt, [".dev/local/run.log"])
+    restore = ["git", "restore", "--staged", "--worktree", "--", ".dev/local/run.log"]
+    with pytest.raises(wc.RefusedCommand, match="not in the saved list"):
+        runner.check_allowed(restore, cwd=wt)
+    runner.check_allowed(CLEAN, cwd=wt, stdin=b".dev/local/run.log\0")
+    # a removal under --as with dropped files: the restore names tracked paths only
+    unshared_work(removal)
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 1)
+    done = removal.remove_as()
+    assert done.status == "removed", done.reason
+    dropped = runner.dropped_paths[os.path.realpath(wt)]
+    assert {".dev/local/run.log", ".superclaude/memory/note.md"} <= dropped
+    restores = [c.argv for c in runner.commands if c.argv[:2] == ["git", "restore"]]
+    assert restores and not {p for argv in restores for p in argv} & dropped
+
+
+def test_all_dropped_worktree_is_cleared_and_removed(wc, removal, monkeypatch):
+    path = removal.case.path
+    write(path / ".dev" / "issues" / "12" / "gate-a.log", "gate\n")
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 0)  # nothing is kept
+    done = removal.remove()
+    assert done.status == "removed", done.reason
+    assert not path.exists()
+    [clear] = clears(removal.runner)
+    assert clear.stdin_paths == 3
+    assert "cleared 0 saved files and 3 files left out of the save" in done.steps
+
+
+def test_retire_clears_saved_and_dropped_files_and_only_a_saved_edit_keeps_it(
+    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path, capsys, monkeypatch
+):
+    world = World(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)
+    seen, execute = [], world.runner._execute
+
+    def spy(argv, cwd, stdin):
+        if argv[:2] == ["xargs", "-0"]:
+            seen.append([p for p in stdin.decode().split("\0") if p])
+        return execute(argv, cwd, stdin)
+
+    world.runner._execute = spy
+
+    def fill(path):
+        for i in range(3):
+            write(path / ".dev" / "out" / f"f{i}.bin", "x\n")
+        write(path / ".dev" / "issues" / "12" / "gate-a.log", "gate\n")
+
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
+    done = world.add("done")
+    fill(done)
+    # an edit to a dropped file while the terminals close is not a change
+    open_terminals(
+        wc, world, "done", count=1,
+        on_close=lambda: (done / ".dev" / "out" / "f2.bin").write_text("edited\n"),
+    )  # fmt: skip
+    assert world.run("retire", "done", "--apply") == 0, capsys.readouterr().out
+    assert not done.exists()
+    names = git_in(evidence_bare, "ls-tree", "-r", "--name-only", "main").splitlines()
+    [listed] = [n for n in names if n.endswith("/saved-paths.txt")]
+    saved = git_in(evidence_bare, "show", f"main:{listed}").splitlines()
+    assert sorted(saved) == [".dev/out/f0.bin", ".dev/tasks/note.md"]
+    dropped = [".dev/issues/12/gate-a.log", ".dev/out/f1.bin", ".dev/out/f2.bin"]
+    # the saved files, then the dropped ones; the not-saved gate log is among them
+    assert seen == [sorted(saved) + dropped]
+    # an edit to a saved file while the terminals close keeps the worktree
+    kept = world.add("kept")
+    fill(kept)
+    open_terminals(
+        wc, world, "kept", count=1,
+        on_close=lambda: (kept / ".dev" / "tasks" / "note.md").write_text("edited\n"),
+    )  # fmt: skip
+    capsys.readouterr()
+    world.run("retire", "kept", "--apply")
+    assert "changed since the terminals were closed" in capsys.readouterr().out
+    assert kept.exists() and (kept / ".dev" / "out" / "f2.bin").exists()
+    assert len(seen) == 1 and not clears(world.runner)
+
+
+def test_unsafe_dropped_paths_are_left_in_place_and_keep_the_worktree(
+    wc, removal, monkeypatch
+):
+    path = removal.case.path
+    odd = ".dev/out/deep/x/bad\nname.bin"
+    fifo, link = ".dev/out/deep/x/fifo", ".dev/out/deep/x/link"
+    write(path / odd, "x" * 99 + "\n")
+    for i in range(301):
+        write(path / ".dev" / "out" / f"f{i:03}.bin", "x\n")
+    os.mkfifo(path / fifo)
+    outside = removal.tmp / "outside.txt"
+    write(outside)
+    os.symlink(outside, path / link)
+    gather = wc.gather_facts
+
+    # git status never lists a fifo, so the facts that name it are built here
+    def with_special_files(*args, **kwargs):
+        facts = gather(*args, **kwargs)
+        if facts.state is None:
+            return facts
+        extra = sorted({*facts.state.untracked_dev, fifo, link})
+        state = dataclasses.replace(facts.state, untracked_dev=extra)
+        return dataclasses.replace(facts, state=state)
+
+    monkeypatch.setattr(wc, "gather_facts", with_special_files)
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
+    done = removal.remove()
+    assert done.status == "failed"
+    assert done.reason == f"3 files could not be cleared: {odd!r}, {fifo}, {link}"
+    assert done.verified.startswith("VERIFIED ")  # the save itself succeeded
+    assert path.exists() and (path / odd).exists() and (path / fifo).exists()
+    assert (path / ".dev" / "out" / "f300.bin").exists()
+    assert not clears(removal.runner)
+    assert not any(
+        "worktree" in c.argv and "remove" in c.argv for c in removal.runner.commands
+    )

Codegraph context
index_state: fresh
checked_at: 2026-12-21T21:34:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1342
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1342
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the dependents of changed symbols were not listed beyond the diff.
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
