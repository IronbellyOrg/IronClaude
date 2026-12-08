3a015154c1956c950adffa07e564064e7087c099
Review one task for spec compliance.

Task brief: 
T9: Refuse a URL password in an unstaged binary change (gap 2)
Depends on: Task 8

Edit `scripts/worktree_cleanup.py`. In the unstaged-binary loop of `_scan_tracked` (3036-3041) replace `first_secret(worktree, [path])` with `file_has_secret(os.path.join(worktree, path), urls=True)` (the path was already name-checked at 3023-3027, and a vanished file still raises `OSError` and refuses as today). Leave `first_secret` (2425-2430) code unchanged and add the comment `# shortcut: saved .dev and .superclaude files get name and token checks only, no URL-password check, so a real password pasted into a note is copied to the evidence repo; add urls=True here once the follow-up chooses between refusing, warning and a per-note allow marker.` Add tests to `tests/worktree_cleanup/test_archive.py` next to line 1923 (MR section 6): `test_a_url_password_in_an_unstaged_binary_change_is_refused` parametrized over in-block and across the 1 MiB edge and over working and staged-restored (`bin2.dat`, asserting the `-\t-` numstat precondition and `saved copy failed: possible secret in bin2.dat`), the clean control, and the link-text unit test near line 1010 (default token-only, `urls=True` checks link text, target never opened).

Acceptance criteria:
T9.AC1: An unstaged binary change holding a real-host password URL is refused by path with no evidence clone created; the working cases fail on the parent commit and pass after (`./artifacts/t9-red.log`), the staged-restored case is a guard that passes before and after.
T9.AC2: A clean unstaged binary change is saved, and untracked or ignored `.dev` notes holding a URL are still not refused (`file_has_secret` default stays token-only).
T9.AC3: The refusal reason is the path only.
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
Start sha: 3a015154c1956c950adffa07e564064e7087c099
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 49452cf67..a223226e6 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -2420,6 +2420,7 @@ def file_has_secret(path: str, *, urls: bool = False) -> bool:
 def first_secret(worktree: str, rels: Sequence[str]) -> str | None:
     """The first saved path whose name or content looks like a secret, else None."""
     for rel in rels:
+        # shortcut: saved .dev and .superclaude files get name and token checks only, no URL-password check, so a real password pasted into a note is copied to the evidence repo; add urls=True here once the follow-up chooses between refusing, warning and a per-note allow marker.
         if SECRET_NAME_RE.search(rel) or file_has_secret(os.path.join(worktree, rel)):
             return rel
     return None
@@ -3225,9 +3226,9 @@ def _scan_tracked(
     )
     for path in binary_w:
         # a path gone from the working tree is a deletion: its name is checked, it is never read
-        if os.path.lexists(os.path.join(worktree, path)) and first_secret(
-            worktree, [path]
-        ):
+        # (its name was checked above; a file that vanishes before the read raises OSError and refuses)
+        full = os.path.join(worktree, path)
+        if os.path.lexists(full) and file_has_secret(full, urls=True):
             raise _Refuse(f"possible secret in {path}")
     if binary_s:
         hit = _staged_binary_hit(runner, worktree, staged, binary_s)

diff --git a/tests/worktree_cleanup/test_archive.py b/tests/worktree_cleanup/test_archive.py
index 45ec1ad3b..40297478d 100644
--- a/tests/worktree_cleanup/test_archive.py
+++ b/tests/worktree_cleanup/test_archive.py
@@ -1037,6 +1037,23 @@ def test_a_link_is_scanned_by_its_text_and_a_folder_is_skipped_without_raising(
     assert wc.first_secret(str(tmp_path), ["sub", ".env"]) == ".env"
 
 
+def test_file_has_secret_checks_link_text_for_urls_only_when_asked(wc, tmp_path):
+    url = b"https://u:hunter2pass@db.corp.internal/r"
+    (tmp_path / "url-text").symlink_to(url.decode())  # the link text itself is the URL
+    link = str(tmp_path / "url-text")
+    assert wc.file_has_secret(link) is False
+    assert wc.file_has_secret(link, urls=True) is True
+    (tmp_path / "url.txt").write_bytes(url)  # a link whose target holds the URL
+    (tmp_path / "to-url").symlink_to(tmp_path / "url.txt")
+    assert (
+        wc.file_has_secret(str(tmp_path / "to-url"), urls=True) is False
+    )  # never opened
+    assert (
+        wc.file_has_secret(str(tmp_path / "url.txt")) is False
+    )  # the default is token-only
+    assert wc.file_has_secret(str(tmp_path / "url.txt"), urls=True) is True
+
+
 def test_check_save_paths_takes_links_and_nested_folders_but_not_pipes_or_escapes(
     wc, case, tmp_path
 ):
@@ -2140,6 +2157,51 @@ def test_a_token_in_a_changed_binary_file_is_refused_by_name(case, tmp_path, how
     )
 
 
+URL_BIN_TAIL = b"\x00https://user:hunter2pass@db.corp.internal/r\x00"
+# the 1 MiB block edge falls inside the password, so a match needs more than the old
+# 256 bytes of the first block
+EDGE_BIN = (
+    b"\x00"
+    + b"x" * ((1 << 20) - 300)
+    + b" https://"
+    + b"u" * 200
+    + b":"
+    + b"p" * 200
+    + b"@db.corp.internal/r\x00"
+)
+
+
+@pytest.mark.parametrize("how", ["working", "staged-restored"])
+@pytest.mark.parametrize("place", ["in-block", "across-the-block-edge"])
+def test_a_url_password_in_an_unstaged_binary_change_is_refused(
+    case, tmp_path, place, how
+):
+    prep(case)
+    path = case.path / "bin2.dat"
+    original = path.read_bytes()
+    changed = original + URL_BIN_TAIL if place == "in-block" else EDGE_BIN
+    path.write_bytes(changed)
+    if how == "staged-restored":
+        git_in(case.path, "add", "bin2.dat")
+        path.write_bytes(original)  # the working copy is the clean HEAD bytes again
+    cached = ["--cached"] if how == "staged-restored" else []
+    numstat = raw_git(
+        case.path, "diff", "--numstat", "-z", "--no-renames", *cached, "HEAD"
+    )
+    assert numstat == b"-\t-\tbin2.dat\0"  # git counts it as binary
+    reason = refused(case, tmp_path, "hunter2pass")
+    assert reason == "saved copy failed: possible secret in bin2.dat"
+    assert not Path(case.clone).exists()
+
+
+def test_a_clean_unstaged_binary_change_is_saved(wc, case):
+    prep(case)
+    path = case.path / "bin2.dat"
+    path.write_bytes(path.read_bytes() + b"\x00clean\x00")
+    work = read_work(case)
+    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
+
+
 @pytest.mark.parametrize("how", ["edited", "staged-restored", "deleted"])
 def test_a_tracked_env_file_is_refused_by_name_in_every_state(case, tmp_path, how):
     prep(case)

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t9-red.log (full contents, line-numbered) ===
1	_ test_a_url_password_in_an_unstaged_binary_change_is_refused[across-the-block-edge-working] _
2	tests/worktree_cleanup/test_archive.py:2186: in test_a_url_password_in_an_unstaged_binary_change_is_refused
3	    reason = refused(case, tmp_path, "hunter2pass")
4	             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
5	tests/worktree_cleanup/test_archive.py:1903: in refused
6	    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
7	E   AssertionError: assert (False)
8	E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/bin2.dat b/bin2.dat\nindex 003a092f23fc2ca7186a2bbdce77987784d21611..b605e27...6f8497173ee3427d53bee72b07fc864484', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
9	E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
10	E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7376e7e58110>.wc
11	=========================== short test summary info ============================
12	FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_in_an_unstaged_binary_change_is_refused[in-block-working]
13	FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_in_an_unstaged_binary_change_is_refused[across-the-block-edge-working]
14	================= 2 failed, 4 passed, 238 deselected in 1.71s ==================
15	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t9-test.log (full contents, line-numbered) ===
1	tests/commands/test_routing_plugin_parity.py ......                      [ 88%]
2	tests/commands/test_sweep_command.py ................................... [ 90%]
3	........................................................................ [ 95%]
4	..............                                                           [ 96%]
5	tests/commands/test_workflow_command.py .......................          [ 98%]
6	tests/commands/test_worktrees_command.py ...................             [100%]
7	
8	======================= 1384 passed in 67.19s (0:01:07) ========================
9	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
Dependents (graph rows, call site confirmed by Grep): `first_secret` is called by `archive_worktree` (scripts/worktree_cleanup.py around line 3736, the untracked and ignored notes scan); its code is unchanged (only a comment was added), so that caller keeps the token-only scan. `_scan_tracked` has one caller, `_read_unshared`, not edited. `file_has_secret(..., urls=True)` is now also called from `_scan_tracked`.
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
