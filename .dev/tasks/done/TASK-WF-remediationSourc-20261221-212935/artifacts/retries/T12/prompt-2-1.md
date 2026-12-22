b01d017f1ff347eac073feb88116ecafbd130215
Review one task for spec compliance.

Task brief: 
## Task 12: Record dropped and skipped files in MANIFEST and the VERIFIED line, and handle late drops

Depends on: Task 11

Edit scripts/worktree_cleanup.py _manifest (lines 3747 to 3787) and archive_worktree. Give _manifest trailing optional parameters so it writes, only when non-empty, a count of files not saved, the dropped group names (a group is the first three path parts of a dropped path, or the root of a nested unit), the skipped paths and the not-saved gate log count, each name passed through the existing one_line helper (lines 3751 to 3752); list at most 200 dropped paths, then only the count. The VERIFIED line (built where lines 3951 and 4057 return) gains " dropped=<d> limit=<L>" (and " late=<n>" for late drops) only when d is greater than zero, so the exact line VERIFIED <folder> files=<n> in tests/worktree_cleanup/test_archive.py lines 119 and 3035 stays unchanged otherwise. When nothing is kept but something is dropped, write a MANIFEST-only folder with an empty saved-paths.txt so the deletion is recorded; when both are empty keep the existing nothing to save return (line 3830 area) and carry dropped through it. On the reuse path (lines 3949 to 3954) read the union of the MANIFEST dropped groups of all existing folders of the pull request; if a recomputed dropped group is not named there, write a new folder (-r2, -r3) like a new uncovered file; at the three-folder cap (lines 3955 to 3957) reuse the last folder and state the late drop in the log lines and the VERIFIED line instead of failing. _folder_identity (lines 3639 to 3658) must ignore the new MANIFEST lines.

Acceptance criteria:
- test_a_late_drop_forces_a_new_folder_with_its_own_manifest (a gate log created after archive) and test_a_late_drop_at_the_three_folder_cap_reuses_and_logs pass; test_all_dropped_worktree_writes_a_manifest_only_folder passes; test_the_manifest_lists_dropped_groups_skipped_paths_and_counts checks the lines, that a dropped name with a line break and a pipe stays on one line, and that more than 200 dropped paths list only the count.
- The VERIFIED line is unchanged when nothing is dropped and carries dropped and limit when something is dropped; the existing manifest-identity tests (tests/worktree_cleanup/test_archive.py reuse tests) pass.
- A second archive run with identical inputs reuses the same folder and writes no new commit.

AC ids (in source order):
T12.AC1: test_a_late_drop_forces_a_new_folder_with_its_own_manifest (a gate log created after archive) and test_a_late_drop_at_the_three_folder_cap_reuses_and_logs pass; test_all_dropped_worktree_writes_a_manifest_only_folder passes; test_the_manifest_lists_dropped_groups_skipped_paths_and_counts checks the lines, that a dropped name with a line break and a pipe stays on one line, and that more than 200 dropped paths list only the count.
T12.AC2: The VERIFIED line is unchanged when nothing is dropped and carries dropped and limit when something is dropped; the existing manifest-identity tests (tests/worktree_cleanup/test_archive.py reuse tests) pass.
T12.AC3: A second archive run with identical inputs reuses the same folder and writes no new commit.
Global constraints: 
## Constraints

- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.
- The design sources are the files in .dev/troubleshoot/bug-worktree-archive-refuses-claimed-worktrees-20261221191203/ (REPORT.md, adversarial/merged-output.md with amendments A1 to A16 and the implementer notes, candidate-fixes.md, tier2-quality-engineer-hypothesis.md sections B to E, coordinator-addenda.md). A task that says "per the design" means those files; where they differ, the amendments in merged-output.md win.
- --skip is a person-only flag, like --as: the coordinator route stays archive then retire --apply with no new flag; no document may tell the coordinator or a worker to pass --skip.
- Existing guards in the suite stay true: no .remove( call in the script (tests/worktree_cleanup/test_runner.py AST guard), no literal .env or hosts.yml in the script, no new em dashes or en dashes in the script or any tests/worktree_cleanup file, new notes avoid the words listed in tests/worktree_cleanup/test_safety.py.
- The baseline before any change is 946 passed for tests/worktree_cleanup; every task keeps that suite green apart from the exact-text and stub edits it names.
- The pull request body lists every design choice that is not an owner ruling under the words "agent default, not an owner ruling": the generated-folder table and its four entries, the ranking by extension and size, the table key, the output styles byte compare, the not-saved glob list, the URL-password check outside .dev, the Orca linked issue exclusion and the single-digit issue number gap.
Start sha: b01d017f1ff347eac073feb88116ecafbd130215
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index d38421f50..644780e54 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -4135,13 +4135,32 @@ def _publish_pending_commits(runner: Runner, clone: str) -> str | None:
     return _push(runner, clone)
 
 
+def one_line(text: str) -> str:
+    """``text`` on one line with no table pipe: every line break and run of spaces is one space."""
+    return " ".join(text.split()).replace("|", "/")
+
+
+DROPPED_GROUP_LINE = "- dropped group: "  # a MANIFEST line the reuse check reads back
+# dropped paths a MANIFEST lists by name; beyond that only the count
+MANIFEST_MAX_DROPPED = 200
+
+
+def _manifest_groups(clone: str, folder: str) -> set[str]:
+    """The dropped group names a saved folder's MANIFEST.md records (none in an older one)."""
+    with open(os.path.join(clone, folder, MANIFEST_NAME), encoding="utf-8") as handle:
+        return {
+            line[len(DROPPED_GROUP_LINE) :]
+            for line in handle.read().splitlines()
+            if line.startswith(DROPPED_GROUP_LINE)
+        }
+
+
 def _manifest(
     facts: WorktreeFacts, pr: PullRequest | None, repo_slug: str, saved_at: str, count: int,
     sums: Mapping[str, str], reason: str | None = None, saved: UnsharedSaved | None = None,
+    dropped: Sequence[str] = (), groups: Sequence[str] = (), skips: Sequence[str] = (),
+    gate_logs: int = 0,
 ) -> str:  # fmt: skip
-    def one_line(text: str) -> str:
-        return " ".join(text.split()).replace("|", "/")
-
     rows = "\n".join(f"| {name} | {sums[name]} |" for name in sorted(sums))
     lines = [
         f"# Saved copy of {os.path.basename(facts.worktree.path)}\n",
@@ -4175,6 +4194,19 @@ def _manifest(
         f"- files saved: {count}\n",
         f"## Checksums (SHA-256)\n\n| file | sha256 |\n|---|---|\n{rows}\n",
     ]
+    # files left out of the save (deleted at retire): each item is written when it has a
+    # value, so a skip whose files all stayed in place is still recorded
+    if dropped or skips or gate_logs or groups:
+        lines.append("## Not saved\n")
+        if dropped:
+            lines.append(f"- files not saved: {len(dropped)}")
+        if gate_logs:
+            lines.append(f"- not-saved gate logs: {gate_logs}")
+        lines += [f"- skipped: {one_line(s)}" for s in skips]
+        lines += [f"{DROPPED_GROUP_LINE}{one_line(g)}" for g in sorted(groups)]
+        if len(dropped) <= MANIFEST_MAX_DROPPED:
+            lines += [f"- dropped: {one_line(p)}" for p in sorted(dropped)]
+        lines.append("")
     return "\n".join(lines)
 
 
@@ -4303,10 +4335,24 @@ def archive_worktree(
     leave -= {*untracked, *ignored}
     dropped = frozenset(p for p in leave if dropped_path_ok(worktree, p))
     left = frozenset(leave - dropped)  # never cleared: the removal keeps the worktree
-    if not kept and reason is None:
+    # nothing kept but something dropped still writes a folder: its MANIFEST records the
+    # deletion (design A16(b))
+    if not kept and not dropped and reason is None:
         return ArchiveResult(
             True, verified="nothing to save", dropped=dropped, left_in_place=left
         )
+    # the MANIFEST group of a dropped file: a nested unit's root, else its first three parts
+    unit_of = {f: rel for rel in leaving for f in listed[rel][0]}
+    unit_of.update({f: u.path for u in limit_drops for f in listed[u.path][0]})
+    group_of = {
+        f: unit_of[f].rstrip("/")
+        if listed[unit_of[f]][0] != [unit_of[f]]
+        else "/".join(PurePosixPath(f).parts[:3])
+        for f in dropped
+    }
+    tail = f" dropped={len(dropped)} limit={SAVE_MAX_FILES}" if dropped else ""
+    if dropped:
+        say(f"left out of the save:{tail}")
     # (6) from here on only the kept files are checked, read and scanned
     problem = check_save_paths(worktree, [u.path for u in kept])
     if problem:
@@ -4422,13 +4468,34 @@ def archive_worktree(
             tracked_paths=work.paths, tip=work.tip, objects_digest=work.objects_digest,
         )  # fmt: skip
     extra.update(dropped=dropped, left_in_place=left)
-    if reused and not todo_untracked and not todo_ignored:
-        n = _count_files(os.path.join(evidence_dir, reused[0]))
-        return ArchiveResult(
-            True, "", reused[0], n, every, f"VERIFIED {reused[0]} files={n}",
-            digests_now, **extra,
-        )  # fmt: skip
     free = [c for c in candidates if c not in existing]
+    if reused and not todo_untracked and not todo_ignored:
+        # a late drop: a dropped group no MANIFEST of this pull request names (design A11)
+        late: list[str] = []
+        if dropped:
+            try:
+                named = set().union(
+                    *(_manifest_groups(evidence_dir, c) for c in existing)
+                )
+            except (OSError, ValueError) as exc:
+                return _fail(
+                    f"an earlier saved folder could not be read ({type(exc).__name__})"
+                )
+            late = sorted(f for f in dropped if one_line(group_of[f]) not in named)
+        if not late or not free:
+            n = _count_files(os.path.join(evidence_dir, reused[0]))
+            line = f"VERIFIED {reused[0]} files={n}{tail}"
+            # at the three-folder cap the last folder is reused and the log says so
+            if late:
+                say(
+                    f"late drop: {_plural(len(late), 'file')} left out after the last save "
+                    "named in no MANIFEST of this pull request, which already has three "
+                    f"saved folders; {reused[0]} is reused"
+                )
+                line += f" late={len(late)}"
+            return ArchiveResult(
+                True, "", reused[0], n, every, line, digests_now, **extra
+            )  # fmt: skip
     if not free:
         return _fail("this pull request already has three saved folders")
     folder = free[0]
@@ -4453,10 +4520,11 @@ def archive_worktree(
         unshared: UnsharedSaved | None = None
         if work is not None:
             unshared = write_unshared_work(partial, work)
-        # under a reason a folder with no ignored file gets no empty archive
+        # under a reason a folder with no ignored file gets no empty archive, and neither
+        # does a folder that saves no file (it records dropped files only)
         parts = (
             _write_archive(partial, worktree, todo_ignored)
-            if todo_ignored or reason is None
+            if todo_ignored or (reason is None and todo_untracked)
             else []
         )
         members = list(archive_members(parts)) if parts else []
@@ -4494,9 +4562,11 @@ def archive_worktree(
         ) as handle:
             handle.write(
                 _manifest(
-                    facts, pr, repo_slug, saved_at, len(saved), sums, reason, unshared
+                    facts, pr, repo_slug, saved_at, len(saved), sums, reason, unshared,
+                    sorted(dropped), sorted(set(group_of.values())), skips,
+                    sum(1 for f in dropped if not_saved_name(f)),
                 )
-            )
+            )  # fmt: skip
         os.makedirs(os.path.dirname(final), exist_ok=True)
         os.rename(partial, final)
     except (OSError, ValueError, tarfile.TarError) as exc:
@@ -4531,8 +4601,9 @@ def archive_worktree(
     if unshared is not None:
         extra["bundle_digest"] = unshared.sums.get(BUNDLE_NAME, "")
     return ArchiveResult(
-        True, "", folder, n, every, f"VERIFIED {folder} files={n}", digests_now, **extra
-    )
+        True, "", folder, n, every, f"VERIFIED {folder} files={n}{tail}", digests_now,
+        **extra,
+    )  # fmt: skip
 
 
 # --- the removal pipeline (steps 1 to 7 of "what a removal is") ------------------
diff --git a/tests/worktree_cleanup/test_save_limit.py b/tests/worktree_cleanup/test_save_limit.py
index 6ccaf9850..ca5a6ad92 100644
--- a/tests/worktree_cleanup/test_save_limit.py
+++ b/tests/worktree_cleanup/test_save_limit.py
@@ -329,10 +329,11 @@ def test_the_save_keeps_exactly_the_limit_and_drops_the_rest(
     res = archive(c)
     assert res.ok, res.reason
     assert len(res.saved_paths) == 5 and res.dropped == frozenset()
-    # L plus 1 candidates: the lowest ranked one is dropped (the reuse return carries it)
+    # L plus 1 candidates: the lowest ranked one is dropped; no MANIFEST names it yet, so
+    # this late drop gets a folder of its own (Task 12)
     monkeypatch.setattr(wc, "SAVE_MAX_FILES", 4)
     res = archive(c)
-    assert res.ok and res.folder == BASE, res.reason
+    assert res.ok and res.folder == f"{BASE}-r2", res.reason
     assert res.dropped == {".dev/out/f2.bin"}
     assert ".dev/out/f2.bin" not in res.saved_paths and len(res.saved_paths) == 4
     # a 150-file summary folder is kept and a 5000-file output folder is dropped
@@ -730,3 +731,205 @@ def test_unsafe_dropped_paths_are_left_in_place_and_keep_the_worktree(
     assert not any(
         "worktree" in c.argv and "remove" in c.argv for c in removal.runner.commands
     )
+
+
+# --- the record of what was left out (Task 12): MANIFEST, VERIFIED line, late drops ------
+
+
+def commits(case):
+    return git_in(case.bare, "rev-list", "--count", "main").strip()
+
+
+def manifest_lines(case, folder):
+    return (Path(case.clone) / folder / "MANIFEST.md").read_text().splitlines()
+
+
+def groups_in(lines):
+    head = "- dropped group: "
+    return {ln[len(head) :] for ln in lines if ln.startswith(head)}
+
+
+def test_the_manifest_lists_dropped_groups_skipped_paths_and_counts(
+    wc, save_case, monkeypatch
+):
+    c = save_case
+    facts = c.facts()
+    # a name with a line break and a pipe stays on one line, in every list
+    odd = ".dev/out/a\nb|c.bin"
+    text = wc._manifest(
+        facts, None, "o/r", "2026-12-21T00:00:00Z", 0, {}, "abandoned", None,
+        [odd, ".dev/issues/12/gate-a.log"], [odd, ".dev/issues/12"], [".dev/skip\rme"], 1,
+    )  # fmt: skip
+    assert text.split("## Not saved\n", 1)[1].splitlines() == [
+        "",
+        "- files not saved: 2",
+        "- not-saved gate logs: 1",
+        "- skipped: .dev/skip me",
+        "- dropped group: .dev/issues/12",
+        "- dropped group: .dev/out/a b/c.bin",
+        "- dropped: .dev/issues/12/gate-a.log",
+        "- dropped: .dev/out/a b/c.bin",
+    ]
+    # nothing dropped: no section at all
+    plain = wc._manifest(facts, None, "o/r", "t", 0, {}, "abandoned", None)
+    assert "Not saved" not in plain and "dropped" not in plain
+    # up to 200 dropped paths are named; beyond that only the count
+    many = [f".dev/out/f{i:03}.bin" for i in range(201)]
+    text = wc._manifest(facts, None, "o/r", "t", 0, {}, None, None, many, [".dev/out"])
+    assert "- files not saved: 201" in text and "\n- dropped: " not in text
+    text = wc._manifest(
+        facts, None, "o/r", "t", 0, {}, None, None, many[:200], [".dev/out"]
+    )
+    assert text.count("\n- dropped: ") == 200
+    # through a real save: a group is a nested unit's root, else the first three parts
+    make_nested(c)
+    write(c.path / ".dev" / "out" / "deep" / "x" / "f.bin", "x\n")
+    write(c.path / ".dev" / "skipme" / "a.txt", "skipped\n")
+    write(c.path / ".dev" / "issues" / "12" / "gate-a.log", "gate\n")
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
+    res = archive(c, skip=[".dev/skipme"])
+    assert res.ok, res.reason
+    lines = manifest_lines(c, res.folder)
+    assert groups_in(lines) == {
+        ".dev/issues/12",
+        ".dev/nested",
+        ".dev/out/deep",
+        ".dev/skipme/a.txt",
+    }
+    assert f"- files not saved: {len(res.dropped)}" in lines
+    assert "- not-saved gate logs: 1" in lines and "- skipped: .dev/skipme" in lines
+    assert {f"- dropped: {p}" for p in res.dropped} <= set(lines)
+
+
+def test_the_manifest_records_a_skip_even_when_no_file_is_dropped(wc, save_case):
+    facts = save_case.facts()
+    # a skip whose files all stayed in place leaves the dropped set empty
+    text = wc._manifest(
+        facts, None, "o/r", "t", 0, {}, "abandoned", None, [], [], [".dev/skipme"]
+    )
+    assert "## Not saved\n" in text and "- skipped: .dev/skipme" in text
+    assert "- files not saved" not in text and "- dropped" not in text
+    # nothing at all to record: the old layout, no heading
+    plain = wc._manifest(facts, None, "o/r", "t", 0, {}, "abandoned", None)
+    assert "Not saved" not in plain and "skipped" not in plain
+
+
+def test_the_folder_identity_ignores_the_not_saved_lines(wc, save_case, tmp_path):
+    facts = save_case.facts()
+    sums = {wc.TRACKED_PATCH_NAME: "a" * 64}
+    saved = wc.UnsharedSaved(
+        sums, (), "c" * 40, "d" * 64, (), wc.TRACKED_PATCH_NAME, "none", "none"
+    )
+    forged = [f"- tip: {'f' * 40}", f"| local-commits.bundle | {'0' * 64} |"]
+    identities = []
+    for name, extra in (("plain", ()), ("dropped", (forged, ["tip: x"], forged, 1))):
+        (tmp_path / name).mkdir()
+        (tmp_path / name / "MANIFEST.md").write_text(
+            wc._manifest(facts, None, "o/r", "t", 0, sums, "abandoned", saved, *extra)
+        )
+        identities.append(wc._folder_identity(str(tmp_path), name))
+    assert identities[0] == identities[1] and identities[0]["tip"] == "c" * 40
+    assert "bundle" not in identities[1]
+    assert wc._manifest_groups(str(tmp_path), "dropped") == {"tip: x"}
+    assert wc._manifest_groups(str(tmp_path), "plain") == set()
+
+
+@pytest.mark.parametrize("how", ["limit", "skip"])
+def test_all_dropped_worktree_writes_a_manifest_only_folder(
+    wc, save_case, monkeypatch, how
+):
+    c = save_case
+    if how == "limit":
+        monkeypatch.setattr(wc, "SAVE_MAX_FILES", 0)
+        res = archive(c)
+    else:
+        res = archive(c, skip=[".dev"])
+    assert res.ok and res.folder == BASE, res.reason
+    assert res.saved_paths == frozenset()
+    assert res.dropped == {".dev/local/run.log", ".dev/tasks/a b.md"}
+    folder = Path(c.clone) / BASE
+    assert {p.name for p in folder.iterdir()} == {"MANIFEST.md", "saved-paths.txt"}
+    assert (folder / "saved-paths.txt").read_text() == ""
+    assert len(c.remote_files(BASE)) == 2
+    tail = f"dropped=2 limit={wc.SAVE_MAX_FILES}"
+    assert res.verified == f"VERIFIED {BASE} files=2 {tail}"
+    lines = manifest_lines(c, BASE)
+    assert "- files saved: 0" in lines and "- files not saved: 2" in lines
+    assert groups_in(lines) == {".dev/local/run.log", ".dev/tasks/a b.md"}
+    assert ("- skipped: .dev" in lines) == (how == "skip")
+
+
+def test_a_late_drop_forces_a_new_folder_with_its_own_manifest(wc, save_case):
+    c = save_case
+    first = archive(c)
+    assert first.ok and first.folder == BASE and first.dropped == frozenset()
+    assert first.verified == f"VERIFIED {BASE} files={first.files}"  # nothing dropped
+    gate = ".dev/issues/12/gate-a.log"
+    write(c.path / gate, "gate output\n")  # made after the save
+    res = archive(c)
+    assert res.ok and res.folder == f"{BASE}-r2", res.reason
+    folder = Path(c.clone) / res.folder
+    assert {p.name for p in folder.iterdir()} == {"MANIFEST.md", "saved-paths.txt"}
+    assert (folder / "saved-paths.txt").read_text() == ""
+    tail = f"dropped=1 limit={wc.SAVE_MAX_FILES}"
+    assert res.verified == f"VERIFIED {BASE}-r2 files=2 {tail}"
+    assert f"left out of the save: {tail}" in c.notes
+    lines = manifest_lines(c, res.folder)
+    for line in (
+        "- files not saved: 1",
+        "- not-saved gate logs: 1",
+        "- dropped group: .dev/issues/12",
+        f"- dropped: {gate}",
+    ):
+        assert line in lines, line
+    # the earlier files stay covered by the first folder
+    assert res.saved_paths == first.saved_paths
+
+
+def test_a_late_drop_at_the_three_folder_cap_reuses_and_logs(wc, save_case):
+    c = save_case
+    assert archive(c).ok
+    for name in ("two", "three"):
+        write(c.path / ".dev" / "tasks" / f"{name}.md", name)
+        assert archive(c).ok
+    last = f"{BASE}-r3"
+    assert (Path(c.clone) / last).is_dir()
+    write(c.path / ".dev" / "issues" / "12" / "gate-a.log", "gate\n")
+    before = commits(c)
+    res = archive(c)
+    assert res.ok and res.folder == last, res.reason
+    n = len(c.remote_files(last))
+    assert (
+        res.verified
+        == f"VERIFIED {last} files={n} dropped=1 limit={wc.SAVE_MAX_FILES} late=1"
+    )
+    assert res.dropped == {".dev/issues/12/gate-a.log"}
+    assert any(
+        note.startswith("late drop: 1 file left out after the last save")
+        and last in note
+        for note in c.notes
+    )
+    assert commits(c) == before  # no fourth folder, no commit
+    assert not groups_in(manifest_lines(c, last))
+    # a new file to save at the cap still fails as before
+    write(c.path / ".dev" / "tasks" / "four.md", "four")
+    assert archive(c).reason == (
+        "saved copy failed: this pull request already has three saved folders"
+    )
+
+
+def test_a_second_archive_run_with_identical_inputs_reuses_the_folder_and_writes_no_commit(
+    wc, save_case, monkeypatch
+):
+    c = save_case
+    make_nested(c)
+    write(c.path / ".dev" / "issues" / "12" / "gate-a.log", "gate\n")
+    monkeypatch.setattr(wc, "SAVE_MAX_FILES", 2)
+    first = archive(c)
+    assert first.ok and first.folder == BASE, first.reason
+    assert first.verified.endswith(f" dropped={len(first.dropped)} limit=2")
+    before = commits(c)
+    again = archive(c)
+    assert again.ok and again.folder == BASE, again.reason
+    assert again.verified == first.verified and again.dropped == first.dropped
+    assert commits(c) == before

Codegraph context
index_state: fresh
checked_at: 2026-12-21T21:34:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1342
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1342
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the dependents of changed symbols were not listed beyond the diff.
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index bf3c7d57c..644780e54 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -4194,9 +4194,12 @@ def _manifest(
         f"- files saved: {count}\n",
         f"## Checksums (SHA-256)\n\n| file | sha256 |\n|---|---|\n{rows}\n",
     ]
-    # files left out of the save (deleted at retire): written only when there are any
-    if dropped:
-        lines += ["## Not saved\n", f"- files not saved: {len(dropped)}"]
+    # files left out of the save (deleted at retire): each item is written when it has a
+    # value, so a skip whose files all stayed in place is still recorded
+    if dropped or skips or gate_logs or groups:
+        lines.append("## Not saved\n")
+        if dropped:
+            lines.append(f"- files not saved: {len(dropped)}")
         if gate_logs:
             lines.append(f"- not-saved gate logs: {gate_logs}")
         lines += [f"- skipped: {one_line(s)}" for s in skips]
diff --git a/tests/worktree_cleanup/test_save_limit.py b/tests/worktree_cleanup/test_save_limit.py
index c95616deb..ca5a6ad92 100644
--- a/tests/worktree_cleanup/test_save_limit.py
+++ b/tests/worktree_cleanup/test_save_limit.py
@@ -801,6 +801,19 @@ def test_the_manifest_lists_dropped_groups_skipped_paths_and_counts(
     assert {f"- dropped: {p}" for p in res.dropped} <= set(lines)
 
 
+def test_the_manifest_records_a_skip_even_when_no_file_is_dropped(wc, save_case):
+    facts = save_case.facts()
+    # a skip whose files all stayed in place leaves the dropped set empty
+    text = wc._manifest(
+        facts, None, "o/r", "t", 0, {}, "abandoned", None, [], [], [".dev/skipme"]
+    )
+    assert "## Not saved\n" in text and "- skipped: .dev/skipme" in text
+    assert "- files not saved" not in text and "- dropped" not in text
+    # nothing at all to record: the old layout, no heading
+    plain = wc._manifest(facts, None, "o/r", "t", 0, {}, "abandoned", None)
+    assert "Not saved" not in plain and "skipped" not in plain
+
+
 def test_the_folder_identity_ignores_the_not_saved_lines(wc, save_case, tmp_path):
     facts = save_case.facts()
     sums = {wc.TRACKED_PATCH_NAME: "a" * 64}

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=scripts/worktree_cleanup.py:4198 anchor="writes, only when non-empty, a count of files not saved, the dropped group names (a group is the first three path parts of a dropped path, or the root of a nested unit), the skipped paths and the not-saved gate log count" chk=n,n,n,y family=manifest-skip-lines fix=write the Not saved section when dropped or skips is non-empty, each line conditional on its own value first=A1 origin=new: the skipped lines are written only inside `if dropped:`, so a save with --skip values whose files all failed dropped_path_ok (left in place) while other files are kept records no skipped line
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
