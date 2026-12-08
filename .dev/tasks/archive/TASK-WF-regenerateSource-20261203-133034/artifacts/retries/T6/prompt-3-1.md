271a4389513aaf1932ea1a60df6edce5617a51ad
Review one task for spec compliance.

Task brief: Task 6 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-133034/TASK-WF-regenerateSource-20261203-133034.md: the section "## Task 6: Save symlinks as symlinks and nested git folders as .git-embedded without following links or leaking secrets", its body and its "Acceptance criteria:" bullets, numbered T6.AC1, T6.AC2 and so on in source order. Read that section of the plan file yourself.
Global constraints: the plan's "## Constraints" section in /home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-133034/TASK-WF-regenerateSource-20261203-133034.md (read it).
Start sha: 271a4389513aaf1932ea1a60df6edce5617a51ad
Diff against the start snapshot: the file /tmp/claude-1000/impl881/T6-diff.txt (the output of `git diff 271a4389513aaf1932ea1a60df6edce5617a51ad -- scripts/worktree_cleanup.py tests/worktree_cleanup/test_archive.py tests/worktree_cleanup/test_removal.py`). Codegraph context: index_state: stale, checked_at: 2026-12-03T13:42:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-881, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-881. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: dependents of the changed symbols are in the touched files or their tests unless the diff file lists otherwise.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 7a643de8d..6c2644c3c 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -2356,8 +2356,10 @@ def first_secret(worktree: str, rels: Sequence[str]) -> str | None:
     return None
 
 
-# scheme://user:password@host, the password being any non-empty text
-_URL_CREDENTIAL_RE = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*://[^/\s:@]+:[^/\s@]+@")
+# scheme://user:password@host, the password being any non-empty text. Every part is bounded.
+_URL_CREDENTIAL_PATTERN = r"[A-Za-z][A-Za-z0-9+.-]{0,30}://[^/\s:@]{1,256}:[^/\s@]{1,256}@"
+_URL_CREDENTIAL_RE = re.compile(_URL_CREDENTIAL_PATTERN)
+_URL_CREDENTIAL_BYTES_RE = re.compile(_URL_CREDENTIAL_PATTERN.encode("ascii"))
 
 
 def url_credential(text: str) -> bool:
@@ -2365,12 +2367,29 @@ def url_credential(text: str) -> bool:
     return _URL_CREDENTIAL_RE.search(text) is not None
 
 
+def _scan_stream(path: str) -> bool:
+    """True when a regular file holds a token shape or a URL password anywhere in its bytes.
+
+    Read in 1 MiB blocks with a tail kept between them, so a match split across two blocks
+    is still found. A file that is not regular (lstat) is never opened and gives False.
+    """
+    if not stat.S_ISREG(os.lstat(path).st_mode):
+        return False
+    keep = 1024  # longer than every bounded shape above
+    tail = b""
+    with open(path, "rb") as handle:
+        for block in iter(lambda: handle.read(1 << 20), b""):
+            data = tail + block
+            if _bytes_have_secret(data) or _URL_CREDENTIAL_BYTES_RE.search(data):
+                return True
+            tail = data[-keep:]
+    return False
+
+
 def stored_name(rel: str) -> str:
     """The name a saved path has in the evidence repo: a ``.git`` folder cannot be held
     there, so every path part named ``.git`` is stored as ``.git-embedded``."""
-    return "/".join(
-        GIT_EMBEDDED if part == ".git" else part for part in rel.split("/")
-    )
+    return "/".join(GIT_EMBEDDED if part == ".git" else part for part in rel.split("/"))
 
 
 def _inside_top(path: str, top: str) -> bool:
@@ -2412,9 +2431,7 @@ def check_save_paths(worktree: str, rels: Sequence[str]) -> str | None:
     return None
 
 
-def expand_nested(
-    worktree: str, rels: Sequence[str]
-) -> tuple[list[str], list[str]]:
+def expand_nested(worktree: str, rels: Sequence[str]) -> tuple[list[str], list[str]]:
     """List every nested git folder among ``rels`` file by file.
 
     Returns (the paths with each nested folder replaced by the files and symlinks under
@@ -2456,61 +2473,68 @@ def _display(folder: str, worktree: str | None) -> str:
     return os.path.relpath(folder, os.path.realpath(worktree)).replace(os.sep, "/")
 
 
-def _git_object_hit(data: bytes) -> tuple[str | None, bool]:
+def _git_object_hit(data: bytes) -> tuple[str | None, bool, set[str]]:
     """Scan the output of ``git cat-file --batch-all-objects --batch``.
 
     Returns (the id of the first object with token-shaped bytes, whether the output could
-    be read as a list of objects). The matched text is never kept.
+    be read as a list of objects, the ids of the objects read). The matched text is never
+    kept.
     """
+    ids: set[str] = set()
     pos, size_all = 0, len(data)
     while pos < size_all:
         end = data.find(b"\n", pos)
         head = data[pos:end].split(b" ") if end >= 0 else []
         if len(head) != 3 or not head[2].isdigit():
-            return None, False
+            return None, False, ids
         start = end + 1
         stop = start + int(head[2])
         if stop >= size_all or data[stop] != 10:  # an object is followed by a newline
-            return None, False
+            return None, False, ids
+        oid = head[0].decode("ascii", "replace")
+        ids.add(oid)
         if any(rx.search(data, start, stop) for rx in SECRET_CONTENT_RES):
-            return head[0].decode("ascii", "replace"), True
+            return oid, True, ids
         pos = stop + 1
-    return None, True
+    return None, True, ids
+
 
+_LOOSE_OBJECT_RE = re.compile(r"^objects/([0-9a-f]{2})/([0-9a-f]{38}|[0-9a-f]{62})$")
+_PACK_RE = re.compile(r"^objects/pack/(pack-[0-9a-f]+)\.pack$")
 
-_LOOSE_OBJECT_RE = re.compile(r"^[0-9a-f]{2}/(?:[0-9a-f]{38}|[0-9a-f]{62})$")
-_PACK_FILE_RE = re.compile(r"^pack/(pack-[0-9a-f]+)\.(pack|idx|rev|bitmap|mtimes)$")
+
+def _looks_like_git_data(path: str) -> bool:
+    """True when the first bytes are a zlib header (a loose object) or ``PACK``."""
+    with open(path, "rb") as handle:
+        head = handle.read(4)
+    if head == b"PACK":
+        return True
+    return len(head) >= 2 and head[0] & 0x0F == 8 and ((head[0] << 8) | head[1]) % 31 == 0
 
 
-def _has_unread_object_file(gitdir: str) -> bool:
-    """True when ``.git/objects`` holds a file that ``git cat-file`` would not read.
+def _unread_git_data(gitdir: str, rel: str, ids: set[str]) -> bool:
+    """True when a file under ``objects/`` holds compressed git data that git did not read.
 
-    Only loose objects, packs with their ``.idx`` and a few git-written index files pass.
-    Nothing is followed: a symlink always counts as unread.
+    Only a loose object whose id ``cat-file`` listed, or a pack whose ``.idx`` is a regular
+    file next to it, is read. This only ever refuses; it never lets a file skip a scan.
+    shortcut: a valid pack that has its .idx could hide extra bytes the index never points
+    to (closing that needs git verify-pack, which is not an allowed command), and a stray
+    file compressed with gzip or another non-git format is scanned only as raw bytes, the
+    same limit every top-level saved file already has.
     """
-    root = os.path.join(gitdir, "objects")
-    if not os.path.isdir(root):
-        return True
-    for dirpath, dirs, names in os.walk(root):
-        here = os.path.relpath(dirpath, root).replace(os.sep, "/")
-        here = "" if here == "." else here + "/"
-        if any(os.path.islink(os.path.join(dirpath, d)) for d in dirs):
+    if not _looks_like_git_data(os.path.join(gitdir, rel.replace("/", os.sep))):
+        return False
+    loose = _LOOSE_OBJECT_RE.match(rel)
+    if loose and loose.group(1) + loose.group(2) in ids:
+        return False
+    pack = _PACK_RE.match(rel)
+    if pack:
+        idx = os.path.join(gitdir, "objects", "pack", pack.group(1) + ".idx")
+        try:
+            return not stat.S_ISREG(os.lstat(idx).st_mode)
+        except FileNotFoundError:
             return True
-        for n in names:
-            rel = here + n
-            if not stat.S_ISREG(os.lstat(os.path.join(dirpath, n)).st_mode):
-                return True
-            if _LOOSE_OBJECT_RE.match(rel) or rel in ("info/packs", "info/commit-graph"):
-                continue
-            if rel.startswith("info/commit-graphs/"):
-                continue
-            m = _PACK_FILE_RE.match(rel)
-            if not m:
-                return True
-            need = ".idx" if m.group(2) == "pack" else ".pack"
-            if not os.path.isfile(os.path.join(root, "pack", m.group(1) + need)):
-                return True
-    return False
+    return True
 
 
 def scan_nested_repos(
@@ -2519,8 +2543,8 @@ def scan_nested_repos(
     """Why the nested git folders cannot be saved safely (None when all can).
 
     Reads every object of each store (reachable or not), the path names in its history,
-    and every file of its ``.git`` except ``objects/``. A reason names the folder, file or
-    path only and never holds the matched text. Writes nothing.
+    and then every file of its ``.git``, ``objects/`` included, byte for byte. A reason
+    names the folder, file or path only and never holds the matched text. Writes nothing.
     """
     runner.register_nested(folders)
     for folder in folders:
@@ -2533,12 +2557,6 @@ def scan_nested_repos(
             for sub in ("modules", "worktrees", os.path.join("objects", "info", "alternates"))
         ):
             return f"{name} does not keep all its objects in its own .git"
-        try:
-            unread = _has_unread_object_file(gitdir)
-        except OSError as exc:
-            return f"{name} could not be scanned ({type(exc).__name__})"
-        if unread:
-            return f"{name} has a file in .git/objects that git cannot read, so it was not scanned"
         try:
             objects = runner.run(
                 ["git", "cat-file", "--batch-all-objects", "--batch"],
@@ -2554,7 +2572,7 @@ def scan_nested_repos(
             return f"{name} could not be scanned (its git output is too large)"
         if objects.returncode != 0 or listing.returncode != 0:
             return f"{name} could not be scanned (git failed)"
-        oid, readable = _git_object_hit(objects.stdout_bytes or b"")
+        oid, readable, ids = _git_object_hit(objects.stdout_bytes or b"")
         if not readable:
             return f"{name} could not be scanned (its object list could not be read)"
         if oid:
@@ -2563,39 +2581,46 @@ def scan_nested_repos(
             _oid, _, path = line.partition(" ")
             if path and SECRET_NAME_RE.search(path):
                 return f"possible secret in {name}: a secret-named path in its history ({path})"
-        try:
-            rels: list[str] = []
-            for dirpath, dirs, names in os.walk(gitdir):
-                here = os.path.relpath(dirpath, gitdir)
-                if here == ".":
-                    dirs[:] = [d for d in dirs if d != "objects"]
-                    here = ""
-                rels.extend(os.path.join(here, n) for n in names)
-                rels.extend(
-                    os.path.join(here, d)
-                    for d in dirs
-                    if os.path.islink(os.path.join(dirpath, d))
-                )
-            rels = [r.replace(os.sep, "/") for r in sorted(rels)]
-            hit = first_secret(gitdir, rels)
-            if hit is None:
-                for rel in rels:
-                    full = os.path.join(gitdir, rel)
-                    mode = os.lstat(full).st_mode
-                    if stat.S_ISLNK(mode):
-                        text = os.fsencode(os.readlink(full)).decode("latin-1")
-                    elif stat.S_ISREG(mode):
-                        with open(full, "rb") as handle:
-                            text = handle.read().decode("latin-1")
-                    else:
-                        continue
-                    if url_credential(text):
-                        hit = rel
-                        break
-        except OSError as exc:
-            return f"{name} could not be scanned ({type(exc).__name__})"
-        if hit is not None:
-            return f"possible secret in {name}/.git/{hit}"
+        problem = _scan_git_folder(gitdir, name, ids)
+        if problem:
+            return problem
+    return None
+
+
+def _raise(exc: OSError) -> None:
+    raise exc
+
+
+def _scan_git_folder(gitdir: str, name: str, ids: set[str]) -> str | None:
+    """Walk the whole ``.git`` (nothing is pruned) and scan every file's bytes."""
+    try:
+        for dirpath, dirs, names in os.walk(gitdir, onerror=_raise):
+            here = os.path.relpath(dirpath, gitdir).replace(os.sep, "/")
+            here = "" if here == "." else here + "/"
+            for entry in [*sorted(dirs), *sorted(names)]:
+                rel = here + entry
+                full = os.path.join(dirpath, entry)
+                in_objects = rel == "objects" or rel.startswith("objects/")
+                mode = os.lstat(full).st_mode
+                if stat.S_ISDIR(mode):
+                    continue
+                if stat.S_ISLNK(mode):
+                    if in_objects:
+                        return f"{name} has a link or special file in .git/objects"
+                    text = os.fsencode(os.readlink(full))
+                    if _bytes_have_secret(text) or _URL_CREDENTIAL_BYTES_RE.search(text):
+                        return f"possible secret in {name}/.git/{rel}"
+                    continue
+                if not stat.S_ISREG(mode):
+                    if in_objects:
+                        return f"{name} has a link or special file in .git/objects"
+                    return f"{name} has a special file in .git ({rel})"
+                if SECRET_NAME_RE.search(rel) or _scan_stream(full):
+                    return f"possible secret in {name}/.git/{rel}"
+                if in_objects and _unread_git_data(gitdir, rel, ids):
+                    return f"{name} has git data in .git/objects that git did not read"
+    except OSError as exc:
+        return f"{name} could not be scanned ({type(exc).__name__})"
     return None
 
 
@@ -2775,9 +2800,9 @@ def _folder_digests(clone: str, folder: str) -> dict[str, set[str]]:
     base, found = os.path.join(clone, folder), {}
     top = os.path.join(base, "files")
     for full in _walk_entries(top):
-        found.setdefault(
-            os.path.relpath(full, top).replace(os.sep, "/"), set()
-        ).add(digest_of(full))
+        found.setdefault(os.path.relpath(full, top).replace(os.sep, "/"), set()).add(
+            digest_of(full)
+        )
     parts = archive_parts(base)
     if parts:
         for name, digest in archive_members(parts):
@@ -2946,16 +2971,19 @@ def archive_worktree(
     stored = {p: stored_name(p) for p in untracked + ignored}
     if len(set(stored.values())) != len(stored):
         return _fail("two saved paths would have the same name in the saved copy")
-    # every scan runs before anything is written
+    nested = sorted({*nested_u, *nested_i})
+    top = os.path.realpath(worktree)
+    scanned = tuple(_display(f, top) + "/.git/" for f in nested)
+    # every scan runs before anything is written; the digests come first, so a file that
+    # changes after them fails the digest check in the copy loop
     try:
-        problem = scan_nested_repos(runner, sorted({*nested_u, *nested_i}), worktree)
+        digests_now = {p: digest_of(os.path.join(worktree, p)) for p in stored}
+        problem = scan_nested_repos(runner, nested, worktree)
         if problem:
             return _fail(problem)
         secret = first_secret(
-            worktree,
-            [p for p in untracked + ignored if ".git" not in p.split("/")],
+            worktree, [p for p in stored if not p.startswith(scanned)]
         )
-        digests_now = {p: digest_of(os.path.join(worktree, p)) for p in stored}
     except (OSError, ValueError) as exc:
         return _fail(f"a file could not be read ({type(exc).__name__})")
     if secret:
diff --git a/tests/worktree_cleanup/test_archive.py b/tests/worktree_cleanup/test_archive.py
index 5562eac66..ad74f18f9 100644
--- a/tests/worktree_cleanup/test_archive.py
+++ b/tests/worktree_cleanup/test_archive.py
@@ -996,6 +996,21 @@ def test_check_save_paths_takes_links_and_nested_folders_but_not_pipes_or_escape
     )
 
 
+def test_a_socket_under_dev_is_refused_as_not_a_regular_file(wc, case, monkeypatch):
+    import socket
+
+    tasks = case.path / ".dev" / "tasks"
+    monkeypatch.chdir(tasks)  # a socket path is limited to about 108 bytes: bind a short name
+    sock = socket.socket(socket.AF_UNIX)
+    try:
+        sock.bind("s.sock")
+        assert wc.check_save_paths(str(case.path), [".dev/tasks/s.sock"]) == (
+            ".dev/tasks/s.sock is not a regular file"
+        )
+    finally:
+        sock.close()
+
+
 def test_an_archive_stores_a_link_as_a_link_and_a_nested_git_folder_as_git_embedded(
     wc, tmp_path
 ):
@@ -1194,23 +1209,142 @@ def test_a_nested_git_folder_that_has_another_object_store_is_refused(case, kind
     assert not Path(case.clone).exists()
 
 
+@pytest.mark.parametrize("kind", ["gc-clean", "commit-graph-and-midx"])
+def test_a_clean_repository_after_gc_commit_graph_and_multi_pack_index_passes(case, kind):
+    folder = make_nested(case)
+    assert scan(case, folder) is None  # loose objects
+    git_in(folder, "gc", "-q")
+    assert any((folder / ".git" / "objects" / "pack").glob("*.pack"))
+    assert scan(case, folder) is None  # packed objects
+    if kind == "commit-graph-and-midx":
+        git_in(folder, "commit-graph", "write", "--reachable")
+        git_in(folder, "multi-pack-index", "write")
+        assert (folder / ".git" / "objects" / "info" / "commit-graph").is_file()
+        assert (folder / ".git" / "objects" / "pack" / "multi-pack-index").is_file()
+        assert scan(case, folder) is None
+
+
+def test_plain_text_under_objects_that_holds_no_token_passes(case):
+    folder = make_nested(case)
+    write(folder / ".git" / "objects" / "stray.txt", "stray note\n")
+    assert scan(case, folder) is None
+
+
 @pytest.mark.parametrize(
-    "rel", ["objects/stray.txt", "objects/pack/tmp_pack_x", "objects/pack/pack-abc123.pack"]
+    "rel", ["objects/info/commit-graphs/notes.txt", "objects/info/packs", "objects/stray.txt"]
 )
-def test_a_nested_git_file_that_git_cannot_read_under_objects_is_refused(case, rel):
+def test_a_token_in_a_file_under_objects_that_cat_file_never_reads_refuses_the_save(
+    case, rel
+):
     folder = make_nested(case)
-    write(folder / ".git" / rel, "x\n")
-    assert scan(case, folder) == (
-        ".dev/nested has a file in .git/objects that git cannot read, so it was not scanned"
-    )
+    secret = token_like()
+    write(folder / ".git" / rel, f"note {secret}\n")
+    reason = scan(case, folder)
+    assert reason == f"possible secret in .dev/nested/.git/{rel}"
+    assert_names_only(reason, secret)
+    result = case.run()  # the whole save stops too, and writes nothing to the clone
+    assert result.reason == f"saved copy failed: {reason}"
+    assert not Path(case.clone).exists()
 
 
-def test_a_nested_repository_with_loose_and_packed_objects_still_passes(case):
+def test_a_password_url_in_a_file_under_objects_refuses_the_save(case):
+    folder = make_nested(case)
+    write(folder / ".git" / "objects" / "info" / "extra", "u = https://a:hunter2pass@x.invalid/r\n")
+    reason = scan(case, folder)
+    assert reason == "possible secret in .dev/nested/.git/objects/info/extra"
+    assert "hunter2pass" not in reason
+
+
+def test_a_secret_named_file_under_objects_refuses_the_save_by_name(case):
+    folder = make_nested(case)
+    write(folder / ".git" / "objects" / "info" / "server.key", "plain\n")
+    assert scan(case, folder) == "possible secret in .dev/nested/.git/objects/info/server.key"
+
+
+def test_a_token_appended_to_a_real_pack_index_refuses_the_save(case):
     folder = make_nested(case)
-    assert scan(case, folder) is None  # loose objects
     git_in(folder, "gc", "-q")
-    assert any((folder / ".git" / "objects" / "pack").glob("*.pack"))
-    assert scan(case, folder) is None  # packed objects
+    pack_dir = folder / ".git" / "objects" / "pack"
+    idx = next(pack_dir.glob("pack-*.idx"))
+    pack = idx.with_suffix(".pack")
+    secret = token_like()
+    # the last 40 bytes of an index are the pack's checksum and its own; a token there
+    # leaves git able to read the pack once the pack's last 20 bytes agree
+    mark = b" " + secret.encode() + b"000"  # 40 bytes; the space keeps the token shape intact
+    for path, data in (
+        (idx, idx.read_bytes()[:-40] + mark),
+        (pack, pack.read_bytes()[:-20] + mark[:20]),
+    ):
+        path.chmod(0o644)
+        path.write_bytes(data)
+    reason = scan(case, folder)
+    assert reason == f"possible secret in .dev/nested/.git/objects/pack/{idx.name}"
+    assert_names_only(reason, secret)
+
+
+@pytest.mark.parametrize("what", ["link-to-file", "link-to-folder"])
+def test_a_link_under_objects_refuses_the_save(case, what):
+    folder = make_nested(case)
+    objects = folder / ".git" / "objects"
+    if what == "link-to-file":
+        (objects / "info" / "link").symlink_to("../../HEAD")
+    else:
+        (objects / "linkdir").symlink_to("../refs")
+    assert scan(case, folder) == ".dev/nested has a link or special file in .git/objects"
+
+
+def test_a_pipe_under_objects_refuses_the_save_without_opening_it(case):
+    folder = make_nested(case)
+    os.mkfifo(folder / ".git" / "objects" / "info" / "pipe")
+    assert scan(case, folder) == ".dev/nested has a link or special file in .git/objects"
+
+
+def test_a_link_outside_objects_is_scanned_by_its_text_only(case, tmp_path):
+    folder = make_nested(case)
+    target = write(tmp_path / "elsewhere.txt", f"{token_like()}\n")
+    (folder / ".git" / "note-link").symlink_to(target)  # its target holds a token
+    assert scan(case, folder) is None  # the target is never opened
+    (folder / ".git" / "text-link").symlink_to("x/" + token_like())
+    assert scan(case, folder) == "possible secret in .dev/nested/.git/text-link"
+    (folder / ".git" / "text-link").unlink()
+    (folder / ".git" / "url-link").symlink_to("https://u:hunter2pass@x.invalid/r")
+    assert scan(case, folder) == "possible secret in .dev/nested/.git/url-link"
+
+
+UNREAD = ".dev/nested has git data in .git/objects that git did not read"
+
+
+def _zlib_token():
+    import zlib
+
+    return zlib.compress(b"blob 40\0" + token_like().encode())
+
+
+def test_a_pack_header_file_without_an_index_refuses_the_save(case):
+    folder = make_nested(case)
+    (folder / ".git" / "objects" / "pack" / "pack-abc123.pack").write_bytes(
+        b"PACK\0\0\0\2" + b"\0" * 24
+    )
+    assert scan(case, folder) == UNREAD
+
+
+def test_a_compressed_tmp_pack_file_refuses_the_save_though_a_raw_scan_sees_nothing(case):
+    folder = make_nested(case)
+    blob = _zlib_token()
+    assert token_like().encode() not in blob
+    (folder / ".git" / "objects" / "pack" / "tmp_pack_x").write_bytes(blob)
+    reason = scan(case, folder)
+    assert reason == UNREAD
+    assert_names_only(reason, token_like())
+
+
+def test_a_file_named_like_a_loose_object_that_cat_file_did_not_list_refuses_the_save(case):
+    folder = make_nested(case)
+    # 62 hex digits is a loose name of a sha256 store; this store is sha1, so git lists nothing
+    name = "ab/" + "c" * 62
+    (folder / ".git" / "objects" / "ab").mkdir(exist_ok=True)
+    (folder / ".git" / "objects" / name).write_bytes(_zlib_token())
+    assert scan(case, folder) == UNREAD
 
 
 @pytest.mark.parametrize("failing", ["cat-file", "rev-list"])
@@ -1273,3 +1407,82 @@ def test_nested_scans_run_only_through_the_registered_nested_shapes(case):
 def test_a_changed_path_that_is_a_folder_does_not_make_first_secret_raise(wc, case):
     make_nested(case)
     assert wc.first_secret(str(case.path), [".dev/nested", ".dev/nested/"]) is None
+
+
+def test_a_token_split_across_two_blocks_of_a_nested_git_file_is_found(wc, tmp_path):
+    secret = token_like()
+    path = tmp_path / "f"
+    path.write_bytes(b"x" * ((1 << 20) - 10) + b" " + secret.encode() + b" tail")
+    assert wc._scan_stream(str(path)) is True
+    url = tmp_path / "u"
+    url.write_bytes(b"x" * ((1 << 20) - 20) + b"https://a:hunter2pass@h.invalid/r")
+    assert wc._scan_stream(str(url)) is True
+    clean = tmp_path / "clean"
+    clean.write_bytes(b"x" * ((1 << 20) + 100))
+    assert wc._scan_stream(str(clean)) is False
+    os.mkfifo(tmp_path / "pipe")
+    assert wc._scan_stream(str(tmp_path / "pipe")) is False  # never opened
+
+
+def test_a_pipe_in_a_nested_git_folder_outside_objects_refuses_the_save(case):
+    folder = make_nested(case)
+    os.mkfifo(folder / ".git" / "pipe")
+    assert scan(case, folder) == ".dev/nested has a special file in .git (pipe)"
+
+
+@pytest.mark.skipif(os.geteuid() == 0, reason="root can read any file")
+def test_an_unreadable_file_in_a_nested_git_folder_refuses_the_save_by_error_type(case):
+    folder = make_nested(case)
+    hidden = write(folder / ".git" / "objects" / "info" / "hidden", "plain\n")
+    hidden.chmod(0)
+    try:
+        assert scan(case, folder) == ".dev/nested could not be scanned (PermissionError)"
+    finally:
+        hidden.chmod(0o600)
+
+
+@pytest.mark.skipif(os.geteuid() == 0, reason="root can read any file")
+def test_a_folder_in_a_nested_git_folder_that_cannot_be_listed_is_not_skipped(case):
+    folder = make_nested(case)
+    closed = folder / ".git" / "objects" / "closed"
+    write(closed / "note", f"{token_like()}\n")
+    closed.chmod(0)
+    try:
+        assert scan(case, folder) == ".dev/nested could not be scanned (PermissionError)"
+    finally:
+        closed.chmod(0o700)
+
+
+def test_a_token_in_a_working_file_of_a_nested_folder_is_still_found_by_the_top_scan(case):
+    make_nested(case)
+    secret = token_like()
+    write(case.path / ".dev" / "nested" / "new.txt", f"key = {secret}\n")
+    result = case.run()
+    assert result.reason == "saved copy failed: possible secret in .dev/nested/new.txt"
+    assert secret not in result.reason and not Path(case.clone).exists()
+
+
+def test_a_file_that_changes_while_the_nested_scan_runs_is_not_saved(
+    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path
+):
+    seen = {"done": False}
+    holder = {}
+
+    def edit_during_scan(argv, cwd):
+        if "cat-file" in argv and not seen["done"]:
+            seen["done"] = True
+            (holder["case"].path / ".dev" / "tasks" / "a b.md").write_text(
+                "changed during the scan\n", encoding="utf-8"
+            )
+        return None
+
+    c = Case(
+        wc, runner_cls, throwaway_repo, evidence_bare, tmp_path,
+        replies={"git": edit_during_scan},
+    )  # fmt: skip
+    holder["case"] = c
+    make_nested(c)
+    result = c.run()
+    assert not result.ok
+    assert result.reason.endswith("changed after it was checked for secrets")
+    assert c.remote_files(BASE) == []

Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B3 ac=scope at=scripts/worktree_cleanup.py:2505 anchor=scripts/worktree_cleanup.py:2505 chk=n,n,y,n family=nested-objects-unscanned fix=replace the startswith("info/commit-graphs/") prefix with an exact-name check and either refuse info/packs and info/commit-graph when they hold token-shaped bytes or run first_secret and url_credential over the allowed info files; add tests for a token in objects/info/commit-graphs/notes.txt and in objects/info/packs first=A2 origin=fix-induced: the whitelist added by the fix pass lets any file under .git/objects/info/commit-graphs/ pass by prefix, and info/packs and info/commit-graph pass by name, without their contents being read; git cat-file never opens them and the .git file scan skips objects/, so a token placed there is published unscanned.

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
