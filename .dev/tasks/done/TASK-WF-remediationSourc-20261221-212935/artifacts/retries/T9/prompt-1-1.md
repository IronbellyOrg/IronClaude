7835702623ae23f11b5121ff8061996a28e166b3
Review one task for spec compliance.

Task brief: 
## Task 9: Add the pure helpers for not-saved names, skip matching and the drop ranking

Edit scripts/worktree_cleanup.py. Add module constants SAVE_MAX_FILES = 200 (next to ARCHIVE_PART_BYTES, line 74, with the comment that a test can lower it) and NOT_SAVED_NAME_GLOBS = ("gate-*.log", "gate-*.txt"). Add pure functions with no file reads except lstat: not_saved_name(path) true only for a path of exactly the form .dev/issues/<digits>/<name> whose name matches a glob; normalize_skips(values) that refuses (raises ValueError with a message that names the value) an empty value, ".", "./", a leading slash, any ".." part, a backslash, a NUL or a newline, and returns canonical posix paths; skip_matches(path, skips) true on an exact path or a whole path-component prefix (".dev/troubleshoot" must not match ".dev/troubleshoot-keys/x"); split_for_limit(units, limit) returning (kept, dropped) where a unit is a plain file or a whole nested git folder and weighs its file count, a nested git folder counting all its files including its .git files, so one unit over the limit is dropped whole (R2:F6), ranked by class (reports, results and summaries with extension .md .txt .json .yaml .patch and size under 1 MiB first), then shallower depth, then smaller size, then name, where any unit outside .dev and .superclaude is always kept and, if the always-kept units alone exceed the limit, the function reports an overflow instead of dropping; and dropped_path_ok(worktree, rel) applying the lexical checks of check_save_paths (lines 2558 to 2565: not empty, no newline, no NUL, not absolute, no .. part) and the real-path-inside-the-worktree tests (lines 2569, 2573, 2578) plus an lstat that says regular file or symlink. The ranking is a pure function of the candidates, their lstat sizes and nested listings, the limit and the skip list, with no coverage term.

Acceptance criteria:
- A new file tests/worktree_cleanup/test_save_limit.py tests each function: not_saved_name matches .dev/issues/12/gate-a.log and gate-b.txt and does not match .dev/issues/12/sub/gate-a.log, .dev/tasks/x/gate-lint-result.txt, gate-x.txt outside .dev or .dev/issues/ab/gate-a.log; normalize_skips accepts and canonicalizes valid values and refuses each bad value listed above; skip_matches respects component boundaries; split_for_limit returns all kept at exactly L, exactly L kept and the lowest ranked dropped at L plus 1, is deterministic, keeps a nested unit whole, weighs it by its file count including its .git files and drops one nested unit over the limit whole (R2:F6), always keeps outside-.dev units and reports overflow when they alone exceed the limit; dropped_path_ok rejects a newline name, an absolute path, a .. part, a symlink target outside, a fifo and a plain folder and accepts a regular file and a symlink inside.
- test_the_drop_set_is_a_pure_function_of_candidates_their_sizes_the_limit_and_the_skip_list runs split_for_limit twice with shuffled input and gets the same result.
- tests/worktree_cleanup/test_runner.py's no .remove( and no literal guards still pass.

AC ids (in source order):
T9.AC1: A new file tests/worktree_cleanup/test_save_limit.py tests each function: not_saved_name matches .dev/issues/12/gate-a.log and gate-b.txt and does not match .dev/issues/12/sub/gate-a.log, .dev/tasks/x/gate-lint-result.txt, gate-x.txt outside .dev or .dev/issues/ab/gate-a.log; normalize_skips accepts and canonicalizes valid values and refuses each bad value listed above; skip_matches respects component boundaries; split_for_limit returns all kept at exactly L, exactly L kept and the lowest ranked dropped at L plus 1, is deterministic, keeps a nested unit whole, weighs it by its file count including its .git files and drops one nested unit over the limit whole (R2:F6), always keeps outside-.dev units and reports overflow when they alone exceed the limit; dropped_path_ok rejects a newline name, an absolute path, a .. part, a symlink target outside, a fifo and a plain folder and accepts a regular file and a symlink inside.
T9.AC2: test_the_drop_set_is_a_pure_function_of_candidates_their_sizes_the_limit_and_the_skip_list runs split_for_limit twice with shuffled input and gets the same result.
T9.AC3: tests/worktree_cleanup/test_runner.py's no .remove( and no literal guards still pass.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: 7835702623ae23f11b5121ff8061996a28e166b3
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index e052135a6..2c8c90e5d 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -42,6 +42,7 @@ from __future__ import annotations
 
 import argparse
 import dataclasses
+import fnmatch
 import functools
 import hashlib
 import json
@@ -60,7 +61,7 @@ from collections.abc import Callable, Iterator, Mapping, Sequence
 from dataclasses import dataclass, field
 from datetime import datetime, timezone
 from pathlib import Path, PurePosixPath
-from typing import Any
+from typing import Any, NamedTuple
 
 # --- constants -------------------------------------------------------------
 
@@ -73,6 +74,13 @@ DEFAULT_OUT = "~/.local/state/worktree-cleanup"
 # A module constant so a test can lower it.
 ARCHIVE_PART_BYTES = 85 * 1024 * 1024
 
+# A save never writes more than this many files per package (issue 1342, item 6). A module
+# constant so a test can lower it.
+SAVE_MAX_FILES = 200
+
+# Names under .dev/issues/<digits>/ that are never saved (gate output, deleted at retire).
+NOT_SAVED_NAME_GLOBS = ("gate-*.log", "gate-*.txt")
+
 OWNERS = ("ironbellyorg", "ironbellygroup")
 
 # Second guard: infrastructure and port folders are never touched, even if git lists them.
@@ -2848,6 +2856,140 @@ def expand_nested(worktree: str, rels: Sequence[str]) -> tuple[list[str], list[s
     return out, sorted(set(nested))
 
 
+# --- the save limit (issue 1342, item 6): pure helpers, no file reads except lstat ------
+
+_NOT_SAVED_PATH_RE = re.compile(r"\.dev/issues/[0-9]+/([^/]+)")
+# Reports, results and summaries rank first when they are small.
+_SUMMARY_SUFFIXES = (".md", ".txt", ".json", ".yaml", ".patch")
+_SUMMARY_MAX_BYTES = 1024 * 1024
+# Only paths under these folders may be dropped by the limit; anything else is always kept.
+_DROPPABLE_TOPS = (".dev", ".superclaude")
+
+
+def not_saved_name(path: str) -> bool:
+    """True for ``.dev/issues/<digits>/<name>`` where the name matches NOT_SAVED_NAME_GLOBS."""
+    m = _NOT_SAVED_PATH_RE.fullmatch(path)
+    return m is not None and any(
+        fnmatch.fnmatchcase(m.group(1), g) for g in NOT_SAVED_NAME_GLOBS
+    )
+
+
+def normalize_skips(values: Sequence[str]) -> list[str]:
+    """Canonical posix form of each ``--skip`` value; ValueError (naming it) for a bad one."""
+    out: list[str] = []
+    for value in values:
+        canon = PurePosixPath(value).as_posix().rstrip("/") if value else ""
+        if (
+            canon in ("", ".")
+            or value.startswith("/")
+            or ".." in PurePosixPath(value).parts
+            or "\\" in value
+            or "\0" in value
+            or "\n" in value
+        ):
+            raise ValueError(f"unusable --skip value {value!r}")
+        out.append(canon)
+    return out
+
+
+def skip_matches(path: str, skips: Sequence[str]) -> bool:
+    """True when ``path`` is a skip or lies under one (whole path components only)."""
+    return any(path == s or path.startswith(s + "/") for s in skips)
+
+
+@dataclass(frozen=True)
+class SaveUnit:
+    """One thing the limit keeps or drops whole: a file, or a nested git folder.
+
+    ``files`` is its weight (a nested git folder counts every file under it, its ``.git``
+    files included) and ``size`` the sum of the lstat sizes.
+    """
+
+    path: str
+    files: int = 1
+    size: int = 0
+    nested: bool = False
+
+
+class SplitResult(NamedTuple):
+    """The units kept, the units dropped, and ``overflow``: the file count of the units that
+    can never be dropped when they alone exceed the limit (0 otherwise)."""
+
+    kept: list[SaveUnit]
+    dropped: list[SaveUnit]
+    overflow: int = 0
+
+
+def _rank(unit: SaveUnit) -> tuple[int, int, int, str]:
+    summary = (
+        not unit.nested
+        and PurePosixPath(unit.path).suffix.lower() in _SUMMARY_SUFFIXES
+        and unit.size < _SUMMARY_MAX_BYTES
+    )
+    return (
+        0 if summary else 1,
+        len(PurePosixPath(unit.path).parts),
+        unit.size,
+        unit.path,
+    )
+
+
+def split_for_limit(units: Sequence[SaveUnit], limit: int) -> SplitResult:
+    """Keep at most ``limit`` files, critical evidence and summaries first.
+
+    Order: class (small summaries first), shallower, smaller, name; a unit that does not fit
+    is dropped whole and the next one is tried. Units outside ``.dev`` and ``.superclaude``
+    are always kept and use up the limit first; if they alone exceed it nothing is dropped
+    and ``overflow`` says how many files they hold. A pure function of its arguments.
+    """
+    fixed: list[SaveUnit] = []
+    free: list[SaveUnit] = []
+    for u in units:
+        top = PurePosixPath(u.path).parts[0]
+        (free if top in _DROPPABLE_TOPS else fixed).append(u)
+    used = sum(u.files for u in fixed)
+    if used > limit:
+        return SplitResult(sorted(units, key=lambda u: u.path), [], used)
+    kept, dropped = list(fixed), []
+    for u in sorted(free, key=_rank):
+        if used + u.files <= limit:
+            kept.append(u)
+            used += u.files
+        else:
+            dropped.append(u)
+    return SplitResult(
+        sorted(kept, key=lambda u: u.path), sorted(dropped, key=lambda u: u.path)
+    )
+
+
+def dropped_path_ok(worktree: str, rel: str) -> bool:
+    """True when ``rel`` may be registered for ``git clean``: a regular file or a symlink.
+
+    Same lexical checks as ``check_save_paths``, the real path of a regular file must be
+    inside the worktree, and so must the folder a symlink sits in and the target it names
+    (fail closed). A fifo, socket, device, plain folder or vanished path is not ok.
+    """
+    if (
+        not rel
+        or "\n" in rel
+        or "\0" in rel
+        or rel.startswith("/")
+        or ".." in PurePosixPath(rel).parts
+    ):
+        return False
+    full = os.path.join(worktree, rel)
+    top = os.path.realpath(worktree)
+    try:
+        mode = os.lstat(full).st_mode
+    except OSError:
+        return False
+    if stat.S_ISLNK(mode):
+        return _inside_top(
+            os.path.realpath(os.path.dirname(full)), top
+        ) and _inside_top(os.path.realpath(full), top)
+    return stat.S_ISREG(mode) and os.path.realpath(full).startswith(top + os.sep)
+
+
 def _display(folder: str, worktree: str | None) -> str:
     if worktree is None:
         return folder
diff --git a/tests/worktree_cleanup/test_save_limit.py b/tests/worktree_cleanup/test_save_limit.py
new file mode 100644
index 000000000..941fdf9c1
--- /dev/null
+++ b/tests/worktree_cleanup/test_save_limit.py
@@ -0,0 +1,272 @@
+"""Issue 1342: the pure helpers of the save limit (not-saved names, skips, the drop ranking).
+
+No git and no fixture: plain files in tmp_path only. Task 10 and later wire these into the
+save path and test that there.
+"""
+
+from __future__ import annotations
+
+import os
+import random
+
+import pytest
+
+
+def unit(wc, path, files=1, size=10, nested=False):
+    return wc.SaveUnit(path, files, size, nested)
+
+
+def names(units):
+    return [u.path for u in units]
+
+
+# --- not_saved_name ---------------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "path", [".dev/issues/12/gate-a.log", ".dev/issues/12/gate-b.txt"]
+)
+def test_not_saved_name_matches_gate_logs_in_an_issue_folder(wc, path):
+    assert wc.not_saved_name(path)
+
+
+@pytest.mark.parametrize(
+    "path",
+    [
+        ".dev/issues/12/sub/gate-a.log",
+        ".dev/tasks/x/gate-lint-result.txt",
+        "gate-x.txt",
+        "docs/gate-x.txt",
+        ".dev/issues/ab/gate-a.log",
+        ".dev/issues/12/gate-a.md",
+        ".dev/issues/12/pytest-output.txt",
+        ".dev/issues//gate-a.log",
+    ],
+)
+def test_not_saved_name_refuses_every_other_path(wc, path):
+    assert not wc.not_saved_name(path)
+
+
+def test_the_not_saved_glob_list_is_the_two_gate_patterns(wc):
+    assert wc.NOT_SAVED_NAME_GLOBS == ("gate-*.log", "gate-*.txt")
+
+
+# --- normalize_skips --------------------------------------------------------------------
+
+
+def test_normalize_skips_returns_canonical_posix_paths(wc):
+    got = wc.normalize_skips([".dev/troubleshoot/", "./docs/x.md", "a//b", ".dev/x"])
+    assert got == [".dev/troubleshoot", "docs/x.md", "a/b", ".dev/x"]
+    assert wc.normalize_skips([]) == []
+
+
+@pytest.mark.parametrize(
+    "bad",
+    [
+        "",
+        ".",
+        "./",
+        "/",
+        "/etc/x",
+        "..",
+        "../x",
+        ".dev/../README.md",
+        "a\\b",
+        "a\0b",
+        "a\nb",
+    ],
+)
+def test_normalize_skips_refuses_each_bad_value_and_names_it(wc, bad):
+    with pytest.raises(ValueError) as err:
+        wc.normalize_skips(["fine/x", bad])
+    assert repr(bad) in str(err.value)
+
+
+# --- skip_matches -----------------------------------------------------------------------
+
+
+def test_skip_matches_respects_component_boundaries(wc):
+    skips = [".dev/troubleshoot"]
+    assert wc.skip_matches(".dev/troubleshoot", skips)
+    assert wc.skip_matches(".dev/troubleshoot/a/b.md", skips)
+    assert not wc.skip_matches(".dev/troubleshoot-keys/x", skips)
+    assert not wc.skip_matches(".dev/troubleshooting", skips)
+    assert not wc.skip_matches(".dev", skips)
+    assert not wc.skip_matches("x", [])
+    assert wc.skip_matches("docs/x.md", ["a", "docs/x.md"])
+
+
+# --- split_for_limit --------------------------------------------------------------------
+
+
+def dev_files(wc, n, prefix=".dev/out"):
+    return [unit(wc, f"{prefix}/f{i:04}.bin", size=5) for i in range(n)]
+
+
+def test_split_keeps_everything_at_exactly_the_limit(wc):
+    units = dev_files(wc, 5)
+    kept, dropped, overflow = wc.split_for_limit(units, 5)
+    assert (sorted(names(kept)), dropped, overflow) == (sorted(names(units)), [], 0)
+
+
+def test_split_drops_the_lowest_ranked_at_limit_plus_one(wc):
+    units = dev_files(wc, 5) + [unit(wc, ".dev/deep/er/er/er/notes.bin", size=1)]
+    kept, dropped, _ = wc.split_for_limit(units, 5)
+    assert len(kept) == 5
+    assert names(dropped) == [".dev/deep/er/er/er/notes.bin"]
+
+
+def test_split_ranks_small_summaries_then_depth_then_size_then_name(wc):
+    units = [
+        unit(wc, ".dev/a/b/c/deep.md", size=1),
+        unit(wc, ".dev/z.log", size=1),
+        unit(wc, ".dev/big.json", size=2 * 1024 * 1024),
+        unit(wc, ".dev/small.json", size=5),
+        unit(wc, ".dev/b.bin", size=5),
+        unit(wc, ".dev/a.bin", size=5),
+        unit(wc, ".dev/sub/c.bin", size=1),
+    ]
+    # rank: small.json, deep.md (summaries, shallower first), z.log (depth 2, size 1),
+    # then a.bin and b.bin (size 5), sub/c.bin (depth 3), big.json (over 1 MiB: class other)
+    kept, dropped, _ = wc.split_for_limit(units, 3)
+    assert names(kept) == [".dev/a/b/c/deep.md", ".dev/small.json", ".dev/z.log"]
+    assert names(dropped) == [
+        ".dev/a.bin",
+        ".dev/b.bin",
+        ".dev/big.json",
+        ".dev/sub/c.bin",
+    ]
+    kept, dropped, _ = wc.split_for_limit(units, 5)
+    assert ".dev/a.bin" in names(kept) and ".dev/b.bin" in names(kept)
+    assert ".dev/big.json" in names(dropped)
+
+
+def test_the_drop_set_is_a_pure_function_of_candidates_their_sizes_the_limit_and_the_skip_list(
+    wc,
+):
+    units = [
+        unit(wc, f".dev/d{i % 7}/f{i}.{('md', 'bin', 'txt')[i % 3]}", size=i % 11)
+        for i in range(60)
+    ]
+    units += [unit(wc, ".dev/repo", files=9, size=40, nested=True)]
+    first = wc.split_for_limit(units, 25)
+    for seed in range(5):
+        shuffled = list(units)
+        random.Random(seed).shuffle(shuffled)
+        assert wc.split_for_limit(shuffled, 25) == first
+    assert wc.split_for_limit(units, 25) == first
+
+
+def test_split_keeps_a_nested_unit_whole_and_weighs_it_by_its_files(wc):
+    # a nested git folder of 4 files (its .git files included) beside 3 plain files
+    nest = unit(wc, ".dev/out/x/repo", files=4, size=40, nested=True)
+    plain = dev_files(wc, 3)
+    kept, dropped, _ = wc.split_for_limit([nest, *plain], 7)
+    assert names(kept) == sorted([nest.path, *names(plain)]) and dropped == []
+    kept, dropped, _ = wc.split_for_limit([nest, *plain], 6)
+    assert nest in dropped and nest not in kept and len(kept) == 3
+    assert wc.split_for_limit([nest, *plain], 6).dropped == [nest]
+
+
+def test_one_nested_unit_over_the_limit_is_dropped_whole(wc):
+    # R2:F6: a small nested repo whose files plus its .git files exceed the limit
+    nest = unit(wc, ".dev/repo", files=30, size=300, nested=True)
+    kept, dropped, overflow = wc.split_for_limit([nest], 10)
+    assert (kept, dropped, overflow) == ([], [nest], 0)
+
+
+def test_a_nested_unit_ranks_as_other_whatever_its_name_ends_with(wc):
+    nest = unit(wc, ".dev/notes.md", files=1, size=1, nested=True)
+    summary = unit(wc, ".dev/deep/er/x.md", size=1)
+    # as a summary the shallower nest would win; as class other it ranks after the deeper one
+    assert wc.split_for_limit([nest, summary], 1) == ([summary], [nest], 0)
+
+
+def test_a_unit_that_does_not_fit_is_dropped_and_a_smaller_later_one_still_fits(wc):
+    big = unit(wc, ".dev/a/big", files=5, nested=True)
+    small = unit(wc, ".dev/zz.bin")
+    kept, dropped, _ = wc.split_for_limit([big, small], 3)
+    assert (kept, dropped) == ([small], [big])
+
+
+def test_units_outside_dev_are_always_kept_and_use_the_limit_first(wc):
+    outside = [unit(wc, f"docs/x{i}.md") for i in range(3)]
+    dev = dev_files(wc, 4)
+    kept, dropped, overflow = wc.split_for_limit([*outside, *dev], 5)
+    assert overflow == 0
+    assert set(names(outside)) <= set(names(kept))
+    assert len(kept) == 5 and len(dropped) == 2
+    # .superclaude is droppable like .dev
+    kept, dropped, _ = wc.split_for_limit(
+        [unit(wc, "src/a.py"), unit(wc, ".superclaude/a.bin")], 1
+    )
+    assert names(kept) == ["src/a.py"] and names(dropped) == [".superclaude/a.bin"]
+
+
+def test_outside_dev_units_alone_over_the_limit_report_overflow_and_drop_nothing(wc):
+    outside = [unit(wc, f"docs/x{i}.md") for i in range(6)]
+    dev = dev_files(wc, 2)
+    kept, dropped, overflow = wc.split_for_limit([*outside, *dev], 5)
+    assert dropped == [] and overflow == 6
+    assert len(kept) == 8
+
+
+# --- dropped_path_ok --------------------------------------------------------------------
+
+
+def test_dropped_path_ok_accepts_a_regular_file_and_a_symlink_inside(wc, tmp_path):
+    wt = tmp_path / "wt"
+    (wt / ".dev").mkdir(parents=True)
+    (wt / ".dev" / "a.txt").write_text("x")
+    os.symlink("a.txt", wt / ".dev" / "link")
+    os.symlink("missing", wt / ".dev" / "dangling")
+    assert wc.dropped_path_ok(str(wt), ".dev/a.txt")
+    assert wc.dropped_path_ok(str(wt), ".dev/link")
+    assert wc.dropped_path_ok(str(wt), ".dev/dangling")
+
+
+def test_dropped_path_ok_refuses_unusable_names(wc, tmp_path):
+    wt = tmp_path / "wt"
+    wt.mkdir()
+    (wt / "a\nb").write_text("x")
+    (tmp_path / "outside.txt").write_text("x")
+    for rel in [
+        "",
+        "a\nb",
+        "a\0b",
+        str(tmp_path / "outside.txt"),
+        "../outside.txt",
+        ".dev/../x",
+    ]:
+        assert not wc.dropped_path_ok(str(wt), rel), repr(rel)
+
+
+def test_dropped_path_ok_refuses_a_symlink_that_leaves_the_worktree(wc, tmp_path):
+    wt = tmp_path / "wt"
+    (wt / ".dev").mkdir(parents=True)
+    out = tmp_path / "out"
+    out.mkdir()
+    (out / "f.txt").write_text("x")
+    os.symlink(out / "f.txt", wt / ".dev" / "to-file")
+    os.symlink(out, wt / ".dev" / "to-dir")
+    os.symlink(out, wt / "dirlink")
+    (out / "g.txt").write_text("x")
+    assert not wc.dropped_path_ok(str(wt), ".dev/to-file")
+    assert not wc.dropped_path_ok(str(wt), ".dev/to-dir")
+    # a regular file seen through a folder link that points outside
+    assert not wc.dropped_path_ok(str(wt), "dirlink/g.txt")
+
+
+def test_dropped_path_ok_refuses_a_fifo_a_plain_folder_and_a_vanished_path(
+    wc, tmp_path
+):
+    wt = tmp_path / "wt"
+    (wt / ".dev" / "folder").mkdir(parents=True)
+    os.mkfifo(wt / ".dev" / "pipe")
+    assert not wc.dropped_path_ok(str(wt), ".dev/pipe")
+    assert not wc.dropped_path_ok(str(wt), ".dev/folder")
+    assert not wc.dropped_path_ok(str(wt), ".dev/gone")
+
+
+def test_the_default_limit_is_an_int_between_100_and_300(wc):
+    assert isinstance(wc.SAVE_MAX_FILES, int) and 100 <= wc.SAVE_MAX_FILES <= 300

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
