7002fa4996ec36a1d17612d16c7fc0b0e08a9c23
Review one task for spec compliance.

Task brief: 
T11: Refuse a secret-named link in a nested `.git` (item 5) and record item 7
Edit `scripts/worktree_cleanup.py`. In `_scan_git_folder` (2699-2731), the link branch outside `objects/` (2715-2720) also refuses when `SECRET_NAME_RE.search(rel)` matches, with the existing reason `possible secret in <folder>/.git/<rel>`; links inside `objects/` keep refusing first (2713-2714). Append to the `shortcut:` text of `_unread_git_data` (2600-2608, caller `_scan_git_folder` 2727) the sentence `A loose file named by the id of an object cat-file listed is taken as that object without decoding it, so a hand-made file holding other bytes under that id is not scanned as git data (item 7 of issue 1168, accepted: it must be made on purpose).` Add `test_a_secret_named_link_in_a_nested_git_folder_refuses_the_save_by_name` after `tests/worktree_cleanup/test_archive.py` line 1402 (a link `.git/id_rsa` to a plain target refuses with `possible secret in .dev/nested/.git/id_rsa`, and a link `.git/plain-link` to the same target is accepted).

Acceptance criteria:
T11.AC1: The secret-named link is refused by name although its text holds no token; the test fails on the parent commit and passes after (`./artifacts/t11-red.log`), and the benign link control is accepted.
T11.AC2: `test_a_link_under_objects_refuses_the_save` (near 1373) and `test_a_link_outside_objects_is_scanned_by_its_text_only` (near 1393) pass unchanged.
T11.AC3: Item 7 is closed by the comment sentence alone; no test and no code change for it.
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
Start sha: 7002fa4996ec36a1d17612d16c7fc0b0e08a9c23
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index c3facdb9e..59c78d0b7 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -2644,7 +2644,10 @@ def _unread_git_data(gitdir: str, rel: str, ids: set[str]) -> bool:
     shortcut: a valid pack that has its .idx could hide extra bytes the index never points
     to (closing that needs git verify-pack, which is not an allowed command), and a stray
     file compressed with gzip or another non-git format is scanned only as raw bytes, the
-    same limit every top-level saved file already has.
+    same limit every top-level saved file already has. A loose file named by the id of an
+    object cat-file listed is taken as that object without decoding it, so a hand-made file
+    holding other bytes under that id is not scanned as git data (item 7 of issue 1168,
+    accepted: it must be made on purpose).
     """
     if not _looks_like_git_data(os.path.join(gitdir, rel.replace("/", os.sep))):
         return False
@@ -2817,8 +2820,10 @@ def _scan_git_folder(gitdir: str, name: str, ids: set[str]) -> str | None:
                     if in_objects:
                         return f"{name} has a link or special file in .git/objects"
                     text = os.fsencode(os.readlink(full))
-                    if _bytes_have_secret(text) or _URL_CREDENTIAL_BYTES_RE.search(
-                        text
+                    if (
+                        SECRET_NAME_RE.search(rel)
+                        or _bytes_have_secret(text)
+                        or _URL_CREDENTIAL_BYTES_RE.search(text)
                     ):
                         return f"possible secret in {name}/.git/{rel}"
                     continue

diff --git a/tests/worktree_cleanup/test_archive.py b/tests/worktree_cleanup/test_archive.py
index fbcd4db2f..5fb6d6a61 100644
--- a/tests/worktree_cleanup/test_archive.py
+++ b/tests/worktree_cleanup/test_archive.py
@@ -1617,6 +1617,17 @@ def test_a_link_outside_objects_is_scanned_by_its_text_only(case, tmp_path):
     assert scan(case, folder) == "possible secret in .dev/nested/.git/url-link"
 
 
+def test_a_secret_named_link_in_a_nested_git_folder_refuses_the_save_by_name(
+    case, tmp_path
+):
+    folder = make_nested(case)
+    target = write(tmp_path / "plain.txt", "harmless\n")
+    (folder / ".git" / "plain-link").symlink_to(target)  # a benign name and plain text
+    assert scan(case, folder) is None
+    (folder / ".git" / "id_rsa").symlink_to(target)  # the text holds no token shape
+    assert scan(case, folder) == "possible secret in .dev/nested/.git/id_rsa"
+
+
 UNREAD = ".dev/nested has git data in .git/objects that git did not read"
 
 

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t11-red.log (full contents, line-numbered) ===
1	plugins: anyio-4.16.0, superclaude-6.1.0
2	collected 247 items / 243 deselected / 4 selected
3	
4	tests/worktree_cleanup/test_archive.py ...F                              [100%]
5	
6	=================================== FAILURES ===================================
7	___ test_a_secret_named_link_in_a_nested_git_folder_refuses_the_save_by_name ___
8	tests/worktree_cleanup/test_archive.py:1628: in test_a_secret_named_link_in_a_nested_git_folder_refuses_the_save_by_name
9	    assert scan(case, folder) == "possible secret in .dev/nested/.git/id_rsa"
10	E   AssertionError: assert None == 'possible secret in .dev/nested/.git/id_rsa'
11	E    +  where None = scan(<tests.worktree_cleanup.test_archive.Case object at 0x7f96e5ca6950>, PosixPath('/tmp/pytest-of-coder/pytest-1827/test_a_secret_named_link_in_a_0/repo/wts/topic/.dev/nested'))
12	=========================== short test summary info ============================
13	FAILED tests/worktree_cleanup/test_archive.py::test_a_secret_named_link_in_a_nested_git_folder_refuses_the_save_by_name
14	================= 1 failed, 3 passed, 243 deselected in 8.76s ==================
15	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t11-test.log (full contents, line-numbered) ===
1	tests/commands/test_routing_plugin_parity.py ......                      [ 88%]
2	tests/commands/test_sweep_command.py ................................... [ 90%]
3	........................................................................ [ 95%]
4	..............                                                           [ 96%]
5	tests/commands/test_workflow_command.py .......................          [ 98%]
6	tests/commands/test_worktrees_command.py ...................             [100%]
7	
8	======================= 1387 passed in 69.74s (0:01:09) ========================
9	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbol `_scan_git_folder` (call site confirmed by Grep in scripts/worktree_cleanup.py): `scan_nested_repos` calls it once per nested folder with the folder name and the object ids; that caller is not edited. `_unread_git_data` is changed only in its docstring; its one caller is `_scan_git_folder`.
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
