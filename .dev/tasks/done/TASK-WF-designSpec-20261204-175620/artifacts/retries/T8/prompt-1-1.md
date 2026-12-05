b399958c1511eb877fb61927234c502efa06ac8c
Review one task for spec compliance.

Task brief: 
T8: Fold `file_has_secret` into the shared block reader with a 1024-byte tail (item 6)
Edit `scripts/worktree_cleanup.py`. Give `_scan_stream` (2446-2462) a keyword-only parameter `urls: bool = True` (False skips `_URL_CREDENTIAL_BYTES_RE`, tokens still checked). Give `file_has_secret` (2403-2422) a keyword-only parameter `urls: bool = False`: it keeps its `lstat` dispatch and symlink branch (the link text is checked with the token shapes and, when `urls` is True, the URL pattern; the target is never opened), returns False for any other non-regular entry, and for a regular file returns `_scan_stream(path, urls=urls)`, so its own 256-byte block loop is removed and both scans keep a 1024-byte tail. Put the comment `# shortcut: a JWT whose segments together run past 1 KiB, or a "-----BEGIN ... PRIVATE KEY-----" header longer than 1 KiB, split across a 1 MiB block edge is missed; bound those patterns or keep a longer tail if such tokens appear.` on the `keep = 1024` line, and a one-line comment at each definition naming its default (`_scan_stream` True because `_scan_git_folder` (2725) needs URL checks; `file_has_secret` False because `first_secret` (2428) must stay token-only for notes). Add `test_file_has_secret_finds_a_token_longer_than_the_old_tail_across_a_block_edge` near `tests/worktree_cleanup/test_archive.py` line 482 (a 500-byte JWT segment placed so the 1 MiB edge falls inside it; both `file_has_secret` and `_scan_stream` return True).

Acceptance criteria:
T8.AC1: The new test fails on the parent commit for `file_has_secret` (the kept 256 bytes lose the start of the token) and passes after (`./artifacts/t8-red.log`).
T8.AC2: Existing one-argument calls keep their meaning: `file_has_secret` tests at 488, 491, 505, 546, 763, 769, 1016-1020 and `_scan_stream` tests at 1521-1529 pass unchanged, and `first_secret` (2425) and `_scan_git_folder` (2725) need no edit.
T8.AC3: The residual (unbounded JWT and private-key header shapes) is recorded only in the `shortcut:` comment; no completeness claim is made.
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
Start sha: b399958c1511eb877fb61927234c502efa06ac8c
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 3c9df9e8b..49452cf67 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -2401,26 +2401,20 @@ def _bytes_have_secret(data: bytes) -> bool:
     return any(rx.search(data) for rx in SECRET_CONTENT_RES)
 
 
-def file_has_secret(path: str) -> bool:
-    """True when the file holds token-shaped content. The match itself is never kept.
+# urls defaults to False: first_secret must stay token-only for the notes it scans.
+def file_has_secret(path: str, *, urls: bool = False) -> bool:
+    """True when the file holds token-shaped content (and, with ``urls``, a URL password).
 
-    A symlink is read by its link text only (it is never opened); a directory (a submodule
-    pointer, a nested folder) and any other non-regular entry has no raw bytes to scan.
+    The match itself is never kept. A symlink is read by its link text only (it is never
+    opened); a directory (a submodule pointer, a nested folder) and any other non-regular
+    entry has no raw bytes to scan. A regular file goes through ``_scan_stream``.
     """
-    mode = os.lstat(path).st_mode
-    if stat.S_ISLNK(mode):
-        return _bytes_have_secret(os.fsencode(os.readlink(path)))
-    if not stat.S_ISREG(mode):
-        return False
-    keep = 256  # longest token shape that can straddle two blocks
-    tail = b""
-    with open(path, "rb") as handle:
-        for block in iter(lambda: handle.read(1 << 20), b""):
-            data = tail + block
-            if _bytes_have_secret(data):
-                return True
-            tail = data[-keep:]
-    return False
+    if stat.S_ISLNK(os.lstat(path).st_mode):
+        text = os.fsencode(os.readlink(path))
+        return _bytes_have_secret(text) or (
+            urls and _URL_CREDENTIAL_BYTES_RE.search(text) is not None
+        )
+    return _scan_stream(path, urls=urls)
 
 
 def first_secret(worktree: str, rels: Sequence[str]) -> str | None:
@@ -2469,20 +2463,23 @@ def url_credential(text: str) -> bool:
     return _URL_CREDENTIAL_RE.search(text) is not None
 
 
-def _scan_stream(path: str) -> bool:
-    """True when a regular file holds a token shape or a URL password anywhere in its bytes.
+# urls defaults to True: _scan_git_folder needs the URL checks.
+def _scan_stream(path: str, *, urls: bool = True) -> bool:
+    """True when a regular file holds a token shape (and, with ``urls``, a URL password).
 
     Read in 1 MiB blocks with a tail kept between them, so a match split across two blocks
     is still found. A file that is not regular (lstat) is never opened and gives False.
     """
     if not stat.S_ISREG(os.lstat(path).st_mode):
         return False
-    keep = 1024  # longer than every bounded shape above
+    keep = 1024  # shortcut: a JWT whose segments together run past 1 KiB, or a "-----BEGIN ... PRIVATE KEY-----" header longer than 1 KiB, split across a 1 MiB block edge is missed; bound those patterns or keep a longer tail if such tokens appear.
     tail = b""
     with open(path, "rb") as handle:
         for block in iter(lambda: handle.read(1 << 20), b""):
             data = tail + block
-            if _bytes_have_secret(data) or _URL_CREDENTIAL_BYTES_RE.search(data):
+            if _bytes_have_secret(data) or (
+                urls and _URL_CREDENTIAL_BYTES_RE.search(data)
+            ):
                 return True
             tail = data[-keep:]
     return False

diff --git a/tests/worktree_cleanup/test_archive.py b/tests/worktree_cleanup/test_archive.py
index a767a2733..45ec1ad3b 100644
--- a/tests/worktree_cleanup/test_archive.py
+++ b/tests/worktree_cleanup/test_archive.py
@@ -491,6 +491,19 @@ def test_the_secret_check_finds_a_token_split_across_read_blocks(wc, tmp_path):
     assert wc.file_has_secret(str(clean)) is False
 
 
+def test_file_has_secret_finds_a_token_longer_than_the_old_tail_across_a_block_edge(
+    wc, tmp_path
+):
+    # a JWT whose first segment runs 500 bytes: the 1 MiB block edge falls 400 bytes in, so
+    # its "eyJ" start is further back than the old 256-byte tail kept
+    jwt = b"eyJ" + b"A" * 500 + b"." + b"B" * 20 + b"." + b"C" * 20
+    path = tmp_path / "long.log"
+    path.write_bytes(b"x" * ((1 << 20) - 400) + jwt + b" " + b"y" * 50)
+    assert path.read_bytes().index(b"eyJ") == (1 << 20) - 400
+    assert wc.file_has_secret(str(path)) is True
+    assert wc._scan_stream(str(path)) is True
+
+
 @pytest.mark.parametrize(
     "prefix", ["github" + "_pat_", "sk" + "-", "AKIA", "xox" + "b-"]
 )

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t8-red.log (full contents, line-numbered) ===
1	
2	tests/worktree_cleanup/test_archive.py F                                 [100%]
3	
4	=================================== FAILURES ===================================
5	_ test_file_has_secret_finds_a_token_longer_than_the_old_tail_across_a_block_edge _
6	tests/worktree_cleanup/test_archive.py:503: in test_file_has_secret_finds_a_token_longer_than_the_old_tail_across_a_block_edge
7	    assert wc.file_has_secret(str(path)) is True
8	E   AssertionError: assert False is True
9	E    +  where False = <function file_has_secret at 0x770887d06fc0>('/tmp/pytest-of-coder/pytest-1818/test_file_has_secret_finds_a_t0/long.log')
10	E    +    where <function file_has_secret at 0x770887d06fc0> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.file_has_secret
11	E    +    and   '/tmp/pytest-of-coder/pytest-1818/test_file_has_secret_finds_a_t0/long.log' = str(PosixPath('/tmp/pytest-of-coder/pytest-1818/test_file_has_secret_finds_a_t0/long.log'))
12	=========================== short test summary info ============================
13	FAILED tests/worktree_cleanup/test_archive.py::test_file_has_secret_finds_a_token_longer_than_the_old_tail_across_a_block_edge
14	====================== 1 failed, 237 deselected in 1.01s =======================
15	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t8-test.log (full contents, line-numbered) ===
1	........................................................................ [ 95%]
2	..............                                                           [ 96%]
3	tests/commands/test_workflow_command.py .......................          [ 98%]
4	tests/commands/test_worktrees_command.py ...................             [100%]
5	
6	======================= 1378 passed in 71.39s (0:01:11) ========================
7	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
Dependents (graph rows, call sites confirmed by Grep in scripts/worktree_cleanup.py): `file_has_secret` is called by `first_secret` (line 2423, one positional argument, not edited) and by tests; `_scan_stream` is called by `_scan_git_folder` (line 2827, one positional argument, not edited) and now by `file_has_secret`. No caller outside scripts/worktree_cleanup.py and tests/worktree_cleanup/ in src, scripts or docs.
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
