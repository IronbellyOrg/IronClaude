31052d75412a2fe73730e8cbd48c80202d5e16a3
Review one task for spec compliance.

Task brief: ## Task 6: Generate a project config with no approver list

Depends on: Task 1, Task 4, Task 5

Implement `./source.md` section 3.6. In `generate.py`, `ensure_config` stops reading `.github/issue-watch-approvers/<name>.txt`, writes no `approvers_source`, writes `"approval_launch_account_allowed": true` beside the existing `"approver_roles": "on"`, and its module docstring says so. Delete the skip reasons `no_approvers_in_repo` and `approvers_read_failed` from `dispatch.SKIP_REASONS`.

Covers: REQ-1715001

Acceptance criteria:
- T6.AC1: A contributor or administrator can set up an eligible project with no change to the IronClaude repository: for a repository named `Brandnew` of an allowed organization with one Project and no list anywhere, `ensure_config` returns `generated` after exactly two GitHub reads (account, Projects), and the file holds `approver_roles` `"on"`, `approval_launch_account_allowed` true, `enabled` false, mode 600, and neither list key.
- T6.AC2: For a project other than IronClaude, no recorded command names `IronbellyOrg/IronClaude`.
- T6.AC3: A sweep test in `tests/issue_watch/test_dispatch.py` sets up a new project end to end: generated, first run passed, enabled, with no approvers-list reply available, once for each allowed organization.
- T6.AC4: An existing config is still never rewritten.
- T6.AC5: `ensure_config`'s caller `run_sweep` still works; the list-read cases in `tests/issue_watch/test_generate.py` are removed or replaced, and `uv run pytest tests/issue_watch` passes.
- T6.AC6: Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:583
Global constraints: ## Constraints

- This plan is pull request 1 only. Do not delete, edit or move anything in `.github/issue-watch-approvers/`, `.github/CODEOWNERS`, `tests/issue_watch/test_approvers_repo_files.py`, `scripts/staging_parity.py`, the `release-pieces.json` data file, or the list reader (`github.read_approvers_source`, the saved copy `approvers-cache.json`). Deleting the three approver list files and then the reader are later pull requests with their own plans, after people have upgraded every computer.
- The pull request refers to issue 1715 without closing it: removing the existing entries, half of the fourth acceptance criterion, stays open until the later pull requests.
- Add no per-project file or entry anywhere in this repository. The two organization names are the only names added.
- Add no new setting, GitHub call, permission, saved file or audit reason. Do not change `predicates.verdict`. Keep the audit words `approvers_commit`, `approvers_age_s` and `approvers_stale`.
- Unreadable data approves nobody.
- The owner accepted on 2026-12-24 that this work touches files outside the issue's allowed paths and passes 600 changed lines.
- Tests make no live GitHub call. Extend existing test files; add none.
- In the task text, "the retired source" means an `approvers_source` whose repository is `IronbellyOrg/IronClaude` (compared ignoring case) and whose branch is exactly `integration`. "Roles only" means a loaded config with neither a local `approvers_file` nor an `approvers_source`. Paths given without a folder are under `src/superclaude/cli/issue_watch/`.
Start sha: 31052d75412a2fe73730e8cbd48c80202d5e16a3
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/dispatch.py b/src/superclaude/cli/issue_watch/dispatch.py
index 4cc770bfb..6ebbb4ed4 100644
--- a/src/superclaude/cli/issue_watch/dispatch.py
+++ b/src/superclaude/cli/issue_watch/dispatch.py
@@ -85,8 +85,6 @@ SKIP_REASONS: dict[str, str] = {
     "project_read_failed": "the repo's Projects could not be read (config generation)",
     "bad_name": "the Orca repo name is not a safe file name (config generation)",
     "bad_repo": "the origin owner/name is not a strict owner/name (config generation)",
-    "no_approvers_in_repo": "the project has no approvers list file on the trusted branch of the IronClaude repo (config generation)",
-    "approvers_read_failed": "the project's approvers list could not be read or is not a valid list (config generation)",
     "account_read_failed": "gh api user could not be read (config generation)",
     "generated_invalid": "the generated config failed its own validation and was removed (generation)",
     "path_in_tmp": "the Orca repo path is under /tmp (from the repo list)",
@@ -214,7 +212,8 @@ def _enabled(path: Path) -> bool | None:
         raw = json.loads(path.read_bytes())
     except (OSError, ValueError, RecursionError):
         return None
-    return raw.get("enabled") if isinstance(raw, dict) else None
+    # a config with no key is valid and off (cycle.load_config), not unreadable
+    return raw.get("enabled", False) if isinstance(raw, dict) else None
 
 
 def _owner_left_out(config_path: Path, defaults: Defaults) -> bool:
diff --git a/src/superclaude/cli/issue_watch/generate.py b/src/superclaude/cli/issue_watch/generate.py
index e978b4e74..d3ba0f520 100644
--- a/src/superclaude/cli/issue_watch/generate.py
+++ b/src/superclaude/cli/issue_watch/generate.py
@@ -1,19 +1,16 @@
 """Generate one repository's watcher configuration (plan Task 19, requirements R2 to R4, R12).
 
-For a repository with no ``<config dir>/issue-watch.d/<name>.json`` this module reads three things
+For a repository with no ``<config dir>/issue-watch.d/<name>.json`` this module reads two things
 from GitHub (every call is a read), then writes the config, mode 600:
 
 1. the launch account: ``gh api user`` (R2);
 2. the repository's Project: a GraphQL read of ``projectsV2`` (R3). None gives the skip reason
    ``no_project``; several use the id of the defaults map when it names one of them, else give
    ``project_ambiguous``;
-3. the approvers list (R4, issue 900): the file ``.github/issue-watch-approvers/<name>.txt`` on
-   the trusted branch of the IronClaude repo, read once and only checked here. No approvers file
-   is written: the config names the list with ``approvers_source`` and the watcher reads it each
-   cycle. A missing file gives the skip reason ``no_approvers_in_repo``; any other failed read
-   or a list that ``cycle.parse_approvers`` refuses gives ``approvers_read_failed``. Repository
-   roles are read by the loop itself (``approver_roles`` is written as ``"on"``), so no
-   collaborators call is made here.
+No approvers list is read or written (issue 1715): the config turns ``approver_roles`` ``"on"``,
+so the maintain and admin role holders of the repository approve, the account the watcher
+runs as included (``approval_launch_account_allowed`` is written as true). The loop reads the
+role lists itself, so no collaborators call is made here.
 
 The result is checked with ``cycle.load_config`` before it is kept. A config that exists is
 never overwritten, and a generated config starts ``enabled: false``.
@@ -32,8 +29,8 @@ import re
 from dataclasses import dataclass
 from pathlib import Path
 
-from . import cycle, github
-from .defaults import APPROVERS_BRANCH, APPROVERS_DIR, Defaults
+from . import cycle
+from .defaults import Defaults
 from .github import _repo_arg
 from .repos import OrcaRepo
 from .runner import CommandResult, Runner
@@ -206,39 +203,16 @@ def ensure_config(
             return _skip(name, "project_ambiguous")
         project_id = mapped
 
-    source = {
-        "repo": github.REPO,
-        "branch": APPROVERS_BRANCH,
-        "path": f"{APPROVERS_DIR}/{name}.txt",
-    }
-    listed = github.read_approvers_source(
-        runner,
-        lambda: TIMEOUT_S,
-        repo=source["repo"],
-        branch=source["branch"],
-        path=source["path"],
-    )
-    blob = listed.value
-    if not isinstance(blob, github.ApproversBlob):
-        missing = listed.kind == "not_found"
-        return _skip(
-            name, "no_approvers_in_repo" if missing else "approvers_read_failed"
-        )
-    try:
-        cycle.parse_approvers(blob.data, allow_empty=True)
-    except cycle.ConfigError:
-        return _skip(name, "approvers_read_failed")
-
     state_dir = base.state_dir.expanduser() / "issue-watch" / name
     raw = {
         "schema_version": cycle.SCHEMA_VERSION,
         "enabled": False,
         "approver_roles": "on",
+        "approval_launch_account_allowed": True,
         "repo": repo,
         "project_id": project_id,
         "owner_account_id": account,
         "worktree": str(base.worktrees_dir / name / "Coordinator"),
-        "approvers_source": source,
         "state_dir": str(state_dir),
     }
     if defaults.trigger_label != cycle.DEFAULT_TRIGGER_LABEL:
diff --git a/tests/issue_watch/test_dispatch.py b/tests/issue_watch/test_dispatch.py
index 6fa0904dc..f899633f1 100644
--- a/tests/issue_watch/test_dispatch.py
+++ b/tests/issue_watch/test_dispatch.py
@@ -12,10 +12,27 @@ from pathlib import Path
 
 import pytest
 
-from superclaude.cli.issue_watch import cycle, defaults, dispatch, generate, record
+from superclaude.cli.issue_watch import (
+    audit,
+    cycle,
+    defaults,
+    dispatch,
+    generate,
+    github,
+    record,
+)
 from superclaude.cli.issue_watch.generate import Base, Outcome
 
-from .conftest import CYCLE_NOW, FakeClock, result
+from .conftest import (
+    APPROVER_ID,
+    CYCLE_NOW,
+    FakeClock,
+    FakeLauncher,
+    GhWorld,
+    default_which,
+    result,
+    role_reply,
+)
 
 ORCA = "/opt/orca/bin/orca"
 SC = "/home/u/.local/bin/superclaude"
@@ -44,6 +61,7 @@ class World:
         self.no_worktree: set[str] = set()
         self.not_git: set[str] = set()
         self.trigger: str | None = None  # a per-repo labels.trigger in every config
+        self.org = "IronbellyOrg"  # the owner every origin names
 
     # -- the files a generated config would have ------------------------------------------
     def config(self, name: str, *, enabled: bool = True) -> Path:
@@ -125,7 +143,7 @@ class World:
             name = parts[1] if parts[2] == "Coordinator" else parts[2]
             if parts[2] == "Coordinator" and name in self.worktree_origin:
                 return result(stdout=self.worktree_origin[name])
-            return result(stdout=f"https://github.com/IronbellyOrg/{name}.git\n")
+            return result(stdout=f"https://github.com/{self.org}/{name}.git\n")
         if key[:3] == ("gh", "label", "list"):
             return result(stdout=json.dumps([{"name": n} for n in self.labels]))
         if key[:3] == ("gh", "api", "--method") and "issue-fields" in key[4]:
@@ -905,3 +923,95 @@ def test_the_owner_check_of_a_loaded_config_ignores_case(
     assert [(s.name, s.reason) for s in out.skipped] == (
         [] if served else [("Beta", "foreign_owner")]
     )
+
+
+# --- a new project sets itself up with no list anywhere (issue 1715) -----------------------
+
+
+class _NewProjectRunner:
+    """``World`` plus the account read and the role lists of a project being set up."""
+
+    def __init__(self, world: World) -> None:
+        self.world = world
+
+    def run(self, argv, timeout, *, cwd=None):
+        key = tuple(argv)
+        assert not any("object(expression" in part for part in key), "a list read"
+        if key == tuple(generate.argv_account()):
+            return result(stdout=json.dumps({"id": APPROVER_ID}))
+        if key[-1].startswith("permission=") or "permission=" in " ".join(key):
+            return _role_list(key)
+        return self.world.run(argv, timeout, cwd=cwd)
+
+
+def _role_list(argv):
+    admin = "permission=admin" in argv
+    rows = [
+        {
+            "login": "owner",
+            "id": APPROVER_ID,
+            "type": "User",
+            "role_name": "admin",
+            "permissions": {"admin": True, "maintain": True},
+        }
+    ]
+    return role_reply(
+        rows if admin else [], ["Content-Type: application/json"], argv=argv
+    )
+
+
+@pytest.mark.parametrize("org", ["IronbellyOrg", "IronbellyGroup"])
+def test_a_new_project_is_generated_checked_enabled_and_run(tmp_path, org) -> None:
+    world = World(tmp_path, ["Brandnew"], FakeClock(CYCLE_NOW))
+    world.org = org
+    world.child("Brandnew")
+    work = tmp_path / "wt" / "Brandnew" / "Coordinator"
+    work.mkdir(parents=True)
+    (work / ".git").write_text("gitdir: /elsewhere\n")
+
+    def factory(cfg):
+        gh = GhWorld(world.clock, cfg)
+        for permission in github.ROLE_PERMISSIONS:
+            argv = tuple(github.argv_role_holders(cfg.repo, permission, 1))
+            gh.runner.script[argv] = _role_list(argv)
+        return cycle.Deps(
+            runner=gh.runner,
+            store=record.FileStore(cfg.state_dir),
+            launcher=FakeLauncher([]),
+            clock=world.clock,
+            audit=audit.AuditLog(cfg.state_dir),
+            config=cfg,
+            which=default_which,
+            host="test-host",
+        )
+
+    out = dispatch.run_sweep(
+        _NewProjectRunner(world),
+        orca=ORCA,
+        superclaude=SC,
+        defaults=DEFAULTS,
+        base=world.base,
+        deps_factory=factory,
+        monotonic=world.clock.monotonic,
+        now=world.clock.now,
+    )
+    assert out.generated == ("Brandnew",) and out.skipped == ()
+    config = cycle.load_config(
+        world.base.config_dir / dispatch.SUBDIR / "Brandnew.json"
+    )
+    assert config.enabled and config.roles_only and config.repo == f"{org}/Brandnew"
+    assert (
+        (config.state_dir / "first-run.txt").read_text().startswith("first-run: passed")
+    )
+    assert world.started() == ["Brandnew"]
+
+
+def test_a_config_with_no_enabled_key_is_off_not_unreadable(world) -> None:
+    prepare(world)
+    path = world.config("Beta")
+    data = json.loads(path.read_text())
+    del data["enabled"]
+    path.write_text(json.dumps(data))
+    out = sweep(world)
+    assert [(s.name, s.reason) for s in out.skipped] == [("Beta", "not_enabled")]
+    assert world.started() == ["Alpha", "Gamma"]
diff --git a/tests/issue_watch/test_generate.py b/tests/issue_watch/test_generate.py
index b327cfe9c..dc2fbefe1 100644
--- a/tests/issue_watch/test_generate.py
+++ b/tests/issue_watch/test_generate.py
@@ -1,4 +1,4 @@
-"""Task 19: generate one repo's config, approvers file and state directory.
+"""Task 19: generate one repo's config and state directory.
 
 Every path is under ``tmp_path``; HOME is redirected there too, so a write to the real home
 would show as a file under ``tmp_path / "home"`` and the tests assert there is none.
@@ -13,22 +13,11 @@ from pathlib import Path
 
 import pytest
 
-from superclaude.cli.issue_watch import cycle, defaults, generate, github, repos
+from superclaude.cli.issue_watch import cycle, defaults, generate, repos
 
-from .conftest import approvers_reply, result
+from .conftest import result
 
 LAUNCH_ID = 1001
-LIST_TEXT = "# approvers\n11\n22\n"
-NOT_FOUND = result(
-    stdout=json.dumps({"data": {"repository": {"object": None, "ref": None}}})
-)
-
-
-def _list_argv(name: str = "IronClaude") -> tuple[str, ...]:
-    path = f"{defaults.APPROVERS_DIR}/{name}.txt"
-    return tuple(
-        github.argv_approvers_source(github.REPO, defaults.APPROVERS_BRANCH, path)
-    )
 
 
 def _record(name: str = "IronClaude", slug: str = "IronbellyOrg/IronClaude"):
@@ -46,25 +35,14 @@ def _world(
     *,
     account=LAUNCH_ID,
     projects=("PVT_one",),
-    approvers=LIST_TEXT,
-    name: str | None = None,
 ):
-    """A scripted gh for one repo, keyed by the exact argv the module builds.
-
-    ``approvers`` is the text of the list file in the IronClaude repo, a ready
-    ``CommandResult`` (a failed or not-found read) or None for no scripted read.
-    """
-    script = {
+    """A scripted gh for one repo, keyed by the exact argv the module builds."""
+    return {
         tuple(generate.argv_account()): result(stdout=json.dumps({"id": account}))
         if account is not None
         else result(stderr="HTTP 401", returncode=1),
         tuple(generate.argv_projects(slug)): result(stdout=_projects_reply(*projects)),
     }
-    if approvers is not None:
-        script[_list_argv(name or slug.split("/")[1])] = (
-            approvers if not isinstance(approvers, str) else approvers_reply(approvers)
-        )
-    return script
 
 
 class Runner:
@@ -109,33 +87,35 @@ def test_a_repo_with_one_project_gets_a_valid_disabled_config(tmp_path, base) ->
     assert raw["owner_account_id"] == LAUNCH_ID
     assert raw["worktree"] == str(base.worktrees_dir / "IronClaude" / "Coordinator")
     assert raw["state_dir"] == str(base.state_dir / "issue-watch" / "IronClaude")
-    assert "approvers_file" not in raw  # no local approvers file any more (issue 900)
-    assert raw["approvers_source"] == {
-        "repo": github.REPO,
-        "branch": "integration",
-        "path": ".github/issue-watch-approvers/IronClaude.txt",
-    }
+    assert "approvers_file" not in raw and "approvers_source" not in raw
     loaded = cycle.load_config(config)  # the generated config passes the real loader
     assert loaded.enabled is False and loaded.repo == "IronbellyOrg/IronClaude"
     assert raw["approver_roles"] == "on"
-    assert loaded.approvers_file is None
-    # roles are on, so the loader ignores the retired list the file still names
-    assert loaded.approvers_source is None and loaded.retired_source_ignored
+    assert raw["approval_launch_account_allowed"] is True
+    assert loaded.roles_only and not loaded.retired_source_ignored
     assert [p.name for p in config.parent.iterdir()] == ["IronClaude.json"]
     _no_write_under_home(tmp_path)
 
 
-def test_the_generated_config_names_the_list_of_its_own_project(tmp_path, base) -> None:
-    slug = "IronbellyOrg/Coder"
-    runner = Runner(_world(slug))
+def test_a_new_project_needs_nothing_from_the_ironclaude_repo(tmp_path, base) -> None:
+    slug = "IronbellyGroup/Brandnew"
+    runner = Runner(_world(slug))  # any other call, a list read included, would fail
     out = generate.ensure_config(
-        _record("Coder", slug), defaults.Defaults(), runner, base
+        _record("Brandnew", slug), defaults.Defaults(), runner, base
     )
+    assert out.status == "generated"
+    assert runner.calls == [
+        tuple(generate.argv_account()),
+        tuple(generate.argv_projects(slug)),
+    ]
+    assert not [c for c in runner.calls if "IronbellyOrg/IronClaude" in " ".join(c)]
     raw = json.loads(out.config_path.read_text())
-    assert raw["repo"] == slug  # the project's repo ...
-    assert raw["approvers_source"]["repo"] == github.REPO  # ... the list's repo
-    assert raw["approvers_source"]["path"].endswith("/Coder.txt")
-    assert _list_argv("Coder") in runner.calls
+    assert (raw["approver_roles"], raw["approval_launch_account_allowed"]) == (
+        "on",
+        True,
+    )
+    assert raw["enabled"] is False and _mode(out.config_path) == 0o600
+    assert "approvers_file" not in raw and "approvers_source" not in raw
 
 
 def test_file_modes_are_600_and_the_directory_is_700(tmp_path, base) -> None:
@@ -206,15 +186,6 @@ def test_generation_makes_no_collaborators_call_and_turns_roles_on(
     assert not hasattr(out, "approvers_path")  # the generator writes no list file
 
 
-def test_a_list_with_no_id_is_valid_because_roles_are_on(tmp_path, base) -> None:
-    runner = Runner(_world(approvers="# nobody listed yet\n"))
-    out = generate.ensure_config(_record(), defaults.Defaults(), runner, base)
-    assert out.status == "generated" and out.reason is None
-    config = cycle.load_config(out.config_path)
-    config.worktree.mkdir(parents=True)  # validate_setup wants the worktree to exist
-    assert cycle.validate_setup(config) == frozenset()
-
-
 def test_the_fixed_logins_of_the_defaults_are_no_longer_read(tmp_path, base) -> None:
     custom = defaults.Defaults(approver_logins=("somebody",))
     runner = Runner(_world())  # an unscripted users/<login> call would fail the Runner
@@ -236,49 +207,11 @@ def test_a_failed_project_read_is_a_skip_and_writes_nothing(tmp_path, base) -> N
     assert not base.config_dir.exists()
 
 
-def test_a_list_that_is_absent_on_the_trusted_branch_is_a_skip__issue900(
-    tmp_path, base
-) -> None:
-    runner = Runner(_world(approvers=NOT_FOUND))
-    out = generate.ensure_config(_record(), defaults.Defaults(), runner, base)
-    assert (out.status, out.reason) == ("skipped", "no_approvers_in_repo")
-    assert not base.config_dir.exists()
-
-
-@pytest.mark.parametrize(
-    "approvers",
-    [
-        result(stderr="HTTP 502", returncode=1),
-        result(timed_out=True),
-        result(stdout="not json"),
-        "octocat\n",
-        "11\nnot an id\n",
-    ],
-)
-def test_a_failed_read_or_an_invalid_list_is_a_skip__issue900(
-    tmp_path, base, approvers
-) -> None:
-    out = generate.ensure_config(
-        _record(), defaults.Defaults(), Runner(_world(approvers=approvers)), base
-    )
-    assert (out.status, out.reason) == ("skipped", "approvers_read_failed")
-    assert not base.config_dir.exists()
-
-
 def test_the_config_loader_and_the_defaults_agree_on_the_list_folder() -> None:
     assert cycle._SOURCE_DIR == defaults.APPROVERS_DIR + "/"
     assert defaults.APPROVERS_BRANCH == "integration"
 
 
-def test_the_list_is_read_once_and_after_the_project(tmp_path, base) -> None:
-    runner = Runner(_world())
-    generate.ensure_config(_record(), defaults.Defaults(), runner, base)
-    assert runner.calls.count(_list_argv()) == 1
-    assert runner.calls.index(_list_argv()) > runner.calls.index(
-        tuple(generate.argv_projects("IronbellyOrg/IronClaude"))
-    )
-
-
 def test_an_existing_config_is_left_untouched_and_no_call_is_made(
     tmp_path, base
 ) -> None:
@@ -330,11 +263,6 @@ def test_two_repos_get_two_different_state_dirs(tmp_path, base) -> None:
     assert b.state_dir == base.state_dir / "issue-watch" / "Coder"
     cfg_a, cfg_b = (cycle.load_config(o.config_path) for o in (a, b))
     assert cfg_a.state_dir != cfg_b.state_dir
-    path_a, path_b = (
-        json.loads(o.config_path.read_text())["approvers_source"]["path"]
-        for o in (a, b)
-    )
-    assert path_a != path_b
     assert cfg_b.repo == slug
 
 
@@ -364,8 +292,8 @@ def test_every_call_is_a_read_and_each_rest_call_carries_method_get(
 ) -> None:
     runner = Runner(_world())
     generate.ensure_config(_record(), defaults.Defaults(), runner, base)
-    # the account, the Projects and the one approvers list file
-    assert len(runner.calls) == 3
+    # the account and the Projects
+    assert len(runner.calls) == 2
     for argv in runner.calls:
         text = " ".join(argv)
         assert argv[:2] == ("gh", "api")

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
