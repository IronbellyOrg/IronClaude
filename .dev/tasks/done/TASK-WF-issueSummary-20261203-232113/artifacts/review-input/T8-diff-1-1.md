diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index e5f6de5c1..ba6bd14dc 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -671,8 +671,11 @@ def roster_report(
     """
     owner = config.owner_account_id
     roles_on = config.approver_roles
+    where = (
+        "approvers_source" if config.approvers_source is not None else "approvers_file"
+    )
     lines = [
-        f"approvers_file static_ids: {len(static_ids)}",
+        f"{where} static_ids: {len(static_ids)}",
         f"approver_roles: {'on' if roles_on else 'off'}",
     ]
     if owner is None:

diff --git a/src/superclaude/cli/issue_watch/cli.py b/src/superclaude/cli/issue_watch/cli.py
index 738f28cf9..a7083952b 100644
--- a/src/superclaude/cli/issue_watch/cli.py
+++ b/src/superclaude/cli/issue_watch/cli.py
@@ -84,10 +84,15 @@ def _make_runner() -> Runner:
 
 
 def _config_exit(exc: cycle.ConfigError) -> NoReturn:
-    """Write the stderr audit fallback and a one-line message; exit 2."""
-    audit.stderr_fallback(exc.reason, _EXIT_CONFIG)
+    """Write the stderr audit fallback and a one-line message; exit 2.
+
+    The exit is the reason's own code from the table: 2 for every configuration,
+    worktree, platform and approvers-text refusal, 3 for ``approvers_unreadable``.
+    """
+    code = cycle.exit_for(exc.reason)
+    audit.stderr_fallback(exc.reason, code)
     click.echo(f"issue-watch: {exc.reason}: {exc.detail}", err=True)
-    sys.exit(_EXIT_CONFIG)
+    sys.exit(code)
 
 
 def _load_config(config_path: Path, *, platform: bool = True) -> cycle.Config:
@@ -286,21 +291,40 @@ def slo_command(as_json: bool, config_path: Path) -> None:
 )
 @_config_option
 def check_config_command(roles: bool, config_path: Path) -> None:
-    """Validate the configuration, worktree and approvers file; write nothing.
+    """Validate the configuration, worktree and approvers list; write nothing.
 
-    Reads the roster from GitHub only with --roles or when approver_roles is on.
+    Reads the roster from GitHub only with --roles or when approver_roles is on. A
+    config with approvers_source always reads the list from GitHub once (one call),
+    and says which commit it read and whether the saved copy stood in for it.
     """
     config = _load_config(config_path)
+    source = config.approvers_source
     try:
         static_ids = cycle.validate_setup(config)
-        mtime, _ = cycle.approvers_summary(
-            config.approvers_file, allow_empty=config.approver_roles
-        )
+        if source is None:
+            mtime, _ = cycle.approvers_summary(
+                config.approvers_file, allow_empty=config.approver_roles
+            )
+        else:
+            got = cycle.load_approvers(
+                config,
+                _make_runner(),
+                lambda: cycle.GH_TIMEOUT_S,
+                cycle.SystemClock().now(),
+                write_cache=False,
+            )
+            static_ids = got.ids
     except cycle.ConfigError as exc:
         _config_exit(exc)
     click.echo("configuration is valid")
     click.echo(f"state_dir: {config.state_dir}")
-    click.echo(f"approvers_file mtime: {mtime}")
+    if source is None:
+        click.echo(f"approvers_file mtime: {mtime}")
+    else:
+        click.echo(f"approvers_source: {source.repo}@{source.branch}:{source.path}")
+        click.echo(f"approvers_commit: {got.commit}")
+        origin = "fresh" if got.origin == "fresh" else f"stale ({got.age_s}s)"
+        click.echo(f"approvers_origin: {origin}")
     for line in cycle.roster_report(
         config,
         static_ids,

diff --git a/src/superclaude/cli/issue_watch/first_run.py b/src/superclaude/cli/issue_watch/first_run.py
index 2b5a241cd..d00b435db 100644
--- a/src/superclaude/cli/issue_watch/first_run.py
+++ b/src/superclaude/cli/issue_watch/first_run.py
@@ -232,6 +232,12 @@ def first_run(
         cycle.check_platform()
         config = cycle.load_config(config_path)
         static_ids = cycle.validate_setup(config)
+        if (
+            config.approvers_source is not None
+        ):  # source mode: read the list, save nothing
+            static_ids = cycle.load_approvers(
+                config, runner, lambda: cycle.GH_TIMEOUT_S, now(), write_cache=False
+            ).ids
     except cycle.ConfigError as exc:
         step = Step("config", False, exc.reason)
         steps.append(step)

diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 94c6908b0..aed574cdd 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -567,6 +567,26 @@ def advance_command(
 # --- stage-status: read-only -------------------------------------------------
 
 
+def _static_approver_ids(config: cycle.Config) -> frozenset[int]:
+    """The config's static approver ids; read-only (issue 900).
+
+    File mode reads and checks the local file. Source mode reads the list from the
+    trusted branch with one call and may use the saved copy inside its window; it
+    saves nothing, so the state directory is never touched.
+    """
+    if config.approvers_source is None:
+        return cycle.validate_approvers(
+            config.approvers_file, allow_empty=config.approver_roles
+        )
+    return cycle.load_approvers(
+        config,
+        _make_runner(),
+        _timeout,
+        datetime.now(timezone.utc),
+        write_cache=False,
+    ).ids
+
+
 def _load_stage_inputs(
     config_path: Path,
 ) -> tuple[str, predicates.ApproverPolicy, str]:
@@ -580,9 +600,7 @@ def _load_stage_inputs(
     launch account and the role rule. The role read itself happens in ``_stage_status``.
     """
     config = cycle.load_config(config_path)
-    static_ids = cycle.validate_approvers(
-        config.approvers_file, allow_empty=config.approver_roles
-    )
+    static_ids = _static_approver_ids(config)
     launch_ids = (
         frozenset({config.owner_account_id})
         if config.owner_account_id is not None
@@ -833,9 +851,7 @@ def _load_claim_inputs(config_path: Path) -> tuple[claim_status.ClaimInputs, str
     The store time comes from ``dispatch.json`` through ``FileStore.load``, which never writes.
     """
     config = cycle.load_config(config_path)
-    approvers = cycle.validate_approvers(
-        config.approvers_file, allow_empty=config.approver_roles
-    )
+    approvers = _static_approver_ids(config)
     launch_ids = (
         frozenset({config.owner_account_id})
         if config.owner_account_id is not None

diff --git a/tests/issue_watch/conftest.py b/tests/issue_watch/conftest.py
index 21b83904a..3e4506efa 100644
--- a/tests/issue_watch/conftest.py
+++ b/tests/issue_watch/conftest.py
@@ -395,6 +395,21 @@ def role_reply(
     return result(stdout=body, stderr=stderr, returncode=returncode, argv=argv)
 
 
+def approvers_reply(
+    text: str, commit: str = "c" * 40, argv: tuple[str, ...] = ()
+) -> CommandResult:
+    """A good approvers-list reply (issue 900): the file ``text`` at branch tip ``commit``."""
+    blob = {
+        "text": text,
+        "oid": "d" * 40,
+        "byteSize": len(text.encode("utf-8")),
+        "isBinary": False,
+        "isTruncated": False,
+    }
+    repository = {"object": blob, "ref": {"target": {"oid": commit}}}
+    return result(stdout=json.dumps({"data": {"repository": repository}}), argv=argv)
+
+
 def _stamp(value: object) -> object:
     """A ``datetime`` as the ``...Z`` text gh gives; any other value unchanged."""
     return format_utc(value) if isinstance(value, datetime) else value
@@ -910,19 +925,7 @@ class GhWorld:
         return self._ok(argv, {"topics": [{"name": "orca-cli"}]})
 
     def _approvers_reply(self, argv: tuple[str, ...]) -> CommandResult:
-        text = self.approvers_text
-        blob = {
-            "text": text,
-            "oid": "d" * 40,
-            "byteSize": len(text.encode("utf-8")),
-            "isBinary": False,
-            "isTruncated": False,
-        }
-        repository = {
-            "object": blob,
-            "ref": {"target": {"oid": self.approvers_commit}},
-        }
-        return self._ok(argv, {"data": {"repository": repository}})
+        return approvers_reply(self.approvers_text, self.approvers_commit, argv)
 
     def _discovery_reply(self, argv: tuple[str, ...]) -> CommandResult:
         template = load_fixture("gh_issue_list.json")["payload"][0]

diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index ec2df2cd4..77fe51d6e 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -43,6 +43,7 @@ from .conftest import (
     FailingStore,
     FakeClock,
     FakeRunner,
+    approvers_reply,
     load_fixture,
     make_config,
     make_deps,
@@ -610,6 +611,103 @@ def test_check_config_launch_account_warning_names_its_path__t_cfgcmd(
     assert "warning: approver_is_launch_account (static_list)" not in lines
 
 
+# --- check-config in source mode (issue 900, Task 8) ---
+
+SRC_DICT = {
+    "repo": github.REPO,
+    "branch": "integration",
+    "path": ".github/issue-watch-approvers/IronClaude.txt",
+}
+SRC_COMMIT = "a" * 40
+
+
+def _source_file(tmp_path, config) -> Path:
+    return write_config(
+        tmp_path / "source.json",
+        config,
+        approvers_file=_DROP,
+        approvers_source=SRC_DICT,
+    )
+
+
+def _source_runner(monkeypatch, reply) -> FakeRunner:
+    argv = tuple(github.argv_approvers_source(**SRC_DICT))
+    runner = FakeRunner({argv: reply})
+    monkeypatch.setattr(cli, "_make_runner", lambda: runner)
+    return runner
+
+
+def test_check_config_source_mode_prints_the_source_commit_and_origin__issue900(
+    tmp_path, config, monkeypatch
+):
+    path = _source_file(tmp_path, config)
+    runner = _source_runner(monkeypatch, approvers_reply("# l\n11\n99\n", SRC_COMMIT))
+    result = _check(tmp_path, path)
+    assert result.exit_code == 0, result.output
+    assert result.output == (
+        "configuration is valid\n"
+        f"state_dir: {config.state_dir}\n"
+        f"approvers_source: {github.REPO}@integration:{SRC_DICT['path']}\n"
+        f"approvers_commit: {SRC_COMMIT}\n"
+        "approvers_origin: fresh\n"
+        "approvers_source static_ids: 2\n"
+        "approver_roles: off\n"
+        "launch_account: unknown\n"
+    )
+    assert len(runner.calls) == 1  # the one list read; nothing else, nothing saved
+
+
+def test_check_config_source_mode_says_when_the_saved_copy_stood_in__issue900(
+    tmp_path, config, monkeypatch
+):
+    path = _source_file(tmp_path, config)
+    config.state_dir.mkdir(parents=True)
+    fetched = datetime.now(timezone.utc) - timedelta(seconds=120)
+    copy = config.state_dir / cycle.APPROVERS_CACHE_FILE
+    copy.write_text(
+        json.dumps(
+            {
+                "schema": 1,
+                "commit": SRC_COMMIT,
+                "fetched_at": fetched.strftime("%Y-%m-%dT%H:%M:%SZ"),
+                "text": "11\n",
+            }
+        )
+    )
+    copy.chmod(0o600)
+    _source_runner(monkeypatch, command_result(stderr="boom", returncode=1))
+    result = _check(tmp_path, path)
+    assert result.exit_code == 0, result.output
+    assert re.search(r"^approvers_origin: stale \(12[0-9]s\)$", result.output, re.M)
+    assert f"approvers_commit: {SRC_COMMIT}\n" in result.output
+    assert "approvers_source static_ids: 1\n" in result.output
+
+
+def test_check_config_source_mode_refuses_with_the_reasons_exit__issue900(
+    tmp_path, config, monkeypatch
+):
+    path = _source_file(tmp_path, config)
+    _source_runner(monkeypatch, command_result(stderr="boom", returncode=1))
+    unreadable = _check(tmp_path, path)
+    assert unreadable.exit_code == 3
+    (line,) = fallback_lines(unreadable.output)
+    assert (line["reason"], line["exit"]) == ("approvers_unreadable", 3)
+    _source_runner(monkeypatch, approvers_reply("octocat\n", SRC_COMMIT))
+    invalid = _check(tmp_path, path)
+    assert invalid.exit_code == 2
+    assert_fallback(invalid.output, "approvers_invalid")
+
+
+def test_check_config_file_mode_prints_no_source_lines__issue900(
+    tmp_path, config, config_file
+):
+    result = _check(tmp_path, config_file)
+    assert result.exit_code == 0
+    assert "approvers_source" not in result.output
+    assert "approvers_commit" not in result.output
+    assert "approvers_origin" not in result.output
+
+
 def test_cli_module_prints_only_what_roster_report_returns__t_cfgcmd():
     text = Path(cli.__file__).read_text(encoding="utf-8")
     assert "approvers_file entries" not in text

diff --git a/tests/issue_watch/test_first_run.py b/tests/issue_watch/test_first_run.py
index babde330d..9c5909e7c 100644
--- a/tests/issue_watch/test_first_run.py
+++ b/tests/issue_watch/test_first_run.py
@@ -74,6 +74,8 @@ def _config(tmp_path: Path, *, approvers=(11, 22), worktree=True, **extra) -> Pa
         "state_dir": str(tmp_path / "state" / "issue-watch" / "IronClaude"),
         **extra,
     }
+    if "approvers_source" in raw:  # source mode: exactly one of the two keys
+        del raw["approvers_file"]
     path = tmp_path / "cfg" / "IronClaude.json"
     path.write_text(json.dumps(raw))
     path.chmod(0o600)
@@ -179,6 +181,47 @@ def test_when_every_step_passes_the_config_is_enabled(tmp_path) -> None:
     _no_real_calls(h, tmp_path)
 
 
+SOURCE = {
+    "repo": REPO,
+    "branch": "integration",
+    "path": ".github/issue-watch-approvers/IronClaude.txt",
+}
+
+
+def test_a_source_mode_first_run_passes_step_one_with_a_good_list(tmp_path) -> None:
+    h = Harness(tmp_path, approvers_source=SOURCE)
+    out = h.run()
+    assert out.status == "enabled" and out.enabled and h.enabled()
+    assert [(s.name, s.ok) for s in out.steps] == [(n, True) for n in first_run.STEPS]
+    assert "approvers_source static_ids: 1" in h.report.read_text().splitlines()
+    assert not (h.cfg.state_dir / cycle.APPROVERS_CACHE_FILE).exists()  # nothing saved
+    _no_real_calls(h, tmp_path)
+
+
+@pytest.mark.parametrize(
+    ("text", "failure", "reason"),
+    [
+        ("octocat\n", None, "approvers_invalid"),
+        ("# nobody\n", None, "approvers_invalid"),
+        (None, "failed", "approvers_unreadable"),
+        (None, "timeout", "approvers_unreadable"),
+    ],
+)
+def test_a_source_mode_first_run_fails_step_one_with_the_closed_reason__issue900(
+    tmp_path, text, failure, reason
+) -> None:
+    h = Harness(tmp_path, approvers_source=SOURCE)
+    if text is not None:
+        h.world.approvers_text = text
+    if failure is not None:
+        h.world.fail("approvers", failure, times=None)
+    out = h.run()
+    assert out.status == "failed" and not h.enabled()
+    assert [(s.name, s.ok, s.reason) for s in out.steps] == [("config", False, reason)]
+    assert f"first-run: failed config: {reason}" in out.report
+    assert not (h.cfg.state_dir / "dispatch.json").exists()
+
+
 def test_a_worktree_that_does_not_exist_keeps_the_config_disabled(tmp_path) -> None:
     h = Harness(tmp_path, worktree=False)
     out = h.run()

diff --git a/tests/issue_pipeline/test_stage_status.py b/tests/issue_pipeline/test_stage_status.py
index 20c7be4ce..d109967eb 100644
--- a/tests/issue_pipeline/test_stage_status.py
+++ b/tests/issue_pipeline/test_stage_status.py
@@ -18,7 +18,7 @@ from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
 from superclaude.cli.issue_watch import github as gh
 from superclaude.cli.issue_watch.predicates import ApproverPolicy
 from superclaude.cli.issue_watch.runner import CommandResult
-from tests.issue_watch.conftest import FakeClock
+from tests.issue_watch.conftest import FakeClock, approvers_reply
 
 pytestmark = pytest.mark.skipif(
     shutil.which("jq") is None, reason="jq is needed to run the projections"
@@ -133,6 +133,9 @@ class World:
         # collaborator-list replies by permission: rows (one page), a CommandResult or
         # a callable (argv) -> CommandResult; unset means the call is not scripted.
         self.roles: dict[str, object] = {}
+        # the approvers list file a source-mode config reads (issue 900), or a failure
+        self.approvers_text = f"{APPROVER_ID}\n"
+        self.approvers_failure: CommandResult | None = None
         self._next = 100
 
     def _id(self) -> int:
@@ -238,6 +241,8 @@ class World:
                 "HTTP/2.0 200 OK\ncontent-type: application/json\n\n"
                 + json.dumps(reply)
             )
+        if argv[:3] == ["gh", "api", "graphql"] and "object(expression" in argv[4]:
+            return self.approvers_failure or approvers_reply(self.approvers_text)
         if argv[:3] == ["gh", "api", "graphql"] and "timelineItems" in argv[4]:
             # The Approved field events (R35): none in these tests.
             return ok(
@@ -809,6 +814,8 @@ def _write_config(tmp_path: Path, **extra: object) -> Path:
         "state_dir": str(tmp_path / "state"),
         **extra,
     }
+    if "approvers_source" in raw:  # source mode: exactly one of the two keys
+        del raw["approvers_file"]
     path = tmp_path / "issue-watch.json"
     path.write_text(json.dumps(raw))
     return path
@@ -898,6 +905,50 @@ def test_an_excluded_id_in_the_approvers_file_approves_on_neither_channel(
     assert listed["approved"] is True  # so the refusal above is the exclusion
 
 
+SOURCE = {
+    "repo": REPO,
+    "branch": "integration",
+    "path": ".github/issue-watch-approvers/IronClaude.txt",
+}
+
+
+def _list_reads(world: World) -> list[list[str]]:
+    return [a for a in world.argvs if any("object(expression" in x for x in a)]
+
+
+def test_source_mode_approves_a_listed_account_and_writes_nothing(
+    monkeypatch, tmp_path: Path
+) -> None:
+    config = _write_config(tmp_path, approvers_source=SOURCE)
+    before = sorted(p.name for p in tmp_path.rglob("*"))
+    world = _excluded_world(APPROVER_ID)
+    out = json.loads(_stage_cli(world, monkeypatch, config).output)
+    assert out["approved"] is True
+    assert len(_list_reads(world)) == 1  # one list read
+    assert sorted(p.name for p in tmp_path.rglob("*")) == before
+    assert not (tmp_path / "state").exists()
+
+
+def test_source_mode_refuses_an_unlisted_account(monkeypatch, tmp_path: Path) -> None:
+    config = _write_config(tmp_path, approvers_source=SOURCE)
+    world = _excluded_world(333)  # approved by account 333, not on the list
+    out = json.loads(_stage_cli(world, monkeypatch, config).output)
+    assert out["approved"] is False
+    assert out["approvals"]["comment"]["reason"] == "author-not-allowed"
+    assert not (tmp_path / "state").exists()
+
+
+def test_source_mode_with_an_unreadable_list_is_a_closed_refusal(
+    monkeypatch, tmp_path: Path
+) -> None:
+    config = _write_config(tmp_path, approvers_source=SOURCE)
+    world = _excluded_world(APPROVER_ID)
+    world.approvers_failure = CommandResult(("gh",), 1, "", "boom", False, None, 0.0)
+    result = _stage_cli(world, monkeypatch, config)
+    assert result.exit_code == 2 and result.output == "refused:approvers_unreadable\n"
+    assert not (tmp_path / "state").exists()
+
+
 def test_a_repo_that_differs_from_the_configs_is_refused_before_any_call(
     monkeypatch, tmp_path: Path
 ) -> None:

diff --git a/tests/issue_pipeline/test_claim_status.py b/tests/issue_pipeline/test_claim_status.py
index f12cea8eb..80359ca50 100644
--- a/tests/issue_pipeline/test_claim_status.py
+++ b/tests/issue_pipeline/test_claim_status.py
@@ -13,8 +13,8 @@ from click.testing import CliRunner
 from superclaude.cli.issue_pipeline import claim_status
 from superclaude.cli.issue_pipeline import cli as cli_mod
 from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
+from superclaude.cli.issue_watch import cycle, record
 from superclaude.cli.issue_watch import github as gh
-from superclaude.cli.issue_watch import record
 from superclaude.cli.issue_watch.predicates import APPROVAL_FIELD_LABEL, ApproverPolicy
 from tests.issue_watch.conftest import (
     APPROVER_ID,
@@ -377,6 +377,74 @@ def test_a_repo_that_differs_from_the_configs_is_refused_before_any_call(
     assert len(world.runner.calls) == calls
 
 
+# --- source mode: the list is read from the trusted branch (issue 900, Task 8) -------
+
+
+SOURCE = cycle.ApproversSource(
+    gh.REPO, "integration", ".github/issue-watch-approvers/IronClaude.txt"
+)
+
+
+def run_source_verb(world: GhWorld, monkeypatch, home: Path):
+    """The real loader over a source-mode config file; the list comes from the world."""
+    cfg = world.config
+    path = home / "source.json"
+    path.write_text(
+        json.dumps(
+            {
+                "schema_version": 1,
+                "project_id": cfg.project_id,
+                "worktree": str(cfg.worktree),
+                "approvers_source": {
+                    "repo": SOURCE.repo,
+                    "branch": SOURCE.branch,
+                    "path": SOURCE.path,
+                },
+                "state_dir": str(cfg.state_dir),
+            }
+        )
+    )
+    monkeypatch.setattr(cli_mod, "_make_runner", lambda: world.runner)
+    before = sorted(p.name for p in home.rglob("*"))
+    result = CliRunner().invoke(
+        issue_pipeline_group, ["claim-status", str(N), "--config", str(path)]
+    )
+    assert not world.runner.unexpected, world.runner.unexpected
+    assert sorted(p.name for p in home.rglob("*")) == before  # nothing was written
+    assert not (cfg.state_dir / cycle.APPROVERS_CACHE_FILE).exists()
+    return result
+
+
+def test_source_mode_accepts_an_approval_from_a_listed_account(
+    home, monkeypatch
+) -> None:
+    world = make_world(home, approvers_file=None, approvers_source=SOURCE).issue(N)
+    result = run_source_verb(world, monkeypatch, home)
+    assert result.exit_code == 0, result.output
+    assert fields(result.output)["approval"] == "accepted"
+    lists = [a for a in world.gh_argvs if any("object(expression" in x for x in a)]
+    assert len(lists) == 1  # one list read
+
+
+def test_source_mode_refuses_an_approval_from_an_unlisted_account(
+    home, monkeypatch
+) -> None:
+    world = make_world(home, approvers_file=None, approvers_source=SOURCE).issue(N)
+    world.approvers_text = f"# somebody else\n{APPROVER_ID + 1}\n"
+    result = run_source_verb(world, monkeypatch, home)
+    assert result.exit_code == 1, result.output
+    assert fields(result.output)["approval"] == "not_approved"
+
+
+def test_source_mode_with_an_unreadable_list_is_a_closed_refusal(
+    home, monkeypatch
+) -> None:
+    world = make_world(home, approvers_file=None, approvers_source=SOURCE).issue(N)
+    world.fail("approvers", "failed", times=None)
+    result = run_source_verb(world, monkeypatch, home)
+    assert result.exit_code == 2 and result.output == "refused:approvers_unreadable\n"
+
+
 def test_a_bad_repo_is_refused_before_any_call(monkeypatch) -> None:
     result = CliRunner().invoke(
         issue_pipeline_group, ["claim-status", str(N), "--repo", "a/b/c"]


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
Dependents of the changed code that are not in this task's touched files (all callers keep their meaning; the full tests/issue_watch and tests/issue_pipeline run is in ./artifacts/t8-checks.log):
- cli._config_exit is called at cli.py lines 105 (_load_config), 318 (check-config) and 594 and 602 (run-all). Every reason those callers pass (config_invalid, approvers_invalid, platform_unsupported, worktree_invalid) has exit 2 in audit.REASON_TABLE, so cycle.exit_for gives the same code 2 as the old fixed _EXIT_CONFIG; only the new approvers_unreadable gives 3.
- cycle.roster_report is called from cli.check_config_command and first_run.first_run only; its first line changes only when the config has approvers_source.
- cycle.validate_setup callers (cycle._Cycle.run, first_run, cli.check_config_command) are unchanged in file mode.
- issue_pipeline/cli.py: _load_stage_inputs and _load_claim_inputs keep their signature (tests monkeypatch them with one argument) and now call _static_approver_ids, which makes the runner itself only in source mode. stage-status and claim-status callers are unchanged.
- tests/issue_watch/conftest.py: the new approvers_reply helper and the GhWorld approvers entry (Task 7) are reused by the new tests.
