13d72f5b5ebffa0dae2655b0bf78420dbff51441
Review one task for spec compliance.

Task brief: ## Task 1: Fix the allowed organizations to IronbellyOrg and IronbellyGroup

Implement `./source.md` section 3.8. In `cycle.py` add `ALLOWED_ORGS` and make `load_config` refuse a `repo` owned by anyone else. In `defaults.py` take `BUILTIN_ALLOWED_OWNERS` from that constant and make `load_defaults` refuse an `allowed_owners` value that names any other owner, so the setting can only narrow. In `dispatch.py` rewrite the `foreign_owner` text of `SKIP_REASONS`, and in `cli.py` make `_report` print it on a `foreign_owner` line (F1). Do not query GitHub for fork status and do not change how `repos.list_repos` reads the owner from the worktree's `origin`: IronClaude is itself a fork and must stay served.

Covers: REQ-1715001, REQ-1715002

Acceptance criteria:
- T1.AC1: With no defaults file, `list_repos` as `run_sweep` calls it keeps repositories of `IronbellyOrg` and of `IronbellyGroup`, in any letter case.
- T1.AC2: A repository of another organization, a personal repository, and a fork held by an owner outside the two (for example a person's fork of IronClaude) are skipped `foreign_owner`; `IronbellyOrg/IronClaude`, a fork held inside, is kept. The `run-all` output line of that skip prints the reason text, which names both organizations and these three refused kinds and says that this computer's `allowed_owners` setting may also leave the owner out (R1:N1), and a test checks that output (F1).
- T1.AC3: A config whose `repo` is outside the two organizations is `config_invalid`, with a message naming both, for a hand-written config too.
- T1.AC4: `allowed_owners` naming only one of the two narrows the sweep to it; naming any other owner, alone or beside them, is `config_invalid`. The names are compared ignoring case, and a test loads a lower-case name (R1:F4).
- T1.AC5: `run_sweep` also skips, as `foreign_owner`, a loaded config whose `repo` owner is not in `allowed_owners`, ignoring case, and a test checks it (R1:F3).
- T1.AC6: A test in `tests/issue_watch/test_defaults.py` loads `OWNERS` from `scripts/worktree_cleanup.py` and finds the same names as `cycle.ALLOWED_ORGS`, ignoring case. The script is not changed.
- T1.AC7: The `Approved` field and Project checks of `dispatch._precheck` are unchanged: a repository of an allowed organization still needs both.
- T1.AC8: Tests that use another owner in a config or defaults file are updated, among them `_OTHER_REPO` (`test_cycle.py:6191`), `test_cycle.py:1190`, `test_pending_list_cli.py:297` and the expectations of `test_defaults.py:24-44`. `uv run pytest tests/issue_watch tests/issue_pipeline` passes.
- T1.AC9: Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:583

Explicit task instruction (added by the coordinator at plan approval):
"In Task 1, repair the open medium point F1: apply the owner check before the first-run retry in dispatch.py as well, so a switched-off config of an organization this computer leaves out is never switched on, with a test."
Global constraints: ## Constraints

- This plan is pull request 1 only. Do not delete, edit or move anything in `.github/issue-watch-approvers/`, `.github/CODEOWNERS`, `tests/issue_watch/test_approvers_repo_files.py`, `scripts/staging_parity.py`, the `release-pieces.json` data file, or the list reader (`github.read_approvers_source`, the saved copy `approvers-cache.json`). Deleting the three approver list files and then the reader are later pull requests with their own plans, after people have upgraded every computer.
- The pull request refers to issue 1715 without closing it: removing the existing entries, half of the fourth acceptance criterion, stays open until the later pull requests.
- Add no per-project file or entry anywhere in this repository. The two organization names are the only names added.
- Add no new setting, GitHub call, permission, saved file or audit reason. Do not change `predicates.verdict`. Keep the audit words `approvers_commit`, `approvers_age_s` and `approvers_stale`.
- Unreadable data approves nobody.
- The owner accepted on 2026-12-24 that this work touches files outside the issue's allowed paths and passes 600 changed lines.
- Tests make no live GitHub call. Extend existing test files; add none.
- In the task text, "the retired source" means an `approvers_source` whose repository is `IronbellyOrg/IronClaude` (compared ignoring case) and whose branch is exactly `integration`. "Roles only" means a loaded config with neither a local `approvers_file` nor an `approvers_source`. Paths given without a folder are under `src/superclaude/cli/issue_watch/`.
Start sha: 13d72f5b5ebffa0dae2655b0bf78420dbff51441
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/cli.py b/src/superclaude/cli/issue_watch/cli.py
index 2fa806881..b7fb92842 100644
--- a/src/superclaude/cli/issue_watch/cli.py
+++ b/src/superclaude/cli/issue_watch/cli.py
@@ -559,7 +559,10 @@ def _report(result: dispatch.SweepResult, dry_run: bool) -> tuple[list[str], int
     for name in result.would_run:
         lines.append(f"{_name(name)}: would_run")
     for item in result.skipped:
-        lines.append(f"{_name(item.name)}: skipped {item.reason}")
+        line = f"{_name(item.name)}: skipped {item.reason}"
+        if item.reason == "foreign_owner":
+            line += f": {dispatch.SKIP_REASONS['foreign_owner']}"
+        lines.append(line)
     for name in result.generated:
         lines.append(f"{_name(name)}: generated")
     unhealthy = any(
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index b9809e113..d4b5bc41b 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -52,6 +52,8 @@ NETWORK_FS_TYPES = frozenset(
 )
 
 SCHEMA_VERSION = 1
+ALLOWED_ORGS = ("IronbellyOrg", "IronbellyGroup")
+"""The only repository owners the watcher serves (owner, 2026-12-24); compared ignoring case."""
 DEFAULT_TRIGGER_LABEL = "issue-watch:trigger"
 DEFAULT_APPROVAL_LABEL = predicates.APPROVAL_FIELD_LABEL
 """The approval is the ``Approved`` issue field, seen as this pseudo label (R35)."""
@@ -320,6 +322,8 @@ def load_config(path: str | os.PathLike[str]) -> Config:
     repo = raw.get("repo", github.REPO)
     if not github.valid_repo(repo):
         raise _invalid("repo must be owner/name (letters, digits, . _ - only)")
+    if repo.split("/")[0].lower() not in {org.lower() for org in ALLOWED_ORGS}:
+        raise _invalid("repo must belong to IronbellyOrg or IronbellyGroup")
 
     roles = raw.get("approver_roles", "off")
     if roles not in ("off", "on") or type(roles) is not str:
diff --git a/src/superclaude/cli/issue_watch/defaults.py b/src/superclaude/cli/issue_watch/defaults.py
index a61c0f1cf..1fce0c601 100644
--- a/src/superclaude/cli/issue_watch/defaults.py
+++ b/src/superclaude/cli/issue_watch/defaults.py
@@ -3,7 +3,8 @@
 ``issue-watch-defaults.json`` is the file the Coder template saves under the config
 directory (``~/.config/superclaude`` by default). It holds the values every repository
 shares: who may approve, the trigger label, the approval issue field, the owners whose
-repositories may be served and an optional map from ``owner/name`` to a Project node id.
+repositories this computer's sweep serves (it can only narrow ``cycle.ALLOWED_ORGS``) and an
+optional map from ``owner/name`` to a Project node id.
 
 This module is pure: it reads that one file and runs no command. A key the file leaves out
 takes its built-in value, and an absent file gives the built-ins. Unknown keys, a wrong
@@ -18,7 +19,7 @@ import re
 from dataclasses import dataclass, field
 from pathlib import Path
 
-from .cycle import ConfigError
+from .cycle import ALLOWED_ORGS, ConfigError
 from .github import valid_repo
 from .predicates import APPROVAL_FIELD_NAME, APPROVAL_FIELD_VALUE
 
@@ -33,7 +34,7 @@ APPROVERS_DIR = ".github/issue-watch-approvers"
 # Accepted for old defaults files; generation no longer uses it (the lists live in the repo).
 BUILTIN_APPROVER_LOGINS = ("ironbelly", "clayphi")
 BUILTIN_TRIGGER_LABEL = "issue-watch:trigger"
-BUILTIN_ALLOWED_OWNERS = ("IronbellyOrg",)
+BUILTIN_ALLOWED_OWNERS = ALLOWED_ORGS
 
 _KEYS = frozenset(
     {
@@ -94,6 +95,15 @@ def _logins(value: object, key: str, pattern: re.Pattern[str]) -> tuple[str, ...
     return tuple(value)
 
 
+def _owners(value: object) -> tuple[str, ...]:
+    """``allowed_owners`` may leave an allowed organization out, never add another owner."""
+    owners = _logins(value, "allowed_owners", _OWNER)
+    known = {org.lower() for org in ALLOWED_ORGS}
+    if any(owner.lower() not in known for owner in owners):
+        raise _invalid("allowed_owners may only name IronbellyOrg and IronbellyGroup")
+    return owners
+
+
 def _projects(value: object) -> dict[str, str]:
     if not isinstance(value, dict):
         raise _invalid("projects must be an object of owner/name to a PVT_ id")
@@ -156,7 +166,7 @@ def load_defaults(config_dir: str | Path = DEFAULT_CONFIG_DIR) -> Defaults:
         else base.trigger_label,
         approval_field=_fixed(raw, "approval_field", base.approval_field),
         approval_option=_fixed(raw, "approval_option", base.approval_option),
-        allowed_owners=_logins(raw["allowed_owners"], "allowed_owners", _OWNER)
+        allowed_owners=_owners(raw["allowed_owners"])
         if "allowed_owners" in raw
         else base.allowed_owners,
         projects=_projects(raw["projects"]) if "projects" in raw else {},
diff --git a/src/superclaude/cli/issue_watch/dispatch.py b/src/superclaude/cli/issue_watch/dispatch.py
index 1470a813d..4cc770bfb 100644
--- a/src/superclaude/cli/issue_watch/dispatch.py
+++ b/src/superclaude/cli/issue_watch/dispatch.py
@@ -92,7 +92,7 @@ SKIP_REASONS: dict[str, str] = {
     "path_in_tmp": "the Orca repo path is under /tmp (from the repo list)",
     "origin_unreadable": "git could not read the repo's origin (from the repo list)",
     "origin_not_github": "the repo's origin is not on github.com (from the repo list)",
-    "foreign_owner": "the repo's owner is not an allowed owner (from the repo list)",
+    "foreign_owner": "the repo's owner is not IronbellyOrg or IronbellyGroup: a personal repository, another organization or a fork held outside them is refused, and this computer's allowed_owners setting may leave one of the two out (the owner comes from the repo list or from the repo named in the config)",
 }
 
 _LAUNCHED = re.compile(r"^launched: ([1-9][0-9]{0,8})$", re.M)
@@ -217,6 +217,15 @@ def _enabled(path: Path) -> bool | None:
     return raw.get("enabled") if isinstance(raw, dict) else None
 
 
+def _owner_left_out(config_path: Path, defaults: Defaults) -> bool:
+    """True when the config loads and this computer's ``allowed_owners`` lacks its owner."""
+    try:
+        owner = cycle.load_config(config_path).repo.split("/")[0]
+    except cycle.ConfigError:
+        return False  # no config yet, or a refused one: the sweep reports it further on
+    return owner.lower() not in {o.lower() for o in defaults.allowed_owners}
+
+
 def _opened_this_sweep(
     config_path: Path, since: datetime, *, unreadable_is_open: bool = True
 ) -> bool:
@@ -414,6 +423,10 @@ def run_sweep(
             )
             continue
         config_path = _config_path(base, repo.name)
+        # before the first-run retry below, which could switch such a config on
+        if _owner_left_out(config_path, defaults):
+            skipped.append(Skipped(repo.name, "foreign_owner"))
+            continue
         if not config_path.exists():
             if (
                 dry_run
diff --git a/tests/issue_pipeline/test_pending_list_cli.py b/tests/issue_pipeline/test_pending_list_cli.py
index 13f95b4e8..3072b7d80 100644
--- a/tests/issue_pipeline/test_pending_list_cli.py
+++ b/tests/issue_pipeline/test_pending_list_cli.py
@@ -294,9 +294,9 @@ def test_the_per_repository_config_is_found_from_the_repo_option(world, tmp_path
 
 
 def test_the_loader_returns_the_state_dir_and_repo_and_never_reads_approvers(world):
-    path = write_config(world, repo="Other/Repo")
+    path = write_config(world, repo="IronbellyGroup/Repo")
     before = tree_snapshot(world.state, world.root.parent / "issue-watch.json")
-    assert cli_mod._load_pending_inputs(path) == (world.state, "Other/Repo")
+    assert cli_mod._load_pending_inputs(path) == (world.state, "IronbellyGroup/Repo")
     assert tree_snapshot(world.state, path) == before
     assert not (world.root.parent / "no-such-approvers-file").exists()
 
diff --git a/tests/issue_pipeline/test_stage_status.py b/tests/issue_pipeline/test_stage_status.py
index 1cb628a21..8b4984894 100644
--- a/tests/issue_pipeline/test_stage_status.py
+++ b/tests/issue_pipeline/test_stage_status.py
@@ -31,7 +31,7 @@ LABEL = "plan-approved"
 ISSUE = 9
 APPROVER_ID = 222  # the listed approver; the default id of an approving actor below
 REPO = "IronbellyOrg/IronClaude"
-OTHER = "Other/Repo"
+OTHER = "IronbellyGroup/Repo"
 CANARY = "CANARY-6e1b-NO-LEAK"
 T0 = "2026-11-16T10:00:00Z"
 T1 = "2026-11-16T10:05:00Z"
@@ -777,8 +777,8 @@ def test_with_another_repo_every_read_carries_it_and_none_names_the_default(
         assert matched, kind
         for argv in matched:
             text = "\n".join(argv)
-            assert "Other/Repo" in text or (
-                "owner=Other" in argv and "name=Repo" in argv
+            assert OTHER in text or (
+                "owner=IronbellyGroup" in argv and "name=Repo" in argv
             ), kind
             assert "IronClaude" not in text and "IronbellyOrg" not in text, kind
 
@@ -854,7 +854,7 @@ def test_without_repo_the_config_repo_is_read(monkeypatch, tmp_path: Path) -> No
     world = World(repo=OTHER)
     result = _stage_cli(world, monkeypatch, _write_config(tmp_path, repo=OTHER))
     assert result.exit_code == 0, result.output
-    assert world.argvs  # it read, and the World asserts every argv names Other/Repo
+    assert world.argvs  # it read, and the World asserts every argv names OTHER
     assert not any("IronClaude" in " ".join(a) for a in world.argvs)
 
 
@@ -1000,7 +1000,7 @@ def test_a_repo_that_differs_from_the_configs_is_refused_before_any_call(
     result = _stage_cli(world, monkeypatch, config, "--repo", REPO)
     assert result.exit_code == 1 and result.output == "refused:repo-mismatch\n"
     assert world.argvs == []
-    # a default config (no repo key) against --repo Other/Repo is a mismatch too
+    # a default config (no repo key) against --repo OTHER is a mismatch too
     (tmp_path / "plain").mkdir()
     plain = _write_config(tmp_path / "plain")
     result = _stage_cli(world, monkeypatch, plain, "--repo", OTHER)
diff --git a/tests/issue_watch/conftest.py b/tests/issue_watch/conftest.py
index 43cd0f01f..454cbd0cc 100644
--- a/tests/issue_watch/conftest.py
+++ b/tests/issue_watch/conftest.py
@@ -477,7 +477,11 @@ def make_config(tmp_path: Path, **overrides: object) -> cycle.Config:
     if values["approvers_file"] == approvers and not approvers.exists():
         approvers.write_text(f"{APPROVER_ID}\n", encoding="utf-8")
         approvers.chmod(0o600)
-    return cycle.Config(**values)  # type: ignore[arg-type]
+    config = cycle.Config(**values)  # type: ignore[arg-type]
+    # built without load_config, so its owner rule is checked here (issue 1715)
+    owners = {org.lower() for org in cycle.ALLOWED_ORGS}
+    assert config.repo.split("/")[0].lower() in owners, config.repo
+    return config
 
 
 def launched_outcome() -> LaunchOutcome:
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index 20bb1ba5d..f15b6887a 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -3204,3 +3204,25 @@ def test_run_all_refuses_a_relative_program_path(run_all, tmp_path) -> None:
 def test_run_all_help_exits_0_and_is_listed() -> None:
     assert CliRunner().invoke(main, ["issue-watch", "run-all", "--help"]).exit_code == 0
     assert "run-all" in CliRunner().invoke(main, ["issue-watch", "--help"]).output
+
+
+def test_run_all_says_why_an_owner_is_refused(run_all) -> None:
+    from superclaude.cli.issue_watch import dispatch
+
+    invoke, _ = run_all
+    res = invoke(
+        result=dispatch.SweepResult(
+            ok=True, skipped=(dispatch.Skipped("fork", "foreign_owner"),)
+        )
+    )
+    assert res.exit_code == 0, res.output
+    (line,) = [x for x in res.output.splitlines() if x.startswith("fork: ")]
+    assert line.startswith("fork: skipped foreign_owner: ")
+    for words in (
+        "IronbellyOrg or IronbellyGroup",
+        "personal repository",
+        "another organization",
+        "fork held outside",
+        "allowed_owners",
+    ):
+        assert words in line
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index b570a483f..f761f24d2 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -1187,13 +1187,13 @@ def test_validate_setup_empty_file_depends_on_approver_roles__t_cfg(tmp_path):
 def test_approver_policy_fields__t_cfg(tmp_path):
     config = make_config(
         tmp_path,
-        repo="octo/repo",
+        repo="IronbellyGroup/repo",
         approval_excluded_ids=frozenset({9}),
         approver_roles=True,
         approval_launch_account_allowed=False,
     )
     policy = cycle.approver_policy(config, frozenset({1, 2}), launch_ids=frozenset({3}))
-    assert policy.repo == "octo/repo"
+    assert policy.repo == "IronbellyGroup/repo"
     assert policy.static_ids == frozenset({1, 2})
     assert policy.excluded_ids == frozenset({9})
     assert policy.launch_ids == frozenset({3})
@@ -6188,7 +6188,7 @@ def test_load_config_refuses_a_network_state_dir_through_the_real_reader__df52_c
 
 # --- the repo key (plan Task 16) ------------------------------------------------------
 
-_OTHER_REPO = "Other-Org/Other.Repo"
+_OTHER_REPO = "IronbellyGroup/Other.Repo"
 
 
 def test_a_config_for_another_repo_sends_every_gh_call_to_it_and_checks_that_origin(
@@ -6270,6 +6270,21 @@ def test_a_repo_key_is_read_and_must_be_owner_slash_name(tmp_path):
         assert err.value.reason == "config_invalid"
 
 
+@pytest.mark.parametrize(
+    "repo", ["Other-Org/Other.Repo", "ironbelly/personal", "SomeoneElse/IronClaude"]
+)
+def test_a_repo_outside_the_two_organizations_is_refused_by_name(tmp_path, repo):
+    with pytest.raises(cycle.ConfigError) as err:
+        cycle.load_config(_config_file(tmp_path, repo=repo))
+    assert err.value.reason == "config_invalid"
+    assert err.value.detail == "repo must belong to IronbellyOrg or IronbellyGroup"
+
+
+@pytest.mark.parametrize("repo", ["ironbellyorg/x", "IRONBELLYGROUP/y"])
+def test_both_organizations_load_in_any_letter_case(tmp_path, repo):
+    assert cycle.load_config(_config_file(tmp_path, repo=repo)).repo == repo
+
+
 # --- attempted_issue (plan Task 22, R26) ---------------------------------------------
 
 
@@ -9939,7 +9954,7 @@ def test_two_repositories_never_share_a_snapshot__t_iso(tmp_path, tmp_state, gh_
     world_a.issue(9, events=_ev(world_a, approver=_ROLE_ONLY))
     res, _ = _run(tmp_path, tmp_state, world_a)
     assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-    other = "Other-Org/Other-Repo"
+    other = "IronbellyGroup/Other-Repo"
     state_b = record.init_state(tmp_path / "state_b", FIXED_NOW)
     world_b, _ = _roles_world(gh_world, tmp_path, repo=other, maintain=[])
     world_b.issue(9, events=_ev(world_b, approver=_ROLE_ONLY))
diff --git a/tests/issue_watch/test_defaults.py b/tests/issue_watch/test_defaults.py
index 2a75fc53d..feb02bcd6 100644
--- a/tests/issue_watch/test_defaults.py
+++ b/tests/issue_watch/test_defaults.py
@@ -2,6 +2,7 @@
 
 from __future__ import annotations
 
+import ast
 import json
 from pathlib import Path
 
@@ -21,7 +22,7 @@ def test_an_absent_file_gives_the_built_in_values(tmp_path: Path) -> None:
     assert got.approver_logins == ("ironbelly", "clayphi")
     assert got.trigger_label == "issue-watch:trigger"
     assert (got.approval_field, got.approval_option) == ("Approved", "Yes")
-    assert got.allowed_owners == ("IronbellyOrg",)
+    assert got.allowed_owners == ("IronbellyOrg", "IronbellyGroup")
     assert got.projects == {}
     assert got == defaults.Defaults()
 
@@ -34,14 +35,14 @@ def test_a_valid_file_is_read(tmp_path: Path) -> None:
             "trigger_label": "watch:go",
             "approval_field": "Approved",
             "approval_option": "Yes",
-            "allowed_owners": ["IronbellyOrg", "Other-Org"],
+            "allowed_owners": ["IronbellyOrg", "IronbellyGroup"],
             "projects": {"IronbellyOrg/IronClaude": "PVT_kwDOabc-_1"},
         },
     )
     got = defaults.load_defaults(tmp_path)
     assert got.approver_logins == ("ironbelly", "clayphi", "a-maintainer")
     assert got.trigger_label == "watch:go"
-    assert got.allowed_owners == ("IronbellyOrg", "Other-Org")
+    assert got.allowed_owners == ("IronbellyOrg", "IronbellyGroup")
     assert got.projects == {"IronbellyOrg/IronClaude": "PVT_kwDOabc-_1"}
 
 
@@ -141,3 +142,29 @@ def test_the_module_imports_no_process_module() -> None:
     source = Path(defaults.__file__).read_text()
     for banned in ("subprocess", "os.system", "shell=True"):
         assert banned not in source
+
+
+def test_allowed_owners_can_narrow_the_two_organizations(tmp_path: Path) -> None:
+    _write(tmp_path, {"allowed_owners": ["ironbellygroup"]})
+    assert defaults.load_defaults(tmp_path).allowed_owners == ("ironbellygroup",)
+
+
+@pytest.mark.parametrize("owners", [["Other-Org"], ["IronbellyOrg", "Other-Org"]])
+def test_allowed_owners_can_never_add_an_owner(tmp_path: Path, owners) -> None:
+    _write(tmp_path, {"allowed_owners": owners})
+    with pytest.raises(cycle.ConfigError) as err:
+        defaults.load_defaults(tmp_path)
+    assert err.value.reason == "config_invalid"
+    assert "IronbellyOrg and IronbellyGroup" in err.value.detail
+
+
+def test_the_worktree_cleanup_script_names_the_same_owners() -> None:
+    """The script runs without the package, so it keeps its own ``OWNERS``."""
+    script = Path(__file__).parents[2] / "scripts" / "worktree_cleanup.py"
+    (owners,) = [
+        ast.literal_eval(node.value)
+        for node in ast.parse(script.read_text(encoding="utf-8")).body
+        if isinstance(node, ast.Assign)
+        and [getattr(t, "id", None) for t in node.targets] == ["OWNERS"]
+    ]
+    assert {o.lower() for o in owners} == {o.lower() for o in cycle.ALLOWED_ORGS}
diff --git a/tests/issue_watch/test_dispatch.py b/tests/issue_watch/test_dispatch.py
index d89270b27..ea25268fb 100644
--- a/tests/issue_watch/test_dispatch.py
+++ b/tests/issue_watch/test_dispatch.py
@@ -844,3 +844,64 @@ def test_a_failed_retry_keeps_the_existing_store_and_lock(world) -> None:
     assert (state / "dispatch.json").read_text() == '{"kept": true}\n'
     assert (state / "lock").read_text() == ""
     assert json.loads(path.read_text())["enabled"] is False
+
+
+# --- this computer may leave one of the two organizations out (issue 1715) ----------------
+
+ONLY_ORG = defaults.Defaults(allowed_owners=("IronbellyOrg",))
+
+
+def _group_beta(world: World, *, enabled: bool, owner: str = "IronbellyGroup") -> Path:
+    """Beta's config names ``owner`` while its checkout is one the list keeps."""
+    prepare(world)
+    path = world.config("Beta", enabled=enabled)
+    data = json.loads(path.read_text())
+    data["repo"] = f"{owner}/Beta"
+    path.write_text(json.dumps(data))
+    return path
+
+
+@pytest.mark.parametrize("dry_run", [False, True])
+def test_a_config_of_a_left_out_owner_is_not_run(world, dry_run) -> None:
+    _group_beta(world, enabled=True)
+    out = sweep(world, defaults=ONLY_ORG, dry_run=dry_run)
+    assert [(s.name, s.reason) for s in out.skipped] == [("Beta", "foreign_owner")]
+    assert "Beta" not in (*world.started(), *out.would_run)
+
+
+@pytest.mark.parametrize(
+    "first_line", [FAILED_CONFIG, "first-run: failed label: label_failed"]
+)
+def test_a_switched_off_config_of_a_left_out_owner_is_never_retried(
+    world, monkeypatch, first_line
+) -> None:
+    path = _group_beta(world, enabled=False)
+    world.report("Beta", first_line, age_s=dispatch.RETRY_AFTER_S + 60)
+    calls: list[str] = []
+    _spy_first_run(monkeypatch, calls, enable=True)
+    out = sweep(world, defaults=ONLY_ORG)
+    assert calls == []
+    assert json.loads(path.read_text())["enabled"] is False
+    assert [(s.name, s.reason) for s in out.skipped] == [("Beta", "foreign_owner")]
+    assert world.started() == ["Alpha", "Gamma"]
+
+
+@pytest.mark.parametrize(
+    ("allowed", "owner", "served"),
+    [
+        ("ironbellyorg", "IronbellyOrg", True),
+        ("IronbellyOrg", "IRONBELLYORG", True),
+        ("ironbellyorg", "IRONBELLYGROUP", False),
+    ],
+)
+def test_the_owner_check_of_a_loaded_config_ignores_case(
+    world, allowed, owner, served
+) -> None:
+    _group_beta(world, enabled=True, owner=owner)
+    out = sweep(world, defaults=defaults.Defaults(allowed_owners=(allowed,)))
+    assert world.started() == (
+        ["Alpha", "Beta", "Gamma"] if served else ["Alpha", "Gamma"]
+    )
+    assert [(s.name, s.reason) for s in out.skipped] == (
+        [] if served else [("Beta", "foreign_owner")]
+    )
diff --git a/tests/issue_watch/test_repos.py b/tests/issue_watch/test_repos.py
index 09bf595e5..e6ac3a249 100644
--- a/tests/issue_watch/test_repos.py
+++ b/tests/issue_watch/test_repos.py
@@ -4,7 +4,7 @@ from __future__ import annotations
 
 import pytest
 
-from superclaude.cli.issue_watch import repos
+from superclaude.cli.issue_watch import defaults, repos
 from superclaude.cli.issue_watch.repos import RepoListError, list_repos
 
 from .conftest import result
@@ -95,6 +95,34 @@ def test_a_foreign_owner_is_skipped_and_an_allowed_one_matches_any_case(
     assert [(s.name, s.reason) for s in got.skipped] == [("a", "foreign_owner")]
 
 
+def test_the_built_in_owners_keep_both_organizations_and_refuse_everyone_else(
+    fake_runner,
+) -> None:
+    origins = {
+        # itself a fork on GitHub, held by an allowed organization
+        "IronClaude": "https://github.com/IronbellyOrg/IronClaude.git",
+        "lower": "https://github.com/ironbellyorg/lower",
+        "group": "git@github.com:IRONBELLYGROUP/group.git",
+        "otherorg": "https://github.com/Other-Org/otherorg",
+        "personal": "https://github.com/ironbelly/personal",
+        "fork": "https://github.com/SomeoneElse/IronClaude.git",
+    }
+    paths = {name: f"/home/u/workspaces/{name}" for name in origins}
+    runner = fake_runner(
+        _script(
+            [_line(n, name, paths[name]) for n, name in enumerate(origins, 1)],
+            {paths[name]: url for name, url in origins.items()},
+        )
+    )
+    got = list_repos(runner, ORCA, defaults.Defaults().allowed_owners)
+    assert [r.name for r in got.repos] == ["IronClaude", "lower", "group"]
+    assert [(s.name, s.reason) for s in got.skipped] == [
+        ("otherorg", "foreign_owner"),
+        ("personal", "foreign_owner"),
+        ("fork", "foreign_owner"),
+    ]
+
+
 @pytest.mark.parametrize(
     ("reply", "reason"),
     [

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/tests/issue_pipeline/test_stage_status.py b/tests/issue_pipeline/test_stage_status.py
index c31bda812..8b4984894 100644
--- a/tests/issue_pipeline/test_stage_status.py
+++ b/tests/issue_pipeline/test_stage_status.py
@@ -854,7 +854,7 @@ def test_without_repo_the_config_repo_is_read(monkeypatch, tmp_path: Path) -> No
     world = World(repo=OTHER)
     result = _stage_cli(world, monkeypatch, _write_config(tmp_path, repo=OTHER))
     assert result.exit_code == 0, result.output
-    assert world.argvs  # it read, and the World asserts every argv names Other/Repo
+    assert world.argvs  # it read, and the World asserts every argv names OTHER
     assert not any("IronClaude" in " ".join(a) for a in world.argvs)
 
 
@@ -1000,7 +1000,7 @@ def test_a_repo_that_differs_from_the_configs_is_refused_before_any_call(
     result = _stage_cli(world, monkeypatch, config, "--repo", REPO)
     assert result.exit_code == 1 and result.output == "refused:repo-mismatch\n"
     assert world.argvs == []
-    # a default config (no repo key) against --repo Other/Repo is a mismatch too
+    # a default config (no repo key) against --repo OTHER is a mismatch too
     (tmp_path / "plain").mkdir()
     plain = _write_config(tmp_path / "plain")
     result = _stage_cli(world, monkeypatch, plain, "--repo", OTHER)
diff --git a/tests/issue_watch/conftest.py b/tests/issue_watch/conftest.py
index 43cd0f01f..454cbd0cc 100644
--- a/tests/issue_watch/conftest.py
+++ b/tests/issue_watch/conftest.py
@@ -477,7 +477,11 @@ def make_config(tmp_path: Path, **overrides: object) -> cycle.Config:
     if values["approvers_file"] == approvers and not approvers.exists():
         approvers.write_text(f"{APPROVER_ID}\n", encoding="utf-8")
         approvers.chmod(0o600)
-    return cycle.Config(**values)  # type: ignore[arg-type]
+    config = cycle.Config(**values)  # type: ignore[arg-type]
+    # built without load_config, so its owner rule is checked here (issue 1715)
+    owners = {org.lower() for org in cycle.ALLOWED_ORGS}
+    assert config.repo.split("/")[0].lower() in owners, config.repo
+    return config
 
 
 def launched_outcome() -> LaunchOutcome:
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 7b1e91d07..f761f24d2 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -9954,7 +9954,7 @@ def test_two_repositories_never_share_a_snapshot__t_iso(tmp_path, tmp_state, gh_
     world_a.issue(9, events=_ev(world_a, approver=_ROLE_ONLY))
     res, _ = _run(tmp_path, tmp_state, world_a)
     assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
-    other = "Other-Org/Other-Repo"
+    other = "IronbellyGroup/Other-Repo"
     state_b = record.init_state(tmp_path / "state_b", FIXED_NOW)
     world_b, _ = _roles_world(gh_world, tmp_path, repo=other, maintain=[])
     world_b.issue(9, events=_ev(world_b, approver=_ROLE_ONLY))
diff --git a/tests/issue_watch/test_dispatch.py b/tests/issue_watch/test_dispatch.py
index 612fa8aef..ea25268fb 100644
--- a/tests/issue_watch/test_dispatch.py
+++ b/tests/issue_watch/test_dispatch.py
@@ -851,12 +851,12 @@ def test_a_failed_retry_keeps_the_existing_store_and_lock(world) -> None:
 ONLY_ORG = defaults.Defaults(allowed_owners=("IronbellyOrg",))
 
 
-def _group_beta(world: World, *, enabled: bool) -> Path:
-    """Beta's config serves IronbellyGroup while its checkout is one the list keeps."""
+def _group_beta(world: World, *, enabled: bool, owner: str = "IronbellyGroup") -> Path:
+    """Beta's config names ``owner`` while its checkout is one the list keeps."""
     prepare(world)
     path = world.config("Beta", enabled=enabled)
     data = json.loads(path.read_text())
-    data["repo"] = "IronbellyGroup/Beta"
+    data["repo"] = f"{owner}/Beta"
     path.write_text(json.dumps(data))
     return path
 
@@ -884,3 +884,24 @@ def test_a_switched_off_config_of_a_left_out_owner_is_never_retried(
     assert json.loads(path.read_text())["enabled"] is False
     assert [(s.name, s.reason) for s in out.skipped] == [("Beta", "foreign_owner")]
     assert world.started() == ["Alpha", "Gamma"]
+
+
+@pytest.mark.parametrize(
+    ("allowed", "owner", "served"),
+    [
+        ("ironbellyorg", "IronbellyOrg", True),
+        ("IronbellyOrg", "IRONBELLYORG", True),
+        ("ironbellyorg", "IRONBELLYGROUP", False),
+    ],
+)
+def test_the_owner_check_of_a_loaded_config_ignores_case(
+    world, allowed, owner, served
+) -> None:
+    _group_beta(world, enabled=True, owner=owner)
+    out = sweep(world, defaults=defaults.Defaults(allowed_owners=(allowed,)))
+    assert world.started() == (
+        ["Alpha", "Beta", "Gamma"] if served else ["Alpha", "Gamma"]
+    )
+    assert [(s.name, s.reason) for s in out.skipped] == (
+        [] if served else [("Beta", "foreign_owner")]
+    )

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T1.AC8 at=tests/issue_watch/test_cycle.py:1190 anchor="Tests that use another owner in a config or defaults file are updated, among them `_OTHER_REPO` (`test_cycle.py:6191`), `test_cycle.py:1190`" chk=ynnn family=named-test-not-updated fix=change "octo/repo" to "IronbellyGroup/repo" at lines 1190 and 1196 covers="Tests that use another owner in a config or defaults file are updated" first=start origin=inherited: The test the criterion names still uses another owner. It passes only because it builds the config object directly (`tests/issue_watch/conftest.py:480`) and never goes through the loader that now refuses that owner.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/issue_watch/dispatch.py:95 anchor=src/superclaude/cli/issue_watch/dispatch.py:427 chk=nynn family=skip-reason-source fix=replace "(from the repo list)" with wording that also covers the config file's `repo` owner first=A1 origin=new: The skip message says it comes from the repository list, but the new check also gives this skip for a repository the list kept, because the owner in its config file is left out on this computer.
F2.1 sev=blocking trigger=B1 ac=T1.AC5 at=tests/issue_watch/test_dispatch.py:851 anchor="ignoring case, and a test checks it (R1:F3)" chk=ynnn family=case-insensitive-skip-untested fix=add a sweep test where allowed_owners and the config's repo owner differ only in letter case covers="`run_sweep` also skips, as `foreign_owner`, a loaded config whose `repo` owner is not in `allowed_owners`, ignoring case, and a test checks it" first=A1 origin=late: The code ignores letter case, but no test of the whole sweep checks that; removing both `.lower()` calls at `dispatch.py:226` would leave the new tests passing.
F2.2 sev=blocking trigger=B1 ac=T1.AC8 at=tests/issue_watch/test_cycle.py:9957 anchor="Tests that use another owner in a config or defaults file are updated" chk=ynnn family=named-test-not-updated fix=change `"Other-Org/Other-Repo"` to `"IronbellyGroup/Other-Repo"` covers="Tests that use another owner in a config or defaults file are updated" first=start origin=inherited: The test that checks two repositories never share a saved list of role holders still builds a config for `Other-Org`. It passes only because it creates the config object directly and skips the loader that now refuses that owner.

Saved-probe re-check hit locations (may be empty): 
1190:        repo="IronbellyGroup/repo",
1196:    assert policy.repo == "IronbellyGroup/repo"
95:    "foreign_owner": "the repo's owner is not IronbellyOrg or IronbellyGroup: a personal repository, another organiza
428:            skipped.append(Skipped(repo.name, "foreign_owner"))
897:def test_the_owner_check_of_a_loaded_config_ignores_case(
9957:    other = "IronbellyGroup/Other-Repo"


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F3.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
