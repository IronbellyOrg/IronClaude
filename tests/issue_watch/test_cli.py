"""Tests for the ``superclaude issue-watch`` command group, part A.

Covers the group and its registration, the config path (DF-13), ``check-config``,
``once`` and ``status`` (design 4.1, 4.3 and 10.2). Everything runs in process
with Click's ``CliRunner``. ``HOME`` and ``XDG_STATE_HOME`` point into
``tmp_path`` for every test, ``/proc/self/mountinfo`` is replaced by a fixed
text, and ``SubprocessRunner.run`` raises, so no real process can start.

Only ``result.output`` and ``result.exit_code`` are read: with Click 8.1 the
default runner mixes stderr into the output, and Click 8.2 and later returns the
interleaved stdout and stderr in ``output``. The stderr audit fallback is
therefore found as the JSON line in the output.
"""

from __future__ import annotations

import fcntl
import hashlib
import json
import os
import re
import shlex
import shutil
import socket
import stat
import subprocess
import sys
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from superclaude.cli.issue_watch import (
    audit,
    cli,
    cycle,
    dispatch,
    generate,
    github,
    launch,
    notice,
    read_token,
    record,
)
from superclaude.cli.issue_watch import runner as runner_mod
from superclaude.cli.issue_watch.cli import issue_watch_group
from superclaude.cli.issue_watch.predicates import ORCA_ID_PATTERN
from superclaude.cli.issue_watch.record import Entry
from superclaude.cli.main import main

from .conftest import (
    CYCLE_NOW,
    FIXED_NOW,
    OWN_LOGIN,
    T_APPROVED,
    FailingStore,
    FakeClock,
    FakeRunner,
    approvers_reply,
    load_fixture,
    make_config,
    make_deps,
    orca_id_at,
    role_reply,
)
from .conftest import result as command_result

# The real assembly, taken before the autouse fixture below replaces it, so one
# test can run it (Gate C fix C-12).
_REAL_BUILD_DEPS = cli.build_deps

EXPECTED_COMMANDS = [
    "check-config",
    "init-state",
    "once",
    "reset",
    "run-all",
    "slo",
    "status",
]
LOCAL_MOUNTINFO = "1 0 0:1 / / rw - ext4 /dev/sda1 rw\n"
NFS_MOUNTINFO = "1 0 0:1 / / rw - nfs4 server:/export rw\n"
NOW = CYCLE_NOW  # 2026-11-07T13:00:00Z
_DROP = object()

# ==============================================================================
# Helpers and fixtures
# ==============================================================================


@pytest.fixture(autouse=True)
def runner_calls(tmp_path, monkeypatch) -> list[tuple[str, ...]]:
    """Isolate HOME, XDG and mountinfo; make any real subprocess call a failure.

    Returns the list of argvs that reached ``SubprocessRunner.run``; every test
    that runs a command also fails on the ``AssertionError`` the guard raises.
    """
    (tmp_path / "home").mkdir()
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
    monkeypatch.setattr(cycle, "_read_mountinfo", lambda: LOCAL_MOUNTINFO)
    monkeypatch.delenv(read_token.ENV_VAR, raising=False)
    monkeypatch.delenv("GH_TOKEN", raising=False)
    calls: list[tuple[str, ...]] = []

    def refuse(self, argv, timeout, *, cwd=None):
        calls.append(tuple(argv))
        raise AssertionError(f"a real subprocess call was attempted: {argv!r}")

    def no_deps(config):
        raise AssertionError("build_deps was called")

    monkeypatch.setattr(runner_mod.SubprocessRunner, "run", refuse)
    monkeypatch.setattr(cli, "build_deps", no_deps)
    return calls


@pytest.fixture
def config(tmp_path) -> cycle.Config:
    """A valid enabled config whose paths are all inside ``tmp_path``."""
    return make_config(tmp_path)


def _clock_only_deps() -> SimpleNamespace:
    """Stand-in deps for a faked cycle: ``once`` reads only the clock, for its deadline."""
    return SimpleNamespace(clock=FakeClock(FIXED_NOW))


def write_config(path: Path, config: cycle.Config, **over: object) -> Path:
    """Write ``config`` as the JSON file; ``over`` replaces keys, ``_DROP`` removes."""
    raw: dict[str, object] = {
        "schema_version": 1,
        "enabled": config.enabled,
        "project_id": config.project_id,
        "worktree": str(config.worktree),
        "approvers_file": str(config.approvers_file),
        "state_dir": str(config.state_dir),
    }
    raw.update(over)
    raw = {k: v for k, v in raw.items() if v is not _DROP}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(raw), encoding="utf-8")
    return path


@pytest.fixture
def default_config_file(tmp_path, config) -> Path:
    """The config at the default path under the monkeypatched HOME."""
    return write_config(tmp_path / "home/.config/superclaude/issue-watch.json", config)


@pytest.fixture
def config_file(tmp_path, config) -> Path:
    """A valid config file at an explicit path."""
    return write_config(tmp_path / "explicit.json", config)


def run(*args: str):
    """Invoke ``issue-watch <args>``; anything but a clean exit is a failure."""
    result = CliRunner().invoke(issue_watch_group, list(args))
    assert result.exception is None or isinstance(result.exception, SystemExit), repr(
        result.exception
    )
    return result


def snapshot(root: Path) -> dict[str, tuple]:
    """Mode, mtime, size and content hash of every path under ``root``."""
    snap: dict[str, tuple] = {}
    for path in [root, *sorted(root.rglob("*"))]:
        st = path.lstat()
        digest = None
        if stat.S_ISREG(st.st_mode):
            try:
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
            except OSError:
                digest = "unreadable"
        snap[str(path.relative_to(root))] = (
            st.st_mode,
            st.st_mtime_ns,
            st.st_size,
            digest,
        )
    return snap


def run_readonly(tmp_path: Path, *args: str):
    """As ``run``, and fail if any path under ``tmp_path`` changed."""
    before = snapshot(tmp_path)
    result = run(*args)
    assert snapshot(tmp_path) == before
    return result


def fallback_lines(output: str) -> list[dict]:
    """The stderr audit fallback lines (JSON objects) found in ``output``."""
    return [json.loads(ln) for ln in output.splitlines() if ln.startswith("{")]


def assert_fallback(output: str, reason: str) -> None:
    """Exactly one fallback line for ``reason`` with exit 2 and the fixed key set."""
    (line,) = fallback_lines(output)
    assert set(line) == {"kind", "ts", "host", "exit", "reason"}
    assert (line["kind"], line["exit"], line["reason"]) == ("cycle", 2, reason)
    assert any(ln.startswith(f"issue-watch: {reason}: ") for ln in output.splitlines())


def audit_lines(state_dir: Path) -> list[dict]:
    """Every line of ``audit.jsonl``, parsed one by one."""
    path = state_dir / "audit.jsonl"
    if not path.exists():
        return []
    return [json.loads(ln) for ln in path.read_text("utf-8").splitlines()]


def entry(n: int, state: str, updated_at: datetime, **over: object) -> Entry:
    """A valid ``Entry``; ``launches`` 1 needs ``consumed_at`` and ``pending_at``."""
    fields: dict[str, object] = {
        "issue": n,
        "state": state,
        "attempts": 1,
        "launches": 0,
        "operation_id": None,
        "approver_id": 1001,
        "approval_event_id": 2,
        "approved_at": NOW - timedelta(days=2),
        "launch_cwd": None,
        "launch_login": None,
        "launch_account_id": None,
        "consumed_at": None,
        "pending_at": None,
        "created_at": NOW - timedelta(days=2),
        "updated_at": updated_at,
        "lease_expires_at": None,
        "last_reason": None,
    }
    fields.update(over)
    return Entry(**fields)  # type: ignore[arg-type]


def seed_store(
    config: cycle.Config,
    *,
    last_completed: datetime | None = None,
    next_permitted: datetime | None = None,
    entries: tuple[Entry, ...] = (),
    prompts: dict[int, str] | None = None,
) -> record.FileStore:
    """Create the state directory and store, then replace the interesting fields.

    ``prompts`` is written as the kept claim prompts that ``status`` retries use.
    """
    store = record.init_state(config.state_dir, NOW - timedelta(days=3))
    if prompts is not None:
        (config.state_dir / cycle.PROMPTS_FILE).write_text(
            json.dumps({str(n): p for n, p in prompts.items()}), encoding="utf-8"
        )
    store.save(
        replace(
            store.load(),
            last_completed_cycle_at=last_completed,
            next_permitted_at=next_permitted,
            entries={e.issue: e for e in entries},
        )
    )
    return store


def retry_argv(orca: str, n: int, cwd: str, op: str) -> list[str]:
    """The full original 12-element launch argv with the retry flag before --json."""
    return [
        orca,
        "agent",
        "launch",
        "--agent",
        "claude",
        "--worktree",
        f"path:{cwd}",
        "--surface",
        "terminal",
        "--prompt",
        f"/sc:issue --claim {n} --pipeline none --stage research",
        "--retry-launch",
        op,
        "--json",
    ]


def set_path(monkeypatch, tmp_path: Path, *names: str) -> Path:
    """PATH holds only ``tmp_path/bin``, with an executable file per name."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    for name in names:
        exe = bin_dir / name
        exe.write_text("#!/bin/sh\n", encoding="utf-8")
        exe.chmod(0o755)
    monkeypatch.setenv("PATH", str(bin_dir))
    return bin_dir


@pytest.fixture
def fixed_clock(monkeypatch) -> FakeClock:
    """``status`` and the other verbs read time from a clock fixed at ``NOW``."""
    monkeypatch.setattr(cycle, "SystemClock", lambda: FakeClock(NOW))
    return FakeClock(NOW)


# ==============================================================================
# The group (DF-06)
# ==============================================================================


def _listed(output: str) -> list[str]:
    """Command names in a Click ``Commands:`` section (two-space indent only)."""
    section = output.split("Commands:", 1)[1]
    return [
        m.group(1) for ln in section.splitlines() if (m := re.match(r"^  (\S+)", ln))
    ]


def test_the_group_lists_exactly_the_seven_commands__df06():
    result = CliRunner().invoke(main, ["issue-watch", "--help"])
    assert result.exit_code == 0, result.output
    assert sorted(_listed(result.output)) == EXPECTED_COMMANDS
    assert len(_listed(result.output)) == 7
    direct = CliRunner().invoke(issue_watch_group, ["--help"])
    assert direct.exit_code == 0
    assert _listed(direct.output) == _listed(result.output)
    assert sorted(issue_watch_group.commands) == EXPECTED_COMMANDS
    top = CliRunner().invoke(main, ["--help"])
    assert top.exit_code == 0
    assert "issue-watch" in top.output


def test_the_help_examples_keep_one_line_each():
    result = CliRunner().invoke(issue_watch_group, ["--help"])
    lines = [ln.strip() for ln in result.output.splitlines()]
    block = [
        "superclaude issue-watch check-config",
        "superclaude issue-watch init-state",
        "superclaude issue-watch once --dry-run",
        "superclaude issue-watch status --json",
    ]
    at = lines.index(block[0])
    assert lines[at : at + 4] == block


# run-all works on every repo, so it takes --config-dir instead of one --config file.
@pytest.mark.parametrize("verb", [v for v in EXPECTED_COMMANDS if v != "run-all"])
def test_every_command_takes_the_shared_config_option(verb):
    result = CliRunner().invoke(issue_watch_group, [verb, "--help"])
    assert result.exit_code == 0
    assert "--config" in result.output
    assert "~/.config/superclaude/issue-watch.json" in result.output


# ==============================================================================
# The config path (DF-13)
# ==============================================================================


def test_check_config_without_config_reads_the_default_path_under_home__df13(
    tmp_path, default_config_file
):
    result = run("check-config")
    assert result.exit_code == 0, result.output
    assert result.output.startswith("configuration is valid\n")


def test_a_passed_config_with_a_tilde_is_expanded__df13(tmp_path, config):
    write_config(tmp_path / "home/custom.json", config)
    result = run("check-config", "--config", "~/custom.json")
    assert result.exit_code == 0, result.output


def test_a_tilde_inside_the_json_is_not_expanded__df13(tmp_path, config):
    path = write_config(tmp_path / "bad.json", config, worktree="~/worktree")
    result = run("check-config", "--config", str(path))
    assert result.exit_code == 2
    assert_fallback(result.output, "config_invalid")


def test_a_missing_default_config_is_exit_2(tmp_path):
    result = run("check-config")
    assert result.exit_code == 2
    assert_fallback(result.output, "config_invalid")


# ==============================================================================
# check-config
# ==============================================================================


def test_check_config_prints_the_mtime_and_count_and_writes_nothing(
    tmp_path, config, config_file
):
    """AC-17, FR-026: check-config exits 0, prints its summary and writes nothing."""
    config.approvers_file.write_text("7654321\n# a note\n\n1001\n7654321\n", "utf-8")
    stamp = datetime(2026, 1, 2, 3, 4, 5, tzinfo=timezone.utc).timestamp()
    os.utime(config.approvers_file, (stamp, stamp))
    result = run_readonly(tmp_path, "check-config", "--config", str(config_file))
    assert result.exit_code == 0
    assert result.output == (
        "configuration is valid\n"
        f"state_dir: {config.state_dir}\n"
        "approvers_file mtime: 2026-01-02T03:04:05Z\n"
        "approvers_file static_ids: 2\n"
        "approver_roles: off\n"
        "launch_account: unknown\n"
    )
    assert "7654321" not in result.output  # nothing else about the file
    assert not config.state_dir.exists()


def test_check_config_warns_when_an_approver_is_the_launch_account__r33(
    tmp_path, config, config_file
):
    """R33: the warning shows when the approvers file holds the account id."""
    config.approvers_file.write_text("1001\n7654321\n", "utf-8")
    write_config(config_file, config, owner_account_id=1001)
    result = run_readonly(tmp_path, "check-config", "--config", str(config_file))
    assert result.exit_code == 0
    assert "warning: approver_is_launch_account (static_list)\n" in result.output
    assert "1001" not in result.output


def test_check_config_has_no_warning_otherwise__r33(tmp_path, config, config_file):
    config.approvers_file.write_text("7654321\n", "utf-8")
    write_config(config_file, config, owner_account_id=1001)
    quiet = run_readonly(tmp_path, "check-config", "--config", str(config_file))
    assert "approver_is_launch_account" not in quiet.output
    # No account id in the configuration: nothing to compare.
    config.approvers_file.write_text("1001\n", "utf-8")
    write_config(config_file, config)
    unset = run_readonly(tmp_path, "check-config", "--config", str(config_file))
    assert "approver_is_launch_account" not in unset.output
    # Excluded by the owner: no warning either.
    write_config(
        config_file, config, owner_account_id=1001, approval_excluded_ids=[1001]
    )
    excluded = run_readonly(tmp_path, "check-config", "--config", str(config_file))
    assert excluded.exit_code == 0
    assert "approver_is_launch_account" not in excluded.output


def test_an_unknown_config_key_is_still_rejected_and_the_exclusion_key_is_checked__r33(
    tmp_path, config, config_file
):
    write_config(config_file, config, extra_key=1)
    bad_key = run_readonly(tmp_path, "check-config", "--config", str(config_file))
    assert bad_key.exit_code == 2
    for bad in ("1001", [0], ["1001"], [True], [10**21]):
        write_config(config_file, config, approval_excluded_ids=bad)
        out = run_readonly(tmp_path, "check-config", "--config", str(config_file))
        assert out.exit_code == 2, bad


# --- check-config --roles and cycle.roster_report (issue 753, Task 11) ---

ROLE_HEAD = ["Content-Type: application/json"]


def _role_rows(*ids: int) -> list[dict]:
    return [
        {"login": f"user-{i}", "id": i, "type": "User", "role_name": "maintain"}
        for i in ids
    ]


def _roles_runner(monkeypatch, holders=(), failure=None) -> FakeRunner:
    """Replace ``cli._make_runner`` with a FakeRunner scripting both role lists."""
    script = {}
    for permission, ids in (("maintain", holders), ("admin", ())):
        argv = tuple(github.argv_role_holders(github.REPO, permission, 1))
        script[argv] = (
            failure
            if failure is not None
            else role_reply(_role_rows(*ids), ROLE_HEAD, argv=argv)
        )
    runner = FakeRunner(script)
    monkeypatch.setattr(cli, "_make_runner", lambda: runner)
    return runner


def _collaborator_calls(runner: FakeRunner) -> list[tuple[str, ...]]:
    return [a for a, _ in runner.calls if any("collaborators" in x for x in a)]


def _check(tmp_path, config_file, *extra):
    return run_readonly(tmp_path, "check-config", "--config", str(config_file), *extra)


def test_check_config_roles_names_a_file_id_without_a_role__t_cfgcmd(
    tmp_path, config, config_file, monkeypatch
):
    config.approvers_file.write_text("11\n99\n", "utf-8")
    _roles_runner(monkeypatch, holders=[11])
    result = _check(tmp_path, config_file, "--roles")
    assert result.exit_code == 0, result.output
    lines = result.output.splitlines()
    assert "approver_roles_read: readable (1 holders)" in lines
    assert "approvers_file_ids_without_role: 1" in lines
    assert "approvers_file_id_without_role: 99" in lines
    assert "approvers_file_id_without_role: 11" not in lines


def test_check_config_roles_with_an_unreadable_roster_says_unknown__t_cfgcmd(
    tmp_path, config, config_file, monkeypatch
):
    config.approvers_file.write_text("11\n99\n", "utf-8")
    _roles_runner(monkeypatch, failure=command_result(stderr="boom", returncode=1))
    result = _check(tmp_path, config_file, "--roles")
    assert result.exit_code == 0, result.output
    lines = result.output.splitlines()
    assert "approver_roles_read: unreadable (failed)" in lines
    assert "approvers_file_ids_without_role: unknown (failed)" in lines
    assert "approvers_file_ids_without_role: 0" not in lines
    assert not any(ln.startswith("approvers_file_id_without_role") for ln in lines)


def test_check_config_roles_reports_who_gains_authority__t_cfgcmd(
    tmp_path, config, config_file, monkeypatch
):
    config.approvers_file.write_text("11\n99\n", "utf-8")
    write_config(config_file, config, approval_excluded_ids=[13])
    _roles_runner(monkeypatch, holders=[11, 12, 13])
    result = _check(tmp_path, config_file, "--roles")
    assert result.exit_code == 0, result.output
    lines = result.output.splitlines()
    assert "approver_gains_authority: 12" in lines
    assert "approver_gains_authority_count: 1" in lines
    assert "approver_loses_authority_count: 0" in lines
    for ident in ("13", "99", "11"):
        assert f"approver_gains_authority: {ident}" not in lines
        assert f"approver_loses_authority: {ident}" not in lines


def test_check_config_roles_with_an_unreadable_roster_has_an_incomplete_transition__t_cfgcmd(
    tmp_path, config, config_file, monkeypatch
):
    config.approvers_file.write_text("11\n99\n", "utf-8")
    _roles_runner(monkeypatch, failure=command_result(timed_out=True))
    result = _check(tmp_path, config_file, "--roles")
    assert result.exit_code == 0, result.output
    assert "transition: incomplete (gh_timeout)" in result.output.splitlines()
    assert "approver_gains_authority" not in result.output


def test_check_config_roles_reads_while_the_key_is_off_and_keeps_the_config__t_cfgcmd(
    tmp_path, config, config_file, monkeypatch
):
    runner = _roles_runner(monkeypatch, holders=[1001])
    result = _check(tmp_path, config_file, "--roles")
    assert result.exit_code == 0, result.output
    assert "approver_roles: off" in result.output.splitlines()
    assert len(_collaborator_calls(runner)) == 2  # maintain, then admin
    # The object the report is built from is not changed by the forced read.
    before = replace(config)
    cycle.roster_report(config, frozenset({1001}), runner, lambda: 20.0, read=True)
    assert config == before
    assert config.approver_roles is False


def test_check_config_without_roles_and_key_absent_makes_no_gh_call__t_cfgcmd(
    tmp_path, config_file, monkeypatch
):
    runner = FakeRunner({})
    monkeypatch.setattr(cli, "_make_runner", lambda: runner)
    result = _check(tmp_path, config_file)
    assert result.exit_code == 0, result.output
    assert runner.calls == []
    assert "approver_roles_read" not in result.output


def test_check_config_comment_only_file_is_valid_with_the_key_on__t_cfgcmd(
    tmp_path, config, config_file, monkeypatch
):
    config.approvers_file.write_text("# nobody listed\n", "utf-8")
    write_config(config_file, config, approver_roles="on", owner_account_id=1001)
    _roles_runner(monkeypatch, holders=[12])
    result = _check(tmp_path, config_file)
    assert result.exit_code == 0, result.output
    assert "approvers_file static_ids: 0" in result.output.splitlines()
    assert "approver_roles: on" in result.output.splitlines()
    assert "warning: no_approver_evidence" not in result.output
    # The same file with the key absent is still invalid.
    write_config(config_file, config)
    off = _check(tmp_path, config_file)
    assert off.exit_code == 2
    assert_fallback(off.output, "approvers_invalid")


def test_check_config_empty_file_with_an_unreadable_roster_warns__t_cfgcmd(
    tmp_path, config, config_file, monkeypatch
):
    config.approvers_file.write_text("# nobody listed\n", "utf-8")
    write_config(config_file, config, approver_roles="on")
    _roles_runner(monkeypatch, failure=command_result(stderr="boom", returncode=1))
    result = _check(tmp_path, config_file)
    assert result.exit_code == 0, result.output
    lines = result.output.splitlines()
    assert "warning: no_approver_evidence" in lines
    assert "warning: approver_roles_on_unreadable" in lines
    assert "warning: owner_account_id_unset" in lines
    assert "launch_account: unknown" in lines


def test_check_config_plain_403_on_the_list_is_token_cannot_list__t_cfgcmd(
    tmp_path, config_file, monkeypatch
):
    stderr = load_fixture("gh_stderr_http_403_plain.json")["stderr"]
    _roles_runner(monkeypatch, failure=command_result(stderr=stderr, returncode=1))
    result = _check(tmp_path, config_file, "--roles")
    assert result.exit_code == 0, result.output
    assert "approver_roles_read: token cannot list" in result.output.splitlines()


def test_check_config_prints_no_launch_account_opt_in_warning__t_cfgcmd(
    tmp_path, config, config_file
):
    """The launch account approves through its role by default, so that is not a warning."""
    config.approvers_file.write_text("7654321\n", "utf-8")
    for extra in ({}, {"approval_launch_account_allowed": True}):
        write_config(config_file, config, owner_account_id=1001, **extra)
        result = _check(tmp_path, config_file)
        assert result.exit_code == 0, result.output
        assert "approver_is_launch_account" not in result.output


# --- check-config in source mode (issue 900, Task 8) ---

SRC_DICT = {
    "repo": github.REPO,
    "branch": "integration",
    "path": ".github/issue-watch-approvers/IronClaude.txt",
}
SRC_COMMIT = "a" * 40


def _source_file(tmp_path, config) -> Path:
    return write_config(
        tmp_path / "source.json",
        config,
        approvers_file=_DROP,
        approvers_source=SRC_DICT,
    )


def _source_runner(monkeypatch, reply) -> FakeRunner:
    argv = tuple(github.argv_approvers_source(**SRC_DICT))
    runner = FakeRunner({argv: reply})
    monkeypatch.setattr(cli, "_make_runner", lambda: runner)
    return runner


def test_check_config_source_mode_prints_the_source_commit_and_origin__issue900(
    tmp_path, config, monkeypatch
):
    path = _source_file(tmp_path, config)
    runner = _source_runner(monkeypatch, approvers_reply("# l\n11\n99\n", SRC_COMMIT))
    result = _check(tmp_path, path)
    assert result.exit_code == 0, result.output
    assert result.output == (
        "configuration is valid\n"
        f"state_dir: {config.state_dir}\n"
        f"approvers_source: {github.REPO}@integration:{SRC_DICT['path']}\n"
        f"approvers_commit: {SRC_COMMIT}\n"
        "approvers_origin: fresh\n"
        "approvers_source static_ids: 2\n"
        "approver_roles: off\n"
        "launch_account: unknown\n"
    )
    assert len(runner.calls) == 1  # the one list read; nothing else, nothing saved


def test_check_config_source_mode_says_when_the_saved_copy_stood_in__issue900(
    tmp_path, config, monkeypatch
):
    path = _source_file(tmp_path, config)
    config.state_dir.mkdir(parents=True)
    fetched = datetime.now(timezone.utc) - timedelta(seconds=120)
    copy = config.state_dir / cycle.APPROVERS_CACHE_FILE
    copy.write_text(
        json.dumps(
            {
                "schema": 1,
                "source": SRC_DICT,
                "commit": SRC_COMMIT,
                "fetched_at": fetched.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "text": "11\n",
            }
        )
    )
    copy.chmod(0o600)
    _source_runner(monkeypatch, command_result(stderr="boom", returncode=1))
    result = _check(tmp_path, path)
    assert result.exit_code == 0, result.output
    assert re.search(r"^approvers_origin: stale \(12[0-9]s\)$", result.output, re.M)
    assert f"approvers_commit: {SRC_COMMIT}\n" in result.output
    assert "approvers_source static_ids: 1\n" in result.output


def test_check_config_source_mode_refuses_with_the_reasons_exit__issue900(
    tmp_path, config, monkeypatch
):
    path = _source_file(tmp_path, config)
    _source_runner(monkeypatch, command_result(stderr="boom", returncode=1))
    unreadable = _check(tmp_path, path)
    assert unreadable.exit_code == 3
    (line,) = fallback_lines(unreadable.output)
    assert (line["reason"], line["exit"]) == ("approvers_unreadable", 3)
    _source_runner(monkeypatch, approvers_reply("octocat\n", SRC_COMMIT))
    invalid = _check(tmp_path, path)
    assert invalid.exit_code == 2
    assert_fallback(invalid.output, "approvers_invalid")


@pytest.mark.parametrize(
    ("launch_allowed", "gains"), [(True, ["12", "1001"]), (False, ["12"])]
)
def test_check_config_roles_names_who_stops_approving_with_the_old_list(
    tmp_path, config, monkeypatch, launch_allowed, gains
):
    """Role approval drops the retired list, so a listed person without a role loses."""
    path = write_config(
        tmp_path / "source.json",
        config,
        approvers_file=_DROP,
        approvers_source=SRC_DICT,
        approval_excluded_ids=[13],
        owner_account_id=1001,
        approval_launch_account_allowed=launch_allowed,
    )
    runner = _roles_runner(monkeypatch, holders=[11, 12, 1001])
    runner.script[tuple(github.argv_approvers_source(**SRC_DICT))] = approvers_reply(
        "11\n99\n13\n1001\n", SRC_COMMIT
    )
    result = _check(tmp_path, path, "--roles")
    assert result.exit_code == 0, result.output
    lines = result.output.splitlines()
    assert [x for x in lines if x.startswith("approver_loses_authority")] == [
        "approver_loses_authority_count: 1",
        "approver_loses_authority: 99",
    ]
    assert [x for x in lines if x.startswith("approver_gains_authority")] == [
        f"approver_gains_authority_count: {len(gains)}",
        *[f"approver_gains_authority: {ident}" for ident in gains],
    ]


def test_check_config_file_mode_prints_no_source_lines__issue900(
    tmp_path, config, config_file
):
    result = _check(tmp_path, config_file)
    assert result.exit_code == 0
    assert "approvers_source" not in result.output
    assert "approvers_commit" not in result.output
    assert "approvers_origin" not in result.output


def test_cli_module_prints_only_what_roster_report_returns__t_cfgcmd():
    text = Path(cli.__file__).read_text(encoding="utf-8")
    assert "approvers_file entries" not in text
    assert "approver_is_launch_account" not in text


def _bad_config(tmp_path, config, config_file):
    write_config(config_file, config, project_id="not-a-project")


def _bad_line(tmp_path, config, config_file):
    config.approvers_file.write_text("1001\nnot-an-id\n", "utf-8")


def _group_writable(tmp_path, config, config_file):
    config.approvers_file.chmod(0o620)


def _empty_approvers(tmp_path, config, config_file):
    config.approvers_file.write_text("# only a comment\n", "utf-8")


def _missing_approvers(tmp_path, config, config_file):
    config.approvers_file.unlink()


def _missing_worktree(tmp_path, config, config_file):
    config.worktree.rmdir()


@pytest.mark.parametrize(
    ("break_it", "reason"),
    [
        (_bad_config, "config_invalid"),
        (_bad_line, "approvers_invalid"),
        (_group_writable, "approvers_invalid"),
        (_empty_approvers, "approvers_invalid"),
        (_missing_approvers, "approvers_invalid"),
        (_missing_worktree, "worktree_invalid"),
    ],
)
def test_check_config_exits_2_for_an_invalid_setup(
    tmp_path, config, config_file, break_it, reason
):
    break_it(tmp_path, config, config_file)
    result = run_readonly(tmp_path, "check-config", "--config", str(config_file))
    assert result.exit_code == 2
    assert "configuration is valid" not in result.output
    assert_fallback(result.output, reason)


def test_check_config_exits_2_on_an_unsupported_platform(
    tmp_path, config_file, monkeypatch
):
    monkeypatch.setattr(sys, "platform", "darwin")
    result = run_readonly(tmp_path, "check-config", "--config", str(config_file))
    assert result.exit_code == 2
    assert_fallback(result.output, "platform_unsupported")


def test_check_config_exits_2_for_a_deny_listed_filesystem__df52(
    tmp_path, config_file, monkeypatch
):
    monkeypatch.setattr(cycle, "_read_mountinfo", lambda: NFS_MOUNTINFO)
    result = run_readonly(tmp_path, "check-config", "--config", str(config_file))
    assert result.exit_code == 2
    assert_fallback(result.output, "config_invalid")
    assert "network filesystem" in result.output


# ==============================================================================
# once
# ==============================================================================


@pytest.mark.parametrize(
    ("code", "reason"),
    [
        (0, "disabled"),
        (2, "origin_mismatch"),
        (3, "gh_auth_failed"),
        (4, "truncated"),
        (5, "rate_limited"),
        (6, "store_invalid"),
        (7, "launch_unknown"),
        (75, "lock_held"),
    ],
)
def test_once_exits_with_the_exit_code_of_the_cycle(
    config, config_file, monkeypatch, code, reason
):
    """AC-17, FR-026: once exits with the code the cycle returns (section 4)."""
    seen: list[tuple[object, bool]] = []
    built: list[cycle.Config] = []
    sentinel = _clock_only_deps()

    def fake_build(cfg):
        built.append(cfg)
        return sentinel

    def fake_cycle(deps, dry_run, deadline=None):
        seen.append((deps, dry_run))
        return cycle.CycleResult(exit_code=code, reason=reason, cycle_id="0" * 32)

    monkeypatch.setattr(cli, "build_deps", fake_build)
    monkeypatch.setattr(cycle, "run_cycle", fake_cycle)
    result = run("once", "--config", str(config_file))
    assert result.exit_code == code
    assert result.output == f"cycle: {reason}\nexit: {code}\n"
    assert built == [config]
    assert seen == [(sentinel, False)]


def test_once_dry_run_passes_the_flag_and_prints_probe_and_would_launch(
    config_file, monkeypatch
):
    seen: list[bool] = []

    def fake_cycle(deps, dry_run, deadline=None):
        seen.append(dry_run)
        return cycle.CycleResult(
            exit_code=0,
            reason="not_approved",
            cycle_id="0" * 32,
            would_launch=42,
            probe="skipped",
        )

    monkeypatch.setattr(cli, "build_deps", lambda cfg: _clock_only_deps())
    monkeypatch.setattr(cycle, "run_cycle", fake_cycle)
    result = run("once", "--dry-run", "--config", str(config_file))
    assert result.exit_code == 0
    assert result.output == (
        "cycle: not_approved\nexit: 0\nprobe: skipped\nwould_launch: 42\n"
    )
    assert seen == [True]


def test_once_without_dry_run_prints_no_probe_or_would_launch_line(
    config_file, monkeypatch
):
    monkeypatch.setattr(cli, "build_deps", lambda cfg: _clock_only_deps())
    monkeypatch.setattr(
        cycle,
        "run_cycle",
        lambda deps, dry_run, deadline=None: cycle.CycleResult(
            exit_code=0,
            reason="launched",
            cycle_id="0" * 32,
            launched_issue=42,
            would_launch=42,
            probe="skipped",
        ),
    )
    result = run("once", "--config", str(config_file))
    assert result.exit_code == 0
    # a confirmed launch adds one `launched: <n>` line; probe and would_launch stay dry-run only
    assert result.output == "cycle: launched\nexit: 0\nlaunched: 42\n"


def _fake_result(monkeypatch, **fields):
    monkeypatch.setattr(cli, "build_deps", lambda cfg: _clock_only_deps())
    monkeypatch.setattr(
        cycle,
        "run_cycle",
        lambda deps, dry_run, deadline=None: cycle.CycleResult(
            exit_code=fields.pop("exit_code", 0),
            reason=fields.pop("reason", "launched"),
            cycle_id="0" * 32,
            **fields,
        ),
    )


def test_once_prints_launched_after_a_confirmed_launch(config_file, monkeypatch):
    _fake_result(monkeypatch, launched_issue=12)
    result = run("once", "--config", str(config_file))
    lines = result.output.splitlines()
    assert lines.count("launched: 12") == 1
    assert not any(line.startswith("attempted:") for line in lines)


def test_once_prints_attempted_after_an_unknown_outcome(config_file, monkeypatch):
    _fake_result(monkeypatch, exit_code=7, reason="launch_unknown", attempted_issue=12)
    result = run("once", "--config", str(config_file))
    lines = result.output.splitlines()
    assert result.exit_code == 7
    assert lines.count("attempted: 12") == 1
    assert not any(line.startswith("launched:") for line in lines)


def test_once_prints_neither_line_when_nothing_was_launched(config_file, monkeypatch):
    _fake_result(monkeypatch, reason="not_approved")
    result = run("once", "--config", str(config_file))
    assert result.output == "cycle: not_approved\nexit: 0\n"
    _fake_result(monkeypatch, reason="not_approved", would_launch=12, probe="skipped")
    dry = run("once", "--dry-run", "--config", str(config_file))
    assert dry.output == (
        "cycle: not_approved\nexit: 0\nprobe: skipped\nwould_launch: 12\n"
    )


def test_once_on_a_config_error_writes_the_fallback_and_exits_2(
    tmp_path, config, monkeypatch, runner_calls
):
    path = write_config(tmp_path / "bad.json", config, project_id=_DROP)
    monkeypatch.setattr(
        cycle, "run_cycle", lambda *a: pytest.fail("run_cycle must not run")
    )
    result = run("once", "--config", str(path))
    assert result.exit_code == 2
    assert_fallback(result.output, "config_invalid")
    assert runner_calls == []


def test_once_runs_a_real_cycle_over_the_fakes_when_not_enabled(
    tmp_path, tmp_state, monkeypatch
):
    config = make_config(tmp_path, enabled=False)
    path = write_config(tmp_path / "off.json", config)
    deps = make_deps(tmp_path, tmp_state, config=config)
    monkeypatch.setattr(cli, "build_deps", lambda cfg: deps)
    before = (tmp_state.state_dir / "dispatch.json").read_bytes()
    result = run("once", "--config", str(path))
    assert result.exit_code == 0
    assert result.output == "cycle: not_enabled\nexit: 0\n"
    assert deps.runner.calls == []
    assert deps.launcher.calls == []
    assert (tmp_state.state_dir / "dispatch.json").read_bytes() == before
    (line,) = audit_lines(tmp_state.state_dir)
    assert (line["kind"], line["reason"], line["exit"], line["dry_run"]) == (
        "cycle",
        "not_enabled",
        0,
        False,
    )
    assert line["host"] == "test-host"


def test_once_dry_run_runs_a_real_cycle_and_never_launches(
    tmp_path, tmp_state, gh_world, monkeypatch
):
    world = gh_world()
    world.issue(9)
    path = write_config(tmp_path / "on.json", world.config)
    deps = world.deps(tmp_path, tmp_state)
    monkeypatch.setattr(cli, "build_deps", lambda cfg: deps)
    before = (tmp_state.state_dir / "dispatch.json").read_bytes()
    result = run("once", "--dry-run", "--config", str(path))
    assert result.exit_code == 0, result.output
    first, *rest = result.output.splitlines()
    assert first.startswith("cycle: ")
    assert rest == ["exit: 0", "probe: skipped", "would_launch: 9"]
    assert deps.launcher.calls == []
    assert (tmp_state.state_dir / "dispatch.json").read_bytes() == before
    assert audit_lines(tmp_state.state_dir)[-1]["dry_run"] is True


# -- build_deps: the one production assembly of Deps (DF-45, Gate C fix C-12) ------


def test_build_deps_wires_the_real_dependencies_from_the_config(config, monkeypatch):
    seen: list[tuple[list[str], float, str | None]] = []

    def record_run(self, argv, timeout, *, cwd=None):
        seen.append((list(argv), timeout, cwd))
        return command_result(stdout="{}")

    monkeypatch.setattr(runner_mod.SubprocessRunner, "run", record_run)
    deps = _REAL_BUILD_DEPS(config)
    assert deps.config is config
    assert isinstance(deps.runner, runner_mod.SubprocessRunner)
    assert isinstance(deps.store, record.FileStore)
    assert deps.store.state_dir == config.state_dir
    assert isinstance(deps.audit, audit.AuditLog)
    assert deps.audit.state_dir == config.state_dir
    assert deps.audit.path == config.state_dir / "audit.jsonl"
    assert isinstance(deps.clock, cycle.SystemClock)
    assert deps.which is shutil.which
    assert deps.host == socket.gethostname()
    # The launcher is the Orca launcher and runs through a SubprocessRunner, with
    # the worktree as the working directory (the one call that passes cwd).
    assert isinstance(deps.launcher, launch.OrcaLauncher)
    deps.launcher.launch(
        "orca-x",
        config.worktree,
        "/sc:issue --claim 9 --pipeline none --stage research",
        30.0,
    )
    assert seen == [
        (
            launch.launch_argv(
                "orca-x",
                config.worktree,
                "/sc:issue --claim 9 --pipeline none --stage research",
            ),
            30.0,
            str(config.worktree),
        )
    ]
    # The real id maker is wired, and the real launcher sends the id it is given
    # as ``--retry-launch <id>`` (14 elements) in the same worktree.
    assert deps.new_operation_id is launch.new_operation_id
    op_id = deps.new_operation_id(deps.clock.now())
    assert ORCA_ID_PATTERN.fullmatch(op_id)
    seen.clear()
    deps.launcher.launch(
        "orca-x",
        config.worktree,
        "/sc:issue --claim 9 --pipeline none --stage research",
        30.0,
        operation_id=op_id,
    )
    assert seen == [
        (
            launch.retry_argv(
                "orca-x",
                config.worktree,
                "/sc:issue --claim 9 --pipeline none --stage research",
                op_id,
            ),
            30.0,
            str(config.worktree),
        )
    ]
    assert len(seen[0][0]) == 14


# -- once: an unexpected exception (Gate C fix C-3, C-7) ---------------------------


def _once_over(tmp_path, tmp_state, gh_world, monkeypatch, store_error=None):
    """An idle ``once`` whose first (final) save raises ``store_error``."""
    world = gh_world()
    path = write_config(tmp_path / "on.json", world.config)
    deps = world.deps(tmp_path, tmp_state)
    if store_error is not None:
        deps = replace(
            deps, store=FailingStore(tmp_state, fail_saves=(1,), error=store_error)
        )
    monkeypatch.setattr(cli, "build_deps", lambda cfg: deps)
    return path


def test_once_turns_an_unexpected_exception_into_exit_1_and_one_fallback_line(
    tmp_path, tmp_state, gh_world, monkeypatch
):
    secret = "issue title that must never reach the output"  # pragma: allowlist secret
    path = _once_over(tmp_path, tmp_state, gh_world, monkeypatch, RuntimeError(secret))
    before = (tmp_state.state_dir / "dispatch.json").read_bytes()
    result = run("once", "--config", str(path))
    assert result.exit_code == 1
    (fallback,) = fallback_lines(result.output)
    assert set(fallback) == {"kind", "ts", "host", "exit", "reason"}
    assert (fallback["kind"], fallback["exit"], fallback["reason"]) == (
        "cycle",
        1,
        "cycle_crashed",
    )
    assert "issue-watch: cycle_crashed: RuntimeError" in result.output.splitlines()
    assert secret not in result.output  # only the class name is printed
    assert "Traceback" not in result.output
    assert audit_lines(tmp_state.state_dir) == []
    assert (tmp_state.state_dir / "dispatch.json").read_bytes() == before
    with tmp_state.lock():  # the lock was released
        pass


@pytest.mark.parametrize("extra", [(), ("--dry-run",)], ids=["real", "dry_run"])
def test_once_exits_2_on_an_unsupported_platform_and_runs_nothing__design_4_1(
    tmp_path, config_file, monkeypatch, extra
):
    """Design line 69: `once` refuses another platform, as `check-config` does."""
    calls: list[str] = []
    monkeypatch.setattr(sys, "platform", "darwin")
    monkeypatch.setattr(cli, "build_deps", lambda cfg: calls.append("build_deps"))
    monkeypatch.setattr(
        cycle,
        "run_cycle",
        lambda deps, dry_run, deadline=None: calls.append("run_cycle"),
    )
    result = run_readonly(tmp_path, "once", *extra, "--config", str(config_file))
    assert result.exit_code == 2
    assert_fallback(result.output, "platform_unsupported")
    assert calls == []  # no dependency was built and no cycle ran


def test_once_turns_a_build_deps_failure_into_exit_1(
    tmp_path, config_file, monkeypatch
):
    def broken(cfg):
        raise RuntimeError("no hostname")

    monkeypatch.setattr(cli, "build_deps", broken)
    result = run("once", "--config", str(config_file))
    assert result.exit_code == 1
    (fallback,) = fallback_lines(result.output)
    assert (fallback["exit"], fallback["reason"]) == (1, "cycle_crashed")


@pytest.mark.parametrize(
    "error",
    [SystemExit(42), KeyboardInterrupt()],
    ids=["SystemExit", "KeyboardInterrupt"],
)
def test_once_lets_system_exit_and_keyboard_interrupt_through(
    tmp_path, tmp_state, gh_world, monkeypatch, capsys, error
):
    path = _once_over(tmp_path, tmp_state, gh_world, monkeypatch, error)
    with pytest.raises(type(error)) as caught:
        cli.once_command.callback(dry_run=False, config_path=path)
    assert caught.value is error
    assert "cycle_crashed" not in capsys.readouterr().err
    assert audit_lines(tmp_state.state_dir) == []


def test_once_exits_with_the_code_a_system_exit_carries(
    tmp_path, tmp_state, gh_world, monkeypatch
):
    path = _once_over(tmp_path, tmp_state, gh_world, monkeypatch, SystemExit(42))
    result = run("once", "--config", str(path))
    assert result.exit_code == 42
    assert "cycle_crashed" not in result.output


def test_once_prints_exit_6_when_the_final_save_fails(
    tmp_path, tmp_state, gh_world, monkeypatch
):
    path = _once_over(tmp_path, tmp_state, gh_world, monkeypatch, OSError("disk full"))
    result = run("once", "--config", str(path))
    assert result.exit_code == 6
    assert "cycle: state_dir_unwritable" in result.output.splitlines()
    assert "exit: 6" in result.output.splitlines()
    (fallback,) = fallback_lines(result.output)
    assert (fallback["kind"], fallback["exit"], fallback["reason"]) == (
        "cycle",
        6,
        "state_dir_unwritable",
    )
    assert audit_lines(tmp_state.state_dir) == []
    assert tmp_state.load().last_completed_cycle_at is None


# -- once: the notice step after the cycle (issue 775) ----------------------------

_SECRET_775 = "text that must never reach the output"  # pragma: allowlist secret


def _once_with_cancelled(monkeypatch, config_file, *args, advance=0.0, step=None, **f):
    """``once`` over a faked cycle that reports one cancelled approval.

    The faked cycle moves the clock on by ``advance`` seconds and writes nothing
    to the error stream. Returns the result, the keyword sets the faked step got
    and the stand-in deps.
    """
    clock = FakeClock(FIXED_NOW)
    deps = SimpleNamespace(
        clock=clock, host="test-host", store=object(), audit=object(), runner=object()
    )
    calls: list[dict] = []

    def fake_cycle(got, dry_run, deadline=None):
        clock.advance(advance)
        return cycle.CycleResult(
            exit_code=f.get("exit_code", 0),
            reason=f.get("reason", "cycle_complete"),
            cycle_id="0" * 32,
            attempted_issue=f.get("attempted_issue"),
            cancelled_approvals=f.get("cancelled", ((9, 4242),)),
            own_login=OWN_LOGIN,
        )

    def fake_step(**kwargs):
        calls.append(kwargs)
        if step is not None:
            step(kwargs)

    monkeypatch.setattr(cli, "build_deps", lambda cfg: deps)
    monkeypatch.setattr(cycle, "run_cycle", fake_cycle)
    monkeypatch.setattr(notice, "send_due", fake_step)
    return run("once", *args, "--config", str(config_file)), calls, deps


def test_once_dry_run_never_calls_the_notice_step__i775(config_file, monkeypatch):
    result, calls, _ = _once_with_cancelled(monkeypatch, config_file, "--dry-run")
    assert calls == []
    assert (result.exit_code, result.stdout) == (0, "cycle: cycle_complete\nexit: 0\n")
    assert result.stderr == ""


def test_once_calls_the_notice_step_once_and_prints_the_same_output__i775(
    config, config_file, monkeypatch
):
    result, calls, deps = _once_with_cancelled(monkeypatch, config_file)
    assert (result.exit_code, result.stdout) == (0, "cycle: cycle_complete\nexit: 0\n")
    assert result.stderr == ""
    (call,) = calls
    timeout_for = call.pop("timeout_for")
    assert call == {
        "cancelled": ((9, 4242),),
        "own_login": OWN_LOGIN,
        "cycle_id": "0" * 32,
        "host": "test-host",
        "repo": config.repo,
        "state_dir": config.state_dir,
        "store": deps.store,
        "log": deps.audit,
        "runner": deps.runner,
        "clock": deps.clock,
    }
    assert timeout_for() == cycle.GH_TIMEOUT_S
    # a cycle with no cancelled approval never reaches the step
    _, calls, _ = _once_with_cancelled(monkeypatch, config_file, cancelled=())
    assert calls == []


def test_once_with_a_nonzero_cycle_still_calls_the_step_and_keeps_the_code__i775(
    config_file, monkeypatch
):
    result, calls, _ = _once_with_cancelled(
        monkeypatch,
        config_file,
        exit_code=7,
        reason="launch_unknown",
        attempted_issue=12,
    )
    assert len(calls) == 1
    assert result.exit_code == 7
    assert result.stdout == "cycle: launch_unknown\nexit: 7\nattempted: 12\n"
    assert result.stderr == ""


def test_a_raising_notice_step_changes_neither_stdout_nor_the_exit_code__i775(
    config_file, monkeypatch
):
    def boom(kwargs):
        raise RuntimeError(_SECRET_775)

    fields = {"exit_code": 7, "reason": "launch_unknown", "attempted_issue": 12}
    quiet, _, _ = _once_with_cancelled(monkeypatch, config_file, cancelled=(), **fields)
    result, calls, _ = _once_with_cancelled(
        monkeypatch, config_file, step=boom, **fields
    )
    assert len(calls) == 1
    assert (result.exit_code, result.stdout) == (quiet.exit_code, quiet.stdout)
    assert quiet.stderr == ""
    assert result.stderr == "issue-watch: notice_failed: RuntimeError\n"
    assert _SECRET_775 not in result.output
    assert "cycle_crashed" not in result.output
    assert fallback_lines(result.output) == []


@pytest.mark.parametrize(
    ("advance", "expected"), [(0, 20.0), (230, 10.0), (236, None), (240, None)]
)
def test_the_notice_step_gets_what_is_left_of_the_one_240_s_limit__i775(
    config_file, monkeypatch, advance, expected
):
    """The limit starts before the cycle: a limit started after it would give 20 s."""
    got: list[float | None] = []
    _once_with_cancelled(
        monkeypatch,
        config_file,
        advance=advance,
        step=lambda kwargs: got.append(kwargs["timeout_for"]()),
    )
    assert got == [expected]


def _approval_cancelled_world(gh_world):
    """Issue 9, approved, then commented on by another login; the step is served."""
    world = gh_world()
    world.issue(
        9,
        edits={
            "comments": [
                {
                    "id": 5,
                    "author": "other-user",
                    "created_at": T_APPROVED + timedelta(minutes=5),
                    "edited_at": None,
                }
            ]
        },
    )
    return world.serve_notice(9, int(T_APPROVED.timestamp()))


def test_three_real_runs_post_one_notice_and_keep_one_note_row__i775(
    tmp_path, tmp_state, gh_world, monkeypatch
):
    world = _approval_cancelled_world(gh_world)
    event_id = int(T_APPROVED.timestamp())
    path = write_config(tmp_path / "on.json", world.config)
    monkeypatch.setattr(cli, "build_deps", lambda cfg: world.deps(tmp_path, tmp_state))
    for _ in range(3):
        result = run("once", "--config", str(path))
        assert (result.exit_code, result.stdout) == (
            0,
            "cycle: cycle_complete\nexit: 0\n",
        )
        assert result.stderr == ""
        world.clock.advance(300)
    posts = [argv for argv in world.gh_argvs if "POST" in argv]
    assert posts == [tuple(notice.argv_post(9, event_id, repo=world.config.repo))]
    rows = json.loads((tmp_state.state_dir / notice.CANCELLED_FILE).read_text("utf-8"))
    assert list(rows) == ["9"] and rows["9"]["approval_event_id"] == event_id
    assert rows["9"]["noted_at"] != rows["9"]["last_seen"]
    lines = audit_lines(tmp_state.state_dir)
    decisions = [ln["reason"] for ln in lines if ln["kind"] == "decision"]
    assert decisions == ["edited_after_approval"] * 3
    assert [ln["exit"] for ln in lines if ln["kind"] == "cycle"] == [0, 0, 0]
    sent = [ln for ln in lines if ln["reason"] == "notice_sent"]
    assert [(ln["kind"], ln["issue"]) for ln in sent] == [("warning", 9)]


def test_a_real_dry_run_posts_reads_and_notes_nothing__i775(
    tmp_path, tmp_state, gh_world, monkeypatch
):
    world = _approval_cancelled_world(gh_world)
    path = write_config(tmp_path / "on.json", world.config)
    monkeypatch.setattr(cli, "build_deps", lambda cfg: world.deps(tmp_path, tmp_state))
    result = run("once", "--dry-run", "--config", str(path))
    assert result.exit_code == 0
    marker = notice.marker(int(T_APPROVED.timestamp()))
    assert not any("POST" in argv for argv in world.gh_argvs)
    assert not any(marker in part for argv in world.gh_argvs for part in argv)
    assert not (tmp_state.state_dir / notice.CANCELLED_FILE).exists()


# ==============================================================================
# status
# ==============================================================================

_CWD = "/srv/worktree"


def seed_rich_store(config: cycle.Config) -> None:
    """Two unknown, one stale abandoned and one claimed entry; DISABLED present."""
    seed_store(
        config,
        last_completed=NOW - timedelta(seconds=120),
        next_permitted=NOW + timedelta(minutes=10),
        prompts={
            5: "/sc:issue --claim 5 --pipeline none --stage research",
            8: "/sc:issue --claim 8 --pipeline none --stage research",
        },
        entries=(
            entry(
                5,
                "unknown",
                NOW - timedelta(hours=25),
                launches=1,
                consumed_at=NOW - timedelta(hours=25),
                pending_at=NOW - timedelta(hours=25),
                operation_id="op:5.abc",
                launch_cwd=_CWD,
                last_reason="launch_unknown",
            ),
            entry(
                6,
                "abandoned",
                NOW - timedelta(hours=25),
                last_reason="pending_orphan",
            ),
            entry(
                7,
                "claimed",
                NOW - timedelta(minutes=30),
                launches=1,
                consumed_at=NOW - timedelta(hours=1),
                pending_at=NOW - timedelta(hours=1),
                last_reason="claimed",
            ),
            entry(
                8,
                "unknown",
                NOW - timedelta(hours=23),
                launches=1,
                consumed_at=NOW - timedelta(hours=23),
                pending_at=NOW - timedelta(hours=23),
                operation_id="op-8",
                launch_cwd=_CWD,
                last_reason="launch_unknown",
            ),
        ),
    )
    disabled = config.state_dir / "DISABLED"
    disabled.write_text("", encoding="utf-8")
    os.utime(disabled, (FIXED_NOW.timestamp(), FIXED_NOW.timestamp()))


def test_status_json_has_exactly_the_design_fields(
    tmp_path, config, config_file, fixed_clock, monkeypatch, runner_calls
):
    seed_rich_store(config)
    set_path(monkeypatch, tmp_path, "orca-ide")
    result = run_readonly(tmp_path, "status", "--json", "--config", str(config_file))
    assert result.exit_code == 0, result.output
    report = json.loads(result.output)
    assert set(report) == {
        "healthy",
        "last_completed_cycle_age_seconds",
        "disabled_since",
        "next_permitted_at",
        "counts",
        "day_cap_used",
        "stale",
        "blocked",
        "retry",
        "cycle_streak",
        "approver_roles_warning",
        "last_discovery",
        "skip_counts",
    }
    assert report == {
        "healthy": True,
        "last_completed_cycle_age_seconds": 120,
        "disabled_since": "2026-11-07T12:00:00Z",
        "next_permitted_at": "2026-11-07T13:10:00Z",
        "counts": {"abandoned": 1, "claimed": 1, "unknown": 2},
        "day_cap_used": 2,  # entries 7 and 8; entry 5 consumed 25 h ago is outside
        "stale": [
            {
                "issue": 5,
                "state": "unknown",
                "last_reason": "launch_unknown",
                "updated_at": "2026-11-06T12:00:00Z",
            },
            {
                "issue": 6,
                "state": "abandoned",
                "last_reason": "pending_orphan",
                "updated_at": "2026-11-06T12:00:00Z",
            },
        ],
        "blocked": [],
        "retry": [
            {
                "issue": 5,
                "operation_id": "op:5.abc",
                "cwd": _CWD,
                "argv": retry_argv("orca-ide", 5, _CWD, "op:5.abc"),
                "retry_state": "not_possible",
                "retry_at": None,
                "retry_reason": "retry_id_unusable",
            },
            {
                "issue": 8,
                "operation_id": "op-8",
                "cwd": _CWD,
                "argv": retry_argv("orca-ide", 8, _CWD, "op-8"),
                "retry_state": "not_possible",
                "retry_at": None,
                "retry_reason": "retry_id_unusable",
            },
        ],
        "cycle_streak": {  # no audit file in this fixture: the default streak
            "count": 0,
            "alert": False,
            "last_bad_reason": None,
            "window_complete": False,
            "skipped_lines": 0,
            "unknown_exits": 0,
            "evidence": "missing",
        },
        "approver_roles_warning": None,
        "last_discovery": {  # no audit file: null values, never a zero
            "count": None,
            "evidence": "missing",
            "sample": "unknown",
            "warning": None,
        },
        "skip_counts": {"by_reason": None, "evidence": "missing", "ignored_lines": 0},
    }
    assert runner_calls == []


def test_status_lists_a_blocked_entry_and_how_to_clear_it__i999(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    """Issue 999: the list, the count, the warning; ``reset --help`` says the same."""
    started = NOW - timedelta(hours=3)
    seed_store(
        config,
        entries=(
            entry(
                9,
                "abandoned",
                NOW - timedelta(hours=1),
                last_reason="blocked",
                launches=1,
                consumed_at=started,
                pending_at=started,
            ),
        ),
    )
    set_path(monkeypatch, tmp_path, "orca-ide")
    args = ("--config", str(config_file))
    report = json.loads(run_readonly(tmp_path, "status", "--json", *args).output)
    assert report["blocked"] == [{"issue": 9, "updated_at": "2026-11-07T12:00:00Z"}]
    assert report["counts"] == {"abandoned": 1}
    text = run_readonly(tmp_path, "status", *args).output
    assert (
        "blocked: 1\n"
        "  issue 9: marked blocked 2026-11-07T12:00:00Z; the cause is not proven."
        " Confirm that no claim session runs, then reset 9 --forfeit-guarantee\n"
    ) in text
    helped = " ".join(run("reset", "--help").output.split())
    assert "the cause is not proven: confirm that no claim session runs" in helped
    assert "Resetting a blocked entry gives its start back." in helped


def test_status_text_lists_stale_entries_and_the_retry_commands(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    """AC-9, FR-015, FR-021: status lists the full retry argv of an unknown entry."""
    seed_rich_store(config)
    set_path(monkeypatch, tmp_path, "orca-ide")
    result = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert result.exit_code == 0
    assert result.output == (
        "healthy: yes\n"
        "last completed cycle age: 120s\n"
        "disabled since: 2026-11-07T12:00:00Z\n"
        "next permitted at: 2026-11-07T13:10:00Z\n"
        "day cap used: 2\n"
        "bad cycles in a row: 0 [evidence: missing]\n"
        "last discovery: unknown [evidence: missing]\n"
        "skips in audit tail: unknown [evidence: missing]\n"
        "counts: abandoned=1, claimed=1, unknown=2\n"
        "stale: 2\n"
        "  issue 5 unknown launch_unknown updated 2026-11-06T12:00:00Z\n"
        "  issue 6 abandoned pending_orphan updated 2026-11-06T12:00:00Z\n"
        "blocked: 0\n"
        "retry: 2\n"
        f"  issue 5: run from {_CWD}\n"
        "    retry not_possible (retry_id_unusable)\n"
        f"    {shlex.join(retry_argv('orca-ide', 5, _CWD, 'op:5.abc'))}\n"
        + "".join(_REPLAY_SENTENCES)
        + f"  issue 8: run from {_CWD}\n"
        "    retry not_possible (retry_id_unusable)\n"
        f"    {shlex.join(retry_argv('orca-ide', 8, _CWD, 'op-8'))}\n"
        + "".join(_REPLAY_SENTENCES)
    )


def _launched_like(n: int, state: str, reason: str, **over: object) -> Entry:
    """An entry past its launch call that carries an operation id and a cwd."""
    when = NOW - timedelta(minutes=30)
    return entry(
        n,
        state,
        when,
        launches=1,
        consumed_at=when,
        pending_at=when,
        operation_id=f"op-{n}",
        launch_cwd=_CWD,
        last_reason=reason,
        **over,
    )


@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Implement", "Debug"])
@pytest.mark.parametrize("pipeline", [None, "Worktree", "Full", "Full Submit"])
def test_status_retry_command_is_valid_for_each_status_and_pipeline__r23(
    config, status, pipeline
):
    """A retry command carries the kept prompt, whatever Status and Pipeline chose it."""
    prompt = launch.build_claim_prompt(9, status, pipeline)
    seed_store(
        config,
        last_completed=NOW - timedelta(seconds=60),
        prompts={9: prompt},
        entries=(_launched_like(9, "unknown", "launch_unknown"),),
    )
    report = cycle.status_report(record.FileStore(config.state_dir), None, NOW)
    (item,) = report["retry"]
    assert item["argv"][item["argv"].index("--prompt") + 1] == prompt
    assert item["argv"][-3:] == ["--retry-launch", "op-9", "--json"]


@pytest.mark.parametrize("pipeline", ["Worktree", "Full", "Full Submit"])
def test_status_retry_command_is_valid_for_a_ready_claim_without_a_stage__i1057(
    config, pipeline
):
    """Issue 1057: the kept no-stage prompt of a Ready claim gives a retry command."""
    prompt = launch.build_claim_prompt(9, "Ready", pipeline)
    assert " --stage " not in prompt
    seed_store(
        config,
        last_completed=NOW - timedelta(seconds=60),
        prompts={9: prompt},
        entries=(_launched_like(9, "unknown", "launch_unknown"),),
    )
    report = cycle.status_report(record.FileStore(config.state_dir), None, NOW)
    (item,) = report["retry"]
    assert item["argv"][item["argv"].index("--prompt") + 1] == prompt
    assert item["argv"][-3:] == ["--retry-launch", "op-9", "--json"]


@pytest.mark.parametrize(
    "kept",
    [
        pytest.param(None, id="no-file"),
        pytest.param(
            {8: "/sc:issue --claim 8 --pipeline none --stage research"},
            id="other-issue",
        ),
        pytest.param({9: "/sc:issue --claim 9; rm -rf /"}, id="not-a-claim-prompt"),
    ],
)
def test_status_retry_has_no_command_when_no_valid_prompt_is_kept__r23(config, kept):
    """No prompt is guessed: a missing or foreign kept prompt gives ``argv`` None."""
    seed_store(
        config,
        last_completed=NOW - timedelta(seconds=60),
        prompts=kept,
        entries=(_launched_like(9, "unknown", "launch_unknown"),),
    )
    report = cycle.status_report(record.FileStore(config.state_dir), None, NOW)
    (item,) = report["retry"]
    assert item["argv"] is None


def test_status_retry_lists_only_unknown_entries_with_an_id_and_a_cwd__ac9_fr015(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    """AC-9, FR-015: launched, claimed and abandoned entries never get a retry."""
    seed_store(
        config,
        last_completed=NOW - timedelta(seconds=60),
        prompts={8: "/sc:issue --claim 8 --pipeline none --stage research"},
        entries=(
            _launched_like(5, "launched", "launched"),
            _launched_like(6, "claimed", "claimed"),
            _launched_like(7, "abandoned", "claim_not_observed"),
            _launched_like(8, "unknown", "launch_unknown"),
        ),
    )
    set_path(monkeypatch, tmp_path, "orca-ide")
    as_json = run_readonly(tmp_path, "status", "--json", "--config", str(config_file))
    assert as_json.exit_code == 0, as_json.output
    report = json.loads(as_json.output)
    assert report["counts"] == {
        "abandoned": 1,
        "claimed": 1,
        "launched": 1,
        "unknown": 1,
    }
    assert report["retry"] == [
        {
            "issue": 8,
            "operation_id": "op-8",
            "cwd": _CWD,
            "argv": retry_argv("orca-ide", 8, _CWD, "op-8"),
            "retry_state": "not_possible",
            "retry_at": None,
            "retry_reason": "retry_id_unusable",
        }
    ]
    as_text = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert as_text.exit_code == 0, as_text.output
    assert "retry: 1\n" in as_text.output
    assert as_text.output.count("run from") == 1
    for n in (5, 6, 7):
        assert f"issue {n}: run from" not in as_text.output
        assert f"op-{n}" not in as_text.output


# -- W11: retry_state, retry_at, retry_reason (design section 6) ---------------------

_ORCA_ID = orca_id_at(NOW - timedelta(minutes=30))
_PROMPT = "/sc:issue --claim 9 --pipeline none --stage research"


def _retryable(n: int = 9, **over: object) -> Entry:
    """An unknown entry that ``record.retry_due`` accepts."""
    when = NOW - timedelta(minutes=30)
    fields: dict[str, object] = {
        "launches": 1,
        "consumed_at": when,
        "pending_at": when,
        "operation_id": _ORCA_ID,
        "launch_cwd": _CWD,
        "launch_prompt": _PROMPT,
        "last_reason": "launch_unknown",
    }
    fields.update(over)
    return entry(n, "unknown", when, **fields)


def _retry_item(config, *entries: Entry, log=None) -> dict:
    seed_store(config, last_completed=NOW - timedelta(seconds=60), entries=entries)
    report = cycle.status_report(record.FileStore(config.state_dir), log, NOW)
    (item,) = report["retry"]
    return item


def test_status_retry_not_possible_with_gate_closed_keeps_the_argv(config):
    item = _retry_item(config, _retryable())
    assert item["retry_state"] == "not_possible"
    assert item["retry_reason"] == "gate_closed"
    assert item["retry_at"] is None
    assert item["argv"][item["argv"].index("--prompt") + 1] == _PROMPT


def test_status_retry_not_possible_with_a_retry_due_reason(config):
    item = _retry_item(config, _retryable(launch_prompt=None))
    assert item["retry_state"] == "not_possible"
    assert item["retry_reason"] == "retry_no_prompt"
    assert item["retry_at"] is None


def test_status_retry_prompt_comes_from_the_entry_before_the_kept_file(config):
    seed_store(
        config,
        last_completed=NOW - timedelta(seconds=60),
        prompts={9: "/sc:issue --claim 9 --pipeline full --stage plan"},
        entries=(_retryable(),),
    )
    report = cycle.status_report(record.FileStore(config.state_dir), None, NOW)
    (item,) = report["retry"]
    assert item["argv"][item["argv"].index("--prompt") + 1] == _PROMPT


def test_status_retry_closed_has_no_argv_and_reports_its_time_and_reason(config):
    closed_at = NOW - timedelta(minutes=5)
    item = _retry_item(
        config, _retryable(retry_at=closed_at, last_reason="retry_unknown")
    )
    assert item["retry_state"] == "closed"
    assert item["retry_at"] == "2026-11-07T12:55:00Z"
    assert item["retry_reason"] == "retry_unknown"
    assert item["argv"] is None


def test_status_retry_closed_is_closed_even_while_the_gate_is_on(config, monkeypatch):
    monkeypatch.setattr(launch, "AUTO_RETRY_ALLOWED", True)
    item = _retry_item(config, _retryable(retry_at=NOW, last_reason="retry_started"))
    assert item["retry_state"] == "closed"
    assert item["retry_reason"] == "retry_started"
    assert item["argv"] is None


def test_status_retry_pending_with_the_gate_on_has_no_argv(config, monkeypatch):
    monkeypatch.setattr(launch, "AUTO_RETRY_ALLOWED", True)
    item = _retry_item(config, _retryable())
    assert item["retry_state"] == "pending"
    assert item["retry_at"] is None
    assert item["retry_reason"] is None  # no audit tail, no skip reason
    assert item["argv"] is None


def test_status_retry_gate_on_and_too_old_is_not_possible_without_argv(
    config, monkeypatch
):
    monkeypatch.setattr(launch, "AUTO_RETRY_ALLOWED", True)
    item = _retry_item(
        config, _retryable(pending_at=NOW - timedelta(hours=30), consumed_at=NOW)
    )
    assert item["retry_state"] == "not_possible"
    assert item["retry_reason"] == "retry_too_old"
    assert item["argv"] is None


def test_status_retry_pending_reports_the_last_skip_reason_and_writes_nothing(
    config, monkeypatch
):
    monkeypatch.setattr(launch, "AUTO_RETRY_ALLOWED", True)
    seed_store(
        config, last_completed=NOW - timedelta(seconds=60), entries=(_retryable(),)
    )
    log = audit.AuditLog(config.state_dir)
    for reason in ("in_backoff", "day_cap"):
        log.append(
            audit.decision_line(
                ts="2026-11-07T12:00:00Z",
                host="test-host",
                login="owner-login",
                cycle_id="0" * 32,
                dry_run=False,
                reason=reason,
                issue=9,
            )
        )
    before = {p: p.read_bytes() for p in config.state_dir.iterdir() if p.is_file()}
    report = cycle.status_report(record.FileStore(config.state_dir), log, NOW)
    (item,) = report["retry"]
    assert (item["retry_state"], item["retry_reason"]) == ("pending", "day_cap")
    after = {p: p.read_bytes() for p in config.state_dir.iterdir() if p.is_file()}
    assert after == before


def test_status_text_for_a_closed_retry_says_closed_and_to_inspect_first(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    seed_store(
        config,
        last_completed=NOW - timedelta(seconds=60),
        entries=(_retryable(retry_at=NOW, last_reason="retry_started"),),
    )
    set_path(monkeypatch, tmp_path, "orca-ide")
    result = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert result.exit_code == 0, result.output
    assert "retry closed at 2026-11-07T13:00:00Z (retry_started)" in result.output
    assert "inspect the session in Orca first" in result.output
    assert "reset 9 --forfeit-guarantee" in result.output
    assert "only after confirming that no session runs" in result.output
    assert "replayed" not in result.output
    assert "--retry-launch" not in result.output


_REPLAY_SENTENCES = (
    "    run it on the host that launched, as the same user\n",
    "    wait until the first session has settled\n",
    "    check the session list first: an id the host never saw starts a new session\n",
    "    the automatic path's approval and stage re-checks are not applied to a hand"
    " replay\n",
)


def test_status_text_for_a_timed_out_entry_with_a_saved_id_prints_the_replay_sentences(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    """Issue 1062 FR-20: the argv, then each of the four sentences exactly once."""
    seed_store(
        config, last_completed=NOW - timedelta(seconds=60), entries=(_retryable(),)
    )
    set_path(monkeypatch, tmp_path, "orca-ide")
    result = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert result.exit_code == 0, result.output
    argv_line = f"    {shlex.join(retry_argv('orca-ide', 9, _CWD, _ORCA_ID))}\n"
    assert _ORCA_ID in argv_line
    assert "    retry not_possible (gate_closed)\n" in result.output
    assert result.output.count(argv_line) == 1
    for sentence in _REPLAY_SENTENCES:
        assert result.output.count(sentence) == 1
    assert result.output.endswith(argv_line + "".join(_REPLAY_SENTENCES))


def test_status_text_for_an_entry_with_no_argv_prints_no_replay_sentence(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    seed_store(
        config,
        last_completed=NOW - timedelta(seconds=60),
        entries=(_retryable(launch_prompt=None),),
    )
    set_path(monkeypatch, tmp_path, "orca-ide")
    result = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert result.exit_code == 0, result.output
    assert "(no claim prompt was recorded for this launch)" in result.output
    for sentence in _REPLAY_SENTENCES:
        assert sentence.strip() not in result.output


def test_status_text_for_a_closed_entry_prints_no_replay_sentence(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    seed_store(
        config,
        last_completed=NOW - timedelta(seconds=60),
        entries=(_retryable(retry_at=NOW, last_reason="retry_started"),),
    )
    set_path(monkeypatch, tmp_path, "orca-ide")
    result = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert result.exit_code == 0, result.output
    for sentence in _REPLAY_SENTENCES:
        assert sentence.strip() not in result.output


def test_status_json_for_a_timed_out_entry_is_the_report_with_no_sentence(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    """The sentences are text only: ``--json`` is the report, byte for byte."""
    seed_store(
        config, last_completed=NOW - timedelta(seconds=60), entries=(_retryable(),)
    )
    set_path(monkeypatch, tmp_path, "orca-ide")
    result = run_readonly(tmp_path, "status", "--json", "--config", str(config_file))
    assert result.exit_code == 0, result.output
    report = cycle.status_report(
        record.FileStore(config.state_dir), audit.AuditLog(config.state_dir), NOW
    )
    assert result.output == json.dumps(report, indent=2, sort_keys=True) + "\n"
    assert set(report["retry"][0]) == {
        "issue",
        "operation_id",
        "cwd",
        "argv",
        "retry_state",
        "retry_at",
        "retry_reason",
    }
    for sentence in _REPLAY_SENTENCES:
        assert sentence.strip() not in result.output


@pytest.mark.parametrize(("age", "code"), [(100, 0), (900, 0), (901, 1), (1000, 1)])
def test_status_exit_code_follows_the_age_of_the_last_completed_cycle(
    tmp_path, config, config_file, fixed_clock, age, code
):
    seed_store(config, last_completed=NOW - timedelta(seconds=age))
    result = run_readonly(tmp_path, "status", "--json", "--config", str(config_file))
    assert result.exit_code == code
    report = json.loads(result.output)
    assert report["last_completed_cycle_age_seconds"] == age
    assert report["healthy"] is (code == 0)


def test_status_is_unhealthy_when_no_cycle_ever_completed(
    tmp_path, config, config_file, fixed_clock
):
    seed_store(config)
    result = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert result.exit_code == 1
    assert result.output.startswith(
        "healthy: no\nlast completed cycle age: never\ndisabled since: no\n"
    )
    as_json = run_readonly(tmp_path, "status", "--json", "--config", str(config_file))
    assert as_json.exit_code == 1
    assert json.loads(as_json.output)["last_completed_cycle_age_seconds"] is None


def test_status_exits_6_for_a_missing_store(tmp_path, config, config_file):
    config.state_dir.mkdir()
    result = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert result.exit_code == 6
    assert result.output == "issue-watch: store_missing\n"


def test_status_exits_6_for_an_invalid_store(tmp_path, config, config_file):
    config.state_dir.mkdir()
    (config.state_dir / "dispatch.json").write_text("{not json", encoding="utf-8")
    result = run_readonly(tmp_path, "status", "--json", "--config", str(config_file))
    assert result.exit_code == 6
    assert result.output == "issue-watch: store_invalid\n"


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads any file")
def test_status_exits_6_for_an_unreadable_store(tmp_path, config, config_file):
    seed_store(config)
    store_file = config.state_dir / "dispatch.json"
    store_file.chmod(0)
    try:
        result = run_readonly(tmp_path, "status", "--config", str(config_file))
    finally:
        store_file.chmod(0o600)
    assert result.exit_code == 6
    assert result.output == "issue-watch: store_invalid\n"


def test_status_exits_2_for_a_config_error_and_touches_nothing(tmp_path, config):
    seed_store(config)
    path = write_config(tmp_path / "bad.json", config, schema_version=2)
    result = run_readonly(tmp_path, "status", "--config", str(path))
    assert result.exit_code == 2
    assert_fallback(result.output, "config_invalid")


def test_status_leaves_every_mtime_unchanged_and_creates_no_audit_file__fr021(
    tmp_path, config, config_file, fixed_clock
):
    seed_rich_store(config)
    before = snapshot(tmp_path)
    for args in (["status"], ["status", "--json"]):
        run(*args, "--config", str(config_file))
        assert snapshot(tmp_path) == before
    assert not (config.state_dir / "audit.jsonl").exists()
    assert not (config.state_dir / "dry-run.json").exists()
    # With an audit file (and a rotated one) present the reader still changes nothing.
    log = audit.AuditLog(config.state_dir)
    log.append(_status_cycle(1, 3, "gh_timeout"))
    (config.state_dir / "audit.jsonl.1").write_bytes(
        audit._encode(_status_cycle(2, 0, "cycle_complete"))
    )
    before = snapshot(tmp_path)
    for args in (["status"], ["status", "--json"]):
        run(*args, "--config", str(config_file))
        assert snapshot(tmp_path) == before


# -- slo: the read-only service-level report (issue 820, design 10.3) ----------

SLO_KEYS = {
    "approval_to_launch_p95_s",
    "cycle_exit0_share",
    "claimed_within_lease_share",
    "stale_count",
    "window_days",
    "lines_read",
    "skipped_lines",
    "files_read",
    "oldest_line_ts",
    "evidence",
    "read_error",
}


def _write_audit_file(path: Path, *lines: dict) -> None:
    path.write_text(
        "".join(json.dumps(ln, sort_keys=True) + "\n" for ln in lines), encoding="utf-8"
    )


def _slo_decision(ts: str, reason: str, issue: int, approved_at: str) -> dict:
    return audit.decision_line(
        ts=ts,
        host="test-host",
        login="owner-login",
        cycle_id=f"{issue:032x}",
        dry_run=False,
        reason=reason,
        issue=issue,
        state=reason,
        approver_id=1001,
        approval_event_id=2,
        approved_at=approved_at,
    )


def seed_slo_state(config: cycle.Config) -> None:
    """A store with one stale entry, and audit lines in the current file and ``.2``."""
    seed_store(
        config,
        entries=(
            entry(
                5,
                "unknown",
                NOW - timedelta(hours=25),
                launches=1,
                consumed_at=NOW - timedelta(hours=25),
                pending_at=NOW - timedelta(hours=25),
                operation_id="op-5",
                launch_cwd=_CWD,
                last_reason="launch_unknown",
            ),
        ),
    )
    cycle_ok = audit.cycle_line(
        ts="2026-11-07T12:00:00Z",
        host="test-host",
        login="owner-login",
        cycle_id=f"{1:032x}",
        dry_run=False,
        exit_code=0,
        reason="cycle_complete",
        gh_calls=1,
        duration_ms=1,
    )
    cycle_bad = {
        **cycle_ok,
        "ts": "2026-11-07T12:30:00Z",
        "exit": 3,
        "reason": "gh_timeout",
    }
    _write_audit_file(
        config.state_dir / "audit.jsonl.2",
        _slo_decision("2026-11-06T10:00:00Z", "launched", 6, "2026-11-06T09:00:00Z"),
    )
    _write_audit_file(
        config.state_dir / "audit.jsonl",
        _slo_decision("2026-11-07T11:00:00Z", "launched", 7, "2026-11-07T10:50:00Z"),
        _slo_decision("2026-11-07T11:20:00Z", "claimed", 7, "2026-11-07T10:50:00Z"),
        cycle_ok,
        cycle_bad,
    )


def test_slo_json_reduces_every_audit_file_to_the_four_numbers(
    tmp_path, config, config_file, fixed_clock
):
    seed_slo_state(config)
    result = run_readonly(tmp_path, "slo", "--json", "--config", str(config_file))
    assert result.exit_code == 0, result.output
    report = json.loads(result.output)
    # Launch 6 (in ``audit.jsonl.2``) waited 3600 s and was never claimed; launch 7
    # waited 600 s and was claimed 20 min later: waits 600 and 3600 give the nearest
    # rank ceil(0.95 * 2) = 2, so 3600 s, and 1 of 2 launches claimed in time. Of 2
    # counted cycles 1 exits 0. Entry 5 (unknown for 25 h) is the one stale entry.
    assert set(report) == SLO_KEYS
    assert report == {
        "approval_to_launch_p95_s": 3600.0,
        "cycle_exit0_share": 0.5,
        "claimed_within_lease_share": 0.5,
        "stale_count": 1,
        "window_days": 7,
        "lines_read": 5,
        "skipped_lines": 0,
        "files_read": ["audit.jsonl.2", "audit.jsonl"],
        "oldest_line_ts": "2026-11-06T10:00:00Z",
        "evidence": "complete",
        "read_error": None,
    }
    assert result.output == json.dumps(report, indent=2, sort_keys=True) + "\n"


def test_slo_text_prints_one_key_value_line_per_field(
    tmp_path, config, config_file, fixed_clock
):
    seed_slo_state(config)
    result = run_readonly(tmp_path, "slo", "--config", str(config_file))
    assert result.exit_code == 0, result.output
    assert result.output == (
        "approval_to_launch_p95_s: 3600\n"
        "cycle_exit0_share: 0.5000\n"
        "claimed_within_lease_share: 0.5000\n"
        "stale_count: 1\n"
        "window_days: 7\n"
        "evidence: complete\n"
        "lines_read: 5\n"
        "skipped_lines: 0\n"
        "files_read: audit.jsonl.2, audit.jsonl\n"
        "oldest_line_ts: 2026-11-06T10:00:00Z\n"
        "read_error: none\n"
    )


def test_slo_without_samples_prints_none_and_still_exits_0(
    tmp_path, config, config_file, fixed_clock
):
    seed_store(config)  # a store and no audit file at all
    result = run_readonly(tmp_path, "slo", "--config", str(config_file))
    assert result.exit_code == 0, result.output
    assert result.output.startswith(
        "approval_to_launch_p95_s: none\n"
        "cycle_exit0_share: none\n"
        "claimed_within_lease_share: none\n"
        "stale_count: 0\n"
    )
    assert "evidence: missing\n" in result.output
    assert "files_read: none\n" in result.output
    assert "oldest_line_ts: none\n" in result.output
    assert not (config.state_dir / "audit.jsonl").exists()  # the reader created none


def test_slo_never_takes_the_lock_or_changes_a_file(
    tmp_path, config, config_file, fixed_clock
):
    seed_slo_state(config)
    before = snapshot(tmp_path)
    with config.state_dir.joinpath("lock").open("a") as held:
        fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)  # a cycle holds the lock
        for args in (["slo"], ["slo", "--json"]):
            result = run(*args, "--config", str(config_file))
            assert result.exit_code == 0, result.output
        fcntl.flock(held, fcntl.LOCK_UN)
    assert snapshot(tmp_path) == before


def test_slo_exits_6_for_a_missing_store(tmp_path, config, config_file):
    config.state_dir.mkdir()
    result = run_readonly(tmp_path, "slo", "--config", str(config_file))
    assert result.exit_code == 6
    assert result.output == "issue-watch: store_missing\n"


def test_slo_exits_6_for_an_invalid_store(tmp_path, config, config_file):
    config.state_dir.mkdir()
    (config.state_dir / "dispatch.json").write_text("{not json", encoding="utf-8")
    result = run_readonly(tmp_path, "slo", "--json", "--config", str(config_file))
    assert result.exit_code == 6
    assert result.output == "issue-watch: store_invalid\n"


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads any file")
def test_slo_exits_6_for_an_unreadable_store(tmp_path, config, config_file):
    seed_store(config)
    store_file = config.state_dir / "dispatch.json"
    store_file.chmod(0)
    try:
        result = run_readonly(tmp_path, "slo", "--config", str(config_file))
    finally:
        store_file.chmod(0o600)
    assert result.exit_code == 6
    assert result.output == "issue-watch: store_invalid\n"


def test_slo_exits_6_when_the_store_path_cannot_be_read_as_a_file(
    tmp_path, config, config_file
):
    config.state_dir.mkdir()
    (config.state_dir / "dispatch.json").mkdir()  # reading it raises OSError
    result = run_readonly(tmp_path, "slo", "--config", str(config_file))
    assert result.exit_code == 6
    assert result.output == "issue-watch: store_invalid\n"


def test_slo_exits_2_for_a_config_error_and_touches_nothing(tmp_path, config):
    seed_slo_state(config)
    path = write_config(tmp_path / "bad.json", config, schema_version=2)
    result = run_readonly(tmp_path, "slo", "--config", str(path))
    assert result.exit_code == 2
    assert_fallback(result.output, "config_invalid")


# -- AC-9: the retry command's first element, with PATH pinned (OQ-50) ---------


def _retry_argv0(tmp_path, config, config_file) -> tuple[int, list[str]]:
    seed_store(
        config,
        last_completed=NOW - timedelta(seconds=60),
        prompts={9: "/sc:issue --claim 9 --pipeline none --stage research"},
        entries=(
            entry(
                9,
                "unknown",
                NOW - timedelta(hours=25),
                launches=1,
                consumed_at=NOW - timedelta(hours=25),
                pending_at=NOW - timedelta(hours=25),
                operation_id="op-9",
                launch_cwd=_CWD,
                last_reason="launch_unknown",
            ),
        ),
    )
    result = run_readonly(tmp_path, "status", "--json", "--config", str(config_file))
    report = json.loads(result.output)
    assert [i["issue"] for i in report["stale"]] == [9]
    (item,) = report["retry"]
    return result.exit_code, item["argv"]


def test_status_retry_uses_orca_ide_when_it_is_on_path__ac9(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    bin_dir = set_path(monkeypatch, tmp_path, "orca-ide")
    assert shutil.which("orca-ide") == str(bin_dir / "orca-ide")
    code, argv = _retry_argv0(tmp_path, config, config_file)
    assert code == 0
    assert argv == retry_argv("orca-ide", 9, _CWD, "op-9")
    assert argv[-3:] == ["--retry-launch", "op-9", "--json"]


def test_status_retry_uses_the_second_name_when_only_it_is_on_path__ac9(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    set_path(monkeypatch, tmp_path, "orca")
    code, argv = _retry_argv0(tmp_path, config, config_file)
    assert code == 0
    assert argv == retry_argv("orca", 9, _CWD, "op-9")


def test_status_retry_uses_the_bare_first_name_when_none_is_on_path__oq50(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    set_path(monkeypatch, tmp_path)  # an empty directory is the whole PATH
    assert shutil.which("orca-ide") is None
    code, argv = _retry_argv0(tmp_path, config, config_file)
    assert code == 0
    assert argv == retry_argv("orca-ide", 9, _CWD, "op-9")


# -- W8: three bad cycles in a row (issue 816) -----------------------------------------


def _status_cycle(i: int, code: int, reason: str, count: int | None = None) -> dict:
    """A valid audit ``cycle`` line with a distinct cycle id (and a discovery count)."""
    return audit.cycle_line(
        ts="2026-11-07T12:00:00Z",
        host="test-host",
        login="owner-login",
        cycle_id=f"{i:032x}",
        dry_run=False,
        exit_code=code,
        reason=reason,
        gh_calls=1,
        duration_ms=1,
        discovery_count=count,
    )


def _append_cycles(config: cycle.Config, *specs: tuple[int, str]) -> None:
    log = audit.AuditLog(config.state_dir)
    for i, (code, reason) in enumerate(specs, start=1):
        log.append(_status_cycle(i, code, reason))


THREE_BAD = ((3, "gh_timeout"), (5, "rate_limited"), (7, "spawn_error"))


def _status_json(tmp_path, config_file) -> tuple[int, dict]:
    result = run_readonly(tmp_path, "status", "--json", "--config", str(config_file))
    return result.exit_code, json.loads(result.output)


def test_three_bad_cycles_make_status_exit_1_until_one_good_cycle_clears_it(
    tmp_path, config, config_file, fixed_clock
):
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    _append_cycles(config, *THREE_BAD)
    code, report = _status_json(tmp_path, config_file)
    assert code == 1
    assert report["healthy"] is True  # the age rule alone would say 0
    assert report["cycle_streak"] == {
        "count": 3,
        "alert": True,
        "last_bad_reason": "spawn_error",
        "window_complete": True,
        "skipped_lines": 0,
        "unknown_exits": 0,
        "evidence": "complete",
    }
    text = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert text.exit_code == 1
    assert "bad cycles in a row: 3 (alert)\n" in text.output
    audit.AuditLog(config.state_dir).append(_status_cycle(4, 0, "cycle_complete"))
    code, report = _status_json(tmp_path, config_file)
    assert code == 0
    assert report["cycle_streak"]["count"] == 0
    assert report["cycle_streak"]["alert"] is False
    text = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert "bad cycles in a row: 0\n" in text.output  # complete: no evidence suffix


@pytest.mark.parametrize(
    ("age", "bad", "code"),
    [
        (100, 0, 0),  # healthy, no alert
        (1000, 0, 1),  # unhealthy, no alert
        (100, 3, 1),  # healthy, alert
        (1000, 3, 1),  # unhealthy, alert
    ],
)
def test_status_exit_truth_table_for_healthy_and_alert(
    tmp_path, config, config_file, fixed_clock, age, bad, code
):
    seed_store(config, last_completed=NOW - timedelta(seconds=age))
    _append_cycles(config, *THREE_BAD[:bad])
    exit_code, report = _status_json(tmp_path, config_file)
    assert exit_code == code
    assert report["healthy"] is (age <= 900)
    assert report["cycle_streak"]["alert"] is (bad == 3)


def test_two_bad_cycles_do_not_alert_and_show_the_evidence(
    tmp_path, config, config_file, fixed_clock
):
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    _append_cycles(config, *THREE_BAD[:2])
    result = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert result.exit_code == 0
    assert "bad cycles in a row: 2 [evidence: short]\n" in result.output


def test_status_exits_6_when_the_store_is_unreadable_even_with_an_audit_log(
    tmp_path, config, config_file, fixed_clock
):
    config.state_dir.mkdir()
    _append_cycles(config, *THREE_BAD)
    result = run_readonly(tmp_path, "status", "--config", str(config_file))
    assert result.exit_code == 6
    assert result.output == "issue-watch: store_missing\n"


def test_an_empty_audit_log_with_a_healthy_store_exits_0_with_missing_evidence(
    tmp_path, config, config_file, fixed_clock
):
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    (config.state_dir / "audit.jsonl").write_bytes(b"")
    code, report = _status_json(tmp_path, config_file)
    assert code == 0
    assert report["healthy"] is True
    assert report["cycle_streak"]["evidence"] == "missing"
    assert report["cycle_streak"]["alert"] is False


def test_three_bad_lines_and_a_store_that_never_completed_exit_1(
    tmp_path, config, config_file, fixed_clock
):
    seed_store(config)
    _append_cycles(config, *THREE_BAD)
    code, report = _status_json(tmp_path, config_file)
    assert code == 1
    assert report["healthy"] is False
    assert report["cycle_streak"]["alert"] is True


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads any file")
def test_an_audit_file_with_mode_000_gives_no_traceback_and_an_exit_from_healthy(
    tmp_path, config, config_file, fixed_clock
):
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    _append_cycles(config, *THREE_BAD)
    path = config.state_dir / "audit.jsonl"
    path.chmod(0)
    try:
        code, report = _status_json(tmp_path, config_file)
    finally:
        path.chmod(0o600)
    assert code == 0  # healthy and no alert: the unreadable log decides nothing
    assert report["cycle_streak"]["evidence"] == "error"
    assert report["cycle_streak"]["read_error"] == "audit_unreadable"


def test_an_injected_permission_error_on_the_audit_read_gives_no_traceback(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    _append_cycles(config, *THREE_BAD)

    def denied(*args, **kwargs):
        raise PermissionError("denied")

    monkeypatch.setattr(audit, "open", denied, raising=False)
    code, report = _status_json(tmp_path, config_file)
    assert code == 0
    assert report["cycle_streak"]["evidence"] == "error"
    assert report["cycle_streak"]["read_error"] == "audit_unreadable"
    assert report["cycle_streak"]["alert"] is False


def test_a_deeply_nested_json_line_in_the_audit_log_gives_no_traceback(
    tmp_path, config, config_file, fixed_clock
):
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    _append_cycles(config, *THREE_BAD)
    with open(config.state_dir / "audit.jsonl", "ab") as handle:
        handle.write(b"[" * 20_000 + b"]" * 20_000 + b"\n")
    code, report = _status_json(tmp_path, config_file)
    assert code == 1  # the three bad lines before the damaged one still count
    assert report["cycle_streak"]["skipped_lines"] == 1
    assert report["cycle_streak"]["alert"] is True


def test_status_runs_while_the_lock_is_held_and_changes_nothing(
    tmp_path, config, config_file, fixed_clock, holder
):
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    _append_cycles(config, *THREE_BAD)
    holder.acquire(config)
    code, report = _status_json(tmp_path, config_file)  # run_readonly: no change
    assert code == 1
    assert report["cycle_streak"]["alert"] is True


def test_status_with_the_lock_held_and_no_audit_file_creates_none(
    tmp_path, config, config_file, fixed_clock, holder
):
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    holder.acquire(config)
    code, report = _status_json(tmp_path, config_file)
    assert code == 0
    assert report["cycle_streak"]["evidence"] == "missing"
    assert not (config.state_dir / "audit.jsonl").exists()


def test_two_configurations_give_independent_streaks__ac22(
    tmp_path, config, config_file, fixed_clock
):
    second = replace(config, state_dir=tmp_path / "state2")
    second_file = write_config(tmp_path / "second.json", second)
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    seed_store(second, last_completed=NOW - timedelta(seconds=100))
    _append_cycles(config, *THREE_BAD)
    code_one, one = _status_json(tmp_path, config_file)
    code_two, two = _status_json(tmp_path, second_file)
    assert (code_one, one["cycle_streak"]["alert"]) == (1, True)
    assert (code_two, two["cycle_streak"]["alert"]) == (0, False)
    assert two["cycle_streak"]["evidence"] == "missing"


# -- issue 1105: the last discovery count and the skip counts of the audit tail ---


def _status_decision(i: int, issue: int, reason: str) -> dict:
    return audit.decision_line(
        ts="2026-11-07T12:00:00Z",
        host="test-host",
        login="owner-login",
        cycle_id=f"{i:032x}",
        dry_run=False,
        reason=reason,
        issue=issue,
    )


def _paired_example(config: cycle.Config) -> None:
    """Two ``not_approved`` and one ``assigned_other`` skip, a count of 85, then a
    cycle without a count: the paired example of the design (sample ``previous``)."""
    log = audit.AuditLog(config.state_dir)
    log.append(_status_decision(1, 11, "not_approved"))
    log.append(_status_decision(2, 12, "not_approved"))
    log.append(_status_decision(3, 13, "assigned_other"))
    log.append(_status_cycle(4, 0, "cycle_complete", count=85))
    log.append(_status_cycle(5, 4, "truncated"))


def _status_both(tmp_path: Path, config_file: Path):
    """Run ``status`` in both formats; each run fails if any file under ``tmp_path`` changed."""
    text = run_readonly(tmp_path, "status", "--config", str(config_file))
    as_json = run_readonly(tmp_path, "status", "--json", "--config", str(config_file))
    return text, as_json, json.loads(as_json.output)


def test_the_paired_example_is_pinned_exactly_in_both_formats(
    tmp_path, config, config_file, fixed_clock, runner_calls
):
    seed_store(config, last_completed=NOW - timedelta(seconds=120))
    _paired_example(config)
    text, as_json, report = _status_both(tmp_path, config_file)
    assert (text.exit_code, as_json.exit_code) == (0, 0)
    assert report["last_discovery"] == {
        "count": 85,
        "evidence": "complete",
        "sample": "previous",
        "warning": True,
    }
    assert report["skip_counts"] == {
        "by_reason": {"assigned_other": 1, "not_approved": 2},
        "evidence": "complete",
        "ignored_lines": 0,
    }
    assert report["cycle_streak"] == {
        "count": 1,
        "alert": False,
        "last_bad_reason": "truncated",
        "window_complete": True,
        "skipped_lines": 0,
        "unknown_exits": 0,
        "evidence": "complete",
    }
    lines = text.output.splitlines()
    first = lines.index("bad cycles in a row: 1")
    assert lines[first : first + 4] == [
        "bad cycles in a row: 1",
        "last discovery: 85, previous sample (warning: 80 or more)",
        "skips in audit tail: assigned_other=1, not_approved=2",
        "counts: none",
    ]
    assert runner_calls == []  # status calls neither GitHub nor Orca


def _tail_none(config, monkeypatch):  # no audit file at all
    pass


def _tail_error(config, monkeypatch):
    _paired_example(config)

    def denied(*args, **kwargs):
        raise PermissionError("denied")

    monkeypatch.setattr(audit, "open", denied, raising=False)


def _tail_partial(config, monkeypatch):
    _paired_example(config)
    with open(config.state_dir / "audit.jsonl", "ab") as handle:
        handle.write(b"{damaged\n")  # one complete but damaged line


def _tail_limited(config, monkeypatch):
    path = config.state_dir / "audit.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as handle:
        for i in range(1, 1600):  # more than the 256 KiB read budget
            handle.write(audit._encode(_status_cycle(i, 0, "cycle_complete", count=85)))
    assert path.stat().st_size > audit.STATUS_TAIL_BYTES


_EVIDENCE_CASES = [
    pytest.param("missing", _tail_none, id="missing"),
    pytest.param("error", _tail_error, id="error"),
    pytest.param("partial", _tail_partial, id="partial"),
    pytest.param("limited", _tail_limited, id="limited"),
    pytest.param(
        "complete", lambda config, monkeypatch: _paired_example(config), id="complete"
    ),
]


@pytest.mark.parametrize(("token", "build"), _EVIDENCE_CASES)
def test_the_evidence_token_shows_on_both_lines_and_never_changes_the_exit(
    tmp_path, config, config_file, fixed_clock, monkeypatch, runner_calls, token, build
):
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    build(config, monkeypatch)
    text, as_json, report = _status_both(tmp_path, config_file)
    assert report["last_discovery"]["evidence"] == token
    assert report["skip_counts"]["evidence"] == token
    by_key = {ln.split(":")[0]: ln for ln in text.output.splitlines()}
    for line in (by_key["last discovery"], by_key["skips in audit tail"]):
        if token == "complete":
            assert "[evidence" not in line  # complete prints no tag at all
        else:
            assert f"[evidence: {token}" in line
    assert (text.exit_code, as_json.exit_code) == (0, 0)  # a healthy store stays 0
    assert runner_calls == []


@pytest.mark.parametrize(("token", "build"), _EVIDENCE_CASES)
def test_text_and_json_agree_on_count_warning_breakdown_and_evidence(
    tmp_path, config, config_file, fixed_clock, monkeypatch, token, build
):
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    build(config, monkeypatch)
    text, _, report = _status_both(tmp_path, config_file)
    by_key = {ln.split(":")[0]: ln for ln in text.output.splitlines()}

    found = re.fullmatch(
        r"last discovery: (unknown|\d+)(, previous sample)?"
        r"( \(warning: 80 or more\))?(?: \[evidence: (\w+)\])?",
        by_key["last discovery"],
    )
    assert found, by_key["last discovery"]
    count, previous, warned, evidence = found.groups()
    discovery = report["last_discovery"]
    assert (None if count == "unknown" else int(count)) == discovery["count"]
    assert (previous is not None) is (discovery["sample"] == "previous")
    assert (warned is not None) is (discovery["warning"] is True)
    assert (evidence or "complete") == discovery["evidence"]

    found = re.fullmatch(
        r"skips in audit tail: (unknown|none|\w+=\d+(?:, \w+=\d+)*)"
        r"(?: \[evidence: (\w+)(?:; ignored lines: (\d+))?\])?",
        by_key["skips in audit tail"],
    )
    assert found, by_key["skips in audit tail"]
    shown, evidence, ignored = found.groups()
    skips = report["skip_counts"]
    if shown == "unknown":
        assert skips["by_reason"] is None
    elif shown == "none":
        assert skips["by_reason"] == {}
    else:
        pairs = (part.split("=") for part in shown.split(", "))
        assert {name: int(n) for name, n in pairs} == skips["by_reason"]
    assert (evidence or "complete") == skips["evidence"]
    assert int(ignored or 0) == skips["ignored_lines"]


def test_the_ignored_lines_tag_appears_on_the_skips_line_only(
    tmp_path, config, config_file, fixed_clock, monkeypatch
):
    seed_store(config, last_completed=NOW - timedelta(seconds=100))
    _tail_partial(config, monkeypatch)
    text, _, report = _status_both(tmp_path, config_file)
    assert report["skip_counts"]["ignored_lines"] == 1
    lines = text.output.splitlines()
    assert (
        "skips in audit tail: assigned_other=1, not_approved=2"
        " [evidence: partial; ignored lines: 1]"
    ) in lines
    discovery = next(ln for ln in lines if ln.startswith("last discovery"))
    assert discovery == (
        "last discovery: 85, previous sample (warning: 80 or more) [evidence: partial]"
    )
    assert sum("ignored lines" in ln for ln in lines) == 1


# ==============================================================================
# Part B: init-state and reset with their audit lines (DF-03, DF-04, DF-57)
# ==============================================================================

HOST = "test-host"
TS = "2026-11-07T13:00:00Z"  # the fixed clock, as the audit ts of every reset line
CYCLE_ID_SHAPE = re.compile(r"[0-9a-f]{32}")
ISSUE_FLAGS = ("9", "--forfeit-guarantee")
RATE_FLAGS = ("--rate-limit",)
BOTH_FORMS = pytest.mark.parametrize(
    "flags", [ISSUE_FLAGS, RATE_FLAGS], ids=["issue", "rate"]
)
NOT_ROOT = pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")


def assert_lock_free(config: cycle.Config) -> None:
    """A lock taken after the run succeeds: the run released (or never took) it."""
    lock = config.state_dir / "lock"
    if lock.is_symlink() or not lock.is_file():
        return
    with record.FileStore(config.state_dir).lock():
        pass


@pytest.fixture
def reset_env(config, config_file, fixed_clock, monkeypatch, runner_calls):
    """A fixed clock and host; ``reset`` may never run a cycle, Orca or a process."""
    monkeypatch.setattr(cli.socket, "gethostname", lambda: HOST)
    # reset --rate-limit removes the sweep's wait file under ~: never the real home
    monkeypatch.setenv("HOME", str(config.state_dir.parent / "home"))

    def never(*args, **kwargs):
        raise AssertionError("reset must never launch")

    monkeypatch.setattr(cycle, "run_cycle", never)
    monkeypatch.setattr(cli.OrcaLauncher, "launch", never)
    yield config
    assert runner_calls == []
    assert_lock_free(config)


class LockHolder:
    """Holds ``flock`` on the lock file through a second open file description."""

    def __init__(self) -> None:
        self.fd: int | None = None

    def acquire(self, config: cycle.Config) -> None:
        import fcntl

        self.fd = os.open(config.state_dir / "lock", os.O_RDWR)
        fcntl.flock(self.fd, fcntl.LOCK_EX | fcntl.LOCK_NB)

    def release(self) -> None:
        if self.fd is not None:
            os.close(self.fd)
            self.fd = None


@pytest.fixture
def holder():
    held = LockHolder()
    yield held
    held.release()


def reset(config_file: Path, *args: str):
    return run("reset", *args, "--config", str(config_file))


def store_bytes(config: cycle.Config) -> bytes:
    return (config.state_dir / "dispatch.json").read_bytes()


def state_files(config: cycle.Config) -> dict[str, bytes]:
    """Every file in the state directory except the audit log, with its bytes."""
    return {
        p.name: p.read_bytes()
        for p in sorted(config.state_dir.iterdir())
        if p.name != "audit.jsonl"
    }


def the_cycle_id(line: dict) -> str:
    """Pop and return ``cycle_id`` after checking it is a ``uuid4().hex``."""
    cid = line.pop("cycle_id")
    assert CYCLE_ID_SHAPE.fullmatch(cid)
    return cid


def one_line(config: cycle.Config, kind: str, reason: str, **extra: object) -> str:
    """The audit file holds exactly one line, exactly this one; returns its cycle_id."""
    (got,) = audit_lines(config.state_dir)
    cid = the_cycle_id(got)
    assert got == {
        "kind": kind,
        "ts": TS,
        "host": HOST,
        "login": None,
        "dry_run": False,
        "reason": reason,
        **extra,
    }
    return cid


def abandoned9(**over: object) -> Entry:
    over.setdefault("last_reason", "pending_orphan")
    return entry(9, "abandoned", NOW - timedelta(hours=1), **over)


def unknown9() -> Entry:
    t = NOW - timedelta(hours=2)
    return entry(
        9,
        "unknown",
        NOW - timedelta(hours=1),
        launches=1,
        consumed_at=t,
        pending_at=t,
        operation_id="op-9",
        launch_cwd=_CWD,
        last_reason="launch_unknown",
    )


def consumed(state: str, hours: int = 5) -> Entry:
    t = NOW - timedelta(hours=hours)
    return entry(
        9, state, NOW - timedelta(hours=1), launches=1, consumed_at=t, pending_at=t
    )


def seed_reset_store(config: cycle.Config, *entries: Entry) -> record.StoreDoc:
    """A store with ``entries``, a claimed entry 10, a rate limit and a consumed_log."""
    t = NOW - timedelta(hours=1)
    other = entry(
        10,
        "claimed",
        NOW - timedelta(minutes=5),
        launches=1,
        consumed_at=t,
        pending_at=t,
    )
    store = seed_store(
        config,
        last_completed=NOW - timedelta(seconds=60),
        next_permitted=NOW + timedelta(minutes=10),
        entries=(*entries, other),
    )
    store.save(replace(store.load(), consumed_log=(NOW - timedelta(hours=3),)))
    return store.load()


# -- init-state -----------------------------------------------------------------


def test_init_state_creates_the_directory_the_store_and_the_lock(
    tmp_path, config, config_file, fixed_clock
):
    """AC-17, FR-026: init-state creates the state directory, the store and lock."""
    assert not config.state_dir.exists()
    result = run("init-state", "--config", str(config_file))
    assert result.exit_code == 0, result.output
    assert result.output == f"state created: {config.state_dir}\n"
    assert stat.S_IMODE(config.state_dir.stat().st_mode) == 0o700
    for name in ("dispatch.json", "lock"):
        assert stat.S_IMODE((config.state_dir / name).stat().st_mode) == 0o600
    assert sorted(p.name for p in config.state_dir.iterdir()) == [
        "dispatch.json",
        "lock",
    ]
    doc = record.FileStore(config.state_dir).load()
    assert (doc.created_at, doc.entries, doc.consumed_log) == (NOW, {}, ())
    assert doc.next_permitted_at is None and doc.last_completed_cycle_at is None
    assert_lock_free(config)


def test_a_second_init_state_exits_6_and_changes_nothing(
    tmp_path, config, config_file, fixed_clock
):
    assert run("init-state", "--config", str(config_file)).exit_code == 0
    store, lock = store_bytes(config), (config.state_dir / "lock").read_bytes()
    result = run_readonly(tmp_path, "init-state", "--config", str(config_file))
    assert result.exit_code == 6
    assert result.output == "issue-watch: a store already exists; nothing changed\n"
    assert store_bytes(config) == store
    assert (config.state_dir / "lock").read_bytes() == lock
    assert_lock_free(config)


@pytest.mark.parametrize("gone", ["dispatch.json", "lock"])
def test_init_state_refuses_when_either_file_already_exists(
    tmp_path, config, config_file, fixed_clock, gone
):
    assert run("init-state", "--config", str(config_file)).exit_code == 0
    (config.state_dir / gone).unlink()
    result = run_readonly(tmp_path, "init-state", "--config", str(config_file))
    assert result.exit_code == 6
    assert "a store already exists" in result.output
    assert not (config.state_dir / gone).exists()


@NOT_ROOT
def test_init_state_exits_6_when_the_parent_is_not_writable(tmp_path, config_file):
    parent = tmp_path / "ro"
    parent.mkdir()
    path = write_config(
        tmp_path / "ro.json", make_config(tmp_path, state_dir=parent / "state")
    )
    parent.chmod(0o500)
    try:
        result = run("init-state", "--config", str(path))
    finally:
        parent.chmod(0o700)
    assert result.exit_code == 6
    assert result.output == "issue-watch: state_dir_unwritable\n"
    assert list(parent.iterdir()) == []


def test_init_state_exits_6_when_the_parent_is_a_file(tmp_path):
    (tmp_path / "plain").write_text("x", "utf-8")
    path = write_config(
        tmp_path / "f.json", make_config(tmp_path, state_dir=tmp_path / "plain" / "s")
    )
    result = run_readonly(tmp_path, "init-state", "--config", str(path))
    assert result.exit_code == 6
    assert result.output == "issue-watch: state_dir_unwritable\n"


def test_init_state_exits_2_for_an_invalid_config__df53(tmp_path, config, config_file):
    write_config(config_file, config, project_id="not-a-project")
    result = run_readonly(tmp_path, "init-state", "--config", str(config_file))
    assert result.exit_code == 2
    assert_fallback(result.output, "config_invalid")
    assert not config.state_dir.exists()


def test_init_state_exits_2_on_an_unsupported_platform__df53(
    tmp_path, config, config_file, monkeypatch
):
    monkeypatch.setattr(sys, "platform", "darwin")
    result = run_readonly(tmp_path, "init-state", "--config", str(config_file))
    assert result.exit_code == 2
    assert_fallback(result.output, "platform_unsupported")
    assert not config.state_dir.exists()


def test_init_state_exits_2_for_a_deny_listed_filesystem__df53(
    tmp_path, config, config_file, monkeypatch
):
    monkeypatch.setattr(cycle, "_read_mountinfo", lambda: NFS_MOUNTINFO)
    result = run_readonly(tmp_path, "init-state", "--config", str(config_file))
    assert result.exit_code == 2
    assert_fallback(result.output, "config_invalid")
    assert not config.state_dir.exists()


# -- reset: usage errors and Click errors --------------------------------------


@pytest.mark.parametrize(
    "args",
    [
        ("9", "--rate-limit", "--forfeit-guarantee"),
        ("9", "--rate-limit"),
        (),
        ("--forfeit-guarantee",),
        ("9",),
    ],
    ids=["both", "both-no-flag", "neither", "flag-only", "no-flag"],
)
def test_reset_usage_errors_exit_2_with_the_reset_refused_fallback(
    tmp_path, reset_env, config_file, args
):
    seed_reset_store(reset_env, abandoned9())
    result = run_readonly(tmp_path, "reset", *args, "--config", str(config_file))
    assert result.exit_code == 2
    (fb,) = fallback_lines(result.output)
    assert set(fb) == {"kind", "ts", "host", "exit", "reason"}
    assert (fb["kind"], fb["exit"], fb["reason"]) == ("cycle", 2, "reset_refused")
    assert (fb["ts"], fb["host"]) != ("", "")  # stamped by the fallback itself
    assert any(ln.startswith("issue-watch: reset") for ln in result.output.splitlines())
    assert not (reset_env.state_dir / "audit.jsonl").exists()


def test_a_reset_usage_error_is_found_before_the_config_is_read(tmp_path, reset_env):
    result = run_readonly(tmp_path, "reset", "--config", str(tmp_path / "missing.json"))
    assert result.exit_code == 2
    (fb,) = fallback_lines(result.output)
    assert fb["reason"] == "reset_refused"


@pytest.mark.parametrize("args", [("abc",), ("0",), ("--bogus",), ("9", "10")])
def test_click_parse_errors_write_no_audit_line(tmp_path, reset_env, config_file, args):
    seed_reset_store(reset_env, abandoned9())
    result = run_readonly(tmp_path, "reset", *args, "--config", str(config_file))
    assert result.exit_code == 2
    assert fallback_lines(result.output) == []
    assert not (reset_env.state_dir / "audit.jsonl").exists()


def test_reset_exits_2_for_an_invalid_config(tmp_path, reset_env, config_file):
    seed_reset_store(reset_env, abandoned9())
    write_config(config_file, reset_env, project_id="not-a-project")
    result = run_readonly(tmp_path, "reset", *ISSUE_FLAGS, "--config", str(config_file))
    assert result.exit_code == 2
    assert_fallback(result.output, "config_invalid")
    assert not (reset_env.state_dir / "audit.jsonl").exists()


def test_reset_exits_2_on_an_unsupported_platform(
    tmp_path, reset_env, config_file, monkeypatch
):
    seed_reset_store(reset_env, abandoned9())
    monkeypatch.setattr(sys, "platform", "darwin")
    result = run_readonly(tmp_path, "reset", *RATE_FLAGS, "--config", str(config_file))
    assert result.exit_code == 2
    assert_fallback(result.output, "platform_unsupported")
    assert not (reset_env.state_dir / "audit.jsonl").exists()


# -- reset N --forfeit-guarantee: refusals (DF-04) -----------------------------


def _seed_launched(config):
    seed_reset_store(config, consumed("launched"))


def _seed_claimed(config):
    seed_reset_store(config, consumed("claimed"))


def _seed_pending(config):
    seed_reset_store(config, entry(9, "pending", NOW))


def _seed_failed(config):
    seed_reset_store(config, entry(9, "failed", NOW, last_reason="prompt_invalid"))


def _seed_absent(config):  # an abandoned entry 10 must not be taken for 9
    seed_reset_store(config, entry(10, "abandoned", NOW - timedelta(hours=1)))


@pytest.mark.parametrize(
    "seed",
    [_seed_launched, _seed_claimed, _seed_pending, _seed_failed, _seed_absent],
    ids=["launched", "claimed", "pending", "failed", "absent"],
)
def test_reset_refuses_an_entry_that_is_not_abandoned_or_unknown__df04(
    reset_env, config_file, seed
):
    seed(reset_env)
    store = reset_env.state_dir / "dispatch.json"
    before, mtime = store.read_bytes(), store.stat().st_mtime_ns
    result = reset(config_file, *ISSUE_FLAGS)
    assert result.exit_code == 2
    assert result.output == (
        "issue-watch: reset refused: issue 9 has no abandoned or unknown entry; "
        "nothing changed\n"
    )
    assert store.read_bytes() == before
    assert store.stat().st_mtime_ns == mtime
    one_line(reset_env, "warning", "reset_refused", issue=9)


def seed_row9(config: cycle.Config, kind: str) -> record.StoreDoc:
    """The reset store (entry 10 only) plus a compact row for issue 9, and no entry 9."""
    seed_reset_store(config)
    store = record.FileStore(config.state_dir)
    t = NOW - timedelta(days=40)
    row = record.Completed(kind, t, t, 1009 if kind == "claimed" else None)
    store.save(replace(store.load(), completed={9: row}))
    doc = store.load()
    assert sorted(doc.completed) == [9] and 9 not in doc.entries
    return doc


def test_reset_removes_a_compact_tombstone__w13s2(reset_env, config_file):
    before = seed_row9(reset_env, "exhausted")
    result = reset(config_file, *ISSUE_FLAGS)
    assert result.exit_code == 0, result.output
    assert result.output == "issue 9 may now be launched a second time\n"
    after = record.FileStore(reset_env.state_dir).load()
    assert after.completed == {}  # the row is gone
    assert after.entries[10] == before.entries[10]
    assert after == replace(before, completed={})
    assert record.day_cap_count(after, NOW) == record.day_cap_count(before, NOW)
    one_line(
        reset_env,
        "decision",
        "operator_reset",
        issue=9,
        approver_id=None,
        approval_event_id=None,
        approved_at=None,
    )


def test_reset_refuses_a_compact_claimed_row__w13s2(reset_env, config_file):
    seed_row9(reset_env, "claimed")
    store = reset_env.state_dir / "dispatch.json"
    before, mtime = store.read_bytes(), store.stat().st_mtime_ns
    result = reset(config_file, *ISSUE_FLAGS)
    assert result.exit_code == 2
    assert result.output == (
        "issue-watch: reset refused: issue 9 has no abandoned or unknown entry; "
        "nothing changed\n"
    )
    assert store.read_bytes() == before
    assert store.stat().st_mtime_ns == mtime
    one_line(reset_env, "warning", "reset_refused", issue=9)


# -- reset N --forfeit-guarantee: success (DF-03) ------------------------------


@pytest.mark.parametrize(
    "target",
    [
        abandoned9(),
        abandoned9(
            launches=1,
            consumed_at=NOW - timedelta(hours=5),
            pending_at=NOW - timedelta(hours=5),
        ),
        unknown9(),
    ],
    ids=["abandoned-never-consumed", "abandoned-consumed", "unknown"],
)
def test_reset_removes_the_entry_and_keeps_the_day_cap_count__df03(
    reset_env, config_file, target
):
    """AC-10, AC-17, FR-024, FR-026: reset N keeps the day-cap count through reset."""
    before = seed_reset_store(reset_env, target)
    result = reset(config_file, *ISSUE_FLAGS)
    assert result.exit_code == 0, result.output
    assert result.output == "issue 9 may now be launched a second time\n"
    after = record.FileStore(reset_env.state_dir).load()
    assert 9 not in after.entries
    assert after.entries[10] == before.entries[10]
    log = before.consumed_log
    if target.consumed_at is not None:
        log = (*log, target.consumed_at)
    assert after == replace(before, entries={10: before.entries[10]}, consumed_log=log)
    assert record.day_cap_count(after, NOW) == record.day_cap_count(before, NOW)
    assert stat.S_IMODE((reset_env.state_dir / "dispatch.json").stat().st_mode) == 0o600
    one_line(
        reset_env,
        "decision",
        "operator_reset",
        issue=9,
        approver_id=None,
        approval_event_id=None,
        approved_at=None,
    )


def test_reset_rotates_a_full_audit_log_before_its_one_line(reset_env, config_file):
    seed_reset_store(reset_env, abandoned9())
    from superclaude.cli.issue_watch.audit import ROTATE_BYTES

    big = b"{}\n" * (ROTATE_BYTES // 3 + 1)
    audit_file = reset_env.state_dir / "audit.jsonl"
    audit_file.write_bytes(big)
    assert reset(config_file, *ISSUE_FLAGS).exit_code == 0
    assert (reset_env.state_dir / "audit.jsonl.1").read_bytes() == big
    (line,) = audit_lines(reset_env.state_dir)
    assert (line["kind"], line["reason"], line["issue"]) == (
        "decision",
        "operator_reset",
        9,
    )


# -- reset --rate-limit --------------------------------------------------------


@pytest.mark.parametrize("limited", [True, False], ids=["limited", "already-clear"])
def test_reset_rate_limit_clears_next_permitted_at__df03(
    reset_env, config_file, limited
):
    """AC-18, AC-17, FR-026, FR-028: reset --rate-limit clears next_permitted_at."""
    before = seed_reset_store(reset_env, abandoned9())
    if not limited:
        store = record.FileStore(reset_env.state_dir)
        store.save(replace(before, next_permitted_at=None))
        before = store.load()
    assert (before.next_permitted_at is not None) is limited
    result = reset(config_file, *RATE_FLAGS)
    assert result.exit_code == 0, result.output
    assert result.output == "rate limit cleared\n"
    after = record.FileStore(reset_env.state_dir).load()
    assert after == replace(before, next_permitted_at=None)
    assert after.entries[9] == before.entries[9]  # no entry is touched
    one_line(reset_env, "warning", "operator_reset")  # no issue key at all


def test_every_reset_line_has_its_own_cycle_id__ac17(reset_env, config_file):
    seed_reset_store(reset_env, abandoned9())
    assert reset(config_file, *RATE_FLAGS).exit_code == 0
    assert reset(config_file, *RATE_FLAGS).exit_code == 0
    assert reset(config_file, *ISSUE_FLAGS).exit_code == 0
    assert reset(config_file, *ISSUE_FLAGS).exit_code == 2  # now absent
    lines = audit_lines(reset_env.state_dir)
    assert [(ln["kind"], ln["reason"]) for ln in lines] == [
        ("warning", "operator_reset"),
        ("warning", "operator_reset"),
        ("decision", "operator_reset"),
        ("warning", "reset_refused"),
    ]
    ids = [the_cycle_id(ln) for ln in lines]
    assert len(set(ids)) == 4
    for ln in lines:
        assert (ln["ts"], ln["host"], ln["login"], ln["dry_run"]) == (
            TS,
            HOST,
            None,
            False,
        )
    assert all(ln["kind"] != "cycle" for ln in lines)


# -- reset: lock, store and state directory failures (DF-57) -------------------


@BOTH_FORMS
def test_reset_exits_75_when_the_lock_is_held_and_never_rotates(
    reset_env, config_file, holder, flags
):
    from superclaude.cli.issue_watch.audit import ROTATE_BYTES

    seed_reset_store(reset_env, abandoned9())
    big = b"{}\n" * (ROTATE_BYTES // 3 + 1)
    audit_file = reset_env.state_dir / "audit.jsonl"
    audit_file.write_bytes(big)
    files = state_files(reset_env)
    holder.acquire(reset_env)
    result = reset(config_file, *flags)
    holder.release()
    assert result.exit_code == 75
    assert result.output == "issue-watch: lock_held\n"
    assert state_files(reset_env) == files
    assert not (reset_env.state_dir / "audit.jsonl.1").exists()
    text = audit_file.read_bytes()
    assert text.startswith(big) and len(text) > len(big)
    new = [json.loads(ln) for ln in text[len(big) :].decode().splitlines()]
    assert len(new) == 1
    the_cycle_id(new[0])
    assert new[0] == {
        "kind": "warning",
        "ts": TS,
        "host": HOST,
        "login": None,
        "dry_run": False,
        "reason": "lock_held",
    }


def _break_lock_missing(config, tmp_path):
    (config.state_dir / "lock").unlink()


def _break_lock_symlink(config, tmp_path):
    (config.state_dir / "lock").unlink()
    (tmp_path / "elsewhere").write_text("", "utf-8")
    (config.state_dir / "lock").symlink_to(tmp_path / "elsewhere")


def _break_store_missing(config, tmp_path):
    (config.state_dir / "dispatch.json").unlink()


def _break_store_invalid(config, tmp_path):
    (config.state_dir / "dispatch.json").write_text("{not json", "utf-8")


@BOTH_FORMS
@pytest.mark.parametrize(
    ("break_it", "reason"),
    [
        (_break_lock_missing, "lock_missing"),
        (_break_lock_symlink, "lock_invalid"),
        (_break_store_missing, "store_missing"),
        (_break_store_invalid, "store_invalid"),
    ],
)
def test_reset_exits_6_with_one_warning_line_for_a_lock_or_store_failure(
    tmp_path, reset_env, config_file, flags, break_it, reason
):
    seed_reset_store(reset_env, abandoned9())
    break_it(reset_env, tmp_path)
    files = state_files(reset_env)
    result = reset(config_file, *flags)
    assert result.exit_code == 6
    assert result.output == f"issue-watch: {reason}\n"
    assert state_files(reset_env) == files
    assert sorted(os.listdir(reset_env.state_dir)) == sorted([*files, "audit.jsonl"])
    one_line(reset_env, "warning", reason)  # no issue key, never a cycle line


@BOTH_FORMS
def test_reset_writes_only_the_fallback_when_there_is_no_state_directory(
    tmp_path, reset_env, config_file, flags
):
    result = run_readonly(tmp_path, "reset", *flags, "--config", str(config_file))
    assert result.exit_code == 6
    (fb,) = fallback_lines(result.output)
    assert fb == {
        "kind": "cycle",
        "ts": TS,
        "host": HOST,
        "exit": 6,
        "reason": "lock_missing",
    }
    assert not reset_env.state_dir.exists()


@NOT_ROOT
@BOTH_FORMS
def test_reset_writes_only_the_fallback_for_an_unwritable_state_directory(
    reset_env, config_file, flags
):
    seed_reset_store(reset_env, abandoned9())
    files = state_files(reset_env)
    reset_env.state_dir.chmod(0o500)
    try:
        result = reset(config_file, *flags)
    finally:
        reset_env.state_dir.chmod(0o700)
    assert result.exit_code == 6
    (fb,) = fallback_lines(result.output)
    assert fb == {
        "kind": "cycle",
        "ts": TS,
        "host": HOST,
        "exit": 6,
        "reason": "state_dir_unwritable",
    }
    assert "issue-watch: state_dir_unwritable" in result.output.splitlines()
    assert state_files(reset_env) == files
    assert sorted(os.listdir(reset_env.state_dir)) == sorted(files)  # no audit file


@NOT_ROOT
def test_a_refusal_in_an_unwritable_state_directory_falls_back_to_stderr(
    reset_env, config_file
):
    seed_reset_store(reset_env, consumed("launched"))
    files = state_files(reset_env)
    reset_env.state_dir.chmod(0o500)
    try:
        result = reset(config_file, *ISSUE_FLAGS)
    finally:
        reset_env.state_dir.chmod(0o700)
    assert result.exit_code == 2
    (fb,) = fallback_lines(result.output)
    assert (fb["kind"], fb["exit"], fb["reason"]) == ("cycle", 2, "reset_refused")
    assert state_files(reset_env) == files
    assert not (reset_env.state_dir / "audit.jsonl").exists()


def test_reset_rate_limit_removes_the_sweep_wait_so_the_next_sweep_lists(
    reset_env, config_file, tmp_path, monkeypatch
) -> None:
    from superclaude.cli.issue_watch import defaults, dispatch, generate, repos

    base = generate.Base(tmp_path / "cfg", tmp_path / "base", tmp_path / "wt")
    wait = dispatch.rate_wait_path(base.state_dir)
    wait.parent.mkdir(parents=True)
    wait.write_text('{"next_permitted_at": "2999-01-01T00:00:00Z"}', encoding="utf-8")
    listed: list[int] = []

    def fake_list(*args):
        listed.append(1)
        return repos.RepoList((), ())

    monkeypatch.setattr(dispatch, "list_repos", fake_list)

    def sweep():
        return dispatch.run_sweep(
            object(),
            orca="/usr/bin/orca",
            superclaude="/usr/bin/superclaude",
            defaults=defaults.load_defaults(base.config_dir),
            base=base,
            deps_factory=lambda config: None,
        )

    assert sweep().waiting_until is not None and listed == []
    seed_reset_store(reset_env, abandoned9())
    flags = ("--state-dir", str(base.state_dir))
    assert reset(config_file, *ISSUE_FLAGS, *flags).exit_code == 0
    assert wait.exists()  # resetting one issue leaves the account wait alone
    assert reset(config_file, *RATE_FLAGS, *flags).exit_code == 0
    assert not wait.exists()
    assert sweep().waiting_until is None and listed == [1]
    assert reset(config_file, *RATE_FLAGS, *flags).exit_code == 0  # nothing to remove


# ==============================================================================
# run-all (plan Task 25)
# ==============================================================================


@pytest.fixture
def run_all(tmp_path, monkeypatch):
    """Invoke ``run-all`` with a fake sweep; returns (invoke, seen) where seen holds sweep kwargs."""
    from superclaude.cli.issue_watch import dispatch

    seen: dict = {}
    box = {"result": dispatch.SweepResult(ok=True)}
    monkeypatch.setattr(cycle, "check_platform", lambda: None)
    monkeypatch.setattr(cli, "_make_runner", lambda: object())

    def fake_sweep(runner, **kw):
        seen.update(kw)
        return box["result"]

    monkeypatch.setattr(dispatch, "run_sweep", fake_sweep)

    def invoke(*extra, result=None):
        if result is not None:
            box["result"] = result
        argv = [
            "issue-watch",
            "run-all",
            "--config-dir",
            str(tmp_path / "cfg"),
            "--state-dir",
            str(tmp_path / "state"),
            "--worktrees-dir",
            str(tmp_path / "wt"),
            "--orca",
            "/usr/bin/orca",
            "--superclaude",
            "/usr/bin/superclaude",
            *extra,
        ]
        return CliRunner().invoke(main, argv)

    return invoke, seen


def test_run_all_clean_sweep_prints_one_line_per_repo_and_exits_0(run_all) -> None:
    from superclaude.cli.issue_watch import dispatch

    invoke, seen = run_all
    child = dispatch.ChildResult("Alpha", "o/Alpha", 0, "no_candidates", launched=1)
    res = invoke(result=dispatch.SweepResult(ok=True, children=(child,)))
    assert res.exit_code == 0, res.output
    assert "Alpha: ran no_candidates exit=0 launched=1" in res.output
    assert res.output.strip().endswith("sweep: clean")
    assert seen["dry_run"] is False


def test_run_all_reports_a_skipped_repo_and_a_failed_child_exits_1(run_all) -> None:
    from superclaude.cli.issue_watch import dispatch

    invoke, _ = run_all
    res = invoke(
        result=dispatch.SweepResult(
            ok=True,
            children=(dispatch.ChildResult("A", "o/A", 3, "boom"),),
            skipped=(dispatch.Skipped("B b", "origin_mismatch"),),
        )
    )
    assert res.exit_code == 1
    assert "B?b: skipped origin_mismatch" in res.output
    assert "sweep: unhealthy" in res.output


def test_run_all_exits_75_when_another_sweep_holds_the_lock(run_all, tmp_path) -> None:
    from superclaude.cli.issue_watch import dispatch, generate

    invoke, seen = run_all
    base = generate.Base(tmp_path / "cfg", tmp_path / "state", tmp_path / "wt")
    with dispatch.loop_lock(base):
        res = invoke()
    assert res.exit_code == 75
    assert "lock" in res.output
    assert seen == {}


def test_run_all_dry_run_takes_no_lock_and_writes_nothing(run_all, tmp_path) -> None:
    from superclaude.cli.issue_watch import dispatch

    invoke, seen = run_all
    before = sorted(p for p in tmp_path.rglob("*"))
    res = invoke(
        "--dry-run",
        result=dispatch.SweepResult(ok=True, would_run=("A",), would_generate=("B",)),
    )
    assert res.exit_code == 0, res.output
    assert "A: would_run" in res.output and "B: would_generate" in res.output
    assert "(dry run)" in res.output
    assert seen["dry_run"] is True
    assert sorted(p for p in tmp_path.rglob("*")) == before


def test_run_all_refuses_a_relative_program_path(run_all, tmp_path) -> None:
    invoke, _ = run_all
    res = invoke("--orca", "orca")
    assert res.exit_code == 2


def test_run_all_help_exits_0_and_is_listed() -> None:
    assert CliRunner().invoke(main, ["issue-watch", "run-all", "--help"]).exit_code == 0
    assert "run-all" in CliRunner().invoke(main, ["issue-watch", "--help"]).output


def test_run_all_says_why_an_owner_is_refused(run_all) -> None:
    from superclaude.cli.issue_watch import dispatch

    invoke, _ = run_all
    res = invoke(
        result=dispatch.SweepResult(
            ok=True, skipped=(dispatch.Skipped("fork", "foreign_owner"),)
        )
    )
    assert res.exit_code == 0, res.output
    (line,) = [x for x in res.output.splitlines() if x.startswith("fork: ")]
    assert line.startswith("fork: skipped foreign_owner: ")
    assert dispatch.SKIP_REASONS["foreign_owner"].startswith(
        "this computer does not serve the repo's owner"
    )
    for words in (
        "IronbellyOrg or IronbellyGroup",
        "personal repository",
        "another organization",
        "fork held outside",
        "allowed_owners",
    ):
        assert words in line


@pytest.mark.parametrize("source", [_DROP, SRC_DICT], ids=["no_list", "ignored"])
def test_check_config_on_a_roles_only_config(
    tmp_path, config, config_file, monkeypatch, source
) -> None:
    write_config(
        config_file,
        config,
        approvers_file=_DROP,
        approvers_source=source,
        approver_roles="on",
    )
    runner = _roles_runner(monkeypatch, holders=[12])
    result = _check(tmp_path, config_file)
    assert result.exit_code == 0, result.output
    assert "approvers_file mtime" not in result.output
    assert "approvers_commit" not in result.output
    note = "note: approvers_source ignored (retired IronClaude list)"
    assert (note in result.output.splitlines()) is (source is not _DROP)
    assert not [a for a, _ in runner.calls if any("object(expr" in x for x in a)]


# --- the approver lines of check-config without a list (issue 1715) ----------------


def _roles_only_lines(
    tmp_path, config, config_file, monkeypatch, *, holders=(), failure=None, **keys
) -> list[str]:
    write_config(config_file, config, approvers_file=_DROP, approver_roles="on", **keys)
    _roles_runner(monkeypatch, holders=holders, failure=failure)
    result = _check(tmp_path, config_file)
    assert result.exit_code == 0, result.output
    return result.output.splitlines()


def test_roles_only_lines_say_who_approves(
    tmp_path, config, config_file, monkeypatch
) -> None:
    lines = _roles_only_lines(tmp_path, config, config_file, monkeypatch, holders=[12])
    assert "approvers: maintain and admin role holders only" in lines
    assert not [x for x in lines if "static_ids" in x or "without_role" in x]
    assert "warning: no_approver_evidence" not in lines


def test_roles_only_unreadable_roster_warns_and_names_no_list(
    tmp_path, config, config_file, monkeypatch
) -> None:
    failure = command_result(stderr="boom", returncode=1)
    lines = _roles_only_lines(
        tmp_path, config, config_file, monkeypatch, failure=failure
    )
    assert "warning: no_approver_evidence" in lines
    assert not [x for x in lines if "without_role" in x]


@pytest.mark.parametrize(
    ("holders", "keys", "warned"),
    [
        ([1001], {}, True),
        ([1001], {"approval_excluded_ids": [1001]}, False),
        ([1001], {"approval_launch_account_allowed": False}, False),
        ([], {}, False),  # write access only
    ],
)
def test_roles_only_launch_account_warning(
    tmp_path, config, config_file, monkeypatch, holders, keys, warned
) -> None:
    lines = _roles_only_lines(
        tmp_path,
        config,
        config_file,
        monkeypatch,
        holders=holders,
        owner_account_id=1001,
        **keys,
    )
    assert ("warning: approver_is_launch_account (role)" in lines) is warned
    assert ("warning: no_approver_evidence" in lines) is not warned


def test_a_list_of_excluded_ids_with_roles_off_warns_without_a_role_read(
    tmp_path, config, config_file
) -> None:
    config.approvers_file.write_text("7\n", "utf-8")
    write_config(config_file, config, approval_excluded_ids=[7])
    result = _check(tmp_path, config_file)
    assert result.exit_code == 0, result.output
    assert "warning: no_approver_evidence" in result.output.splitlines()


def test_a_usable_list_gives_no_evidence_warning_when_the_role_read_fails(
    tmp_path, config, config_file, monkeypatch
) -> None:
    write_config(config_file, config, approver_roles="on")
    _roles_runner(monkeypatch, failure=command_result(stderr="boom", returncode=1))
    result = _check(tmp_path, config_file)
    assert result.exit_code == 0, result.output
    assert "warning: no_approver_evidence" not in result.output
    assert "approvers_file_ids_without_role: unknown" in result.output


def test_the_evidence_warning_ignores_the_forced_on_roles_of_the_roles_flag(
    tmp_path, config, config_file, monkeypatch
) -> None:
    config.approvers_file.write_text("7\n", "utf-8")
    write_config(config_file, config, approval_excluded_ids=[7])  # roles off
    _roles_runner(monkeypatch, holders=[12])  # 12 could approve only with roles on
    result = _check(tmp_path, config_file, "--roles")
    assert result.exit_code == 0, result.output
    assert "warning: no_approver_evidence" in result.output.splitlines()


# -- a refused config is loud (issue 1715) -----------------------------------------


@pytest.mark.parametrize("waiting", [False, True])
@pytest.mark.parametrize("reason", ["config_invalid", "config_unreadable"])
def test_run_all_is_unhealthy_when_a_config_is_refused(
    run_all, reason, waiting
) -> None:
    from superclaude.cli.issue_watch import dispatch

    invoke, _ = run_all
    res = invoke(
        result=dispatch.SweepResult(
            ok=True,
            skipped=(dispatch.Skipped("B", reason),),
            waiting_until=datetime(2026, 12, 24, tzinfo=timezone.utc)
            if waiting
            else None,
        )
    )
    assert res.exit_code == 1, res.output
    assert res.output.strip().endswith("sweep: unhealthy (a config was refused)")


@pytest.mark.parametrize("reason", ["not_enabled", "no_project", "foreign_owner"])
def test_run_all_stays_clean_for_a_skip_that_is_not_a_refusal(run_all, reason) -> None:
    from superclaude.cli.issue_watch import dispatch

    invoke, _ = run_all
    res = invoke(
        result=dispatch.SweepResult(ok=True, skipped=(dispatch.Skipped("B", reason),))
    )
    assert res.exit_code == 0 and res.output.strip().endswith("sweep: clean")


def test_run_all_reports_a_sweep_error_before_a_refused_config(run_all) -> None:
    from superclaude.cli.issue_watch import dispatch

    invoke, _ = run_all
    res = invoke(
        result=dispatch.SweepResult(
            ok=False,
            error="list_failed",
            skipped=(dispatch.Skipped("B", "config_invalid"),),
        )
    )
    assert res.exit_code == 1
    assert res.output.strip().endswith("sweep: error list_failed")


def test_only_the_launcher_runner_gets_the_long_stderr_limit(config) -> None:
    deps = _REAL_BUILD_DEPS(config)
    assert deps.runner._stderr_cap == runner_mod.STDERR_CAP_BYTES
    assert deps.launcher._runner._stderr_cap == runner_mod.LAUNCH_STDERR_CAP_BYTES


def test_reset_rate_limit_drops_the_guessed_wait_note(tmp_path) -> None:
    store = record.init_state(tmp_path / "state", CYCLE_NOW)
    record.mark_guessed_wait(store.state_dir, CYCLE_NOW)
    with store.lock():
        assert cli._reset_locked(store, None, CYCLE_NOW, tmp_path / "wait.json")[1] == 0
    assert not (store.state_dir / record.GUESSED_WAIT_FILE).exists()


# ==============================================================================
# The optional read-only token (issue 815)
# ==============================================================================

_REAL_RUN = runner_mod.SubprocessRunner.run
_TOKEN = "test-read-token"


@pytest.fixture
def child_envs(monkeypatch) -> list[tuple[list[str], dict | None]]:
    """Run the real runner over a faked ``subprocess.run``; record each child's env."""
    seen: list[tuple[list[str], dict | None]] = []

    def fake(argv, **kwargs):
        seen.append((argv, kwargs.get("env")))
        return subprocess.CompletedProcess(argv, 0, "1", "")

    monkeypatch.setattr(runner_mod.SubprocessRunner, "run", _REAL_RUN)
    monkeypatch.setattr(runner_mod.subprocess, "run", fake)
    return seen


def test_reads_carry_the_token_and_the_post_and_launcher_do_not__issue815(
    config, monkeypatch, child_envs
):
    monkeypatch.setenv(read_token.ENV_VAR, _TOKEN)
    deps = _REAL_BUILD_DEPS(config)
    deps.runner.run(github.argv_user(), 5)
    deps.runner.run(notice.argv_post(1, 2, repo=github.REPO), 5)
    deps.launcher._runner.run(["/x/launcher", "create"], 5)
    (_, read_env), (_, post_env), (_, launch_env) = child_envs
    assert read_env["GH_TOKEN"] == _TOKEN
    for env in (post_env, launch_env):
        assert "GH_TOKEN" not in env
        assert read_token.ENV_VAR not in env


@pytest.mark.parametrize("command", ["once", "run-all", "check-config"])
def test_a_broken_token_is_exit_2_and_starts_nothing__issue815(
    config_file, monkeypatch, child_envs, command
):
    monkeypatch.setenv(read_token.ENV_VAR, "two words")
    monkeypatch.setattr(cli, "build_deps", _REAL_BUILD_DEPS)
    extra = [] if command == "run-all" else ["--config", str(config_file)]
    result = run(command, *extra)
    assert result.exit_code == 2, result.output
    assert "config_invalid" in result.output
    assert read_token.ENV_VAR in result.output  # this refusal, not another exit 2
    assert "two words" not in result.output
    assert child_envs == []


@pytest.mark.parametrize("login_id, code", [(7, 0), (8, 2)])
def test_check_config_names_the_source_and_compares_the_accounts__issue815(
    config_file, monkeypatch, login_id, code
):
    monkeypatch.setenv(read_token.ENV_VAR, _TOKEN)
    seen: list[dict] = []

    def fake(argv, **kwargs):
        env = kwargs.get("env", os.environ)
        seen.append(dict(env))
        account = 7 if env.get("GH_TOKEN") == _TOKEN else login_id
        return subprocess.CompletedProcess(argv, 0, json.dumps({"id": account}), "")

    monkeypatch.setattr(runner_mod.SubprocessRunner, "run", _REAL_RUN)
    monkeypatch.setattr(runner_mod.subprocess, "run", fake)
    result = run("check-config", "--config", str(config_file))
    assert result.exit_code == code, result.output
    assert _TOKEN not in result.output
    token_read, login_read = seen
    assert token_read["GH_TOKEN"] == _TOKEN
    assert "GH_TOKEN" not in login_read
    assert read_token.ENV_VAR not in login_read
    assert ("poll_read_token: environment" in result.output) is (code == 0)


def test_run_all_with_a_refused_token_exits_3_before_the_sweep__issue815(monkeypatch):
    monkeypatch.setenv(read_token.ENV_VAR, _TOKEN)
    seen: list[list[str]] = []

    def fake(argv, **kwargs):
        seen.append(argv)
        return subprocess.CompletedProcess(argv, 1, "", "HTTP 401: Bad credentials")

    monkeypatch.setattr(runner_mod.SubprocessRunner, "run", _REAL_RUN)
    monkeypatch.setattr(runner_mod.subprocess, "run", fake)
    result = run("run-all", "--orca", "/x/launcher", "--superclaude", "/x/program")
    assert result.exit_code == 3, result.output
    assert "gh_auth_failed" in result.output
    assert _TOKEN not in result.output
    assert len(seen) == 1


def test_run_all_does_not_probe_the_token_during_a_rate_wait__issue815(
    tmp_path, monkeypatch
):
    monkeypatch.setenv(read_token.ENV_VAR, _TOKEN)
    state = tmp_path / "state"
    state.mkdir()
    base = generate.Base(tmp_path / "cfg", state, tmp_path / "wt")
    dispatch._write_rate_wait(base, datetime.now(timezone.utc) + timedelta(hours=1))
    seen: list[list[str]] = []

    def fake(argv, **kwargs):
        seen.append(argv)
        return subprocess.CompletedProcess(argv, 1, "", "HTTP 401: Bad credentials")

    monkeypatch.setattr(runner_mod.SubprocessRunner, "run", _REAL_RUN)
    monkeypatch.setattr(runner_mod.subprocess, "run", fake)
    result = run(
        "run-all",
        "--config-dir",
        str(tmp_path / "cfg"),
        "--state-dir",
        str(state),
        "--orca",
        "/x/launcher",
        "--superclaude",
        "/x/program",
    )
    assert result.exit_code == 0, result.output
    assert "sweep: waiting until" in result.output
    assert seen == []
