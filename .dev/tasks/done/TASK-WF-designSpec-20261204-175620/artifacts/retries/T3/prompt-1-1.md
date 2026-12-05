77861a3461d76e527f5eb60e34da4cff03f23fdf
Review one task for spec compliance.

Task brief: 
T3: Refuse an index-only nested path that shares a blob (gap 4)
Depends on: Task 2

Edit `scripts/worktree_cleanup.py`. In `scan_nested_repos`, inside the existing `try` (2649-2671), add `runner.run(["git", "ls-files", "-z", "--cached"], cwd=folder, binary=True)`, add its return code to the failure check (2672-2677), and after the Task 2 tree check split its output on NUL, skip empty records and refuse on the first `_secret_name_part(os.fsdecode(raw))` with `possible secret in <folder>: a secret-named path in its index (<part>)`. Add `("ls-files", ("-z", "--cached"))` to `_NESTED_READ_TAILS` (341-347); `Runner._check_git_save` (541-546) then refuses the call outside a registered nested folder before the generic table is read. Edit `tests/worktree_cleanup/test_runner.py`: append `["ls-files", "-z", "--cached"]` to `NESTED_READS` (600-613); add a nested-only `ls-files` entry to the refused list of `test_a_new_shape_with_an_added_flag_or_another_ref_is_refused` (647-695) after the `cat-file` entry near 694; do not add it to `WORKTREE_READS`, `WORKTREE_WITH_INPUT` or the generic list near 518. Edit `tests/worktree_cleanup/test_archive.py`: add the index-only test parametrized over `secrets.json` and `secrets/a.txt` (committed `a.txt` blob reused through `update-index --add --cacheinfo`, no working file), the newline-name test, and the clean repeated-blob control (MR section 8); extend `test_a_failing_scan_command_refuses_the_save` (1446) with an `ls-files` case and the handler condition near 1450; add the `ls-files` assertion to `test_nested_scans_run_only_through_the_registered_nested_shapes` (1501).

Acceptance criteria:
T3.AC1: An index-only `secrets.json` or `secrets/a.txt` that shares a blob with a committed file is refused with the index reason; the red test asserts in-fixture that the name is absent from the `rev-list --indexed-objects` and `log` outputs, fails on the parent commit, and passes after the change (`./artifacts/t3-red.log`).
T3.AC2: The clean repeated-blob control is accepted, and a failing or oversized `ls-files` read refuses with `git failed` or `its git output is too large`.
T3.AC3: The runner accepts `ls-files -z --cached` only in a registered nested folder: accepted there, refused in the worktree, in an unregistered folder, with no folder, and with an added flag.
T3.AC4: `_GIT_READ_SHAPES` and every other tail are unchanged.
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
Start sha: 77861a3461d76e527f5eb60e34da4cff03f23fdf
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 4f0980150..b9badaf8d 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -343,6 +343,7 @@ _NESTED_READ_TAILS: frozenset[tuple[str, tuple[str, ...]]] = frozenset(
         ("log", _NESTED_PATHS_TAIL),
         ("cat-file", ("--batch-all-objects", "--batch")),
         ("rev-list", ("--objects", "--all", "--reflog", "--indexed-objects")),
+        ("ls-files", ("-z", "--cached")),  # every index path, names a shared blob hides
     }
 )
 _OBJECT_ID_RE = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
@@ -2732,12 +2733,16 @@ def scan_nested_repos(
             history = runner.run(
                 ["git", "log", *_NESTED_PATHS_TAIL], cwd=folder, binary=True
             )
+            index = runner.run(
+                ["git", "ls-files", "-z", "--cached"], cwd=folder, binary=True
+            )
         except RefusedCommand:
             return f"{name} could not be scanned (its git output is too large)"
         if (
             objects.returncode != 0
             or listing.returncode != 0
             or history.returncode != 0
+            or index.returncode != 0
         ):
             return f"{name} could not be scanned (git failed)"
         oid, readable, ids = _git_object_hit(objects.stdout_bytes or b"")
@@ -2761,6 +2766,10 @@ def scan_nested_repos(
             return f"{name} could not be scanned (a tree object could not be read)"
         if part:
             return f"possible secret in {name}: a secret-named path in its history ({part})"
+        for raw in (index.stdout_bytes or b"").split(b"\0"):  # -z: names verbatim
+            part = _secret_name_part(os.fsdecode(raw)) if raw else None
+            if part:
+                return f"possible secret in {name}: a secret-named path in its index ({part})"
         problem = _scan_git_folder(gitdir, name, ids)
         if problem:
             return problem

diff --git a/tests/worktree_cleanup/test_archive.py b/tests/worktree_cleanup/test_archive.py
index 55c7238bb..7fbc728c3 100644
--- a/tests/worktree_cleanup/test_archive.py
+++ b/tests/worktree_cleanup/test_archive.py
@@ -1403,6 +1403,53 @@ def test_a_tree_object_that_cannot_be_parsed_refuses_the_save_with_the_exact_rea
     )
 
 
+def _index_only_path(case, name):
+    """A nested repository whose index holds ``name`` sharing the blob of ``a.txt``."""
+    folder = make_nested(case)
+    blob = git_in(folder, "hash-object", "-w", str(folder / "a.txt")).strip()
+    git_in(folder, "update-index", "--add", "--cacheinfo", f"100644,{blob},{name}")
+    return folder  # no working file, no write-tree, no commit
+
+
+@pytest.mark.parametrize(
+    "name, part",
+    [("secrets.json", "secrets.json"), ("secrets/a.txt", "secrets")],
+)
+def test_an_index_only_secret_named_path_sharing_a_blob_refuses_the_save_by_name(
+    case, name, part
+):
+    folder = _index_only_path(case, name)
+    index = raw_git(folder, "ls-files", "-z", "--cached")
+    assert b"a.txt" in index and name.encode() in index
+    listing = raw_git(
+        folder, "rev-list", "--objects", "--all", "--reflog", "--indexed-objects"
+    )
+    history = raw_git(folder, "log", *case.wc._NESTED_PATHS_TAIL)
+    assert name.encode() not in listing and name.encode() not in history
+    reason = (
+        f"possible secret in .dev/nested: a secret-named path in its index ({part})"
+    )
+    assert scan(case, folder) == reason
+    result = case.run()
+    assert not result.ok and not Path(case.clone).exists()
+
+
+def test_an_index_name_holding_a_newline_refuses_with_a_single_line_reason(case):
+    try:
+        folder = _index_only_path(case, "docs\n.env")
+    except subprocess.CalledProcessError as exc:  # a git that rejects such a path
+        pytest.skip(f"update-index refused a newline in a path: {exc.returncode}")
+    reason = scan(case, folder)
+    assert reason is not None and "\n" not in reason
+    assert reason.endswith("a secret-named path in its index (.env)")
+
+
+def test_a_clean_index_only_path_sharing_a_blob_is_not_refused(case):
+    folder = _index_only_path(case, "b.txt")
+    assert b"b.txt" in raw_git(folder, "ls-files", "-z", "--cached")
+    assert scan(case, folder) is None
+
+
 @pytest.mark.parametrize("kind", ["gitfile", "modules", "worktrees", "alternates"])
 def test_a_nested_git_folder_that_has_another_object_store_is_refused(case, kind):
     import shutil
@@ -1580,12 +1627,14 @@ def test_a_file_named_like_a_loose_object_that_cat_file_did_not_list_refuses_the
     assert scan(case, folder) == UNREAD
 
 
-@pytest.mark.parametrize("failing", ["cat-file", "rev-list"])
+@pytest.mark.parametrize("failing", ["cat-file", "rev-list", "ls-files"])
 def test_a_failing_scan_command_refuses_the_save(
     wc, runner_cls, throwaway_repo, evidence_bare, tmp_path, failing
 ):
     def handler(argv, cwd):
-        if failing in argv and ("--indexed-objects" in argv or "--batch" in argv):
+        if failing in argv and (
+            "--indexed-objects" in argv or "--batch" in argv or "--cached" in argv
+        ):
             return _result(wc, 1, "", "boom")
         return None
 
@@ -1644,6 +1693,7 @@ def test_nested_scans_run_only_through_the_registered_nested_shapes(case):
     assert (
         "git", "rev-list", "--objects", "--all", "--reflog", "--indexed-objects",
     ) in shapes  # fmt: skip
+    assert ("git", "ls-files", "-z", "--cached") in shapes
     assert os.path.realpath(folder) in case.runner.nested
 
 

diff --git a/tests/worktree_cleanup/test_runner.py b/tests/worktree_cleanup/test_runner.py
index 00df6fe6a..c2d75b072 100644
--- a/tests/worktree_cleanup/test_runner.py
+++ b/tests/worktree_cleanup/test_runner.py
@@ -610,6 +610,7 @@ NESTED_READS = [
         "--all",
         "--reflog",
     ],
+    ["ls-files", "-z", "--cached"],
 ]
 IDS = (OID + "\n" + OID256 + "\n").encode()
 PATCH = b"diff --git a/f b/f\n"
@@ -692,6 +693,7 @@ def test_a_new_shape_with_an_added_flag_or_another_ref_is_refused(wc, folders):
         ["cat-file", "--batch", "--follow-symlinks"],
         ["cat-file", "-p", "HEAD"],
         ["cat-file", "--batch-all-objects", "--batch"],  # nested only
+        ["ls-files", "-z", "--cached"],  # nested only
     ]
     for tail in bad:
         with pytest.raises(wc.RefusedCommand):

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t3-red.log (full contents, line-numbered) ===
1	============================= test session starts ==============================
2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
3	SuperClaude: 6.1.0
4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
5	configfile: pyproject.toml
6	plugins: anyio-4.16.0, superclaude-6.1.0
7	collected 337 items / 327 deselected / 10 selected
8	
9	tests/worktree_cleanup/test_archive.py FFF...FF                          [ 80%]
10	tests/worktree_cleanup/test_runner.py FF                                 [100%]
11	
12	=================================== FAILURES ===================================
13	_ test_an_index_only_secret_named_path_sharing_a_blob_refuses_the_save_by_name[secrets.json-secrets.json] _
14	tests/worktree_cleanup/test_archive.py:1430: in test_an_index_only_secret_named_path_sharing_a_blob_refuses_the_save_by_name
15	    assert scan(case, folder) == reason
16	E   AssertionError: assert None == 'possible secret in .dev/nested: a secret-named path in its index (secrets.json)'
17	E    +  where None = scan(<tests.worktree_cleanup.test_archive.Case object at 0x76fd492ce010>, PosixPath('/tmp/pytest-of-coder/pytest-1789/test_an_index_only_secret_name0/repo/wts/topic/.dev/nested'))
18	_ test_an_index_only_secret_named_path_sharing_a_blob_refuses_the_save_by_name[secrets/a.txt-secrets] _
19	tests/worktree_cleanup/test_archive.py:1430: in test_an_index_only_secret_named_path_sharing_a_blob_refuses_the_save_by_name
20	    assert scan(case, folder) == reason
21	E   AssertionError: assert None == 'possible secret in .dev/nested: a secret-named path in its index (secrets)'
22	E    +  where None = scan(<tests.worktree_cleanup.test_archive.Case object at 0x76fd4a22fc90>, PosixPath('/tmp/pytest-of-coder/pytest-1789/test_an_index_only_secret_name1/repo/wts/topic/.dev/nested'))
23	____ test_an_index_name_holding_a_newline_refuses_with_a_single_line_reason ____
24	tests/worktree_cleanup/test_archive.py:1441: in test_an_index_name_holding_a_newline_refuses_with_a_single_line_reason
25	    assert reason is not None and "\n" not in reason
26	E   assert (None is not None)
27	____________ test_a_failing_scan_command_refuses_the_save[ls-files] ____________
28	tests/worktree_cleanup/test_archive.py:1648: in test_a_failing_scan_command_refuses_the_save
29	    assert scan(c, c.path / ".dev" / "nested") == (
30	E   AssertionError: assert None == '.dev/nested could not be scanned (git failed)'
31	E    +  where None = scan(<tests.worktree_cleanup.test_archive.Case object at 0x76fd48bfc550>, ((PosixPath('/tmp/pytest-of-coder/pytest-1789/test_a_failing_scan_command_re2/repo/wts/topic') / '.dev') / 'nested'))
32	E    +    where PosixPath('/tmp/pytest-of-coder/pytest-1789/test_a_failing_scan_command_re2/repo/wts/topic') = <tests.worktree_cleanup.test_archive.Case object at 0x76fd48bfc550>.path
33	_______ test_nested_scans_run_only_through_the_registered_nested_shapes ________
34	tests/worktree_cleanup/test_archive.py:1694: in test_nested_scans_run_only_through_the_registered_nested_shapes
35	    assert ("git", "ls-files", "-z", "--cached") in shapes
36	E   AssertionError: assert ('git', 'ls-files', '-z', '--cached') in [('git', 'cat-file', '--batch-all-objects', '--batch'), ('git', 'rev-list', '--objects', '--all', '--reflog', '--indexed-objects'), ('git', 'log', '--format=', '--name-only', '-z', '--no-renames', ...)]
37	________ test_a_new_shape_with_an_added_flag_or_another_ref_is_refused _________
38	tests/worktree_cleanup/test_runner.py:699: in test_a_new_shape_with_an_added_flag_or_another_ref_is_refused
39	    with pytest.raises(wc.RefusedCommand):
40	E   Failed: DID NOT RAISE RefusedCommand
41	_________ test_nested_read_shapes_only_for_a_registered_nested_folder __________
42	tests/worktree_cleanup/test_runner.py:736: in test_nested_read_shapes_only_for_a_registered_nested_folder
43	    with pytest.raises(wc.RefusedCommand):
44	E   Failed: DID NOT RAISE RefusedCommand
45	=========================== short test summary info ============================
46	FAILED tests/worktree_cleanup/test_archive.py::test_an_index_only_secret_named_path_sharing_a_blob_refuses_the_save_by_name[secrets.json-secrets.json]
47	FAILED tests/worktree_cleanup/test_archive.py::test_an_index_only_secret_named_path_sharing_a_blob_refuses_the_save_by_name[secrets/a.txt-secrets]
48	FAILED tests/worktree_cleanup/test_archive.py::test_an_index_name_holding_a_newline_refuses_with_a_single_line_reason
49	FAILED tests/worktree_cleanup/test_archive.py::test_a_failing_scan_command_refuses_the_save[ls-files]
50	FAILED tests/worktree_cleanup/test_archive.py::test_nested_scans_run_only_through_the_registered_nested_shapes
51	FAILED tests/worktree_cleanup/test_runner.py::test_a_new_shape_with_an_added_flag_or_another_ref_is_refused
52	FAILED tests/worktree_cleanup/test_runner.py::test_nested_read_shapes_only_for_a_registered_nested_folder
53	================= 7 failed, 3 passed, 327 deselected in 1.74s ==================
54	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t3-green.log (full contents, line-numbered) ===
1	============================= test session starts ==============================
2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
3	SuperClaude: 6.1.0
4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
5	configfile: pyproject.toml
6	plugins: anyio-4.16.0, superclaude-6.1.0
7	collected 337 items / 327 deselected / 10 selected
8	
9	tests/worktree_cleanup/test_archive.py ........                          [ 80%]
10	tests/worktree_cleanup/test_runner.py ..                                 [100%]
11	
12	====================== 10 passed, 327 deselected in 7.19s ======================
13	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t3-test.log (full contents, line-numbered) ===
1	============================= test session starts ==============================
2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
3	SuperClaude: 6.1.0
4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
5	configfile: pyproject.toml
6	plugins: anyio-4.16.0, superclaude-6.1.0
7	collected 1329 items
8	
9	tests/worktree_cleanup/test_archive.py ................................. [  2%]
10	........................................................................ [  7%]
11	........................................................................ [ 13%]
12	............                                                             [ 14%]
13	tests/worktree_cleanup/test_automation_definition.py .........           [ 14%]
14	tests/worktree_cleanup/test_facts.py ................................... [ 17%]
15	..............................................................           [ 22%]
16	tests/worktree_cleanup/test_git_facts.py .................               [ 23%]
17	tests/worktree_cleanup/test_pipeline.py ..................               [ 24%]
18	tests/worktree_cleanup/test_removal.py ................................. [ 27%]
19	....................                                                     [ 28%]
20	tests/worktree_cleanup/test_rules.py ................................... [ 31%]
21	........................................................................ [ 36%]
22	........................................................                 [ 41%]
23	tests/worktree_cleanup/test_runner.py .................................. [ 43%]
24	........................................................................ [ 49%]
25	..........................................                               [ 52%]
26	tests/worktree_cleanup/test_safety.py .................................. [ 54%]
27	........................................................                 [ 58%]
28	tests/worktree_cleanup/test_verbs.py ................................... [ 61%]
29	................................................                         [ 65%]
30	tests/commands/test_auggie_review_remediation_chain.py ............      [ 66%]
31	tests/commands/test_auggie_review_revagent.py ............               [ 67%]
32	tests/commands/test_closeout_command.py ..........                       [ 67%]
33	tests/commands/test_coordinator_command.py ...........                   [ 68%]
34	tests/commands/test_frontmatter_delimiters.py .                          [ 68%]
35	tests/commands/test_git_command.py ....................                  [ 70%]
36	tests/commands/test_graph_command.py ................................... [ 72%]
37	.................                                                        [ 74%]
38	tests/commands/test_help_command.py ......                               [ 74%]
39	tests/commands/test_help_text_fixes.py .................                 [ 75%]
40	tests/commands/test_impact_command.py .................................. [ 78%]
41	...............................................                          [ 81%]
42	tests/commands/test_issue_command.py ................................... [ 84%]
43	.............................                                            [ 86%]
44	tests/commands/test_pragmatic_plain_english.py .....                     [ 87%]
45	tests/commands/test_research_command.py ..                               [ 87%]
46	tests/commands/test_routing_plugin_parity.py ......                      [ 87%]
47	tests/commands/test_sweep_command.py ................................... [ 90%]
48	........................................................................ [ 95%]
49	..............                                                           [ 96%]
50	tests/commands/test_workflow_command.py .......................          [ 98%]
51	tests/commands/test_worktrees_command.py ...................             [100%]
52	
53	======================= 1329 passed in 65.13s (0:01:05) ========================
54	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (confirmed by Grep at the sites): `_NESTED_READ_TAILS` is read by `Runner._check_git_save` (scripts/worktree_cleanup.py, nested branch, inside the touched file); `scan_nested_repos` has one caller, `archive_worktree` (same file). Test files that reference the shape lists: tests/worktree_cleanup/test_runner.py (touched) and test_archive.py (touched); no dependent outside the touched files.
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
