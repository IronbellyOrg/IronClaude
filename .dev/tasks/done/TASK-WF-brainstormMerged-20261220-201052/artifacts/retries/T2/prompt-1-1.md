880fe1437f169972b646471679fa56cc4a2266d4
Review one task for spec compliance.

Task brief: 
## Task 2: Add `discover.py` with the folder scan, the readiness test and the exclude file

Depends on: Task 1

Create `src/superclaude/cli/engine/discover.py` and `tests/engine/test_discover.py`. The module defines `NoWorkspace` (raised when the workspace path is missing, is a symlink or is not a folder, matching `aidev-startup:109`, which creates a real folder), `ExcludeUnreadable`, `is_ready(path)`, `folder_checkouts(workspace)`, `load_excludes(file)` and `discover(workspace, *, exclude_file=None)` returning a sorted list of resolved paths. The `SOURCES` tuple starts as `(folder_checkouts,)`; Task 3 adds the Orca source.

Rules, from the source section "Discovery rule" and failure mode 2:
- A folder-scan candidate is a direct child of the workspace whose name does not start with `.` and whose `.git` is a real folder by `lstat` (not a symlink). A `.git` file (a linked worktree) is never a candidate; the sweep reaches linked worktrees through the main checkout.
- A candidate of any source is ready only when `.git/HEAD` resolves: it holds a 40-hex sha, or `ref: <name>` with a name under `refs/` that is either a file under `.git/` or a line `<sha> <name>` in `.git/packed-refs`. A half-finished clone (no HEAD, an unborn branch, a ref that does not exist yet) is not ready. Read HEAD with a small size bound.
- The exclude file defaults to `~/.aidev/engine-exclude` (the home folder is taken from `Path.home()` at call time). One absolute path per line, blank and non-absolute lines ignored, matched by resolved path against the merged candidate list. An absent file means no exclusions; any other read error raises `ExcludeUnreadable` so an excluded project is never scanned by accident.
- Duplicates collapse by resolved path, and a path is returned resolved (`~/workspaces/<name>`, the same state key as a manual `--root` run).

Acceptance criteria (ids Ti.ACk in source order):
T2.AC1: `tests/engine/test_discover.py` covers a ready clone with a sha HEAD, a loose-ref HEAD and a packed-refs HEAD; an incomplete clone (missing HEAD, empty HEAD, unborn branch, ref missing from disk and from `packed-refs`); hidden children; a `.git` symlink; a linked worktree with a `.git` file; a plain file child; a symlinked child that resolves to another listed child (returned once); and an unrelated folder without `.git`.
T2.AC2: The exclude cases of the source test A7 pass: with the file naming one ready checkout it is not returned; with the file absent every ready checkout is returned; an unreadable file raises `ExcludeUnreadable`.
T2.AC3: A missing workspace, a symlinked workspace and a file path each raise `NoWorkspace`.
T2.AC4: `discover.py` imports nothing from `superclaude.cli.sweep` or `superclaude.cli.asks`, and `tests/engine/test_import_boundaries.py` passes with the new file.
T2.AC5: The tests create no folder under the engine state folder (discovery writes nothing).
Global constraints: 
## Constraints

- Changes stay in this repository. The Coder startup template (`aidev-startup`, block `aidev02-engine-tick`) is a separate pull request in another repository and is not edited here; its test (A9 of the source) is out of scope, and Task 6 only writes the handoff text for it.
- `--root` keeps its exact behaviour, so the old cron line works on the new build. Project scope in `src/superclaude/cli/sweep/scope.py` is not widened to the workspace, and old `engine-root` state and reports are not deleted.
- New engine files (`discover.py`, `workspace.py`) must not import `superclaude.cli.sweep` or `superclaude.cli.asks`; `tests/engine/test_import_boundaries.py` enforces this for every file in `src/superclaude/cli/engine/`.
- Projects run one after another. Parallel scans are an unresolved decision of the source and are not built.
- Nothing writes `.dev/sweeps/` into a foreign repository's `.git/info/exclude`; the source marks that write as needing the owner's decision, so it is not built and reports in foreign repositories may show as untracked files.
- The per-project cap of the source (`term_after_s` of at most 100 s) also bounds the `asks` and `coord_watch` modules that run after the sweep in the same project tick (their timeouts are 45 s and 60 s). One worker deadline (at most 105 s) covers all three modules, so a project whose sweep always runs to the cap has those two cut every cycle, not only once (M12); stage one runs `--module sweep` only, so none is cut yet. This follows the source formula and is recorded here so a reviewer does not read it as a defect of the tasks.
- The Orca `repo list --json` reply shape (an `ok` envelope holding a `repos` list whose rows carry `kind` and a folder `path`) is taken from the source and was not observed from a live Orca, because a worker cannot call Orca. Task 3 treats any other shape as an Orca failure.
Start sha: 880fe1437f169972b646471679fa56cc4a2266d4
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/engine/discover.py b/src/superclaude/cli/engine/discover.py
new file mode 100644
index 000000000..266350c00
--- /dev/null
+++ b/src/superclaude/cli/engine/discover.py
@@ -0,0 +1,143 @@
+"""Find the projects of a workspace (issue 1561): the ready checkouts directly under it.
+
+``discover(workspace)`` returns the resolved path of every ready checkout, so a tick can scan each one
+with its own state, lock and reports (``worker.run_tick``). It reads the disk and writes nothing: no
+state folder, no lock, no report. Like every engine file it imports nothing from ``superclaude.cli.sweep``
+or ``superclaude.cli.asks`` (``tests/engine/test_import_boundaries.py``).
+
+A candidate is ready when ``.git/HEAD`` resolves, so a clone that is still being written is left for the
+next tick. Roots named in the exclude file (one absolute path per line) are never returned.
+"""
+
+from __future__ import annotations
+
+import os
+import re
+import stat
+from pathlib import Path
+
+HEAD_LIMIT = 4096  # bytes read from ``.git/HEAD``; a real one is a sha or one ref line
+_SHA = re.compile(r"[0-9a-f]{40}")
+
+
+class NoWorkspace(Exception):
+    """The workspace is missing, is a symlink or is not a folder."""
+
+
+class ExcludeUnreadable(Exception):
+    """The exclude file exists but cannot be read: nothing is scanned, so an excluded root never is."""
+
+
+def default_exclude_file() -> Path:
+    return Path.home() / ".aidev" / "engine-exclude"
+
+
+def _real_dir(path: str | os.PathLike) -> bool:
+    """True when ``path`` is a folder itself, not a symlink to one (``lstat``)."""
+    try:
+        return stat.S_ISDIR(os.lstat(path).st_mode)
+    except OSError:
+        return False
+
+
+def _packed(git: Path, name: str) -> bool:
+    """True when ``.git/packed-refs`` has a line ``<sha> <name>``."""
+    try:
+        with open(git / "packed-refs", encoding="utf-8", errors="replace") as handle:
+            for line in handle:
+                sha, _, ref = line.rstrip("\n").partition(" ")
+                if ref == name and _SHA.fullmatch(sha):
+                    return True
+    except OSError:
+        return False
+    return False
+
+
+def is_ready(path: str | os.PathLike) -> bool:
+    """True when ``path/.git`` is a real folder whose ``HEAD`` resolves.
+
+    ``HEAD`` resolves when it holds a 40-hex sha, or ``ref: <name>`` with ``<name>`` under ``refs/``
+    that is a file below ``.git`` or a line of ``.git/packed-refs``. A missing or empty ``HEAD``, an
+    unborn branch and a ref that is not there yet (a clone still receiving objects) are not ready. A
+    ``.git`` that is a file (a linked worktree) or a symlink is never ready.
+    """
+    git = Path(path) / ".git"
+    if not _real_dir(git):
+        return False
+    try:
+        with open(git / "HEAD", "rb") as handle:
+            raw = handle.read(HEAD_LIMIT + 1)
+    except OSError:
+        return False
+    if len(raw) > HEAD_LIMIT:
+        return False
+    text = raw.decode("utf-8", "replace").strip()
+    if _SHA.fullmatch(text):
+        return True
+    if not text.startswith("ref:"):
+        return False
+    name = text[len("ref:") :].strip()
+    parts = name.split("/")
+    if parts[0] != "refs" or len(parts) < 2 or any(p in ("", ".", "..") for p in parts):
+        return False
+    return (git / name).is_file() or _packed(git, name)
+
+
+def folder_checkouts(workspace: str | os.PathLike) -> list[Path]:
+    """The direct children of ``workspace`` that hold a real ``.git`` folder (not yet tested for readiness).
+
+    Names that start with ``.`` are skipped. A child that is a symlink to a folder counts; the caller
+    resolves it. A child with a ``.git`` file (a linked worktree) or no ``.git`` is left out.
+    """
+    found: list[Path] = []
+    with os.scandir(workspace) as entries:
+        for entry in entries:
+            if entry.name.startswith(".") or not entry.is_dir():
+                continue
+            if _real_dir(Path(entry.path) / ".git"):
+                found.append(Path(entry.path))
+    return found
+
+
+# One function per source, in the shape of ``registry.MODULES``: a new source is one more entry.
+SOURCES = (folder_checkouts,)
+
+
+def load_excludes(file: str | os.PathLike | None = None) -> set[Path]:
+    """The resolved roots named in the exclude file: one absolute path per line.
+
+    Blank lines and lines that are not absolute are ignored. An absent file means no exclusions; any
+    other read error raises ``ExcludeUnreadable``.
+    """
+    path = Path(file) if file is not None else default_exclude_file()
+    try:
+        text = path.read_text(encoding="utf-8")
+    except FileNotFoundError:
+        return set()
+    except (OSError, ValueError) as exc:
+        raise ExcludeUnreadable(type(exc).__name__) from None
+    roots: set[Path] = set()
+    for line in text.splitlines():
+        line = line.strip()
+        if line and os.path.isabs(line):
+            roots.add(Path(line).resolve())
+    return roots
+
+
+def discover(
+    workspace: str | os.PathLike, *, exclude_file: str | os.PathLike | None = None
+) -> list[Path]:
+    """The resolved, sorted roots of the ready checkouts of ``workspace`` that are not excluded.
+
+    Raises ``NoWorkspace`` when ``workspace`` is missing, a symlink or not a folder, and
+    ``ExcludeUnreadable`` when the exclude file cannot be read. Duplicates (two names for one folder)
+    collapse by resolved path.
+    """
+    root = Path(workspace)
+    if os.path.islink(root) or not root.is_dir():
+        raise NoWorkspace(str(root))
+    excluded = load_excludes(exclude_file)
+    candidates: set[Path] = set()
+    for source in SOURCES:
+        candidates.update(Path(p).resolve() for p in source(root))
+    return sorted(p for p in candidates if p not in excluded and is_ready(p))
diff --git a/tests/engine/test_discover.py b/tests/engine/test_discover.py
new file mode 100644
index 000000000..8525c3fb0
--- /dev/null
+++ b/tests/engine/test_discover.py
@@ -0,0 +1,216 @@
+"""``discover``: the ready checkouts of a workspace (issue 1561, tasks 2 and 3).
+
+Everything runs on temporary folders. Discovery writes nothing, so the engine state folder stays empty.
+"""
+
+from __future__ import annotations
+
+import os
+
+import pytest
+
+from superclaude.cli.engine import discover as disc
+from superclaude.cli.engine.discover import (
+    ExcludeUnreadable,
+    NoWorkspace,
+    discover,
+    is_ready,
+    load_excludes,
+)
+
+SHA = "0123456789abcdef0123456789abcdef01234567"
+
+
+@pytest.fixture
+def ws(tmp_path, monkeypatch):
+    """A workspace folder, an empty state home and a home with no exclude file."""
+    xdg = tmp_path / "xdg"
+    xdg.mkdir()
+    monkeypatch.setenv("XDG_STATE_HOME", str(xdg))
+    monkeypatch.setenv("HOME", str(tmp_path / "home"))
+    root = tmp_path / "workspaces"
+    root.mkdir()
+    return root
+
+
+def make_checkout(parent, name, head=f"{SHA}\n", loose=None, packed=None):
+    """A folder with a real ``.git`` whose HEAD is ``head``; ``loose`` is a ref file, ``packed`` a line."""
+    folder = parent / name
+    git = folder / ".git"
+    git.mkdir(parents=True)
+    if head is not None:
+        (git / "HEAD").write_text(head, encoding="utf-8")
+    if loose is not None:
+        ref = git / loose
+        ref.parent.mkdir(parents=True, exist_ok=True)
+        ref.write_text(SHA + "\n", encoding="utf-8")
+    if packed is not None:
+        (git / "packed-refs").write_text(
+            f"# pack-refs with: peeled\n{SHA} {packed}\n", encoding="utf-8"
+        )
+    return folder
+
+
+def state_tree(tmp_path):
+    return sorted(p.name for p in (tmp_path / "xdg").rglob("*"))
+
+
+# --- readiness -------------------------------------------------------------------------------
+
+
+def test_a_sha_head_is_ready(ws):
+    folder = make_checkout(ws, "alpha")
+    assert discover(ws) == [folder.resolve()]
+
+
+def test_a_loose_ref_head_is_ready(ws):
+    make_checkout(
+        ws, "alpha", head="ref: refs/heads/main\n", loose="refs/heads/main"
+    )
+    assert [p.name for p in discover(ws)] == ["alpha"]
+
+
+def test_a_packed_ref_head_is_ready(ws):
+    make_checkout(ws, "alpha", head="ref: refs/heads/main\n", packed="refs/heads/main")
+    assert [p.name for p in discover(ws)] == ["alpha"]
+
+
+@pytest.mark.parametrize(
+    "kwargs",
+    [
+        {"head": None},  # a clone that has not written HEAD yet
+        {"head": ""},
+        {"head": "ref: refs/heads/main\n"},  # unborn branch: no loose ref, no packed-refs
+        {"head": "ref: refs/heads/main\n", "packed": "refs/heads/other"},
+        {"head": "ref: heads/main\n", "loose": "heads/main"},  # not under refs/
+        {"head": "ref: refs/../HEAD\n"},
+        {"head": "not a head\n"},
+        {"head": SHA[:-1] + "\n"},  # 39 hex digits
+        {"head": SHA.upper() + "\n"},  # git writes lower case
+    ],
+)
+def test_an_incomplete_clone_is_not_ready(ws, kwargs):
+    folder = make_checkout(ws, "alpha", **kwargs)
+    assert not is_ready(folder)
+    assert discover(ws) == []
+
+
+def test_a_huge_head_is_not_ready(ws):
+    folder = make_checkout(ws, "alpha", head="x" * (disc.HEAD_LIMIT + 10))
+    assert not is_ready(folder)
+
+
+def test_hidden_children_are_skipped(ws):
+    make_checkout(ws, ".hidden")
+    assert discover(ws) == []
+
+
+def test_a_git_symlink_is_not_a_checkout(ws, tmp_path):
+    real = make_checkout(tmp_path, "elsewhere")
+    folder = ws / "alpha"
+    folder.mkdir()
+    (folder / ".git").symlink_to(real / ".git", target_is_directory=True)
+    assert discover(ws) == []
+
+
+def test_a_linked_worktree_with_a_git_file_is_left_out(ws):
+    folder = ws / "alpha"
+    folder.mkdir()
+    (folder / ".git").write_text("gitdir: /nowhere\n", encoding="utf-8")
+    assert discover(ws) == []
+
+
+def test_a_plain_file_and_a_folder_without_git_are_left_out(ws):
+    (ws / "notes.txt").write_text("x", encoding="utf-8")
+    (ws / "plain").mkdir()
+    assert discover(ws) == []
+
+
+def test_a_symlinked_child_resolving_to_a_listed_child_is_returned_once(ws):
+    real = make_checkout(ws, "alpha")
+    (ws / "beta").symlink_to(real, target_is_directory=True)
+    assert discover(ws) == [real.resolve()]
+
+
+def test_the_result_is_sorted_and_resolved(ws):
+    make_checkout(ws, "b")
+    make_checkout(ws, "a")
+    assert discover(ws) == [(ws / "a").resolve(), (ws / "b").resolve()]
+
+
+# --- the exclude file (source test A7) -------------------------------------------------------
+
+
+def test_an_excluded_checkout_is_not_returned(ws, tmp_path):
+    make_checkout(ws, "alpha")
+    beta = make_checkout(ws, "beta")
+    listing = tmp_path / "exclude"
+    listing.write_text(f"\nrelative/path\n{beta}\n", encoding="utf-8")
+
+    assert [p.name for p in discover(ws, exclude_file=listing)] == ["alpha"]
+
+
+def test_an_absent_exclude_file_excludes_nothing(ws, tmp_path):
+    make_checkout(ws, "alpha")
+    make_checkout(ws, "beta")
+    assert len(discover(ws, exclude_file=tmp_path / "missing")) == 2
+    assert len(discover(ws)) == 2  # the default file is under the temporary HOME
+
+
+def test_the_exclude_file_matches_by_resolved_path(ws, tmp_path):
+    real = make_checkout(ws, "alpha")
+    (ws / "beta").symlink_to(real, target_is_directory=True)
+    link = tmp_path / "exclude"
+    link.write_text(str(ws / "beta") + "\n", encoding="utf-8")
+    assert discover(ws, exclude_file=link) == []
+
+
+def test_an_unreadable_exclude_file_raises(ws, tmp_path):
+    make_checkout(ws, "alpha")
+    folder_as_file = tmp_path / "exclude"
+    folder_as_file.mkdir()
+    with pytest.raises(ExcludeUnreadable):
+        discover(ws, exclude_file=folder_as_file)
+    bad = tmp_path / "bytes"
+    bad.write_bytes(b"\xff\xfe\x00")
+    with pytest.raises(ExcludeUnreadable):
+        load_excludes(bad)
+
+
+def test_the_default_exclude_file_is_read_from_the_home_folder(ws, tmp_path):
+    alpha = make_checkout(ws, "alpha")
+    listing = tmp_path / "home" / ".aidev" / "engine-exclude"
+    listing.parent.mkdir(parents=True)
+    listing.write_text(str(alpha) + "\n", encoding="utf-8")
+    assert discover(ws) == []
+
+
+# --- the workspace itself --------------------------------------------------------------------
+
+
+def test_a_missing_workspace_raises(tmp_path):
+    with pytest.raises(NoWorkspace):
+        discover(tmp_path / "nowhere")
+
+
+def test_a_symlinked_workspace_raises(ws, tmp_path):
+    make_checkout(ws, "alpha")
+    link = tmp_path / "link"
+    link.symlink_to(ws, target_is_directory=True)
+    with pytest.raises(NoWorkspace):
+        discover(link)
+
+
+def test_a_file_as_workspace_raises(tmp_path):
+    path = tmp_path / "file"
+    path.write_text("x", encoding="utf-8")
+    with pytest.raises(NoWorkspace):
+        discover(path)
+
+
+def test_discovery_writes_nothing(ws, tmp_path):
+    make_checkout(ws, "alpha")
+    before = sorted(os.listdir(ws))
+    discover(ws)
+    assert state_tree(tmp_path) == []
+    assert sorted(os.listdir(ws)) == before

Codegraph context
index_state: fresh
checked_at: 2026-12-20T20:21:04Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1561
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1561
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed behaviour not in the diff (Grep floor): the diff adds two new files and changes no existing symbol. tests/engine/test_import_boundaries.py globs src/superclaude/cli/engine/*.py and applies to the new file (it passes); Task 3 later extends SOURCES in the same file.

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
