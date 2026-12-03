27d79f777eb187e8788276ec9c65e516d5edefe8
Review one task for spec compliance.

Task brief: ## Task 11: Add `cycle.roster_report` and the `check-config --roles` flag with the report lines

Depends on: Task 1, Task 2, Task 5

Edit `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/cli.py` and `tests/issue_watch/test_cli.py`. Source sections: 3.2 (check-config), DD-9, DD-12, FR-005, FR-017, FR-022, FR-023, INV-007, INV-011, part 3 (R2-01, R2-06, R3-02); T-CFGCMD.

- `cycle.roster_report(config, static_ids, runner, timeout_for, *, read: bool) -> list[str]` is the one owner of every operator line and returns them; it writes nothing. `cli.py` may import `cycle` but not `github` or `predicates` (module boundary rule), so all GitHub and predicate work happens inside `cycle.py`.
- With `read` false it returns `approvers_file static_ids: <n>`, `approver_roles: off|on`, the launch-account warning (`warning: approver_is_launch_account (static_list)` when the launch account is in the file and not excluded, `(role_opt_in)` when `approval_launch_account_allowed` is true) and `launch_account: unknown` when `owner_account_id` is unset, and makes no GitHub call.
- With `read` true it builds the read policy from `approver_policy(...)` with the role rule forced to `on` through `dataclasses.replace` (the configuration is not changed, so `--roles` works while the key is off), takes `launch_ids` from `owner_account_id` only, builds the snapshot with `github.approver_snapshot(..., github.bounded_timeout_for(timeout_for, clock.now, github.ROLE_READ_TOTAL_S), ...)` (`clock` is a `cycle.SystemClock()`, the one `status_command` builds at about line 204, injectable for tests), and adds one of `approver_roles_read: readable (<n> holders)`, `approver_roles_read: unreadable (<kind>)`, `approver_roles_read: token cannot list`; `approvers_file_ids_without_role: <count>` followed by one `approvers_file_id_without_role: <id>` line per static id that holds no current role (`approvers_file_ids_without_role: unknown` plus the read kind when the roster is unreadable, never a count of 0); the transition report `approver_gains_authority: <id>` and `approver_loses_authority: <id>` lines with the two counts, or `transition: incomplete` with the read kind when the read failed. The transition sets come from the one membership function: build a snapshot with the rule `off` and one with the rule `on` over the same role ids and call `predicates.verdict` for every id in the static list plus the role holders; an id that is allowed only under `on` gains, one allowed only under `off` loses. No set arithmetic of static ids and exclusions is written in `cycle.py`.
- It also adds `warning: no_approver_evidence` when the static list is empty and the roster is unreadable or yields no holder after exclusions and the launch-account rule; `warning: approver_roles_on_unreadable` when the key is `on` and the report is not `readable`; and `warning: owner_account_id_unset` when the key is `on` and `owner_account_id` is unset.
- `check_config_command` (about lines 223-247 of `cli.py`) gains `--roles` (flag, default off). It builds its runner with `_make_runner()` (about lines 79-81), reads the roster when the flag is given or `config.approver_roles` is true (otherwise it makes no GitHub call), and prints only what `roster_report` returns, in place of its own `approvers_file entries: <n>` line and inline launch-account test. It uses `cycle.validate_setup` and `cycle.approvers_summary(..., allow_empty=config.approver_roles)` so a comment-only file passes with the rule on. Exit code stays 0 for a valid config whatever the read says. Rename any local variable named `approvers` in these paths to `static_ids`.

Acceptance criteria (AC ids added by the orchestrator, in source order):
T11.AC1: A legacy file {11, 99} with role set {11}: with `--roles` the output has `approvers_file_ids_without_role: 1` and `approvers_file_id_without_role: 99`; with an unreadable roster it has `approvers_file_ids_without_role: unknown` and the kind.
T11.AC2: File {11, 99}, roster {11, 12, 13}, excluded {13}: the output has `approver_gains_authority: 12` and no line for 13 or 99; with an unreadable roster it prints `transition: incomplete`.
T11.AC3: The key absent plus `--roles` reads the roster (the `FakeRunner` records the two `collaborators` calls) and the configuration object is unchanged.
T11.AC4: A comment-only file with `approver_roles: "on"` and a readable roster exits 0 and prints `approvers_file static_ids: 0`; the same file with the key absent exits with `approvers_invalid` as today; an empty file with the key `on` and an unreadable roster prints `warning: no_approver_evidence`.
T11.AC5: Without `--roles` and with the key absent `check-config` makes no `gh` call (a `FakeRunner` with an empty script records none). The line pinned at `tests/issue_watch/test_cli.py:373` is updated to the new wording.
T11.AC6: A plain HTTP 403 on the list read prints `approver_roles_read: token cannot list` and the exit code is 0.
T11.AC7: `grep` finds no `approvers_file entries` text and no launch-account warning text in `src/superclaude/cli/issue_watch/cli.py` other than the printing of what `roster_report` returns.
Global constraints: ## Constraints

- The owner decisions in part 1 of the source are binding over everything in parts 2 and 3. Launch account: no (denied through its role by default; hand-listing in the approvers file or the optional key `approval_launch_account_allowed` are the opt-ins). Land 753 before issue 900: yes. Read roles once per cycle and once per verb run: yes. Keep the approvers file as an extra allow-list beside the role rule: yes (the stricter rule is follow-up issue 1138, not built here). Re-check stored plan approvals at release: NO, so FR-021, `release.py`, the `release-worker` options, the reason `approval-actor-not-allowed` and test T-REL are out of scope and no task may touch `src/superclaude/cli/issue_pipeline/release.py`. An approvers file with no ids is valid when `approver_roles` is `on`: yes. No follow-up issue is filed for the accepted gap of that answer 5.
- Part 3 of the source (revision 1) records why the first plan failed its review and wins over parts 1 and 2 where they differ, except for the owner decisions. This plan implements each of its five blocking fixes: the closed role-read kind table (Task 5), the header path for the wait (Tasks 4 and 5), the FR-024 verb keys (Tasks 7 and 8), the invalid-id parity rows (Tasks 6 and 14) and the roster warning on `status` (Task 10).
- No task makes a live GitHub call with a real token. The one read-only collaborator listing was run on 2026-12-03 with the owner's go (`.dev/issues/753/owner-decisions.md`, "Second answers"). Its result: the list read works with the host's `gh` credential (gate U-3 confirmed for that credential only); each row has `id`, `type`, `role_name` and a `permissions` hash with `admin`, `maintain`, `pull`, `push`, `triage` (U-2 observed once on one organization repository); the `permission=maintain` read also returned the admin (U-1: "maintain and above" observed once, so both reads stay); the core rate limit is 5000 per hour (U-7). Still UNVERIFIED: a personal repository (U-4), large rosters (U-8, U-9), the per-user endpoint (U-5), propagation delay (U-6) and gate U-10, whether `gh api --include` combined with `--jq` prints the header block before the filtered body. Every test uses `FakeRunner` scripts from `tests/issue_watch/conftest.py` and fixtures under `tests/issue_watch/fixtures/_assumed_shape/`.
- The import-graph test `tests/issue_watch/test_module_boundaries.py` must pass unchanged: `predicates.py` imports no sibling module, `github.py` imports only `runner` and `predicates`, and no new module is created in `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/`.
- With `approver_roles` absent or `"off"` the watcher and the verbs give today's answers, with exactly these additions: the Implement re-arm check now honours `approval_excluded_ids` (FR-004), decision lines carry the detail keys, `status` gains one key, and verb outputs gain additive keys. No new file, cache or state key holds role data (NFR-006); the existing first-run report and the audit log may carry the lines `roster_report` returns and closed words, and nothing else is stored.
- Every task leaves `uv run pytest tests/issue_watch tests/issue_pipeline -q` and `make lint` passing. Use UV for every Python command. Do not edit anything under `.claude/`.
- The watcher cycle class is `_Cycle` in `src/superclaude/cli/issue_watch/cycle.py` (the design text says `Cycle`); `_Cand` is a plain dataclass there. Line numbers below were read at design time and can drift by a few lines: locate by symbol name.
- Requirement ids (FR, AC, NFR, INV, U) are those of the merged requirements named in the source. Closed word sets used by several tasks: verdict reason `allowed`, `invalid_actor`, `excluded`, `launch_account`, `roles_unreadable`, `not_member`; verdict source `role`, `static`, `none`; role state `off`, `ok`, `unreadable`, `rate_limited`; role read kind `rate_limited`, `incomplete`, `non_json`, `gh_timeout`, `budget_exhausted`, `auth_failed`, `failed`, `cannot_list`; role rule `off`, `on`.
Start sha: 27d79f777eb187e8788276ec9c65e516d5edefe8
Diff against the start snapshot: (reviewed tree e6ead350d8a771d976f0d00e4b6636324c9cf7b6; touched files: src/superclaude/cli/issue_watch/cli.py, src/superclaude/cli/issue_watch/cycle.py, tests/issue_watch/test_cli.py)
diff --git a/src/superclaude/cli/issue_watch/cli.py b/src/superclaude/cli/issue_watch/cli.py
index 34523a742..72f6bea7b 100644
--- a/src/superclaude/cli/issue_watch/cli.py
+++ b/src/superclaude/cli/issue_watch/cli.py
@@ -227,30 +227,37 @@ def status_command(as_json: bool, config_path: Path) -> None:
 
 
 @issue_watch_group.command("check-config")
+@click.option(
+    "--roles",
+    "roles",
+    is_flag=True,
+    help="Read the repository roster and report who gains or loses authority.",
+)
 @_config_option
-def check_config_command(config_path: Path) -> None:
-    """Validate the configuration, worktree and approvers file; write nothing."""
+def check_config_command(roles: bool, config_path: Path) -> None:
+    """Validate the configuration, worktree and approvers file; write nothing.
+
+    Reads the roster from GitHub only with --roles or when approver_roles is on.
+    """
     config = _load_config(config_path)
     try:
-        cycle.validate_setup(config)
-        mtime, count = cycle.approvers_summary(config.approvers_file)
+        static_ids = cycle.validate_setup(config)
+        mtime, _ = cycle.approvers_summary(
+            config.approvers_file, allow_empty=config.approver_roles
+        )
     except cycle.ConfigError as exc:
         _config_exit(exc)
     click.echo("configuration is valid")
     click.echo(f"state_dir: {config.state_dir}")
     click.echo(f"approvers_file mtime: {mtime}")
-    click.echo(f"approvers_file entries: {count}")
-    # The launch account is also an approver: its own approval would count (R33).
-    # Setting approval_excluded_ids in the configuration excludes it.
-    try:
-        approvers = cycle.validate_approvers(config.approvers_file)
-    except cycle.ConfigError as exc:
-        _config_exit(exc)
-    if (
-        config.owner_account_id in approvers
-        and config.owner_account_id not in config.approval_excluded_ids
+    for line in cycle.roster_report(
+        config,
+        static_ids,
+        _make_runner(),
+        lambda: cycle.GH_TIMEOUT_S,
+        read=roles or config.approver_roles,
     ):
-        click.echo("warning: approver_is_launch_account")
+        click.echo(line)
 
 
 @issue_watch_group.command("init-state")
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index bc5abf561..d8dcc5588 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -439,6 +439,107 @@ def approver_policy(
     )
 
 
+def roster_report(
+    config: Config,
+    static_ids: frozenset[int],
+    runner: Runner,
+    timeout_for: Callable[[], float | None],
+    *,
+    read: bool,
+    clock: Clock | None = None,
+) -> list[str]:
+    """Return every operator line about the approvers; the one owner of them (DD-9).
+
+    Writes nothing. ``read`` False makes no GitHub call. ``read`` True reads the
+    role holders once with the role rule forced ``on`` (the configuration is not
+    changed), so ``--roles`` works while the key is off. Only ids and closed words
+    appear (NFR-005).
+    """
+    owner = config.owner_account_id
+    roles_on = config.approver_roles
+    lines = [
+        f"approvers_file static_ids: {len(static_ids)}",
+        f"approver_roles: {'on' if roles_on else 'off'}",
+    ]
+    if owner is None:
+        lines.append("launch_account: unknown")
+    elif owner not in config.approval_excluded_ids:
+        if owner in static_ids:
+            lines.append("warning: approver_is_launch_account (static_list)")
+        if config.approval_launch_account_allowed:
+            lines.append("warning: approver_is_launch_account (role_opt_in)")
+    warnings: list[str] = []
+    if roles_on and owner is None:
+        warnings.append("warning: owner_account_id_unset")
+    if read:
+        lines.extend(
+            _roster_read_lines(config, static_ids, runner, timeout_for, clock, warnings)
+        )
+    return lines + warnings
+
+
+def _roster_read_lines(
+    config: Config,
+    static_ids: frozenset[int],
+    runner: Runner,
+    timeout_for: Callable[[], float | None],
+    clock: Clock | None,
+    warnings: list[str],
+) -> list[str]:
+    """The lines of one role read; appends its warnings to ``warnings``."""
+    clock = clock or SystemClock()
+    owner = config.owner_account_id
+    launch_ids = frozenset() if owner is None else frozenset({owner})
+    policy = replace(
+        approver_policy(config, static_ids, launch_ids=launch_ids), role_rule="on"
+    )
+    snap = github.approver_snapshot(
+        policy,
+        runner,
+        github.bounded_timeout_for(timeout_for, clock.now, github.ROLE_READ_TOTAL_S),
+        now=clock.now(),
+    )
+    readable = snap.role_state == "ok"
+    kind = snap.role_read_kind
+    holders = snap.role_ids or frozenset()
+    lines: list[str] = []
+    if readable:
+        lines.append(f"approver_roles_read: readable ({len(holders)} holders)")
+        missing = sorted(i for i in static_ids if i not in holders)
+        lines.append(f"approvers_file_ids_without_role: {len(missing)}")
+        lines.extend(f"approvers_file_id_without_role: {i}" for i in missing)
+        # Gains and losses come from the one membership function: the same role
+        # ids judged once with the rule off and once with it on.
+        off = replace(snap, policy=replace(policy, role_rule="off"))
+        gains: list[int] = []
+        loses: list[int] = []
+        for i in sorted(static_ids | holders):
+            before = predicates.verdict(off, i).allowed
+            after = predicates.verdict(snap, i).allowed
+            if after and not before:
+                gains.append(i)
+            elif before and not after:
+                loses.append(i)
+        lines.append(f"approver_gains_authority_count: {len(gains)}")
+        lines.extend(f"approver_gains_authority: {i}" for i in gains)
+        lines.append(f"approver_loses_authority_count: {len(loses)}")
+        lines.extend(f"approver_loses_authority: {i}" for i in loses)
+    else:
+        if kind == "cannot_list":
+            lines.append("approver_roles_read: token cannot list")
+        else:
+            lines.append(f"approver_roles_read: unreadable ({kind})")
+        lines.append(f"approvers_file_ids_without_role: unknown ({kind})")
+        lines.append(f"transition: incomplete ({kind})")
+    if not static_ids and (
+        not readable or not any(predicates.verdict(snap, i).allowed for i in holders)
+    ):
+        warnings.append("warning: no_approver_evidence")
+    if config.approver_roles and not readable:
+        warnings.append("warning: approver_roles_on_unreadable")
+    return lines
+
+
 class Clock(Protocol):
     """Wall and monotonic time; every time read in a cycle goes through it."""
 
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index 98ead3ac2..9b351017d 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -30,7 +30,7 @@ from pathlib import Path
 import pytest
 from click.testing import CliRunner
 
-from superclaude.cli.issue_watch import audit, cli, cycle, launch, record
+from superclaude.cli.issue_watch import audit, cli, cycle, github, launch, record
 from superclaude.cli.issue_watch import runner as runner_mod
 from superclaude.cli.issue_watch.cli import issue_watch_group
 from superclaude.cli.issue_watch.record import Entry
@@ -41,8 +41,11 @@ from .conftest import (
     FIXED_NOW,
     FailingStore,
     FakeClock,
+    FakeRunner,
+    load_fixture,
     make_config,
     make_deps,
+    role_reply,
 )
 from .conftest import result as command_result
 
@@ -370,7 +373,9 @@ def test_check_config_prints_the_mtime_and_count_and_writes_nothing(
         "configuration is valid\n"
         f"state_dir: {config.state_dir}\n"
         "approvers_file mtime: 2026-01-02T03:04:05Z\n"
-        "approvers_file entries: 2\n"
+        "approvers_file static_ids: 2\n"
+        "approver_roles: off\n"
+        "launch_account: unknown\n"
     )
     assert "7654321" not in result.output  # nothing else about the file
     assert not config.state_dir.exists()
@@ -384,7 +389,7 @@ def test_check_config_warns_when_an_approver_is_the_launch_account__r33(
     write_config(config_file, config, owner_account_id=1001)
     result = run_readonly(tmp_path, "check-config", "--config", str(config_file))
     assert result.exit_code == 0
-    assert "warning: approver_is_launch_account\n" in result.output
+    assert "warning: approver_is_launch_account (static_list)\n" in result.output
     assert "1001" not in result.output
 
 
@@ -419,6 +424,189 @@ def test_an_unknown_config_key_is_still_rejected_and_the_exclusion_key_is_checke
         assert out.exit_code == 2, bad
 
 
+# --- check-config --roles and cycle.roster_report (issue 753, Task 11) ---
+
+ROLE_HEAD = ["Content-Type: application/json"]
+
+
+def _role_rows(*ids: int) -> list[dict]:
+    return [
+        {"login": f"user-{i}", "id": i, "type": "User", "role_name": "maintain"}
+        for i in ids
+    ]
+
+
+def _roles_runner(monkeypatch, holders=(), failure=None) -> FakeRunner:
+    """Replace ``cli._make_runner`` with a FakeRunner scripting both role lists."""
+    script = {}
+    for permission, ids in (("maintain", holders), ("admin", ())):
+        argv = tuple(github.argv_role_holders(github.REPO, permission, 1))
+        script[argv] = (
+            failure
+            if failure is not None
+            else role_reply(_role_rows(*ids), ROLE_HEAD, argv=argv)
+        )
+    runner = FakeRunner(script)
+    monkeypatch.setattr(cli, "_make_runner", lambda: runner)
+    return runner
+
+
+def _collaborator_calls(runner: FakeRunner) -> list[tuple[str, ...]]:
+    return [a for a, _ in runner.calls if any("collaborators" in x for x in a)]
+
+
+def _check(tmp_path, config_file, *extra):
+    return run_readonly(tmp_path, "check-config", "--config", str(config_file), *extra)
+
+
+def test_check_config_roles_names_a_file_id_without_a_role__t_cfgcmd(
+    tmp_path, config, config_file, monkeypatch
+):
+    config.approvers_file.write_text("11\n99\n", "utf-8")
+    _roles_runner(monkeypatch, holders=[11])
+    result = _check(tmp_path, config_file, "--roles")
+    assert result.exit_code == 0, result.output
+    lines = result.output.splitlines()
+    assert "approver_roles_read: readable (1 holders)" in lines
+    assert "approvers_file_ids_without_role: 1" in lines
+    assert "approvers_file_id_without_role: 99" in lines
+    assert "approvers_file_id_without_role: 11" not in lines
+
+
+def test_check_config_roles_with_an_unreadable_roster_says_unknown__t_cfgcmd(
+    tmp_path, config, config_file, monkeypatch
+):
+    config.approvers_file.write_text("11\n99\n", "utf-8")
+    _roles_runner(monkeypatch, failure=command_result(stderr="boom", returncode=1))
+    result = _check(tmp_path, config_file, "--roles")
+    assert result.exit_code == 0, result.output
+    lines = result.output.splitlines()
+    assert "approver_roles_read: unreadable (failed)" in lines
+    assert "approvers_file_ids_without_role: unknown (failed)" in lines
+    assert "approvers_file_ids_without_role: 0" not in lines
+    assert not any(ln.startswith("approvers_file_id_without_role") for ln in lines)
+
+
+def test_check_config_roles_reports_who_gains_authority__t_cfgcmd(
+    tmp_path, config, config_file, monkeypatch
+):
+    config.approvers_file.write_text("11\n99\n", "utf-8")
+    write_config(config_file, config, approval_excluded_ids=[13])
+    _roles_runner(monkeypatch, holders=[11, 12, 13])
+    result = _check(tmp_path, config_file, "--roles")
+    assert result.exit_code == 0, result.output
+    lines = result.output.splitlines()
+    assert "approver_gains_authority: 12" in lines
+    assert "approver_gains_authority_count: 1" in lines
+    assert "approver_loses_authority_count: 0" in lines
+    for ident in ("13", "99", "11"):
+        assert f"approver_gains_authority: {ident}" not in lines
+        assert f"approver_loses_authority: {ident}" not in lines
+
+
+def test_check_config_roles_with_an_unreadable_roster_has_an_incomplete_transition__t_cfgcmd(
+    tmp_path, config, config_file, monkeypatch
+):
+    config.approvers_file.write_text("11\n99\n", "utf-8")
+    _roles_runner(monkeypatch, failure=command_result(timed_out=True))
+    result = _check(tmp_path, config_file, "--roles")
+    assert result.exit_code == 0, result.output
+    assert "transition: incomplete (gh_timeout)" in result.output.splitlines()
+    assert "approver_gains_authority" not in result.output
+
+
+def test_check_config_roles_reads_while_the_key_is_off_and_keeps_the_config__t_cfgcmd(
+    tmp_path, config, config_file, monkeypatch
+):
+    runner = _roles_runner(monkeypatch, holders=[1001])
+    result = _check(tmp_path, config_file, "--roles")
+    assert result.exit_code == 0, result.output
+    assert "approver_roles: off" in result.output.splitlines()
+    assert len(_collaborator_calls(runner)) == 2  # maintain, then admin
+    # The object the report is built from is not changed by the forced read.
+    before = replace(config)
+    cycle.roster_report(config, frozenset({1001}), runner, lambda: 20.0, read=True)
+    assert config == before
+    assert config.approver_roles is False
+
+
+def test_check_config_without_roles_and_key_absent_makes_no_gh_call__t_cfgcmd(
+    tmp_path, config_file, monkeypatch
+):
+    runner = FakeRunner({})
+    monkeypatch.setattr(cli, "_make_runner", lambda: runner)
+    result = _check(tmp_path, config_file)
+    assert result.exit_code == 0, result.output
+    assert runner.calls == []
+    assert "approver_roles_read" not in result.output
+
+
+def test_check_config_comment_only_file_is_valid_with_the_key_on__t_cfgcmd(
+    tmp_path, config, config_file, monkeypatch
+):
+    config.approvers_file.write_text("# nobody listed\n", "utf-8")
+    write_config(config_file, config, approver_roles="on", owner_account_id=1001)
+    _roles_runner(monkeypatch, holders=[12])
+    result = _check(tmp_path, config_file)
+    assert result.exit_code == 0, result.output
+    assert "approvers_file static_ids: 0" in result.output.splitlines()
+    assert "approver_roles: on" in result.output.splitlines()
+    assert "warning: no_approver_evidence" not in result.output
+    # The same file with the key absent is still invalid.
+    write_config(config_file, config)
+    off = _check(tmp_path, config_file)
+    assert off.exit_code == 2
+    assert_fallback(off.output, "approvers_invalid")
+
+
+def test_check_config_empty_file_with_an_unreadable_roster_warns__t_cfgcmd(
+    tmp_path, config, config_file, monkeypatch
+):
+    config.approvers_file.write_text("# nobody listed\n", "utf-8")
+    write_config(config_file, config, approver_roles="on")
+    _roles_runner(monkeypatch, failure=command_result(stderr="boom", returncode=1))
+    result = _check(tmp_path, config_file)
+    assert result.exit_code == 0, result.output
+    lines = result.output.splitlines()
+    assert "warning: no_approver_evidence" in lines
+    assert "warning: approver_roles_on_unreadable" in lines
+    assert "warning: owner_account_id_unset" in lines
+    assert "launch_account: unknown" in lines
+
+
+def test_check_config_plain_403_on_the_list_is_token_cannot_list__t_cfgcmd(
+    tmp_path, config_file, monkeypatch
+):
+    stderr = load_fixture("gh_stderr_http_403_plain.json")["stderr"]
+    _roles_runner(monkeypatch, failure=command_result(stderr=stderr, returncode=1))
+    result = _check(tmp_path, config_file, "--roles")
+    assert result.exit_code == 0, result.output
+    assert "approver_roles_read: token cannot list" in result.output.splitlines()
+
+
+def test_check_config_launch_account_warning_names_its_path__t_cfgcmd(
+    tmp_path, config, config_file
+):
+    config.approvers_file.write_text("7654321\n", "utf-8")
+    write_config(
+        config_file,
+        config,
+        owner_account_id=1001,
+        approval_launch_account_allowed=True,
+    )
+    result = _check(tmp_path, config_file)
+    assert result.exit_code == 0, result.output
+    lines = result.output.splitlines()
+    assert "warning: approver_is_launch_account (role_opt_in)" in lines
+    assert "warning: approver_is_launch_account (static_list)" not in lines
+
+
+def test_cli_module_prints_only_what_roster_report_returns__t_cfgcmd():
+    text = Path(cli.__file__).read_text(encoding="utf-8")
+    assert "approvers_file entries" not in text
+    assert "approver_is_launch_account" not in text
+
+
 def _bad_config(tmp_path, config, config_file):
     write_config(config_file, config, project_id="not-a-project")
 

Codegraph context: index_state=fresh checked_at=2026-12-03T14:47:32Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-753 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-753
call codegraph only when index_state: fresh, never to widen scope
Q2b: changed behaviour: cycle.py new `roster_report` (no existing callers; Tasks 12 will call it), cli.py `check_config_command` (--roles flag, output now only from roster_report; callers: the CLI entry and tests/issue_watch/test_cli.py, in the touched set). Dependents outside the touched set: tests/issue_watch/test_module_boundaries.py (cli.py must not import github or predicates; run, passing), docs (Task 15).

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
