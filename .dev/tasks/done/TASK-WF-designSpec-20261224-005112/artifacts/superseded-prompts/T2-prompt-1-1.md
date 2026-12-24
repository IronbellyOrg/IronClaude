285e3509382c4cf47d9efa4d50481ef2e0d83761
Review one task for spec compliance.

Task brief: ## Task 2: Accept a roles-only config in the loader and in every reader of the list

Depends on: Task 1

Implement `./source.md` sections 3.1 and 3.2. In `cycle.py` add `RETIRED_SOURCE_BRANCH`, the `Config.retired_source_ignored` field and the `Config.roles_only` property, change `load_config`, `validate_setup`, `load_approvers` and `approver_policy` as those sections give them, and update the comment on `drop_launch_from_static` in `predicates.py`. Set `defaults.APPROVERS_BRANCH` from the new constant. In `cli.py` change `check_config_command` and its docstring, and in `src/superclaude/cli/issue_pipeline/cli.py` change `_static_approver_ids`, so that no reader passes a missing path to `validate_approvers` or `approvers_summary`. The loader and the readers change together because a loaded roles-only config crashes any reader that was not updated.

Covers: REQ-1715002, REQ-1715004

Acceptance criteria:
- T2.AC1: The loader follows this table: no list key with `approver_roles` `"on"` loads as roles only; no list key with roles `"off"` or absent is `config_invalid`; both list keys together are `config_invalid`; a local `approvers_file` behaves as before; the retired source with roles on loads with `approvers_source` None, `approvers_file` None and `retired_source_ignored` True; the retired source with roles off or absent is kept and read as before; any other `approvers_source`, including the same repository on `master` or `Integration` and the watched repository when it is not IronClaude, is `config_invalid` with roles on and with roles off. `ironbellyorg/ironclaude` on `integration` counts as the retired source.
- T2.AC2: The refusal for no list contains both `approvers_file must be` and `approvers_source`, so `test_cycle.py:236` and `:399` still pass.
- T2.AC3: A full cycle on a config that names the retired source with roles on makes no approvers-list call and ignores a fresh `approvers-cache.json` in its state directory, so an edit of that local file adds no approver.
- T2.AC4: On a roles-only config, `check-config`, `stage-status`, `claim-status` and `once --dry-run` run with no traceback, a maintain holder's approval is accepted by `stage-status`, `claim-status` and `once --dry-run`, `check-config` prints no `approvers_file mtime` and no `approvers_commit` line, and a full cycle runs.
- T2.AC5: `check-config` on an ignored source exits 0 and prints `note: approvers_source ignored (retired IronClaude list)`.
- T2.AC6: With no local file the account the watcher runs as is never a list approver. On a roles-only config a launch account that holds only write is refused, one that holds admin is accepted, and with `approval_launch_account_allowed` false it is refused, also in `stage-status` and `claim-status` when `owner_account_id` is absent.
- T2.AC7: An account that approved as maintain and is missing from the next cycle's role list is refused in that cycle.
- T2.AC8: Existing project configs that name the IronClaude list are thereby moved over to repository roles with no edit; the three list files are not touched.
- T2.AC9: The other callers of `load_config` still work: `first_run`, `_enable`, `failed_step`, `ensure_config`, `run_sweep`, `_opened_this_sweep`, `_child_next_permitted`, `_load_pending_inputs`, `_load_stage_inputs` and `_load_claim_inputs`. Tests that expected a list to be read with roles on now expect it ignored, including `tests/issue_watch/test_generate.py` at the source assertion near line 122 and at line 332, which reads `approvers_source.path`; the source-mode tests with roles off still pass unchanged.
- T2.AC10: `uv run pytest tests/issue_watch tests/issue_pipeline` passes, with new tests for the table rows and the cases above.
- T2.AC11: Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cli.py:325
Global constraints: ## Constraints

- This plan is pull request 1 only. Do not delete, edit or move anything in `.github/issue-watch-approvers/`, `.github/CODEOWNERS`, `tests/issue_watch/test_approvers_repo_files.py`, `scripts/staging_parity.py`, the `release-pieces.json` data file, or the list reader (`github.read_approvers_source`, the saved copy `approvers-cache.json`). Deleting the three approver list files and then the reader are later pull requests with their own plans, after people have upgraded every computer.
- The pull request refers to issue 1715 without closing it: removing the existing entries, half of the fourth acceptance criterion, stays open until the later pull requests.
- Add no per-project file or entry anywhere in this repository. The two organization names are the only names added.
- Add no new setting, GitHub call, permission, saved file or audit reason. Do not change `predicates.verdict`. Keep the audit words `approvers_commit`, `approvers_age_s` and `approvers_stale`.
- Unreadable data approves nobody.
- The owner accepted on 2026-12-24 that this work touches files outside the issue's allowed paths and passes 600 changed lines.
- Tests make no live GitHub call. Extend existing test files; add none.
- In the task text, "the retired source" means an `approvers_source` whose repository is `IronbellyOrg/IronClaude` (compared ignoring case) and whose branch is exactly `integration`. "Roles only" means a loaded config with neither a local `approvers_file` nor an `approvers_source`. Paths given without a folder are under `src/superclaude/cli/issue_watch/`.
Start sha: 285e3509382c4cf47d9efa4d50481ef2e0d83761
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 6db4f5741..987ea9316 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -682,14 +682,11 @@ def advance_command(
 def _static_approver_ids(config: cycle.Config) -> frozenset[int]:
     """The config's static approver ids; read-only (issue 900).
 
-    File mode reads and checks the local file. Source mode reads the list from the
-    trusted branch with one call and may use the saved copy inside its window; it
-    saves nothing, so the state directory is never touched.
+    ``cycle.load_approvers`` covers all three shapes: file mode reads and checks the
+    local file, source mode reads the list from the trusted branch with one call (or
+    the saved copy inside its window), and a roles-only config has no ids. Nothing is
+    saved, so the state directory is never touched.
     """
-    if config.approvers_source is None:
-        return cycle.validate_approvers(
-            config.approvers_file, allow_empty=config.approver_roles
-        )
     return cycle.load_approvers(
         config,
         _make_runner(),
diff --git a/src/superclaude/cli/issue_watch/cli.py b/src/superclaude/cli/issue_watch/cli.py
index b7fb92842..b126489e6 100644
--- a/src/superclaude/cli/issue_watch/cli.py
+++ b/src/superclaude/cli/issue_watch/cli.py
@@ -334,18 +334,19 @@ def check_config_command(roles: bool, config_path: Path) -> None:
     """Validate the configuration, worktree and approvers list; write nothing.
 
     Reads the roster from GitHub only with --roles or when approver_roles is on. A
-    config with approvers_source always reads the list from GitHub once (one call),
-    and says which commit it read and whether the saved copy stood in for it.
+    config with approvers_source and approver_roles off reads the list from GitHub
+    once (one call), and says which commit it read and whether the saved copy stood
+    in for it. With roles on the retired source is ignored, and a note says so.
     """
     config = _load_config(config_path)
     source = config.approvers_source
     try:
         static_ids = cycle.validate_setup(config)
-        if source is None:
+        if config.approvers_file is not None:
             mtime, _ = cycle.approvers_summary(
                 config.approvers_file, allow_empty=config.approver_roles
             )
-        else:
+        elif source is not None:
             got = cycle.load_approvers(
                 config,
                 _make_runner(),
@@ -358,9 +359,11 @@ def check_config_command(roles: bool, config_path: Path) -> None:
         _config_exit(exc)
     click.echo("configuration is valid")
     click.echo(f"state_dir: {config.state_dir}")
-    if source is None:
+    if config.retired_source_ignored:
+        click.echo("note: approvers_source ignored (retired IronClaude list)")
+    if config.approvers_file is not None:
         click.echo(f"approvers_file mtime: {mtime}")
-    else:
+    elif source is not None:
         click.echo(f"approvers_source: {source.repo}@{source.branch}:{source.path}")
         click.echo(f"approvers_commit: {got.commit}")
         origin = "fresh" if got.origin == "fresh" else f"stale ({got.age_s}s)"
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index d4b5bc41b..c063dc230 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -54,6 +54,8 @@ NETWORK_FS_TYPES = frozenset(
 SCHEMA_VERSION = 1
 ALLOWED_ORGS = ("IronbellyOrg", "IronbellyGroup")
 """The only repository owners the watcher serves (owner, 2026-12-24); compared ignoring case."""
+RETIRED_SOURCE_BRANCH = "integration"
+"""The one branch of the retired IronClaude approver lists (issue 1715)."""
 DEFAULT_TRIGGER_LABEL = "issue-watch:trigger"
 DEFAULT_APPROVAL_LABEL = predicates.APPROVAL_FIELD_LABEL
 """The approval is the ``Approved`` issue field, seen as this pseudo label (R35)."""
@@ -124,7 +126,7 @@ class Config:
     owner_account_id: int | None
     worktree: Path
     approvers_file: Path | None
-    """The local approvers file; None in source mode (exactly one of the two is set)."""
+    """The local approvers file; None in source mode and on a roles-only config."""
     state_dir: Path
     approval_excluded_ids: frozenset[int] = frozenset()
     """Account ids whose approval never counts (R33); empty by default."""
@@ -137,6 +139,13 @@ class Config:
     (``approver_roles`` must be on); an explicit ``false`` in the config opts out."""
     approvers_source: ApproversSource | None = None
     """The approvers list on a repo branch (issue 900); None in file mode."""
+    retired_source_ignored: bool = False
+    """True when a config still names the retired IronClaude list but roles are on."""
+
+    @property
+    def roles_only(self) -> bool:
+        """No approver list at all: only the maintain and admin role holders approve."""
+        return self.approvers_file is None and self.approvers_source is None
 
 
 def _invalid(detail: str) -> ConfigError:
@@ -343,16 +352,20 @@ def load_config(path: str | os.PathLike[str]) -> Config:
         if "approvers_source" in raw
         else None
     )
-    if source is None:
-        if "approvers_file" not in raw:
-            raise _invalid(
-                "approvers_file must be an absolute path, or give approvers_source "
-                "instead (exactly one of the two)"
-            )
-        if not _is_abs_path(raw["approvers_file"]):
-            raise _invalid(
-                "approvers_file must be an absolute path (a ~ is not expanded)"
-            )
+    ignored = False
+    if source is not None:
+        named = (source.repo.lower(), source.branch)
+        if named != (github.REPO.lower(), RETIRED_SOURCE_BRANCH):
+            raise _invalid("approvers_source may only name the retired IronClaude list")
+        if roles == "on":
+            source, ignored = None, True
+    if source is None and "approvers_file" not in raw and roles != "on":
+        raise _invalid(
+            'approvers_file must be an absolute path, or set approver_roles to "on" '
+            "(approvers_source is retired)"
+        )
+    if "approvers_file" in raw and not _is_abs_path(raw["approvers_file"]):
+        raise _invalid("approvers_file must be an absolute path (a ~ is not expanded)")
 
     if "state_dir" in raw:
         if not _is_abs_path(raw["state_dir"]):
@@ -374,13 +387,14 @@ def load_config(path: str | os.PathLike[str]) -> Config:
         project_id=project_id,
         owner_account_id=owner if "owner_account_id" in raw else None,
         worktree=Path(raw["worktree"]),
-        approvers_file=None if source is not None else Path(raw["approvers_file"]),
+        approvers_file=Path(raw["approvers_file"]) if "approvers_file" in raw else None,
         state_dir=state_dir,
         approval_excluded_ids=frozenset(excluded),
         repo=repo,
         approver_roles=roles == "on",
         approval_launch_account_allowed=launch_allowed,
         approvers_source=source,
+        retired_source_ignored=ignored,
     )
 
 
@@ -497,14 +511,15 @@ def approvers_summary(
 def validate_setup(config: Config) -> frozenset[int]:
     """Check the worktree, then the approvers file; return the approver ids.
 
-    In source mode only the worktree is checked here (no call is made): the list is
-    read from GitHub by ``load_approvers`` inside the cycle, so the ids are empty.
+    Without a local file only the worktree is checked here (no call is made): a source
+    list is read from GitHub by ``load_approvers`` inside the cycle and a roles-only
+    config has no list, so the ids are empty.
     """
     if not os.path.isdir(config.worktree):
         raise ConfigError(
             "worktree_invalid", "the worktree is not an existing directory"
         )
-    if config.approvers_source is not None:
+    if config.approvers_file is None:
         return frozenset()
     return validate_approvers(config.approvers_file, allow_empty=config.approver_roles)
 
@@ -527,7 +542,8 @@ class ApproversResult:
     commit: str | None
     """The branch tip commit the list was read at; None for a local file."""
     origin: str
-    """``file`` (a local file), ``fresh`` (read now) or ``stale`` (the saved copy)."""
+    """``file`` (a local file), ``fresh`` (read now), ``stale`` (the saved copy) or
+    ``none`` (a roles-only config)."""
     age_s: int
     """Seconds since the saved copy was fetched; 0 for ``file`` and ``fresh``."""
 
@@ -616,6 +632,7 @@ def load_approvers(
 ) -> ApproversResult:
     """Resolve the static approver ids of ``config`` (issue 900); fail closed.
 
+    A roles-only config gives no ids and makes no call (origin ``none``).
     File mode reads and checks the local file (origin ``file``). Source mode reads
     the list file from the trusted branch with one shared ``gh`` call (the caller
     counts it through ``timeout_for``) and parses it (origin ``fresh``); with
@@ -626,7 +643,8 @@ def load_approvers(
     """
     source = config.approvers_source
     if source is None:
-        assert config.approvers_file is not None  # load_config sets exactly one
+        if config.approvers_file is None:
+            return ApproversResult(frozenset(), None, "none", 0)
         ids = validate_approvers(
             config.approvers_file, allow_empty=config.approver_roles
         )
@@ -663,13 +681,13 @@ def approver_policy(
 ) -> predicates.ApproverPolicy:
     """Build the approver policy for ``config``: the one seam issue 900 changes.
 
-    With ``approvers_source`` the list is one file shared by every host, so it cannot
-    leave out each host's own login the way a generated local file did. The launch
-    accounts are therefore dropped from the list ids here: a host signed in as a
-    listed approver does not approve its own launches (it still can by role, when
-    ``approval_launch_account_allowed`` is not set to false). File mode keeps its hand-listing rule.
+    Without a local file (a source list or a roles-only config) nothing was listed for
+    this host by hand, so the launch accounts are dropped from the list ids: a host
+    signed in as a listed approver does not approve its own launches (it still can by
+    role, when ``approval_launch_account_allowed`` is not set to false). File mode
+    keeps its hand-listing rule.
     """
-    if config.approvers_source is not None:
+    if config.approvers_file is None:
         static_ids = static_ids - launch_ids
     return predicates.ApproverPolicy(
         repo=config.repo,
@@ -678,7 +696,7 @@ def approver_policy(
         launch_ids=launch_ids,
         role_rule="on" if config.approver_roles else "off",
         launch_by_role=config.approval_launch_account_allowed,
-        drop_launch_from_static=config.approvers_source is not None,
+        drop_launch_from_static=config.approvers_file is None,
     )
 
 
diff --git a/src/superclaude/cli/issue_watch/defaults.py b/src/superclaude/cli/issue_watch/defaults.py
index 1fce0c601..1bd6af352 100644
--- a/src/superclaude/cli/issue_watch/defaults.py
+++ b/src/superclaude/cli/issue_watch/defaults.py
@@ -19,14 +19,14 @@ import re
 from dataclasses import dataclass, field
 from pathlib import Path
 
-from .cycle import ALLOWED_ORGS, ConfigError
+from .cycle import ALLOWED_ORGS, RETIRED_SOURCE_BRANCH, ConfigError
 from .github import valid_repo
 from .predicates import APPROVAL_FIELD_NAME, APPROVAL_FIELD_VALUE
 
 DEFAULTS_FILE = "issue-watch-defaults.json"
 DEFAULT_CONFIG_DIR = "~/.config/superclaude"
 
-APPROVERS_BRANCH = "integration"
+APPROVERS_BRANCH = RETIRED_SOURCE_BRANCH
 """The trusted branch of the IronClaude repo that the approvers lists are read from (issue 900)."""
 APPROVERS_DIR = ".github/issue-watch-approvers"
 """The folder of that branch holding one ``<name>.txt`` list per project."""
diff --git a/src/superclaude/cli/issue_watch/predicates.py b/src/superclaude/cli/issue_watch/predicates.py
index 72a33e0fd..f165988a9 100644
--- a/src/superclaude/cli/issue_watch/predicates.py
+++ b/src/superclaude/cli/issue_watch/predicates.py
@@ -245,15 +245,15 @@ class ApproverPolicy:
     role_rule: str = "off"
     launch_by_role: bool = True
     drop_launch_from_static: bool = False
-    """True with ``approvers_source`` (issue 900): the launch accounts never count as
-    static approvers, because the list is shared by every host."""
+    """True without a local approvers file (a source list, issue 900, or roles only):
+    the launch accounts never count as static approvers."""
 
     def with_launch_account(self, account_id: int) -> ApproverPolicy:
         """The policy that also counts ``account_id`` (the account ``gh`` is signed in as).
 
         A verb that reads its own account after the policy was built uses this, so a
-        source-mode config without ``owner_account_id`` still drops the live account
-        from the shared list. Any other policy is returned unchanged: a hand-listed
+        config with no local file and no ``owner_account_id`` still drops the live
+        account from the list ids. Any other policy is returned unchanged: a hand-listed
         launch account keeps its rule (the local file is the owner's own).
         """
         if not self.drop_launch_from_static:
diff --git a/tests/issue_pipeline/test_claim_status.py b/tests/issue_pipeline/test_claim_status.py
index baedc13ac..c45b21540 100644
--- a/tests/issue_pipeline/test_claim_status.py
+++ b/tests/issue_pipeline/test_claim_status.py
@@ -457,6 +457,51 @@ def test_source_mode_with_an_unreadable_list_is_a_closed_refusal(
     assert result.exit_code == 2 and result.output == "refused:approvers_unreadable\n"
 
 
+@pytest.mark.parametrize(
+    ("maintain", "admin", "account", "allowed", "code"),
+    [
+        ((APPROVER_ID,), (), APPROVER_ID + 1, True, 0),  # a maintain holder
+        ((), (), APPROVER_ID, True, 1),  # the launch account with write only
+        ((), (APPROVER_ID,), APPROVER_ID, True, 0),
+        ((), (APPROVER_ID,), APPROVER_ID, False, 1),
+    ],
+)
+def test_roles_only_config_through_the_real_loader(
+    home, monkeypatch, maintain, admin, account, allowed, code
+) -> None:
+    """No list and no owner_account_id: the role lists are the only approvers."""
+    world = make_world(home, approvers_file=None, approver_roles=True).issue(N)
+    world.account_id = account
+    script_roles(
+        world,
+        maintain=[holder(i) for i in maintain],
+        admin=[
+            {**holder(i), "role_name": "admin", "permissions": {"admin": True}}
+            for i in admin
+        ],
+    )
+    cfg = world.config
+    path = home / "roles.json"
+    path.write_text(
+        json.dumps(
+            {
+                "schema_version": 1,
+                "project_id": cfg.project_id,
+                "worktree": str(cfg.worktree),
+                "approver_roles": "on",
+                "approval_launch_account_allowed": allowed,
+                "state_dir": str(cfg.state_dir),
+            }
+        )
+    )
+    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
+    result = CliRunner().invoke(
+        issue_pipeline_group, ["claim-status", str(N), "--config", str(path)]
+    )
+    assert not world.runner.unexpected, world.runner.unexpected
+    assert result.exit_code == code, result.output
+
+
 def test_a_bad_repo_is_refused_before_any_call(monkeypatch) -> None:
     result = CliRunner().invoke(
         issue_pipeline_group, ["claim-status", str(N), "--repo", "a/b/c"]
diff --git a/tests/issue_pipeline/test_stage_status.py b/tests/issue_pipeline/test_stage_status.py
index 8b4984894..070c14ba0 100644
--- a/tests/issue_pipeline/test_stage_status.py
+++ b/tests/issue_pipeline/test_stage_status.py
@@ -837,6 +837,7 @@ def _write_config(tmp_path: Path, **extra: object) -> Path:
     }
     if "approvers_source" in raw:  # source mode: exactly one of the two keys
         del raw["approvers_file"]
+    raw = {k: v for k, v in raw.items() if v is not None}  # None drops a key
     path = tmp_path / "issue-watch.json"
     path.write_text(json.dumps(raw))
     return path
@@ -1223,3 +1224,42 @@ def test_stage_status_with_no_owner_account_id_prints_launch_account_unknown(
     known = ApproverPolicy(REPO, frozenset({APPROVER_ID}), frozenset(), frozenset({1}))
     out = status(world, monkeypatch, plan_dir, policy=known)
     assert out["launch_account"] == "known"
+
+
+# --- a config with no approver list (issue 1715) ----------------------------------
+
+
+@pytest.mark.parametrize(
+    ("admin", "allowed", "approved"),
+    [
+        ((), True, False),  # write access only
+        ((APPROVER_ID,), True, True),
+        ((APPROVER_ID,), False, False),
+    ],
+)
+def test_roles_only_the_launch_account_needs_its_own_role(
+    monkeypatch, tmp_path: Path, admin, allowed, approved
+) -> None:
+    """No list and no owner_account_id: only `gh api user` names the launch account."""
+    config = _write_config(
+        tmp_path,
+        approvers_file=None,
+        approver_roles="on",
+        approval_launch_account_allowed=allowed,
+    )
+    world = _excluded_world(APPROVER_ID)
+    world.host_id = APPROVER_ID
+    world.roles = {"maintain": [], "admin": [_holder(i, "admin") for i in admin]}
+    result = _stage_cli(world, monkeypatch, config)
+    assert result.exit_code == 0, result.output
+    assert json.loads(result.output)["approved"] is approved
+    assert _list_reads(world) == []
+
+
+def test_roles_only_a_maintain_holder_approves(monkeypatch, tmp_path: Path) -> None:
+    config = _write_config(tmp_path, approvers_file=None, approver_roles="on")
+    world = _excluded_world(ROLE_ID)
+    world.roles = {"maintain": [_holder(ROLE_ID)], "admin": []}
+    out = json.loads(_stage_cli(world, monkeypatch, config).output)
+    assert out["approved"] is True
+    assert out["approvals"]["label"]["approver_source"] == "role"
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index f15b6887a..d80e95497 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -3226,3 +3226,24 @@ def test_run_all_says_why_an_owner_is_refused(run_all) -> None:
         "allowed_owners",
     ):
         assert words in line
+
+
+@pytest.mark.parametrize("source", [_DROP, SRC_DICT], ids=["no_list", "ignored"])
+def test_check_config_on_a_roles_only_config(
+    tmp_path, config, config_file, monkeypatch, source
+) -> None:
+    write_config(
+        config_file,
+        config,
+        approvers_file=_DROP,
+        approvers_source=source,
+        approver_roles="on",
+    )
+    runner = _roles_runner(monkeypatch, holders=[12])
+    result = _check(tmp_path, config_file)
+    assert result.exit_code == 0, result.output
+    assert "approvers_file mtime" not in result.output
+    assert "approvers_commit" not in result.output
+    note = "note: approvers_source ignored (retired IronClaude list)"
+    assert (note in result.output.splitlines()) is (source is not _DROP)
+    assert not [a for a, _ in runner.calls if any("object(expr" in x for x in a)]
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index f761f24d2..e3864a04f 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -283,6 +283,47 @@ def test_load_config_source_that_is_not_an_object_is_refused__issue900(tmp_path,
     _expect("config_invalid", "approvers_source", cycle.load_config, path)
 
 
+def test_no_list_with_roles_on_loads_as_roles_only(tmp_path):
+    path = _write_config(tmp_path, drop=("approvers_file",), approver_roles="on")
+    config = cycle.load_config(path)
+    assert config.roles_only and not config.retired_source_ignored
+    assert (config.approvers_file, config.approvers_source) == (None, None)
+
+
+def test_no_list_with_roles_off_is_refused(tmp_path):
+    path = _write_config(tmp_path, drop=("approvers_file",), approver_roles="off")
+    _expect("config_invalid", "approvers_file must be", cycle.load_config, path)
+    _expect("config_invalid", "approvers_source", cycle.load_config, path)
+
+
+@pytest.mark.parametrize("repo", [SOURCE["repo"], "ironbellyorg/ironclaude"])
+def test_the_retired_source_is_ignored_with_roles_on(tmp_path, repo):
+    path = _write_config(
+        tmp_path,
+        drop=("approvers_file",),
+        approvers_source={**SOURCE, "repo": repo},
+        approver_roles="on",
+    )
+    config = cycle.load_config(path)
+    assert config.roles_only and config.retired_source_ignored
+
+
+@pytest.mark.parametrize("roles", ["on", "off"])
+@pytest.mark.parametrize(
+    "change",
+    [{"repo": "IronbellyOrg/Coder"}, {"branch": "master"}, {"branch": "Integration"}],
+)
+def test_any_other_source_is_refused(tmp_path, roles, change):
+    path = _write_config(
+        tmp_path,
+        drop=("approvers_file",),
+        approvers_source={**SOURCE, **change},
+        approver_roles=roles,
+        repo="IronbellyOrg/Coder",  # the watched repository is not IronClaude
+    )
+    _expect("config_invalid", "retired IronClaude list", cycle.load_config, path)
+
+
 def test_load_config_refuses_a_real_approval_label__r35(tmp_path):
     """R35: the approval is the Approved field; a configured label never approves."""
     path = _write_config(tmp_path, labels={"approval": "issue-watch:approved"})
@@ -11300,3 +11341,79 @@ def test_a_reset_tombstone_row_lets_the_issue_launch_again__w13s2(
     assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]  # treated as new
     assert len(deps.launcher.calls) == 1
     assert tmp_state.load().entries[9].state == "launched"
+
+
+# -- roles only and the retired source in a full cycle (issue 1715) ----------------
+
+
+def test_a_cycle_on_the_ignored_source_reads_no_list_and_no_saved_copy(
+    tmp_path, tmp_state, gh_world
+):
+    (tmp_path / "wt").mkdir()
+    path = _write_config(
+        tmp_path,
+        drop=("approvers_file",),
+        enabled=True,
+        approvers_source=SOURCE,
+        approver_roles="on",
+        state_dir=str(tmp_path / "state"),
+    )
+    config = cycle.load_config(path)
+    copy = config.state_dir / cycle.APPROVERS_CACHE_FILE
+    saved = {
+        "schema": 1,
+        "source": SOURCE,
+        "commit": "a" * 40,
+        "fetched_at": format_utc(FIXED_NOW),
+        "text": f"{APPROVER_ID}\n",  # a local edit must add no approver
+    }
+    copy.write_text(json.dumps(saved), encoding="utf-8")
+    copy.chmod(0o600)
+    world = gh_world(config=config, account_id=OWN_ID + 1)
+    _Roles(world)
+    world.issue(9, events=_ev(world))
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert res.exit_code == 0
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
+    assert not [a for a in world.gh_argvs if any("object(expression" in x for x in a)]
+
+
+@pytest.mark.parametrize("dry_run", [False, True])
+def test_a_role_only_approver_is_refused_once_the_role_is_gone(
+    tmp_path, tmp_state, gh_world, dry_run
+):
+    world, roles = _roles_world(
+        gh_world, tmp_path, maintain=[_ROLE_ONLY], approvers_file=None
+    )
+    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
+    res, _ = _run(tmp_path, tmp_state, world, dry_run=dry_run)
+    wanted = (9, "launched")
+    assert res.would_launch == 9 if dry_run else wanted in _decisions(res.lines)
+    roles.maintain = []
+    world.issue(10, events=_ev(world, approver=_ROLE_ONLY))
+    world.clock.advance(60)
+    res, _ = _run(tmp_path, tmp_state, world, dry_run=dry_run)
+    assert (10, "not_approved") in _decisions(res.lines)
+
+
+@pytest.mark.parametrize(
+    ("admin", "allowed", "launched"),
+    [
+        ((), True, False),  # write access only
+        ((OWN_ID,), True, True),
+        ((OWN_ID,), False, False),
+    ],
+)
+def test_the_launch_account_on_a_roles_only_config_needs_its_own_role(
+    tmp_path, tmp_state, gh_world, admin, allowed, launched
+):
+    world, _ = _roles_world(
+        gh_world,
+        tmp_path,
+        admin=admin,
+        approvers_file=None,
+        approval_launch_account_allowed=allowed,
+    )
+    world.issue(9, events=_ev(world, approver=OWN_ID))
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert (res.launched_issue == 9) is launched
diff --git a/tests/issue_watch/test_generate.py b/tests/issue_watch/test_generate.py
index 03f6d690a..b327cfe9c 100644
--- a/tests/issue_watch/test_generate.py
+++ b/tests/issue_watch/test_generate.py
@@ -119,7 +119,8 @@ def test_a_repo_with_one_project_gets_a_valid_disabled_config(tmp_path, base) ->
     assert loaded.enabled is False and loaded.repo == "IronbellyOrg/IronClaude"
     assert raw["approver_roles"] == "on"
     assert loaded.approvers_file is None
-    assert loaded.approvers_source == cycle.ApproversSource(**raw["approvers_source"])
+    # roles are on, so the loader ignores the retired list the file still names
+    assert loaded.approvers_source is None and loaded.retired_source_ignored
     assert [p.name for p in config.parent.iterdir()] == ["IronClaude.json"]
     _no_write_under_home(tmp_path)
 
@@ -329,7 +330,11 @@ def test_two_repos_get_two_different_state_dirs(tmp_path, base) -> None:
     assert b.state_dir == base.state_dir / "issue-watch" / "Coder"
     cfg_a, cfg_b = (cycle.load_config(o.config_path) for o in (a, b))
     assert cfg_a.state_dir != cfg_b.state_dir
-    assert cfg_a.approvers_source.path != cfg_b.approvers_source.path
+    path_a, path_b = (
+        json.loads(o.config_path.read_text())["approvers_source"]["path"]
+        for o in (a, b)
+    )
+    assert path_a != path_b
     assert cfg_b.repo == slug
 
 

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
F1.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
