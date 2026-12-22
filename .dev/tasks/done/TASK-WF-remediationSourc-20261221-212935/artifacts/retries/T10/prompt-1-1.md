a5601e5786f0deb7777dcf5dd6623d9aeb70c099
Review one task for spec compliance.

Task brief: 
## Task 10: Restructure archive_worktree so dropped and skipped files never block or reach a scan

Depends on: Task 9

Edit scripts/worktree_cleanup.py archive_worktree (lines 3790 to 4060) and the ArchiveResult dataclass (line 2395 area). Add a defaulted last field dropped: frozenset[str] = frozenset() to ArchiveResult and set it on every successful return including the reuse return at lines 3949 to 3954 (build extra["dropped"] once). Add the parameter skip: Sequence[str] = () as the last parameter of archive_worktree. New order: enumerate candidates (untracked_dev, ignored_dev, and untracked_outside_dev when reason is set); remove not_saved_name paths and skip matches (a skip that matches nothing refuses with saved copy failed and nothing is written; a skip that matches some files of a nested git folder but not all refuses); run expand_nested per candidate (expand_nested(worktree, [rel]), catching OSError per unit: an unlistable unit counts as one file and ranks last, and if it is kept the save refuses as today at lines 3839 to 3840); apply split_for_limit by unit; join the not-saved and skipped paths to the limit's dropped paths as one dropped set (R2:F4); run dropped_path_ok on every path of that set (skipped and not-saved included, so each passes it before git clean) and leave a failing path out of the dropped set; only then run check_save_paths (the calls at lines 3832 and 3842 collapse into calls over the kept set), build stored, digests_now, nested, scanned and run scan_nested_repos and first_secret on the kept set only. Dropped, skipped and not-saved files are never opened, read, hashed or scanned (only lstat for size). An overflow of outside-.dev units refuses with a message that says N files outside .dev exceed the limit and that a person passes --skip for the ones to leave out. Archive and prune callers keep working with no new argument.

Acceptance criteria:
- tests/worktree_cleanup/test_save_limit.py holds test_the_save_keeps_exactly_the_limit_and_drops_the_rest (monkeypatch SAVE_MAX_FILES, L and L plus 1, a 150-file summary folder and a 5000-file output folder keeps the first and drops the second, a nested git folder is kept or dropped whole), test_a_refused_file_among_dropped_or_skipped_files_does_not_block_the_save (a newline name among the dropped files; the same file among kept files still refuses), test_a_secret_in_a_dropped_file_does_not_block_and_in_a_kept_file_blocks, test_untracked_source_outside_dev_is_kept_when_dev_output_is_dropped, test_outside_dev_files_over_the_limit_refuse, test_gate_logs_in_issue_folders_are_not_saved_and_other_gate_files_are, spies on digest_of and first_secret show only kept paths are read, and the default limit is an int between 100 and 300.
- A skip typo, a skip that is a prefix without a slash boundary, two skips with one typo (nothing half applied, clone untouched), a skip of a tracked path and a skip cutting through a nested repo all refuse before any write; a skip plus a token in .dev/local/notes.log still gives possible secret in .dev/local/notes.log; a clean nested folder that is skipped is archived without a scan of it.
- Existing tests/worktree_cleanup/test_archive.py tests pass unchanged (the exact VERIFIED line at lines 119 and 3035 is not changed when nothing is dropped).

AC ids (in source order):
T10.AC1: tests/worktree_cleanup/test_save_limit.py holds test_the_save_keeps_exactly_the_limit_and_drops_the_rest (monkeypatch SAVE_MAX_FILES, L and L plus 1, a 150-file summary folder and a 5000-file output folder keeps the first and drops the second, a nested git folder is kept or dropped whole), test_a_refused_file_among_dropped_or_skipped_files_does_not_block_the_save (a newline name among the dropped files; the same file among kept files still refuses), test_a_secret_in_a_dropped_file_does_not_block_and_in_a_kept_file_blocks, test_untracked_source_outside_dev_is_kept_when_dev_output_is_dropped, test_outside_dev_files_over_the_limit_refuse, test_gate_logs_in_issue_folders_are_not_saved_and_other_gate_files_are, spies on digest_of and first_secret show only kept paths are read, and the default limit is an int between 100 and 300.
T10.AC2: A skip typo, a skip that is a prefix without a slash boundary, two skips with one typo (nothing half applied, clone untouched), a skip of a tracked path and a skip cutting through a nested repo all refuse before any write; a skip plus a token in .dev/local/notes.log still gives possible secret in .dev/local/notes.log; a clean nested folder that is skipped is archived without a scan of it.
T10.AC3: Existing tests/worktree_cleanup/test_archive.py tests pass unchanged (the exact VERIFIED line at lines 119 and 3035 is not changed when nothing is dropped).
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: a5601e5786f0deb7777dcf5dd6623d9aeb70c099
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 2c8c90e5d..79a7c8719 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -2650,6 +2650,9 @@ class ArchiveResult:
     tracked_paths: tuple[str, ...] = ()
     tip: str = ""
     objects_digest: str = ""
+    # worktree-relative files left out of the save (over the limit, skipped or not saved),
+    # each a regular file or a symlink that passed dropped_path_ok; never read or scanned
+    dropped: frozenset[str] = frozenset()
 
 
 def _fail(why: str, scratch: str = "") -> ArchiveResult:
@@ -4166,6 +4169,7 @@ def archive_worktree(
     now: datetime | None = None,
     log: Callable[[str], None] | None = None,
     reason: str | None = None,
+    skip: Sequence[str] = (),
 ) -> ArchiveResult:
     """Save the untracked and ignored ``.dev`` files of a merged worktree and verify the copy.
 
@@ -4177,6 +4181,11 @@ def archive_worktree(
     are saved as patches and the commits on no remote ref as a bundle too (the worktree
     must be registered with ``Runner.register_worktree``), and an earlier folder is reused
     only when its manifest records the same tip, objects digest and patch digests.
+
+    At most ``SAVE_MAX_FILES`` files are kept (``split_for_limit``). The rest, the
+    ``skip`` paths (a person's --skip) and the not-saved gate logs form one dropped set
+    (``ArchiveResult.dropped``): those files are never opened, hashed or scanned, and
+    every check and scan runs on the kept files only.
     """
     say = log or (lambda _m: None)
     if reason is None and (pr is None or pr.state != "MERGED"):
@@ -4187,7 +4196,10 @@ def archive_worktree(
         facts.worktree.path,
         f"{facts.origin.owner}/{facts.origin.repo}",
     )
-    untracked = sorted(set(facts.state.untracked_dev))
+    # (1) the candidates; untracked files outside .dev are saved only under a reason
+    untracked = sorted(
+        {*facts.state.untracked_dev, *(facts.state.untracked_outside_dev if reason is not None else ())}
+    )  # fmt: skip
     ignored = sorted(
         p
         for p in set(facts.state.ignored_dev)
@@ -4197,25 +4209,97 @@ def archive_worktree(
             and {"node_modules", ".venv"} & set(PurePosixPath(p).parts)
         )
     )
-    if not untracked and not ignored and reason is None:
-        return ArchiveResult(True, verified="nothing to save")
-    problem = check_save_paths(worktree, untracked + ignored)
+    # (2) every skip must name candidates, before anything is listed, read or written
+    try:
+        skips = normalize_skips(skip)
+    except ValueError as exc:
+        return _fail(str(exc))
+    bases = [p.rstrip("/") for p in untracked + ignored]
+    for s in skips:
+        inside = next((b for b in bases if s.startswith(b + "/")), None)
+        if inside is not None:
+            return _fail(
+                f"--skip {s} lies inside {inside}, which is saved or left out whole; skip {inside} instead"
+            )
+        if not any(skip_matches(b, [s]) for b in bases):
+            return _fail(f"--skip {s} matches no file to save")
+
+    def size_of(rel: str) -> int:
+        try:
+            return os.lstat(os.path.join(worktree, rel)).st_size
+        except OSError:
+            return 0  # a vanished file weighs nothing and never refuses here
+
+    # (3) each candidate is one unit: a file, or a nested git folder listed file by file
+    # (its .git files included). A candidate whose own path fails the lexical and
+    # containment checks is never walked. Rule (design A14, implementer note 6): a skipped
+    # or dropped nested folder is expanded to its files, and each file must pass
+    # dropped_path_ok before it joins the dropped set; a folder that cannot be listed is
+    # never expanded, so it is never cleared.
+    listed: dict[str, tuple[list[str], list[str], str, bool]] = {}
+    leaving: list[str] = []  # not saved and skipped: dropped before the count
+    units: list[SaveUnit] = []
+    pairs = [(p, False) for p in untracked] + [(p, True) for p in ignored]
+    for rel, from_ignored in pairs:
+        if rel in listed:
+            continue
+        files, roots, error = [rel], [], ""
+        if check_save_paths(worktree, [rel]) is None:
+            try:
+                files, roots = expand_nested(worktree, [rel])
+            except OSError as exc:
+                error = type(exc).__name__
+        listed[rel] = (files, roots, error, from_ignored)
+        if not_saved_name(rel) or skip_matches(rel.rstrip("/"), skips):
+            leaving.append(rel)
+        else:
+            units.append(
+                SaveUnit(rel, len(files), sum(map(size_of, files)), files != [rel])
+            )
+    # (4) the limit, by unit; a folder that cannot be listed counts as one file and ranks last
+    split = split_for_limit([u for u in units if not listed[u.path][2]], SAVE_MAX_FILES)
+    if split.overflow:
+        return _fail(
+            f"{split.overflow} files outside .dev exceed the limit of {SAVE_MAX_FILES}; "
+            "a person passes --skip for the ones to leave out"
+        )
+    kept, limit_drops = list(split.kept), list(split.dropped)
+    room = SAVE_MAX_FILES - sum(u.files for u in kept)
+    for unit in (x for x in units if listed[x.path][2]):
+        if room >= 1 or PurePosixPath(unit.path).parts[0] not in _DROPPABLE_TOPS:
+            kept.append(unit)
+            room -= 1
+        else:
+            limit_drops.append(unit)
+    untracked = sorted(
+        {f for u in kept if not listed[u.path][3] for f in listed[u.path][0]}
+    )
+    ignored = sorted(
+        {f for u in kept if listed[u.path][3] for f in listed[u.path][0]}
+        - set(untracked)
+    )
+    # (5) one dropped set (R2:F4): the limit's drops, the skipped and the not-saved paths
+    leave = {f for rel in leaving for f in listed[rel][0]} | {
+        f for u in limit_drops for f in listed[u.path][0]
+    }
+    leave -= {*untracked, *ignored}
+    dropped = frozenset(p for p in leave if dropped_path_ok(worktree, p))
+    if not kept and reason is None:
+        return ArchiveResult(True, verified="nothing to save", dropped=dropped)
+    # (6) from here on only the kept files are checked, read and scanned
+    problem = check_save_paths(worktree, [u.path for u in kept])
     if problem:
         return _fail(problem)
-    # a nested git folder is listed file by file, and each file is checked as a plain one
-    try:
-        untracked, nested_u = expand_nested(worktree, untracked)
-        ignored, nested_i = expand_nested(worktree, ignored)
-    except OSError as exc:
-        return _fail(f"a folder could not be listed ({type(exc).__name__})")
-    untracked, ignored = sorted(set(untracked)), sorted(set(ignored) - set(untracked))
+    unlisted = next((listed[u.path][2] for u in kept if listed[u.path][2]), "")
+    if unlisted:
+        return _fail(f"a folder could not be listed ({unlisted})")
     problem = check_save_paths(worktree, untracked + ignored)
     if problem:
         return _fail(problem)
     stored = {p: stored_name(p) for p in untracked + ignored}
     if len(set(stored.values())) != len(stored):
         return _fail("two saved paths would have the same name in the saved copy")
-    nested = sorted({*nested_u, *nested_i})
+    nested = sorted({r for u in kept for r in listed[u.path][1]})
     top = os.path.realpath(worktree)
     scanned = tuple(_display(f, top) + "/.git/" for f in nested)
     # every scan runs before anything is written; the digests come first, so a file that
@@ -4316,6 +4400,7 @@ def archive_worktree(
             bundle_digest=same[-1][1].get("bundle", "") if same else "",
             tracked_paths=work.paths, tip=work.tip, objects_digest=work.objects_digest,
         )  # fmt: skip
+    extra["dropped"] = dropped
     if reused and not todo_untracked and not todo_ignored:
         n = _count_files(os.path.join(evidence_dir, reused[0]))
         return ArchiveResult(
diff --git a/tests/worktree_cleanup/test_save_limit.py b/tests/worktree_cleanup/test_save_limit.py
index 941fdf9c1..2978b008b 100644
--- a/tests/worktree_cleanup/test_save_limit.py
+++ b/tests/worktree_cleanup/test_save_limit.py
@@ -1,16 +1,29 @@
-"""Issue 1342: the pure helpers of the save limit (not-saved names, skips, the drop ranking).
+"""Issue 1342: the save limit (not-saved names, skips, the drop ranking) and the save path.
 
-No git and no fixture: plain files in tmp_path only. Task 10 and later wire these into the
-save path and test that there.
+The helper tests use plain files in tmp_path only. The save-path tests (Task 10) run
+archive_worktree on throwaway repositories with a local bare evidence repo, as
+test_archive.py does.
 """
 
 from __future__ import annotations
 
 import os
 import random
+from pathlib import Path
 
 import pytest
 
+from .test_archive import (
+    BASE,
+    Case,
+    assert_value_in_no_clone_file,
+    make_nested,
+    make_pr,
+    prep,
+    token_like,
+)
+from .test_facts import write
+
 
 def unit(wc, path, files=1, size=10, nested=False):
     return wc.SaveUnit(path, files, size, nested)
@@ -270,3 +283,284 @@ def test_dropped_path_ok_refuses_a_fifo_a_plain_folder_and_a_vanished_path(
 
 def test_the_default_limit_is_an_int_between_100_and_300(wc):
     assert isinstance(wc.SAVE_MAX_FILES, int) and 100 <= wc.SAVE_MAX_FILES <= 300
+
+
+# --- the save path (Task 10): drop first, then every check on the kept files only --------
+#
+# The Case worktree starts with ".dev/tasks/a b.md" (untracked, a small summary) and
+# ".dev/local/run.log" (ignored, 9 bytes, class other); its pycache file is never a candidate.
+
+
+@pytest.fixture
+def save_case(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
+    return Case(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)
+
+
+def archive(case, skip=(), reason=None, number=700):
+    pr = None if reason is not None else make_pr(case.wc, number=number)
+    return case.wc.archive_worktree(
+        case.runner, case.facts(), pr, case.clone, str(case.bare),
+        log=case.notes.append, reason=reason, skip=skip,
+    )  # fmt: skip
+
+
+def nested_files(wc, case, rel=".dev/nested/"):
+    return set(wc.expand_nested(str(case.path), [rel])[0])
+
+
+def refused_before_any_write(case, result, reason):
+    assert not result.ok and result.reason == f"saved copy failed: {reason}"
+    assert not Path(case.clone).exists()
+
+
+def test_the_save_keeps_exactly_the_limit_and_drops_the_rest(
+    wc, save_case, monkeypatch
+):
+    c = save_case
+    for i in range(3):
+        write(c.path / ".dev" / "out" / f"f{i}.bin", "x" * 19 + "\n")
+    # L: all five candidates fit, nothing is dropped
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 5)
+    res = archive(c)
+    assert res.ok, res.reason
+    assert len(res.saved_paths) == 5 and res.dropped == frozenset()
+    # L plus 1 candidates: the lowest ranked one is dropped (the reuse return carries it)
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 4)
+    res = archive(c)
+    assert res.ok and res.folder == BASE, res.reason
+    assert res.dropped == {".dev/out/f2.bin"}
+    assert ".dev/out/f2.bin" not in res.saved_paths and len(res.saved_paths) == 4
+    # a 150-file summary folder is kept and a 5000-file output folder is dropped
+    sums = {f".dev/sum/s{i:03}.md" for i in range(150)}
+    outs = {f".dev/build/o{i:04}.bin" for i in range(5000)}
+    for rel in sums:
+        write(c.path / rel, "summary\n")
+    for rel in outs:
+        write(c.path / rel, "o" * 29 + "\n")
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 155)
+    res = archive(c, number=701)
+    assert res.ok, res.reason
+    assert sums <= res.saved_paths and len(res.saved_paths) == 155
+    assert res.dropped == outs
+    saved = (Path(c.clone) / res.folder / "saved-paths.txt").read_text().splitlines()
+    assert set(saved) == res.saved_paths
+    # a nested git folder (depth 2, so it ranks before every other non-summary) is kept
+    # whole when it fits and dropped whole when one file short
+    make_nested(c)
+    nest = nested_files(wc, c)
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 151 + len(nest))
+    res = archive(c, number=702)
+    assert res.ok, res.reason
+    assert nest <= res.saved_paths and not nest & res.dropped
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 151 + len(nest) - 1)
+    res = archive(c, number=703)
+    assert res.ok, res.reason
+    assert nest <= res.dropped and not nest & res.saved_paths
+    assert len(res.saved_paths) == 151 + len(nest) - 1
+
+
+def test_a_small_nested_repo_whose_git_files_exceed_the_limit_is_dropped_whole(
+    wc, save_case, monkeypatch
+):
+    c = save_case
+    make_nested(c)  # one working file; its .git files carry the weight
+    nest = nested_files(wc, c)
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 5)
+    assert ".dev/nested/.git/HEAD" in nest and len(nest) > 5
+    res = archive(c)
+    assert res.ok, res.reason
+    assert res.saved_paths == {".dev/local/run.log", ".dev/tasks/a b.md"}
+    assert res.dropped == nest
+    # a dropped nested folder is never scanned
+    assert not [r for r in c.runner.commands if "cat-file" in r.argv]
+
+
+def test_a_refused_file_among_dropped_or_skipped_files_does_not_block_the_save(
+    wc, save_case, monkeypatch
+):
+    c = save_case
+    odd = ".dev/out/bad\nname.bin"
+    write(c.path / odd, "x" * 99 + "\n")  # larger than run.log, so it ranks after it
+    # among the kept files it still refuses
+    refused_before_any_write(c, archive(c), f"unusable file name {odd!r}")
+    # dropped by the limit: the save goes on and the odd file is left out of the dropped set
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
+    res = archive(c)
+    assert res.ok, res.reason
+    assert odd not in res.saved_paths and odd not in res.dropped
+    # skipped: the same
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 200)
+    res = archive(c, skip=[".dev/out"])
+    assert res.ok, res.reason
+    assert odd not in res.saved_paths and odd not in res.dropped
+
+
+def test_a_secret_in_a_dropped_file_does_not_block_and_in_a_kept_file_blocks(
+    wc, save_case, monkeypatch
+):
+    c = save_case
+    secret = token_like()
+    leak = ".dev/out/deep/x/leak.bin"
+    write(c.path / leak, f"key = {secret}\n")
+    refused_before_any_write(c, archive(c), f"possible secret in {leak}")
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
+    res = archive(c)
+    assert res.ok, res.reason
+    assert res.dropped == {leak} and leak not in res.saved_paths
+    assert_value_in_no_clone_file(secret, c.clone)
+
+
+def test_untracked_source_outside_dev_is_kept_when_dev_output_is_dropped(
+    wc, save_case, monkeypatch
+):
+    c = prep(save_case)
+    write(c.path / "docs" / "src.md", "notes\n")
+    for i in range(3):
+        write(c.path / ".dev" / "out" / f"f{i}.bin", "x\n")
+    assert "docs/src.md" in c.facts().state.untracked_outside_dev
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
+    res = archive(c, reason="abandoned")
+    assert res.ok, res.reason
+    assert res.saved_paths == {"docs/src.md", ".dev/tasks/a b.md"}
+    assert res.dropped == {
+        ".dev/local/run.log",
+        ".dev/out/f0.bin",
+        ".dev/out/f1.bin",
+        ".dev/out/f2.bin",
+    }
+
+
+def test_outside_dev_files_over_the_limit_refuse(wc, save_case, monkeypatch):
+    c = prep(save_case)
+    for i in range(3):
+        write(c.path / "docs" / f"x{i}.md", "notes\n")
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
+    refused_before_any_write(
+        c,
+        archive(c, reason="abandoned"),
+        "3 files outside .dev exceed the limit of 2; "
+        "a person passes --skip for the ones to leave out",
+    )
+    # a person's --skip is the way out
+    res = archive(c, reason="abandoned", skip=["docs/x2.md"])
+    assert res.ok, res.reason
+    assert res.saved_paths == {"docs/x0.md", "docs/x1.md"}
+    assert "docs/x2.md" in res.dropped
+
+
+def test_gate_logs_in_issue_folders_are_not_saved_and_other_gate_files_are(save_case):
+    c = save_case
+    gone = {".dev/issues/12/gate-a.log", ".dev/issues/12/gate-b.txt"}
+    kept = {
+        ".dev/issues/12/pytest-output.txt",
+        ".dev/issues/12/sub/gate-a.log",
+        ".dev/tasks/x/gate-lint-result.txt",
+    }
+    for rel in gone | kept:
+        write(c.path / rel, "gate output\n")
+    res = archive(c)
+    assert res.ok, res.reason
+    assert res.dropped == gone and not gone & res.saved_paths
+    assert kept <= res.saved_paths
+
+
+def test_only_kept_files_are_hashed_or_scanned(wc, save_case, monkeypatch):
+    c = save_case
+    make_nested(c)
+    write(c.path / ".dev" / "issues" / "7" / "gate-x.log", "gate\n")
+    write(c.path / ".dev" / "skipme" / "a.txt", "skipped\n")
+    for i in range(3):
+        write(c.path / ".dev" / "out" / "deep" / f"f{i}.bin", "x\n")
+    seen: dict[str, list] = {"digest": [], "secret": [], "nested": []}
+    digest_of, first_secret, scan = wc.digest_of, wc.first_secret, wc.scan_nested_repos
+
+    def spy_digest(path):
+        seen["digest"].append(os.path.relpath(path, c.path))
+        return digest_of(path)
+
+    def spy_secret(worktree, rels):
+        seen["secret"].extend(rels)
+        return first_secret(worktree, rels)
+
+    def spy_scan(runner, nested, worktree):
+        seen["nested"].extend(nested)
+        return scan(runner, nested, worktree)
+
+    monkeypatch.setattr(wc, "digest_of", spy_digest)
+    monkeypatch.setattr(wc, "first_secret", spy_secret)
+    monkeypatch.setattr(wc, "scan_nested_repos", spy_scan)
+    nest = nested_files(wc, c)
+    # the limit keeps the two Case files and nothing else
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
+    res = archive(c, skip=[".dev/skipme"])
+    assert res.ok, res.reason
+    assert res.saved_paths == {".dev/local/run.log", ".dev/tasks/a b.md"}
+    assert res.dropped == nest | {
+        ".dev/issues/7/gate-x.log",
+        ".dev/skipme/a.txt",
+        *(f".dev/out/deep/f{i}.bin" for i in range(3)),
+    }
+    read = {p for p in seen["digest"] if not p.startswith("..")} | set(seen["secret"])
+    assert read == set(res.saved_paths)
+    assert seen["nested"] == []
+
+
+def test_a_clean_nested_folder_that_is_skipped_is_archived_without_a_scan(
+    wc, save_case
+):
+    c = save_case
+    make_nested(c)
+    nest = nested_files(wc, c)
+    res = archive(c, skip=[".dev/nested"])
+    assert res.ok, res.reason
+    assert res.dropped == nest and not nest & res.saved_paths
+    assert not [r for r in c.runner.commands if "cat-file" in r.argv]
+
+
+@pytest.mark.parametrize(
+    "skips, why",
+    [
+        ([".dev/taskz"], "--skip .dev/taskz matches no file to save"),
+        ([".dev/tas"], "--skip .dev/tas matches no file to save"),
+        ([".dev/tasks", ".dev/nope"], "--skip .dev/nope matches no file to save"),
+        (["README.md"], "--skip README.md matches no file to save"),
+        (
+            [".dev/nested/a.txt"],
+            "--skip .dev/nested/a.txt lies inside .dev/nested, which is saved or left "
+            "out whole; skip .dev/nested instead",
+        ),
+        (["../x"], "unusable --skip value '../x'"),
+    ],
+)
+def test_a_bad_skip_refuses_before_any_write(save_case, skips, why):
+    c = save_case
+    make_nested(c)
+    before = c.snapshot()
+    refused_before_any_write(c, archive(c, skip=skips), why)
+    assert c.snapshot() == before
+
+
+def test_a_skip_does_not_hide_a_token_in_a_kept_file(save_case):
+    c = save_case
+    write(c.path / ".dev" / "local" / "notes.log", f"key = {token_like()}\n")
+    refused_before_any_write(
+        c, archive(c, skip=[".dev/tasks"]), "possible secret in .dev/local/notes.log"
+    )
+
+
+@pytest.mark.skipif(os.geteuid() == 0, reason="root can read any file")
+def test_a_nested_folder_that_cannot_be_listed_ranks_last_and_is_never_cleared(
+    wc, save_case, monkeypatch
+):
+    c = save_case
+    closed = make_nested(c) / "closed"
+    write(closed / "note", "plain\n")
+    closed.chmod(0)
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
+    try:
+        res = archive(c)
+    finally:
+        closed.chmod(0o700)
+    assert res.ok, res.reason
+    assert res.saved_paths == {".dev/local/run.log", ".dev/tasks/a b.md"}
+    assert not any(p.startswith(".dev/nested") for p in res.dropped)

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
