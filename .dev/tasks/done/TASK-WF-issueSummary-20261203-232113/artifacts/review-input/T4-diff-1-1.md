diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 7ba340597..22cd2831e 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -65,6 +65,7 @@ _TOP_KEYS = frozenset(
         "owner_account_id",
         "worktree",
         "approvers_file",
+        "approvers_source",
         "state_dir",
         "approval_excluded_ids",
         "approver_roles",
@@ -78,6 +79,8 @@ _PROJECT_ID = re.compile(r"PVT_[A-Za-z0-9_-]{1,64}")
 _APPROVER_LINE = re.compile(r"[1-9][0-9]{0,19}")
 _ACCOUNT_ID_MAX = 10**20 - 1
 _APPROVERS_MAX_BYTES = 1024 * 1024
+_SOURCE_KEYS = frozenset({"repo", "branch", "path"})
+_SOURCE_DIR = ".github/issue-watch-approvers/"
 _UTC_TS_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
 _MOUNTINFO = "/proc/self/mountinfo"
 _OCTAL_ESCAPE = re.compile(r"\\(040|011|012|134)")
@@ -98,6 +101,15 @@ class ConfigError(Exception):
         self.detail = detail
 
 
+@dataclass(frozen=True)
+class ApproversSource:
+    """Where the static approvers list lives: a file on a branch of a GitHub repo."""
+
+    repo: str
+    branch: str
+    path: str
+
+
 @dataclass(frozen=True)
 class Config:
     """The validated configuration file (design 4.2)."""
@@ -108,7 +120,8 @@ class Config:
     project_id: str
     owner_account_id: int | None
     worktree: Path
-    approvers_file: Path
+    approvers_file: Path | None
+    """The local approvers file; None in source mode (exactly one of the two is set)."""
     state_dir: Path
     approval_excluded_ids: frozenset[int] = frozenset()
     """Account ids whose approval never counts (R33); empty by default."""
@@ -118,6 +131,8 @@ class Config:
     """True when ``approver_roles`` is ``"on"``: maintain and admin holders approve."""
     approval_launch_account_allowed: bool = False
     """True lets the launch account approve through its role (owner decision 1)."""
+    approvers_source: ApproversSource | None = None
+    """The approvers list on a repo branch (issue 900); None in file mode."""
 
 
 def _invalid(detail: str) -> ConfigError:
@@ -205,6 +220,27 @@ def _default_state_dir() -> Path:
     return Path(base) / "superclaude" / "issue-watch"
 
 
+def _approvers_source(value: object) -> ApproversSource:
+    """Validate the ``approvers_source`` object: exactly ``repo``, ``branch`` and ``path``."""
+    if not isinstance(value, dict) or set(value) != _SOURCE_KEYS:
+        raise _invalid(
+            "approvers_source must be an object with exactly repo, branch, path"
+        )
+    repo, branch, path = value["repo"], value["branch"], value["path"]
+    if not github.valid_repo(repo):
+        raise _invalid("approvers_source.repo must be owner/name")
+    if not github.valid_branch(branch):
+        raise _invalid("approvers_source.branch must be a plain branch name")
+    if not (
+        github.valid_source_path(path)
+        and path.startswith(_SOURCE_DIR)
+        and path.endswith(".txt")
+        and len(path) > len(_SOURCE_DIR) + len(".txt")
+    ):
+        raise _invalid(f"approvers_source.path must be a .txt file under {_SOURCE_DIR}")
+    return ApproversSource(repo, branch, path)
+
+
 def load_config(path: str | os.PathLike[str]) -> Config:
     """Read and validate the JSON configuration file (design 4.2, FR-027).
 
@@ -290,9 +326,27 @@ def load_config(path: str | os.PathLike[str]) -> Config:
     if type(launch_allowed) is not bool:
         raise _invalid("approval_launch_account_allowed must be true or false")
 
-    for key in ("worktree", "approvers_file"):
-        if not _is_abs_path(raw.get(key)):
-            raise _invalid(f"{key} must be an absolute path (a ~ is not expanded)")
+    if not _is_abs_path(raw.get("worktree")):
+        raise _invalid("worktree must be an absolute path (a ~ is not expanded)")
+    if "approvers_file" in raw and "approvers_source" in raw:
+        raise _invalid(
+            "give exactly one of approvers_file and approvers_source, not both"
+        )
+    source = (
+        _approvers_source(raw["approvers_source"])
+        if "approvers_source" in raw
+        else None
+    )
+    if source is None:
+        if "approvers_file" not in raw:
+            raise _invalid(
+                "approvers_file must be an absolute path, or give approvers_source "
+                "instead (exactly one of the two)"
+            )
+        if not _is_abs_path(raw["approvers_file"]):
+            raise _invalid(
+                "approvers_file must be an absolute path (a ~ is not expanded)"
+            )
 
     if "state_dir" in raw:
         if not _is_abs_path(raw["state_dir"]):
@@ -314,12 +368,13 @@ def load_config(path: str | os.PathLike[str]) -> Config:
         project_id=project_id,
         owner_account_id=owner if "owner_account_id" in raw else None,
         worktree=Path(raw["worktree"]),
-        approvers_file=Path(raw["approvers_file"]),
+        approvers_file=None if source is not None else Path(raw["approvers_file"]),
         state_dir=state_dir,
         approval_excluded_ids=frozenset(excluded),
         repo=repo,
         approver_roles=roles == "on",
         approval_launch_account_allowed=launch_allowed,
+        approvers_source=source,
     )
 
 

diff --git a/src/superclaude/cli/issue_watch/github.py b/src/superclaude/cli/issue_watch/github.py
index 97fbfb85e..f51b032d9 100644
--- a/src/superclaude/cli/issue_watch/github.py
+++ b/src/superclaude/cli/issue_watch/github.py
@@ -419,6 +419,24 @@ def _path_arg(path: object) -> str:
     return path
 
 
+def valid_branch(value: object) -> bool:
+    """True for a branch name ``argv_approvers_source`` accepts."""
+    try:
+        _branch_arg(value)
+    except ValueError:
+        return False
+    return True
+
+
+def valid_source_path(value: object) -> bool:
+    """True for a file path ``argv_approvers_source`` accepts."""
+    try:
+        _path_arg(value)
+    except ValueError:
+        return False
+    return True
+
+
 def argv_approvers_source(repo: str, branch: str, path: str) -> list[str]:
     """One request for the blob at ``path`` on ``branch`` and the branch tip commit.
 

diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 5e9962691..7a3b70be9 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -189,6 +189,94 @@ def test_load_config_label_of_50_characters_is_accepted__fr027(tmp_path):
     assert config.trigger_label == "t" * 50
 
 
+# approvers_source (issue 900, Task 4)
+
+SOURCE = {
+    "repo": "IronbellyOrg/IronClaude",
+    "branch": "integration",
+    "path": ".github/issue-watch-approvers/IronClaude.txt",
+}
+
+
+def _source_config(tmp_path: Path, **source) -> Path:
+    return _write_config(
+        tmp_path, drop=("approvers_file",), approvers_source={**SOURCE, **source}
+    )
+
+
+def test_load_config_file_mode_has_no_source__issue900(tmp_path):
+    config = cycle.load_config(_write_config(tmp_path))
+    assert config.approvers_file == tmp_path / "approvers"
+    assert config.approvers_source is None
+
+
+def test_load_config_source_mode_parses_the_fields__issue900(tmp_path):
+    config = cycle.load_config(_source_config(tmp_path))
+    assert config.approvers_file is None
+    assert config.approvers_source == cycle.ApproversSource(
+        "IronbellyOrg/IronClaude",
+        "integration",
+        ".github/issue-watch-approvers/IronClaude.txt",
+    )
+
+
+def test_load_config_both_approvers_keys_are_refused__issue900(tmp_path):
+    path = _write_config(tmp_path, approvers_source=SOURCE)
+    _expect("config_invalid", "exactly one of", cycle.load_config, path)
+
+
+def test_load_config_neither_approvers_key_is_refused__issue900(tmp_path):
+    path = _write_config(tmp_path, drop=("approvers_file",))
+    _expect("config_invalid", "approvers_source", cycle.load_config, path)
+
+
+@pytest.mark.parametrize(
+    ("override", "fragment"),
+    [
+        ({"repo": "not a repo"}, "repo"),
+        ({"repo": 5}, "repo"),
+        ({"branch": "refs/heads/x"}, "branch"),
+        ({"branch": "a..b"}, "branch"),
+        ({"branch": "-x"}, "branch"),
+        ({"branch": "a b"}, "branch"),
+        ({"branch": ""}, "branch"),
+        ({"path": "other/IronClaude.txt"}, "path"),
+        ({"path": ".github/issue-watch-approvers/../x.txt"}, "path"),
+        ({"path": "/.github/issue-watch-approvers/x.txt"}, "path"),
+        ({"path": ".github/issue-watch-approvers/x.md"}, "path"),
+        ({"path": ".github/issue-watch-approvers/.txt"}, "path"),
+        ({"path": 7}, "path"),
+    ],
+)
+def test_load_config_bad_source_value_is_refused__issue900(
+    tmp_path, override, fragment
+):
+    _expect(
+        "config_invalid",
+        fragment,
+        cycle.load_config,
+        _source_config(tmp_path, **override),
+    )
+
+
+@pytest.mark.parametrize("missing", ["repo", "branch", "path"])
+def test_load_config_source_missing_a_subkey_is_refused__issue900(tmp_path, missing):
+    body = {k: v for k, v in SOURCE.items() if k != missing}
+    path = _write_config(tmp_path, drop=("approvers_file",), approvers_source=body)
+    _expect("config_invalid", "exactly repo, branch", cycle.load_config, path)
+
+
+def test_load_config_source_with_an_unknown_subkey_is_refused__issue900(tmp_path):
+    path = _source_config(tmp_path, extra="x")
+    _expect("config_invalid", "exactly repo, branch", cycle.load_config, path)
+
+
+@pytest.mark.parametrize("value", [None, [], "x", 5])
+def test_load_config_source_that_is_not_an_object_is_refused__issue900(tmp_path, value):
+    path = _write_config(tmp_path, drop=("approvers_file",), approvers_source=value)
+    _expect("config_invalid", "approvers_source", cycle.load_config, path)
+
+
 def test_load_config_refuses_a_real_approval_label__r35(tmp_path):
     """R35: the approval is the Approved field; a configured label never approves."""
     path = _write_config(tmp_path, labels={"approval": "issue-watch:approved"})


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
Dependents of Config.approvers_file (now Path | None) that are not in this task's touched files; the plan hands each to a later task (Task 4 body: "Uses of config.approvers_file that must handle None are fixed in Task 6 (validate_setup), Task 8 (check_config_command cli.py, _load_stage_inputs, _load_claim_inputs) and Task 9 (generate.py)"):
- src/superclaude/cli/issue_watch/cycle.py:~460 validate_setup(config) passes config.approvers_file to validate_approvers (Task 6; same file, unchanged here)
- src/superclaude/cli/issue_watch/cli.py:~297 check_config_command passes config.approvers_file to approvers_summary (Task 8)
- src/superclaude/cli/issue_pipeline/cli.py:584 and :837 pass config.approvers_file to cycle.validate_approvers (Task 8)
- src/superclaude/cli/issue_watch/generate.py:230 writes the "approvers_file" key (Task 9)
- tests/issue_watch/conftest.py:412-437 make_config builds cycle.Config(**values) with approvers_file set; unchanged and still passing.
Behaviour: file-mode configs load exactly as before; a source-mode config only loads until Tasks 6 to 8 land.
