argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1442 diff --no-renames --patch-with-stat eebe6e67a71c8f881ff3e2352ee869fa11c37e88 4633e3d23a91cae3d299bb4936d48fb718b31afa -- src/superclaude/cli/dev_archive/core.py src/superclaude/cli/dev_archive/clean.py src/superclaude/cli/dev_archive/cli.py docs/developer-guide/dev-archive.md tests/dev_archive/test_submodule.py
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=545 of=545 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/attempt-2-20261227T223256Z-fc79cbca.log sha256=fc79cbcad2d0f6ef477216b6ba0fc0cad24f756263ffff8c4323fb6b95c5f57c bytes=24907 lines=545 redactions=0
@@ raw 1-545 sha256=fc79cbcad2d0f6ef477216b6ba0fc0cad24f756263ffff8c4323fb6b95c5f57c
 docs/developer-guide/dev-archive.md      |  17 +++
 src/superclaude/cli/dev_archive/clean.py |  71 ++++++++---
 src/superclaude/cli/dev_archive/cli.py   |  12 +-
 src/superclaude/cli/dev_archive/core.py  |  54 +++++++--
 tests/dev_archive/test_submodule.py      | 195 +++++++++++++++++++++++++++++++
 5 files changed, 322 insertions(+), 27 deletions(-)

diff --git a/docs/developer-guide/dev-archive.md b/docs/developer-guide/dev-archive.md
index 0c491ae72c..acf9a97156 100644
--- a/docs/developer-guide/dev-archive.md
+++ b/docs/developer-guide/dev-archive.md
@@ -75,6 +75,17 @@ There are two classes: `run-logs` (`*.log`, any size) and `jsonl-streams` (`*.js
 
 Before a file is deleted, a row is appended to `CLEANUP-SUMMARY.md` in the file's own folder: path, class, bytes, sha256, line count, the last commit that changed the file, and a short mechanical summary of the content. The file is deleted only after that row was read back. A summary file stays under 1,000 lines and at or under 200,000 bytes; further rows go to `CLEANUP-SUMMARY-2.md`, and so on.
 
+## When `.dev` is a submodule
+
+`.dev` may be its own repository, mounted as a submodule. The command works the same way and still prints, lists and archives paths as `.dev/...`, with these differences:
+
+- Git reads and staging for a path under `.dev/` happen in the `.dev` repository. `--stage` stages nothing in the code repository, and a list file records the `.dev` repository's commit.
+- A file's age counts from the commit that added it in the `.dev` repository. Items carried over when that repository was created are dated from the import, which only delays packing and clean-up.
+- `clean` needs a file's last change to be on the `.dev` repository's default branch (`origin/HEAD` there). `--shared-ref` still names the code repository's branch, whose files are searched for records. Both repositories are searched, each in its working tree and on its own shared branch.
+- A run started inside `.dev` acts on the code repository's `.dev`.
+- When `.dev` is not fetched, every subcommand refuses and writes nothing. Fetch it with `git submodule update --init .dev`.
+- To give a deleted file back, run `git show` in the `.dev` repository, with the path without `.dev/`: `git -C .dev show <commit>:runs/r1/out.log > .dev/runs/r1/out.log`.
+
 ## Finding a packed item and restoring it
 
 Archives are in `.dev/tasks/done-archive/`. Each week has one or more parts (`2026-W23.zip`, `2026-W23-2.zip`) and a per-week index (`2026-W23.index.tsv`) with one row per packed item: the item's path, the part, the part's sha256, the item's digest, its file count, its bytes and its age date.
@@ -96,6 +107,12 @@ git show <commit>:.dev/runs/r1/out.log > .dev/runs/r1/out.log
 sha256sum .dev/runs/r1/out.log                       # equals the sha256 of the row
 ```
 
+When `.dev` is a submodule the commit belongs to the `.dev` repository, and paths there have no `.dev/`, so the second command becomes:
+
+```bash
+git -C .dev show <commit>:runs/r1/out.log > .dev/runs/r1/out.log
+```
+
 ## Size rules
 
 - A part stays under 100 MB: the items of one part hold at most 95,000,000 bytes before compression.
diff --git a/src/superclaude/cli/dev_archive/clean.py b/src/superclaude/cli/dev_archive/clean.py
index 1865e45fd3..ed317ef5d3 100644
--- a/src/superclaude/cli/dev_archive/clean.py
+++ b/src/superclaude/cli/dev_archive/clean.py
@@ -59,6 +59,11 @@ SUMMARY_HEAD = (
     "| path | class | bytes | sha256 | lines | commit | summary |\n"
     "|---|---|---|---|---|---|---|\n"
 )
+# With .dev as its own repository the commit lives there, and its paths have no ".dev/".
+SUMMARY_HEAD_SUBMODULE = SUMMARY_HEAD.replace(
+    "`git show <commit>:<path>` returns a deleted file.",
+    "`git -C .dev show <commit>:<path without .dev/>` returns a deleted file.",
+)
 LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
 _LEVEL = {word: re.compile(rf"\b{word}\b") for word in LEVELS}
 _STAMP = re.compile(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}")
@@ -233,7 +238,8 @@ def _frozen_records(
             records.append((name, file.read_bytes()))
         else:  # deleted or replaced without a commit: the copy git still holds
             rev = "" if name in tracked else "HEAD"
-            records.append((name, _git_bytes(root, "show", f"{rev}:{name}")))
+            repo, inner = core.in_repo(root, name)
+            records.append((name, _git_bytes(repo, "show", f"{rev}:{inner}")))
     for archive in _archives(root):
         for member, data in _members(archive, frozen_only=True):
             records.append((f"{archive.name} member {member}", data))
@@ -265,6 +271,19 @@ class _State:
     cutoff: date
     min_age_days: int
     shared_ref: str
+    item_ref: str  # the shared branch of the repository that holds the candidates
+
+
+def _dev_shared_ref(root: Path) -> str:
+    """The default branch of the ``.dev`` repository, as its remote names it."""
+    ref = core.git(
+        root / ".dev", "symbolic-ref", "--quiet", "refs/remotes/origin/HEAD", ok=(0, 1)
+    ).strip()
+    if not ref:
+        raise core.Refused(
+            ".dev has no origin/HEAD; run `git -C .dev remote set-head origin --auto`"
+        )
+    return ref.removeprefix("refs/remotes/")
 
 
 def _early_reason(state: _State, item: Candidate) -> str:
@@ -291,7 +310,8 @@ def _early_reason(state: _State, item: Candidate) -> str:
     if where:
         return f"on the keep list ({where})"
     # --no-filters: the bytes on disk must be the stored ones, or git cannot give them back
-    blob = core.git(root, "hash-object", "--no-filters", "--", path).strip()
+    repo, inner = core.in_repo(root, path)
+    blob = core.git(repo, "hash-object", "--no-filters", "--", inner).strip()
     if state.head.get(path) != blob:
         return "its content differs from the blob HEAD holds"
     added = core.age_date(root, path)
@@ -300,23 +320,23 @@ def _early_reason(state: _State, item: Candidate) -> str:
     if datetime.fromisoformat(added.replace("Z", "+00:00")).date() > state.cutoff:
         return f"younger than {state.min_age_days} days"
     item.commit = core.git(
-        root, "log", "-1", "--format=%H", "--", core._lit(path)
+        repo, "log", "-1", "--format=%H", "--", core._lit(inner)
     ).strip()
     ancestor = subprocess.run(
         [
             "git",
             "-C",
-            str(root),
+            str(repo),
             "merge-base",
             "--is-ancestor",
             item.commit,
-            state.shared_ref,
+            state.item_ref,
         ],
         capture_output=True,
         check=False,
     ).returncode
     if ancestor != 0:
-        return f"its last change ({item.commit[:12]}) is not on {state.shared_ref}"
+        return f"its last change ({item.commit[:12]}) is not on {state.item_ref}"
     if core.secret_hit(root / path):
         return "has a secret hit"
     return ""
@@ -423,16 +443,23 @@ def _entry_folder(path: str) -> str:
 def _reference_search(root: Path, plan: CleanPlan, items: list[Candidate]) -> None:
     search = _Search(plan, items)
     shorts = sorted(search.by_short)
-    for record, number, text in _grep(root, shorts):
-        search.line(text, "worktree", record, "", number)
-    prefix = plan.shared_ref + ":"
-    for record, number, text in _grep(root, shorts, plan.shared_ref):
-        search.line(text, "shared-ref", record.removeprefix(prefix), "", number)
+    # git grep does not look inside a submodule, so each repository is searched
+    repos = [(root, "", plan.shared_ref)]
+    if core.dev_checkout(root):
+        repos.append((root / ".dev", ".dev/", _dev_shared_ref(root)))
+    for repo, lead, ref in repos:
+        for record, number, text in _grep(repo, shorts):
+            search.line(text, "worktree", lead + record, "", number)
+        prefix = ref + ":"
+        for record, number, text in _grep(repo, shorts, ref):
+            record = lead + record.removeprefix(prefix)
+            search.line(text, "shared-ref", record, "", number)
     for item in items:  # the bare file name, in the candidate's own entry folder only
         name = item.path.rsplit("/", 1)[-1]
-        folder = core._lit(_entry_folder(item.path))
-        for record, number, _text in _grep(root, [name], "--", folder):
-            search.add(item, name, "worktree", record, "", number)
+        repo, inner = core.in_repo(root, _entry_folder(item.path))
+        lead = ".dev/" if repo != root else ""
+        for record, number, _text in _grep(repo, [name], "--", core._lit(inner)):
+            search.add(item, name, "worktree", lead + record, "", number)
     needles = [(s.encode("utf-8", "surrogateescape"), s) for s in shorts]
     for archive in _archives(root) if items else []:
         for member, data in _members(archive):
@@ -485,11 +512,15 @@ def plan_clean(
         raise core.Refused(f"--shared-ref {shared_ref}: no such commit")
     ignored = tuple(sorted(core.repo_relative(root, p) for p in not_a_record))
     plan = CleanPlan(min_age_days, shared_ref, ignored, _candidates(root, classes))
-    tracked = set(_names(_git_bytes(root, "ls-files", "-z", "--", ".dev")))
+    repo, inner = core.in_repo(root, ".dev")
+    lead = ".dev/" if repo != root else ""
+    tracked = {
+        lead + n for n in _names(_git_bytes(repo, "ls-files", "-z", "--", inner))
+    }
     head = {}
-    for entry in _names(_git_bytes(root, "ls-tree", "-r", "-z", "HEAD", "--", ".dev")):
+    for entry in _names(_git_bytes(repo, "ls-tree", "-r", "-z", "HEAD", "--", inner)):
         meta, name = entry.split("\t", 1)
-        head[name] = meta.split()[2]
+        head[lead + name] = meta.split()[2]
     state = _State(
         root,
         tracked,
@@ -505,6 +536,7 @@ def plan_clean(
         (today or datetime.now(timezone.utc).date()) - timedelta(days=min_age_days),
         min_age_days,
         shared_ref,
+        _dev_shared_ref(root) if repo != root else shared_ref,
     )
     left = []
     for item in plan.candidates:
@@ -530,7 +562,7 @@ def plan_clean(
 
 def write_list(root: Path, plan: CleanPlan, target: Path) -> None:
     """The exact list of a dry run: a first line, then one row per file to delete."""
-    head = core.git(root, "rev-parse", "HEAD").strip()
+    head = core.git(core.in_repo(root, ".dev")[0], "rev-parse", "HEAD").strip()
     first = (
         LIST_KIND,
         plan.min_age_days,
@@ -645,6 +677,7 @@ def append_summary(
         "utf-8", "surrogateescape"
     )
     folder = (root / item.path).parent
+    head = SUMMARY_HEAD_SUBMODULE if core.dev_checkout(root) else SUMMARY_HEAD
     number = 1
     while True:
         target = _summary_file(folder, number)
@@ -653,7 +686,7 @@ def append_summary(
         old = target.read_bytes() if target.exists() else b""
         more = row
         if not old:
-            more = SUMMARY_HEAD.encode() + row
+            more = head.encode() + row
         elif not old.endswith(b"\n"):
             more = b"\n" + row
         new = old + more
diff --git a/src/superclaude/cli/dev_archive/cli.py b/src/superclaude/cli/dev_archive/cli.py
index 8709d01e76..c08c8847be 100644
--- a/src/superclaude/cli/dev_archive/cli.py
+++ b/src/superclaude/cli/dev_archive/cli.py
@@ -37,7 +37,17 @@ def _root() -> Path:
     )
     if done.returncode:
         raise click.ClickException("not inside a git repository")
-    return Path(done.stdout.strip()).resolve()
+    root = Path(done.stdout.strip()).resolve()
+    if root.name == ".dev":  # standing inside the .dev submodule: act on the repository
+        above = core.git(root, "rev-parse", "--show-superproject-working-tree").strip()
+        if above and Path(above).resolve() == root.parent:
+            root = root.parent
+    if core.unfetched_dev(root):
+        raise click.ClickException(
+            ".dev is a submodule that is not fetched; nothing was read or written. "
+            "Run: git submodule update --init .dev"
+        )
+    return root
 
 
 def _show(text: str) -> str:
diff --git a/src/superclaude/cli/dev_archive/core.py b/src/superclaude/cli/dev_archive/core.py
index 88a95d12f1..0dc640bc86 100644
--- a/src/superclaude/cli/dev_archive/core.py
+++ b/src/superclaude/cli/dev_archive/core.py
@@ -134,6 +134,31 @@ def git(root: Path, *args: str, ok: tuple[int, ...] = (0,)) -> str:
     return done.stdout
 
 
+def dev_checkout(root: Path) -> Path | None:
+    """``.dev`` when it is its own git repository (a fetched submodule), else None."""
+    dev = root / ".dev"
+    return dev if (dev / ".git").exists() else None
+
+
+def in_repo(root: Path, path: str) -> tuple[Path, str]:
+    """The repository that holds ``path``, and the path relative to it.
+
+    Paths are printed, listed and archived as ``.dev/...`` wherever git holds them.
+    """
+    dev = dev_checkout(root)
+    if dev and (path == ".dev" or path.startswith(".dev/")):
+        return dev, path[len(".dev/") :] or "."
+    return root, path
+
+
+def unfetched_dev(root: Path) -> bool:
+    """True when HEAD's index records ``.dev`` as a submodule that is not fetched."""
+    if dev_checkout(root):
+        return False
+    listing = git(root, "ls-files", "-s", "-z", "--", ".dev").split("\0")
+    return any(e.startswith("160000 ") and e.endswith("\t.dev") for e in listing)
+
+
 def sha256_file(path: Path) -> str:
     digest = hashlib.sha256()
     with path.open("rb") as handle:
@@ -165,6 +190,7 @@ def _lit(path: str) -> str:
 
 def age_date(root: Path, path: str) -> str | None:
     """Committer date of the earliest commit that added a file at ``path``."""
+    root, path = in_repo(root, path)
     lines = git(
         root, "log", "--diff-filter=A", "--format=%cI", "--", _lit(path)
     ).split()
@@ -457,12 +483,14 @@ def _row(item: Item, part: str, part_sha: str) -> str:
 
 def _tracked(root: Path, path: str) -> list[tuple[str, str]]:
     """(mode, path) of the tracked files under ``path``."""
-    out = git(root, "ls-files", "-s", "-z", "--", _lit(path))
+    repo, inner = in_repo(root, path)
+    lead = path[: len(path) - len(inner)]  # ".dev/" inside the submodule
+    out = git(repo, "ls-files", "-s", "-z", "--", _lit(inner))
     files = []
     for entry in out.split("\0"):
         if entry:
             meta, name = entry.split("\t", 1)
-            files.append((meta.split()[0], name))
+            files.append((meta.split()[0], lead + name))
     return files
 
 
@@ -471,6 +499,7 @@ def _differs_from_index(root: Path, path: str) -> bool:
 
     ``diff-files`` also lists files whose times alone changed, so each one is hashed.
     """
+    root, path = in_repo(root, path)
     names = [
         n
         for n in git(root, "diff-files", "--name-only", "-z", "--", _lit(path)).split(
@@ -499,9 +528,11 @@ def _skip_reason(
         part != part.rstrip(". ") for name in item.paths for part in name.split("/")
     ):
         return "a name ends in a dot or a space"  # restore would refuse the item
-    if git(root, "ls-files", "-o", "--exclude-standard", "-z", "--", _lit(path)):
+    repo, inner = in_repo(root, path)
+    others = ("ls-files", "-o", "--exclude-standard", "-z", "--", _lit(inner))
+    if git(repo, *others):
         return "holds a file git does not track"
-    if git(root, "ls-files", "-o", "-i", "--exclude-standard", "-z", "--", _lit(path)):
+    if git(repo, "ls-files", "-o", "-i", "--exclude-standard", "-z", "--", _lit(inner)):
         return "holds an ignored file"
     if _differs_from_index(root, path):
         return "holds a tracked file that differs from the index"
@@ -619,7 +650,7 @@ def plan(
 
 def write_list(root: Path, result: Plan, target: Path) -> None:
     """The exact list of a dry run: a first line, then one row per item to pack."""
-    head = git(root, "rev-parse", "HEAD").strip()
+    head = git(in_repo(root, ".dev")[0], "rev-parse", "HEAD").strip()
     lines = [f"pack\t{result.folder}\t{result.age_days}\t{head}\n"]
     for item in result.items:
         if item.status in ("pack", "packed"):
@@ -864,6 +895,15 @@ def stage(
     if held:
         unstaged = spool / f"{label}-unstaged-{stamp}.paths"
         write_output(root, unstaged, "".join(f"{p}\n" for p in held))
-    if staged:
-        git(root, "--literal-pathspecs", "add", f"--pathspec-from-file={listing}")
+    batches: dict[Path, list[str]] = {}
+    for path in staged:
+        repo, inner = in_repo(root, path)
+        batches.setdefault(repo, []).append(inner)
+    for repo, paths_in_repo in batches.items():
+        source = listing
+        if dev_checkout(root):  # each repository gets its own list, relative to it
+            name = "dev" if repo != root else "main"
+            source = spool / f"{label}-add-{name}-{stamp}.paths"
+            write_output(root, source, "".join(f"{p}\n" for p in paths_in_repo))
+        git(repo, "--literal-pathspecs", "add", f"--pathspec-from-file={source}")
     return staged, held, listing
diff --git a/tests/dev_archive/test_submodule.py b/tests/dev_archive/test_submodule.py
new file mode 100644
index 0000000000..fd61b3d0ac
--- /dev/null
+++ b/tests/dev_archive/test_submodule.py
@@ -0,0 +1,195 @@
+"""``superclaude dev-archive`` when ``.dev`` is a submodule (issue 1442). Local repositories only."""
+
+from __future__ import annotations
+
+import shutil
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.dev_archive import clean, core
+from superclaude.cli.main import main
+
+from .conftest import OLD, TODAY, Repo
+
+REF = "origin/integration"
+ALLOW_FILE = ("-c", "protocol.file.allow=always")
+LOG = ".dev/runs/r1/out.log"
+
+
+class SubRepo(Repo):
+    """A repository whose ``.dev`` is a submodule; ``commit`` commits in both."""
+
+    def __init__(self, tmp_path: Path):
+        seed = Repo(tmp_path / "devseed")
+        bare = tmp_path / "dev.git"
+        seed.git("clone", "-q", "--bare", str(seed.root), str(bare))
+        super().__init__(tmp_path / "repo")
+        self.git(*ALLOW_FILE, "submodule", "add", "-q", str(bare), ".dev")
+        self.dev = Repo.__new__(Repo)
+        self.dev.root = self.root / ".dev"
+        for key, value in (("user.email", "t@example.invalid"), ("user.name", "t")):
+            self.dev.git("config", key, value)
+        self.commit("mount")
+
+    def commit(self, message: str, when: str = OLD) -> None:
+        if hasattr(self, "dev"):
+            self.dev.git("add", "-A")
+            self.dev.git("commit", "-q", "--allow-empty", "-m", message, when=when)
+        self.git("add", "-A")
+        self.git("commit", "-q", "--allow-empty", "-m", message, when=when)
+
+
+def share(repo: Repo) -> None:
+    repo.git("update-ref", f"refs/remotes/{REF}", "HEAD")
+    if isinstance(repo, SubRepo):
+        repo.dev.git("push", "-q", "origin", "HEAD:work")
+        repo.dev.git("fetch", "-q", "origin")
+
+
+@pytest.fixture
+def sub(tmp_path):
+    return SubRepo(tmp_path / "s")
+
+
+def run(repo: Repo, monkeypatch, *args: str, cwd: str = "."):
+    monkeypatch.chdir(repo.root / cwd)
+    return CliRunner().invoke(main, ["dev-archive", *args])
+
+
+def dry_run(repo: Repo, monkeypatch, tmp_path: Path) -> tuple[str, str]:
+    target = tmp_path / "pack.list"
+    done = run(repo, monkeypatch, "plan", ".dev/tasks/done", "--age-days", "0")
+    assert done.exit_code == 0, done.output
+    core.plan(repo.root, ".dev/tasks/done", 0, list_out=target)
+    return str(target), core.sha256_file(target)
+
+
+def pack(repo: Repo, monkeypatch, tmp_path: Path, *extra: str):
+    target, digest = dry_run(repo, monkeypatch, tmp_path)
+    return run(
+        repo, monkeypatch, "pack", ".dev/tasks/done", "--age-days", "0", "--write",
+        "--list", target, "--list-sha256", digest, *extra,
+    )  # fmt: skip
+
+
+def test_plan_pack_and_restore_give_the_plain_folder_results(
+    sub, tmp_path, monkeypatch
+):
+    plain = Repo(tmp_path / "plain")
+    seen = {}
+    for name, repo in (("plain", plain), ("sub", sub)):
+        repo.item("TASK-X")
+        item = core.plan(repo.root, ".dev/tasks/done", 0).items[0]
+        done = pack(repo, monkeypatch, tmp_path, "--remove-originals", "--stage")
+        assert done.exit_code == 0, done.output
+        assert not (repo.root / ".dev/tasks/done/TASK-X").exists()
+        part = next(repo.archive.glob("*.zip")).name
+        listed = run(repo, monkeypatch, "list", part).output
+        read = run(repo, monkeypatch, "read", part, ".dev/tasks/done/TASK-X/a.md")
+        found = run(repo, monkeypatch, "search", "TASK-X")
+        back = run(repo, monkeypatch, "restore", "TASK-X", "--write")
+        assert back.exit_code == 0, back.output
+        assert (repo.root / ".dev/tasks/done/TASK-X/a.md").read_text() == "TASK-X\n"
+        seen[name] = (item.status, item.files, item.digest, listed, read.output,
+                      found.output)  # fmt: skip
+    assert seen["plain"] == seen["sub"]
+
+
+def test_staging_lands_in_the_dev_repository(sub, tmp_path, monkeypatch):
+    sub.item("TASK-X")
+    done = pack(sub, monkeypatch, tmp_path, "--remove-originals", "--stage")
+    assert done.exit_code == 0, done.output
+    staged = sub.dev.git("diff", "--cached", "--name-only").split()
+    assert "tasks/done/TASK-X/a.md" in staged
+    assert any(n.startswith("tasks/done-archive/") for n in staged)
+    assert sub.git("diff", "--cached", "--name-only") == ""
+
+
+def test_the_list_records_the_dev_commit_and_a_changed_item_is_left(
+    sub, tmp_path, monkeypatch
+):
+    sub.item("TASK-X")
+    target, digest = dry_run(sub, monkeypatch, tmp_path)
+    head = Path(target).read_text().splitlines()[0].split("\t")[-1]
+    assert head == sub.dev.git("rev-parse", "HEAD").strip()
+    sub.write(".dev/tasks/done/TASK-X/a.md", "changed\n")
+    sub.commit("changed")
+    done = run(
+        sub, monkeypatch, "pack", ".dev/tasks/done", "--age-days", "0", "--write",
+        "--list", target, "--list-sha256", digest, "--remove-originals",
+    )  # fmt: skip
+    assert done.exit_code == 0, done.output
+    assert (sub.root / ".dev/tasks/done/TASK-X/a.md").exists()
+
+
+def clean_run(repo: Repo, tmp_path: Path) -> clean.CleanResult:
+    target = tmp_path / "clean.list"
+    clean.plan_clean(repo.root, today=TODAY, list_out=target)
+    return clean.run_clean(
+        repo.root, class_name="run-logs", list_file=target,
+        list_sha256=core.sha256_file(target), today=TODAY,
+    )  # fmt: skip
+
+
+def test_the_real_clean_deletes_an_unnamed_log(sub, tmp_path):
+    sub.write(LOG, "line\n")
+    sub.commit("log")
+    share(sub)
+    result = clean_run(sub, tmp_path)
+    assert [c.path for c in result.deleted] == [LOG], result.left
+    assert result.deleted[0].commit == sub.dev.git("rev-parse", "HEAD").strip()
+    assert ".dev/runs/r1/CLEANUP-SUMMARY.md" in result.changed
+    summary = (sub.root / ".dev/runs/r1/CLEANUP-SUMMARY.md").read_text()
+    assert "git -C .dev show <commit>:<path without .dev/>" in summary
+    # the command as written gives the file back
+    shown = sub.dev.git("show", f"{result.deleted[0].commit}:runs/r1/out.log")
+    assert shown == "line\n"
+
+
+@pytest.mark.parametrize(
+    "where", ["dev-file", "docs-file", "dev-shared-branch", "main-shared-branch"]
+)
+def test_a_log_named_by_a_record_in_either_repository_is_kept(sub, tmp_path, where):
+    sub.write(LOG, "line\n")
+    record = ".dev/notes/n.md" if where.startswith("dev") else "docs/n.md"
+    sub.write(record, f"see {LOG}\n")
+    sub.commit("log and record")
+    share(sub)
+    if where.endswith("shared-branch"):  # the record stays only on the shared branch
+        (sub.root / record).unlink()
+        sub.commit("record gone here")
+    result = clean_run(sub, tmp_path)
+    assert result.deleted == []
+    assert dict(result.left)[LOG].startswith("a record names it")
+
+
+def test_a_run_started_inside_dev_acts_on_the_repository(sub, monkeypatch):
+    sub.item("TASK-X")
+    done = run(sub, monkeypatch, "plan", ".dev/tasks/done", cwd=".dev")
+    assert done.exit_code == 0, done.output
+    assert ".dev/tasks/done/TASK-X" in done.output
+
+
+@pytest.mark.parametrize(
+    "args",
+    [
+        ("plan", ".dev/tasks/done"),
+        ("pack", ".dev/tasks/done", "--write", "--list", "x", "--list-sha256", "0"),
+        ("list", "x.zip"),
+        ("read", "x.zip", "m"),
+        ("search", "x"),
+        ("restore", "x", "--write"),
+        ("clean",),
+    ],
+    ids=lambda a: a[0],
+)
+def test_an_unfetched_dev_refuses_and_writes_nothing(sub, monkeypatch, args):
+    sub.git("submodule", "deinit", "-q", "-f", ".dev")
+    shutil.rmtree(sub.root / ".git/modules", ignore_errors=True)
+    before = sub.tree()
+    done = run(sub, monkeypatch, *args)
+    assert done.exit_code != 0
+    assert "git submodule update --init .dev" in done.output
+    assert sub.tree() == before
