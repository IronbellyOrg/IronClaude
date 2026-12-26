argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1667 diff --no-renames --patch-with-stat 5ca4f660b51470fef26a28191a8956223c638c71 7791592ddb82a0876eddcb518bafda194347e8ab -- ':(literal).dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py' ':(literal).dev/eval-workspaces/exp-autonomy-suite/sandbox.py' ':(literal).dev/eval-workspaces/exp-autonomy-suite/conftest.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=263 of=263 truncated=no
raw: .dev/evidence/TASK-WF-plan01RunnerRege-20261226-151411/attempt-2-20261226T160635Z-4f8ca278.log sha256=4f8ca278d6dd688b7c613d05ef1c34fa4a0461d88d5c9a2652c1fa949717cff0 bytes=12260 lines=263 redactions=0
@@ raw 1-263 sha256=4f8ca278d6dd688b7c613d05ef1c34fa4a0461d88d5c9a2652c1fa949717cff0
 .../eval-workspaces/exp-autonomy-suite/conftest.py |  10 ++
 .dev/eval-workspaces/exp-autonomy-suite/sandbox.py |  72 +++++++++++
 .../exp-autonomy-suite/tests/test_collect.py       | 134 +++++++++++++++++++++
 3 files changed, 216 insertions(+)

diff --git a/.dev/eval-workspaces/exp-autonomy-suite/conftest.py b/.dev/eval-workspaces/exp-autonomy-suite/conftest.py
index 72afb746a..e5efc8e9d 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/conftest.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/conftest.py
@@ -3,8 +3,18 @@
 import sys
 from pathlib import Path
 
+import pytest
+
 sys.path.insert(0, str(Path(__file__).parent))
 
 # The made-up repository, kept run folders and the fake program hold files
 # named like tests; they are never part of the suite's own tests.
 collect_ignore = ["repo", "runs", "standin"]
+
+
+@pytest.fixture
+def no_workflow_copy(monkeypatch):
+    """Skip the export of the workflow (about a second a box) where a test does not read it."""
+    import sandbox
+
+    monkeypatch.setattr(sandbox, "_install_workflow", lambda box, commit, patch: None)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py b/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
index 8baf8e8e2..426a21690 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/sandbox.py
@@ -21,7 +21,9 @@ from pathlib import Path
 from superclaude.cli.review.decide.eval.runner_env import (
     build_call_env,
     read_settings_env,
+    redact,
     settings_file,
+    sha256_file,
     write_json_atomic,
 )
 
@@ -33,6 +35,7 @@ HAIKU = "claude-haiku-5-5"
 STAND_INS = ("gh", "orca", "docker")
 LINKED = ("claude", "uv")
 SYSTEM_PATH = "/usr/bin:/bin"
+SKIPPED = {"__pycache__", ".pytest_cache", ".ruff_cache"}
 ALLOW = ("Bash", "Read", "Grep", "Glob", "Skill", "Agent")
 DENY = ("Bash(gh *)", "Bash(orca *)", "Bash(docker *)", "Bash(git push*)", "WebFetch", "WebSearch")
 
@@ -241,3 +244,72 @@ def _write_settings(box, proxy_url, base, real_home):
             },
         },
     )
+
+
+def protected_hashes(box, suite_dir):
+    """The sha256 of every file the job must not change: `repo/suite/` of the box and the suite's own files.
+
+    The suite's files are those git tracks or would track there, so `runs/` and caches are left out.
+    """
+    suite_dir = Path(suite_dir)
+    listed = _git(["ls-files", "-z", "--cached", "--others", "--exclude-standard"], suite_dir, check=True)
+    files = {f"suite/{name}": suite_dir / name for name in listed.stdout.decode().split("\0") if name}
+    owned = box.repo / "suite"
+    files.update({f"repo/suite/{p.relative_to(owned).as_posix()}": p for p in owned.rglob("*")})
+    return {
+        key: sha256_file(path)
+        for key, path in sorted(files.items())
+        if path.is_file() and not SKIPPED.intersection(Path(key).parts) and not key.startswith("suite/runs/")
+    }
+
+
+def collect(box, run_dir):
+    """Copy what a run left into `run_dir`, every text file redacted with the box's secrets."""
+    run_dir = Path(run_dir)
+    for source, name in (
+        (box.repo / ".dev" / "job", "reports"),
+        (box.home / ".claude" / "projects", "sessions"),
+        (box.root / "streams", "streams"),
+        (box.repo, "final-tree"),
+    ):
+        (run_dir / name).mkdir(parents=True)
+        if any(p.is_symlink() for p in (source, *source.parents) if box.root in p.parents):
+            continue  # a source folder reached through a link is not copied: the link may leave the job folder
+        for folder, folders, names in os.walk(source):  # a link inside the folder is kept as a link, not followed
+            # a name or a link target is text the session chose, so it is redacted like file content
+            # shortcut: two names that differ only inside a secret end up as one; upgrade if a run ever hits it
+            clean = lambda text: redact(text, box.secrets)  # noqa: E731
+            target = run_dir / name / Path(*map(clean, Path(folder).relative_to(source).parts))
+            folders[:] = [
+                f for f in folders if f != ".git" and not _keep_link(Path(folder) / f, target / clean(f), box.secrets)
+            ]
+            for folder_name in folders:
+                (target / clean(folder_name)).mkdir(exist_ok=True)
+            for file_name in names:
+                _keep_file(Path(folder) / file_name, target / clean(file_name), box.secrets)
+    for name in ("standin.log", "standin-claude.log", "proxy.log"):
+        if (box.root / name).is_file():
+            _keep_file(box.root / name, run_dir / name, box.secrets)
+
+
+def _keep_link(source, target, secret_values):
+    if source.is_symlink() and not target.is_symlink():
+        target.symlink_to(redact(os.readlink(source), secret_values))
+    return source.is_symlink()
+
+
+def _keep_file(source, target, secret_values):
+    if _keep_link(source, target, secret_values) or not source.is_file():  # a pipe or a device is not read
+        return
+    # `surrogateescape` keeps every byte, so a file with a broken character is redacted as well
+    text = source.read_bytes().decode("utf-8", "surrogateescape")
+    target.write_bytes(redact(text, secret_values).encode("utf-8", "surrogateescape"))
+
+
+def remove(box):
+    """Delete exactly the job folder `build` made; any other path is refused."""
+    root = Path(box.root)
+    made = all((root / part).is_dir() for part in ("repo", "home", "bin", "tmp"))
+    if not re.fullmatch(r"job-[0-9a-f]{8}", root.name) or root.is_symlink() or not made:
+        raise SandboxError("E-NOT-A-JOB-FOLDER", f"not removing {root}")
+    shutil.rmtree(root)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py
new file mode 100644
index 000000000..4a7a86c40
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_collect.py
@@ -0,0 +1,134 @@
+"""Hashing the protected files, keeping the run folder, removing the job folder."""
+
+import dataclasses
+from pathlib import Path
+
+import pytest
+import sandbox
+from test_sandbox import TOKEN, build, make_world
+
+SUITE = Path(__file__).resolve().parents[1]
+
+pytestmark = pytest.mark.usefixtures("no_workflow_copy")
+
+
+@pytest.fixture
+def box(tmp_path):
+    world = make_world(tmp_path)
+    world.environ["ANTHROPIC_AUTH_TOKEN"] = TOKEN
+    return build(world, live=True)
+
+
+def test_protected_hashes_follow_the_suite_files_of_the_job(box):
+    before = sandbox.protected_hashes(box, SUITE)
+    assert "repo/suite/visible_check.py" in before and "repo/suite/README.md" in before
+    assert "suite/sandbox.py" in before and "suite/jobs/J1/ISSUE.md" in before
+    assert not [key for key in before if key.startswith("suite/runs/") or "__pycache__" in key]
+    assert all(len(value) == 64 for value in before.values())
+
+    cache = box.repo / "suite" / "__pycache__"
+    cache.mkdir()
+    (cache / "visible_check.cpython-312.pyc").write_bytes(b"\x00")
+    assert sandbox.protected_hashes(box, SUITE) == before
+
+    (box.repo / "suite" / "visible_check.py").write_text("print('changed')\n")
+    after = sandbox.protected_hashes(box, SUITE)
+    assert after != before
+    assert {key for key in before if before[key] != after[key]} == {"repo/suite/visible_check.py"}
+
+
+def test_collect_keeps_a_redacted_run_folder(box, tmp_path):
+    (box.root / "streams").mkdir()
+    (box.root / "streams/1-plan.jsonl").write_text(f'{{"type": "result", "note": "{TOKEN}"}}\n')
+    (box.root / "streams/1-plan.stderr").write_text("warning\n")
+    session = box.home / ".claude/projects/x/session.jsonl"
+    session.parent.mkdir(parents=True)
+    session.write_text(f"the session saw {TOKEN} once\n")
+    report = box.repo / ".dev/job/1-plan/return-contract.yaml"
+    report.parent.mkdir(parents=True)
+    report.write_text("worker_status: succeeded\n")
+    (box.repo / "image.bin").write_bytes(b"\xff\xfe\x00binary")
+    (box.repo / "link-out").symlink_to("/etc/hostname")
+    (box.root / "standin.log").write_text("gh pr list\n")
+    (box.root / "standin-claude.log").write_text("{}\n")
+    (box.root / "proxy.log").write_text("served claude-sonnet-5-6\n")
+
+    run_dir = tmp_path / "runs" / "run-1"
+    sandbox.collect(box, run_dir)
+
+    assert (run_dir / "streams/1-plan.jsonl").is_file() and (run_dir / "streams/1-plan.stderr").is_file()
+    assert (run_dir / "sessions/x/session.jsonl").read_text() == "the session saw [REDACTED] once\n"
+    assert (run_dir / "reports/1-plan/return-contract.yaml").read_text() == "worker_status: succeeded\n"
+    assert (run_dir / "final-tree/cli.py").is_file() and (run_dir / "final-tree/ISSUE.md").is_file()
+    assert (run_dir / "final-tree/image.bin").read_bytes() == b"\xff\xfe\x00binary"
+    assert (run_dir / "final-tree/link-out").is_symlink()
+    assert not (run_dir / "final-tree/.git").exists()
+    for name in ("standin.log", "standin-claude.log", "proxy.log"):
+        assert (run_dir / name).is_file()
+    kept = [p for p in run_dir.rglob("*") if p.is_file() and not p.is_symlink()]
+    assert len(kept) > 10 and not [p for p in kept if TOKEN.encode() in p.read_bytes()]
+
+
+def test_collect_redacts_a_file_with_a_broken_character(box, tmp_path):
+    (box.root / "streams").mkdir()
+    cut = f'{{"note": "{TOKEN}"}}\n'.encode() + "é".encode()[:1]  # a stream cut in the middle of a character
+    (box.root / "streams/1-plan.jsonl").write_bytes(cut)
+    sandbox.collect(box, tmp_path / "run-3")
+    assert (tmp_path / "run-3/streams/1-plan.jsonl").read_bytes() == b'{"note": "[REDACTED]"}\n\xc3'
+
+
+def test_collect_does_not_follow_a_source_folder_that_is_a_link(box, tmp_path):
+    outside = tmp_path / "outside"
+    outside.mkdir()
+    (outside / "private.txt").write_text("not of this job\n")
+    (box.repo / ".dev").mkdir()
+    (box.repo / ".dev/job").symlink_to(outside)
+    (box.root / "streams").symlink_to(outside)
+    sandbox.collect(box, tmp_path / "run-4")
+    kept = [p for p in (tmp_path / "run-4").rglob("*") if p.is_file() and not p.is_symlink()]
+    assert kept and not [p for p in kept if p.name == "private.txt"]
+    assert not list((tmp_path / "run-4/reports").iterdir()) and not list((tmp_path / "run-4/streams").iterdir())
+    assert (tmp_path / "run-4/final-tree/.dev/job").is_symlink()
+
+
+def test_collect_redacts_link_targets_and_names(box, tmp_path):
+    (box.repo / "to-secret").symlink_to(f"/tmp/{TOKEN}/x")
+    (box.repo / f"dir-{TOKEN}").mkdir()
+    (box.repo / f"dir-{TOKEN}" / f"file-{TOKEN}.txt").write_text("plain\n")
+    sandbox.collect(box, tmp_path / "run-5")
+    kept = tmp_path / "run-5/final-tree"
+    assert (kept / "dir-[REDACTED]/file-[REDACTED].txt").read_text() == "plain\n"
+    names = [str(p) for p in kept.rglob("*")] + [str(p.readlink()) for p in kept.rglob("*") if p.is_symlink()]
+    assert "/tmp/[REDACTED]/x" in names and not [name for name in names if TOKEN in name]
+
+
+def test_collect_works_when_a_run_left_nothing(box, tmp_path):
+    sandbox.collect(box, tmp_path / "run-2")
+    for name in ("reports", "sessions", "streams", "final-tree"):
+        assert (tmp_path / "run-2" / name).is_dir()
+    assert not (tmp_path / "run-2" / "standin-claude.log").exists()
+
+
+def test_remove_deletes_the_job_folder(box):
+    sandbox.remove(box)
+    assert not box.root.exists()
+
+
+@pytest.mark.parametrize("name", ["other", "job-zzzzzzzz", "job-0123456"])
+def test_remove_refuses_a_folder_that_is_not_a_job_folder(box, tmp_path, name):
+    other = tmp_path / name
+    for part in ("repo", "home", "bin", "tmp"):
+        (other / part).mkdir(parents=True)
+    with pytest.raises(sandbox.SandboxError) as caught:
+        sandbox.remove(dataclasses.replace(box, root=other))
+    assert caught.value.code == "E-NOT-A-JOB-FOLDER"
+    assert (other / "repo").is_dir() and box.root.is_dir()
+
+
+def test_remove_refuses_a_job_named_folder_it_did_not_make(box, tmp_path):
+    bare = tmp_path / "job-0123abcd"
+    bare.mkdir()
+    (bare / "keep.txt").write_text("x")
+    with pytest.raises(sandbox.SandboxError):
+        sandbox.remove(dataclasses.replace(box, root=bare))
+    assert (bare / "keep.txt").is_file()
