diff --git a/src/superclaude/cli/issue_watch/generate.py b/src/superclaude/cli/issue_watch/generate.py
index 5563292e7..e978b4e74 100644
--- a/src/superclaude/cli/issue_watch/generate.py
+++ b/src/superclaude/cli/issue_watch/generate.py
@@ -1,20 +1,22 @@
 """Generate one repository's watcher configuration (plan Task 19, requirements R2 to R4, R12).
 
-For a repository with no ``<config dir>/issue-watch.d/<name>.json`` this module reads four things
-from GitHub (every call is a read), then writes the approvers file and the config, both mode 600:
+For a repository with no ``<config dir>/issue-watch.d/<name>.json`` this module reads three things
+from GitHub (every call is a read), then writes the config, mode 600:
 
 1. the launch account: ``gh api user`` (R2);
 2. the repository's Project: a GraphQL read of ``projectsV2`` (R3). None gives the skip reason
    ``no_project``; several use the id of the defaults map when it names one of them, else give
    ``project_ambiguous``;
-3. the approvers (R4): the fixed logins of the defaults, turned into account ids with
-   ``gh api users/<login>``. Repository roles are read by the loop itself (``approver_roles``
-   is written as ``"on"``), so no collaborators call is made here. The launch account's own
-   id is never written to a generated approvers file (the warn-only exclusion of Task 9 stays the
-   owner's choice for a hand-written one); with no id left the file holds one comment line.
-
-The result is checked with ``cycle.load_config`` and ``cycle.validate_approvers`` before it is
-kept. A file that exists is never overwritten, and a generated config starts ``enabled: false``.
+3. the approvers list (R4, issue 900): the file ``.github/issue-watch-approvers/<name>.txt`` on
+   the trusted branch of the IronClaude repo, read once and only checked here. No approvers file
+   is written: the config names the list with ``approvers_source`` and the watcher reads it each
+   cycle. A missing file gives the skip reason ``no_approvers_in_repo``; any other failed read
+   or a list that ``cycle.parse_approvers`` refuses gives ``approvers_read_failed``. Repository
+   roles are read by the loop itself (``approver_roles`` is written as ``"on"``), so no
+   collaborators call is made here.
+
+The result is checked with ``cycle.load_config`` before it is kept. A config that exists is
+never overwritten, and a generated config starts ``enabled: false``.
 The ``state_dir`` is an explicit absolute path per repository (R12), so two repositories never
 share state; this module does not create it (the first run does).
 
@@ -30,8 +32,8 @@ import re
 from dataclasses import dataclass
 from pathlib import Path
 
-from . import cycle
-from .defaults import Defaults
+from . import cycle, github
+from .defaults import APPROVERS_BRANCH, APPROVERS_DIR, Defaults
 from .github import _repo_arg
 from .repos import OrcaRepo
 from .runner import CommandResult, Runner
@@ -82,7 +84,6 @@ class Outcome:
     name: str
     reason: str | None = None
     config_path: Path | None = None
-    approvers_path: Path | None = None
     state_dir: Path | None = None
 
 
@@ -185,11 +186,8 @@ def ensure_config(
         return _skip(name, "bad_repo")
     directory = base.config_dir.expanduser() / SUBDIR
     config_path = directory / f"{name}.json"
-    approvers_path = directory / f"{name}-approvers.txt"
     if config_path.exists() or config_path.is_symlink():
         return Outcome("exists", name, config_path=config_path)
-    if approvers_path.exists() or approvers_path.is_symlink():
-        return _skip(name, "approvers_file_exists")
 
     account = _read_id(runner, argv_account())
     if account is None:
@@ -208,15 +206,28 @@ def ensure_config(
             return _skip(name, "project_ambiguous")
         project_id = mapped
 
-    approvers: set[int] = set()
-    for login in defaults.approver_logins:
-        found = _read_id(runner, argv_user_id(login))
-        if found is None:
-            return _skip(name, "approver_read_failed")
-        approvers.add(found)
-    approvers.discard(
-        account
-    )  # the launch account never approves from a generated file
+    source = {
+        "repo": github.REPO,
+        "branch": APPROVERS_BRANCH,
+        "path": f"{APPROVERS_DIR}/{name}.txt",
+    }
+    listed = github.read_approvers_source(
+        runner,
+        lambda: TIMEOUT_S,
+        repo=source["repo"],
+        branch=source["branch"],
+        path=source["path"],
+    )
+    blob = listed.value
+    if not isinstance(blob, github.ApproversBlob):
+        missing = listed.kind == "not_found"
+        return _skip(
+            name, "no_approvers_in_repo" if missing else "approvers_read_failed"
+        )
+    try:
+        cycle.parse_approvers(blob.data, allow_empty=True)
+    except cycle.ConfigError:
+        return _skip(name, "approvers_read_failed")
 
     state_dir = base.state_dir.expanduser() / "issue-watch" / name
     raw = {
@@ -227,7 +238,7 @@ def ensure_config(
         "project_id": project_id,
         "owner_account_id": account,
         "worktree": str(base.worktrees_dir / name / "Coordinator"),
-        "approvers_file": str(approvers_path),
+        "approvers_source": source,
         "state_dir": str(state_dir),
     }
     if defaults.trigger_label != cycle.DEFAULT_TRIGGER_LABEL:
@@ -236,31 +247,15 @@ def ensure_config(
     directory.mkdir(parents=True, exist_ok=True)
     directory.chmod(0o700)
     staged = directory / f".{name}.json.new"
-    wrote_approvers = False
     try:
-        _write_new(
-            approvers_path,
-            "".join(f"{i}\n" for i in sorted(approvers))
-            or "# approvers for the issue watcher\n",
-        )
-        wrote_approvers = True
         staged.unlink(missing_ok=True)
         _write_new(staged, json.dumps(raw, indent=2, sort_keys=True) + "\n")
         cycle.load_config(staged)
-        cycle.validate_approvers(approvers_path, allow_empty=True)
         os.link(
             staged, config_path
         )  # fails if the config appeared meanwhile: no overwrite
     except (cycle.ConfigError, OSError):
-        if wrote_approvers:  # only a file this call created
-            approvers_path.unlink(missing_ok=True)
         return _skip(name, "generated_invalid")
     finally:
         staged.unlink(missing_ok=True)
-    return Outcome(
-        "generated",
-        name,
-        config_path=config_path,
-        approvers_path=approvers_path,
-        state_dir=state_dir,
-    )
+    return Outcome("generated", name, config_path=config_path, state_dir=state_dir)

diff --git a/src/superclaude/cli/issue_watch/defaults.py b/src/superclaude/cli/issue_watch/defaults.py
index 098fbd927..a61c0f1cf 100644
--- a/src/superclaude/cli/issue_watch/defaults.py
+++ b/src/superclaude/cli/issue_watch/defaults.py
@@ -25,6 +25,12 @@ from .predicates import APPROVAL_FIELD_NAME, APPROVAL_FIELD_VALUE
 DEFAULTS_FILE = "issue-watch-defaults.json"
 DEFAULT_CONFIG_DIR = "~/.config/superclaude"
 
+APPROVERS_BRANCH = "integration"
+"""The trusted branch of the IronClaude repo that the approvers lists are read from (issue 900)."""
+APPROVERS_DIR = ".github/issue-watch-approvers"
+"""The folder of that branch holding one ``<name>.txt`` list per project."""
+
+# Accepted for old defaults files; generation no longer uses it (the lists live in the repo).
 BUILTIN_APPROVER_LOGINS = ("ironbelly", "clayphi")
 BUILTIN_TRIGGER_LABEL = "issue-watch:trigger"
 BUILTIN_ALLOWED_OWNERS = ("IronbellyOrg",)

diff --git a/src/superclaude/cli/issue_watch/dispatch.py b/src/superclaude/cli/issue_watch/dispatch.py
index 704ddbf6a..1470a813d 100644
--- a/src/superclaude/cli/issue_watch/dispatch.py
+++ b/src/superclaude/cli/issue_watch/dispatch.py
@@ -85,9 +85,9 @@ SKIP_REASONS: dict[str, str] = {
     "project_read_failed": "the repo's Projects could not be read (config generation)",
     "bad_name": "the Orca repo name is not a safe file name (config generation)",
     "bad_repo": "the origin owner/name is not a strict owner/name (config generation)",
-    "approvers_file_exists": "an approvers file is there without a config; never overwritten (generation)",
+    "no_approvers_in_repo": "the project has no approvers list file on the trusted branch of the IronClaude repo (config generation)",
+    "approvers_read_failed": "the project's approvers list could not be read or is not a valid list (config generation)",
     "account_read_failed": "gh api user could not be read (config generation)",
-    "approver_read_failed": "a fixed approver login could not be turned into an id (generation)",
     "generated_invalid": "the generated config failed its own validation and was removed (generation)",
     "path_in_tmp": "the Orca repo path is under /tmp (from the repo list)",
     "origin_unreadable": "git could not read the repo's origin (from the repo list)",

diff --git a/tests/issue_watch/test_generate.py b/tests/issue_watch/test_generate.py
index ab37e6f36..03f6d690a 100644
--- a/tests/issue_watch/test_generate.py
+++ b/tests/issue_watch/test_generate.py
@@ -13,12 +13,22 @@ from pathlib import Path
 
 import pytest
 
-from superclaude.cli.issue_watch import cycle, defaults, generate, repos
+from superclaude.cli.issue_watch import cycle, defaults, generate, github, repos
 
-from .conftest import result
+from .conftest import approvers_reply, result
 
 LAUNCH_ID = 1001
-FIXED = {"ironbelly": 11, "clayphi": 22}
+LIST_TEXT = "# approvers\n11\n22\n"
+NOT_FOUND = result(
+    stdout=json.dumps({"data": {"repository": {"object": None, "ref": None}}})
+)
+
+
+def _list_argv(name: str = "IronClaude") -> tuple[str, ...]:
+    path = f"{defaults.APPROVERS_DIR}/{name}.txt"
+    return tuple(
+        github.argv_approvers_source(github.REPO, defaults.APPROVERS_BRANCH, path)
+    )
 
 
 def _record(name: str = "IronClaude", slug: str = "IronbellyOrg/IronClaude"):
@@ -36,19 +46,23 @@ def _world(
     *,
     account=LAUNCH_ID,
     projects=("PVT_one",),
-    fixed=None,
+    approvers=LIST_TEXT,
+    name: str | None = None,
 ):
-    """A scripted gh for one repo, keyed by the exact argv the module builds."""
-    fixed = FIXED if fixed is None else fixed
+    """A scripted gh for one repo, keyed by the exact argv the module builds.
+
+    ``approvers`` is the text of the list file in the IronClaude repo, a ready
+    ``CommandResult`` (a failed or not-found read) or None for no scripted read.
+    """
     script = {
         tuple(generate.argv_account()): result(stdout=json.dumps({"id": account}))
         if account is not None
         else result(stderr="HTTP 401", returncode=1),
         tuple(generate.argv_projects(slug)): result(stdout=_projects_reply(*projects)),
     }
-    for login, ident in fixed.items():
-        script[tuple(generate.argv_user_id(login))] = result(
-            stdout=json.dumps({"id": ident})
+    if approvers is not None:
+        script[_list_argv(name or slug.split("/")[1])] = (
+            approvers if not isinstance(approvers, str) else approvers_reply(approvers)
         )
     return script
 
@@ -95,20 +109,37 @@ def test_a_repo_with_one_project_gets_a_valid_disabled_config(tmp_path, base) ->
     assert raw["owner_account_id"] == LAUNCH_ID
     assert raw["worktree"] == str(base.worktrees_dir / "IronClaude" / "Coordinator")
     assert raw["state_dir"] == str(base.state_dir / "issue-watch" / "IronClaude")
-    assert raw["approvers_file"] == str(
-        base.config_dir / "issue-watch.d" / "IronClaude-approvers.txt"
-    )
+    assert "approvers_file" not in raw  # no local approvers file any more (issue 900)
+    assert raw["approvers_source"] == {
+        "repo": github.REPO,
+        "branch": "integration",
+        "path": ".github/issue-watch-approvers/IronClaude.txt",
+    }
     loaded = cycle.load_config(config)  # the generated config passes the real loader
     assert loaded.enabled is False and loaded.repo == "IronbellyOrg/IronClaude"
     assert raw["approver_roles"] == "on"
-    assert cycle.validate_approvers(loaded.approvers_file) == {11, 22}
+    assert loaded.approvers_file is None
+    assert loaded.approvers_source == cycle.ApproversSource(**raw["approvers_source"])
+    assert [p.name for p in config.parent.iterdir()] == ["IronClaude.json"]
     _no_write_under_home(tmp_path)
 
 
+def test_the_generated_config_names_the_list_of_its_own_project(tmp_path, base) -> None:
+    slug = "IronbellyOrg/Coder"
+    runner = Runner(_world(slug))
+    out = generate.ensure_config(
+        _record("Coder", slug), defaults.Defaults(), runner, base
+    )
+    raw = json.loads(out.config_path.read_text())
+    assert raw["repo"] == slug  # the project's repo ...
+    assert raw["approvers_source"]["repo"] == github.REPO  # ... the list's repo
+    assert raw["approvers_source"]["path"].endswith("/Coder.txt")
+    assert _list_argv("Coder") in runner.calls
+
+
 def test_file_modes_are_600_and_the_directory_is_700(tmp_path, base) -> None:
     out = generate.ensure_config(_record(), defaults.Defaults(), Runner(_world()), base)
     assert _mode(out.config_path) == 0o600
-    assert _mode(out.approvers_path) == 0o600
     assert _mode(out.config_path.parent) == 0o700
     assert list(out.config_path.parent.glob(".*")) == []  # no staged file is left
 
@@ -171,52 +202,80 @@ def test_generation_makes_no_collaborators_call_and_turns_roles_on(
     raw = json.loads(out.config_path.read_text())
     assert raw["approver_roles"] == "on" and raw["enabled"] is False
     assert cycle.load_config(out.config_path).enabled is False
-    assert out.approvers_path.read_text() == "11\n22\n"
+    assert not hasattr(out, "approvers_path")  # the generator writes no list file
 
 
-def test_the_launch_account_id_is_never_written_to_the_approvers_file(
-    tmp_path, base
-) -> None:
-    runner = Runner(_world(fixed={"ironbelly": LAUNCH_ID, "clayphi": 22}))
+def test_a_list_with_no_id_is_valid_because_roles_are_on(tmp_path, base) -> None:
+    runner = Runner(_world(approvers="# nobody listed yet\n"))
     out = generate.ensure_config(_record(), defaults.Defaults(), runner, base)
+    assert out.status == "generated" and out.reason is None
+    config = cycle.load_config(out.config_path)
+    config.worktree.mkdir(parents=True)  # validate_setup wants the worktree to exist
+    assert cycle.validate_setup(config) == frozenset()
+
+
+def test_the_fixed_logins_of_the_defaults_are_no_longer_read(tmp_path, base) -> None:
+    custom = defaults.Defaults(approver_logins=("somebody",))
+    runner = Runner(_world())  # an unscripted users/<login> call would fail the Runner
+    out = generate.ensure_config(_record(), custom, runner, base)
     assert out.status == "generated"
-    ids = cycle.validate_approvers(out.approvers_path)
-    assert LAUNCH_ID not in ids and ids == {22}
+    assert not any(
+        c[:4] == ("gh", "api", "--method", "GET") and "users/" in c[4]
+        for c in runner.calls
+    )
+
+
+def test_a_failed_project_read_is_a_skip_and_writes_nothing(tmp_path, base) -> None:
+    script = _world()
+    script[tuple(generate.argv_projects("IronbellyOrg/IronClaude"))] = result(
+        stderr="HTTP 502", returncode=1
+    )
+    out = generate.ensure_config(_record(), defaults.Defaults(), Runner(script), base)
+    assert (out.status, out.reason) == ("skipped", "project_read_failed")
+    assert not base.config_dir.exists()
 
 
-def test_a_launch_account_that_is_the_only_approver_leaves_a_comment_only_file(
+def test_a_list_that_is_absent_on_the_trusted_branch_is_a_skip__issue900(
     tmp_path, base
 ) -> None:
-    runner = Runner(_world(fixed={"ironbelly": LAUNCH_ID}))
+    runner = Runner(_world(approvers=NOT_FOUND))
+    out = generate.ensure_config(_record(), defaults.Defaults(), runner, base)
+    assert (out.status, out.reason) == ("skipped", "no_approvers_in_repo")
+    assert not base.config_dir.exists()
+
+
+@pytest.mark.parametrize(
+    "approvers",
+    [
+        result(stderr="HTTP 502", returncode=1),
+        result(timed_out=True),
+        result(stdout="not json"),
+        "octocat\n",
+        "11\nnot an id\n",
+    ],
+)
+def test_a_failed_read_or_an_invalid_list_is_a_skip__issue900(
+    tmp_path, base, approvers
+) -> None:
     out = generate.ensure_config(
-        _record(), defaults.Defaults(approver_logins=("ironbelly",)), runner, base
+        _record(), defaults.Defaults(), Runner(_world(approvers=approvers)), base
     )
-    assert out.status == "generated" and out.reason is None
-    assert out.approvers_path.read_text() == "# approvers for the issue watcher\n"
-    assert cycle.validate_approvers(out.approvers_path, allow_empty=True) == set()
-    config = cycle.load_config(out.config_path)
-    config.worktree.mkdir(parents=True)  # validate_setup wants the worktree to exist
-    cycle.validate_setup(config)
+    assert (out.status, out.reason) == ("skipped", "approvers_read_failed")
+    assert not base.config_dir.exists()
 
 
-@pytest.mark.parametrize("failing", ["approver", "projects"])
-def test_a_failed_read_is_a_skip_and_writes_nothing(tmp_path, base, failing) -> None:
-    script = _world()
-    key = {
-        "approver": tuple(generate.argv_user_id("clayphi")),
-        "projects": tuple(generate.argv_projects("IronbellyOrg/IronClaude")),
-    }[failing]
-    script[key] = result(stderr="HTTP 502", returncode=1)
-    out = generate.ensure_config(_record(), defaults.Defaults(), Runner(script), base)
-    assert out.status == "skipped"
-    assert (
-        out.reason
-        == {
-            "approver": "approver_read_failed",
-            "projects": "project_read_failed",
-        }[failing]
+def test_the_config_loader_and_the_defaults_agree_on_the_list_folder() -> None:
+    assert cycle._SOURCE_DIR == defaults.APPROVERS_DIR + "/"
+    assert defaults.APPROVERS_BRANCH == "integration"
+
+
+def test_the_list_is_read_once_and_after_the_project(tmp_path, base) -> None:
+    runner = Runner(_world())
+    generate.ensure_config(_record(), defaults.Defaults(), runner, base)
+    assert runner.calls.count(_list_argv()) == 1
+    assert runner.calls.index(_list_argv()) > runner.calls.index(
+        tuple(generate.argv_projects("IronbellyOrg/IronClaude"))
     )
-    assert not base.config_dir.exists()
 
 
 def test_an_existing_config_is_left_untouched_and_no_call_is_made(
@@ -240,7 +299,9 @@ def test_a_second_call_after_generation_changes_nothing(tmp_path, base) -> None:
     assert again.status == "exists" and out.config_path.read_bytes() == before
 
 
-def test_a_leftover_approvers_file_is_never_overwritten(tmp_path, base) -> None:
+def test_a_leftover_local_approvers_file_no_longer_blocks_generation__issue900(
+    tmp_path, base
+) -> None:
     directory = base.config_dir / "issue-watch.d"
     directory.mkdir(parents=True)
     approvers = directory / "IronClaude-approvers.txt"
@@ -249,11 +310,11 @@ def test_a_leftover_approvers_file_is_never_overwritten(tmp_path, base) -> None:
     os.utime(approvers, (1_000_000_000, 1_000_000_000))
     before = approvers.stat()
     out = generate.ensure_config(_record(), defaults.Defaults(), Runner(_world()), base)
-    assert (out.status, out.reason) == ("skipped", "approvers_file_exists")
+    assert (out.status, out.reason) == ("generated", None)
     after = approvers.stat()
-    assert approvers.read_bytes() == b"999\n"
+    assert approvers.read_bytes() == b"999\n"  # left alone, never read or deleted
     assert (after.st_mode, after.st_mtime_ns) == (before.st_mode, before.st_mtime_ns)
-    assert not (directory / "IronClaude.json").exists()
+    assert "approvers_file" not in json.loads(out.config_path.read_text())
 
 
 def test_two_repos_get_two_different_state_dirs(tmp_path, base) -> None:
@@ -268,7 +329,7 @@ def test_two_repos_get_two_different_state_dirs(tmp_path, base) -> None:
     assert b.state_dir == base.state_dir / "issue-watch" / "Coder"
     cfg_a, cfg_b = (cycle.load_config(o.config_path) for o in (a, b))
     assert cfg_a.state_dir != cfg_b.state_dir
-    assert cfg_a.approvers_file != cfg_b.approvers_file
+    assert cfg_a.approvers_source.path != cfg_b.approvers_source.path
     assert cfg_b.repo == slug
 
 
@@ -298,8 +359,8 @@ def test_every_call_is_a_read_and_each_rest_call_carries_method_get(
 ) -> None:
     runner = Runner(_world())
     generate.ensure_config(_record(), defaults.Defaults(), runner, base)
-    # the account, the Projects and the two fixed logins
-    assert len(runner.calls) == 4
+    # the account, the Projects and the one approvers list file
+    assert len(runner.calls) == 3
     for argv in runner.calls:
         text = " ".join(argv)
         assert argv[:2] == ("gh", "api")


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
Dependents of the changed code that are not in this task's touched source files (the full tests/issue_watch and tests/issue_pipeline run is in ./artifacts/t9-checks.log):
- generate.ensure_config is called by dispatch.py (the run-all sweep); it reads only Outcome.status, .reason and .config_path, so removing Outcome.approvers_path (grep finds no other user in src or tests) breaks nothing. The new skip reasons no_approvers_in_repo and approvers_read_failed are rows of dispatch.SKIP_REASONS (changed here); the removed rows approvers_file_exists and approver_read_failed had no other producer.
- generate.argv_user_id stays (tests/issue_watch/test_security_invariants.py pins it); only ensure_config stops calling it.
- defaults.py: the approver_logins key and Defaults.approver_logins stay accepted (tests/issue_watch/test_defaults.py pins them); the new constants APPROVERS_BRANCH and APPROVERS_DIR have no other user than generate. cycle._SOURCE_DIR (Task 4) holds the same folder, pinned equal by a new test, because defaults imports cycle and cycle cannot import defaults.
- cycle.load_config accepts the generated approvers_source object (Task 4); the generated config is loaded with it in the tests.
- Docs that still describe the old generator output (docs/designs/issue-watcher-setup.md section 17 and others) are changed in Task 12.
