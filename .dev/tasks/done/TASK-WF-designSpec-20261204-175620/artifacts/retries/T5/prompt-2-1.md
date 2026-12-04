da428b8c642f85a140128b990b9a284baad3cb78
Review one task for spec compliance.

Task brief: 
T5: Refuse a URL password on a context line, a removed line or a hunk-header tail (gap 1)
Depends on: Task 4

Edit `scripts/worktree_cleanup.py`. Beside `_URL_CREDENTIAL_BYTES_RE` (2438) add `_DOC_HOST_EXEMPTION`, `_URL_CONTEXT_BYTES_RE` (`_URL_CREDENTIAL_PATTERN` plus the exemption, case-insensitive, a separate compiled pattern), `_URL_CUT_TAIL_RE` and `_HUNK_TAIL_CUT`, exactly as MR section 4 gives them, with one change that carries Low finding one: in both label groups of the exemption replace the repeat `{0,8}` by `{0,125}` so any documentation name up to the DNS limit (253 characters, 126 labels before the last one) is exempt; every quantifier stays bounded and the `shortcut:` comment above the pattern states that names beyond the DNS limit are not exempt. Add `_context_has_url_password(patch: bytes) -> bool`: collect kinds space, `-` and `@` from `_hunk_lines`, join payloads with a newline, return True when `_URL_CONTEXT_BYTES_RE` matches, or when a header tail (one leading space removed) is at least `_HUNK_TAIL_CUT` bytes long and `_URL_CUT_TAIL_RE` matches. In `_scan_tracked` (3019), inside the loop at 3028-3031 and after each patch's added-line check, raise `_Refuse("possible secret in a context or removed line of " + name)`. Leave `_URL_CREDENTIAL_PATTERN`, `_URL_CREDENTIAL_RE` and `_URL_CREDENTIAL_BYTES_RE` (2434-2438) unchanged; added lines keep the strict pattern. Reword the comment at 2433 to `# scheme://user:password@host.example, the password being any non-empty text. Every part is bounded.` Set `_HUNK_TAIL_CUT` to the length the measuring test observes and record it in `./artifacts/t5-cut-length.log`. Add the tests of MR section 4 to `tests/worktree_cleanup/test_archive.py` after line 2020 (helpers `prep` 1645, `raw_git` 1638, `refused` 1683, `read_work` 1679, `PATCH_FLAGS`, `TRACKED`, `STAGED`): context and removed placement for working and staged patches, the header-tail test, the cut-tail test with its measuring step, the measuring test, the documentation-host and second-credential controls, the INV-007 guard parametrized over added line, staged binary and nested git file, and the no-git probe test over the 24 probes of MR section 4 plus three new probes for Low finding one: a name with ten labels before `.test` is not refused, a name of 126 labels before `.test` is not refused, a name of 130 labels before `.test` is refused (accepted false refusal). The probe test also asserts that `_URL_CREDENTIAL_BYTES_RE` still matches every probe.

Acceptance criteria:
T5.AC1: A password URL on a real host sitting on a context line, a removed line or only in a hunk-header tail, in the working or the staged patch, is refused with `saved copy failed: possible secret in a context or removed line of <patch name>`; each red test asserts its precondition in-test, fails on the parent commit and passes after (`./artifacts/t5-red.log`).
T5.AC2: A documentation-host URL (`localhost`, `.example`, `.invalid`, `.test`, `.localhost`, `example.com`, `example.net`, `example.org`, ports, quotes, queries, brackets) on a context line or header tail is not refused, a second credential after one is refused, and `a.b.c.d.e.f.g.h.i.j.test` is exempt, which is the fix for Low finding one.
T5.AC3: Added-line refusals, `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` (near line 1841), the `@@` test (1852-1865) and the `example.invalid` added-line tests (near 1997-2012) pass unchanged.
T5.AC4: The measured run time of the exemption on two crafted 200 KB inputs is recorded in `./artifacts/t5-regex-timing.log`; the claim stays "not a full worst-case analysis".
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
Start sha: da428b8c642f85a140128b990b9a284baad3cb78
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 0cca36482..9a069016d 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -2431,12 +2431,37 @@ def first_secret(worktree: str, rels: Sequence[str]) -> str | None:
     return None
 
 
-# scheme://user:password@host, the password being any non-empty text. Every part is bounded.
+# scheme://user:password@host.example, the password being any non-empty text. Every part is bounded.
 _URL_CREDENTIAL_PATTERN = (
     r"[A-Za-z][A-Za-z0-9+.-]{0,30}://[^/\s:@]{1,256}:[^/\s@]{1,256}@"
 )
 _URL_CREDENTIAL_RE = re.compile(_URL_CREDENTIAL_PATTERN)
 _URL_CREDENTIAL_BYTES_RE = re.compile(_URL_CREDENTIAL_PATTERN.encode("ascii"))
+# A documentation host (RFC 2606 and RFC 6761 names, loopback), its optional port, a
+# character that ends the host, and no second "@" before the address part ends. A name may
+# have up to 126 labels before its last one; a longer name is not exempt (the DNS limit is
+# 253 characters, so this bound is a cap on the repeat, not an exact DNS length check).
+_DOC_HOST_EXEMPTION = (
+    r"(?!(?:localhost|127\.0\.0\.1|\[::1\]"
+    r"|(?:[a-z0-9-]{1,63}\.){0,125}[a-z0-9-]{1,63}\.(?:example|invalid|test|localhost)"
+    r"|(?:[a-z0-9-]{1,63}\.){0,125}example\.(?:com|net|org))"
+    r"(?::\d{1,5})?(?![A-Za-z0-9._~%@:\\-])[^@/?#\s]{0,256}(?:[/?#\s]|$))"
+)
+# shortcut: a real password on a documentation host is saved when it sits on a context
+# line, a removed line, a header tail or the HEAD side of a binary; narrow the host list
+# if such a host ever carries real credentials. A documentation name with more than 126
+# labels before the last one is not exempt, so it is refused (a false refusal).
+_URL_CONTEXT_BYTES_RE = re.compile(
+    (_URL_CREDENTIAL_PATTERN + _DOC_HOST_EXEMPTION).encode("ascii"), re.IGNORECASE
+)
+# A hunk-header tail cut by git inside URL userinfo (no "@" left to bound the host).
+_URL_CUT_TAIL_RE = re.compile(
+    rb"[A-Za-z][A-Za-z0-9+.-]{0,30}://[^/\s:@]{1,256}:[^/\s@]{1,256}\Z"
+)
+# shortcut: the length at which git cuts a hunk-header tail, measured on the git in use
+# (test_git_cuts_a_hunk_header_tail_at_the_known_length); a git that cuts elsewhere
+# leaves a cut password unrefused, and that test fails first.
+_HUNK_TAIL_CUT = 80
 
 
 def url_credential(text: str) -> bool:
@@ -3109,6 +3134,28 @@ def _staged_binary_hit(
     return ids[hit] if hit else None
 
 
+def _context_has_url_password(patch: bytes) -> bool:
+    """True when the unchanged or removed text of a patch holds a URL password.
+
+    Context lines, removed lines and hunk-header tails are the HEAD side of an edit, which is
+    saved with the patch. A documentation host does not count (``_URL_CONTEXT_BYTES_RE``). A
+    header tail that git cut inside the userinfo, so no ``@`` and no host is left, counts
+    whatever its host. Added lines are not looked at: they keep the strict pattern.
+    """
+    texts, tails = [], []
+    for kind, text in _hunk_lines(patch):
+        if kind == b"+":
+            continue
+        texts.append(text)
+        if kind == b"@":
+            tails.append(text[1:] if text.startswith(b" ") else text)
+    if _URL_CONTEXT_BYTES_RE.search(b"\n".join(texts)):
+        return True
+    return any(
+        len(tail) >= _HUNK_TAIL_CUT and _URL_CUT_TAIL_RE.search(tail) for tail in tails
+    )
+
+
 def _scan_tracked(
     runner: Runner, worktree: str, working: bytes, staged: bytes, paths: Sequence[str]
 ) -> None:
@@ -3122,6 +3169,8 @@ def _scan_tracked(
         added = _added_text(patch)
         if _bytes_have_secret(added) or _URL_CREDENTIAL_BYTES_RE.search(added):
             raise _Refuse(f"possible secret in an added line of {name}")
+        if _context_has_url_password(patch):
+            raise _Refuse(f"possible secret in a context or removed line of {name}")
     binary_w = _binary_paths(_read(runner, worktree, ["diff", *_NUMSTAT_TAIL]))
     binary_s = _binary_paths(
         _read(runner, worktree, ["diff", *_with_cached(_NUMSTAT_TAIL)])

diff --git a/tests/worktree_cleanup/test_archive.py b/tests/worktree_cleanup/test_archive.py
index 7fbc728c3..66ec511b9 100644
--- a/tests/worktree_cleanup/test_archive.py
+++ b/tests/worktree_cleanup/test_archive.py
@@ -2208,6 +2208,219 @@ def test_a_url_password_in_a_local_commit_is_refused(case, tmp_path):
     )
 
 
+CONTEXT_REASON = "saved copy failed: possible secret in a context or removed line of "
+DB_URL_LINE = b"url = https://user:hunter2pass@db.corp.internal/r\n"
+
+
+@pytest.mark.parametrize("staged", [False, True])
+@pytest.mark.parametrize("line", ["context", "removed"])
+def test_a_url_password_on_a_context_or_removed_line_is_refused(
+    case, tmp_path, line, staged
+):
+    head = b"a\n" + DB_URL_LINE + b"b\n"
+    (case.repo.main / "cfg.txt").write_bytes(head)  # committed and pushed by prep
+    prep(case)
+    path = case.path / "cfg.txt"
+    path.write_bytes(
+        b"a\n" + DB_URL_LINE + b"b edited\n" if line == "context" else b"a\nb\n"
+    )
+    if staged:
+        git_in(case.path, "add", "cfg.txt")
+        path.write_bytes(head)  # the working copy is the HEAD bytes again
+    diff = raw_git(
+        case.path, "diff", *PATCH_FLAGS, *(["--cached"] if staged else []), "HEAD"
+    )
+    holders = [ln for ln in diff.split(b"\n") if b"hunter2pass" in ln]
+    assert holders and all(
+        ln[:1] == (b" " if line == "context" else b"-") for ln in holders
+    )
+    reason = refused(case, tmp_path, "hunter2pass")
+    assert reason == CONTEXT_REASON + (STAGED if staged else TRACKED)
+    assert not Path(case.clone).exists()
+
+
+def _header_tail_fixture(case, first_line):
+    """``func.txt`` whose first line git picks as the function context of a later hunk."""
+    pad = b"    pad\n" * 6
+    (case.repo.main / "func.txt").write_bytes(first_line + pad + b"    last\n")
+    prep(case)
+    path = case.path / "func.txt"
+    head = path.read_bytes()
+    path.write_bytes(head.replace(b"    last\n", b"    last edited\n"))
+    return path, head
+
+
+def _header_tails(diff):
+    return [ln.split(b"@@", 2)[2] for ln in diff.split(b"\n") if ln.startswith(b"@@")]
+
+
+@pytest.mark.parametrize("staged", [False, True])
+def test_a_url_password_in_a_hunk_header_tail_is_refused(case, tmp_path, staged):
+    path, head = _header_tail_fixture(
+        case, b"DATABASE_URL=postgres://app:hunter2pass@db.corp.internal/x\n"
+    )
+    if staged:
+        git_in(case.path, "add", "func.txt")
+        path.write_bytes(head)
+    diff = raw_git(
+        case.path, "diff", *PATCH_FLAGS, *(["--cached"] if staged else []), "HEAD"
+    )
+    holders = [ln for ln in diff.split(b"\n") if b"hunter2pass" in ln]
+    assert holders and all(
+        ln.startswith(b"@@") and b"hunter2pass" in ln.split(b"@@", 2)[2]
+        for ln in holders
+    )
+    reason = refused(case, tmp_path, "hunter2pass")
+    assert reason == CONTEXT_REASON + (STAGED if staged else TRACKED)
+
+
+def _measured_header_tail_cut(tmp_path):
+    """The longest function-context text this git keeps in a hunk header, measured."""
+    probe = tmp_path / "probe"
+    probe.mkdir()
+    git_in(probe, "init", "-q")
+    (probe / "long.txt").write_bytes(
+        b"A" * 200 + b"\n" + b"    pad\n" * 6 + b"    last\n"
+    )
+    git_in(probe, "add", "long.txt")
+    git_in(probe, "commit", "-q", "-m", "long")
+    (probe / "long.txt").write_bytes(
+        b"A" * 200 + b"\n" + b"    pad\n" * 6 + b"    last edited\n"
+    )
+    tails = _header_tails(raw_git(probe, "diff", "HEAD"))
+    assert len(tails) == 1
+    return len(tails[0]) - 1  # the tail starts with one space
+
+
+def test_git_cuts_a_hunk_header_tail_at_the_known_length(wc, tmp_path):
+    assert _measured_header_tail_cut(tmp_path) == wc._HUNK_TAIL_CUT
+
+
+def test_a_hunk_header_tail_cut_inside_a_url_password_is_refused(case, tmp_path):
+    wc = case.wc
+    cut = _measured_header_tail_cut(tmp_path)
+    path, _head = _header_tail_fixture(
+        case,
+        b"DATABASE_URL=postgres://app:" + b"p" * (cut + 10) + b"@db.corp.internal/x\n",
+    )
+    tails = _header_tails(raw_git(case.path, "diff", *PATCH_FLAGS, "HEAD"))
+    assert len(tails) == 1 and len(tails[0]) == cut + 1
+    assert b"://app:" in tails[0] and b"@" not in tails[0]
+    assert refused(case, tmp_path) == CONTEXT_REASON + TRACKED
+    assert cut == wc._HUNK_TAIL_CUT
+
+
+def test_a_documentation_url_on_a_context_line_or_header_tail_is_not_refused(wc, case):
+    pad = b"    pad\n"
+    (case.repo.main / "doc.txt").write_bytes(
+        b"DATABASE_URL=postgres://user:pass@localhost/db\n"
+        + pad * 4
+        + b"    https://u:pw@db.example.test/x\n"
+        + pad
+        + b"    last\n"
+    )
+    prep(case)
+    path = case.path / "doc.txt"
+    path.write_bytes(path.read_bytes().replace(b"    last\n", b"    last edited\n"))
+    diff = raw_git(case.path, "diff", *PATCH_FLAGS, "HEAD")
+    assert any(b"user:pass@localhost" in t for t in _header_tails(diff))
+    assert any(
+        ln.startswith(b" ") and b"u:pw@db.example.test" in ln
+        for ln in diff.split(b"\n")
+    )
+    work = read_work(case)
+    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
+
+
+def test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused(
+    case, tmp_path
+):
+    head = b"a\nurl = https://u:pw@localhost/ and https://u:hunter2pass@db.corp.internal/\nb\n"
+    (case.repo.main / "cfg.txt").write_bytes(head)
+    prep(case)
+    (case.path / "cfg.txt").write_bytes(head.replace(b"b\n", b"b edited\n"))
+    diff = raw_git(case.path, "diff", *PATCH_FLAGS, "HEAD")
+    holders = [ln for ln in diff.split(b"\n") if b"hunter2pass" in ln]
+    assert holders and all(ln[:1] == b" " for ln in holders)  # on a context line only
+    assert refused(case, tmp_path, "hunter2pass") == CONTEXT_REASON + TRACKED
+
+
+def _labels(count, tld=b"test"):
+    return b"https://u:pw@" + b".".join([b"a"] * count) + b"." + tld + b"/x"
+
+
+DOC_HOST_PROBES = [
+    (b"https://u:pw@localhost:5432@evil.net/", True),
+    (b'https://u:pw@localhost"@evil.net/', True),
+    (b"https://u:pw@localhost\\@evil.net/", True),
+    (b"https://u:pw@localhost)@evil.net/", True),
+    (b'"postgres://u:pw@localhost"', False),
+    (b"https://u:pw@localhost?x=1", False),
+    (b"https://u:pw@localhost#frag", False),
+    (b"(https://u:pw@db.example.test)", False),
+    (b"postgres://u:pw@LOCALHOST/db", False),
+    (b"postgres://u:pw@localhost:5432/db", False),
+    (b"postgres://u:pw@[::1]:8080/", False),
+    (b"postgres://user:pass@localhost", False),
+    (b"https://u:pw@api.example.com/x", False),
+    (b"scheme://user:password@host.example, the password", False),
+    (b"https://u:pw@localhost.evil.net/", True),
+    (b"https://u:pw@127.0.0.1.evil.net/", True),
+    (b"https://u:pw@example.com.evil.net/", True),
+    (b"https://u:pw@localhost@evil.net/", True),
+    (b"a https://u:pw@localhost/ b https://u:pw@evil.net/", True),
+    (b'{"a":"postgres://u:pw@localhost","b":"x@y.z/"}', True),  # accepted false refusal
+    (b"https://u:pw@0.0.0.0/", True),  # accepted false refusal
+    (b"https://u:pw@127.0.0.2/", True),  # accepted false refusal
+    (b"https://u:pw@localhost./", True),  # accepted false refusal
+    (b"https://u:pw@db.corp.internal/r", True),
+    # review 1206, finding one: a long documentation name is exempt up to the cap
+    (_labels(10), False),
+    (_labels(126), False),
+    (_labels(130), True),  # accepted false refusal: beyond the 126-label cap
+]
+
+
+@pytest.mark.parametrize("probe, refuses", DOC_HOST_PROBES)
+def test_documentation_host_exemption_probes(wc, probe, refuses):
+    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
+    assert wc._URL_CREDENTIAL_BYTES_RE.search(probe)  # the strict pattern is unchanged
+
+
+@pytest.mark.parametrize("where", ["added-line", "staged-binary", "nested-git-file"])
+def test_a_documentation_host_password_still_refuses_outside_context_lines(
+    case, tmp_path, where
+):
+    if where == "added-line":
+        prep(case)
+        (case.path / "tracked.txt").write_bytes(
+            b"one\ntwo\nthree\nurl = https://user:hunter2pass@localhost/r\n"
+        )
+        assert refused(case, tmp_path, "hunter2pass") == (
+            "saved copy failed: possible secret in an added line of " + TRACKED
+        )
+    elif where == "staged-binary":
+        prep(case)
+        p = case.path / "bin2.dat"
+        original = p.read_bytes()
+        p.write_bytes(original + b"\x00https://user:hunter2pass@localhost/r\x00")
+        git_in(case.path, "add", "bin2.dat")
+        p.write_bytes(original)
+        assert refused(case, tmp_path, "hunter2pass") == (
+            "saved copy failed: possible secret in bin2.dat"
+        )
+    else:
+        folder = make_nested(case)
+        git_in(
+            folder,
+            "remote",
+            "add",
+            "origin",
+            "https://someone:hunter2pass@localhost/r.git",
+        )
+        assert scan(case, folder) == "possible secret in .dev/nested/.git/config"
+
+
 def test_a_secret_named_file_whose_bytes_equal_another_committed_file_is_refused(
     case, tmp_path
 ):

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-red.log (full contents, line-numbered) ===
1	============================= test session starts ==============================
2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
3	SuperClaude: 6.1.0
4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
5	configfile: pyproject.toml
6	plugins: anyio-4.16.0, superclaude-6.1.0
7	collected 229 items / 189 deselected / 40 selected
8	
9	tests/worktree_cleanup/test_archive.py FFFFFFFF.FFFFFFFFFFFFFFFFFFFFFFFF [ 82%]
10	FFFF...                                                                  [100%]
11	
12	=================================== FAILURES ===================================
13	__ test_a_url_password_on_a_context_or_removed_line_is_refused[context-False] __
14	tests/worktree_cleanup/test_archive.py:2235: in test_a_url_password_on_a_context_or_removed_line_is_refused
15	    reason = refused(case, tmp_path, "hunter2pass")
16	             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
17	tests/worktree_cleanup/test_archive.py:1877: in refused
18	    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
19	E   AssertionError: assert (False)
20	E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/cfg.txt b/cfg.txt\nindex 6e3bf6de738c4c3520683a9366c98013c8ca268c..821b8ea74...5af1d134e0bd674f837f2549c35e7435f4', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
21	E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
22	E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa46e6d0>.wc
23	__ test_a_url_password_on_a_context_or_removed_line_is_refused[context-True] ___
24	tests/worktree_cleanup/test_archive.py:2235: in test_a_url_password_on_a_context_or_removed_line_is_refused
25	    reason = refused(case, tmp_path, "hunter2pass")
26	             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
27	tests/worktree_cleanup/test_archive.py:1877: in refused
28	    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
29	E   AssertionError: assert (False)
30	E    +  where False = isinstance(UnsharedWork(working_patch=b'', staged_patch=b'diff --git a/cfg.txt b/cfg.txt\nindex 6e3bf6de738c4c3520683a9366c98013c...5af1d134e0bd674f837f2549c35e7435f4', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
31	E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
32	E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa033b10>.wc
33	__ test_a_url_password_on_a_context_or_removed_line_is_refused[removed-False] __
34	tests/worktree_cleanup/test_archive.py:2235: in test_a_url_password_on_a_context_or_removed_line_is_refused
35	    reason = refused(case, tmp_path, "hunter2pass")
36	             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
37	tests/worktree_cleanup/test_archive.py:1877: in refused
38	    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
39	E   AssertionError: assert (False)
40	E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/cfg.txt b/cfg.txt\nindex 6e3bf6de738c4c3520683a9366c98013c8ca268c..422c2b7ab...5af1d134e0bd674f837f2549c35e7435f4', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
41	E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
42	E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fb8df650>.wc
43	__ test_a_url_password_on_a_context_or_removed_line_is_refused[removed-True] ___
44	tests/worktree_cleanup/test_archive.py:2235: in test_a_url_password_on_a_context_or_removed_line_is_refused
45	    reason = refused(case, tmp_path, "hunter2pass")
46	             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
47	tests/worktree_cleanup/test_archive.py:1877: in refused
48	    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
49	E   AssertionError: assert (False)
50	E    +  where False = isinstance(UnsharedWork(working_patch=b'', staged_patch=b'diff --git a/cfg.txt b/cfg.txt\nindex 6e3bf6de738c4c3520683a9366c98013c...883f657cb4531d5606e59f8af46540474c', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
51	E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
52	E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa487e90>.wc
53	_________ test_a_url_password_in_a_hunk_header_tail_is_refused[False] __________
54	tests/worktree_cleanup/test_archive.py:2271: in test_a_url_password_in_a_hunk_header_tail_is_refused
55	    reason = refused(case, tmp_path, "hunter2pass")
56	             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
57	tests/worktree_cleanup/test_archive.py:1877: in refused
58	    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
59	E   AssertionError: assert (False)
60	E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/func.txt b/func.txt\nindex a910a33e9f55690025bddb42fd08dbf6ae3faa9d..ace0ff6...5241a872c8b6b8141940c705d12a41f67f', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
61	E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
62	E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fb6a8f50>.wc
63	__________ test_a_url_password_in_a_hunk_header_tail_is_refused[True] __________
64	tests/worktree_cleanup/test_archive.py:2271: in test_a_url_password_in_a_hunk_header_tail_is_refused
65	    reason = refused(case, tmp_path, "hunter2pass")
66	             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
67	tests/worktree_cleanup/test_archive.py:1877: in refused
68	    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
69	E   AssertionError: assert (False)
70	E    +  where False = isinstance(UnsharedWork(working_patch=b'', staged_patch=b'diff --git a/func.txt b/func.txt\nindex a910a33e9f55690025bddb42fd08dbf...5241a872c8b6b8141940c705d12a41f67f', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
71	E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
72	E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa88c7d0>.wc
73	_____________ test_git_cuts_a_hunk_header_tail_at_the_known_length _____________
74	tests/worktree_cleanup/test_archive.py:2294: in test_git_cuts_a_hunk_header_tail_at_the_known_length
75	    assert _measured_header_tail_cut(tmp_path) == wc._HUNK_TAIL_CUT
76	                                                  ^^^^^^^^^^^^^^^^^
77	E   AttributeError: module 'worktree_cleanup' has no attribute '_HUNK_TAIL_CUT'
78	_________ test_a_hunk_header_tail_cut_inside_a_url_password_is_refused _________
79	tests/worktree_cleanup/test_archive.py:2306: in test_a_hunk_header_tail_cut_inside_a_url_password_is_refused
80	    assert refused(case, tmp_path) == CONTEXT_REASON + TRACKED
81	           ^^^^^^^^^^^^^^^^^^^^^^^
82	tests/worktree_cleanup/test_archive.py:1877: in refused
83	    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
84	E   AssertionError: assert (False)
85	E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/func.txt b/func.txt\nindex fb76c2d77ce8f8be410b9110aecd563019791663..0110fe5...f3ec64ca73544b6bbde6aacf71c564e253', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
86	E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
87	E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa6a2e90>.wc
88	_ test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused _
89	tests/worktree_cleanup/test_archive.py:2340: in test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused
90	    assert refused(case, tmp_path, "hunter2pass") == CONTEXT_REASON + TRACKED
91	           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
92	tests/worktree_cleanup/test_archive.py:1877: in refused
93	    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
94	E   AssertionError: assert (False)
95	E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/cfg.txt b/cfg.txt\nindex 67e79e2e7f7eee4f3488e13c187b658df9e8f130..a880c52f3...c3e9c678fc1f8273615c9492382c7962ad', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
96	E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
97	E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa550290>.wc
98	_ test_documentation_host_exemption_probes[https://u:pw@localhost:5432@evil.net/-True] _
99	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
100	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
101	                ^^^^^^^^^^^^^^^^^^^^^^^^
102	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
103	_ test_documentation_host_exemption_probes[https://u:pw@localhost"@evil.net/-True] _
104	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
105	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
106	                ^^^^^^^^^^^^^^^^^^^^^^^^
107	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
108	_ test_documentation_host_exemption_probes[https://u:pw@localhost\@evil.net/-True] _
109	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
110	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
111	                ^^^^^^^^^^^^^^^^^^^^^^^^
112	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
113	_ test_documentation_host_exemption_probes[https://u:pw@localhost)@evil.net/-True] _
114	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
115	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
116	                ^^^^^^^^^^^^^^^^^^^^^^^^
117	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
118	_ test_documentation_host_exemption_probes["postgres://u:pw@localhost"-False] __
119	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
120	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
121	                ^^^^^^^^^^^^^^^^^^^^^^^^
122	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
123	__ test_documentation_host_exemption_probes[https://u:pw@localhost?x=1-False] __
124	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
125	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
126	                ^^^^^^^^^^^^^^^^^^^^^^^^
127	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
128	_ test_documentation_host_exemption_probes[https://u:pw@localhost#frag-False] __
129	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
130	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
131	                ^^^^^^^^^^^^^^^^^^^^^^^^
132	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
133	_ test_documentation_host_exemption_probes[(https://u:pw@db.example.test)-False] _
134	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
135	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
136	                ^^^^^^^^^^^^^^^^^^^^^^^^
137	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
138	_ test_documentation_host_exemption_probes[postgres://u:pw@LOCALHOST/db-False] _
139	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
140	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
141	                ^^^^^^^^^^^^^^^^^^^^^^^^
142	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
143	_ test_documentation_host_exemption_probes[postgres://u:pw@localhost:5432/db-False] _
144	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
145	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
146	                ^^^^^^^^^^^^^^^^^^^^^^^^
147	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
148	_ test_documentation_host_exemption_probes[postgres://u:pw@[::1]:8080/-False] __
149	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
150	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
151	                ^^^^^^^^^^^^^^^^^^^^^^^^
152	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
153	_ test_documentation_host_exemption_probes[postgres://user:pass@localhost-False] _
154	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
155	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
156	                ^^^^^^^^^^^^^^^^^^^^^^^^
157	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
158	_ test_documentation_host_exemption_probes[https://u:pw@api.example.com/x-False] _
159	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
160	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
161	                ^^^^^^^^^^^^^^^^^^^^^^^^
162	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
163	_ test_documentation_host_exemption_probes[scheme://user:password@host.example, the password-False] _
164	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
165	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
166	                ^^^^^^^^^^^^^^^^^^^^^^^^
167	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
168	_ test_documentation_host_exemption_probes[https://u:pw@localhost.evil.net/-True] _
169	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
170	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
171	                ^^^^^^^^^^^^^^^^^^^^^^^^
172	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
173	_ test_documentation_host_exemption_probes[https://u:pw@127.0.0.1.evil.net/-True] _
174	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
175	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
176	                ^^^^^^^^^^^^^^^^^^^^^^^^
177	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
178	_ test_documentation_host_exemption_probes[https://u:pw@example.com.evil.net/-True] _
179	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
180	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
181	                ^^^^^^^^^^^^^^^^^^^^^^^^
182	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
183	_ test_documentation_host_exemption_probes[https://u:pw@localhost@evil.net/-True] _
184	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
185	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
186	                ^^^^^^^^^^^^^^^^^^^^^^^^
187	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
188	_ test_documentation_host_exemption_probes[a https://u:pw@localhost/ b https://u:pw@evil.net/-True] _
189	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
190	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
191	                ^^^^^^^^^^^^^^^^^^^^^^^^
192	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
193	_ test_documentation_host_exemption_probes[{"a":"postgres://u:pw@localhost","b":"x@y.z/"}-True] _
194	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
195	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
196	                ^^^^^^^^^^^^^^^^^^^^^^^^
197	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
198	_____ test_documentation_host_exemption_probes[https://u:pw@0.0.0.0/-True] _____
199	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
200	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
201	                ^^^^^^^^^^^^^^^^^^^^^^^^
202	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
203	____ test_documentation_host_exemption_probes[https://u:pw@127.0.0.2/-True] ____
204	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
205	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
206	                ^^^^^^^^^^^^^^^^^^^^^^^^
207	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
208	___ test_documentation_host_exemption_probes[https://u:pw@localhost./-True] ____
209	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
210	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
211	                ^^^^^^^^^^^^^^^^^^^^^^^^
212	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
213	_ test_documentation_host_exemption_probes[https://u:pw@db.corp.internal/r-True] _
214	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
215	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
216	                ^^^^^^^^^^^^^^^^^^^^^^^^
217	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
218	_ test_documentation_host_exemption_probes[https://u:pw@a.a.a.a.a.a.a.a.a.a.test/x-False] _
219	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
220	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
221	                ^^^^^^^^^^^^^^^^^^^^^^^^
222	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
223	___________ test_documentation_host_exemption_probes[probe25-False] ____________
224	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
225	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
226	                ^^^^^^^^^^^^^^^^^^^^^^^^
227	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
228	____________ test_documentation_host_exemption_probes[probe26-True] ____________
229	tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
230	    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
231	                ^^^^^^^^^^^^^^^^^^^^^^^^
232	E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
233	=========================== short test summary info ============================
234	FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_on_a_context_or_removed_line_is_refused[context-False]
235	FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_on_a_context_or_removed_line_is_refused[context-True]
236	FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_on_a_context_or_removed_line_is_refused[removed-False]
237	FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_on_a_context_or_removed_line_is_refused[removed-True]
238	FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_in_a_hunk_header_tail_is_refused[False]
239	FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_in_a_hunk_header_tail_is_refused[True]
240	FAILED tests/worktree_cleanup/test_archive.py::test_git_cuts_a_hunk_header_tail_at_the_known_length
241	FAILED tests/worktree_cleanup/test_archive.py::test_a_hunk_header_tail_cut_inside_a_url_password_is_refused
242	FAILED tests/worktree_cleanup/test_archive.py::test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused
243	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost:5432@evil.net/-True]
244	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost"@evil.net/-True]
245	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost\@evil.net/-True]
246	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost)@evil.net/-True]
247	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes["postgres://u:pw@localhost"-False]
248	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost?x=1-False]
249	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost#frag-False]
250	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[(https://u:pw@db.example.test)-False]
251	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[postgres://u:pw@LOCALHOST/db-False]
252	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[postgres://u:pw@localhost:5432/db-False]
253	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[postgres://u:pw@[::1]:8080/-False]
254	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[postgres://user:pass@localhost-False]
255	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@api.example.com/x-False]
256	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[scheme://user:password@host.example, the password-False]
257	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost.evil.net/-True]
258	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@127.0.0.1.evil.net/-True]
259	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@example.com.evil.net/-True]
260	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost@evil.net/-True]
261	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[a https://u:pw@localhost/ b https://u:pw@evil.net/-True]
262	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[{"a":"postgres://u:pw@localhost","b":"x@y.z/"}-True]
263	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@0.0.0.0/-True]
264	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@127.0.0.2/-True]
265	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost./-True]
266	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@db.corp.internal/r-True]
267	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@a.a.a.a.a.a.a.a.a.a.test/x-False]
268	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[probe25-False]
269	FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[probe26-True]
270	================= 36 failed, 4 passed, 189 deselected in 5.48s =================
271	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-green.log (full contents, line-numbered) ===
1	============================= test session starts ==============================
2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
3	SuperClaude: 6.1.0
4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
5	configfile: pyproject.toml
6	plugins: anyio-4.16.0, superclaude-6.1.0
7	collected 229 items / 189 deselected / 40 selected
8	
9	tests/worktree_cleanup/test_archive.py ................................. [ 82%]
10	.......                                                                  [100%]
11	
12	====================== 40 passed, 189 deselected in 7.86s ======================
13	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-test.log (full contents, line-numbered) ===
1	============================= test session starts ==============================
2	platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
3	SuperClaude: 6.1.0
4	rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
5	configfile: pyproject.toml
6	plugins: anyio-4.16.0, superclaude-6.1.0
7	collected 1369 items
8	
9	tests/worktree_cleanup/test_archive.py ................................. [  2%]
10	........................................................................ [  7%]
11	........................................................................ [ 12%]
12	....................................................                     [ 16%]
13	tests/worktree_cleanup/test_automation_definition.py .........           [ 17%]
14	tests/worktree_cleanup/test_facts.py ................................... [ 19%]
15	..............................................................           [ 24%]
16	tests/worktree_cleanup/test_git_facts.py .................               [ 25%]
17	tests/worktree_cleanup/test_pipeline.py ..................               [ 27%]
18	tests/worktree_cleanup/test_removal.py ................................. [ 29%]
19	....................                                                     [ 30%]
20	tests/worktree_cleanup/test_rules.py ................................... [ 33%]
21	........................................................................ [ 38%]
22	........................................................                 [ 42%]
23	tests/worktree_cleanup/test_runner.py .................................. [ 45%]
24	........................................................................ [ 50%]
25	..........................................                               [ 53%]
26	tests/worktree_cleanup/test_safety.py .................................. [ 56%]
27	........................................................                 [ 60%]
28	tests/worktree_cleanup/test_verbs.py ................................... [ 62%]
29	................................................                         [ 66%]
30	tests/commands/test_auggie_review_remediation_chain.py ............      [ 67%]
31	tests/commands/test_auggie_review_revagent.py ............               [ 68%]
32	tests/commands/test_closeout_command.py ..........                       [ 68%]
33	tests/commands/test_coordinator_command.py ...........                   [ 69%]
34	tests/commands/test_frontmatter_delimiters.py .                          [ 69%]
35	tests/commands/test_git_command.py ....................                  [ 71%]
36	tests/commands/test_graph_command.py ................................... [ 73%]
37	.................                                                        [ 74%]
38	tests/commands/test_help_command.py ......                               [ 75%]
39	tests/commands/test_help_text_fixes.py .................                 [ 76%]
40	tests/commands/test_impact_command.py .................................. [ 79%]
41	...............................................                          [ 82%]
42	tests/commands/test_issue_command.py ................................... [ 85%]
43	.............................                                            [ 87%]
44	tests/commands/test_pragmatic_plain_english.py .....                     [ 87%]
45	tests/commands/test_research_command.py ..                               [ 87%]
46	tests/commands/test_routing_plugin_parity.py ......                      [ 88%]
47	tests/commands/test_sweep_command.py ................................... [ 90%]
48	........................................................................ [ 95%]
49	..............                                                           [ 96%]
50	tests/commands/test_workflow_command.py .......................          [ 98%]
51	tests/commands/test_worktrees_command.py ...................             [100%]
52	
53	======================= 1369 passed in 70.41s (0:01:10) ========================
54	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-regex-timing.log (full contents, line-numbered) ===
1	 200023 bytes      0.03 ms  match=True  dotted 1-char labels, ~200 KB, then a real host
2	 198416 bytes      0.22 ms  match=True  63-char labels, ~200 KB, no end
3	 217600 bytes     46.64 ms  match=False  126 one-char labels before .test, repeated to ~200 KB
4	claim: measured on these three inputs only; not a full worst-case analysis
5	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-cut-length.log (full contents, line-numbered) ===
1	_HUNK_TAIL_CUT = 80
2	measured by test_git_cuts_a_hunk_header_tail_at_the_known_length on the git in this checkout: a 200-byte first line is cut to 80 bytes after the leading space of the hunk header tail (tail length 81).
3	the test passed (t5-green.log): the measured length equals the constant.
4	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
The fix pass changed one test function in tests/worktree_cleanup/test_archive.py (no production symbol changed). Dependents of the production symbols of this task, checked at the first review: none outside the touched files.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-cut-length.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-cut-length.log
deleted file mode 100644
index 19bc2730e..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-cut-length.log
+++ /dev/null
@@ -1,3 +0,0 @@
-_HUNK_TAIL_CUT = 80
-measured by test_git_cuts_a_hunk_header_tail_at_the_known_length on the git in this checkout: a 200-byte first line is cut to 80 bytes after the leading space of the hunk header tail (tail length 81).
-the test passed (t5-green.log): the measured length equals the constant.
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-green.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-green.log
deleted file mode 100644
index 5696bdf53..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-green.log
+++ /dev/null
@@ -1,12 +0,0 @@
-============================= test session starts ==============================
-platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
-SuperClaude: 6.1.0
-rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
-configfile: pyproject.toml
-plugins: anyio-4.16.0, superclaude-6.1.0
-collected 229 items / 189 deselected / 40 selected
-
-tests/worktree_cleanup/test_archive.py ................................. [ 82%]
-.......                                                                  [100%]
-
-====================== 40 passed, 189 deselected in 9.54s ======================
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-red.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-red.log
deleted file mode 100644
index f904cb656..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-red.log
+++ /dev/null
@@ -1,270 +0,0 @@
-============================= test session starts ==============================
-platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
-SuperClaude: 6.1.0
-rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
-configfile: pyproject.toml
-plugins: anyio-4.16.0, superclaude-6.1.0
-collected 229 items / 189 deselected / 40 selected
-
-tests/worktree_cleanup/test_archive.py FFFFFFFF.FFFFFFFFFFFFFFFFFFFFFFFF [ 82%]
-FFFF...                                                                  [100%]
-
-=================================== FAILURES ===================================
-__ test_a_url_password_on_a_context_or_removed_line_is_refused[context-False] __
-tests/worktree_cleanup/test_archive.py:2235: in test_a_url_password_on_a_context_or_removed_line_is_refused
-    reason = refused(case, tmp_path, "hunter2pass")
-             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-tests/worktree_cleanup/test_archive.py:1877: in refused
-    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
-E   AssertionError: assert (False)
-E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/cfg.txt b/cfg.txt\nindex 6e3bf6de738c4c3520683a9366c98013c8ca268c..821b8ea74...5af1d134e0bd674f837f2549c35e7435f4', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
-E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
-E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa46e6d0>.wc
-__ test_a_url_password_on_a_context_or_removed_line_is_refused[context-True] ___
-tests/worktree_cleanup/test_archive.py:2235: in test_a_url_password_on_a_context_or_removed_line_is_refused
-    reason = refused(case, tmp_path, "hunter2pass")
-             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-tests/worktree_cleanup/test_archive.py:1877: in refused
-    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
-E   AssertionError: assert (False)
-E    +  where False = isinstance(UnsharedWork(working_patch=b'', staged_patch=b'diff --git a/cfg.txt b/cfg.txt\nindex 6e3bf6de738c4c3520683a9366c98013c...5af1d134e0bd674f837f2549c35e7435f4', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
-E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
-E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa033b10>.wc
-__ test_a_url_password_on_a_context_or_removed_line_is_refused[removed-False] __
-tests/worktree_cleanup/test_archive.py:2235: in test_a_url_password_on_a_context_or_removed_line_is_refused
-    reason = refused(case, tmp_path, "hunter2pass")
-             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-tests/worktree_cleanup/test_archive.py:1877: in refused
-    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
-E   AssertionError: assert (False)
-E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/cfg.txt b/cfg.txt\nindex 6e3bf6de738c4c3520683a9366c98013c8ca268c..422c2b7ab...5af1d134e0bd674f837f2549c35e7435f4', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
-E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
-E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fb8df650>.wc
-__ test_a_url_password_on_a_context_or_removed_line_is_refused[removed-True] ___
-tests/worktree_cleanup/test_archive.py:2235: in test_a_url_password_on_a_context_or_removed_line_is_refused
-    reason = refused(case, tmp_path, "hunter2pass")
-             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-tests/worktree_cleanup/test_archive.py:1877: in refused
-    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
-E   AssertionError: assert (False)
-E    +  where False = isinstance(UnsharedWork(working_patch=b'', staged_patch=b'diff --git a/cfg.txt b/cfg.txt\nindex 6e3bf6de738c4c3520683a9366c98013c...883f657cb4531d5606e59f8af46540474c', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
-E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
-E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa487e90>.wc
-_________ test_a_url_password_in_a_hunk_header_tail_is_refused[False] __________
-tests/worktree_cleanup/test_archive.py:2271: in test_a_url_password_in_a_hunk_header_tail_is_refused
-    reason = refused(case, tmp_path, "hunter2pass")
-             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-tests/worktree_cleanup/test_archive.py:1877: in refused
-    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
-E   AssertionError: assert (False)
-E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/func.txt b/func.txt\nindex a910a33e9f55690025bddb42fd08dbf6ae3faa9d..ace0ff6...5241a872c8b6b8141940c705d12a41f67f', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
-E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
-E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fb6a8f50>.wc
-__________ test_a_url_password_in_a_hunk_header_tail_is_refused[True] __________
-tests/worktree_cleanup/test_archive.py:2271: in test_a_url_password_in_a_hunk_header_tail_is_refused
-    reason = refused(case, tmp_path, "hunter2pass")
-             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-tests/worktree_cleanup/test_archive.py:1877: in refused
-    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
-E   AssertionError: assert (False)
-E    +  where False = isinstance(UnsharedWork(working_patch=b'', staged_patch=b'diff --git a/func.txt b/func.txt\nindex a910a33e9f55690025bddb42fd08dbf...5241a872c8b6b8141940c705d12a41f67f', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
-E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
-E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa88c7d0>.wc
-_____________ test_git_cuts_a_hunk_header_tail_at_the_known_length _____________
-tests/worktree_cleanup/test_archive.py:2294: in test_git_cuts_a_hunk_header_tail_at_the_known_length
-    assert _measured_header_tail_cut(tmp_path) == wc._HUNK_TAIL_CUT
-                                                  ^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_HUNK_TAIL_CUT'
-_________ test_a_hunk_header_tail_cut_inside_a_url_password_is_refused _________
-tests/worktree_cleanup/test_archive.py:2306: in test_a_hunk_header_tail_cut_inside_a_url_password_is_refused
-    assert refused(case, tmp_path) == CONTEXT_REASON + TRACKED
-           ^^^^^^^^^^^^^^^^^^^^^^^
-tests/worktree_cleanup/test_archive.py:1877: in refused
-    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
-E   AssertionError: assert (False)
-E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/func.txt b/func.txt\nindex fb76c2d77ce8f8be410b9110aecd563019791663..0110fe5...f3ec64ca73544b6bbde6aacf71c564e253', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
-E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
-E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa6a2e90>.wc
-_ test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused _
-tests/worktree_cleanup/test_archive.py:2340: in test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused
-    assert refused(case, tmp_path, "hunter2pass") == CONTEXT_REASON + TRACKED
-           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
-tests/worktree_cleanup/test_archive.py:1877: in refused
-    assert isinstance(res, case.wc.ArchiveResult) and not res.ok
-E   AssertionError: assert (False)
-E    +  where False = isinstance(UnsharedWork(working_patch=b'diff --git a/cfg.txt b/cfg.txt\nindex 67e79e2e7f7eee4f3488e13c187b658df9e8f130..a880c52f3...c3e9c678fc1f8273615c9492382c7962ad', objects_digest='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'), <class 'worktree_cleanup.ArchiveResult'>)
-E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
-E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7835fa550290>.wc
-_ test_documentation_host_exemption_probes[https://u:pw@localhost:5432@evil.net/-True] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[https://u:pw@localhost"@evil.net/-True] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[https://u:pw@localhost\@evil.net/-True] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[https://u:pw@localhost)@evil.net/-True] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes["postgres://u:pw@localhost"-False] __
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-__ test_documentation_host_exemption_probes[https://u:pw@localhost?x=1-False] __
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[https://u:pw@localhost#frag-False] __
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[(https://u:pw@db.example.test)-False] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[postgres://u:pw@LOCALHOST/db-False] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[postgres://u:pw@localhost:5432/db-False] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[postgres://u:pw@[::1]:8080/-False] __
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[postgres://user:pass@localhost-False] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[https://u:pw@api.example.com/x-False] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[scheme://user:password@host.example, the password-False] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[https://u:pw@localhost.evil.net/-True] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[https://u:pw@127.0.0.1.evil.net/-True] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[https://u:pw@example.com.evil.net/-True] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[https://u:pw@localhost@evil.net/-True] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[a https://u:pw@localhost/ b https://u:pw@evil.net/-True] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[{"a":"postgres://u:pw@localhost","b":"x@y.z/"}-True] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_____ test_documentation_host_exemption_probes[https://u:pw@0.0.0.0/-True] _____
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-____ test_documentation_host_exemption_probes[https://u:pw@127.0.0.2/-True] ____
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-___ test_documentation_host_exemption_probes[https://u:pw@localhost./-True] ____
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[https://u:pw@db.corp.internal/r-True] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-_ test_documentation_host_exemption_probes[https://u:pw@a.a.a.a.a.a.a.a.a.a.test/x-False] _
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-___________ test_documentation_host_exemption_probes[probe25-False] ____________
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-____________ test_documentation_host_exemption_probes[probe26-True] ____________
-tests/worktree_cleanup/test_archive.py:2381: in test_documentation_host_exemption_probes
-    assert bool(wc._URL_CONTEXT_BYTES_RE.search(probe)) is refuses
-                ^^^^^^^^^^^^^^^^^^^^^^^^
-E   AttributeError: module 'worktree_cleanup' has no attribute '_URL_CONTEXT_BYTES_RE'
-=========================== short test summary info ============================
-FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_on_a_context_or_removed_line_is_refused[context-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_on_a_context_or_removed_line_is_refused[context-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_on_a_context_or_removed_line_is_refused[removed-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_on_a_context_or_removed_line_is_refused[removed-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_in_a_hunk_header_tail_is_refused[False]
-FAILED tests/worktree_cleanup/test_archive.py::test_a_url_password_in_a_hunk_header_tail_is_refused[True]
-FAILED tests/worktree_cleanup/test_archive.py::test_git_cuts_a_hunk_header_tail_at_the_known_length
-FAILED tests/worktree_cleanup/test_archive.py::test_a_hunk_header_tail_cut_inside_a_url_password_is_refused
-FAILED tests/worktree_cleanup/test_archive.py::test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost:5432@evil.net/-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost"@evil.net/-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost\@evil.net/-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost)@evil.net/-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes["postgres://u:pw@localhost"-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost?x=1-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost#frag-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[(https://u:pw@db.example.test)-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[postgres://u:pw@LOCALHOST/db-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[postgres://u:pw@localhost:5432/db-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[postgres://u:pw@[::1]:8080/-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[postgres://user:pass@localhost-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@api.example.com/x-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[scheme://user:password@host.example, the password-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost.evil.net/-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@127.0.0.1.evil.net/-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@example.com.evil.net/-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost@evil.net/-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[a https://u:pw@localhost/ b https://u:pw@evil.net/-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[{"a":"postgres://u:pw@localhost","b":"x@y.z/"}-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@0.0.0.0/-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@127.0.0.2/-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@localhost./-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@db.corp.internal/r-True]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[https://u:pw@a.a.a.a.a.a.a.a.a.a.test/x-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[probe25-False]
-FAILED tests/worktree_cleanup/test_archive.py::test_documentation_host_exemption_probes[probe26-True]
-================= 36 failed, 4 passed, 189 deselected in 5.48s =================
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-regex-timing.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-regex-timing.log
deleted file mode 100644
index 756fceb8f..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-regex-timing.log
+++ /dev/null
@@ -1,4 +0,0 @@
- 200023 bytes      0.03 ms  match=True  dotted 1-char labels, ~200 KB, then a real host
- 198416 bytes      0.22 ms  match=True  63-char labels, ~200 KB, no end
- 217600 bytes     46.64 ms  match=False  126 one-char labels before .test, repeated to ~200 KB
-claim: measured on these three inputs only; not a full worst-case analysis
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-test.log
deleted file mode 100644
index 6e8a71593..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t5-test.log
+++ /dev/null
@@ -1,53 +0,0 @@
-============================= test session starts ==============================
-platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
-SuperClaude: 6.1.0
-rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1168
-configfile: pyproject.toml
-plugins: anyio-4.16.0, superclaude-6.1.0
-collected 1369 items
-
-tests/worktree_cleanup/test_archive.py ................................. [  2%]
-........................................................................ [  7%]
-........................................................................ [ 12%]
-....................................................                     [ 16%]
-tests/worktree_cleanup/test_automation_definition.py .........           [ 17%]
-tests/worktree_cleanup/test_facts.py ................................... [ 19%]
-..............................................................           [ 24%]
-tests/worktree_cleanup/test_git_facts.py .................               [ 25%]
-tests/worktree_cleanup/test_pipeline.py ..................               [ 27%]
-tests/worktree_cleanup/test_removal.py ................................. [ 29%]
-....................                                                     [ 30%]
-tests/worktree_cleanup/test_rules.py ................................... [ 33%]
-........................................................................ [ 38%]
-........................................................                 [ 42%]
-tests/worktree_cleanup/test_runner.py .................................. [ 45%]
-........................................................................ [ 50%]
-..........................................                               [ 53%]
-tests/worktree_cleanup/test_safety.py .................................. [ 56%]
-........................................................                 [ 60%]
-tests/worktree_cleanup/test_verbs.py ................................... [ 62%]
-................................................                         [ 66%]
-tests/commands/test_auggie_review_remediation_chain.py ............      [ 67%]
-tests/commands/test_auggie_review_revagent.py ............               [ 68%]
-tests/commands/test_closeout_command.py ..........                       [ 68%]
-tests/commands/test_coordinator_command.py ...........                   [ 69%]
-tests/commands/test_frontmatter_delimiters.py .                          [ 69%]
-tests/commands/test_git_command.py ....................                  [ 71%]
-tests/commands/test_graph_command.py ................................... [ 73%]
-.................                                                        [ 74%]
-tests/commands/test_help_command.py ......                               [ 75%]
-tests/commands/test_help_text_fixes.py .................                 [ 76%]
-tests/commands/test_impact_command.py .................................. [ 79%]
-...............................................                          [ 82%]
-tests/commands/test_issue_command.py ................................... [ 85%]
-.............................                                            [ 87%]
-tests/commands/test_pragmatic_plain_english.py .....                     [ 87%]
-tests/commands/test_research_command.py ..                               [ 87%]
-tests/commands/test_routing_plugin_parity.py ......                      [ 88%]
-tests/commands/test_sweep_command.py ................................... [ 90%]
-........................................................................ [ 95%]
-..............                                                           [ 96%]
-tests/commands/test_workflow_command.py .......................          [ 98%]
-tests/commands/test_worktrees_command.py ...................             [100%]
-
-======================= 1369 passed in 66.26s (0:01:06) ========================
diff --git a/tests/worktree_cleanup/test_archive.py b/tests/worktree_cleanup/test_archive.py
index 774340185..66ec511b9 100644
--- a/tests/worktree_cleanup/test_archive.py
+++ b/tests/worktree_cleanup/test_archive.py
@@ -2339,6 +2339,9 @@ def test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refuse
     (case.repo.main / "cfg.txt").write_bytes(head)
     prep(case)
     (case.path / "cfg.txt").write_bytes(head.replace(b"b\n", b"b edited\n"))
+    diff = raw_git(case.path, "diff", *PATCH_FLAGS, "HEAD")
+    holders = [ln for ln in diff.split(b"\n") if b"hunter2pass" in ln]
+    assert holders and all(ln[:1] == b" " for ln in holders)  # on a context line only
     assert refused(case, tmp_path, "hunter2pass") == CONTEXT_REASON + TRACKED
 
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 first=A1 origin=new ac=T5.AC1 at=tests/worktree_cleanup/test_archive.py:2335 anchor="each red test asserts its precondition in-test" chk=y,n,n,n family=red-precondition fix=after writing the edited cfg.txt, read raw_git(case.path, "diff", *PATCH_FLAGS, "HEAD") and assert that every line holding b"hunter2pass" starts with b" ", as the first test does at 2233-2236 covers="each red test asserts its precondition in-test": test_a_real_credential_after_a_documentation_url_on_a_context_line_is_refused fails before the fix (t5-red.log:242), but it has no in-test check of where its URL line sits in the diff. The requirements file (merged-requirements.md:136) says "as the first test (context, working)", and the first test has that check. Mitigation: the refusal-reason assertion at 2342 already rules out an added line.
Saved-probe re-check hit locations (may be empty): tests/worktree_cleanup/test_archive.py:2185
tests/worktree_cleanup/test_archive.py:2193
tests/worktree_cleanup/test_archive.py:2203
tests/worktree_cleanup/test_archive.py:2217
tests/worktree_cleanup/test_archive.py:2258
tests/worktree_cleanup/test_archive.py:2295
tests/worktree_cleanup/test_archive.py:2299
tests/worktree_cleanup/test_archive.py:2313
tests/worktree_cleanup/test_archive.py:2335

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
