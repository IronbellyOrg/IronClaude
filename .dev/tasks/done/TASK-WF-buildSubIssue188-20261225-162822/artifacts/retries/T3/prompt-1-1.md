11e77e07fd56d9a92001dabe78538cee56352ad2
Review one task for spec compliance.

Task brief: 
## Task 3: Write archive save and restore in `cases.py`

Depends on: Task 1

Add to `.dev/eval-workspaces/exp-subtract-first/cases.py`:

`save(case: dict, private: Path, repo: Path = ROOT) -> dict` writes, for each of the roles `start`, `failed` and `accepted` of one case, the file `<private>/archives/<tree id>.pack`, and returns `{role: {"tree", "sha256", "size"}}` (specification FR-1). The pack holds the tree, every tree and file object below it (the ids come from the tool's recursive tree listing with sub-trees shown; entries of type `commit`, which are submodule links, are not objects of this repository and are skipped) and nothing else. An id that is not a tree in `repo` raises an error that names the case, the role and the id, and nothing is written for that case. A file that already exists for a tree id is checked with the proof below and kept, not rewritten. Each new file is written with `atomic_write` and then proven complete: it is loaded into a new empty repository under a temporary folder, and the whole tree is walked there (finding M1): a recursive listing of the recorded tree in that new repository, with sub-trees shown, then a presence and type check (`git cat-file --batch-check`) of the tree and of every listed object, submodule links skipped. A failed listing, a `missing` answer (even when the command exits 0) or a wrong type fails the proof. The ids come from this new listing, never from the one that built the pack. On failure the file is removed and an error names it.

`export(archive: Path, tree_id: str, dest: Path) -> Path` makes `dest` a new repository that holds exactly one commit of the snapshot, with a fixed author, committer and date, the files checked out, no remote and no link to this repository (specification FR-3). It raises when the archive cannot be loaded or when the tree id of the commit differs from `tree_id`.

Acceptance criteria:
- A test builds a throwaway repository under `tmp_path` with a normal file, an executable file, a file in a sub-folder and a file that its own ignore rules would skip (added by force), plus a symbolic link and a submodule link entry (finding M1), saves it, exports it and finds: the same tree id, the executable bit kept, the ignored file present, exactly one commit, no remote, and no `objects/info/alternates` file in the export.
- A test shows that `save` with an id that does not exist raises an error naming the case, the role and the id, and that no file was written for that case.
- A test damages the bytes of an archive and shows that `export` raises and that `save` refuses to keep it.
- A test puts in the archive folder a pack of that tree that lacks one file object and shows that `save` refuses to keep it; it is seen to fail before the proof is written and passes after (finding M1).
- A test shows that a second `save` of the same case returns the same `sha256` values and does not rewrite the files.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes, and the failing-first run of these tests is saved as `./artifacts/t3-red.log`.
Global constraints: 
- The rules come from `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: sections 5.5 and 5.9, requirements FR-1 to FR-4) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: sections 3 to 5). Read the cited section before building a task.
- New files go only under `.dev/eval-workspaces/exp-subtract-first/`, plus the one listing file of Task 6. No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports from this repository's package.
- No model call anywhere in this plan.
- Reuse, do not rewrite: `seeded`, `sha256_file`, `atomic_write` and `write_json_atomic` from `src/superclaude/cli/review/decide/eval/runner_env.py` (lines 181, 155, 159 and 175), imported as `from superclaude.cli.review.decide.eval.runner_env import ...`.
- Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Each test named in a task is written first and seen to fail before the code that makes it pass.
- Tests never touch this repository's own objects: every test that needs a repository builds a small throwaway one under pytest's `tmp_path` and passes its path in.
- An "archive" in this plan is one pack file (the version-control tool's own object container), named `<40-character tree id>.pack`. Reason, measured in this checkout: every snapshot tree holds one submodule link, which a tar file cannot carry, so a tar could never restore to the recorded tree id; a tar of one snapshot is also about 1.1 GiB against about 240 MiB for a pack.
- A worker session must not run, or hide inside a script, the pack-writing command against this repository: the session guard refused it when typed (specification section 4). The real `save` run on this repository is done by the coordinator (Task 7). Running `prepare` here is allowed: it only reads ledgers and asks for object types.
- Never invent a case or a snapshot: a missing one is named in the output and left out.
- The folder `.dev/eval-workspaces/exp-subtract-first/private/` is ignored by `.gitignore:171` (`private/`); nothing under it is ever staged.
- Keep the code small: the whole experiment folder has a budget of 1,300 lines across all eight parts (specification NFR-1). This part aims at no more than 300 lines of code and 250 lines of tests.
- No value of the two open owner decisions (the pass rule and the model seats) is written anywhere in this part.
Start sha: 11e77e07fd56d9a92001dabe78538cee56352ad2
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-subtract-first/cases.py b/.dev/eval-workspaces/exp-subtract-first/cases.py
index c540975a9..a3370b320 100644
--- a/.dev/eval-workspaces/exp-subtract-first/cases.py
+++ b/.dev/eval-workspaces/exp-subtract-first/cases.py
@@ -2,12 +2,18 @@
 
 from __future__ import annotations
 
+import os
 import re
 import subprocess
+import tempfile
 from collections import Counter
 from pathlib import Path
 
-from superclaude.cli.review.decide.eval.runner_env import seeded
+from superclaude.cli.review.decide.eval.runner_env import (
+    atomic_write,
+    seeded,
+    sha256_file,
+)
 
 ROOT = Path(__file__).resolve().parents[3]
 CODE = (".py", ".sh", ".js", ".ts")
@@ -15,10 +21,14 @@ ROLES = ("start", "failed", "accepted")
 LEDGERS = (".dev/tasks/done/*/progress.md", ".dev/tasks/to-do/*/progress.md",
            ".dev/implement/*/progress.md", ".dev/implement/*/ledger.md")
 ID = r"[0-9A-Za-z.-]+"
+# fixed author, committer and date: the one commit of an export is the same every time
+WHO = {f"GIT_{role}_{key}": value for role in ("AUTHOR", "COMMITTER")
+       for key, value in (("NAME", "exp-subtract-first"), ("EMAIL", "exp@invalid"), ("DATE", "2026-01-01T00:00:00Z"))}
 
 
 def git(repo: Path, *args: str, data: bytes | None = None) -> subprocess.CompletedProcess:
-    return subprocess.run(["git", "-C", str(repo), *args], input=data, capture_output=True, check=False)
+    return subprocess.run(["git", "-C", str(repo), *args], input=data, capture_output=True, check=False,
+                          env={**os.environ, **WHO})
 
 
 def kinds(repo: Path, shas: list[str]) -> dict[str, str]:
@@ -87,3 +97,76 @@ def draw(rows: list[dict], seed: str, cap: int = 2) -> dict:
     if len(order) < 14:
         raise ValueError(f"only {len(order)} cases remain after the cap of {cap} per package; 14 are needed")
     return {"order": order, "scored": order[:12], "pilot": order[12:14], "reserve": order[14:]}
+
+
+def listing(repo: Path, tree_id: str) -> list[tuple[str, str]]:
+    """(type, id) of the tree and of every tree and file object below it. Submodule links are skipped."""
+    done = git(repo, "ls-tree", "-r", "-t", "-z", tree_id)
+    if done.returncode:
+        raise ValueError(f"tree {tree_id} cannot be listed in {repo}: {done.stderr.decode().strip()}")
+    below = [entry.split(b"\t")[0].decode().split()[1:] for entry in done.stdout.split(b"\0") if entry]
+    return [("tree", tree_id), *((kind, sha) for kind, sha in below if kind != "commit")]
+
+
+def load(archive: Path, dest: Path) -> None:
+    """Make `dest` a new repository that holds the objects of `archive` and nothing else."""
+    made = git(Path("."), "init", "-q", str(dest))
+    read = made if made.returncode else git(dest, "index-pack", "--stdin", data=archive.read_bytes())
+    if read.returncode:
+        raise ValueError(f"archive {archive} cannot be loaded: {read.stderr.decode().strip()}")
+
+
+def unproven(archive: Path, tree_id: str) -> str | None:
+    """Why `archive` is not a complete copy of the tree, or None when it is.
+
+    The archive is loaded into a new empty repository and the whole tree is walked there: the ids come
+    from a listing made in that repository, and each must be present with the listed type.
+    """
+    with tempfile.TemporaryDirectory() as tmp:
+        try:
+            load(archive, Path(tmp))
+            want = listing(Path(tmp), tree_id)
+        except ValueError as err:
+            return str(err)
+        have = kinds(Path(tmp), [sha for _, sha in want])
+    bad = [f"{sha} is {have.get(sha, 'missing')}, not {kind}" for kind, sha in want if have.get(sha) != kind]
+    return "; ".join(bad[:5]) or None
+
+
+def save(case: dict, private: Path, repo: Path = ROOT) -> dict:
+    """Write one archive per snapshot of the case; return {role: {"tree", "sha256", "size"}} (FR-1)."""
+    name = f"{case['package']}/T{case['task']}"
+    types = kinds(repo, [case[role] for role in ROLES])
+    for role in ROLES:
+        if types.get(case[role]) != "tree":
+            raise ValueError(f"case {name}: the {role} snapshot {case[role]} is not a tree in {repo} "
+                             f"({types.get(case[role], 'missing')}); nothing written for this case")
+    out = {}
+    for role in ROLES:
+        tree_id = case[role]
+        path = private / "archives" / f"{tree_id}.pack"
+        if not path.exists():
+            wanted = "".join(f"{sha}\n" for _, sha in listing(repo, tree_id)).encode()
+            packed = git(repo, "pack-objects", "--stdout", data=wanted)
+            if packed.returncode:
+                raise ValueError(f"case {name}: tree {tree_id} cannot be packed: {packed.stderr.decode().strip()}")
+            atomic_write(path, packed.stdout)
+        problem = unproven(path, tree_id)
+        if problem:
+            path.unlink()
+            raise ValueError(f"case {name}: archive {path} is not a complete copy of tree {tree_id} and was "
+                             f"removed: {problem}")
+        out[role] = {"tree": tree_id, "sha256": sha256_file(path), "size": path.stat().st_size}
+    return out
+
+
+def export(archive: Path, tree_id: str, dest: Path) -> Path:
+    """Make `dest` a new repository with exactly one commit of the snapshot, checked out (FR-3)."""
+    load(archive, dest)
+    made = git(dest, "commit-tree", tree_id, "-m", f"snapshot {tree_id}")
+    commit = made.stdout.decode().strip()
+    for step in (("update-ref", "HEAD", commit), ("reset", "-q", "--hard")):
+        made = made if made.returncode else git(dest, *step)
+    if made.returncode or git(dest, "rev-parse", "HEAD^{tree}").stdout.decode().strip() != tree_id:
+        raise ValueError(f"archive {archive} does not restore to tree {tree_id}: {made.stderr.decode().strip()}")
+    return dest
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
index 84a95582c..5526e4e55 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
@@ -2,6 +2,7 @@
 
 import hashlib
 import json
+import os
 import subprocess
 
 import cases
@@ -164,3 +165,67 @@ def test_prepare_needs_a_snapshot_list(repo, tmp_path, capsys):
     assert run.prepare(repo, tmp_path / "frozen") != 0
     assert "snapshot list" in capsys.readouterr().err
     assert not (tmp_path / "frozen").exists()
+
+
+def snapshot(repo):
+    """A tree with a normal, an executable, a nested and an ignored file, a symbolic link and a submodule link."""
+    for name, text in ((".gitignore", "ignored.txt\n"), ("a.txt", "a\n"), ("sub/b.txt", "b\n"), ("ignored.txt", "i\n")):
+        write(repo / name, text)
+    write(repo / "run.sh", "#!/bin/sh\n").chmod(0o755)
+    (repo / "link").symlink_to("a.txt")
+    git(repo, "add", "-f", ".")
+    git(repo, "update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},module")
+    return git(repo, "write-tree")
+
+
+def case_of(tree_id, pkg="PKG", task="1"):
+    return {"package": pkg, "task": task, "start": tree_id, "failed": tree_id, "accepted": tree_id}
+
+
+def test_save_and_export_round_trip(repo, tmp_path):
+    tree_id = snapshot(repo)
+    saved = cases.save(case_of(tree_id), tmp_path / "private", repo)
+    pack = tmp_path / "private/archives" / f"{tree_id}.pack"
+    digest = hashlib.sha256(pack.read_bytes()).hexdigest()
+    assert saved == dict.fromkeys(cases.ROLES, {"tree": tree_id, "sha256": digest, "size": pack.stat().st_size})
+    stamp = pack.stat().st_mtime_ns
+    assert cases.save(case_of(tree_id), tmp_path / "private", repo) == saved  # second save: same hashes,
+    assert pack.stat().st_mtime_ns == stamp  # and the file is not rewritten
+    out = cases.export(pack, tree_id, tmp_path / "out")
+    assert git(out, "rev-parse", "HEAD^{tree}") == tree_id
+    assert git(out, "rev-list", "--count", "HEAD") == "1" and git(out, "remote") == ""
+    assert os.access(out / "run.sh", os.X_OK) and (out / "ignored.txt").read_text() == "i\n"
+    assert (out / "link").is_symlink() and not (out / ".git/objects/info/alternates").exists()
+
+
+def test_save_names_a_missing_snapshot(repo, tmp_path):
+    gone = "0" * 39 + "1"
+    with pytest.raises(ValueError, match=f"PKG/T1.*accepted.*{gone}"):
+        cases.save({**case_of(snapshot(repo)), "accepted": gone}, tmp_path / "private", repo)
+    assert not (tmp_path / "private").exists()
+
+
+def test_damaged_archive_is_refused(repo, tmp_path):
+    tree_id = snapshot(repo)
+    cases.save(case_of(tree_id), tmp_path / "private", repo)
+    pack = tmp_path / "private/archives" / f"{tree_id}.pack"
+    good = pack.read_bytes()
+    pack.write_bytes(good[:40] + bytes(8) + good[48:])
+    with pytest.raises(ValueError, match=pack.name):
+        cases.export(pack, tree_id, tmp_path / "out")
+    with pytest.raises(ValueError, match=pack.name):
+        cases.save(case_of(tree_id), tmp_path / "private", repo)
+
+
+def test_archive_lacking_one_file_is_refused(repo, tmp_path):
+    tree_id = snapshot(repo)
+    lacking = git(repo, "rev-parse", f"{tree_id}:sub/b.txt")
+    listed = [x.split()[2] for x in git(repo, "ls-tree", "-r", "-t", tree_id).splitlines() if " commit " not in x]
+    wanted = "".join(f"{i}\n" for i in [tree_id, *listed] if i != lacking).encode()
+    packed = subprocess.run(["git", "-C", str(repo), "pack-objects", "--stdout"], input=wanted,
+                            check=True, capture_output=True).stdout
+    pack = tmp_path / "private/archives" / f"{tree_id}.pack"
+    pack.parent.mkdir(parents=True)
+    pack.write_bytes(packed)
+    with pytest.raises(ValueError, match=lacking):
+        cases.save(case_of(tree_id), tmp_path / "private", repo)
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t3-green.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t3-green.log
new file mode 100644
index 000000000..71c3ea39d
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t3-green.log
@@ -0,0 +1,2 @@
+............                                                             [100%]
+12 passed in 12.87s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t3-red-proof.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t3-red-proof.log
new file mode 100644
index 000000000..bf3c5d8ce
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t3-red-proof.log
@@ -0,0 +1,13 @@
+...........F                                                             [100%]
+=================================== FAILURES ===================================
+___________________ test_archive_lacking_one_file_is_refused ___________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:230: in test_archive_lacking_one_file_is_refused
+    with pytest.raises(ValueError, match=lacking):
+E   Failed: DID NOT RAISE ValueError
+============================= slowest 3 durations ==============================
+0.14s call     .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_save_and_export_round_trip
+0.08s call     .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_damaged_archive_is_refused
+0.05s call     .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_archive_lacking_one_file_is_refused
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_archive_lacking_one_file_is_refused
+1 failed, 11 passed in 53.39s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t3-red.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t3-red.log
new file mode 100644
index 000000000..6d911fe17
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t3-red.log
@@ -0,0 +1,28 @@
+........FFFF                                                             [100%]
+=================================== FAILURES ===================================
+_______________________ test_save_and_export_round_trip ________________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:187: in test_save_and_export_round_trip
+    saved = cases.save(case_of(tree_id), tmp_path / "private", repo)
+            ^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'save'
+______________________ test_save_names_a_missing_snapshot ______________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:204: in test_save_names_a_missing_snapshot
+    cases.save({**case_of(snapshot(repo)), "accepted": gone}, tmp_path / "private", repo)
+    ^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'save'
+_______________________ test_damaged_archive_is_refused ________________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:210: in test_damaged_archive_is_refused
+    cases.save(case_of(tree_id), tmp_path / "private", repo)
+    ^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'save'
+___________________ test_archive_lacking_one_file_is_refused ___________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:231: in test_archive_lacking_one_file_is_refused
+    cases.save(case_of(tree_id), tmp_path / "private", repo)
+    ^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'save'
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_save_and_export_round_trip
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_save_names_a_missing_snapshot
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_damaged_archive_is_refused
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_archive_lacking_one_file_is_refused
+4 failed, 8 passed in 2.19s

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
