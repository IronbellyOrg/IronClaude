2ad082ec8e413013a56f47347f899e9bc6177c10
Review one task for spec compliance.

Task brief: 
T7: Scan the HEAD version of every changed binary file for a URL password
Depends on: Task 1, Task 5, Task 6

Edit `scripts/worktree_cleanup.py`. Add `_old_binary_hit(runner, worktree, sections) -> str | None` where each section is `(patch name, patch, binary paths)`: build `{old id: path}` from `_index_blob_ids(patch, 0)`, skip all-zero ids and deduplicate (after that, read nothing and return None when no id remains, as `_object_hit` does, keyed on the id set that is left and not on the list of binary paths (F1)), read the ids in one `_read(runner, worktree, ["cat-file", *_CAT_FILE_TAIL], stdin)` call, iterate records with `_batch_objects`, return the path of the first record whose bytes match `_URL_CONTEXT_BYTES_RE` (tokens accepted, documentation hosts exempt), and refuse when the set of ids read differs from the set requested. Failure modes: a binary path with no complete old id refuses with `<path> could not be matched in <patch name>`; output over the cap refuses through `_read`; unreadable output or a missing object refuses with `git objects could not be read back`. In `_scan_tracked`, after the staged-binary check (3042-3045), call it over the working and staged patches and raise `_Refuse("possible secret in the HEAD version of " + hit)`. Do not change `_git_object_hit`, `_object_hit` or the existing staged reason at 3009. Tests in `tests/worktree_cleanup/test_archive.py` after the gap 1 tests (MR section 5): the red test parametrized over deleted-working, deleted-staged and modified-working (the HEAD blob of `urlbin.dat` committed and pushed through `prep`), the two controls (clean deleted binary, documentation-host binary), and the edit of `test_deleted_and_staged_deleted_binary_files_are_checked_by_name_only` (near 1910-1920): replace `assert read == []` with one batch read of the shared HEAD blob and rename it as MR section 18 says, keeping its acceptance assertions.

Acceptance criteria:
T7.AC1: A deleted or modified binary whose HEAD blob holds a real-host password URL is refused with `possible secret in the HEAD version of <path>`; the red test fails on the parent commit and passes after (`./artifacts/t7-red.log`).
T7.AC2: A clean deleted binary and a documentation-host HEAD binary are accepted; `test_a_token_in_a_changed_binary_file_is_refused_by_name` (near 1923) passes unchanged.
T7.AC3: A save with no changed binary file and a save whose only changed binary is a newly added file (old id all zeros) are both accepted without an empty cat-file read: `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` is the unchanged text-only case and a new control test "a staged new binary only is saved" is the all-zero case (F1).
T7.AC4: `_git_object_hit` and `_object_hit` have no edit, and `cat-file --batch` is issued through the existing worktree shape with object ids on standard input.
Global constraints: 
## Constraints

- Scope: `scripts/worktree_cleanup.py` (save step only), `tests/worktree_cleanup/`, one test in `tests/commands/test_worktrees_command.py`, and two sentences of `docs/user-guide/commands.md`. Nothing else changes.
- MR in the tasks below means `.dev/brainstorms/20261204-091840-worktree-archive-secret-leak-gaps/merged-requirements.md`, the normative requirements the source design points at. It holds the exact regexes, probe table, tree-parser contract, reason strings, test names and test-list edits. "Design" means `./source.md`. Line numbers in `scripts/worktree_cleanup.py` and in the test files were read at commit 94f406cbd and still hold at the time of writing; re-read each range before editing it.
- The two Low findings of review 1206 (Augment on MR) are part of this plan and take precedence over MR where they differ. Finding one: the documentation-host exemption of MR section 4 allows at most nine labels before `.test`, `.example`, `.invalid` or `.localhost`, so a valid name such as `a.b.c.d.e.f.g.h.i.j.test` is refused; Task 5 widens the bound. Finding two: MR's sentence S for item 12 omits that `archive --as` also stops when the process scan fails; Task 13 uses the corrected sentence. The same review's High finding (the cut-tail pattern anchored at the start of the tail) was checked and does not reproduce, because the pattern has no start anchor and is applied with `search`; no task changes it.
- No `--force`, no `git branch -D`, no new file deletion in production code. Test fixtures act only inside their own temporary repositories.
- Every refusal reason names a path, a patch, a folder, a tree-entry part or an index part, never matched text.
- Each task lands as its own commit in task order. An extraction task is behaviour-preserving: every existing test passes unchanged. Each fix task holds its tests, and each of its red tests is run against the parent commit and observed failing before the fix is kept; the evidence goes to `./artifacts/` as the task says.
- Gates that every task must leave green: `uv run pytest tests/worktree_cleanup tests/commands`, `uv run ruff check`, `uv run ruff format --check src/ tests/`.
- One new git read shape (`ls-files -z --cached`, nested folders only) and one changed tail (`--root` on `_LOCAL_PATHS_TAIL`); no other git command or shape is added.
- Items 8, 10 and 11 of issue 1168 are closed as accepted with the one-line reasons of MR section 10 and change no code or test: a quoted non-ASCII staged binary path still refuses and names the path (Task 7 extends the same refusal to unstaged changes), a save with only local commits writes no paths file and its reader treats a missing file as empty, and an untracked or tracked `.superclaude/.gitignore` stays counted as saved state. Those reasons, the follow-up candidates of MR section 21 and the red-run evidence go into the pull request description; no follow-up issue is filed by this work.
Start sha: 2ad082ec8e413013a56f47347f899e9bc6177c10
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 8143806c8..e6d03520d 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -3140,6 +3140,51 @@ def _staged_binary_hit(
     return ids[hit] if hit else None
 
 
+def _old_binary_hit(
+    runner: Runner, worktree: str, sections: Sequence[tuple[str, bytes, Sequence[str]]]
+) -> str | None:
+    """The first changed binary path whose HEAD blob holds a URL password, or None.
+
+    Each section is (patch name, patch, binary paths of that patch). The HEAD blob of a
+    changed or deleted binary file is part of the saved ``--binary`` patch, so a password
+    URL in it is saved too (a token shape there is not looked for: the name rules and the
+    object scan already cover that). A documentation host does not count
+    (``_URL_CONTEXT_BYTES_RE``). Refuses a path that has no complete old id in its patch, and
+    a list of objects that could not be read back.
+    """
+    ids: dict[str, str] = {}
+    for name, patch, binary in sections:
+        blob_of = _index_blob_ids(patch, 0)
+        for path in binary:
+            blob = blob_of.get(path, "")
+            if not _OBJECT_ID_RE.fullmatch(blob):
+                raise _Refuse(f"{path} could not be matched in {name}")
+            if set(blob) <= {"0"}:  # a new file: nothing at HEAD to read
+                continue
+            ids.setdefault(blob, path)
+    if not ids:
+        return None
+    data = _read(
+        runner,
+        worktree,
+        ["cat-file", *_CAT_FILE_TAIL],
+        ("\n".join(ids) + "\n").encode("ascii"),
+    )
+    seen: set[str] = set()
+    try:
+        for oid, _type, start, stop in _batch_objects(data):
+            if oid not in ids:  # git answered for an id that was not asked for
+                raise _Refuse("git objects could not be read back")
+            seen.add(oid)
+            if _URL_CONTEXT_BYTES_RE.search(data, start, stop):
+                return ids[oid]
+    except ValueError:
+        raise _Refuse("git objects could not be read back") from None
+    if seen != set(ids):
+        raise _Refuse("git objects could not be read back")
+    return None
+
+
 def _context_has_url_password(patch: bytes) -> bool:
     """True when the unchanged or removed text of a patch holds a URL password.
 
@@ -3191,6 +3236,16 @@ def _scan_tracked(
         hit = _staged_binary_hit(runner, worktree, staged, binary_s)
         if hit:
             raise _Refuse(f"possible secret in {hit}")
+    old_hit = _old_binary_hit(
+        runner,
+        worktree,
+        (
+            (TRACKED_PATCH_NAME, working, binary_w),
+            (STAGED_PATCH_NAME, staged, binary_s),
+        ),
+    )
+    if old_hit:
+        raise _Refuse(f"possible secret in the HEAD version of {old_hit}")
 
 
 def _read_head(runner: Runner, worktree: str) -> str:

diff --git a/tests/worktree_cleanup/test_archive.py b/tests/worktree_cleanup/test_archive.py
index 66ec511b9..561df5740 100644
--- a/tests/worktree_cleanup/test_archive.py
+++ b/tests/worktree_cleanup/test_archive.py
@@ -2095,7 +2095,9 @@ def test_a_binary_file_changed_between_the_two_reads_is_refused(case, tmp_path,
     assert calls["n"] == 2
 
 
-def test_deleted_and_staged_deleted_binary_files_are_checked_by_name_only(wc, case):
+def test_deleted_binary_files_are_name_checked_and_their_head_blobs_scanned_for_urls_only(
+    wc, case
+):
     prep(case)
     os.remove(
         case.path / "tokenbin.dat"
@@ -2105,7 +2107,9 @@ def test_deleted_and_staged_deleted_binary_files_are_checked_by_name_only(wc, ca
     assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
     assert work.paths == ("tokenbin.dat", "tokenbin2.dat")
     read = [c.argv for c in case.runner.commands if c.argv[1] == "cat-file"]
-    assert read == []  # the staged deletion has an all-zero blob id and is never read
+    # the staged deletion has an all-zero new blob id and is never read; the one HEAD blob
+    # both files share is read once (a token shape there is not refused, only a URL password)
+    assert read == [["git", "cat-file", "--batch"]]
 
 
 @pytest.mark.parametrize("how", ["working", "staged-restored"])
@@ -2421,6 +2425,96 @@ def test_a_documentation_host_password_still_refuses_outside_context_lines(
         assert scan(case, folder) == "possible secret in .dev/nested/.git/config"
 
 
+HEAD_REASON = "saved copy failed: possible secret in the HEAD version of "
+HEAD_URL_BIN = b"\x00\x01head https://user:hunter2pass@db.corp.internal/r\x00"
+HEAD_DOC_BIN = b"\x00\x01head https://user:pw@localhost/r\x00"
+CAT_FILE_BATCH = ["git", "cat-file", "--batch"]
+
+
+def _cat_file_reads(case):
+    return [c.argv for c in case.runner.commands if c.argv[1] == "cat-file"]
+
+
+@pytest.mark.parametrize(
+    "how", ["deleted-working", "deleted-staged", "modified-working"]
+)
+def test_a_url_password_in_the_head_version_of_a_changed_binary_file_is_refused(
+    case, tmp_path, how
+):
+    (case.repo.main / "urlbin.dat").write_bytes(
+        HEAD_URL_BIN
+    )  # committed and pushed by prep
+    prep(case)
+    path = case.path / "urlbin.dat"
+    if how == "deleted-working":
+        os.remove(path)
+    elif how == "deleted-staged":
+        git_in(case.path, "rm", "-q", "urlbin.dat")
+    else:
+        path.write_bytes(b"\x00\x01clean edit\x00")
+    cached = ["--cached"] if how == "deleted-staged" else []
+    numstat = raw_git(
+        case.path, "diff", "--numstat", "-z", "--no-renames", *cached, "HEAD"
+    )
+    assert numstat == b"-\t-\t" + b"urlbin.dat\0"  # git counts it as binary
+    assert b"hunter2pass" in raw_git(case.path, "show", "HEAD:urlbin.dat")
+    reason = refused(case, tmp_path, "hunter2pass")
+    assert reason == HEAD_REASON + "urlbin.dat"
+    assert not Path(case.clone).exists()
+
+
+@pytest.mark.parametrize(
+    "name, data", [("bin.dat", None), ("docbin.dat", HEAD_DOC_BIN)]
+)
+def test_a_deleted_binary_file_without_a_real_url_password_is_saved(
+    wc, case, name, data
+):
+    if data is not None:
+        (case.repo.main / name).write_bytes(data)  # a documentation host: not a secret
+    prep(case)
+    os.remove(case.path / name)
+    work = read_work(case)
+    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
+    assert work.paths == (name,)
+    assert _cat_file_reads(case) == [CAT_FILE_BATCH]  # the one HEAD blob, read once
+
+
+def test_a_staged_new_binary_only_is_saved_with_one_read_of_its_blob(wc, case):
+    prep(case)
+    (case.path / "fresh.dat").write_bytes(b"\x00\x03fresh")
+    git_in(case.path, "add", "fresh.dat")  # old id all zeros in both patches
+    work = read_work(case)
+    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
+    assert work.paths == ("fresh.dat",)
+    assert _cat_file_reads(case) == [
+        CAT_FILE_BATCH
+    ]  # the staged blob; no empty second read
+
+
+def test_a_text_only_save_reads_no_object(wc, case):
+    prep(case)
+    (case.path / "tracked.txt").write_bytes(b"one\ntwo\nthree\nfour\n")
+    work = read_work(case)
+    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
+    assert _cat_file_reads(case) == []
+
+
+def test_old_binary_hit_refuses_what_it_cannot_match_or_read_back(wc, case):
+    prep(case)
+    runner, tree = case.runner, str(case.path)
+    name = wc.TRACKED_PATCH_NAME
+    none = (name, b"", ["x.dat"])  # no section for the path at all
+    with pytest.raises(wc._Refuse, match=f"x.dat could not be matched in {name}"):
+        wc._old_binary_hit(runner, tree, [none])
+    zeros, ghost = "0" * 40, "1" * 40  # an object that is not in the repository
+    patch = f"diff --git a/x.dat b/x.dat\nindex {ghost}..{zeros} 100644\n".encode()
+    with pytest.raises(wc._Refuse, match="git objects could not be read back"):
+        wc._old_binary_hit(runner, tree, [(name, patch, ["x.dat"])])
+    assert (
+        wc._old_binary_hit(runner, tree, [(name, b"", [])]) is None
+    )  # nothing to read
+
+
 def test_a_secret_named_file_whose_bytes_equal_another_committed_file_is_refused(
     case, tmp_path
 ):

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t7-red.log (full contents, line-numbered) ===
1	_ test_a_url_password_in_the_head_version_of_a_changed_binary_file_is_refused[modified-working] _
2	tests/worktree_cleanup/test_archive.py:2455: in test_a_url_password_in_the_head_version_of_a_changed_binary_file_is_refused
3	    reason = refused(case, tmp_path, "hunter2pass")
4	             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
5	tests/worktree_cleanup/test_archive.py:1877: in refused
6	    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
7	E   AssertionError: assert (False)
8	E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/urlbin.dat b/urlbin.dat\nindex 6031321041b3d9fde37ebdd5db7b7f0701d4440a..59d...c98ae7825991be61a26aa228360842a3e2', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
9	E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
10	E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x799faf0a9ed0>.wc
11	_ test_a_deleted_binary_file_without_a_real_url_password_is_saved[bin.dat-None] _
12	tests/worktree_cleanup/test_archive.py:2469: in test_a_deleted_binary_file_without_a_real_url_password_is_saved
13	    assert _cat_file_reads(case) == [CAT_FILE_BATCH]  # the one HEAD blob, read once
14	    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
15	E   AssertionError: assert [] == [['git', 'cat...', '--batch']]
16	E     
17	E     Right contains one more item: ['git', 'cat-file', '--batch']
18	E     Use -v to get more diff
19	_ test_a_deleted_binary_file_without_a_real_url_password_is_saved[docbin.dat-\x00\x01head https://user:pw@localhost/r\x00] _
20	tests/worktree_cleanup/test_archive.py:2469: in test_a_deleted_binary_file_without_a_real_url_password_is_saved
21	    assert _cat_file_reads(case) == [CAT_FILE_BATCH]  # the one HEAD blob, read once
22	    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
23	E   AssertionError: assert [] == [['git', 'cat...', '--batch']]
24	E     
25	E     Right contains one more item: ['git', 'cat-file', '--batch']
26	E     Use -v to get more diff
27	________ test_old_binary_hit_refuses_what_it_cannot_match_or_read_back _________
28	tests/worktree_cleanup/test_archive.py:2496: in test_old_binary_hit_refuses_what_it_cannot_match_or_read_back
29	    wc._old_binary_hit(runner, tree, [none])
30	    ^^^^^^^^^^^^^^^^^^
31	E   AttributeError: module 'worktree_cleanup' has no attribute '_old_binary_hit'
32	=========================== short test summary info ============================
33	FAILED tests/worktree_cleanup/test_archive.py::test_deleted_binary_files_are_name_checked_and_their_head_blobs_scanned_for_urls_only
34	FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_in_the_head_version_of_a_changed_binary_file_is_refused[deleted-working]
35	FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_in_the_head_version_of_a_changed_binary_file_is_refused[deleted-staged]
36	FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_in_the_head_version_of_a_changed_binary_file_is_refused[modified-working]
37	FAILED tests/worktree_cleanup/test_archive.py::test_a_deleted_binary_file_without_a_real_url_password_is_saved[bin.dat-None]
38	FAILED tests/worktree_cleanup/test_archive.py::test_a_deleted_binary_file_without_a_real_url_password_is_saved[docbin.dat-\x00\x01head https://user:pw@localhost/r\x00]
39	FAILED tests/worktree_cleanup/test_archive.py::test_old_binary_hit_refuses_what_it_cannot_match_or_read_back
40	================= 7 failed, 2 passed, 228 deselected in 20.52s =================
41	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t7-test.log (full contents, line-numbered) ===
1	tests/commands/test_help_text_fixes.py .................                 [ 76%]
2	tests/commands/test_impact_command.py .................................. [ 79%]
3	...............................................                          [ 82%]
4	tests/commands/test_issue_command.py ................................... [ 85%]
5	.............................                                            [ 87%]
6	tests/commands/test_pragmatic_plain_english.py .....                     [ 87%]
7	tests/commands/test_research_command.py ..                               [ 87%]
8	tests/commands/test_routing_plugin_parity.py ......                      [ 88%]
9	tests/commands/test_sweep_command.py ................................... [ 90%]
10	........................................................................ [ 95%]
11	..............                                                           [ 96%]
12	tests/commands/test_workflow_command.py .......................          [ 98%]
13	tests/commands/test_worktrees_command.py ...................             [100%]
14	
15	======================= 1377 passed in 66.47s (0:01:06) ========================
16	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbol `_scan_tracked` (graph row at scripts/worktree_cleanup.py:3358, call site confirmed by Grep): `_read_unshared` in scripts/worktree_cleanup.py; it passes the working patch, staged patch and path list and is not edited. New symbol `_old_binary_hit` has one caller, `_scan_tracked`. Reused unchanged: `_index_blob_ids` (T6), `_batch_objects` (T1), `_read`, `_URL_CONTEXT_BYTES_RE` (T5); `_git_object_hit` and `_object_hit` are not edited.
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
