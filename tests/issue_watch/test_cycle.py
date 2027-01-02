"""Tests for ``cycle``, part A: configuration, approvers file, filesystem check,
exit precedence and the deadline (plan step 6.5).

This part needs no fakes beyond ``tmp_path``, ``monkeypatch`` and ``FakeClock``.
Every test that could touch HOME or XDG_STATE_HOME runs under the autouse
fixture below (decision DF-39), and no case reads the real
``/proc/self/mountinfo`` (DF-52). Expected values are literals.
"""

from __future__ import annotations

import itertools
import json
import os
import re
import sys
import threading
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.issue_watch import (
    audit,
    cycle,
    github,
    launch,
    notice,
    predicates,
    record,
)
from superclaude.cli.issue_watch.launch import LaunchOutcome, RetryOutcome
from superclaude.cli.issue_watch.predicates import (
    ORCA_ID_PATTERN,
    ApproverSnapshot,
    format_utc,
    verdict,
)

from . import test_dispatch as dispatch_tests
from .conftest import (
    APPROVER_ID,
    CYCLE_NOW,
    FIXED_NOW,
    FOREIGN_ORIGIN_URL,
    ORCA_PATH,
    OWN_ID,
    OWN_LOGIN,
    T_APPROVED,
    T_TRIGGER,
    CrashingStore,
    FailingStore,
    FakeClock,
    FakeLauncher,
    FakeRunner,
    label_event,
    launched_outcome,
    load_fixture,
    make_config,
    make_deps,
    marker_comment,
    orca_id_at,
    role_reply,
    spawn_error_outcome,
    unknown_outcome,
)
from .conftest import result as command_result

NOW = datetime(2026, 11, 8, 12, 0, 0, tzinfo=timezone.utc)
PROJECT = "PVT_test_project_0001"

# The real reader, taken before the autouse fixture below replaces it, so that a
# test can run it against a file of its own (Gate C fix C-13).
_REAL_READ_MOUNTINFO = cycle._read_mountinfo

# One mountinfo line per case; field 5 is the mount point, the type follows " - ".
ROOT_LINE = "20 1 8:1 / / rw,relatime shared:1 - ext4 /dev/sda1 rw"


@pytest.fixture(autouse=True)
def _isolated_environment(tmp_path, monkeypatch):
    """Point HOME at tmp_path, unset XDG_STATE_HOME, and never read real /proc."""
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.delenv("XDG_STATE_HOME", raising=False)
    monkeypatch.setattr(cycle, "_read_mountinfo", lambda: ROOT_LINE + "\n")


def _expect(reason: str, fragment: str, fn, *args):
    """Call ``fn`` and require ``ConfigError(reason)`` whose detail holds ``fragment``."""
    with pytest.raises(cycle.ConfigError) as caught:
        fn(*args)
    assert caught.value.reason == reason
    assert fragment in caught.value.detail
    return caught.value


# ==============================================================================
# load_config
# ==============================================================================


def _write_config(tmp_path: Path, drop=(), **fields) -> Path:
    """A minimal valid config file with ``fields`` replacing or adding keys."""
    body = {
        "schema_version": 1,
        "project_id": PROJECT,
        "worktree": str(tmp_path / "wt"),
        "approvers_file": str(tmp_path / "approvers"),
    }
    body.update(fields)
    for key in drop:
        del body[key]
    path = tmp_path / "issue-watch.json"
    path.write_text(json.dumps(body), encoding="utf-8")
    return path


def test_load_config_minimal_applies_every_default__fr027(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
    config = cycle.load_config(_write_config(tmp_path))
    assert config == cycle.Config(
        enabled=False,
        trigger_label="issue-watch:trigger",
        approval_label="issue-field:Approved",
        project_id=PROJECT,
        owner_account_id=None,
        worktree=tmp_path / "wt",
        approvers_file=tmp_path / "approvers",
        state_dir=tmp_path / "xdg" / "superclaude" / "issue-watch",
    )


def test_load_config_fully_populated__fr027(tmp_path):
    path = _write_config(
        tmp_path,
        enabled=True,
        labels={"trigger": "go", "approval": "issue-field:Approved"},
        owner_account_id=42,
        state_dir=str(tmp_path / "state"),
    )
    assert cycle.load_config(path) == cycle.Config(
        enabled=True,
        trigger_label="go",
        approval_label="issue-field:Approved",
        project_id=PROJECT,
        owner_account_id=42,
        worktree=tmp_path / "wt",
        approvers_file=tmp_path / "approvers",
        state_dir=tmp_path / "state",
    )


def test_load_config_accepts_a_path_string_and_a_path_object__fr027(tmp_path):
    path = _write_config(tmp_path, state_dir=str(tmp_path / "s"))
    assert cycle.load_config(str(path)) == cycle.load_config(path)


def test_default_state_dir_without_xdg_uses_home__df13(tmp_path):
    config = cycle.load_config(_write_config(tmp_path))
    assert config.state_dir == (
        tmp_path / "home" / ".local" / "state" / "superclaude" / "issue-watch"
    )


def test_default_state_dir_empty_xdg_falls_back_to_home__df13(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_STATE_HOME", "")
    config = cycle.load_config(_write_config(tmp_path))
    assert config.state_dir == (
        tmp_path / "home" / ".local" / "state" / "superclaude" / "issue-watch"
    )


def test_default_state_dir_relative_xdg_is_config_invalid__df13(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_STATE_HOME", "relative/state")
    _expect(
        "config_invalid",
        "XDG_STATE_HOME is relative",
        cycle.load_config,
        _write_config(tmp_path),
    )


def test_explicit_state_dir_ignores_xdg__df13(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
    config = cycle.load_config(_write_config(tmp_path, state_dir=str(tmp_path / "own")))
    assert config.state_dir == tmp_path / "own"


def test_load_config_enabled_true_is_kept__fr027(tmp_path):
    assert cycle.load_config(_write_config(tmp_path, enabled=True)).enabled is True
    assert cycle.load_config(_write_config(tmp_path, enabled=False)).enabled is False


def test_load_config_owner_account_id_bounds_accepted__fr027(tmp_path):
    low = cycle.load_config(_write_config(tmp_path, owner_account_id=1))
    high = cycle.load_config(_write_config(tmp_path, owner_account_id=10**20 - 1))
    assert low.owner_account_id == 1
    assert high.owner_account_id == 99999999999999999999


def test_load_config_label_of_50_characters_is_accepted__fr027(tmp_path):
    config = cycle.load_config(_write_config(tmp_path, labels={"trigger": "t" * 50}))
    assert config.trigger_label == "t" * 50


# approvers_source (issue 900, Task 4)

SOURCE = {
    "repo": "IronbellyOrg/IronClaude",
    "branch": "integration",
    "path": ".github/issue-watch-approvers/IronClaude.txt",
}


def _source_config(tmp_path: Path, **source) -> Path:
    return _write_config(
        tmp_path, drop=("approvers_file",), approvers_source={**SOURCE, **source}
    )


def test_load_config_file_mode_has_no_source__issue900(tmp_path):
    config = cycle.load_config(_write_config(tmp_path))
    assert config.approvers_file == tmp_path / "approvers"
    assert config.approvers_source is None


def test_load_config_source_mode_parses_the_fields__issue900(tmp_path):
    config = cycle.load_config(_source_config(tmp_path))
    assert config.approvers_file is None
    assert config.approvers_source == cycle.ApproversSource(
        "IronbellyOrg/IronClaude",
        "integration",
        ".github/issue-watch-approvers/IronClaude.txt",
    )


def test_load_config_both_approvers_keys_are_refused__issue900(tmp_path):
    path = _write_config(tmp_path, approvers_source=SOURCE)
    _expect("config_invalid", "exactly one of", cycle.load_config, path)


def test_load_config_neither_approvers_key_is_refused__issue900(tmp_path):
    path = _write_config(tmp_path, drop=("approvers_file",))
    _expect("config_invalid", "approvers_source", cycle.load_config, path)


@pytest.mark.parametrize(
    ("override", "fragment"),
    [
        ({"repo": "not a repo"}, "repo"),
        ({"repo": 5}, "repo"),
        ({"branch": "refs/heads/x"}, "branch"),
        ({"branch": "a..b"}, "branch"),
        ({"branch": "-x"}, "branch"),
        ({"branch": "a b"}, "branch"),
        ({"branch": ""}, "branch"),
        ({"path": "other/IronClaude.txt"}, "path"),
        ({"path": ".github/issue-watch-approvers/../x.txt"}, "path"),
        ({"path": "/.github/issue-watch-approvers/x.txt"}, "path"),
        ({"path": ".github/issue-watch-approvers/x.md"}, "path"),
        ({"path": ".github/issue-watch-approvers/.txt"}, "path"),
        ({"path": 7}, "path"),
    ],
)
def test_load_config_bad_source_value_is_refused__issue900(
    tmp_path, override, fragment
):
    _expect(
        "config_invalid",
        fragment,
        cycle.load_config,
        _source_config(tmp_path, **override),
    )


@pytest.mark.parametrize("missing", ["repo", "branch", "path"])
def test_load_config_source_missing_a_subkey_is_refused__issue900(tmp_path, missing):
    body = {k: v for k, v in SOURCE.items() if k != missing}
    path = _write_config(tmp_path, drop=("approvers_file",), approvers_source=body)
    _expect("config_invalid", "exactly repo, branch", cycle.load_config, path)


def test_load_config_source_with_an_unknown_subkey_is_refused__issue900(tmp_path):
    path = _source_config(tmp_path, extra="x")
    _expect("config_invalid", "exactly repo, branch", cycle.load_config, path)


@pytest.mark.parametrize("value", [None, [], "x", 5])
def test_load_config_source_that_is_not_an_object_is_refused__issue900(tmp_path, value):
    path = _write_config(tmp_path, drop=("approvers_file",), approvers_source=value)
    _expect("config_invalid", "approvers_source", cycle.load_config, path)


def test_no_list_with_roles_on_loads_as_roles_only(tmp_path):
    path = _write_config(tmp_path, drop=("approvers_file",), approver_roles="on")
    config = cycle.load_config(path)
    assert config.roles_only and not config.retired_source_ignored
    assert (config.approvers_file, config.approvers_source) == (None, None)


def test_no_list_with_roles_off_is_refused(tmp_path):
    path = _write_config(tmp_path, drop=("approvers_file",), approver_roles="off")
    _expect("config_invalid", "approvers_file must be", cycle.load_config, path)
    _expect("config_invalid", "approvers_source", cycle.load_config, path)


@pytest.mark.parametrize("repo", [SOURCE["repo"], "ironbellyorg/ironclaude"])
def test_the_retired_source_is_ignored_with_roles_on(tmp_path, repo):
    path = _write_config(
        tmp_path,
        drop=("approvers_file",),
        approvers_source={**SOURCE, "repo": repo},
        approver_roles="on",
    )
    config = cycle.load_config(path)
    assert config.roles_only and config.retired_source_ignored


@pytest.mark.parametrize("roles", ["on", "off"])
@pytest.mark.parametrize(
    "change",
    [{"repo": "IronbellyOrg/Coder"}, {"branch": "master"}, {"branch": "Integration"}],
)
def test_any_other_source_is_refused(tmp_path, roles, change):
    path = _write_config(
        tmp_path,
        drop=("approvers_file",),
        approvers_source={**SOURCE, **change},
        approver_roles=roles,
        repo="IronbellyOrg/Coder",  # the watched repository is not IronClaude
    )
    _expect("config_invalid", "retired IronClaude list", cycle.load_config, path)


def test_load_config_refuses_a_real_approval_label__r35(tmp_path):
    """R35: the approval is the Approved field; a configured label never approves."""
    path = _write_config(tmp_path, labels={"approval": "issue-watch:approved"})
    with pytest.raises(cycle.ConfigError) as caught:
        cycle.load_config(path)
    assert caught.value.reason == "config_invalid"


def test_load_config_project_id_of_64_characters_is_accepted__fr027(tmp_path):
    pid = "PVT_" + "A" * 64
    assert cycle.load_config(_write_config(tmp_path, project_id=pid)).project_id == pid


INVALID_CONFIGS = [
    pytest.param({}, ("schema_version",), "schema_version", id="schema_missing"),
    pytest.param({"schema_version": True}, (), "schema_version", id="schema_bool_true"),
    pytest.param({"schema_version": 2}, (), "schema_version", id="schema_2"),
    pytest.param({"schema_version": 0}, (), "schema_version", id="schema_0"),
    pytest.param({"schema_version": "1"}, (), "schema_version", id="schema_string"),
    pytest.param({"schema_version": 1.0}, (), "schema_version", id="schema_float"),
    pytest.param({"enabled": "true"}, (), "enabled must be", id="enabled_string"),
    pytest.param({"enabled": 1}, (), "enabled must be", id="enabled_int"),
    pytest.param({"enabled": None}, (), "enabled must be", id="enabled_null"),
    pytest.param({"enable": True}, (), "unknown configuration key: enable", id="typo"),
    pytest.param(
        {"extra": 1, "enable": 2},
        (),
        "unknown configuration key: enable, extra",
        id="two_unknown_sorted",
    ),
    pytest.param({"labels": []}, (), "labels must be an object", id="labels_list"),
    pytest.param(
        {"labels": {"trigger_label": "x"}},
        (),
        "unknown labels key: trigger_label",
        id="unknown_label_key",
    ),
    pytest.param(
        {"labels": {"trigger": "same", "approval": "same"}},
        (),
        "must differ",
        id="labels_equal",
    ),
    pytest.param(
        {"labels": {"trigger": "issue-field:Approved"}},
        (),
        "must differ",
        id="trigger_equals_default_approval",
    ),
    pytest.param(
        {"labels": {"approval": "issue-watch:trigger"}},
        (),
        "must differ",
        id="approval_equals_default_trigger",
    ),
    pytest.param(
        {"labels": {"trigger": "x" * 51}}, (), "1 to 50", id="trigger_51_chars"
    ),
    pytest.param(
        {"labels": {"approval": "x" * 51}}, (), "labels.approval", id="approval_51"
    ),
    pytest.param({"labels": {"trigger": ""}}, (), "1 to 50", id="trigger_empty"),
    pytest.param({"labels": {"trigger": 5}}, (), "labels.trigger", id="trigger_int"),
    pytest.param(
        {"labels": {"trigger": "a\nb"}}, (), "control characters", id="trigger_newline"
    ),
    pytest.param(
        {"labels": {"approval": "a\tb"}}, (), "control characters", id="approval_tab"
    ),
    pytest.param(
        {"labels": {"trigger": "a\x7fb"}}, (), "control characters", id="trigger_del"
    ),
    pytest.param(
        {"labels": {"trigger": "a,b"}}, (), "comma or a quote", id="trigger_comma"
    ),
    pytest.param(
        {"labels": {"approval": 'a"b'}}, (), "comma or a quote", id="approval_quote"
    ),
    pytest.param(
        {"labels": {"trigger": "-flag"}}, (), "start with a dash", id="trigger_dash"
    ),
    pytest.param({}, ("project_id",), "project_id", id="project_missing"),
    pytest.param({"project_id": "PVX_abc"}, (), "project_id", id="project_prefix"),
    pytest.param({"project_id": "PVT_"}, (), "project_id", id="project_empty_tail"),
    pytest.param(
        {"project_id": "PVT_" + "A" * 65}, (), "project_id", id="project_65_tail"
    ),
    pytest.param({"project_id": "PVT_a b"}, (), "project_id", id="project_space"),
    pytest.param({"project_id": "PVT_abc\n"}, (), "project_id", id="project_newline"),
    pytest.param({"project_id": 7}, (), "project_id", id="project_int"),
    pytest.param({"owner_account_id": True}, (), "owner_account_id", id="owner_bool"),
    pytest.param({"owner_account_id": 0}, (), "owner_account_id", id="owner_zero"),
    pytest.param({"owner_account_id": -5}, (), "owner_account_id", id="owner_negative"),
    pytest.param(
        {"owner_account_id": 10**20}, (), "owner_account_id", id="owner_10_pow_20"
    ),
    pytest.param(
        {"owner_account_id": "1001"}, (), "owner_account_id", id="owner_string"
    ),
    pytest.param({"owner_account_id": 1.5}, (), "owner_account_id", id="owner_float"),
    pytest.param({"owner_account_id": None}, (), "owner_account_id", id="owner_null"),
    pytest.param({}, ("worktree",), "worktree must be", id="worktree_missing"),
    pytest.param({"worktree": "wt"}, (), "worktree must be", id="worktree_relative"),
    pytest.param({"worktree": ""}, (), "worktree must be", id="worktree_empty"),
    pytest.param(
        {"worktree": "~/wt"},
        (),
        "worktree must be an absolute path",
        id="worktree_tilde",
    ),
    pytest.param({"worktree": "/a\0b"}, (), "worktree must be", id="worktree_nul"),
    pytest.param({"worktree": 5}, (), "worktree must be", id="worktree_int"),
    pytest.param(
        {}, ("approvers_file",), "approvers_file must be", id="approvers_missing"
    ),
    pytest.param(
        {"approvers_file": "approvers"},
        (),
        "approvers_file must be",
        id="approvers_rel",
    ),
    pytest.param(
        {"approvers_file": "~/approvers"},
        (),
        "approvers_file must be an absolute path",
        id="approvers_tilde",
    ),
    pytest.param(
        {"state_dir": "state"}, (), "state_dir must be an absolute", id="state_relative"
    ),
    pytest.param(
        {"state_dir": "~/.local/state/x"},
        (),
        "state_dir must be an absolute path",
        id="state_tilde",
    ),
    pytest.param({"state_dir": ""}, (), "state_dir must be", id="state_empty"),
    pytest.param({"state_dir": None}, (), "state_dir must be", id="state_null"),
]


@pytest.mark.parametrize(("fields", "drop", "fragment"), INVALID_CONFIGS)
def test_load_config_rejects_invalid_rule__fr027_df13_df20(
    tmp_path, fields, drop, fragment
):
    path = _write_config(tmp_path, drop=drop, **fields)
    _expect("config_invalid", fragment, cycle.load_config, path)


def test_load_config_does_not_expand_tilde_via_home__df13(tmp_path, monkeypatch):
    # HOME has a real directory, yet "~/wt" must still fail the absolute rule.
    (tmp_path / "home" / "wt").mkdir(parents=True)
    path = _write_config(tmp_path, worktree="~/wt")
    _expect(
        "config_invalid", "worktree must be an absolute path", cycle.load_config, path
    )


def test_load_config_missing_file__fr027(tmp_path):
    _expect(
        "config_invalid",
        "missing or is not valid JSON",
        cycle.load_config,
        tmp_path / "absent.json",
    )


def test_load_config_directory_in_place_of_file__fr027(tmp_path):
    _expect(
        "config_invalid", "missing or is not valid JSON", cycle.load_config, tmp_path
    )


@pytest.mark.parametrize("text", ["", "{", "not json", "{'a': 1}", "{} {}"])
def test_load_config_non_json__fr027(tmp_path, text):
    path = tmp_path / "bad.json"
    path.write_text(text, encoding="utf-8")
    _expect("config_invalid", "missing or is not valid JSON", cycle.load_config, path)


def test_load_config_invalid_utf8__fr027(tmp_path):
    path = tmp_path / "bad.json"
    path.write_bytes(b'{"schema_version": 1, "x": "\xff\xfe"}')
    _expect("config_invalid", "missing or is not valid JSON", cycle.load_config, path)


def test_load_config_deeply_nested_json_is_config_invalid__fr027(tmp_path):
    path = tmp_path / "deep.json"
    path.write_text("[" * 100000 + "]" * 100000, encoding="utf-8")
    _expect("config_invalid", "missing or is not valid JSON", cycle.load_config, path)


@pytest.mark.parametrize("text", ["[]", '"text"', "7", "null", "true"])
def test_load_config_top_level_not_an_object__fr027(tmp_path, text):
    path = tmp_path / "bad.json"
    path.write_text(text, encoding="utf-8")
    _expect("config_invalid", "must be a JSON object", cycle.load_config, path)


def test_load_config_error_detail_never_echoes_the_value__fr027(tmp_path):
    secret = "SECRET-PROJECT-VALUE"  # pragma: allowlist secret
    path = _write_config(tmp_path, project_id=secret)
    error = _expect("config_invalid", "project_id", cycle.load_config, path)
    assert secret not in error.detail
    assert secret not in str(error)


# ==============================================================================
# fs_type_of and the network-filesystem check (DF-23, DF-52, DF-53)
# ==============================================================================


def _mnt(mount_point: str, fstype: str, optional: str = "") -> str:
    """A mountinfo line mounting ``fstype`` on ``mount_point``."""
    tail = f" {optional}" if optional else ""
    return f"36 20 0:30 / {mount_point} rw,noatime{tail} - {fstype} src rw"


def test_fs_type_of_decodes_an_escaped_space__df23():
    text = ROOT_LINE + "\n" + _mnt(r"/zz-mnt/my\040share", "nfs4") + "\n"
    assert cycle.fs_type_of("/zz-mnt/my share/state", text) == "nfs4"
    assert cycle.fs_type_of("/zz-mnt/my", text) == "ext4"


def test_fs_type_of_decodes_tab_newline_and_backslash__df23():
    text = "\n".join(
        [
            ROOT_LINE,
            _mnt(r"/zz-mnt/a\011b", "cifs"),
            _mnt(r"/zz-mnt/c\012d", "9p"),
            _mnt(r"/zz-mnt/e\134f", "nfs"),
        ]
    )
    assert cycle.fs_type_of("/zz-mnt/a\tb/x", text) == "cifs"
    assert cycle.fs_type_of("/zz-mnt/c\nd/x", text) == "9p"
    assert cycle.fs_type_of("/zz-mnt/e\\f/x", text) == "nfs"
    # The still-escaped text is not a mount point of that path.
    assert cycle.fs_type_of(r"/zz-mnt/e\134f/x", text) == "ext4"


def test_fs_type_of_longest_mount_point_prefix_wins__df23():
    text = "\n".join(
        [
            ROOT_LINE,
            _mnt("/zz-data", "nfs"),
            _mnt("/zz-data/local", "ext4"),
            _mnt("/zz-data/local/deep", "cifs"),
        ]
    )
    assert cycle.fs_type_of("/zz-data/x", text) == "nfs"
    assert cycle.fs_type_of("/zz-data/local/x", text) == "ext4"
    assert cycle.fs_type_of("/zz-data/local/deep/y", text) == "cifs"
    assert cycle.fs_type_of("/zz-other/y", text) == "ext4"


def test_fs_type_of_longest_wins_regardless_of_line_order__df23():
    text = "\n".join(
        [_mnt("/zz-data/local", "ext4"), _mnt("/zz-data", "nfs"), ROOT_LINE]
    )
    assert cycle.fs_type_of("/zz-data/local/x", text) == "ext4"
    assert cycle.fs_type_of("/zz-data/x", text) == "nfs"


def test_fs_type_of_prefix_must_end_at_a_path_boundary__df23():
    text = ROOT_LINE + "\n" + _mnt("/zz-mnt/state", "nfs")
    assert cycle.fs_type_of("/zz-mnt/state", text) == "nfs"
    assert cycle.fs_type_of("/zz-mnt/state/sub", text) == "nfs"
    assert cycle.fs_type_of("/zz-mnt/stateful/sub", text) == "ext4"
    assert cycle.fs_type_of("/zz-mnt", text) == "ext4"


def test_fs_type_of_later_line_wins_a_tie__df23():
    text = "\n".join([ROOT_LINE, _mnt("/zz-data", "ext4"), _mnt("/zz-data", "nfs4")])
    assert cycle.fs_type_of("/zz-data/x", text) == "nfs4"


def test_fs_type_of_reads_the_type_after_optional_fields__df23():
    text = _mnt("/zz-data", "fuse.sshfs", optional="shared:7 master:3 propagate_from:2")
    assert cycle.fs_type_of("/zz-data/x", text) == "fuse.sshfs"


def test_fs_type_of_no_match_is_none__df23():
    assert cycle.fs_type_of("/zz-other/x", _mnt("/zz-data", "nfs")) is None
    assert cycle.fs_type_of("/zz-other/x", "") is None


def test_fs_type_of_ignores_malformed_lines__df23():
    text = "\n".join(
        [
            "garbage",
            "36 20 0:30 / /zz-data rw",  # no separator
            "36 20 0:30 / /zz-data rw -",  # separator but no type
            "1 2 3",
            _mnt("/zz-data", "nfs"),
        ]
    )
    assert cycle.fs_type_of("/zz-data/x", text) == "nfs"
    only_bad = "36 20 0:30 / /zz-data rw -"
    assert cycle.fs_type_of("/zz-data/x", only_bad) is None


def test_fs_type_of_follows_symlinks_in_the_path__df23(tmp_path):
    real = tmp_path.resolve() / "real"
    real.mkdir()
    (tmp_path / "link").symlink_to(real)
    text = ROOT_LINE + "\n" + _mnt(str(real), "nfs")
    assert cycle.fs_type_of(tmp_path / "link" / "sub", text) == "nfs"
    assert cycle.fs_type_of(real / "sub", text) == "nfs"


def test_network_fs_deny_set_is_the_design_list__df23():
    assert cycle.NETWORK_FS_TYPES == frozenset(
        {"nfs", "nfs4", "cifs", "smb3", "sshfs", "fuse.sshfs", "9p"}
    )


def _mounted_state_config(tmp_path, monkeypatch, fstype: str) -> Path:
    text = ROOT_LINE + "\n" + _mnt("/zz-mnt/state", fstype) + "\n"
    monkeypatch.setattr(cycle, "_read_mountinfo", lambda: text)
    return _write_config(tmp_path, state_dir="/zz-mnt/state/issue-watch")


@pytest.mark.parametrize(
    "fstype", ["nfs", "nfs4", "cifs", "smb3", "sshfs", "fuse.sshfs", "9p"]
)
def test_load_config_refuses_each_deny_listed_filesystem__df23_df53(
    tmp_path, monkeypatch, fstype
):
    path = _mounted_state_config(tmp_path, monkeypatch, fstype)
    _expect("config_invalid", "network filesystem", cycle.load_config, path)


@pytest.mark.parametrize(
    "fstype", ["tmpfs", "ext4", "xfs", "btrfs", "overlay", "fuse", "fuse.gocryptfs"]
)
def test_load_config_allows_other_filesystems__df23_df53(tmp_path, monkeypatch, fstype):
    path = _mounted_state_config(tmp_path, monkeypatch, fstype)
    assert cycle.load_config(path).state_dir == Path("/zz-mnt/state/issue-watch")


def test_load_config_refuses_a_default_state_dir_on_a_network_fs__df53(
    tmp_path, monkeypatch
):
    text = ROOT_LINE + "\n" + _mnt("/zz-mnt/state", "nfs4") + "\n"
    monkeypatch.setattr(cycle, "_read_mountinfo", lambda: text)
    monkeypatch.setenv("XDG_STATE_HOME", "/zz-mnt/state")
    _expect(
        "config_invalid",
        "network filesystem",
        cycle.load_config,
        _write_config(tmp_path),
    )


def test_load_config_skips_the_check_when_mountinfo_is_unreadable__df52(
    tmp_path, monkeypatch
):
    monkeypatch.setattr(cycle, "_read_mountinfo", lambda: None)
    path = _write_config(tmp_path, state_dir="/zz-mnt/state/issue-watch")
    assert cycle.load_config(path).state_dir == Path("/zz-mnt/state/issue-watch")


def test_load_config_uses_the_monkeypatched_reader_not_proc__df52(
    tmp_path, monkeypatch
):
    calls: list[int] = []

    def reader():
        calls.append(1)
        return ROOT_LINE

    monkeypatch.setattr(cycle, "_read_mountinfo", reader)
    cycle.load_config(_write_config(tmp_path))
    assert calls == [1]


def test_load_config_checks_nothing_after_a_field_error__df52(tmp_path, monkeypatch):
    calls: list[int] = []
    monkeypatch.setattr(cycle, "_read_mountinfo", lambda: calls.append(1))
    path = _write_config(tmp_path, project_id="bad")
    _expect("config_invalid", "project_id", cycle.load_config, path)
    assert calls == []


# ==============================================================================
# check_platform
# ==============================================================================


def test_check_platform_linux_passes__fr027(monkeypatch):
    monkeypatch.setattr(sys, "platform", "linux")
    assert cycle.check_platform() is None


@pytest.mark.parametrize("name", ["darwin", "win32", "freebsd14", "cygwin", "linux2x"])
def test_check_platform_other_systems_are_refused__fr027(monkeypatch, name):
    monkeypatch.setattr(sys, "platform", name)
    error = _expect("platform_unsupported", "Linux only", cycle.check_platform)
    assert cycle.exit_for(error.reason) == 2


# ==============================================================================
# validate_approvers
# ==============================================================================


def _approvers(tmp_path: Path, content, mode: int = 0o600, name: str = "ap") -> Path:
    path = tmp_path / name
    path.write_bytes(content if isinstance(content, bytes) else content.encode())
    path.chmod(mode)
    return path


def test_validate_approvers_reads_ids__fr027(tmp_path):
    path = _approvers(tmp_path, "1001\n2002\n3003\n")
    assert cycle.validate_approvers(path) == frozenset({1001, 2002, 3003})


def test_validate_approvers_returns_a_frozenset__fr027(tmp_path):
    result = cycle.validate_approvers(_approvers(tmp_path, "1\n"))
    assert type(result) is frozenset
    assert result == frozenset({1})


def test_validate_approvers_accepts_a_str_path_and_no_final_newline__fr027(tmp_path):
    path = _approvers(tmp_path, "7\n8")
    assert cycle.validate_approvers(str(path)) == frozenset({7, 8})


def test_validate_approvers_ignores_comments_and_blank_lines__fr027(tmp_path):
    path = _approvers(tmp_path, "# header\n\n1001\n   \n#2002\n\n3003\n# trailing\n")
    assert cycle.validate_approvers(path) == frozenset({1001, 3003})


def test_validate_approvers_collapses_duplicates__fr027(tmp_path):
    path = _approvers(tmp_path, "5\n5\n6\n5\n")
    assert cycle.validate_approvers(path) == frozenset({5, 6})


def test_validate_approvers_accepts_a_20_digit_id__fr027(tmp_path):
    path = _approvers(tmp_path, "12345678901234567890\n")
    assert cycle.validate_approvers(path) == frozenset({12345678901234567890})


def test_validate_approvers_rejects_a_21_digit_id__fr027(tmp_path):
    path = _approvers(tmp_path, "123456789012345678901\n")
    _expect("approvers_invalid", "not an account id", cycle.validate_approvers, path)


@pytest.mark.parametrize(
    "line",
    [
        "0",
        "0123",
        "00",
        "-5",
        "+5",
        "1e3",
        "0x10",
        "octocat",
        "owner-login",
        "12 34",
        "1001 ",
        " 1001",
        "1001\r",
        "１２３",  # full-width digits
        "1_000",
    ],
)
def test_validate_approvers_rejects_a_bad_line__fr027(tmp_path, line):
    path = _approvers(tmp_path, f"1001\n{line}\n")
    _expect("approvers_invalid", "not an account id", cycle.validate_approvers, path)


def test_validate_approvers_one_bad_line_voids_the_whole_file__fr027(tmp_path):
    path = _approvers(tmp_path, "1001\n2002\noctocat\n3003\n")
    _expect("approvers_invalid", "not an account id", cycle.validate_approvers, path)


@pytest.mark.parametrize("content", ["", "\n", "\n\n   \n", "# only a comment\n"])
def test_validate_approvers_empty_after_filtering__fr027(tmp_path, content):
    path = _approvers(tmp_path, content)
    _expect("approvers_invalid", "no account id", cycle.validate_approvers, path)


@pytest.mark.parametrize("mode", [0o664, 0o620, 0o602, 0o666, 0o777, 0o660, 0o606])
def test_validate_approvers_group_or_other_writable__fr027(tmp_path, mode):
    path = _approvers(tmp_path, "1001\n", mode=mode)
    _expect("approvers_invalid", "writable", cycle.validate_approvers, path)


@pytest.mark.parametrize("mode", [0o600, 0o400, 0o640, 0o644, 0o444, 0o604])
def test_validate_approvers_readable_modes_are_accepted__fr027(tmp_path, mode):
    path = _approvers(tmp_path, "1001\n", mode=mode)
    assert cycle.validate_approvers(path) == frozenset({1001})


def test_validate_approvers_owned_by_another_user__fr027(tmp_path, monkeypatch):
    path = _approvers(tmp_path, "1001\n", mode=0o644)
    real_euid = os.geteuid()
    monkeypatch.setattr(os, "geteuid", lambda: real_euid + 1)
    _expect("approvers_invalid", "not owned", cycle.validate_approvers, path)


def test_validate_approvers_owner_matches_the_effective_uid__fr027(
    tmp_path, monkeypatch
):
    path = _approvers(tmp_path, "1001\n")
    owner = os.lstat(path).st_uid
    monkeypatch.setattr(os, "geteuid", lambda: owner)
    assert cycle.validate_approvers(path) == frozenset({1001})


def test_validate_approvers_missing_file__fr027(tmp_path):
    _expect(
        "approvers_invalid",
        "missing or unreadable",
        cycle.validate_approvers,
        tmp_path / "absent",
    )


def test_validate_approvers_symlink_is_refused__fr027(tmp_path):
    real = _approvers(tmp_path, "1001\n", name="real")
    link = tmp_path / "link"
    link.symlink_to(real)
    _expect("approvers_invalid", "not a regular file", cycle.validate_approvers, link)


def test_validate_approvers_directory_is_refused__fr027(tmp_path):
    _expect(
        "approvers_invalid", "not a regular file", cycle.validate_approvers, tmp_path
    )


def test_validate_approvers_invalid_utf8__fr027(tmp_path):
    path = _approvers(tmp_path, b"1001\n\xff\xfe\n")
    _expect("approvers_invalid", "UTF-8", cycle.validate_approvers, path)


def test_validate_approvers_exactly_one_mib_is_accepted__fr027(tmp_path):
    content = b"1\n" * (512 * 1024)
    assert len(content) == 1024 * 1024
    path = _approvers(tmp_path, content)
    assert cycle.validate_approvers(path) == frozenset({1})


def test_validate_approvers_one_byte_over_a_mib_is_refused__fr027(tmp_path):
    content = b"1\n" * (512 * 1024) + b"\n"
    assert len(content) == 1024 * 1024 + 1
    path = _approvers(tmp_path, content)
    _expect("approvers_invalid", "too large", cycle.validate_approvers, path)


@pytest.mark.skipif(os.geteuid() == 0, reason="root reads an unreadable file")
def test_validate_approvers_unreadable_file__fr027(tmp_path):
    path = _approvers(tmp_path, "1001\n", mode=0o200)
    _expect("approvers_invalid", "cannot be read", cycle.validate_approvers, path)


def test_validate_approvers_error_detail_never_echoes_the_content__fr027(tmp_path):
    path = _approvers(tmp_path, "SECRET-LOGIN\n")
    error = _expect(
        "approvers_invalid", "not an account id", cycle.validate_approvers, path
    )
    assert "SECRET-LOGIN" not in error.detail
    assert "SECRET-LOGIN" not in str(error)


# parse_approvers: the text half of validate_approvers (issue 900, Task 2)


def test_parse_approvers_reads_ids__issue900():
    result = cycle.parse_approvers(b"1001\n2002\n3003\n")
    assert type(result) is frozenset
    assert result == frozenset({1001, 2002, 3003})


def test_parse_approvers_skips_blank_and_comment_lines__issue900():
    data = b"# header\n\n1001\n   \n#2002\n3003\n"
    assert cycle.parse_approvers(data) == frozenset({1001, 3003})


def test_parse_approvers_rejects_a_line_that_is_not_an_id__issue900():
    _expect(
        "approvers_invalid", "not an account id", cycle.parse_approvers, b"1\nbob\n"
    )


def test_parse_approvers_zero_ids_depends_on_allow_empty__issue900():
    _expect("approvers_invalid", "no account id", cycle.parse_approvers, b"# only\n")
    assert cycle.parse_approvers(b"# only\n", allow_empty=True) == frozenset()


def test_parse_approvers_more_than_one_mib_is_refused__issue900():
    _expect(
        "approvers_invalid",
        "too large",
        cycle.parse_approvers,
        b"1\n" * (512 * 1024) + b"\n",
    )


def test_parse_approvers_invalid_utf8_is_refused__issue900():
    _expect("approvers_invalid", "UTF-8", cycle.parse_approvers, b"1001\n\xff\xfe\n")


def test_parse_approvers_detail_never_holds_input_text__issue900():
    for data in (b"SECRET-LOGIN\n", b"1\n\xffSECRET-LOGIN\n"):
        error = _expect("approvers_invalid", "", cycle.parse_approvers, data)
        assert "SECRET-LOGIN" not in error.detail
        assert "SECRET-LOGIN" not in str(error)


def _before_first_open(monkeypatch, action):
    """Run ``action`` just before the first ``os.open`` of the code under test.

    Models a writer to a writable parent directory who acts between the code's
    ``lstat`` and its ``open``. Returns the descriptors ``os.open`` handed out.
    """
    real_open = os.open
    opened: list[int] = []

    def racing_open(path, flags, *args, **kwargs):
        if not opened:
            action()
        fd = real_open(path, flags, *args, **kwargs)
        opened.append(fd)
        return fd

    monkeypatch.setattr(cycle.os, "open", racing_open)
    return opened


_REAL_FSTAT = os.fstat  # a test may patch ``os.fstat``; this probe must not


def _is_closed(fd: int) -> bool:
    try:
        _REAL_FSTAT(fd)
    except OSError:
        return True
    return False


@pytest.mark.parametrize("hostile_mode", [0o600, 0o664])
def test_validate_approvers_refuses_a_file_swapped_between_lstat_and_open__fr027_nfr010(
    tmp_path, monkeypatch, hostile_mode
):
    path = _approvers(tmp_path, "1001\n")
    hostile = _approvers(tmp_path, "9999\n", mode=hostile_mode, name="hostile")
    assert os.lstat(hostile).st_ino != os.lstat(path).st_ino
    _before_first_open(monkeypatch, lambda: os.replace(hostile, path))
    error = _expect("approvers_invalid", "changed", cycle.validate_approvers, path)
    assert "9999" not in error.detail
    assert str(path) not in error.detail


def test_validate_approvers_refuses_a_mode_widened_between_lstat_and_open__fr027_nfr010(
    tmp_path, monkeypatch
):
    path = _approvers(tmp_path, "1001\n")
    _before_first_open(monkeypatch, lambda: path.chmod(0o666))
    _expect("approvers_invalid", "writable", cycle.validate_approvers, path)


def test_validate_approvers_untouched_file_is_still_accepted_with_open_patched__fr027_nfr010(
    tmp_path, monkeypatch
):
    path = _approvers(tmp_path, "1001\n2002\n")
    opened = _before_first_open(monkeypatch, lambda: None)
    assert cycle.validate_approvers(path) == frozenset({1001, 2002})
    assert len(opened) == 1 and _is_closed(opened[0])


@pytest.mark.parametrize("how", ["swapped", "widened"])
def test_validate_approvers_closes_the_descriptor_when_it_refuses__fr027_nfr010(
    tmp_path, monkeypatch, how
):
    path = _approvers(tmp_path, "1001\n")
    hostile = _approvers(tmp_path, "9999\n", name="hostile")
    action = (
        (lambda: os.replace(hostile, path))
        if how == "swapped"
        else (lambda: path.chmod(0o666))
    )
    opened = _before_first_open(monkeypatch, action)
    _expect("approvers_invalid", "", cycle.validate_approvers, path)
    assert len(opened) == 1 and _is_closed(opened[0])


_REAL_OPEN = os.open  # a test may patch ``os.open``; the FIFO release must not race


def _run_validate_approvers_with_a_deadline(path, deadline: float = 2.0):
    """Run ``validate_approvers`` in a daemon thread; return ``(thread, outcome)``.

    ``outcome`` gets ``"result"`` or ``"error"`` once the call ends. A call that
    blocks (a FIFO opened without ``O_NONBLOCK``) leaves the thread alive.
    """
    outcome: dict[str, object] = {}

    def target():
        try:
            outcome["result"] = cycle.validate_approvers(path)
        except BaseException as exc:  # noqa: BLE001 - recorded for the assertion
            outcome["error"] = exc

    thread = threading.Thread(target=target, daemon=True)
    thread.start()
    thread.join(timeout=deadline)
    return thread, outcome


def _release_blocked_fifo_open(path, thread) -> None:
    """Unblock a thread stuck opening FIFO ``path`` so no thread or fd leaks."""
    if thread.is_alive():
        fd = _REAL_OPEN(path, os.O_RDWR | os.O_NONBLOCK)
        os.close(fd)
        thread.join(timeout=5)


def test_validate_approvers_refuses_a_file_swapped_for_a_fifo_without_hanging__fr027_nfr010(
    tmp_path, monkeypatch
):
    path = _approvers(tmp_path, "1001\n")

    def swap_for_fifo():
        os.unlink(path)
        os.mkfifo(path, 0o600)

    _before_first_open(monkeypatch, swap_for_fifo)
    thread, outcome = _run_validate_approvers_with_a_deadline(path)
    try:
        assert not thread.is_alive(), "validate_approvers hung opening a FIFO"
    finally:
        _release_blocked_fifo_open(path, thread)
    error = outcome.get("error")
    assert isinstance(error, cycle.ConfigError)
    assert error.reason == "approvers_invalid"


def test_validate_approvers_fifo_from_the_start_is_refused_without_hanging__fr027_nfr010(
    tmp_path,
):
    path = tmp_path / "ap-fifo"
    os.mkfifo(path, 0o600)
    thread, outcome = _run_validate_approvers_with_a_deadline(path)
    try:
        assert not thread.is_alive(), "validate_approvers hung on a FIFO"
    finally:
        _release_blocked_fifo_open(path, thread)
    error = outcome.get("error")
    assert isinstance(error, cycle.ConfigError)
    assert error.reason == "approvers_invalid"
    assert "not a regular file" in error.detail


def test_validate_approvers_closes_the_descriptor_when_fstat_fails__fr027_nfr010(
    tmp_path, monkeypatch
):
    path = _approvers(tmp_path, "1001\n")
    opened = _before_first_open(monkeypatch, lambda: None)

    def broken_fstat(fd):
        if fd in opened:  # only the descriptor under test, not pytest's own fstat
            raise OSError("fstat failed")
        return _REAL_FSTAT(fd)

    monkeypatch.setattr(cycle.os, "fstat", broken_fstat)
    _expect("approvers_invalid", "", cycle.validate_approvers, path)
    assert len(opened) == 1 and _is_closed(opened[0])


def test_approvers_summary_gives_mtime_and_count__fr027(tmp_path):
    path = _approvers(tmp_path, "1001\n2002\n2002\n")
    stamp = datetime(2026, 5, 6, 7, 8, 9, tzinfo=timezone.utc).timestamp()
    os.utime(path, (stamp, stamp))
    assert cycle.approvers_summary(path) == ("2026-05-06T07:08:09Z", 2)


# ==============================================================================
# validate_setup
# ==============================================================================


def test_validate_setup_returns_the_approver_ids__fr027(tmp_path):
    config = make_config(tmp_path)
    assert cycle.validate_setup(config) == frozenset({1001})


def test_validate_setup_missing_worktree__fr027(tmp_path):
    config = make_config(tmp_path, worktree=tmp_path / "no-such-dir")
    _expect(
        "worktree_invalid", "not an existing directory", cycle.validate_setup, config
    )


def test_validate_setup_worktree_is_a_file__fr027(tmp_path):
    plain = tmp_path / "a-file"
    plain.write_text("x", encoding="utf-8")
    config = make_config(tmp_path, worktree=plain)
    _expect(
        "worktree_invalid", "not an existing directory", cycle.validate_setup, config
    )


def test_validate_setup_checks_the_worktree_before_the_approvers__fr027(tmp_path):
    config = make_config(
        tmp_path,
        worktree=tmp_path / "no-such-dir",
        approvers_file=tmp_path / "no-such-approvers",
    )
    _expect("worktree_invalid", "worktree", cycle.validate_setup, config)


def test_validate_setup_bad_approvers_with_a_good_worktree__fr027(tmp_path):
    bad = _approvers(tmp_path, "octocat\n", name="bad")
    config = make_config(tmp_path, approvers_file=bad)
    _expect("approvers_invalid", "not an account id", cycle.validate_setup, config)


@pytest.mark.parametrize("value", ["yes", "ON", "On", True, 1, None, ["on"]])
def test_load_config_rejects_a_bad_approver_roles__t_cfg(tmp_path, value):
    path = _write_config(tmp_path, approver_roles=value)
    _expect("config_invalid", "approver_roles", cycle.load_config, path)


def test_load_config_approver_roles_values__t_cfg(tmp_path):
    assert cycle.load_config(_write_config(tmp_path)).approver_roles is False
    off = _write_config(tmp_path, approver_roles="off")
    assert cycle.load_config(off).approver_roles is False
    on = _write_config(tmp_path, approver_roles="on")
    assert cycle.load_config(on).approver_roles is True


@pytest.mark.parametrize("value", ["true", 1, 0, None, "on"])
def test_load_config_rejects_a_bad_launch_account_allowed__t_cfg(tmp_path, value):
    path = _write_config(tmp_path, approval_launch_account_allowed=value)
    _expect(
        "config_invalid", "approval_launch_account_allowed", cycle.load_config, path
    )


def test_load_config_launch_account_allowed_values__t_cfg(tmp_path):
    absent = cycle.load_config(_write_config(tmp_path))
    assert absent.approval_launch_account_allowed is True  # the default
    on = _write_config(tmp_path, approval_launch_account_allowed=True)
    assert cycle.load_config(on).approval_launch_account_allowed is True
    off = _write_config(tmp_path, approval_launch_account_allowed=False)
    assert cycle.load_config(off).approval_launch_account_allowed is False  # opt-out


def test_load_config_unknown_key_is_still_refused_with_the_new_keys__t_cfg(tmp_path):
    path = _write_config(tmp_path, approver_roles="on", approver_role="on")
    _expect("config_invalid", "unknown", cycle.load_config, path)


def test_validate_approvers_allow_empty__t_cfg(tmp_path):
    empty = _approvers(tmp_path, "", name="empty")
    comments = _approvers(tmp_path, "# only\n\n", name="comments")
    for path in (empty, comments):
        _expect("approvers_invalid", "no account id", cycle.validate_approvers, path)
        result = cycle.validate_approvers(path, allow_empty=True)
        assert result == frozenset()
        assert type(result) is frozenset


def test_validate_approvers_allow_empty_keeps_the_other_refusals__t_cfg(tmp_path):
    bad = _approvers(tmp_path, "12x\n", name="bad")
    writable = _approvers(tmp_path, "5\n", mode=0o660, name="writable")
    target = _approvers(tmp_path, "5\n", name="target")
    link = tmp_path / "link"
    link.symlink_to(target)
    for allow in (False, True):
        _expect(
            "approvers_invalid",
            "not an account id",
            lambda p, a=allow: cycle.validate_approvers(p, allow_empty=a),
            bad,
        )
        for path in (writable, link):
            with pytest.raises(cycle.ConfigError) as caught:
                cycle.validate_approvers(path, allow_empty=allow)
            assert caught.value.reason == "approvers_invalid"


def test_approvers_summary_passes_allow_empty__t_cfg(tmp_path):
    path = _approvers(tmp_path, "# none\n", name="none")
    assert cycle.approvers_summary(path, allow_empty=True)[1] == 0
    _expect("approvers_invalid", "no account id", cycle.approvers_summary, path)


def test_validate_setup_empty_file_depends_on_approver_roles__t_cfg(tmp_path):
    comments = _approvers(tmp_path, "# nobody\n", name="comments")
    on = make_config(tmp_path, approvers_file=comments, approver_roles=True)
    assert cycle.validate_setup(on) == frozenset()
    off = make_config(tmp_path, approvers_file=comments)
    _expect("approvers_invalid", "no account id", cycle.validate_setup, off)


def test_approver_policy_fields__t_cfg(tmp_path):
    config = make_config(
        tmp_path,
        repo="IronbellyGroup/repo",
        approval_excluded_ids=frozenset({9}),
        approver_roles=True,
        approval_launch_account_allowed=False,
    )
    policy = cycle.approver_policy(config, frozenset({1, 2}), launch_ids=frozenset({3}))
    assert policy.repo == "IronbellyGroup/repo"
    assert policy.static_ids == frozenset({1, 2})
    assert policy.excluded_ids == frozenset({9})
    assert policy.launch_ids == frozenset({3})
    assert policy.role_rule == "on"
    assert policy.launch_by_role is False  # the explicit opt-out
    plain = cycle.approver_policy(
        make_config(tmp_path), frozenset(), launch_ids=frozenset()
    )
    assert plain.role_rule == "off"
    assert plain.launch_by_role is True  # the default


def test_validate_setup_reasons_exit_2__fr027():
    assert cycle.exit_for("worktree_invalid") == 2
    assert cycle.exit_for("approvers_invalid") == 2
    assert cycle.exit_for("config_invalid") == 2
    assert cycle.exit_for("platform_unsupported") == 2


def test_approvers_reasons_exit_codes__issue900():
    assert cycle.exit_for("approvers_unreadable") == 3
    assert cycle.exit_for("approvers_invalid") == 2
    assert cycle.exit_for("approvers_stale") == 0
    assert cycle.exit_for("store_size_limit") == 0
    assert cycle.resolve_exit(frozenset({3})) == 3
    assert cycle.resolve_exit(frozenset({3, 2})) == 2


# ==============================================================================
# load_approvers (issue 900, Task 6)
# ==============================================================================

SRC_COMMIT = "c" * 40
SRC = cycle.ApproversSource(
    "IronbellyOrg/IronClaude",
    "integration",
    ".github/issue-watch-approvers/IronClaude.txt",
)
SRC_ARGV = tuple(github.argv_approvers_source(SRC.repo, SRC.branch, SRC.path))
LIST_TEXT = "# list\n1001\n2002\n"
CACHE_NAME = cycle.APPROVERS_CACHE_FILE


def _src_config(tmp_path: Path, roles: bool = False) -> cycle.Config:
    (tmp_path / "state").mkdir(exist_ok=True)
    return make_config(
        tmp_path, approvers_file=None, approvers_source=SRC, approver_roles=roles
    )


def _src_reply(text: str = LIST_TEXT, commit: str = SRC_COMMIT):
    body = {
        "data": {
            "repository": {
                "object": {
                    "text": text,
                    "oid": "d" * 40,
                    "byteSize": len(text.encode()),
                    "isBinary": False,
                    "isTruncated": False,
                },
                "ref": {"target": {"oid": commit}},
            }
        }
    }
    return command_result(stdout=json.dumps(body))


FAILED_READ = command_result(stderr="boom", returncode=1)


def _load(config, reply, now=NOW, write_cache=True):
    runner = FakeRunner({SRC_ARGV: reply})
    got = cycle.load_approvers(
        config, runner, lambda: 30.0, now, write_cache=write_cache
    )
    return got, runner


def _expect_load(reason, fragment, config, reply, now=NOW):
    return _expect(
        reason, fragment, lambda: _load(config, reply, now, write_cache=False)
    )


def test_load_approvers_fresh_read_returns_the_sha_and_writes_the_cache__issue900(
    tmp_path,
):
    config = _src_config(tmp_path)
    got, runner = _load(config, _src_reply())
    assert got == cycle.ApproversResult(frozenset({1001, 2002}), SRC_COMMIT, "fresh", 0)
    assert len(runner.calls) == 1
    cache = tmp_path / "state" / CACHE_NAME
    raw = json.loads(cache.read_text())
    assert raw == {
        "schema": 1,
        "source": {"repo": SRC.repo, "branch": SRC.branch, "path": SRC.path},
        "commit": SRC_COMMIT,
        "fetched_at": format_utc(NOW),
        "text": LIST_TEXT,
    }
    assert cache.stat().st_mode & 0o777 == 0o600
    assert os.listdir(tmp_path / "state") == [CACHE_NAME]


def test_load_approvers_failed_fetch_without_a_cache_is_unreadable__issue900(tmp_path):
    error = _expect_load(
        "approvers_unreadable", "failed", _src_config(tmp_path), FAILED_READ
    )
    assert error.reason == "approvers_unreadable"


def test_load_approvers_empty_list_depends_on_the_roles_rule__issue900(tmp_path):
    reply = _src_reply("# nobody yet\n")
    _expect_load("approvers_invalid", "no account id", _src_config(tmp_path), reply)
    got, _ = _load(_src_config(tmp_path, roles=True), reply)
    assert (got.ids, got.origin, got.commit) == (frozenset(), "fresh", SRC_COMMIT)


@pytest.mark.parametrize("text", ["1001\nnot-a-number\n", "octocat\n", "12abc\n"])
def test_load_approvers_a_bad_line_or_a_name_is_invalid__issue900(tmp_path, text):
    _expect_load(
        "approvers_invalid",
        "not an account id",
        _src_config(tmp_path),
        _src_reply(text),
    )


def test_load_approvers_failed_fetch_inside_the_window_uses_the_saved_copy__issue900(
    tmp_path,
):
    config = _src_config(tmp_path)
    _load(config, _src_reply())
    got, _ = _load(config, FAILED_READ, NOW + timedelta(seconds=100))
    assert got == cycle.ApproversResult(
        frozenset({1001, 2002}), SRC_COMMIT, "stale", 100
    )


def test_load_approvers_the_window_ends_at_the_limit__issue900(tmp_path):
    config = _src_config(tmp_path)
    _load(config, _src_reply())
    edge = NOW + timedelta(seconds=cycle.APPROVERS_STALE_S)
    got, _ = _load(config, FAILED_READ, edge)
    assert (got.origin, got.age_s) == ("stale", cycle.APPROVERS_STALE_S)
    late = edge + timedelta(seconds=1)
    _expect_load("approvers_unreadable", "failed", config, FAILED_READ, late)


def test_load_approvers_a_saved_copy_from_the_future_is_refused__issue900(tmp_path):
    config = _src_config(tmp_path)
    _load(config, _src_reply(), NOW + timedelta(seconds=1000))
    _expect_load("approvers_unreadable", "failed", config, FAILED_READ, NOW)


def test_load_approvers_age_comes_from_the_stored_time_not_the_mtime__issue900(
    tmp_path,
):
    config = _src_config(tmp_path)
    _load(config, _src_reply())
    cache = tmp_path / "state" / CACHE_NAME
    os.utime(cache, (1, 1))
    got, _ = _load(config, FAILED_READ, NOW + timedelta(seconds=5))
    assert (got.origin, got.age_s) == ("stale", 5)


def test_load_approvers_a_symlinked_saved_copy_is_ignored__issue900(tmp_path):
    config = _src_config(tmp_path)
    _load(config, _src_reply())
    cache = tmp_path / "state" / CACHE_NAME
    real = tmp_path / "real-cache"
    cache.rename(real)
    cache.symlink_to(real)
    _expect_load("approvers_unreadable", "failed", config, FAILED_READ)


def test_load_approvers_a_group_writable_saved_copy_is_ignored__issue900(tmp_path):
    config = _src_config(tmp_path)
    _load(config, _src_reply())
    (tmp_path / "state" / CACHE_NAME).chmod(0o660)
    _expect_load("approvers_unreadable", "failed", config, FAILED_READ)


@pytest.mark.parametrize(
    "tamper",
    [
        {"text": "octocat\n"},
        {"text": "# nobody\n"},
        {"commit": "not-a-sha"},
        {"schema": 2},
        {"fetched_at": "yesterday"},
    ],
)
def test_load_approvers_a_tampered_saved_copy_is_never_trusted__issue900(
    tmp_path, tamper
):
    config = _src_config(tmp_path)
    _load(config, _src_reply())
    cache = tmp_path / "state" / CACHE_NAME
    raw = json.loads(cache.read_text())
    cache.write_text(json.dumps({**raw, **tamper}))
    cache.chmod(0o600)
    _expect_load("approvers_unreadable", "failed", config, FAILED_READ)


@pytest.mark.parametrize(
    "field,value",
    [
        ("repo", "IronbellyOrg/Coder"),
        ("branch", "main"),
        ("path", ".github/issue-watch-approvers/Coder.txt"),
    ],
)
def test_load_approvers_a_copy_from_another_source_is_never_used__issue900(
    tmp_path, field, value
):
    config = _src_config(tmp_path)
    _load(config, _src_reply())
    repointed = replace(
        config, approvers_source=replace(config.approvers_source, **{field: value})
    )
    runner = FakeRunner(
        {
            tuple(
                github.argv_approvers_source(
                    repointed.approvers_source.repo,
                    repointed.approvers_source.branch,
                    repointed.approvers_source.path,
                )
            ): FAILED_READ
        }
    )
    error = _expect(
        "approvers_unreadable",
        "failed",
        lambda: cycle.load_approvers(
            repointed, runner, lambda: 30.0, NOW, write_cache=False
        ),
    )
    assert error.reason == "approvers_unreadable"


def test_load_approvers_a_copy_with_no_source_is_never_used__issue900(tmp_path):
    config = _src_config(tmp_path)
    _load(config, _src_reply())
    cache = tmp_path / "state" / CACHE_NAME
    raw = json.loads(cache.read_text())
    del raw["source"]
    cache.write_text(json.dumps(raw))
    cache.chmod(0o600)
    _expect_load("approvers_unreadable", "failed", config, FAILED_READ)


def test_load_approvers_invalid_fresh_text_falls_back_to_the_saved_copy__issue900(
    tmp_path,
):
    config = _src_config(tmp_path)
    _load(config, _src_reply())
    got, _ = _load(config, _src_reply("octocat\n"), NOW + timedelta(seconds=60))
    assert (got.origin, got.ids, got.age_s) == ("stale", frozenset({1001, 2002}), 60)


def test_load_approvers_invalid_fresh_text_without_a_copy_is_invalid__issue900(
    tmp_path,
):
    _expect_load(
        "approvers_invalid",
        "not an account id",
        _src_config(tmp_path),
        _src_reply("x\n"),
    )


def test_load_approvers_without_write_cache_leaves_the_state_dir_alone__issue900(
    tmp_path,
):
    config = _src_config(tmp_path)
    before = sorted(os.listdir(tmp_path / "state"))
    got, _ = _load(config, _src_reply(), write_cache=False)
    assert got.origin == "fresh"
    assert sorted(os.listdir(tmp_path / "state")) == before == []


def test_load_approvers_failed_cache_write_only_loses_the_fallback__issue900(tmp_path):
    config = _src_config(tmp_path)
    (tmp_path / "state").rmdir()  # the copy cannot be written
    got, _ = _load(config, _src_reply())
    assert (got.origin, got.ids) == ("fresh", frozenset({1001, 2002}))


def test_approver_policy_source_mode_drops_the_launch_account_from_the_list__issue900(
    tmp_path,
):
    config = replace(_src_config(tmp_path), approval_launch_account_allowed=False)
    policy = cycle.approver_policy(
        config, frozenset({1001, 2002}), launch_ids=frozenset({2002})
    )
    assert policy.static_ids == frozenset({1001})
    snapshot = ApproverSnapshot(policy)
    assert verdict(snapshot, 1001).allowed
    host = verdict(snapshot, 2002)
    assert (host.allowed, host.reason) == (False, "launch_account")


def test_approver_policy_source_mode_leaves_the_role_route_to_the_launch_host_by_default__issue900(
    tmp_path,
):
    config = _src_config(tmp_path, roles=True)
    policy = cycle.approver_policy(
        config, frozenset({1001, 2002}), launch_ids=frozenset({2002})
    )
    snapshot = ApproverSnapshot(policy, role_ids=frozenset({2002}), role_state="ok")
    assert policy.static_ids == frozenset({1001})
    assert (verdict(snapshot, 2002).allowed, verdict(snapshot, 2002).source) == (
        True,
        "role",
    )


@pytest.mark.parametrize(
    ("roles", "expected"), [("off", (False, "none")), ("on", (True, "role"))]
)
def test_a_loaded_retired_source_config_approves_the_launch_account_only_by_role__issue1715(
    tmp_path, roles, expected
):
    """Through the loader: with roles off the source is read and nothing approves it."""
    config = cycle.load_config(
        _write_config(
            tmp_path,
            drop=("approvers_file",),
            approvers_source=SOURCE,
            approver_roles=roles,
        )
    )
    assert (config.approvers_source is None) == (roles == "on")
    policy = cycle.approver_policy(
        config, frozenset({1001, 2002}), launch_ids=frozenset({2002})
    )
    snapshot = ApproverSnapshot(policy, role_ids=frozenset({2002}), role_state="ok")
    host = verdict(snapshot, 2002)
    assert (host.allowed, host.source) == expected


def test_approver_policy_file_mode_keeps_a_hand_listed_launch_account__issue900(
    tmp_path,
):
    policy = cycle.approver_policy(
        make_config(tmp_path), frozenset({1001, 2002}), launch_ids=frozenset({2002})
    )
    assert policy.static_ids == frozenset({1001, 2002})
    assert verdict(ApproverSnapshot(policy), 2002).allowed


def test_policy_with_launch_account_drops_a_live_host_id_in_source_mode_only__issue900(
    tmp_path,
):
    listed = frozenset({1001, 2002})
    source = cycle.approver_policy(
        replace(_src_config(tmp_path), approval_launch_account_allowed=False),
        listed,
        launch_ids=frozenset(),
    )  # no owner_account_id: nothing is dropped yet
    assert source.static_ids == listed
    live = source.with_launch_account(2002)
    assert (live.static_ids, live.launch_ids) == (frozenset({1001}), frozenset({2002}))
    assert verdict(ApproverSnapshot(live), 2002).reason == "launch_account"
    local = cycle.approver_policy(
        make_config(tmp_path), listed, launch_ids=frozenset()
    ).with_launch_account(2002)
    assert local.static_ids == listed and local.launch_ids == frozenset()  # unchanged


def test_roster_report_source_mode_says_the_listed_launch_account_is_ignored__issue900(
    tmp_path,
):
    config = replace(_src_config(tmp_path), owner_account_id=2002)
    lines = cycle.roster_report(
        config,
        frozenset({1001, 2002}),
        FakeRunner({}),
        lambda: 30.0,
        read=False,
    )
    assert "warning: approver_is_launch_account (static_list_ignored)" in lines
    assert "warning: approver_is_launch_account (static_list)" not in lines


def test_load_approvers_file_mode_is_the_old_behaviour__issue900(tmp_path):
    config = make_config(tmp_path)
    runner = FakeRunner({})
    got = cycle.load_approvers(config, runner, lambda: 30.0, NOW, write_cache=True)
    assert got == cycle.ApproversResult(frozenset({APPROVER_ID}), None, "file", 0)
    assert runner.calls == []
    assert not (tmp_path / "state").exists()
    bad = tmp_path / "bad"
    bad.write_text("octocat\n")
    bad.chmod(0o600)
    _expect(
        "approvers_invalid",
        "not an account id",
        lambda: cycle.load_approvers(
            replace(config, approvers_file=bad),
            runner,
            lambda: 30.0,
            NOW,
            write_cache=False,
        ),
    )


def test_validate_setup_in_source_mode_checks_only_the_worktree__issue900(tmp_path):
    config = _src_config(tmp_path)
    assert cycle.validate_setup(config) == frozenset()
    gone = replace(config, worktree=tmp_path / "no-such-worktree")
    _expect("worktree_invalid", "worktree", cycle.validate_setup, gone)


# ==============================================================================
# resolve_exit and exit_for (design 4.3, OD-10, DF-41)
# ==============================================================================

PRECEDENCE = [2, 6, 7, 5, 3, 4]
EVERY_CODE = [2, 3, 4, 5, 6, 7, 75]


def test_resolve_exit_empty_set_is_0__fr028():
    assert cycle.resolve_exit(frozenset()) == 0


def test_resolve_exit_only_zero_is_0__fr028():
    assert cycle.resolve_exit(frozenset({0})) == 0


@pytest.mark.parametrize("code", PRECEDENCE + [75])
def test_resolve_exit_a_single_condition_is_itself__fr028(code):
    assert cycle.resolve_exit(frozenset({code})) == code


@pytest.mark.parametrize(
    ("higher", "lower"), list(itertools.combinations(PRECEDENCE, 2))
)
def test_resolve_exit_precedence_over_every_pair__fr028(higher, lower):
    """AC-15, FR-022, NFR-007, FR-028: the exit precedence is 2, 6, 7, 5, 3, 4."""
    assert cycle.resolve_exit(frozenset({higher, lower})) == higher
    assert cycle.resolve_exit(frozenset({lower, higher})) == higher


@pytest.mark.parametrize("code", PRECEDENCE)
def test_resolve_exit_75_loses_to_every_other_code__fr028(code):
    assert cycle.resolve_exit(frozenset({75, code})) == code


def test_resolve_exit_75_with_zero_is_75__fr028():
    assert cycle.resolve_exit(frozenset({75, 0})) == 75


def test_resolve_exit_seven_with_five_is_seven__fr028():
    assert cycle.resolve_exit(frozenset({7, 5})) == 7


def test_resolve_exit_seven_with_three_is_seven__fr028():
    assert cycle.resolve_exit(frozenset({7, 3})) == 7


def test_resolve_exit_two_beats_everything__fr028():
    assert cycle.resolve_exit(frozenset({2, 6, 7, 5, 3, 4, 75})) == 2


def test_resolve_exit_six_beats_seven_five_three_four__fr028():
    assert cycle.resolve_exit(frozenset({6, 7, 5, 3, 4, 75})) == 6


def test_resolve_exit_five_beats_three_and_four__fr028():
    assert cycle.resolve_exit(frozenset({5, 3, 4})) == 5
    assert cycle.resolve_exit(frozenset({3, 4})) == 3


def test_resolve_exit_every_subset_follows_the_precedence_list__fr028():
    """AC-15, FR-022, NFR-007, FR-028: every set of codes resolves by the list."""
    for size in range(len(EVERY_CODE) + 1):
        for subset in itertools.combinations(EVERY_CODE, size):
            present = set(subset)
            expected = next((c for c in PRECEDENCE if c in present), None)
            if expected is None:
                expected = 75 if present == {75} else 0
            assert cycle.resolve_exit(frozenset(subset)) == expected, subset


@pytest.mark.parametrize(
    ("reason", "code"),
    [
        ("not_enabled", 0),
        ("disabled", 0),
        ("disabled_mid_cycle", 0),
        ("cycle_complete", 0),
        ("cycle_crashed", 1),
        ("config_invalid", 2),
        ("origin_mismatch", 2),
        ("orca_not_found", 2),
        ("account_id_mismatch", 2),
        ("login_invalid", 3),
        ("gh_auth_failed", 3),
        ("gh_timeout", 3),
        ("gh_non_json", 3),
        ("project_read_failed", 3),
        ("truncated", 4),
        ("discovery_duplicate", 4),
        ("rate_limited", 5),
        ("rate_limit_clamped", 5),
        ("store_invalid", 6),
        ("store_missing", 6),
        ("lock_missing", 6),
        ("lock_invalid", 6),
        ("state_dir_unwritable", 6),
        ("prompt_invalid", 7),
        ("revalidation_transient", 7),
        ("launch_unknown", 7),
        ("spawn_error", 7),
        ("lock_held", 75),
        ("not_approved", 0),
        ("claimed", 0),
        ("budget_exhausted", 0),
    ],
)
def test_exit_for_reads_the_reason_table__df41(reason, code):
    assert cycle.exit_for(reason) == code


def test_exit_for_unknown_reason_raises__df41():
    with pytest.raises(KeyError):
        cycle.exit_for("no_such_reason")


# ==============================================================================
# Deadline (design 8.5, FR-029)
# ==============================================================================


def _deadline(mono: float = 1000.0, **kwargs) -> tuple[FakeClock, cycle.Deadline]:
    clock = FakeClock(NOW, mono=mono)
    return clock, cycle.Deadline(clock, **kwargs)


def test_deadline_constants_are_the_design_values__fr029():
    assert cycle.DEADLINE_TOTAL_S == 240.0
    assert cycle.GH_FLOOR_S == 5.0
    assert cycle.LAUNCH_CUTOFF_S == 120.0


def test_deadline_starts_with_the_full_budget__fr029():
    _, deadline = _deadline()
    assert deadline.elapsed() == 0.0
    assert deadline.remaining() == 240.0


def test_deadline_measures_from_construction_not_from_zero__fr029():
    clock = FakeClock(NOW, mono=5000.0)
    clock.advance(1000)
    deadline = cycle.Deadline(clock)
    assert deadline.elapsed() == 0.0
    assert deadline.remaining() == 240.0
    clock.advance(30)
    assert deadline.elapsed() == 30.0
    assert deadline.remaining() == 210.0


def test_deadline_timeout_for_returns_the_configured_value_when_time_is_ample__fr029():
    _, deadline = _deadline()
    timeout = deadline.timeout_for(20)
    assert timeout == 20.0
    assert isinstance(timeout, float)


def test_deadline_timeout_for_never_exceeds_the_time_left__fr029():
    clock, deadline = _deadline()
    assert deadline.timeout_for(300) == 240.0
    clock.advance(235)
    assert deadline.timeout_for(300) == 5.0
    assert deadline.timeout_for(20) == 5.0


def test_deadline_timeout_for_is_the_lesser_of_configured_and_left__fr029():
    clock, deadline = _deadline()
    clock.advance(225)
    assert deadline.remaining() == 15.0
    assert deadline.timeout_for(20) == 15.0
    assert deadline.timeout_for(10) == 10.0
    assert deadline.timeout_for(15) == 15.0


def test_deadline_timeout_for_is_none_below_5_seconds_left__fr029():
    clock, deadline = _deadline()
    clock.advance(235.5)
    assert deadline.remaining() == 4.5
    assert deadline.timeout_for(20) is None
    assert deadline.timeout_for(1) is None


def test_deadline_timeout_for_at_exactly_5_seconds_left_still_runs__fr029():
    clock, deadline = _deadline()
    clock.advance(235)
    assert deadline.remaining() == 5.0
    assert deadline.timeout_for(20) == 5.0


def test_deadline_timeout_for_just_past_the_floor_is_none__fr029():
    clock, deadline = _deadline()
    clock.advance(235.001)
    assert deadline.timeout_for(20) is None


def test_deadline_remaining_is_clamped_at_zero__fr029():
    clock, deadline = _deadline()
    clock.advance(240)
    assert deadline.remaining() == 0.0
    clock.advance(500)
    assert deadline.remaining() == 0.0
    assert deadline.elapsed() == 740.0
    assert deadline.timeout_for(20) is None


def test_deadline_custom_total__fr029():
    clock, deadline = _deadline(total=10)
    assert deadline.remaining() == 10.0
    assert deadline.timeout_for(20) == 10.0
    clock.advance(5.5)
    assert deadline.timeout_for(20) is None


def test_deadline_total_below_the_floor_never_starts_a_call__fr029():
    _, deadline = _deadline(total=3)
    assert deadline.remaining() == 3.0
    assert deadline.timeout_for(20) is None


def test_deadline_launch_allowed_through_120_seconds__fr029():
    clock, deadline = _deadline()
    assert deadline.launch_allowed() is True
    clock.advance(119.9)
    assert deadline.launch_allowed() is True
    clock.advance(0.1)
    assert deadline.elapsed() == pytest.approx(120.0)
    assert deadline.launch_allowed() is True


def test_deadline_launch_allowed_is_false_after_120_seconds__fr029():
    clock, deadline = _deadline()
    clock.advance(120)
    assert deadline.launch_allowed() is True
    clock.advance(0.5)
    assert deadline.launch_allowed() is False
    clock.advance(200)
    assert deadline.launch_allowed() is False


def test_deadline_launch_cutoff_is_independent_of_the_total__fr029():
    clock, deadline = _deadline(total=1000)
    clock.advance(121)
    assert deadline.launch_allowed() is False
    assert deadline.timeout_for(20) == 20.0


# ==============================================================================
# Part B: shared inputs, rate limits, deadline and audit exits (plan step 6.6)
#
# Every test runs ``cycle.run_cycle`` over a ``GhWorld`` and a ``FakeClock``: no
# real clock, no sleep, no real gh, git or Orca. Audit lines are read back from
# ``audit.jsonl`` with ``json.loads``.
# ==============================================================================

_USER_ARGV = tuple(github.argv_user())
# One byte over the rotation size; only the file size matters to the rotation.
_PADDING = b"{}\n" * (audit.ROTATE_BYTES // 3 + 1)
_OTHER_OWNER = [
    OWN_LOGIN,
    "other-user",
]  # an assignee set that is not exactly {own login}


def _discover_argv(world, login=OWN_LOGIN):
    return tuple(
        github.argv_discover(world.config.trigger_label, login, repo=github.REPO)
    )


def _audit_lines(tmp_state) -> list[dict]:
    path = tmp_state.state_dir / "audit.jsonl"
    if not path.exists():
        return []
    return [json.loads(text) for text in path.read_text(encoding="utf-8").splitlines()]


def _of_kind(lines, kind) -> list[dict]:
    return [ln for ln in lines if ln["kind"] == kind]


def _the_cycle_line(lines) -> dict:
    found = _of_kind(lines, "cycle")
    assert len(found) == 1
    return found[0]


def _snapshot(tmp_state) -> dict[str, bytes]:
    """Every regular file of the state directory except the audit log."""
    return {
        p.name: p.read_bytes()
        for p in tmp_state.state_dir.iterdir()
        if p.is_file() and p.name != "audit.jsonl"
    }


def _run(tmp_path, tmp_state, world, *, dry_run=False, launcher=None):
    deps = world.deps(tmp_path, tmp_state, launcher=launcher)
    return cycle.run_cycle(deps, dry_run), deps


def _probed(world) -> bool:
    return any("skills" in argv for argv, _ in world.runner.calls)


# -- scenarios: shared by the table-driven tests and the DF-41 kind check ----


def _scenario(
    build=None, *, config=None, launcher=None, hold_lock=False, **world_kwargs
):
    """Return ``run(tmp_path, tmp_state, gh_world) -> (result, deps, world)``."""

    def run(tmp_path, tmp_state, gh_world):
        cfg = None if config is None else config(tmp_path)
        world = gh_world(config=cfg, **world_kwargs)
        if build is not None:
            build(world, tmp_state)
        deps = world.deps(
            tmp_path, tmp_state, launcher=None if launcher is None else launcher()
        )
        if hold_lock:
            with tmp_state.lock():
                res = cycle.run_cycle(deps, False)
        else:
            res = cycle.run_cycle(deps, False)
        return res, deps, world

    return run


def _c_not_enabled(p):
    return make_config(p, enabled=False)


def _c_no_worktree(p):
    return make_config(p, worktree=p / "missing")


def _c_empty_approvers(p):
    empty = p / "empty-approvers"
    empty.write_text("", encoding="utf-8")
    empty.chmod(0o600)
    return make_config(p, approvers_file=empty)


def _c_other_owner(p):
    return make_config(p, owner_account_id=OWN_ID + 1)


def _b_disabled(world, state):
    (state.state_dir / "DISABLED").write_text("", encoding="utf-8")


def _b_store_garbage(world, state):
    (state.state_dir / "dispatch.json").write_bytes(b"{not json")


def _b_store_missing(world, state):
    (state.state_dir / "dispatch.json").unlink()


def _b_foreign_origin(world, state):
    world.fail("origin", "foreign_origin")


def _b_login_failed(world, state):
    world.fail("user", "failed")


def _b_login_timeout(world, state):
    world.fail("user", "timeout")


def _b_discovery_timeout(world, state):
    world.fail("discover", "timeout")


def _b_discovery_non_json(world, state):
    world.fail("discover", "non_json")


def _b_scope_missing(world, state):
    world.issue(9)
    world.fail("items", "scope", n=9)


def _b_rate_on_login(world, state):
    world.fail("user", "rate")


def _b_rate_on_discovery(world, state):
    world.fail("discover", "rate")


def _b_rate_on_issue(world, state):
    world.issue(8, assignees=_OTHER_OWNER)
    world.issue(9)
    world.fail("events", "rate", n=9)


def _b_many(count):
    def build(world, state):
        world.issues_from(range(1, count + 1), assignees=_OTHER_OWNER)

    return build


def _b_duplicate(world, state):
    world.issue(9, listed=2)


def _b_one_eligible(world, state):
    world.issue(11)


def _b_mixed(world, state):
    only_trigger = [
        label_event(
            1,
            "labeled",
            world.config.trigger_label,
            T_TRIGGER,
            actor_id=2001,
            actor_login="issue-author",
        )
    ]
    world.issue(11, assignees=_OTHER_OWNER)
    world.issue(12, events=only_trigger)
    world.issue(13)


def _b_skew(seconds):
    def build(world, state):
        world.skew_s = seconds

    return build


def _b_budget_gone_after_discovery(world, state):
    world.issue(9)
    world.on("discover", lambda: world.clock.advance(236))


SCENARIOS = {
    "idle": _scenario(),
    "lock_held": _scenario(hold_lock=True),
    "disabled": _scenario(_b_disabled),
    "not_enabled": _scenario(config=_c_not_enabled),
    "worktree_invalid": _scenario(config=_c_no_worktree),
    "approvers_invalid": _scenario(config=_c_empty_approvers),
    "account_id_mismatch": _scenario(config=_c_other_owner),
    "login_invalid": _scenario(login="bad_login!"),
    "origin_mismatch": _scenario(_b_foreign_origin),
    "store_invalid": _scenario(_b_store_garbage),
    "store_missing": _scenario(_b_store_missing),
    "login_failed": _scenario(_b_login_failed),
    "login_timeout": _scenario(_b_login_timeout),
    "discovery_timeout": _scenario(_b_discovery_timeout),
    "discovery_non_json": _scenario(_b_discovery_non_json),
    "project_scope_missing": _scenario(_b_scope_missing),
    "rate_limit_on_login": _scenario(_b_rate_on_login),
    "rate_limit_on_discovery": _scenario(_b_rate_on_discovery),
    "rate_limit_on_issue": _scenario(_b_rate_on_issue),
    "truncated_100": _scenario(_b_many(100)),
    "truncated_101": _scenario(_b_many(101)),
    "discovery_duplicate": _scenario(_b_duplicate),
    "discovery_count_warning": _scenario(_b_many(80)),
    "clock_skew_warning": _scenario(_b_skew(61)),
    "launch_unknown": _scenario(
        _b_one_eligible, launcher=lambda: FakeLauncher([unknown_outcome()])
    ),
    "mixed_decisions_and_launch": _scenario(_b_mixed),
    "budget_gone_after_discovery": _scenario(_b_budget_gone_after_discovery),
}


# ==============================================================================
# FR-001, FR-002: the idle cycle and the own login
# ==============================================================================


def test_idle_cycle_makes_two_gh_calls_and_writes_one_cycle_line__fr001(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    res, deps = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    assert world.gh_argvs == [_USER_ARGV, _discover_argv(world)]
    assert [argv[0] for argv, _ in world.runner.calls] == ["gh", "git", "gh"]
    assert deps.launcher.calls == []
    lines = _audit_lines(tmp_state)
    assert lines == list(res.lines)
    assert lines == [
        {
            "kind": "cycle",
            "ts": format_utc(CYCLE_NOW),
            "host": "test-host",
            "login": OWN_LOGIN,
            "cycle_id": res.cycle_id,
            "dry_run": False,
            "exit": 0,
            "reason": "cycle_complete",
            "gh_calls": 2,
            "duration_ms": 0,
            "discovery_count": 0,
            "clock_skew_s": 0,  # S 100: the offset is on every cycle line
            "blocker_reads": 0,
        }
    ]
    assert tmp_state.load().last_completed_cycle_at == CYCLE_NOW


@pytest.mark.parametrize("how", ["failed", "auth"])
def test_gh_user_failure_is_exit_3_and_no_further_call__fr002(
    tmp_path, tmp_state, gh_world, how
):
    world = gh_world().fail("user", how)
    before = _snapshot(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (3, "gh_auth_failed")
    assert world.runner.calls == [(_USER_ARGV, None)]
    assert deps.launcher.calls == []
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert (line["exit"], line["reason"]) == (3, "gh_auth_failed")
    assert line["login"] is None
    assert line["gh_calls"] == 1
    assert _snapshot(tmp_state) == before


def test_owner_account_id_mismatch_is_exit_2_and_no_further_call__fr002(
    tmp_path, tmp_state, gh_world
):
    world = gh_world(config=make_config(tmp_path, owner_account_id=OWN_ID + 1))
    before = _snapshot(tmp_state)
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (2, "account_id_mismatch")
    assert world.runner.calls == [(_USER_ARGV, None)]
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert (line["exit"], line["reason"], line["gh_calls"]) == (
        2,
        "account_id_mismatch",
        1,
    )
    assert _snapshot(tmp_state) == before


def test_owner_account_id_that_matches_lets_the_cycle_run__fr002(
    tmp_path, tmp_state, gh_world
):
    world = gh_world(config=make_config(tmp_path, owner_account_id=OWN_ID))
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    assert world.gh_argvs == [_USER_ARGV, _discover_argv(world)]


@pytest.mark.parametrize("login", ["bad_login!", "a" * 40, "-leading-dash", "x y"])
def test_invalid_login_is_exit_3_and_no_discovery_call__fr002(
    tmp_path, tmp_state, gh_world, login
):
    world = gh_world(login=login)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (3, "login_invalid")
    assert world.gh_argvs == [_USER_ARGV]
    assert [argv[0] for argv, _ in world.runner.calls] == ["gh"]
    assert deps.launcher.calls == []
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert (line["exit"], line["reason"], line["gh_calls"]) == (3, "login_invalid", 1)
    assert line["login"] is None  # a rejected login is never written


def test_login_of_39_characters_is_accepted__fr002(tmp_path, tmp_state, gh_world):
    login = "a" * 39
    world = gh_world(login=login)
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    assert world.gh_argvs == [_USER_ARGV, _discover_argv(world, login)]
    assert _the_cycle_line(_audit_lines(tmp_state))["login"] == login


# ==============================================================================
# Cycles that end before or at the first call
# ==============================================================================


def test_lock_held_is_exit_75_with_zero_calls_and_one_line__fr017_fr020(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    before = _snapshot(tmp_state)
    with tmp_state.lock():
        res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (75, "lock_held")
    assert world.runner.calls == []
    assert deps.launcher.calls == []
    lines = _audit_lines(tmp_state)
    assert len(lines) == 1
    assert lines[0]["kind"] == "cycle"
    assert (lines[0]["exit"], lines[0]["reason"]) == (75, "lock_held")
    assert (lines[0]["gh_calls"], lines[0]["login"]) == (0, None)
    assert _snapshot(tmp_state) == before


def test_lock_held_appends_but_never_rotates__fr020(tmp_path, tmp_state, gh_world):
    world = gh_world()
    path = tmp_state.state_dir / "audit.jsonl"
    path.write_bytes(_PADDING)
    with tmp_state.lock():
        res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 75
    assert not (tmp_state.state_dir / "audit.jsonl.1").exists()
    data = path.read_bytes()
    assert data.startswith(_PADDING)
    appended = json.loads(data[len(_PADDING) :])
    assert (appended["kind"], appended["exit"]) == ("cycle", 75)


def test_a_locked_cycle_rotates_a_full_audit_log_first__fr020(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    path = tmp_state.state_dir / "audit.jsonl"
    path.write_bytes(_PADDING)
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    assert (tmp_state.state_dir / "audit.jsonl.1").read_bytes() == _PADDING
    assert not (tmp_state.state_dir / "audit.jsonl.2").exists()
    assert _audit_lines(tmp_state) == list(res.lines)


def test_disabled_is_exit_0_with_zero_calls_and_no_health_stamp__fr018_fr021(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    (tmp_state.state_dir / "DISABLED").write_text("", encoding="utf-8")
    before = _snapshot(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "disabled")
    assert world.runner.calls == []
    assert deps.launcher.calls == []
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert (line["exit"], line["reason"], line["gh_calls"]) == (0, "disabled", 0)
    assert tmp_state.load().last_completed_cycle_at is None
    assert _snapshot(tmp_state) == before


def test_enabled_false_is_exit_0_not_enabled_with_zero_calls__fr027(
    tmp_path, tmp_state, gh_world
):
    world = gh_world(config=make_config(tmp_path, enabled=False))
    before = _snapshot(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "not_enabled")
    assert world.runner.calls == []
    assert deps.launcher.calls == []
    lines = _audit_lines(tmp_state)
    assert len(lines) == 1
    assert (lines[0]["exit"], lines[0]["reason"]) == (0, "not_enabled")
    assert tmp_state.load().last_completed_cycle_at is None
    assert _snapshot(tmp_state) == before


def test_dry_run_ignores_enabled_false__fr027(tmp_path, tmp_state, gh_world):
    world = gh_world(config=make_config(tmp_path, enabled=False))
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    assert res.exit_code == 0
    assert res.reason != "not_enabled"
    assert world.gh_argvs == [_USER_ARGV, _discover_argv(world)]
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert line["dry_run"] is True
    assert tmp_state.load().last_completed_cycle_at is None


@pytest.mark.parametrize(
    ("config", "reason"),
    [(_c_no_worktree, "worktree_invalid"), (_c_empty_approvers, "approvers_invalid")],
)
def test_bad_worktree_or_approvers_is_exit_2_with_zero_gh_calls__fr027(
    tmp_path, tmp_state, gh_world, config, reason
):
    world = gh_world(config=config(tmp_path))
    before = _snapshot(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (2, reason)
    assert world.runner.calls == []
    assert deps.launcher.calls == []
    lines = _audit_lines(tmp_state)
    assert len(lines) == 1
    assert (lines[0]["kind"], lines[0]["exit"], lines[0]["reason"]) == (
        "cycle",
        2,
        reason,
    )
    assert lines[0]["gh_calls"] == 0
    assert _snapshot(tmp_state) == before


@pytest.mark.parametrize("how", ["foreign_origin", "timeout", "spawn_error", "failed"])
def test_origin_mismatch_is_exit_2_before_discovery__fr025(
    tmp_path, tmp_state, gh_world, how
):
    world = gh_world().fail("origin", how)
    before = _snapshot(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (2, "origin_mismatch")
    assert [argv[0] for argv, _ in world.runner.calls] == ["gh", "git"]
    assert world.gh_argvs == [_USER_ARGV]
    assert deps.launcher.calls == []
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert (line["exit"], line["reason"], line["gh_calls"]) == (2, "origin_mismatch", 1)
    assert line["login"] == OWN_LOGIN
    assert _snapshot(tmp_state) == before


def _break_store_missing(tmp_state):
    (tmp_state.state_dir / "dispatch.json").unlink()


def _break_store_garbage(tmp_state):
    (tmp_state.state_dir / "dispatch.json").write_bytes(b"{not json")


def _break_store_wrong_shape(tmp_state):
    (tmp_state.state_dir / "dispatch.json").write_text('{"schema_version": 1}')


def _break_store_v2_without_entries(tmp_state):
    (tmp_state.state_dir / "dispatch.json").write_text('{"schema_version": 2}')


def _break_store_v2_entry_without_state(tmp_state):
    path = tmp_state.state_dir / "dispatch.json"
    raw = json.loads(path.read_text("utf-8"))
    raw["schema_version"] = 2
    raw["entries"] = {"9": {"issue": 9, "updated_at": "2026-11-07T12:00:00Z"}}
    path.write_text(json.dumps(raw))


def _break_lock_missing(tmp_state):
    (tmp_state.state_dir / "lock").unlink()


def _break_lock_is_a_directory(tmp_state):
    (tmp_state.state_dir / "lock").unlink()
    (tmp_state.state_dir / "lock").mkdir()


@pytest.mark.parametrize(
    ("break_it", "reason"),
    [
        (_break_store_missing, "store_missing"),
        (_break_store_garbage, "store_invalid"),
        (_break_store_wrong_shape, "store_invalid"),
        (_break_store_v2_without_entries, "store_invalid"),
        (_break_store_v2_entry_without_state, "store_invalid"),
        (_break_lock_missing, "lock_missing"),
        (_break_lock_is_a_directory, "lock_invalid"),
    ],
)
def test_missing_or_invalid_store_is_exit_6_and_leaves_the_bytes__nfr011(
    tmp_path, tmp_state, gh_world, break_it, reason
):
    world = gh_world()
    break_it(tmp_state)
    before = _snapshot(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (6, reason)
    assert world.runner.calls == []
    assert deps.launcher.calls == []
    lines = _audit_lines(tmp_state)
    assert len(lines) == 1
    assert (lines[0]["kind"], lines[0]["exit"], lines[0]["reason"]) == (
        "cycle",
        6,
        reason,
    )
    assert (lines[0]["gh_calls"], lines[0]["login"]) == (0, None)
    assert _snapshot(tmp_state) == before


# ==============================================================================
# NFR-007 and FR-022: a failed shared input voids the cycle
# ==============================================================================

SHARED_FAILURES = [
    ("login_timeout", 3, "gh_timeout"),
    ("login_failed", 3, "gh_auth_failed"),
    ("discovery_timeout", 3, "gh_timeout"),
    ("discovery_non_json", 3, "gh_non_json"),
    ("project_scope_missing", 3, "project_read_failed"),
    ("store_invalid", 6, "store_invalid"),
    ("store_missing", 6, "store_missing"),
    ("rate_limit_on_login", 5, "rate_limited"),
    ("rate_limit_on_discovery", 5, "rate_limit_clamped"),
]


@pytest.mark.parametrize(("name", "code", "reason"), SHARED_FAILURES)
def test_shared_failure_voids_the_cycle_with_zero_launches__nfr007_fr022(
    tmp_path, tmp_state, gh_world, name, code, reason
):
    res, deps, world = SCENARIOS[name](tmp_path, tmp_state, gh_world)
    assert (res.exit_code, res.reason) == (code, reason)
    assert deps.launcher.calls == []
    assert res.launched_issue is None
    assert not _probed(world)
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert (line["exit"], line["reason"]) == (code, reason)
    assert tmp_state.state_dir.joinpath("dispatch.json").exists() is (
        name != "store_missing"
    )
    if code != 6:
        assert tmp_state.load().entries == {}
        assert tmp_state.load().last_completed_cycle_at is None


def test_events_failure_of_one_issue_skips_only_that_issue__fr022(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(8)
    world.issue(9)
    world.fail("events", "failed", n=8)
    res, deps = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    decisions = _of_kind(_audit_lines(tmp_state), "decision")
    assert [(d["issue"], d["reason"]) for d in decisions] == [
        (8, "events_unreadable"),
        (9, "launched"),
    ]
    assert res.launched_issue == 9
    assert len(deps.launcher.calls) == 1


# ==============================================================================
# FR-004 and the two warnings (DF-22)
# ==============================================================================


def test_99_discovery_results_proceed__fr004(tmp_path, tmp_state, gh_world):
    world = gh_world()
    _b_many(99)(world, tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    assert world.gh_argvs == [_USER_ARGV, _discover_argv(world)]
    lines = _audit_lines(tmp_state)
    decisions = _of_kind(lines, "decision")
    assert [d["issue"] for d in decisions] == list(range(1, 11))  # MAX_CANDIDATES
    assert {d["reason"] for d in decisions} == {"assigned_other"}
    assert _the_cycle_line(lines)["discovery_count"] == 99
    assert deps.launcher.calls == []


@pytest.mark.parametrize("count", [100, 101])
def test_100_or_more_discovery_results_are_exit_4_truncated__fr004(
    tmp_path, tmp_state, gh_world, count
):
    world = gh_world()
    _b_many(count)(world, tmp_state)
    before = _snapshot(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (4, "truncated")
    assert world.gh_argvs == [_USER_ARGV, _discover_argv(world)]
    assert deps.launcher.calls == []
    lines = _audit_lines(tmp_state)
    assert _of_kind(lines, "decision") == []
    line = _the_cycle_line(lines)
    assert (line["exit"], line["reason"], line["gh_calls"]) == (4, "truncated", 2)
    assert "discovery_count" not in line
    assert _snapshot(tmp_state) == before


def test_a_repeated_issue_number_is_exit_4_discovery_duplicate__fr004(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, listed=2)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (4, "discovery_duplicate")
    assert world.gh_argvs == [_USER_ARGV, _discover_argv(world)]
    assert deps.launcher.calls == []
    assert _of_kind(_audit_lines(tmp_state), "decision") == []
    assert tmp_state.load().last_completed_cycle_at is None


def test_discovery_count_warning_is_absent_at_79__fr003_df22(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    _b_many(79)(world, tmp_state)
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    lines = _audit_lines(tmp_state)
    assert _of_kind(lines, "warning") == []
    assert _the_cycle_line(lines)["discovery_count"] == 79


def test_discovery_count_warning_is_present_at_80__fr003_df22(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    _b_many(80)(world, tmp_state)
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    lines = _audit_lines(tmp_state)
    (warning,) = _of_kind(lines, "warning")
    assert warning["reason"] == "discovery_count"
    assert warning["discovery_count"] == 80
    assert warning["login"] == OWN_LOGIN
    assert warning["cycle_id"] == res.cycle_id
    assert "issue" not in warning
    assert lines.index(warning) < lines.index(_the_cycle_line(lines))
    assert _the_cycle_line(lines)["discovery_count"] == 80


@pytest.mark.parametrize(("skew_s", "seen"), [(0, 0), (59, 59), (60, 60), (-60, 60)])
def test_clock_skew_warning_is_absent_up_to_60_seconds_but_the_cycle_line_records_it__df22(
    tmp_path, tmp_state, gh_world, skew_s, seen
):
    # Spec line 100: the cycle line records the offset every cycle; only the
    # warning line has the 60 s threshold.
    world = gh_world()
    world.skew_s = skew_s
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    lines = _audit_lines(tmp_state)
    assert _of_kind(lines, "warning") == []
    assert _the_cycle_line(lines)["clock_skew_s"] == seen
    assert isinstance(_the_cycle_line(lines)["clock_skew_s"], int)


@pytest.mark.parametrize(("skew_s", "seen"), [(61, 61), (-61, 61), (300, 300)])
def test_clock_skew_warning_is_present_from_61_seconds__df22(
    tmp_path, tmp_state, gh_world, skew_s, seen
):
    world = gh_world()
    world.skew_s = skew_s
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0  # a warning never changes the exit
    lines = _audit_lines(tmp_state)
    (warning,) = _of_kind(lines, "warning")
    assert warning["reason"] == "clock_skew"
    assert warning["clock_skew_s"] == seen
    assert warning["login"] == OWN_LOGIN
    assert _the_cycle_line(lines)["clock_skew_s"] == seen
    assert world.gh_argvs == [_USER_ARGV, _discover_argv(world)]


def test_unparseable_date_header_skips_the_skew_check__df35(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.date_text = "not a date"
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    lines = _audit_lines(tmp_state)
    assert _of_kind(lines, "warning") == []
    assert "clock_skew_s" not in _the_cycle_line(lines)  # server date unknown


# ==============================================================================
# FR-028: rate limits (DF-51)
# ==============================================================================


def test_retry_after_120_persists_next_permitted_at_and_blocks_the_next_cycle__fr028_df51(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.user_retry_after = "120"
    world.fail("user", "rate")
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (5, "rate_limited")
    assert world.runner.calls == [(_USER_ARGV, None)]
    stored = tmp_state.load()
    assert stored.next_permitted_at == CYCLE_NOW + timedelta(seconds=120)
    assert stored.last_completed_cycle_at is None
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert (line["exit"], line["reason"], line["gh_calls"]) == (5, "rate_limited", 1)

    # 60 s later the cycle is still inside the window: exit 5, zero calls.
    world.clock.advance(60)
    calls = len(world.runner.calls)
    again, _ = _run(tmp_path, tmp_state, world)
    assert (again.exit_code, again.reason) == (5, "rate_limited")
    assert len(world.runner.calls) == calls
    last = _audit_lines(tmp_state)[-1]
    assert (last["kind"], last["exit"], last["reason"], last["gh_calls"]) == (
        "cycle",
        5,
        "rate_limited",
        0,
    )
    assert tmp_state.load().next_permitted_at == CYCLE_NOW + timedelta(seconds=120)


def test_the_rate_limit_window_ends_exactly_at_next_permitted_at__fr028(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.user_retry_after = "120"
    world.fail("user", "rate")
    _run(tmp_path, tmp_state, world)
    world.clock.advance(119)
    calls = len(world.runner.calls)
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 5
    assert len(world.runner.calls) == calls
    world.clock.advance(1)
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    assert world.gh_argvs[-2:] == [_USER_ARGV, _discover_argv(world)]


@pytest.mark.parametrize(
    ("retry_after", "seconds", "reason"),
    [
        ("1", 1, "rate_limited"),
        ("3600", 3600, "rate_limited"),
        ("3601", 3600, "rate_limit_clamped"),
        ("86400", 3600, "rate_limit_clamped"),
        ("0", 3600, "rate_limit_clamped"),
        ("soon", 3600, "rate_limit_clamped"),
        (None, 3600, "rate_limit_clamped"),
    ],
)
def test_retry_after_is_clamped_to_3600_seconds__fr028(
    tmp_path, tmp_state, gh_world, retry_after, seconds, reason
):
    world = gh_world()
    world.user_retry_after = retry_after
    world.fail("user", "rate")
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (5, reason)
    assert tmp_state.load().next_permitted_at == CYCLE_NOW + timedelta(seconds=seconds)
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert (line["exit"], line["reason"]) == (5, reason)


@pytest.mark.parametrize(
    ("call", "how", "n"),
    [
        ("discover", "rate", None),
        ("comments", "rate_403", 9),
        ("events", "rate", 9),
        ("edits", "rate_graphql", 9),
        ("items", "rate_graphql", 9),
    ],
)
def test_a_rate_limit_on_any_call_but_g1_always_clamps_to_3600_s__fr028_df51(
    tmp_path, tmp_state, gh_world, call, how, n
):
    world = gh_world()
    world.issue(9)
    world.fail(call, how, n=n)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (5, "rate_limit_clamped")
    assert deps.launcher.calls == []
    stored = tmp_state.load()
    assert stored.next_permitted_at == CYCLE_NOW + timedelta(seconds=3600)
    assert stored.entries == {}
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert (line["exit"], line["reason"]) == (5, "rate_limit_clamped")


def test_a_rate_limit_keeps_the_stamps_of_candidates_already_examined__fr028(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    _b_rate_on_issue(world, tmp_state)
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (5, "rate_limit_clamped")
    stored = tmp_state.load()
    assert dict(stored.considered) == {8: CYCLE_NOW}  # 9 hit the limit: no stamp
    assert stored.next_permitted_at == CYCLE_NOW + timedelta(seconds=3600)


def test_an_entry_written_earlier_in_the_cycle_stands_when_a_read_is_rate_limited__fr028_df51(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    ctx = record.PendingContext(
        approver_id=APPROVER_ID,
        approval_event_id=2,
        approved_at=T_APPROVED,
        launch_cwd=str(world.config.worktree),
        launch_login=OWN_LOGIN,
        launch_account_id=OWN_ID,
    )
    crashed = record.mark_pending(
        tmp_state.load(), 5, ctx, CYCLE_NOW - timedelta(minutes=5)
    )
    tmp_state.save(crashed)
    world.fail("discover", "rate")  # the sweep (step 7) runs before discovery (8)
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (5, "rate_limit_clamped")
    stored = tmp_state.load()
    assert stored.entries[5].state == "abandoned"
    assert stored.entries[5].last_reason == "pending_orphan"
    assert stored.next_permitted_at == CYCLE_NOW + timedelta(seconds=3600)
    decisions = _of_kind(_audit_lines(tmp_state), "decision")
    assert [(d["issue"], d["reason"], d["state"]) for d in decisions] == [
        (5, "pending_orphan", "abandoned")
    ]


# ==============================================================================
# FR-029, AC-19 (DF-55 part d): the deadline, in process
# ==============================================================================


def test_timed_out_login_is_exit_3_gh_timeout_with_the_20_s_timeout__fr029_ac19(
    tmp_path, tmp_state, gh_world
):
    world = gh_world().fail("user", "timeout")
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (3, "gh_timeout")
    assert world.runner.calls == [(_USER_ARGV, None)]
    assert world.runner.timeouts == [20.0]


def test_timed_out_discovery_is_exit_3_gh_timeout__fr029_ac19(
    tmp_path, tmp_state, gh_world
):
    world = gh_world().fail("discover", "timeout")
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (3, "gh_timeout")
    assert world.gh_argvs == [_USER_ARGV, _discover_argv(world)]
    assert world.runner.timeouts == [20.0, 10.0, 20.0]  # gh, git origin, gh


def test_no_gh_call_starts_after_236_s_and_the_store_is_still_written__fr029_ac19(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.on("discover", lambda: world.clock.advance(236))
    res, deps = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    assert world.gh_argvs == [_USER_ARGV, _discover_argv(world)]  # nothing after 236 s
    assert deps.launcher.calls == []
    lines = _audit_lines(tmp_state)
    (decision,) = _of_kind(lines, "decision")
    assert (decision["issue"], decision["reason"]) == (9, "budget_exhausted")
    assert "state" not in decision
    line = _the_cycle_line(lines)
    assert (line["gh_calls"], line["duration_ms"]) == (2, 236000)
    stored = tmp_state.load()
    assert stored.last_completed_cycle_at == CYCLE_NOW + timedelta(seconds=236)
    assert 9 not in stored.considered  # budget_exhausted is never stamped
    assert stored.entries == {}


def test_a_gh_call_still_starts_with_exactly_5_s_left_and_gets_a_5_s_timeout__fr029(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.on("discover", lambda: world.clock.advance(235))
    _run(tmp_path, tmp_state, world)
    argv, _ = world.runner.calls[3]  # after gh user, git origin, gh discovery
    assert argv == tuple(github.argv_comments(9, 1, repo=github.REPO))
    assert world.runner.timeouts[3] == 5.0


def test_discovery_does_not_start_with_under_5_s_left__fr029_ac19(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.on("origin", lambda: world.clock.advance(236))
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (3, "gh_timeout")
    assert world.gh_argvs == [_USER_ARGV]
    assert deps.launcher.calls == []
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert (line["exit"], line["reason"], line["gh_calls"]) == (3, "gh_timeout", 1)


def test_no_launch_starts_at_121_s_elapsed__fr029_ac19(tmp_path, tmp_state, gh_world):
    world = gh_world()
    world.issue(9)
    world.on("reread", lambda: world.clock.advance(121), n=9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    assert deps.launcher.calls == []
    assert res.launched_issue is None
    lines = _audit_lines(tmp_state)
    (decision,) = _of_kind(lines, "decision")
    assert (decision["issue"], decision["reason"]) == (9, "budget_exhausted")
    assert "state" not in decision
    stored = tmp_state.load()
    assert stored.entries == {}  # nothing was written before the launch
    assert 9 not in stored.considered
    assert stored.last_completed_cycle_at == CYCLE_NOW + timedelta(seconds=121)


def test_a_launch_still_starts_at_exactly_120_s_with_its_full_timeout__fr029_ac19(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.on("reread", lambda: world.clock.advance(120), n=9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.launched_issue) == (0, 9)
    assert len(deps.launcher.calls) == 1
    assert deps.launcher.calls[0][3] == 120.0  # never shortened
    assert tmp_state.load().entries[9].state == "launched"


class _SlowPendingSaveStore:
    """A ``Store`` over ``real`` whose pending save takes ``seconds`` on ``clock``.

    ``saved`` keeps every document handed to ``save``, in order. Every other
    method is the wrapped store's.
    """

    def __init__(self, real, clock: FakeClock, seconds: float) -> None:
        self._real = real
        self._clock = clock
        self._seconds = seconds
        self.saved: list[record.StoreDoc] = []

    def __getattr__(self, name):
        return getattr(self._real, name)

    def save(self, doc) -> None:
        self.saved.append(doc)
        self._real.save(doc)
        entry = doc.entries.get(9)
        if entry is not None and entry.state == "pending":
            self._clock.advance(self._seconds)


def test_a_launch_does_not_start_when_the_pending_save_crosses_120_s__fr011_ac19(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _seed_doc(tmp_state)  # dispatch.json exists before the cycle
    before = tmp_state.load()
    store = _SlowPendingSaveStore(tmp_state, world.clock, 121)
    deps = replace(world.deps(tmp_path, tmp_state), store=store)
    res = cycle.run_cycle(deps, False)
    assert res.exit_code == 0
    assert res.launched_issue is None
    assert deps.launcher.calls == []  # the launch call was never made
    pending, restored = store.saved[0], store.saved[1]
    assert (pending.entries[9].state, pending.entries[9].launches) == ("pending", 1)
    # The whole document, not field by field; the Status observed at examine
    # (before the pending write) is the only difference (issue 891).
    assert restored.seen_status == {9: ("Research", CYCLE_NOW)}
    assert restored == replace(before, seen_status=restored.seen_status)
    assert 9 not in restored.entries  # no entry, so launches 0
    lines = _lines_of(tmp_state, res)
    (decision,) = _of_kind(lines, "decision")
    assert (decision["issue"], decision["reason"]) == (9, "budget_exhausted")
    assert "state" not in decision
    stored = tmp_state.load()
    assert stored.entries == {}  # nothing stays on disk
    assert 9 not in stored.considered  # budget_exhausted is never stamped
    assert store.saved[-1].entries == {}


def test_a_launch_still_starts_when_the_pending_save_ends_at_exactly_120_s__fr011_ac19(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    store = _SlowPendingSaveStore(tmp_state, world.clock, 120)
    deps = replace(world.deps(tmp_path, tmp_state), store=store)
    res = cycle.run_cycle(deps, False)
    assert (res.exit_code, res.launched_issue) == (0, 9)
    assert len(deps.launcher.calls) == 1
    assert deps.launcher.calls[0][3] == 120.0  # never shortened
    assert tmp_state.load().entries[9].state == "launched"


# ==============================================================================
# AC-14, FR-020: one cycle line per exit, one decision line per examined issue
# ==============================================================================

EXIT_TABLE = [
    (
        0,
        "mixed_decisions_and_launch",
        [(11, "assigned_other"), (12, "not_approved"), (13, "launched")],
    ),
    (2, "worktree_invalid", []),
    (3, "discovery_non_json", []),
    (4, "truncated_100", []),
    # the candidate that stops the cycle gets no decision line (Gate C fix C-2)
    (5, "rate_limit_on_issue", [(8, "assigned_other")]),
    (6, "store_invalid", []),
    (7, "launch_unknown", [(11, "launch_unknown")]),
    (75, "lock_held", []),
]


@pytest.mark.parametrize(("code", "name", "expected"), EXIT_TABLE)
def test_every_exit_appends_one_cycle_line_and_one_decision_per_issue__ac14_fr020(
    tmp_path, tmp_state, gh_world, code, name, expected
):
    res, _, _ = SCENARIOS[name](tmp_path, tmp_state, gh_world)
    assert res.exit_code == code
    lines = _audit_lines(tmp_state)
    assert lines == list(res.lines)
    cycle_line = _the_cycle_line(lines)
    assert cycle_line["exit"] == code
    assert lines[-1] is cycle_line  # decision lines first, the cycle line last
    assert {ln["cycle_id"] for ln in lines} == {res.cycle_id}
    decisions = _of_kind(lines, "decision")
    assert [(d["issue"], d["reason"]) for d in decisions] == expected


# ==============================================================================
# DF-41: the exit and the line kind follow audit.REASON_TABLE
# ==============================================================================

_DECISION_TABLE_KINDS = frozenset({"skip", "entry", "skip/warning"})
_WARNING_TABLE_KINDS = frozenset({"warning", "skip/warning"})


def check_line_kinds(lines) -> None:
    """Assert every line's reason is allowed on its line kind (DF-41), strictly.

    Parts C and D call this over the lines their scenarios write. A ``cycle``
    line names a cycle-kind reason whose table exit is the line's exit; the one
    other kind it may carry is an entry reason with table exit 7 (the exit-7
    reasons of the failed entry, design 4.3). A skip reason never sits on a
    cycle line, and a cycle reason never sits on a ``decision`` line. A clean
    cycle's line names ``cycle_complete`` (Gate C fix C-2, [PROPOSAL]).
    """
    for ln in lines:
        reason = ln["reason"]
        table_kind, table_exit = audit.REASON_TABLE[reason]
        if ln["kind"] == "cycle":
            assert cycle.exit_for(reason) == table_exit == ln["exit"]
            assert table_kind == "cycle" or (table_kind == "entry" and table_exit == 7)
        elif ln["kind"] == "decision":
            assert table_kind in _DECISION_TABLE_KINDS
        else:
            assert ln["kind"] == "warning"
            assert table_kind in _WARNING_TABLE_KINDS


@pytest.mark.parametrize("name", list(SCENARIOS))
def test_exit_and_kind_follow_reason_table__df41(tmp_path, tmp_state, gh_world, name):
    res, _, _ = SCENARIOS[name](tmp_path, tmp_state, gh_world)
    lines = _audit_lines(tmp_state)
    assert lines == list(res.lines)
    cycle_line = _the_cycle_line(lines)
    assert cycle_line["exit"] == res.exit_code
    assert cycle_line["reason"] == res.reason
    if res.exit_code != 0:
        assert cycle.exit_for(res.reason) == res.exit_code
        assert audit.REASON_TABLE[res.reason][1] == res.exit_code
    check_line_kinds(lines)


def test_check_line_kinds_rejects_a_skip_reason_on_a_failing_cycle_line__df41():
    base = {"ts": "2026-11-07T13:00:00Z", "host": "h", "login": None}
    bad = [{**base, "kind": "cycle", "reason": "not_approved", "exit": 3}]
    with pytest.raises(AssertionError):
        check_line_kinds(bad)


def test_check_line_kinds_rejects_a_warning_reason_on_a_decision_line__df41():
    base = {"ts": "2026-11-07T13:00:00Z", "host": "h", "login": None}
    lines = [
        {**base, "kind": "decision", "reason": "clock_skew", "issue": 9},
        {**base, "kind": "cycle", "reason": "cycle_complete", "exit": 0},
    ]
    with pytest.raises(AssertionError):
        check_line_kinds(lines)


@pytest.mark.parametrize("reason", ["not_approved", "launched", "already_dispatched"])
def test_check_line_kinds_rejects_a_skip_or_entry_reason_on_a_clean_cycle_line__df41(
    reason,
):
    base = {"ts": "2026-11-07T13:00:00Z", "host": "h", "login": None}
    with pytest.raises(AssertionError):
        check_line_kinds([{**base, "kind": "cycle", "reason": reason, "exit": 0}])


@pytest.mark.parametrize(
    "reason", ["rate_limit_clamped", "orca_not_found", "disabled_mid_cycle"]
)
def test_check_line_kinds_rejects_a_cycle_reason_on_a_decision_line__df41(reason):
    base = {"ts": "2026-11-07T13:00:00Z", "host": "h", "login": None}
    lines = [
        {**base, "kind": "decision", "reason": reason, "issue": 9},
        {**base, "kind": "cycle", "reason": reason, "exit": 0},
    ]
    with pytest.raises(AssertionError):
        check_line_kinds(lines)


def test_check_line_kinds_accepts_a_clean_cycle_and_an_exit_7_entry_reason__df41():
    base = {"ts": "2026-11-07T13:00:00Z", "host": "h", "login": None}
    check_line_kinds(
        [
            {**base, "kind": "decision", "reason": "launch_unknown", "issue": 9},
            {**base, "kind": "cycle", "reason": "launch_unknown", "exit": 7},
        ]
    )
    check_line_kinds(
        [
            {**base, "kind": "decision", "reason": "not_approved", "issue": 9},
            {**base, "kind": "cycle", "reason": "cycle_complete", "exit": 0},
        ]
    )


# ==============================================================================
# Part C: the per-candidate flow, launch order, dry-run and S1 (plan step 6.7)
#
# Same rules as part B: every scenario is a ``GhWorld`` over a ``FakeClock``, and
# every cycle's lines go through ``check_line_kinds`` (DF-41) via ``_lines_of``.
# ==============================================================================

_SEED_CWD = "/seed/worktree"
_OLD_LOGIN = "old-login"
_FULL_READS = ["comments", "events", "edits", "items"]  # r = 4, one page each
_LAUNCH_READS = [
    *_FULL_READS,
    "blockers",
    "reread",
    "events",
    "items",
    "blockers",
]  # the last four are the reserved calls, the field events the fifth
_LAUNCH_TRACE = [
    "user",
    "origin",
    "discover",
    "comments:9",
    "events:9",
    "edits:9",
    "items:9",
    "blockers:9",
    "probe",
    "reread:9",
    "events:9",
    "items:9",
    "blockers:9",
    "origin",
]
_CLAIM_9 = "/sc:issue --claim 9 --pipeline none --stage research"
_T_MARK = T_APPROVED + timedelta(minutes=1)  # a claim marker after the approval
_SHADOW_AT = "2026-11-07T13:00:00Z"  # CYCLE_NOW, as dry-run.json writes it


def _trace(world) -> list[str]:
    """Every runner call of ``world`` as ``user``, ``origin``, ``discover``,
    ``probe`` or ``<read>:<issue>``, in call order."""
    names: dict[tuple[str, ...], str] = {
        _USER_ARGV: "user",
        _discover_argv(world): "discover",
    }
    for n in world.issues:
        for page in range(1, github.PAGE_CAP + 1):
            names[tuple(github.argv_events(n, page, repo=github.REPO))] = f"events:{n}"
            names[tuple(github.argv_comments(n, page, repo=github.REPO))] = (
                f"comments:{n}"
            )
            names[
                tuple(
                    github.argv_comments(
                        n,
                        page,
                        repo=github.REPO,
                        marker=cycle.predicates.ADVANCE_MARKER_PREFIX,
                    )
                )
            ] = f"advance:{n}"
        names[tuple(github.argv_approval_events(n, repo=github.REPO))] = f"approval:{n}"
        names[tuple(github.argv_status_events(n, repo=github.REPO))] = f"status:{n}"
        names[tuple(github.argv_edits(n, repo=github.REPO))] = f"edits:{n}"
        names[tuple(github.argv_project_items(n, repo=github.REPO))] = f"items:{n}"
        names[tuple(github.argv_reread(n, repo=github.REPO))] = f"reread:{n}"
        for page in range(1, github.PAGE_CAP + 1):
            names[tuple(github.argv_blockers(n, page, repo=github.REPO))] = (
                f"blockers:{n}"
            )
    for permission in github.ROLE_PERMISSIONS:
        for page in range(1, github.PAGE_CAP + 1):
            argv = github.argv_role_holders(world.config.repo, permission, page)
            names[tuple(argv)] = "roles"
    out = []
    for argv, _ in world.runner.calls:
        if argv[0] == "git":
            out.append("origin")
        elif "skills" in argv:
            out.append("probe")
        else:
            name = names[argv]
            # The Approved field events (R35) are part of the events read.
            if not name.startswith("approval:"):
                out.append(name)
    return out


_APPROVAL_ID = int(T_APPROVED.timestamp())
"""A field event's id is its time in whole epoch seconds (R35, ``github._field_event``)."""


def _approval_calls(world) -> int:
    """How many Approved field event reads (R35) the cycle made, all issues."""
    return sum(
        1
        for argv, _ in world.runner.calls
        if argv[0] == "gh" and f"query={github.APPROVAL_EVENTS_QUERY}" in argv
    )


def _reads(world, n) -> list[str]:
    """The per-issue ``gh`` reads made for issue ``n``, in call order."""
    return [t.split(":")[0] for t in _trace(world) if t.endswith(f":{n}")]


def _touched(world) -> set[int]:
    return {n for n in world.issues if _reads(world, n)}


def _decisions(lines) -> list[tuple[int, str]]:
    return [(d["issue"], d["reason"]) for d in _of_kind(lines, "decision")]


def _lines_of(tmp_state, res) -> list[dict]:
    """The lines of one cycle, checked against the reason table (DF-41)."""
    lines = [ln for ln in _audit_lines(tmp_state) if ln["cycle_id"] == res.cycle_id]
    assert lines == list(res.lines)
    check_line_kinds(lines)
    return lines


def _entry(tmp_state, n):
    return tmp_state.load().entries.get(n)


def _seed_doc(tmp_state, **fields) -> None:
    tmp_state.save(replace(tmp_state.load(), **fields))


def _ctx(login=OWN_LOGIN, account_id=OWN_ID) -> record.PendingContext:
    return record.PendingContext(
        approver_id=APPROVER_ID,
        approval_event_id=2,
        approved_at=T_APPROVED,
        launch_cwd=_SEED_CWD,
        launch_login=login,
        launch_account_id=account_id,
    )


def _seed(tmp_state, n, kind, at, *, login=OWN_LOGIN, op="op-seed-0001"):
    """Store an entry of ``kind`` for issue ``n`` written at ``at``; return it."""
    doc = tmp_state.load()
    if kind == "failed":
        doc = record.fail(doc, n, "revalidation_transient", at)
    elif kind == "exhausted":
        for _ in range(record.MAX_ATTEMPTS):
            doc = record.fail(doc, n, "revalidation_transient", at)
    elif kind == "claimed":
        doc = record.mark_claimed(doc, n, at)
    else:
        doc = record.mark_pending(doc, n, _ctx(login), at)
        if kind == "launched":
            doc = record.mark_launched(doc, n, op, at)
        elif kind == "unknown":
            doc = record.mark_unknown(doc, n, op, at)
        elif kind == "spawn_error":
            doc = record.mark_spawn_error(doc, n, at)
        else:
            assert kind == "pending"
    tmp_state.save(doc)
    return doc.entries[n]


def _ev(world, *, trigger=T_TRIGGER, approval=T_APPROVED, approver=APPROVER_ID):
    """The two label events of an approved issue; ``None`` leaves one out."""
    cfg = world.config
    out = []
    if trigger is not None:
        out.append(
            label_event(
                1,
                "labeled",
                cfg.trigger_label,
                trigger,
                actor_id=2001,
                actor_login="issue-author",
            )
        )
    if approval is not None:
        out.append(
            label_event(
                2,
                "labeled",
                cfg.approval_label,
                approval,
                actor_id=approver,
                actor_login=OWN_LOGIN,
            )
        )
    return out


def _mark(at, **over):
    return marker_comment(1, at, **over)


def _on_nth(world, call, n, k, fn):
    """Run ``fn`` just before the ``k``-th (1-based) ``call`` read of issue ``n``."""
    seen = {"count": 0}

    def hook():
        seen["count"] += 1
        if seen["count"] == k:
            fn()

    world.on(call, hook, n=n)


# ==============================================================================
# Every per-issue skip reason, through a whole cycle
# ==============================================================================

_T_BEFORE_INIT = FIXED_NOW - timedelta(minutes=1)  # the store was created at FIXED_NOW
_RENAMED = label_event(
    3, "renamed", None, _T_MARK, actor_id=None, actor_login=None, actor_type=None
)

SKIP_CASES = [
    pytest.param(
        lambda w: w.issue(9, events=_ev(w, approval=None)),
        "not_approved",
        ["comments", "events"],
        id="no_approval_event",
    ),
    pytest.param(
        lambda w: w.issue(9, events=_ev(w, approver=9999)),
        "not_approved",
        ["comments", "events"],
        id="approver_not_on_the_list",
    ),
    pytest.param(
        lambda w: w.issue(
            9,
            events=[
                *_ev(w),
                label_event(
                    3,
                    "unlabeled",
                    w.config.approval_label,
                    T_APPROVED + timedelta(minutes=1),
                    actor_id=APPROVER_ID,
                    actor_login=OWN_LOGIN,
                ),
            ],
        ),
        "not_approved",
        ["comments", "events"],
        id="approval_field_no_longer_set",
    ),
    pytest.param(
        lambda w: w.issue(9, events=_ev(w, trigger=_T_MARK)),
        "approval_before_trigger",
        ["comments", "events"],
        id="approval_before_trigger",
    ),
    pytest.param(
        lambda w: w.issue(
            9,
            events=_ev(
                w,
                trigger=FIXED_NOW - timedelta(minutes=2),
                approval=_T_BEFORE_INIT,
            ),
        ),
        "approval_before_init",
        ["comments", "events"],
        id="approval_before_init",
    ),
    pytest.param(
        lambda w: w.issue(
            9,
            events=_ev(w, trigger=FIXED_NOW - timedelta(minutes=2), approval=FIXED_NOW),
        ),
        "approval_before_init",
        ["comments", "events"],
        id="approval_at_the_second_the_store_was_created",
    ),
    pytest.param(
        lambda w: w.issue(9, events=[*_ev(w), _ev(w)[0]]),
        "events_incomplete",
        ["comments", "events"],
        id="event_id_repeated",
    ),
    pytest.param(
        lambda w: w.issue(9, events=_ev(w, trigger=T_APPROVED)),
        "events_incomplete",
        ["comments", "events"],
        id="trigger_and_approval_in_the_same_second",
    ),
    pytest.param(
        lambda w: w.issue(9).fail("edits", "failed", n=9),
        "edits_unreadable",
        ["comments", "events", "edits"],
        id="edits_read_fails",
    ),
    pytest.param(
        lambda w: w.issue(9, edits={"edited_at": T_APPROVED}),
        "edited_after_approval",
        ["comments", "events", "edits"],
        id="body_edited_at_the_approval_second",
    ),
    pytest.param(
        lambda w: w.issue(9, edits={"edited_at": T_APPROVED + timedelta(seconds=1)}),
        "edited_after_approval",
        ["comments", "events", "edits"],
        id="body_edited_after_the_approval",
    ),
    pytest.param(
        lambda w: w.issue(
            9,
            edits={
                "comments": [
                    {
                        "id": 5,
                        "author": "other-user",
                        "created_at": _T_MARK,
                        "edited_at": None,
                    }
                ]
            },
        ),
        "edited_after_approval",
        ["comments", "events", "edits"],
        id="foreign_comment_after_the_approval",
    ),
    pytest.param(
        lambda w: w.issue(9, events=[*_ev(w), _RENAMED]),
        "edited_after_approval",
        ["comments", "events", "edits"],
        id="title_renamed_after_the_approval",
    ),
    pytest.param(
        lambda w: w.issue(9, items=[{"status": "In progress"}]),
        "project_mismatch",
        _FULL_READS,
        id="status_not_backlog",
    ),
    pytest.param(
        lambda w: w.issue(9, items=[{}, {}]),
        "project_mismatch",
        _FULL_READS,
        id="two_items_in_the_project",
    ),
    pytest.param(
        lambda w: w.issue(9, items=[{"archived": True}]),
        "project_mismatch",
        _FULL_READS,
        id="item_archived",
    ),
    pytest.param(
        lambda w: w.issue(9, items=[{"project_id": "PVT_other_project"}]),
        "project_mismatch",
        _FULL_READS,
        id="item_in_another_project",
    ),
    pytest.param(
        lambda w: w.issue(9, items=[{"status": None}]),
        "project_mismatch",
        _FULL_READS,
        id="item_without_a_status",
    ),
    pytest.param(
        lambda w: w.issue(9).fail("items", "failed", n=9),
        "project_unreadable",
        _FULL_READS,
        id="items_read_fails",
    ),
    pytest.param(
        lambda w: w.issue(9, assignees=[]), "unassigned", [], id="no_assignee"
    ),
    pytest.param(
        lambda w: w.issue(9, assignees=[OWN_LOGIN, "other-user"]),
        "assigned_other",
        [],
        id="own_and_other_assignee",
    ),
    pytest.param(
        lambda w: w.issue(9, assignees=["other-user"]),
        "assigned_other",
        [],
        id="only_another_assignee",
    ),
]


@pytest.mark.parametrize(("build", "reason", "reads"), SKIP_CASES)
def test_every_per_issue_skip_reason_through_a_whole_cycle__fr005_fr009_fr022(
    tmp_path, tmp_state, gh_world, build, reason, reads
):
    """AC-3, AC-4, FR-005, FR-007, FR-008, FR-009, FR-022: each skip row in a cycle."""
    world = gh_world()
    build(world)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, reason)]
    (decision,) = _of_kind(lines, "decision")
    assert "state" not in decision  # a skip writes no entry
    assert _reads(world, 9) == reads
    assert not _probed(world)
    assert deps.launcher.calls == []
    assert _the_cycle_line(lines)["gh_calls"] == 2 + len(reads) + _approval_calls(world)
    stored = tmp_state.load()
    assert stored.entries == {}
    assert dict(stored.considered) == {9: CYCLE_NOW}  # a skip is still examined
    assert stored.last_completed_cycle_at == CYCLE_NOW


@pytest.mark.parametrize(
    ("call", "how", "reason", "reads"),
    [
        ("events", "failed", "events_unreadable", ["comments", "events"]),
        ("comments", "failed", "marker_unreadable", ["comments"]),
        ("edits", "failed", "edits_unreadable", ["comments", "events", "edits"]),
        ("items", "failed", "project_unreadable", _FULL_READS),
        ("items", "non_json", "project_unreadable", _FULL_READS),
    ],
)
def test_an_unreadable_issue_skips_and_the_next_one_is_still_examined__fr007_fr022(
    tmp_path, tmp_state, gh_world, call, how, reason, reads
):
    world = gh_world()
    world.issue(8)
    world.issue(9)
    world.fail(call, how, n=8)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.launched_issue) == (0, 9)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(8, reason), (9, "launched")]
    assert _reads(world, 8) == reads
    assert _reads(world, 9) == _LAUNCH_READS
    assert deps.launcher.calls == [
        (ORCA_PATH, str(world.config.worktree), _CLAIM_9, 120.0)
    ]
    assert _entry(tmp_state, 8) is None
    assert _entry(tmp_state, 9).state == "launched"
    assert dict(tmp_state.load().considered) == {8: CYCLE_NOW, 9: CYCLE_NOW}
    assert _the_cycle_line(lines)["gh_calls"] == 2 + len(reads) + 9 + _approval_calls(
        world
    )


@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Debug"])
def test_the_prompt_sent_names_the_stage_of_the_issues_status__r23(
    tmp_path, tmp_state, gh_world, status
):
    world = gh_world()
    world.issue(9, items=[{"status": status}])
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert [c[2] for c in deps.launcher.calls] == [
        f"/sc:issue --claim 9 --pipeline none --stage {status.lower()}"
    ]


@pytest.mark.parametrize(
    ("pipeline", "arg"),
    [("Worktree", "worktree"), ("Full", "full"), ("Full Submit", "full --submit")],
)
def test_a_governed_level_launches_while_the_gate_is_open__r33(
    tmp_path, tmp_state, gh_world, pipeline, arg
):
    """The ship gate is open (the constant as committed): every level launches."""
    assert cycle.launch.GOVERNED_LEVELS_ALLOWED is True
    world = gh_world()
    world.issue(9, items=[{"pipeline": pipeline}])
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert [c[2] for c in deps.launcher.calls] == [
        f"/sc:issue --claim 9 --pipeline {arg} --stage research"
    ]


@pytest.mark.parametrize("pipeline", ["Worktree", "Full", "Full Submit"])
def test_a_governed_level_ends_level_gated_with_no_launch_and_no_store_write__r33(
    tmp_path, tmp_state, gh_world, pipeline, monkeypatch
):
    """With the ship gate closed (the constant set back to False) nothing but
    Pipeline None launches."""
    monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", False)
    world = gh_world()
    world.issue(9, items=[{"pipeline": pipeline}])
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "level_gated")]
    assert deps.launcher.calls == []
    assert not _probed(world)
    assert tmp_state.load().entries == {}  # a skip writes no entry
    assert not (tmp_state.state_dir / cycle.PROMPTS_FILE).exists()


@pytest.mark.parametrize("pipeline", [None, "None"])
def test_pipeline_none_still_launches_while_the_gate_is_closed__r33(
    tmp_path, tmp_state, gh_world, pipeline, monkeypatch
):
    monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", False)
    world = gh_world()
    world.issue(9, items=[{"pipeline": pipeline}])
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert len(deps.launcher.calls) == 1


def test_a_dry_run_reports_no_would_launch_for_a_gated_level__r33(
    tmp_path, tmp_state, gh_world, monkeypatch
):
    monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", False)
    world = gh_world()
    world.issue(9, items=[{"pipeline": "Full Submit"}])
    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
    assert res.would_launch is None
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "level_gated")]
    assert deps.launcher.calls == []


def test_a_launch_keeps_its_prompt_for_the_status_retry_command__r23(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, items=[{"status": "Debug"}])
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    kept = json.loads((tmp_state.state_dir / cycle.PROMPTS_FILE).read_text("utf-8"))
    assert kept == {"9": "/sc:issue --claim 9 --pipeline none --stage debug"}
    assert (tmp_state.state_dir / cycle.PROMPTS_FILE).stat().st_mode & 0o777 == 0o600


@pytest.mark.parametrize(
    ("examined", "reread"),
    [
        pytest.param(
            [{"status": "Research"}], [{"status": "Debug"}], id="status-moved"
        ),
        pytest.param(
            [{"pipeline": "Full Submit"}],
            [{"pipeline": None}],
            id="pipeline-lowered-to-none",
        ),
        pytest.param(
            [{"pipeline": "Full Submit"}],
            [{"pipeline": "Worktree"}],
            id="pipeline-lowered-to-worktree",
        ),
        pytest.param(
            [{"status": "Ready", "pipeline": "Worktree"}],
            [{"status": "Ready", "pipeline": None}],
            id="ready-pipeline-lowered-to-none",
        ),
    ],
)
def test_a_status_or_pipeline_moved_between_examine_and_launch_fails__r27(
    tmp_path, tmp_state, gh_world, examined, reread, monkeypatch
):
    """The examined Status and Pipeline must equal the re-read ones."""
    monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", True)  # gate open
    world = gh_world()
    world.issue(9, items=examined)
    _on_nth(world, "items", 9, 2, lambda: world.update(9, items=reread))
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_failed")]
    assert deps.launcher.calls == []
    assert tmp_state.load().entries == {}


def test_a_launch_account_approval_launches_by_default__r33(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)  # the default approver is the launch account's id
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]


def test_an_excluded_approval_gives_no_launch_at_examine_time__r33(
    tmp_path, tmp_state, gh_world
):
    config = make_config(tmp_path, approval_excluded_ids=frozenset({APPROVER_ID}))
    world = gh_world(config=config)
    world.issue(9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
    assert deps.launcher.calls == []


def test_an_excluded_approval_that_appears_before_launch_is_refused__r33(
    tmp_path, tmp_state, gh_world
):
    """Another approver approves at examine time; the excluded account approves
    later and becomes the latest approval, so the re-read refuses the launch."""
    config = make_config(tmp_path, approval_excluded_ids=frozenset({APPROVER_ID}))
    world = gh_world(config=config)
    other = 4242
    approvers = config.approvers_file
    approvers.write_text(f"{APPROVER_ID}\n{other}\n", encoding="utf-8")
    approvers.chmod(0o600)
    first = _ev(world, approver=other)
    later = label_event(
        3,
        "labeled",
        world.config.approval_label,
        T_APPROVED + timedelta(minutes=1),
        actor_id=APPROVER_ID,
        actor_login=OWN_LOGIN,
    )
    world.issue(9, events=first)
    _on_nth(world, "events", 9, 2, lambda: world.update(9, events=[*first, later]))
    res, deps = _run(tmp_path, tmp_state, world)
    assert deps.launcher.calls == []
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_failed")]
    assert tmp_state.load().entries == {}


def test_a_real_label_named_issue_watch_approved_never_approves__r35(
    tmp_path, tmp_state, gh_world
):
    """R35: only the Approved field approves; the old label by an approver does not."""
    world = gh_world()
    events = [
        *_ev(world, approval=None),
        label_event(
            2,
            "labeled",
            "issue-watch:approved",
            T_APPROVED,
            actor_id=APPROVER_ID,
            actor_login=OWN_LOGIN,
        ),
    ]
    world.issue(9, events=events)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
    assert deps.launcher.calls == []


def test_a_bot_setting_the_approved_field_never_approves__r35(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    events = _ev(world)
    events[-1].update(actor_type="Bot", actor_login="approver-app[bot]")
    world.issue(9, events=events)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
    assert deps.launcher.calls == []


def test_the_approval_time_is_the_latest_approved_event__r35(
    tmp_path, tmp_state, gh_world
):
    """A foreign comment between two sets is before the latest approval: it launches."""
    world = gh_world()
    later = T_APPROVED + timedelta(minutes=10)
    events = [
        *_ev(world),
        label_event(
            3,
            "unlabeled",
            world.config.approval_label,
            T_APPROVED + timedelta(minutes=3),
            actor_id=APPROVER_ID,
            actor_login=OWN_LOGIN,
        ),
        label_event(
            4,
            "labeled",
            world.config.approval_label,
            later,
            actor_id=APPROVER_ID,
            actor_login=OWN_LOGIN,
        ),
    ]
    comment = {
        "id": 1,
        "author": "someone-else",
        "created_at": T_APPROVED + timedelta(minutes=5),
        "edited_at": None,
    }
    world.issue(9, events=events, edits={"comments": [comment]})
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _entry(tmp_state, 9).approved_at == later


def test_a_marker_read_failure_never_counts_as_claimed__fr009_df02(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, markers=[_mark(_T_MARK)])
    world.fail("comments", "failed", n=9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "marker_unreadable")]
    assert _entry(tmp_state, 9) is None  # not claimed, not launched
    assert deps.launcher.calls == []


# ==============================================================================
# Skips that come from the stored entry: already_dispatched, in_backoff, day_cap
# ==============================================================================

_PENDING_AT = CYCLE_NOW - timedelta(minutes=10)


@pytest.mark.parametrize("kind", ["launched", "unknown", "spawn_error"])
def test_a_dispatched_entry_without_a_fresh_marker_skips_already_dispatched__fr009(
    tmp_path, tmp_state, gh_world, kind
):
    """AC-9, FR-009, FR-015: no automatic retry of a launched or unknown entry."""
    world = gh_world()
    world.issue(9, markers=[_mark(_PENDING_AT - timedelta(seconds=301))])
    seeded = _seed(tmp_state, 9, kind, _PENDING_AT)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, "already_dispatched")]
    assert _reads(world, 9) == ["comments"]  # the marker only, no approval reads
    assert _entry(tmp_state, 9) == seeded
    assert deps.launcher.calls == []


def test_a_claimed_entry_skips_already_dispatched_after_one_project_read__fr009(
    tmp_path, tmp_state, gh_world
):
    """Issue 891: a claimed entry costs one Project read; a Status other than
    Implement keeps it dispatched and is recorded as the last seen Status."""
    world = gh_world()
    world.issue(9)
    seeded = _seed(tmp_state, 9, "claimed", _PENDING_AT)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert _reads(world, 9) == ["items"]
    assert _entry(tmp_state, 9) == seeded
    assert tmp_state.load().seen_status == {9: ("Research", CYCLE_NOW)}
    assert deps.launcher.calls == []


def test_a_pending_entry_at_cycle_start_is_swept_then_skipped__fr011(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _seed(tmp_state, 9, "pending", _PENDING_AT)
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [
        (9, "pending_orphan"),
        (9, "already_dispatched"),
    ]
    sweep, skip = _of_kind(lines, "decision")
    assert sweep["state"] == "abandoned"
    assert "state" not in skip
    stored = _entry(tmp_state, 9)
    assert (stored.state, stored.last_reason, stored.launches) == (
        "abandoned",
        "pending_orphan",
        1,
    )
    assert deps.launcher.calls == []


@pytest.mark.parametrize("age_s", [0, 300, 599])
def test_a_failed_entry_inside_the_10_minute_backoff_skips_in_backoff__df43(
    tmp_path, tmp_state, gh_world, age_s
):
    world = gh_world()
    world.issue(9)
    seeded = _seed(tmp_state, 9, "failed", CYCLE_NOW - timedelta(seconds=age_s))
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "in_backoff")]
    assert _reads(world, 9) == ["comments", "events"]
    assert _entry(tmp_state, 9) == seeded
    assert deps.launcher.calls == []


def test_a_failed_entry_in_backoff_stays_in_backoff_when_the_approval_is_gone__df43(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, events=_ev(world, approval=None))
    seeded = _seed(tmp_state, 9, "failed", CYCLE_NOW - timedelta(minutes=1))
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "in_backoff")]
    assert _entry(tmp_state, 9) == seeded


def test_a_failed_entry_in_backoff_stays_in_backoff_when_events_cannot_be_read__df43(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.fail("events", "failed", n=9)
    seeded = _seed(tmp_state, 9, "failed", CYCLE_NOW - timedelta(minutes=1))
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "in_backoff")]
    assert _entry(tmp_state, 9) == seeded


def _day_cap_entries(tmp_state, times):
    for n, at in enumerate(times, start=101):
        _seed(tmp_state, n, "unknown", at)


_HOUR = timedelta(hours=1)
_DAY = timedelta(hours=24)


@pytest.mark.parametrize(
    "times",
    [
        [CYCLE_NOW - _HOUR] * 50,
        [CYCLE_NOW - _HOUR] * 49 + [CYCLE_NOW - _DAY + timedelta(seconds=1)],
        [CYCLE_NOW] * 50,
    ],
    ids=["fifty_in_the_last_day", "oldest_one_second_inside_the_window", "fifty_now"],
)
def test_fifty_launches_in_the_rolling_day_skip_day_cap__fr024(
    tmp_path, tmp_state, gh_world, times
):
    world = gh_world()
    world.issue(9)
    _day_cap_entries(tmp_state, times)
    before = tmp_state.load().entries
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, "day_cap")]
    assert _reads(world, 9) == []  # a local check: no read at all
    assert tmp_state.load().entries == before
    assert deps.launcher.calls == []
    assert _the_cycle_line(lines)["gh_calls"] == 2


def test_forty_nine_launches_in_the_rolling_day_still_allow_one_more__fr024(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 49)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.launched_issue) == (0, 9)  # 49 inside the window
    assert len(deps.launcher.calls) == 1


def test_the_day_cap_window_is_half_open_at_24_hours__fr024(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 49 + [CYCLE_NOW - _DAY])
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.launched_issue) == (0, 9)  # 49 inside the window
    assert len(deps.launcher.calls) == 1


def test_the_consumed_log_counts_toward_the_day_cap__fr024(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 49)
    _seed_doc(tmp_state, consumed_log=(CYCLE_NOW - 2 * _HOUR,))
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "day_cap")]
    assert deps.launcher.calls == []


# ==============================================================================
# AC-5, FR-009: the claimed paths
# ==============================================================================


def test_an_own_claim_marker_gives_claimed_and_no_launch__ac5_fr009(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, markers=[_mark(_T_MARK)])
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.launched_issue) == (0, None)
    lines = _lines_of(tmp_state, res)
    (decision,) = _of_kind(lines, "decision")
    assert (decision["issue"], decision["reason"], decision["state"]) == (
        9,
        "claimed",
        "claimed",
    )
    assert (
        decision["approver_id"],
        decision["approval_event_id"],
        decision["approved_at"],
    ) == (APPROVER_ID, _APPROVAL_ID, "2026-11-07T12:02:00Z")
    assert _reads(world, 9) == ["comments", "events"]  # claimed before the edit reads
    assert not _probed(world)
    assert deps.launcher.calls == []
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.launches, entry.attempts) == ("claimed", 0, 0)
    assert (entry.consumed_at, entry.pending_at) == (None, None)
    assert entry.last_reason == "claimed"
    assert (entry.approver_id, entry.approval_event_id, entry.approved_at) == (
        APPROVER_ID,
        _APPROVAL_ID,
        T_APPROVED,
    )
    assert tmp_state.load().last_completed_cycle_at == CYCLE_NOW


def test_a_marker_edited_after_the_approval_still_claims__ac5_fr009(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(
        9,
        markers=[_mark(T_APPROVED - timedelta(minutes=1), updated_at=_T_MARK)],
    )
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    assert deps.launcher.calls == []


@pytest.mark.parametrize(
    ("marker", "claimed"),
    [
        (_mark(T_APPROVED + timedelta(seconds=1)), True),
        (_mark(T_APPROVED), False),
        (_mark(T_APPROVED - timedelta(seconds=1)), False),
        (_mark(_T_MARK, login="other-user"), False),
        (_mark(_T_MARK, marker=False), False),
    ],
    ids=[
        "one_second_after",
        "at_the_approval_second",
        "before_the_approval",
        "another_author",
        "no_marker_text",
    ],
)
def test_the_marker_must_be_own_and_strictly_after_the_approval__ac5_fr009(
    tmp_path, tmp_state, gh_world, marker, claimed
):
    world = gh_world()
    world.issue(9, markers=[marker])
    res, deps = _run(tmp_path, tmp_state, world)
    expected = "claimed" if claimed else "launched"
    assert _decisions(_lines_of(tmp_state, res)) == [(9, expected)]
    assert len(deps.launcher.calls) == (0 if claimed else 1)
    assert _entry(tmp_state, 9).state == expected


@pytest.mark.parametrize(
    ("kind", "marker_at", "claimed"),
    [
        ("launched", _PENDING_AT + timedelta(minutes=1), True),
        ("launched", _PENDING_AT - timedelta(seconds=300), True),
        ("launched", _PENDING_AT - timedelta(seconds=301), False),
        ("unknown", _PENDING_AT + timedelta(minutes=1), True),
        ("unknown", _PENDING_AT - timedelta(seconds=301), False),
        ("spawn_error", _PENDING_AT + timedelta(minutes=1), True),
        ("spawn_error", _PENDING_AT - timedelta(seconds=301), False),
    ],
)
def test_a_marker_after_pending_at_claims_a_dispatched_entry__ac5_fr009(
    tmp_path, tmp_state, gh_world, kind, marker_at, claimed
):
    world = gh_world()
    world.issue(9, markers=[_mark(marker_at)])
    seeded = _seed(tmp_state, 9, kind, _PENDING_AT)
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert deps.launcher.calls == []
    assert _reads(world, 9) == ["comments"]
    entry = _entry(tmp_state, 9)
    if not claimed:
        assert _decisions(lines) == [(9, "already_dispatched")]
        assert entry == seeded  # an older marker leaves the state alone
        return
    (decision,) = _of_kind(lines, "decision")
    assert (decision["reason"], decision["state"]) == ("claimed", "claimed")
    assert entry == replace(
        seeded,
        state="claimed",
        updated_at=CYCLE_NOW,
        last_reason="spawn_error" if kind == "spawn_error" else "claimed",
    )
    assert (entry.launches, entry.consumed_at) == (1, _PENDING_AT)  # kept


@pytest.mark.parametrize("age", [timedelta(minutes=30), timedelta(minutes=1)])
def test_a_failed_entry_with_a_marker_after_the_approval_becomes_claimed__ac5_fr009(
    tmp_path, tmp_state, gh_world, age
):
    world = gh_world()
    world.issue(9, markers=[_mark(_T_MARK)])
    _seed(tmp_state, 9, "failed", CYCLE_NOW - age)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    assert _reads(world, 9) == ["comments", "events"]
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.attempts, entry.launches) == ("claimed", 1, 0)
    assert (entry.consumed_at, entry.pending_at) == (None, None)
    assert (entry.approver_id, entry.approval_event_id, entry.approved_at) == (
        APPROVER_ID,
        _APPROVAL_ID,
        T_APPROVED,
    )
    assert deps.launcher.calls == []


# ==============================================================================
# Tombstones: an abandoned entry with no pending_at (attempts_exhausted)
# ==============================================================================


def test_a_tombstone_with_an_own_marker_after_the_approval_becomes_claimed__df43(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, markers=[_mark(_T_MARK)])
    seeded = _seed(tmp_state, 9, "exhausted", CYCLE_NOW - timedelta(hours=2))
    assert (seeded.state, seeded.last_reason) == ("abandoned", "attempts_exhausted")
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    (decision,) = _of_kind(lines, "decision")
    assert (decision["reason"], decision["state"]) == ("claimed", "claimed")
    assert _reads(world, 9) == ["comments", "events"]
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.attempts, entry.launches) == ("claimed", 3, 0)
    assert (entry.consumed_at, entry.last_reason) == (None, "claimed")
    assert (entry.approver_id, entry.approval_event_id, entry.approved_at) == (
        APPROVER_ID,
        _APPROVAL_ID,
        T_APPROVED,
    )
    assert deps.launcher.calls == []


@pytest.mark.parametrize(
    ("build", "reason", "reads"),
    [
        pytest.param(
            lambda w: w.issue(9, events=_ev(w, approval=None)),
            "already_dispatched",
            ["comments", "events"],
            id="no_approval_can_be_established",
        ),
        pytest.param(
            lambda w: w.issue(9).fail("events", "failed", n=9),
            "already_dispatched",
            ["comments", "events"],
            id="events_unreadable",
        ),
        pytest.param(
            lambda w: w.issue(9),
            "already_dispatched",
            ["comments", "events"],
            id="approved_but_no_marker",
        ),
        pytest.param(
            lambda w: w.issue(9, markers=[_mark(T_APPROVED)]),
            "already_dispatched",
            ["comments", "events"],
            id="marker_at_the_approval_second",
        ),
        pytest.param(
            lambda w: w.issue(9).fail("comments", "failed", n=9),
            "marker_unreadable",
            ["comments"],
            id="marker_unreadable",
        ),
    ],
)
def test_a_tombstone_without_a_claim_is_skipped_and_never_raises__df43(
    tmp_path, tmp_state, gh_world, build, reason, reads
):
    world = gh_world()
    build(world)
    seeded = _seed(tmp_state, 9, "exhausted", CYCLE_NOW - timedelta(hours=2))
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
    assert _reads(world, 9) == reads
    assert _entry(tmp_state, 9) == seeded
    assert deps.launcher.calls == []


# ==============================================================================
# DF-47: entries are keyed by issue number, not by login
# ==============================================================================


@pytest.mark.parametrize("kind", ["launched", "unknown", "spawn_error"])
def test_an_entry_of_another_login_is_not_launched_again__df47_nfr005(
    tmp_path, tmp_state, gh_world, kind
):
    world = gh_world()  # discovery now runs under OWN_LOGIN
    world.issue(9)
    seeded = _seed(tmp_state, 9, kind, _PENDING_AT, login=_OLD_LOGIN)
    assert seeded.launch_login == _OLD_LOGIN
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert deps.launcher.calls == []
    assert not _probed(world)
    assert _entry(tmp_state, 9) == seeded  # still names the first login


# ==============================================================================
# FR-010 and FR-014: the launch steps, in order
# ==============================================================================


def test_the_launch_steps_run_in_the_fr014_order_and_pending_is_durable__fr010_fr014(
    tmp_path, tmp_state, gh_world
):
    """AC-6, FR-010, FR-014: pending with launches 1 is saved before the launch."""
    world = gh_world()
    world.issue(9)
    stored_at_origin: list[dict] = []
    world.on("origin", lambda: stored_at_origin.append(dict(tmp_state.load().entries)))
    seen: list[tuple[dict, int]] = []

    def peek():
        raw = json.loads((tmp_state.state_dir / "dispatch.json").read_text("utf-8"))
        seen.append((raw["entries"], len(world.runner.calls)))

    launcher = FakeLauncher([launched_outcome()], on_call=peek)
    res, deps = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (res.exit_code, res.launched_issue) == (0, 9)
    assert _trace(world) == _LAUNCH_TRACE
    # Both origin checks (cycle start and just before pending) saw no entry yet.
    assert stored_at_origin == [{}, {}]
    # Every read and probe call is done when the launch call starts.
    ((entries, calls_at_launch),) = seen
    assert calls_at_launch == len(_LAUNCH_TRACE) + _approval_calls(world)
    # The watcher-made id is in the entry at call time and is the id sent.
    (sent,) = launcher.operation_ids
    assert ORCA_ID_PATTERN.fullmatch(sent or "")
    assert sent == orca_id_at(CYCLE_NOW, 1)  # the injected maker, first call
    assert entries == {
        "9": {
            "issue": 9,
            "state": "pending",
            "attempts": 0,
            "launches": 1,
            "operation_id": sent,
            "approver_id": APPROVER_ID,
            "approval_event_id": _APPROVAL_ID,
            "approved_at": "2026-11-07T12:02:00Z",
            "launch_cwd": str(world.config.worktree),
            "launch_login": OWN_LOGIN,
            "launch_account_id": OWN_ID,
            "consumed_at": _SHADOW_AT,
            "pending_at": _SHADOW_AT,
            "created_at": _SHADOW_AT,
            "updated_at": _SHADOW_AT,
            "lease_expires_at": None,
            "last_reason": None,
            "retry_at": None,
            "launch_prompt": _CLAIM_9,
        }
    }
    assert launcher.calls == [(ORCA_PATH, str(world.config.worktree), _CLAIM_9, 120.0)]
    assert len(launcher.argvs[0]) == 14  # the id travels as ``--retry-launch <id>``
    assert launcher.argvs[0][-3:] == ["--retry-launch", sent, "--json"]
    # After the launch the stored prompt is the one the launcher received.
    assert _entry(tmp_state, 9).launch_prompt == launcher.calls[0][2]
    probe_at = next(i for i, (a, _) in enumerate(world.runner.calls) if "skills" in a)
    assert world.runner.timeouts[probe_at] == 10.0
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.operation_id, entry.launches) == (
        "launched",
        "op-test-0001",
        1,
    )
    assert entry.lease_expires_at == CYCLE_NOW + timedelta(minutes=60)
    assert entry.last_reason == "launched"
    lines = _lines_of(tmp_state, res)
    (decision,) = _of_kind(lines, "decision")
    assert (decision["reason"], decision["state"]) == ("launched", "launched")
    assert (decision["approver_id"], decision["approval_event_id"]) == (
        APPROVER_ID,
        _APPROVAL_ID,
    )
    assert _the_cycle_line(lines)["gh_calls"] == 11 + _approval_calls(world)
    assert tmp_state.load().last_completed_cycle_at == CYCLE_NOW


_UNKNOWN_OUTCOMES = [
    pytest.param(
        lambda: cycle.launch.outcome_of(command_result(timed_out=True)),
        None,
        id="timeout",
    ),
    pytest.param(
        lambda: cycle.launch.outcome_of(command_result(stdout="not json")),
        None,
        id="non_json",
    ),
    pytest.param(
        lambda: cycle.launch.outcome_of(command_result(returncode=1)),
        None,
        id="non_zero_exit",
    ),
    # Both Orca replies come from `_assumed_shape` fixtures (design 8.4, DF-32);
    # test_launch.py pins where each fixture holds, or lacks, its id.
    pytest.param(
        lambda: cycle.launch.outcome_of(
            command_result(
                stdout=json.dumps(
                    load_fixture("orca_launch_no_operation_id.json")["payload"]
                )
            )
        ),
        None,
        id="no_operation_id",
    ),
    pytest.param(
        lambda: cycle.launch.outcome_of(
            command_result(
                stdout=json.dumps(
                    load_fixture("orca_launch_empty_operation_id.json")["payload"]
                )
            )
        ),
        None,
        id="empty_operation_id",
    ),
    pytest.param(unknown_outcome, "op-test-0001", id="agent_session_operation_unknown"),
]


@pytest.mark.parametrize(("outcome", "operation_id"), _UNKNOWN_OUTCOMES)
def test_an_unknown_launch_outcome_is_exit_7_and_consumes_the_slot__fr014(
    tmp_path, tmp_state, gh_world, outcome, operation_id
):
    world = gh_world()
    world.issue(9)
    pending_seen: list[dict] = []

    def peek():
        raw = json.loads((tmp_state.state_dir / "dispatch.json").read_text("utf-8"))
        pending_seen.append(raw["entries"]["9"])

    launcher = FakeLauncher([outcome()], on_call=peek)
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (res.exit_code, res.reason, res.launched_issue) == (
        7,
        "launch_unknown",
        None,
    )
    assert len(launcher.calls) == 1
    assert [(p["state"], p["launches"]) for p in pending_seen] == [("pending", 1)]
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.launches, entry.attempts) == ("unknown", 1, 0)
    # The entry holds the id saved before the call, whatever the outcome supplied
    # (``operation_id`` is what the outcome carried, None or a different id).
    (sent,) = launcher.operation_ids
    assert ORCA_ID_PATTERN.fullmatch(sent or "")
    assert pending_seen[0]["operation_id"] == sent
    assert entry.operation_id == sent
    assert operation_id != sent
    assert entry.last_reason == "launch_unknown"
    assert (entry.consumed_at, entry.pending_at) == (CYCLE_NOW, CYCLE_NOW)
    lines = _lines_of(tmp_state, res)
    (decision,) = _of_kind(lines, "decision")
    assert (decision["reason"], decision["state"]) == ("launch_unknown", "unknown")
    cycle_line = _the_cycle_line(lines)
    assert (cycle_line["exit"], cycle_line["reason"]) == (7, "launch_unknown")
    assert tmp_state.load().last_completed_cycle_at is None  # exit 7 is no health stamp


def test_a_spawn_error_is_abandoned_spawn_error_and_exit_7__fr014(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    held: list[str | None] = []

    def peek():
        raw = json.loads((tmp_state.state_dir / "dispatch.json").read_text("utf-8"))
        held.append(raw["entries"]["9"]["operation_id"])

    launcher = FakeLauncher([spawn_error_outcome()], on_call=peek)
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (res.exit_code, res.reason, res.launched_issue) == (7, "spawn_error", None)
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.launches, entry.last_reason) == (
        "abandoned",
        1,
        "spawn_error",
    )
    # The id was saved before the call; nothing was sent, so the outcome clears it,
    # and an abandoned entry is never replayable.
    assert launcher.operation_ids == held and ORCA_ID_PATTERN.fullmatch(held[0] or "")
    assert entry.operation_id is None
    assert record.retry_due(entry, CYCLE_NOW) == "not_unknown"
    assert entry.pending_at == CYCLE_NOW
    lines = _lines_of(tmp_state, res)
    (decision,) = _of_kind(lines, "decision")
    assert (decision["reason"], decision["state"]) == ("spawn_error", "abandoned")
    assert _the_cycle_line(lines)["exit"] == 7


# ==============================================================================
# Issue 1062: the watcher makes the operation id, saves it with the pending entry
# before the call, and sends it as ``--retry-launch <id>``
# ==============================================================================

# The first id the injected maker of ``make_deps`` returns for a cycle at CYCLE_NOW.
_SAVED_ID = orca_id_at(CYCLE_NOW, 1)
_OTHER_ID = orca_id_at(CYCLE_NOW, 2)


def test_the_pending_entry_holds_the_id_prompt_and_approval_when_the_call_starts__issue_1062(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    seen: list[dict] = []

    def peek():
        raw = json.loads((tmp_state.state_dir / "dispatch.json").read_text("utf-8"))
        seen.append(raw["entries"]["9"])

    launcher = FakeLauncher([launched_outcome()], on_call=peek)
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert res.launched_issue == 9
    (at_call,) = seen
    (sent,) = launcher.operation_ids
    assert sent == _SAVED_ID and ORCA_ID_PATTERN.fullmatch(sent)
    assert at_call["state"] == "pending"
    assert at_call["operation_id"] == sent  # saved before the call, the id passed
    assert at_call["launch_prompt"] == _CLAIM_9 == launcher.calls[0][2]
    assert (
        at_call["approver_id"],
        at_call["approval_event_id"],
        at_call["approved_at"],
    ) == (APPROVER_ID, _APPROVAL_ID, "2026-11-07T12:02:00Z")


def test_a_failed_pending_save_makes_one_id_and_never_calls_the_launcher__issue_1062(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    store = FailingStore(tmp_state, fail_saves=(1,), error=OSError("fake: disk full"))
    deps = world.deps(tmp_path, tmp_state)
    made: list[str] = []
    maker = deps.new_operation_id
    deps = replace(
        deps,
        store=store,
        new_operation_id=lambda when: made.append(maker(when)) or made[-1],
    )
    res = cycle.run_cycle(deps, False)
    assert (res.exit_code, res.reason, res.launched_issue) == (
        6,
        "state_dir_unwritable",
        None,
    )
    assert made == [_SAVED_ID]
    assert deps.launcher.calls == [] and deps.launcher.operation_ids == []
    assert store.saves == 1
    assert tmp_state.load().entries == {}  # no entry, so no id on disk


def test_a_deadline_passed_after_the_pending_save_drops_the_id_and_the_next_cycle_makes_a_new_one__issue_1062(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _seed_doc(tmp_state)  # dispatch.json exists before the cycle
    store = _SlowPendingSaveStore(tmp_state, world.clock, 121)
    deps = replace(world.deps(tmp_path, tmp_state), store=store)
    res = cycle.run_cycle(deps, False)
    assert res.launched_issue is None
    assert deps.launcher.calls == [] and deps.launcher.operation_ids == []
    dropped = store.saved[0].entries[9].operation_id  # the pending save held it
    assert dropped == _SAVED_ID
    assert 9 not in store.saved[1].entries  # the restore dropped entry and id
    assert tmp_state.load().entries == {}
    # The next cycle (a later clock, a working store) makes and sends a fresh id.
    launcher = FakeLauncher([launched_outcome()])
    again, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert again.launched_issue == 9
    (fresh,) = launcher.operation_ids
    assert ORCA_ID_PATTERN.fullmatch(fresh or "") and fresh != dropped


def _success_reply(op_id: str):
    reply = load_fixture("orca_launch_success.json")["payload"]
    reply["result"]["operationId"] = op_id  # the captured fixture stays as it is
    return command_result(stdout=json.dumps(reply))


_FIRST_SEND_REPLIES = [
    # A fake runner that times out: the call never reaches the host.
    pytest.param(lambda: command_result(timed_out=True), "unknown", id="timeout"),
    pytest.param(lambda: command_result(stdout="not json"), "unknown", id="non_json"),
    pytest.param(
        lambda: command_result(
            stdout=json.dumps(
                load_fixture("orca_launch_no_operation_id.json")["payload"]
            )
        ),
        "unknown",
        id="no_reply_id",
    ),
    pytest.param(lambda: command_result(returncode=1), "unknown", id="non_zero_exit"),
    pytest.param(lambda: _success_reply(_SAVED_ID), "launched", id="matching_id"),
    pytest.param(lambda: _success_reply(_OTHER_ID), "unknown", id="mismatched_id"),
]


@pytest.mark.parametrize(("reply", "state"), _FIRST_SEND_REPLIES)
def test_every_first_send_outcome_leaves_the_saved_id_in_the_entry__issue_1062(
    tmp_path, tmp_state, gh_world, reply, state
):
    world = gh_world()
    world.issue(9)
    worktree = world.config.worktree
    key = tuple(launch.retry_argv(ORCA_PATH, worktree, _CLAIM_9, _SAVED_ID))
    world.runner.script[key] = reply()
    deps = replace(
        world.deps(tmp_path, tmp_state, launcher=launch.OrcaLauncher(world.runner)),
        new_operation_id=lambda when: _SAVED_ID,
    )
    res = cycle.run_cycle(deps, False)
    assert world.runner.unexpected == []
    # exactly one launch call: the 14-element argv, 120 s, in the worktree
    assert [c for c in world.runner.calls if c[0] == key] == [(key, str(worktree))]
    assert world.runner.calls[-1][0] == key
    # The ``gh_world`` teardown allows only the 5 to 20 s of gh, git and the probe,
    # so the launch's own 120 s (never shortened) is taken out after the check.
    assert world.runner.timeouts.pop() == 120.0
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.launches) == (state, 1)
    assert entry.operation_id == _SAVED_ID  # a launched reply id equals it too
    decisions = _decisions(_lines_of(tmp_state, res))
    if state == "unknown":
        assert (res.exit_code, res.reason) == (7, "launch_unknown")
        assert decisions == [(9, "launch_unknown")]
    else:
        assert (res.exit_code, res.launched_issue) == (0, 9)
        assert decisions == [(9, "launched")]
    # a store reload gives an equal entry
    tmp_state.save(tmp_state.load())
    assert _entry(tmp_state, 9) == entry


def test_a_dry_run_makes_no_id_and_calls_no_launcher__issue_1062(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    made: list[datetime] = []
    deps = replace(
        world.deps(tmp_path, tmp_state),
        new_operation_id=lambda when: made.append(when) or _SAVED_ID,
    )
    res = cycle.run_cycle(deps, True)
    assert res.would_launch == 9
    assert made == []  # the id maker is never called
    assert deps.launcher.calls == [] and deps.launcher.operation_ids == []
    assert tmp_state.load().entries == {}


@pytest.mark.parametrize("how", ["non_json", "timeout", "failed"])
def test_a_failing_probe_is_exit_2_orca_not_found_and_writes_no_entry__fr013_fr014(
    tmp_path, tmp_state, gh_world, how
):
    world = gh_world()
    world.issue(9)
    world.fail("probe", how)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (2, "orca_not_found")
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == []  # the stopping candidate has no decision line (C-2)
    assert _reads(world, 9) == [*_FULL_READS, "blockers"]  # the probe comes last
    assert _trace(world)[-1] == "probe"
    assert deps.launcher.calls == []
    stored = tmp_state.load()
    assert stored.entries == {}
    assert dict(stored.considered) == {9: CYCLE_NOW}  # a launch-step stop still stamps
    assert stored.last_completed_cycle_at is None
    cycle_line = _the_cycle_line(lines)
    assert (cycle_line["exit"], cycle_line["reason"]) == (2, "orca_not_found")


def test_no_orca_cli_on_the_path_is_exit_2_without_a_probe_call__fr013(
    tmp_path, tmp_state, gh_world
):
    world = gh_world(which=lambda name: None)
    world.issue(9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (2, "orca_not_found")
    assert not _probed(world)
    assert _trace(world)[-1] == "blockers:9"
    assert deps.launcher.calls == []
    assert tmp_state.load().entries == {}


def test_a_prompt_value_error_writes_failed_prompt_invalid__fr012_fr014(
    tmp_path, tmp_state, gh_world, monkeypatch
):
    def refuse(n, status, pipeline):
        raise ValueError("no prompt")

    monkeypatch.setattr(cycle.launch, "build_claim_prompt", refuse)
    world = gh_world()
    world.issue(9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (7, "prompt_invalid")
    assert deps.launcher.calls == []
    assert (
        _trace(world)[-1] == "blockers:9"
    )  # the prompt is built after the re-read (R27)
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.attempts, entry.launches) == ("failed", 1, 0)
    assert (entry.consumed_at, entry.pending_at) == (None, None)
    assert (entry.last_reason, entry.updated_at) == ("prompt_invalid", CYCLE_NOW)
    lines = _lines_of(tmp_state, res)
    (decision,) = _of_kind(lines, "decision")
    assert (decision["reason"], decision["state"]) == ("prompt_invalid", "failed")
    assert _the_cycle_line(lines)["exit"] == 7


def test_the_launch_steps_stop_at_the_first_launch_outcome__fr016_s1(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.issue(10)
    launcher = FakeLauncher([unknown_outcome()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert res.exit_code == 7
    assert _touched(world) == {9}  # issue 10 is neither read nor stamped
    assert dict(tmp_state.load().considered) == {9: CYCLE_NOW}
    assert _entry(tmp_state, 10) is None


# ==============================================================================
# FR-011: the re-read just before the pending write
# ==============================================================================


@pytest.mark.parametrize(
    "reread",
    [
        {"state": "closed"},
        {"state": ""},
        {"labels": [cycle.DEFAULT_APPROVAL_LABEL]},
        {"labels": [cycle.DEFAULT_TRIGGER_LABEL]},
        {"labels": []},
    ],
    ids=[
        "closed",
        "empty_state",
        "trigger_label_gone",
        "approval_label_gone",
        "no_label",
    ],
)
def test_a_re_read_that_is_not_open_and_labelled_gives_revalidation_failed__fr011(
    tmp_path, tmp_state, gh_world, reread
):
    world = gh_world()
    world.issue(9, reread=reread)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, "revalidation_failed")]
    assert "state" not in _of_kind(lines, "decision")[0]
    assert _trace(world)[-2:] == ["probe", "reread:9"]  # nothing after the re-read
    assert deps.launcher.calls == []
    stored = tmp_state.load()
    assert stored.entries == {}
    assert dict(stored.considered) == {9: CYCLE_NOW}
    assert stored.last_completed_cycle_at == CYCLE_NOW


def test_an_open_state_in_capitals_still_launches__fr011(tmp_path, tmp_state, gh_world):
    world = gh_world()
    world.issue(9, reread={"state": "OPEN"})
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.launched_issue) == (0, 9)
    assert len(deps.launcher.calls) == 1


@pytest.mark.parametrize(
    ("assignees", "reason"),
    [
        ([OWN_LOGIN, "other-user"], "assigned_other"),
        ([], "unassigned"),
        (["other-user"], "assigned_other"),
    ],
)
def test_a_re_read_with_another_assignee_set_skips_that_reason__fr008_fr011(
    tmp_path, tmp_state, gh_world, assignees, reason
):
    world = gh_world()
    world.issue(9, reread={"assignees": assignees})
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, reason)]
    assert "state" not in _of_kind(lines, "decision")[0]
    assert _trace(world)[-2:] == ["probe", "reread:9"]
    assert deps.launcher.calls == []
    assert tmp_state.load().entries == {}


@pytest.mark.parametrize("how", ["timeout", "transient"])
def test_a_transient_re_read_failure_writes_failed_and_exit_7__fr011_fr014(
    tmp_path, tmp_state, gh_world, how
):
    world = gh_world()
    world.issue(9)
    world.issue(10)
    world.fail("reread", how, n=9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (7, "revalidation_transient")
    lines = _lines_of(tmp_state, res)
    (decision,) = _of_kind(lines, "decision")
    assert (decision["issue"], decision["reason"], decision["state"]) == (
        9,
        "revalidation_transient",
        "failed",
    )
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.launches, entry.attempts) == ("failed", 0, 1)
    assert (entry.consumed_at, entry.pending_at) == (None, None)
    assert (entry.last_reason, entry.updated_at) == (
        "revalidation_transient",
        CYCLE_NOW,
    )
    assert deps.launcher.calls == []
    assert _touched(world) == {9}  # the launch step ended the cycle
    assert _trace(world)[-2:] == ["probe", "reread:9"]
    assert tmp_state.load().last_completed_cycle_at is None


@pytest.mark.parametrize("how", ["failed", "non_json", "auth"])
def test_a_permanent_re_read_failure_skips_without_an_entry__fr011(
    tmp_path, tmp_state, gh_world, how
):
    """AC-6, FR-011: a permanent re-read failure skips and writes no entry."""
    world = gh_world()
    world.issue(9)
    world.fail("reread", how, n=9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_failed")]
    assert tmp_state.load().entries == {}
    assert deps.launcher.calls == []


def test_a_rate_limited_re_read_clamps_for_an_hour_and_writes_no_entry__fr011_fr028(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.fail("reread", "rate", n=9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (5, "rate_limit_clamped")
    assert _decisions(_lines_of(tmp_state, res)) == []  # the cycle line carries it
    stored = tmp_state.load()
    assert stored.next_permitted_at == CYCLE_NOW + timedelta(seconds=3600)
    assert stored.entries == {}
    assert deps.launcher.calls == []


def _unlabel_approval(world):
    cfg = world.config
    return label_event(
        3,
        "unlabeled",
        cfg.approval_label,
        _T_MARK,
        actor_id=APPROVER_ID,
        actor_login=OWN_LOGIN,
    )


def _relabel_approval(world):
    cfg = world.config
    return label_event(
        4,
        "labeled",
        cfg.approval_label,
        _T_MARK + timedelta(minutes=1),
        actor_id=APPROVER_ID,
        actor_login=OWN_LOGIN,
    )


def test_an_approval_voided_by_the_re_read_gives_revalidation_failed__fr011(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _on_nth(
        world,
        "events",
        9,
        2,  # the second events read is the re-read
        lambda: world.update(9, events=[*_ev(world), _unlabel_approval(world)]),
    )
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_failed")]
    assert _trace(world)[-2:] == ["reread:9", "events:9"]
    assert tmp_state.load().entries == {}
    assert deps.launcher.calls == []


def test_a_newer_approval_found_by_the_re_read_gives_revalidation_failed__fr011(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    newer = [*_ev(world), _unlabel_approval(world), _relabel_approval(world)]
    _on_nth(world, "events", 9, 2, lambda: world.update(9, events=newer))
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_failed")]
    assert _trace(world)[-2:] == ["reread:9", "events:9"]
    assert tmp_state.load().entries == {}
    assert deps.launcher.calls == []


def test_a_project_item_moved_out_of_backlog_by_the_re_read_fails__fr011(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _on_nth(
        world,
        "items",
        9,
        2,  # the second items read is the re-read
        lambda: world.update(9, items=[{"status": "In progress"}]),
    )
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_failed")]
    assert _trace(world)[-3:] == ["reread:9", "events:9", "items:9"]
    assert tmp_state.load().entries == {}
    assert deps.launcher.calls == []


# ==============================================================================
# FR-018 and FR-025 between discovery and the pending write
# ==============================================================================

_OLD_HEALTH = CYCLE_NOW - timedelta(minutes=5)


def test_disabled_created_after_discovery_stops_with_disabled_mid_cycle__fr018_fr014(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.issue(10)
    _seed_doc(tmp_state, last_completed_cycle_at=_OLD_HEALTH)
    world.on(
        "reread",
        lambda: (tmp_state.state_dir / "DISABLED").write_text("", encoding="utf-8"),
        n=9,
    )
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason, res.launched_issue) == (
        0,
        "disabled_mid_cycle",
        None,
    )
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == []  # the stopping candidate has no decision line
    cycle_line = _the_cycle_line(lines)
    assert (cycle_line["exit"], cycle_line["reason"]) == (0, "disabled_mid_cycle")
    assert deps.launcher.calls == []
    assert (
        _trace(world)[-1] == "blockers:9"
    )  # DISABLED is read before the origin re-check
    assert _trace(world).count("origin") == 1
    stored = tmp_state.load()
    assert stored.entries == {}
    assert dict(stored.considered) == {9: CYCLE_NOW}  # stamped, issue 10 never reached
    # No health refresh: a mid-cycle disable is not a completed cycle (step 14).
    assert stored.last_completed_cycle_at == _OLD_HEALTH


def test_disabled_mid_cycle_with_no_health_stamp_yet_leaves_it_empty__fr021(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.on(
        "reread",
        lambda: (tmp_state.state_dir / "DISABLED").write_text("", encoding="utf-8"),
        n=9,
    )
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.reason == "disabled_mid_cycle"
    assert tmp_state.load().last_completed_cycle_at is None


def test_an_origin_that_changes_before_the_pending_write_is_exit_2__fr025_fr014(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.issue(10)
    _seed_doc(tmp_state, last_completed_cycle_at=_OLD_HEALTH)

    def move_origin():
        world.origin_url = FOREIGN_ORIGIN_URL

    world.on("reread", move_origin, n=9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (2, "origin_mismatch")
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == []  # the stopping candidate has no decision line
    assert _trace(world)[-3:] == ["items:9", "blockers:9", "origin"]
    assert _trace(world).count("origin") == 2
    assert deps.launcher.calls == []
    stored = tmp_state.load()
    assert stored.entries == {}
    assert dict(stored.considered) == {9: CYCLE_NOW}
    assert stored.last_completed_cycle_at == _OLD_HEALTH


# ==============================================================================
# S1 (decision DF-50): FR-016 examines k per cycle when every candidate skips,
# and one only when a candidate launches
# ==============================================================================


def test_s1_case_a_fifteen_skipping_issues_examine_k_then_the_rest__fr016_df50(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issues_from(range(1, 16), items=[{"status": "In progress"}])  # r = 5 (R35)
    launcher = FakeLauncher()
    res1, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    lines1 = _lines_of(tmp_state, res1)
    k = min(10, (github.CALL_CAP - github.RESERVED_CALLS) // 5)
    assert k == 6
    assert _decisions(lines1) == [
        *[(n, "project_mismatch") for n in range(1, k + 1)],
        *[(n, "budget_exhausted") for n in range(7, 11)],
    ]
    assert _the_cycle_line(lines1)["gh_calls"] == 2 + 30
    t0 = CYCLE_NOW
    stored = tmp_state.load()
    assert dict(stored.considered) == {n: t0 for n in range(1, 7)}  # 7 to 10 unstamped

    world.clock.advance(60)
    t1 = world.clock.now()
    res2, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    lines2 = _lines_of(tmp_state, res2)
    # Cycle 2 starts with the 9 never-examined issues, six of which fit.
    assert _decisions(lines2) == [
        *[(n, "project_mismatch") for n in range(7, 13)],
        *[(n, "budget_exhausted") for n in (13, 14, 15, 1)],
    ]
    assert dict(tmp_state.load().considered) == {
        **{n: t0 for n in range(1, 7)},
        **{n: t1 for n in range(7, 13)},
    }
    assert launcher.calls == []
    assert tmp_state.load().entries == {}


def test_s1_case_b_fifteen_eligible_issues_examine_and_launch_exactly_one__fr016_df50(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issues_from(range(1, 16))
    launcher = FakeLauncher(
        lambda i: cycle.launch.LaunchOutcome("launched", f"op-s1-{i:04d}", "ok")
    )
    res1, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    lines1 = _lines_of(tmp_state, res1)
    assert (res1.exit_code, res1.launched_issue) == (0, 1)
    assert _decisions(lines1) == [(1, "launched")]
    assert [c[2] for c in launcher.calls] == [
        "/sc:issue --claim 1 --pipeline none --stage research"
    ]
    assert _touched(world) == {1}  # later candidates are neither read ...
    stored = tmp_state.load()
    assert dict(stored.considered) == {1: CYCLE_NOW}  # ... nor stamped
    assert sorted(stored.entries) == [1]
    assert _the_cycle_line(lines1)["gh_calls"] == 11 + _approval_calls(world)

    world.clock.advance(60)
    res2, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res2)) == [(2, "launched")]
    assert [c[2] for c in launcher.calls] == [
        "/sc:issue --claim 1 --pipeline none --stage research",
        "/sc:issue --claim 2 --pipeline none --stage research",
    ]
    assert sorted(tmp_state.load().entries) == [1, 2]
    assert dict(tmp_state.load().considered) == {
        1: CYCLE_NOW,
        2: CYCLE_NOW + timedelta(seconds=60),
    }


# ==============================================================================
# FR-023: the considered map
# ==============================================================================

_T_OLD = CYCLE_NOW - timedelta(hours=3)
_T1 = CYCLE_NOW - timedelta(hours=2)
_T2 = CYCLE_NOW - timedelta(hours=1)


@pytest.mark.parametrize(
    ("considered", "order"),
    [
        ({6: _T_OLD, 7: _T1, 8: _T2}, [9, 7, 8]),
        ({6: _T_OLD, 7: _T2, 8: _T1}, [9, 8, 7]),
    ],
    ids=["seven_older", "eight_older"],
)
def test_candidates_are_new_first_then_oldest_and_the_map_is_stamped_and_pruned__fr023(
    tmp_path, tmp_state, gh_world, considered, order
):
    world = gh_world()
    for n in (7, 8, 9):
        world.issue(n, assignees=["other-user"])  # a local skip: examined, no read
    _seed_doc(tmp_state, considered=considered)
    res, _ = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(n, "assigned_other") for n in order]
    # Every examined issue holds the cycle time; 6 is no longer discovered.
    assert dict(tmp_state.load().considered) == {
        7: CYCLE_NOW,
        8: CYCLE_NOW,
        9: CYCLE_NOW,
    }


def test_an_issue_that_was_not_examined_keeps_its_old_stamp__fr023(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(7, assignees=["other-user"])
    world.issue(8, assignees=["other-user"])
    world.issue(9)
    _seed_doc(tmp_state, considered={6: _T_OLD, 7: _T1, 8: _T2})
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert dict(tmp_state.load().considered) == {7: _T1, 8: _T2, 9: CYCLE_NOW}


def test_an_idle_cycle_does_not_prune_the_considered_map__fr023(
    tmp_path, tmp_state, gh_world
):
    """FR-023, design step 13: `considered` is written only if something was examined."""
    world = gh_world()  # discovery returns no issue at all
    _seed_doc(tmp_state, considered={5: _T1, 6: _T_OLD})
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    assert _decisions(_lines_of(tmp_state, res)) == []
    stored = tmp_state.load()
    assert stored.last_completed_cycle_at == CYCLE_NOW  # the cycle did save
    assert dict(stored.considered) == {5: _T1, 6: _T_OLD}


def test_a_saving_cycle_prunes_the_consumed_log__design_7_5(
    tmp_path, tmp_state, gh_world
):
    """Design 7.5: `consumed_log` is pruned in every saving cycle (t <= now - 24 h)."""
    edge = CYCLE_NOW - timedelta(hours=24)
    kept = edge + timedelta(seconds=1)
    _seed_doc(tmp_state, consumed_log=(edge, kept))
    assert tuple(tmp_state.load().consumed_log) == (edge, kept)  # the seed holds both
    res, _ = _run(tmp_path, tmp_state, gh_world())
    assert res.exit_code == 0
    stored = tmp_state.load()
    assert stored.last_completed_cycle_at == CYCLE_NOW  # the cycle did save
    assert tuple(stored.consumed_log) == (kept,)


def test_an_all_budget_exhausted_cycle_does_not_prune_the_considered_map__fr023(
    tmp_path, tmp_state, gh_world
):
    """FR-023: a cycle whose only candidate is budget_exhausted examined nothing."""
    world = gh_world()
    world.issue(9)
    world.on("discover", lambda: world.clock.advance(236))
    _seed_doc(tmp_state, considered={5: _T1})  # 5 is not in the discovery set
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    (decision,) = _of_kind(_audit_lines(tmp_state), "decision")
    assert (decision["issue"], decision["reason"]) == (9, "budget_exhausted")
    assert dict(tmp_state.load().considered) == {5: _T1}


def test_a_dry_run_leaves_the_considered_map_byte_identical__fr023_fr019(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    for n in (7, 8, 9):
        world.issue(n, assignees=["other-user"])
    _seed_doc(tmp_state, considered={6: _T_OLD, 7: _T1, 8: _T2})
    store_file = tmp_state.state_dir / "dispatch.json"
    before = store_file.read_bytes()
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    assert store_file.read_bytes() == before  # 6 not pruned, nothing stamped
    # The shadow map starts empty: new issues in number order, not the real map.
    assert _decisions(_lines_of(tmp_state, res)) == [
        (7, "assigned_other"),
        (8, "assigned_other"),
        (9, "assigned_other"),
    ]
    shadow = json.loads((tmp_state.state_dir / "dry-run.json").read_text("utf-8"))
    assert shadow["considered"] == {n: _SHADOW_AT for n in ("7", "8", "9")}


# ==============================================================================
# FR-019: dry-run
# ==============================================================================


def test_a_dry_run_reports_would_launch_and_writes_nothing_but_the_shadow__fr019(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    store_file = tmp_state.state_dir / "dispatch.json"
    before = store_file.read_bytes()
    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
    assert (res.exit_code, res.would_launch, res.launched_issue) == (0, 9, None)
    assert res.probe == "skipped"
    assert deps.launcher.calls == []
    assert not _probed(world)
    assert all(argv[0] != ORCA_PATH for argv, _ in world.runner.calls)
    # The read steps run, the re-read and the second origin check do not.
    assert _trace(world) == [
        "user",
        "origin",
        "discover",
        "comments:9",
        "events:9",
        "edits:9",
        "items:9",
        "blockers:9",
    ]
    assert store_file.read_bytes() == before
    lines = _lines_of(tmp_state, res)
    (decision,) = _of_kind(lines, "decision")
    assert decision == {
        "kind": "decision",
        "ts": _SHADOW_AT,
        "host": "test-host",
        "login": OWN_LOGIN,
        "cycle_id": res.cycle_id,
        "dry_run": True,
        "reason": "launched",
        "issue": 9,
        "approver_id": APPROVER_ID,
        "approval_event_id": _APPROVAL_ID,
        "approved_at": "2026-11-07T12:02:00Z",
        "approver_source": "static",
        "approver_detail": "allowed",
    }
    cycle_line = _the_cycle_line(lines)
    assert (cycle_line["dry_run"], cycle_line["exit"], cycle_line["gh_calls"]) == (
        True,
        0,
        8,
    )
    shadow = json.loads((tmp_state.state_dir / "dry-run.json").read_text("utf-8"))
    assert shadow == {
        "schema_version": 1,
        "considered": {"9": _SHADOW_AT},
        "shadow_launches": [_SHADOW_AT],
    }
    assert tmp_state.load().last_completed_cycle_at is None  # no health stamp


def test_a_dry_run_runs_with_enabled_false__fr019_fr027(tmp_path, tmp_state, gh_world):
    world = gh_world(config=make_config(tmp_path, enabled=False))
    world.issue(9)
    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
    assert (res.exit_code, res.would_launch) == (0, 9)
    assert deps.launcher.calls == []


def test_a_dry_run_reports_orphans_and_leaves_the_store_unchanged__fr019_fr011(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    _seed(tmp_state, 5, "pending", CYCLE_NOW - timedelta(minutes=5))
    _seed(tmp_state, 6, "launched", CYCLE_NOW - timedelta(hours=2))
    store_file = tmp_state.state_dir / "dispatch.json"
    before = store_file.read_bytes()
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(5, "pending_orphan"), (6, "claim_not_observed")]
    assert all("state" not in d and d["dry_run"] for d in _of_kind(lines, "decision"))
    assert store_file.read_bytes() == before
    assert not (tmp_state.state_dir / "dry-run.json").exists()  # nothing examined

    # The same store, run for real: now the sweep is written.
    world.clock.advance(1)
    real, _ = _run(tmp_path, tmp_state, world)
    real_lines = _lines_of(tmp_state, real)
    assert [
        (d["issue"], d["reason"], d["state"]) for d in _of_kind(real_lines, "decision")
    ] == [(5, "pending_orphan", "abandoned"), (6, "claim_not_observed", "abandoned")]
    assert _entry(tmp_state, 5).state == "abandoned"
    assert _entry(tmp_state, 6).last_reason == "claim_not_observed"


def test_an_unparseable_shadow_file_is_replaced_with_one_warning__fr019_df22(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    shadow_file = tmp_state.state_dir / "dry-run.json"
    shadow_file.write_bytes(b"{not json")
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    lines = _lines_of(tmp_state, res)
    warnings = _of_kind(lines, "warning")
    assert len(warnings) == 1
    assert (warnings[0]["reason"], warnings[0]["dry_run"]) == (
        "dry_run_shadow_reset",
        True,
    )
    assert warnings[0]["login"] == OWN_LOGIN
    assert [ln["kind"] for ln in lines] == ["warning", "decision", "cycle"]
    assert json.loads(shadow_file.read_text("utf-8")) == {
        "schema_version": 1,
        "considered": {"9": _SHADOW_AT},  # an empty shadow plus this cycle
        "shadow_launches": [_SHADOW_AT],
    }


def test_the_unparseable_shadow_is_replaced_even_when_nothing_was_examined__df22(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    shadow_file = tmp_state.state_dir / "dry-run.json"
    shadow_file.write_bytes(b"[]")
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    lines = _lines_of(tmp_state, res)
    assert [(ln["kind"], ln["reason"]) for ln in _of_kind(lines, "warning")] == [
        ("warning", "dry_run_shadow_reset")
    ]
    assert json.loads(shadow_file.read_text("utf-8")) == {
        "schema_version": 1,
        "considered": {},
        "shadow_launches": [],
    }


def test_a_missing_or_valid_shadow_gives_no_warning__df22(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    first, _ = _run(tmp_path, tmp_state, world, dry_run=True)  # no file yet
    assert _of_kind(_lines_of(tmp_state, first), "warning") == []
    world.clock.advance(60)
    second, _ = _run(tmp_path, tmp_state, world, dry_run=True)  # a valid file
    assert _of_kind(_lines_of(tmp_state, second), "warning") == []


def test_a_real_cycle_never_opens_the_shadow_file__fr019(tmp_path, tmp_state, gh_world):
    world = gh_world()
    shadow_file = tmp_state.state_dir / "dry-run.json"
    shadow_file.write_bytes(b"{not json")
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    assert _of_kind(_lines_of(tmp_state, res), "warning") == []
    assert shadow_file.read_bytes() == b"{not json"


@pytest.mark.parametrize(
    ("call", "how", "reason"),
    [
        ("user", "rate", "rate_limited"),
        ("discover", "rate", "rate_limit_clamped"),
        ("events", "rate", "rate_limit_clamped"),
    ],
)
def test_a_dry_run_never_persists_a_rate_limit__fr019_fr028(
    tmp_path, tmp_state, gh_world, call, how, reason
):
    world = gh_world()
    world.issue(9)
    world.fail(call, how, n=9 if call == "events" else None)
    store_file = tmp_state.state_dir / "dispatch.json"
    before = store_file.read_bytes()
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    assert (res.exit_code, res.reason) == (5, reason)
    assert store_file.read_bytes() == before
    assert tmp_state.load().next_permitted_at is None
    assert not (tmp_state.state_dir / "dry-run.json").exists()


def test_a_dry_run_honours_a_persisted_next_permitted_time__fr019_fr028(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _seed_doc(tmp_state, next_permitted_at=CYCLE_NOW + timedelta(seconds=120))
    before = (tmp_state.state_dir / "dispatch.json").read_bytes()
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    assert (res.exit_code, res.reason) == (5, "rate_limited")
    assert world.runner.calls == []
    assert (tmp_state.state_dir / "dispatch.json").read_bytes() == before


def test_a_dry_run_shadow_rotates_and_simulates_the_day_cap__fr019_fr024(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issues_from(range(1, 52))
    store_file = tmp_state.state_dir / "dispatch.json"
    before = store_file.read_bytes()
    t0 = CYCLE_NOW
    would = []
    for _ in range(51):
        res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
        would.append(res.would_launch)
        assert deps.launcher.calls == []
        world.clock.advance(60)
    assert would == [*range(1, 51), None]  # the 51st is the day cap
    assert store_file.read_bytes() == before
    lines = _lines_of(tmp_state, res)
    # The 10-candidate budget: the capped cycle examines the issue not yet considered
    # (51), then the least recently considered ones (1 to 9), all skipped on the cap.
    assert _decisions(lines) == [(n, "day_cap") for n in (51, *range(1, 10))]
    shadow = json.loads((tmp_state.state_dir / "dry-run.json").read_text("utf-8"))
    assert shadow["shadow_launches"] == [
        format_utc(t0 + timedelta(seconds=60 * k)) for k in range(50)
    ]

    # The oldest shadow launch leaves the half-open window at exactly 24 hours.
    world.clock.advance(24 * 3600 - 51 * 60 - 1)
    capped, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    assert capped.would_launch is None
    world.clock.advance(1)
    freed, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    # The capped cycle above examined 10 to 19, so the next cycle starts at 20.
    assert freed.would_launch == 20
    assert _lines_of(tmp_state, freed)


# ==============================================================================
# DF-43: pre-pending failures, backoff and attempts_exhausted
# ==============================================================================


def test_a_failed_entry_is_retried_after_the_backoff_and_the_third_failure_abandons_it__df43(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.fail("reread", "timeout", n=9, times=None)
    launcher = FakeLauncher()

    # Cycle 1: the first transient failure.
    one, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (one.exit_code, one.reason) == (7, "revalidation_transient")
    first = _entry(tmp_state, 9)
    assert (first.state, first.attempts, first.last_reason) == (
        "failed",
        1,
        "revalidation_transient",
    )

    # Cycle 2, 9 min 59 s after the failure: still in backoff, no probe, no re-read.
    world.clock.advance(599)
    calls = len(_trace(world))
    two, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (two.exit_code, two.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, two)) == [(9, "in_backoff")]
    assert _trace(world)[calls:] == [
        "user",
        "origin",
        "discover",
        "comments:9",
        "events:9",
    ]
    assert _entry(tmp_state, 9) == first

    # Cycle 3, exactly 10 minutes after: retried, the second failure.
    world.clock.advance(1)
    calls = len(_trace(world))
    three, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (three.exit_code, three.reason) == (7, "revalidation_transient")
    assert _trace(world)[calls + 3 :] == [
        "comments:9",
        "events:9",
        "edits:9",
        "items:9",
        "blockers:9",
        "probe",
        "reread:9",
    ]
    second = _entry(tmp_state, 9)
    assert (second.state, second.attempts, second.launches) == ("failed", 2, 0)
    assert second.updated_at == world.clock.now()

    # Cycle 4, 10 minutes later: the third failure abandons the entry.
    world.clock.advance(600)
    four, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    lines = _lines_of(tmp_state, four)
    (decision,) = _of_kind(lines, "decision")
    assert (decision["reason"], decision["state"]) == (
        "attempts_exhausted",
        "abandoned",
    )
    cycle_line = _the_cycle_line(lines)
    # Exit 7 holds even when the third failure abandons the entry.
    assert (cycle_line["exit"], cycle_line["reason"]) == (7, "revalidation_transient")
    tomb = _entry(tmp_state, 9)
    assert (tomb.state, tomb.attempts, tomb.launches) == ("abandoned", 3, 0)
    assert (tomb.last_reason, tomb.pending_at, tomb.consumed_at) == (
        "attempts_exhausted",
        None,
        None,
    )

    # Cycle 5: the tombstone is never launched, whatever the time.
    world.clock.advance(3600)
    calls = len(_trace(world))
    five, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (five.exit_code, five.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, five)) == [(9, "already_dispatched")]
    assert _trace(world)[calls + 3 :] == ["comments:9", "events:9"]
    assert _entry(tmp_state, 9) == tomb
    assert launcher.calls == []


# ==============================================================================
# Part D: long-run and budget properties (plan step 6.8)
#
# Same rules as parts B and C: every scenario is a ``GhWorld`` over a
# ``FakeClock`` that only ever ``advance``s, and every cycle's lines go through
# ``check_line_kinds`` (DF-41) via ``_lines_of``.
# ==============================================================================

_QUARTER_HOUR = 15 * 60


def _numbered_launches(call_number: int) -> cycle.launch.LaunchOutcome:
    return cycle.launch.LaunchOutcome("launched", f"op-d-{call_number:04d}", "ok")


def _mixed_launches(call_number: int) -> cycle.launch.LaunchOutcome:
    """launched, unknown, spawn_error, launched, ... by launcher call number."""
    kind = call_number % 4
    if kind == 2:
        return unknown_outcome()
    if kind == 3:
        return spawn_error_outcome()
    return _numbered_launches(call_number)


def _prompt_numbers(launcher) -> list[int]:
    """The issue numbers the launcher was asked for, after checking each prompt."""
    numbers = []
    for _orca, _worktree, prompt, _timeout in launcher.calls:
        found = re.fullmatch(
            r"/sc:issue --claim ([1-9][0-9]*) --pipeline none --stage research", prompt
        )
        assert found, prompt
        numbers.append(int(found.group(1)))
    return numbers


# ==============================================================================
# NFR-005: 50 cycles over a changing world launch an issue at most once
# ==============================================================================

_FIFTY_STEPS = (60, 300, 900, 1800, 3600, 7200, 600)  # 14,460 s per 7 cycles


def _change_world(world, tmp_state, launcher, i) -> None:
    """The fixture world of cycle ``i``: issues come, go, fail, get claimed."""
    now = world.clock.now()
    if i == 0:
        world.issues_from(range(1, 5))
    if i % 3 == 0 and i > 0:
        world.issue(100 + i)  # a new eligible issue every third cycle
    if i % 5 == 2:
        world.fail("reread", "timeout", times=1)  # the next re-read times out
    if i % 7 == 3:
        world.update(2, listed=0)  # issue 2 leaves discovery ...
    if i % 7 == 5:
        world.update(2, listed=1)  # ... and comes back
    if i % 9 == 4 and launcher.calls:
        newest = _prompt_numbers(launcher)[-1]
        world.update(newest, markers=[marker_comment(1, now)])  # its own claim
    if i % 11 == 6:
        # Issue 1 is unlabelled and approved again, later than any launch.
        again = [
            label_event(
                3,
                "unlabeled",
                world.config.approval_label,
                now - timedelta(seconds=30),
                actor_id=APPROVER_ID,
                actor_login=OWN_LOGIN,
            ),
            label_event(
                4,
                "labeled",
                world.config.approval_label,
                now - timedelta(seconds=10),
                actor_id=APPROVER_ID,
                actor_login=OWN_LOGIN,
            ),
        ]
        world.update(1, events=[*_ev(world), *again])


def test_fifty_cycles(tmp_path, tmp_state, gh_world):
    """AC-22, NFR-005, FR-024: 50 cycles never launch an issue more than once."""
    world = gh_world()
    launch_times: list[datetime] = []
    launcher = FakeLauncher(
        _mixed_launches, on_call=lambda: launch_times.append(world.clock.now())
    )
    seen_states: set[str] = set()
    launches_by_cycle: list[int] = []
    for i in range(50):
        _change_world(world, tmp_state, launcher, i)
        before = len(launcher.calls)
        res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
        _lines_of(tmp_state, res)
        made = len(launcher.calls) - before
        launches_by_cycle.append(made)
        assert made in (0, 1)
        assert res.launched_issue is None or made == 1  # unknown outcomes launch too
        assert res.exit_code in (0, 7)
        entries = tmp_state.load().entries
        for n, entry in entries.items():
            assert entry.launches <= 1, f"issue {n}: {entry.launches} launches"
            seen_states.add(entry.state)
        world.clock.advance(_FIFTY_STEPS[i % len(_FIFTY_STEPS)])

    numbers = _prompt_numbers(launcher)
    assert len(numbers) == len(set(numbers)), f"an issue launched twice: {numbers}"
    assert max(launches_by_cycle) == 1
    # Every launcher call is recorded as a launch by the store, and no other entry is.
    entries = tmp_state.load().entries
    assert sorted(n for n, e in entries.items() if e.launches == 1) == sorted(numbers)
    # The world really exercised the paths that could launch twice.
    assert {"launched", "unknown", "abandoned", "claimed"} <= seen_states
    # FR-024: no rolling 24 h window holds more than 50 launches.
    for start in launch_times:
        inside = [t for t in launch_times if start <= t < start + timedelta(hours=24)]
        assert len(inside) <= 50
    assert world.clock.now() - CYCLE_NOW > timedelta(hours=24)


# ==============================================================================
# PF-008: N eligible issues, 24 h of cycles, then 24 h later
# ==============================================================================


@pytest.mark.parametrize("count", [1, 2, 49, 50, 51, 99])
def test_acceptance_property(tmp_path, tmp_state, gh_world, count):
    """AC-10, FR-016, FR-024: one launch per cycle and fifty per rolling day."""
    world = gh_world()
    world.issues_from(range(1, count + 1))
    launcher = FakeLauncher(_numbered_launches)
    capped = min(count, 50)

    def one_cycle():
        before = len(launcher.calls)
        res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
        lines = _lines_of(tmp_state, res)
        made = len(launcher.calls) - before
        assert made in (0, 1)  # at most one launch per cycle
        assert (res.exit_code, res.launched_issue is None) == (0, made == 0)
        if made:
            assert (
                launcher.calls[-1][2]
                == f"/sc:issue --claim {res.launched_issue} --pipeline none --stage research"
            )
        world.clock.advance(_QUARTER_HOUR)
        return res, lines

    # 96 cycles, one every 15 minutes: more than 50 launch opportunities fit in the
    # day, and the first launch is 23.75 h old at the end.
    day_capped: set[int] = set()
    for k in range(96):
        res, lines = one_cycle()
        assert res.launched_issue == (k + 1 if k < capped else None)
        day_capped |= {n for n, why in _decisions(lines) if why == "day_cap"}
    assert _prompt_numbers(launcher) == list(range(1, capped + 1))
    assert sorted(tmp_state.load().entries) == list(range(1, capped + 1))
    # The rest skipped on the day cap, every one of them at least once.
    assert day_capped == set(range(capped + 1, count + 1))

    # Exactly 24 h after the first launch the oldest leaves the window, and each
    # later cycle frees one more slot. The cap is 50 per rolling 24 h, so the second
    # day launches min(N - 50, 50) of the rest and the others wait (for N > 100 the
    # rest needs further days). A cycle examines at most 10 candidates, least
    # recently considered first, and the 50 already dispatched ones take part in that
    # rotation, so a freed slot may be used a few cycles late: assert the day's total,
    # not the cycle of each launch.
    second_day = min(count - capped, 50)
    for _ in range(96):
        one_cycle()
    numbers = _prompt_numbers(launcher)
    assert len(numbers) == capped + second_day
    assert len(set(numbers)) == len(numbers)  # each issue at most once
    assert numbers[:capped] == list(range(1, capped + 1))
    assert set(numbers) <= set(range(1, count + 1))
    entries = tmp_state.load().entries
    assert sorted(entries) == sorted(numbers)
    assert {e.launches for e in entries.values()} == {1}
    if count <= 100:
        assert sorted(numbers) == list(range(1, count + 1))  # all N launched


# ==============================================================================
# NFR-010: a second `once` against identical state launches nothing
# ==============================================================================


@pytest.mark.parametrize("advance_s", [0, 60])
def test_second_once_launches_nothing(tmp_path, tmp_state, gh_world, advance_s):
    """AC-22, NFR-010: a second once on identical state launches nothing."""
    world = gh_world()
    world.issue(9)
    launcher = FakeLauncher(_numbered_launches)
    first, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (first.exit_code, first.launched_issue) == (0, 9)
    assert len(launcher.calls) == 1
    entries = tmp_state.load().entries
    assert entries[9].state == "launched"

    world.clock.advance(advance_s)
    second, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    lines = _lines_of(tmp_state, second)
    assert (second.exit_code, second.reason, second.launched_issue) == (
        0,
        "cycle_complete",
        None,
    )
    assert _decisions(lines) == [(9, "already_dispatched")]
    assert len(launcher.calls) == 1  # still the first cycle's launch only
    assert tmp_state.load().entries == entries  # the entry is byte-for-byte as it was
    # The second cycle read only the claim comments: no re-read, no probe.
    assert _reads(world, 9) == [*_LAUNCH_READS, "comments"]
    assert _trace(world).count("probe") == 1


# ==============================================================================
# NFR-009: at most 35 per-issue gh calls plus 2 shared, 3 kept for the re-read
# ==============================================================================


def _per_issue_calls(world) -> int:
    shared = {"user", "origin", "discover", "probe"}
    return len([t for t in _trace(world) if t not in shared])


def test_ten_skipping_candidates_stop_at_30_calls_and_leave_four_unread__nfr009(
    tmp_path, tmp_state, gh_world
):
    assert (github.CALL_CAP, github.RESERVED_CALLS) == (35, 5)
    world = gh_world()
    world.issues_from(range(1, 11), items=[{"status": "In progress"}])  # r = 5 (R35)
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [
        *[(n, "project_mismatch") for n in range(1, 7)],
        *[(n, "budget_exhausted") for n in range(7, 11)],
    ]
    assert _per_issue_calls(world) + _approval_calls(world) == 30  # cap minus 5
    assert _the_cycle_line(lines)["gh_calls"] == 2 + 30
    for n in range(1, 7):
        assert _reads(world, n) == _FULL_READS
    assert _reads(world, 7) == []  # the first read is refused
    assert _reads(world, 8) == [] and _reads(world, 9) == []
    assert dict(tmp_state.load().considered) == {n: CYCLE_NOW for n in range(1, 7)}
    assert deps.launcher.calls == []


def _thirty_ordinary_calls(world, tmp_state) -> None:
    """Issues 1 to 9 whose checks and first blocker read spend all 30 ordinary calls."""
    world.issues_from(range(1, 5), items=[{"status": "In progress"}])  # 4 x 5 = 20
    for n in range(5, 9):  # a claimed entry costs one items read: 4 x 1 = 4
        world.issue(n)
        _seed(tmp_state, n, "claimed", CYCLE_NOW - timedelta(days=2))
    world.issue(9)  # four checks, the field events and the blocker list: 6


def test_the_five_reserved_calls_remain_for_the_re_read__nfr009(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    _thirty_ordinary_calls(world, tmp_state)
    world.issue(10)
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert (res.exit_code, res.launched_issue) == (0, 9)
    assert _decisions(lines) == [
        *[(n, "project_mismatch") for n in range(1, 5)],
        *[(n, "already_dispatched") for n in range(5, 9)],
        (9, "launched"),
    ]
    # 30 ordinary calls, then the reserved calls (re-read, events, field events,
    # items, blockers: 5) finish the cycle.
    assert _reads(world, 9) == [
        *_FULL_READS,
        "blockers",
        "reread",
        "events",
        "items",
        "blockers",
    ]
    assert _per_issue_calls(world) + _approval_calls(world) == github.CALL_CAP
    assert _the_cycle_line(lines)["gh_calls"] == 2 + github.CALL_CAP
    assert _reads(world, 10) == []
    assert [c[2] for c in deps.launcher.calls] == [
        "/sc:issue --claim 9 --pipeline none --stage research"
    ]
    assert _entry(tmp_state, 9).state == "launched"


@pytest.mark.parametrize(
    ("padding_events", "last_read"),
    [(99, "items:9"), (199, "events:9")],
    ids=["blocker-re-read-refused", "items-re-read-refused"],
)
def test_a_refused_reserved_call_gives_budget_exhausted_and_no_entry__fr011_nfr009(
    tmp_path, tmp_state, gh_world, padding_events, last_read
):
    world = gh_world()
    _thirty_ordinary_calls(world, tmp_state)
    padding = [
        label_event(
            100 + i,
            "labeled",
            "padding",
            FIXED_NOW + timedelta(seconds=10 + i % 30),
            actor_id=2001,
            actor_login="issue-author",
        )
        for i in range(padding_events)
    ]
    # The re-read's events call now needs two or three pages, so one of the
    # later reserved calls finds the cap spent.
    _on_nth(
        world,
        "events",
        9,
        2,
        lambda: world.update(9, events=[*padding, *_ev(world)]),
    )
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines)[-1] == (9, "budget_exhausted")
    assert "state" not in _of_kind(lines, "decision")[-1]
    shared = ("user", "discover", "origin", "probe")
    per_issue = [t for t in _trace(world) if t not in shared]
    assert len(per_issue) + _approval_calls(world) == github.CALL_CAP
    assert _trace(world)[-1] == last_read
    assert _the_cycle_line(lines)["gh_calls"] == github.CALL_CAP + 2
    assert 9 not in tmp_state.load().entries
    assert 9 not in tmp_state.load().considered
    assert deps.launcher.calls == []


# ==============================================================================
# Gate C fix tests
#
# C-1 and C-11 (no time left is not a mismatch; no None reaches a Runner),
# C-2 (a stopping candidate has no decision line; a clean cycle is
# ``cycle_complete``), C-6 to C-9 (write failures and the migrated store) and
# C-10 (S1 for every launch-step outcome), C-13 (the real mountinfo reader).
# ==============================================================================


def _stderr_fallback(capsys) -> dict:
    """The one stderr audit fallback line, parsed; it has exactly the five keys."""
    lines = [ln for ln in capsys.readouterr().err.splitlines() if ln.strip()]
    (text,) = lines
    parsed = json.loads(text)
    assert set(parsed) == {"kind", "ts", "host", "exit", "reason"}
    return parsed


def _jump_at_the_re_read_items(world, seconds=236):
    """Move the clock during the second ``items`` read, the reserved re-read."""
    _on_nth(world, "items", 9, 2, lambda: world.clock.advance(seconds))


# -- C-1: no time left is not an origin mismatch -------------------------------


def test_no_time_for_the_origin_check_at_cycle_start_is_gh_timeout__fr029_c1(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.on("user", lambda: world.clock.advance(236))
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (3, "gh_timeout")  # design 8.5, shared call
    assert [argv[0] for argv, _ in world.runner.calls] == ["gh"]  # no git call
    assert deps.launcher.calls == []
    assert _decisions(_lines_of(tmp_state, res)) == []
    line = _the_cycle_line(_audit_lines(tmp_state))
    assert (line["exit"], line["reason"], line["gh_calls"]) == (3, "gh_timeout", 1)


def test_a_236_s_jump_during_the_re_read_is_budget_exhausted_not_origin_mismatch__fr029_c1(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _jump_at_the_re_read_items(world)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "budget_exhausted")]
    assert _trace(world).count("origin") == 1  # the re-check never started a git call
    assert _trace(world)[-1] == "items:9"
    assert deps.launcher.calls == []
    stored = tmp_state.load()
    assert stored.entries == {}
    assert 9 not in stored.considered  # budget_exhausted is never stamped


def test_fewer_than_5_s_left_before_the_origin_re_check_is_budget_exhausted__fr029_c1_c11(
    tmp_path, tmp_state, gh_world, monkeypatch
):
    # With the 120 s cut-off out of the way, only the 5 s floor can refuse the
    # git call: the guard on its own must skip the step and start no process.
    monkeypatch.setattr(cycle, "LAUNCH_CUTOFF_S", 1000.0)
    world = gh_world()
    world.issue(9)
    _jump_at_the_re_read_items(world)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "budget_exhausted")]
    assert _trace(world).count("origin") == 1
    assert _trace(world)[-1] == "items:9"
    assert None not in world.runner.timeouts
    assert deps.launcher.calls == []
    assert tmp_state.load().entries == {}


def test_fewer_than_5_s_left_before_the_probe_skips_the_step_without_a_probe__fr029_c11(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _on_nth(world, "items", 9, 1, lambda: world.clock.advance(236))
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "budget_exhausted")]
    assert not _probed(world)
    assert _trace(world)[-1] == "items:9"
    assert None not in world.runner.timeouts
    assert deps.launcher.calls == []
    assert 9 not in tmp_state.load().considered


def test_a_deadline_crossed_by_the_first_probe_starts_no_second_probe__fr029_c11(
    tmp_path, tmp_state, gh_world
):
    # Both Orca CLIs resolve. The cycle enters the probe at 235 s, so the first
    # probe gets 5 s and uses all of them (240 s); it fails, and the second
    # candidate must not be probed with a stale 5 s (design 8.5: every runner call
    # gets min(configured, remaining) and is not started below 5 s).
    both = {
        "orca-ide": "/opt/orca/bin/orca-ide",
        "orca": "/opt/orca/bin/orca",
    }
    world = gh_world(which=both.get)
    world.issue(9)
    world.fail("probe", "failed")  # the first probe answers with a non-zero exit
    _on_nth(world, "items", 9, 1, lambda: world.clock.advance(235))
    world.on("probe", lambda: world.clock.advance(5))
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "budget_exhausted")]
    assert _trace(world).count("probe") == 1  # the second candidate is not probed
    assert world.runner.timeouts[-1] == 5.0
    assert None not in world.runner.timeouts
    assert deps.launcher.calls == []
    stored = tmp_state.load()
    assert stored.entries == {}
    assert 9 not in stored.considered  # budget_exhausted is never stamped


def test_a_clock_that_crosses_the_cut_off_inside_the_origin_call_starts_no_launch__fr029_n1(
    tmp_path, tmp_state, gh_world
):
    # 115 s at the reserved re-read: the pre-check passes (115 <= 120). The second
    # origin call then takes 10 s (125 s): the cut-off passed during the git call,
    # so no pending entry is written and the launcher is never called (design 647).
    world = gh_world()
    world.issue(9)
    _jump_at_the_re_read_items(world, seconds=115)
    seen = {"origin": 0}

    def slow_second_origin():
        seen["origin"] += 1
        if seen["origin"] == 2:
            world.clock.advance(10)

    world.on("origin", slow_second_origin)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "budget_exhausted")]
    assert _trace(world).count("origin") == 2  # the git call did run
    assert deps.launcher.calls == []
    stored = tmp_state.load()
    assert stored.entries == {}  # no pending entry
    assert 9 not in stored.considered  # budget_exhausted is never stamped


@pytest.mark.parametrize("how", ["failed", "timeout", "spawn_error"])
def test_a_git_call_that_ran_and_failed_is_still_origin_mismatch__fr025_c1(
    tmp_path, tmp_state, gh_world, how
):
    world = gh_world()
    world.issue(9)
    world.fail("origin", how, after=1)  # the re-check, not the cycle-start check
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (2, "origin_mismatch")
    assert _trace(world).count("origin") == 2
    assert _decisions(_lines_of(tmp_state, res)) == []
    assert deps.launcher.calls == []
    assert tmp_state.load().entries == {}


def test_every_runner_call_of_a_launch_cycle_gets_its_configured_timeout__fr029_c11(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.launched_issue == 9
    assert _trace(world) == _LAUNCH_TRACE
    # gh 20 s, git and the probe 10 s: nothing shortened, nothing missing.
    assert world.runner.timeouts == [
        20.0,  # user
        10.0,  # origin
        20.0,  # discover
        20.0,  # comments
        20.0,  # events
        20.0,  # Approved field events
        20.0,  # edits
        20.0,  # items
        20.0,  # blockers
        10.0,  # probe
        20.0,  # reread
        20.0,  # events
        20.0,  # Approved field events
        20.0,  # items
        20.0,  # blockers
        10.0,  # origin
    ]


# -- C-2: strict DF-41 ----------------------------------------------------------


def test_a_clean_cycle_names_cycle_complete_and_its_decisions_keep_their_reasons__df41_c2(
    tmp_path, tmp_state, gh_world
):
    res, _, _ = SCENARIOS["mixed_decisions_and_launch"](tmp_path, tmp_state, gh_world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [
        (11, "assigned_other"),
        (12, "not_approved"),
        (13, "launched"),
    ]
    assert _the_cycle_line(lines)["reason"] == "cycle_complete"


def test_project_read_failed_ends_the_cycle_without_a_decision_line__df41_c2(
    tmp_path, tmp_state, gh_world
):
    res, _, _ = SCENARIOS["project_scope_missing"](tmp_path, tmp_state, gh_world)
    assert (res.exit_code, res.reason) == (3, "project_read_failed")
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == []
    assert _the_cycle_line(lines)["reason"] == "project_read_failed"


# -- C-6, C-7: a failed write --------------------------------------------------


def test_a_failed_pending_save_launches_nothing_and_is_exit_6__fr010_nfr005_c6(
    tmp_path, tmp_state, gh_world, capsys
):
    world = gh_world()
    world.issue(9)
    before = _snapshot(tmp_state)
    store = FailingStore(tmp_state, fail_saves=(1,))  # save 1 is the pending save
    deps = replace(world.deps(tmp_path, tmp_state), store=store)
    res = cycle.run_cycle(deps, False)
    assert (res.exit_code, res.reason, res.launched_issue) == (
        6,
        "state_dir_unwritable",
        None,
    )
    assert deps.launcher.calls == []  # the launch call was never made
    assert store.saves == 1  # and nothing else was saved
    assert _snapshot(tmp_state) == before  # dispatch.json is exactly as it was
    assert _audit_lines(tmp_state) == []  # no launched line, no cycle line
    assert _stderr_fallback(capsys) == {
        "kind": "cycle",
        "ts": format_utc(CYCLE_NOW),
        "host": "test-host",
        "exit": 6,
        "reason": "state_dir_unwritable",
    }


def test_a_failed_outcome_save_after_the_launch_never_relaunches__fr010_nfr005_c6(
    tmp_path, tmp_state, gh_world, capsys
):
    world = gh_world()
    world.issue(9)
    launcher = FakeLauncher([launched_outcome()])  # a second launch has no outcome
    store = FailingStore(tmp_state, fail_saves=(2,))  # save 2 is the outcome save
    deps = replace(world.deps(tmp_path, tmp_state, launcher=launcher), store=store)
    res = cycle.run_cycle(deps, False)
    assert (res.exit_code, res.reason) == (6, "state_dir_unwritable")
    assert len(launcher.calls) == 1
    pending = _entry(tmp_state, 9)  # the pending write of save 1 is on disk
    assert (pending.state, pending.launches) == ("pending", 1)
    assert _audit_lines(tmp_state) == []
    assert _stderr_fallback(capsys)["exit"] == 6
    # The next cycles run on a working store and must not launch issue 9 again.
    for step in range(2):
        again, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
        assert again.launched_issue is None
        assert len(launcher.calls) == 1
        assert _entry(tmp_state, 9).launches == 1
        world.clock.advance(7200)
    assert _entry(tmp_state, 9).state == "abandoned"
    assert _entry(tmp_state, 9).last_reason == "pending_orphan"


@pytest.mark.parametrize(
    "build",
    [lambda w: None, lambda w: w.issue(9, assignees=["other-user"])],
    ids=["idle", "one_skipped_issue"],
)
def test_a_failed_final_save_is_exit_6_with_no_cycle_line_and_no_health_stamp__fr023_c7(
    tmp_path, tmp_state, gh_world, capsys, build
):
    world = gh_world()
    build(world)
    before = _snapshot(tmp_state)
    store = FailingStore(tmp_state, fail_saves=(1,))  # no launch: save 1 is the last
    deps = replace(world.deps(tmp_path, tmp_state), store=store)
    res = cycle.run_cycle(deps, False)
    assert (res.exit_code, res.reason) == (6, "state_dir_unwritable")
    assert store.saves == 1
    assert _snapshot(tmp_state) == before
    assert tmp_state.load().last_completed_cycle_at is None  # no health stamp
    assert _audit_lines(tmp_state) == []  # stderr only (FR-020)
    assert _stderr_fallback(capsys)["reason"] == "state_dir_unwritable"
    assert res.lines[-1]["exit"] == 6


# -- C-8: the audit log cannot be written --------------------------------------


@pytest.mark.parametrize(
    ("fail_login", "code", "reason"),
    [(False, 0, "cycle_complete"), (True, 3, "gh_auth_failed")],
    ids=["clean_cycle", "login_failure"],
)
def test_an_unwritable_audit_log_gives_one_stderr_line_and_the_same_exit__ac14_fr020_c8(
    tmp_path, tmp_state, gh_world, capsys, fail_login, code, reason
):
    world = gh_world()
    if fail_login:
        world.fail("user", "failed")
    (tmp_state.state_dir / "audit.jsonl").mkdir()  # a directory cannot be appended to
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (code, reason)
    assert _stderr_fallback(capsys) == {
        "kind": "cycle",
        "ts": format_utc(CYCLE_NOW),
        "host": "test-host",
        "exit": code,
        "reason": reason,
    }
    stored = tmp_state.load()  # the store is still written on a clean cycle
    assert stored.last_completed_cycle_at == (None if fail_login else CYCLE_NOW)


# -- C-9: a migrated store is saved by a real cycle, never by a dry-run -------------


def _v0_to_v1(doc: dict) -> dict:
    """A test-only v0 step: drop ``legacy_note``, bump the version."""
    return {**{k: v for k, v in doc.items() if k != "legacy_note"}, "schema_version": 1}


def _v0_store(tmp_state) -> record.FileStore:
    """Rewrite the store file as a version-0 document that waits out a rate limit.

    The rate limit ends the cycle right after the load, so the migration save is
    the only write a cycle can make.
    """
    path = tmp_state.state_dir / "dispatch.json"
    raw = json.loads(path.read_text(encoding="utf-8"))
    raw.update(
        schema_version=0,
        legacy_note="v0 only",
        next_permitted_at=format_utc(CYCLE_NOW + timedelta(hours=1)),
    )
    path.write_bytes(json.dumps(raw).encode())
    return record.FileStore(
        tmp_state.state_dir,
        migrations={
            0: _v0_to_v1,
            1: record.MIGRATIONS[1],
            2: record.MIGRATIONS[2],
            3: record.MIGRATIONS[3],
        },
    )


def test_a_real_cycle_saves_a_migrated_store_at_the_current_version__df17_c9(
    tmp_path, tmp_state
):
    store = _v0_store(tmp_state)
    path = tmp_state.state_dir / "dispatch.json"
    before = path.read_bytes()
    deps = replace(make_deps(tmp_path, tmp_state), store=store)
    res = cycle.run_cycle(deps, False)
    assert (res.exit_code, res.reason) == (5, "rate_limited")
    written = json.loads(path.read_text(encoding="utf-8"))
    assert path.read_bytes() != before
    assert written["schema_version"] == record.SCHEMA_VERSION == 4
    assert "legacy_note" not in written
    assert deps.runner.calls == []


def test_a_dry_run_migrates_in_memory_and_never_writes_the_store__df17_fr019_c9(
    tmp_path, tmp_state
):
    store = _v0_store(tmp_state)
    path = tmp_state.state_dir / "dispatch.json"
    before = path.read_bytes()
    deps = replace(make_deps(tmp_path, tmp_state), store=store)
    res = cycle.run_cycle(deps, True)
    assert (res.exit_code, res.reason) == (5, "rate_limited")
    assert path.read_bytes() == before  # byte-identical: not even the migration
    assert json.loads(before)["schema_version"] == 0
    assert deps.runner.calls == []


def _v2_store(tmp_state) -> None:
    """Rewrite the store as schema 2 with an ``unknown`` entry, behind a rate limit."""
    path = tmp_state.state_dir / "dispatch.json"
    raw = json.loads(path.read_text(encoding="utf-8"))
    now = format_utc(CYCLE_NOW)
    entry = {
        "issue": 9,
        "state": "unknown",
        "attempts": 0,
        "launches": 1,
        "operation_id": None,
        "approver_id": None,
        "approval_event_id": None,
        "approved_at": None,
        "launch_cwd": None,
        "launch_login": None,
        "launch_account_id": None,
        "consumed_at": now,
        "pending_at": now,
        "created_at": now,
        "updated_at": now,
        "lease_expires_at": None,
        "last_reason": "launch_unknown",
    }
    raw.update(
        schema_version=2,
        entries={"9": entry},
        next_permitted_at=format_utc(CYCLE_NOW + timedelta(hours=1)),
    )
    path.write_bytes(json.dumps(raw).encode())


def test_a_real_cycle_saves_a_schema_2_store_migrated_to_4(tmp_path, tmp_state):
    _v2_store(tmp_state)
    deps = make_deps(tmp_path, tmp_state)
    res = cycle.run_cycle(deps, False)
    assert (res.exit_code, res.reason) == (5, "rate_limited")
    written = json.loads((tmp_state.state_dir / "dispatch.json").read_text("utf-8"))
    assert written["schema_version"] == 4
    assert written["completed"] == {}
    assert written["entries"]["9"]["retry_at"] == format_utc(CYCLE_NOW)
    assert written["entries"]["9"]["launch_prompt"] is None


def test_a_dry_run_does_not_save_a_schema_2_store(tmp_path, tmp_state):
    _v2_store(tmp_state)
    path = tmp_state.state_dir / "dispatch.json"
    before = path.read_bytes()
    res = cycle.run_cycle(make_deps(tmp_path, tmp_state), True)
    assert (res.exit_code, res.reason) == (5, "rate_limited")
    assert path.read_bytes() == before


# -- C-10: S1, nothing after a launch-step outcome ---------------------------------


def _refuse_prompt(monkeypatch):
    def refuse(n, status, pipeline):
        raise ValueError("no prompt")

    monkeypatch.setattr(cycle.launch, "build_claim_prompt", refuse)


@pytest.mark.parametrize(
    ("setup", "code", "stamped"),
    [
        pytest.param(
            lambda w, mp: w.issue(9, reread={"state": "closed"}),
            0,
            [9],
            id="revalidation_failed",
        ),
        pytest.param(
            lambda w, mp: _refuse_prompt(mp),
            7,
            [9],
            id="prompt_invalid",
        ),
        pytest.param(
            lambda w, mp: w.on("reread", lambda: w.clock.advance(121), n=9),
            0,
            [],
            id="budget_exhausted_at_the_cutoff",
        ),
        pytest.param(
            lambda w, mp: w.issue(9, reread={"assignees": [OWN_LOGIN, "other-user"]}),
            0,
            [9],
            id="reread_assigned_other",
        ),
        pytest.param(
            lambda w, mp: w.issue(9, reread={"assignees": []}),
            0,
            [9],
            id="reread_unassigned",
        ),
    ],
)
def test_no_later_candidate_is_read_or_stamped_after_a_launch_step_outcome__fr016_s1_c10(
    tmp_path, tmp_state, gh_world, monkeypatch, setup, code, stamped
):
    world = gh_world()
    world.issue(9)
    world.issue(10)
    setup(world, monkeypatch)
    res, deps = _run(tmp_path, tmp_state, world)
    assert res.exit_code == code
    assert deps.launcher.calls == []
    assert _touched(world) == {9}  # issue 10 is neither read nor stamped
    assert sorted(tmp_state.load().considered) == stamped
    assert _entry(tmp_state, 10) is None


def test_no_later_candidate_is_read_or_stamped_after_a_spawn_error__fr016_s1_c10(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.issue(10)
    launcher = FakeLauncher([spawn_error_outcome()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert res.exit_code == 7
    assert len(launcher.calls) == 1
    assert _touched(world) == {9}
    assert sorted(tmp_state.load().considered) == [9]
    assert _entry(tmp_state, 10) is None


# -- C-13: the real mountinfo reader -----------------------------------------------

_NFS_LINE = "20 1 0:30 / / rw,relatime shared:1 - nfs4 server:/export rw"


def test_the_mountinfo_path_is_the_proc_file__df52_c13():
    assert cycle._MOUNTINFO == "/proc/self/mountinfo"


def test_the_real_proc_mountinfo_gives_a_filesystem_type_for_the_root__df52_c13():
    if sys.platform != "linux":
        pytest.skip("/proc/self/mountinfo exists on Linux only")
    text = _REAL_READ_MOUNTINFO()
    assert text is not None
    assert cycle.fs_type_of("/", text) is not None


def test_read_mountinfo_returns_the_file_text_and_none_when_it_is_missing__df52_c13(
    tmp_path, monkeypatch
):
    source = tmp_path / "mountinfo"
    source.write_text(_NFS_LINE + "\n", encoding="utf-8")
    monkeypatch.setattr(cycle, "_MOUNTINFO", str(source))
    assert _REAL_READ_MOUNTINFO() == _NFS_LINE + "\n"
    monkeypatch.setattr(cycle, "_MOUNTINFO", str(tmp_path / "no-such-file"))
    assert _REAL_READ_MOUNTINFO() is None


def test_load_config_refuses_a_network_state_dir_through_the_real_reader__df52_c13(
    tmp_path, monkeypatch
):
    source = tmp_path / "mountinfo"
    source.write_text(_NFS_LINE + "\n", encoding="utf-8")
    monkeypatch.setattr(cycle, "_MOUNTINFO", str(source))
    monkeypatch.setattr(cycle, "_read_mountinfo", _REAL_READ_MOUNTINFO)
    path = _write_config(tmp_path, state_dir=str(tmp_path / "state"))
    _expect("config_invalid", "network filesystem", cycle.load_config, path)
    source.write_text(ROOT_LINE + "\n", encoding="utf-8")  # a local type passes
    assert cycle.load_config(path).state_dir == tmp_path / "state"


# --- the repo key (plan Task 16) ------------------------------------------------------

_OTHER_REPO = "IronbellyGroup/Other.Repo"


def test_a_config_for_another_repo_sends_every_gh_call_to_it_and_checks_that_origin(
    tmp_path, tmp_state, gh_world
):
    cfg = make_config(tmp_path, repo=_OTHER_REPO)
    world = gh_world(config=cfg)  # its script holds only argvs that carry the repo
    world.issue(9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.launched_issue) == (0, 9)
    assert len(deps.launcher.calls) == 1
    gh_calls = world.gh_argvs
    assert len(gh_calls) > 5
    for argv in gh_calls:
        text = "\n".join(argv)
        assert "IronClaude" not in text and "IronbellyOrg" not in text, argv
        if argv != _USER_ARGV:
            owner, name = _OTHER_REPO.split("/")
            assert _OTHER_REPO in text or (
                f"owner={owner}" in argv and f"name={name}" in argv
            ), argv
    # the origin check read the configured worktree and accepted the other repo's URL
    assert any(argv[0] == "git" for argv, _ in world.runner.calls)


def test_a_worktree_whose_origin_is_the_default_repo_is_a_mismatch_for_another_repo(
    tmp_path, tmp_state, gh_world
):
    cfg = make_config(tmp_path, repo=_OTHER_REPO)
    world = gh_world(config=cfg)
    world.origin_url = "https://github.com/IronbellyOrg/IronClaude.git"
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (2, "origin_mismatch")
    assert deps.launcher.calls == []


def test_the_origin_compare_for_a_configured_repo_ignores_case(
    tmp_path, tmp_state, gh_world
):
    cfg = make_config(tmp_path, repo=_OTHER_REPO)
    world = gh_world(config=cfg)
    world.issue(9)
    world.origin_url = f"https://github.com/{_OTHER_REPO.upper()}.git"
    res, _deps = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0 and res.launched_issue == 9


def _config_file(tmp_path, **extra):
    import json as _json

    approvers = tmp_path / "approvers"
    approvers.write_text("1001\n")
    approvers.chmod(0o600)
    raw = {
        "schema_version": 1,
        "project_id": "PVT_abc",
        "worktree": str(tmp_path),
        "approvers_file": str(approvers),
        "state_dir": str(tmp_path / "state"),
        **extra,
    }
    path = tmp_path / "cfg.json"
    path.write_text(_json.dumps(raw))
    return path


def test_a_config_without_a_repo_key_serves_the_fork(tmp_path):
    cfg = cycle.load_config(_config_file(tmp_path))
    assert cfg.repo == "IronbellyOrg/IronClaude"


def test_a_repo_key_is_read_and_must_be_owner_slash_name(tmp_path):
    assert (
        cycle.load_config(_config_file(tmp_path, repo=_OTHER_REPO)).repo == _OTHER_REPO
    )
    for bad in ("a/b/c", "", "a b/c", "-a/b", "justone", 5, None, ["a/b"]):
        with pytest.raises(cycle.ConfigError) as err:
            cycle.load_config(_config_file(tmp_path, repo=bad))
        assert err.value.reason == "config_invalid"


@pytest.mark.parametrize(
    "repo", ["Other-Org/Other.Repo", "ironbelly/personal", "SomeoneElse/IronClaude"]
)
def test_a_repo_outside_the_two_organizations_is_refused_by_name(tmp_path, repo):
    with pytest.raises(cycle.ConfigError) as err:
        cycle.load_config(_config_file(tmp_path, repo=repo))
    assert err.value.reason == "config_invalid"
    assert err.value.detail == "repo must belong to IronbellyOrg or IronbellyGroup"


@pytest.mark.parametrize("repo", ["ironbellyorg/x", "IRONBELLYGROUP/y"])
def test_both_organizations_load_in_any_letter_case(tmp_path, repo):
    assert cycle.load_config(_config_file(tmp_path, repo=repo)).repo == repo


# --- attempted_issue (plan Task 22, R26) ---------------------------------------------


@pytest.mark.parametrize(("outcome", "operation_id"), _UNKNOWN_OUTCOMES)
def test_attempted_issue_is_set_for_an_unknown_launch(
    tmp_path, tmp_state, gh_world, outcome, operation_id
):
    world = gh_world()
    world.issue(9)
    res, _ = _run(tmp_path, tmp_state, world, launcher=FakeLauncher([outcome()]))
    assert (res.reason, res.attempted_issue, res.launched_issue) == (
        "launch_unknown",
        9,
        None,
    )


def test_attempted_issue_is_none_for_a_confirmed_launch(tmp_path, tmp_state, gh_world):
    world = gh_world()
    world.issue(9)
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.launched_issue, res.attempted_issue) == (9, None)


def test_attempted_issue_is_none_for_a_spawn_error_and_for_no_launch(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    spawn = FakeLauncher([spawn_error_outcome()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=spawn)
    assert (res.reason, res.attempted_issue, res.launched_issue) == (
        "spawn_error",
        None,
        None,
    )
    empty = gh_world()
    res, _ = _run(tmp_path, tmp_state, empty)
    assert (res.attempted_issue, res.launched_issue) == (None, None)


# --- Issue 891, Task 6: the Implement Status in the watcher cycle -------------------
# The source check, the re-arm of a claimed entry, the Status record, the level none skip
# and the undo of a re-arm that ends before mark_pending.

_PROMPT = "/sc:issue --claim 9 --pipeline worktree --stage implement"
_SEEN_AT = CYCLE_NOW - timedelta(minutes=5)


def _world(gh_world, status="Implement", pipeline="Worktree", markers=None, **spec):
    """Issue 9, approved and assigned; the first run's claim marker is on it."""
    world = gh_world()
    world.issue(
        9,
        items=[{"status": status, "pipeline": pipeline}],
        markers=[_mark(_T_MARK)] if markers is None else markers,
        **spec,
    )
    return world


def _status(world, status, pipeline="Worktree"):
    world.update(9, items=[{"status": status, "pipeline": pipeline}])


def _claimed_run(tmp_state, *, seen="In review", seen_at=_SEEN_AT):
    """The store after a first run: a ``claimed`` entry with its ``consumed_at``."""
    _seed(tmp_state, 9, "launched", _PENDING_AT)
    doc = record.mark_claimed(tmp_state.load(), 9, _PENDING_AT + timedelta(minutes=1))
    if seen is not None:
        doc = record.set_seen_status(doc, 9, seen, seen_at)
    tmp_state.save(doc)
    return doc.entries[9]


def _fresh(tmp_state, seen):
    """No entry; the watcher last saw ``seen`` (None: no record)."""
    if seen is not None:
        _seed_doc(tmp_state, seen_status={9: (seen, _SEEN_AT)})


def _prompts(deps):
    return [call[2] for call in deps.launcher.calls]


def _untouched(tmp_state, seeded, before):
    """The re-arm effects are gone; the entry, the floor and the log are as before."""
    after = tmp_state.load()
    assert after.entries == before.entries
    assert after.entries.get(9) == seeded
    assert after.rearmed == before.rearmed
    assert after.consumed_log == before.consumed_log
    return after


def test_gh_world_serves_the_default_authorized_status_move_a_spec_list_and_a_failure__i891(
    gh_world,
):
    """T4 of the 891 follow-up: the fake world's Status events read."""
    world = _world(gh_world)

    def read():
        return github.status_events(
            world.runner, github.CallBudget(), 9, lambda: 10.0, repo=github.REPO
        )

    (move,) = read().value
    assert (move.status, move.previous_status, move.automated) == (
        "Implement",
        "In review",
        False,
    )
    assert (move.actor_id, move.actor_type, move.actor_login) == (
        APPROVER_ID,
        "User",
        world.login,
    )
    assert move.project_id == world.config.project_id
    assert move.created_at == CYCLE_NOW - timedelta(seconds=1)

    world.update(
        9,
        status_events=[
            {"status": "Plan", "actor_type": "Bot", "automated": True},
            {"actor_type": None},
        ],
    )
    bot, ghost = read().value
    assert (bot.status, bot.actor_id, bot.actor_type, bot.automated) == (
        "Plan",
        0,
        "Bot",
        True,
    )
    assert (ghost.actor_id, ghost.actor_type) == (0, None)

    world.update(9, status_events=[])
    assert read().value == ()

    world.fail("status_events", "timeout", n=9)
    failed = read()
    assert (failed.value, failed.reason) == (None, "events_unreadable")
    assert world.runner.unexpected == []


# -- B1, B2, B3: the launch from each source Status ---------------------------


@pytest.mark.parametrize("source", ["Backlog", "In review"])
def test_implement_from_a_source_status_launches_with_the_first_runs_marker_on_the_issue__b1(
    tmp_path, tmp_state, gh_world, source
):
    world = _world(gh_world)
    _claimed_run(tmp_state, seen=source)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]
    assert _reads(world, 9)[:2] == ["items", "advance"]
    doc = tmp_state.load()
    assert doc.entries[9].state == "launched"
    assert doc.rearmed == {9: CYCLE_NOW}
    assert doc.seen_status[9] == ("Implement", CYCLE_NOW)  # only after mark_pending


def test_in_review_then_implement_launches_once_and_a_third_cycle_does_not__b2(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world, status="In review")
    _claimed_run(tmp_state, seen=None)
    res, deps = _run(tmp_path, tmp_state, world)  # cycle 1: only observed
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert deps.launcher.calls == []
    assert tmp_state.load().seen_status[9] == ("In review", CYCLE_NOW)
    world.clock.advance(60)
    _status(world, "Implement")
    res, deps = _run(tmp_path, tmp_state, world)  # cycle 2: the person's move
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]
    world.clock.advance(60)
    res, deps = _run(tmp_path, tmp_state, world)  # cycle 3: nothing new
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert deps.launcher.calls == []


def test_the_rearm_leaves_the_day_cap_count_unchanged__b3(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world)
    _claimed_run(tmp_state)
    _day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 48)
    assert record.day_cap_count(tmp_state.load(), CYCLE_NOW) == 49
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    doc = tmp_state.load()
    assert _PENDING_AT in doc.consumed_log  # the first run still counts, once
    assert record.day_cap_count(doc, CYCLE_NOW) == 50  # 49 before plus the new launch


def test_a_full_day_cap_ends_day_cap_and_the_rearm_is_undone__b3(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world)
    seeded = _claimed_run(tmp_state)
    _day_cap_entries(tmp_state, [CYCLE_NOW - _HOUR] * 49)
    before = tmp_state.load()
    assert record.day_cap_count(before, CYCLE_NOW) == 50
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "day_cap")]
    assert deps.launcher.calls == []
    after = _untouched(tmp_state, seeded, before)
    assert record.day_cap_count(after, CYCLE_NOW) == 50


# -- the source check ---------------------------------------------------------


@pytest.mark.parametrize("entry", ["claimed", "none"])
@pytest.mark.parametrize(
    ("seen", "reason"),
    [
        ("Research", "implement_source_invalid"),
        ("Spec", "implement_source_invalid"),
        ("Plan", "implement_source_invalid"),
        ("Debug", "implement_source_invalid"),
        ("Done", "implement_source_invalid"),
        # Issue 1057: Ready is the source of /sc:recommend, not of Implement, and a
        # Ready run in progress (Ready, then In progress) is not a source either.
        ("Ready", "implement_source_invalid"),
        ("In progress", "implement_source_invalid"),
        (None, "implement_source_unknown"),
    ],
)
def test_implement_from_any_other_or_an_unseen_status_launches_nothing(
    tmp_path, tmp_state, gh_world, entry, seen, reason
):
    if entry == "claimed":
        world = _world(gh_world)
        seeded = _claimed_run(tmp_state, seen=seen)
    else:
        world = _world(gh_world, markers=[])
        seeded = None
        _fresh(tmp_state, seen)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
    assert deps.launcher.calls == []
    assert _entry(tmp_state, 9) == seeded
    assert tmp_state.load().rearmed == {}


# -- B4: the coordinator's moves ----------------------------------------------


def test_spec_then_plan_then_implement_driven_by_the_coordinator_never_launches__b4(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world, status="Spec", pipeline="Full")
    _claimed_run(tmp_state, seen="Research")
    got = []
    for status in ("Spec", "Plan", "Implement"):
        _status(world, status, "Full")
        world.clock.advance(60)
        res, deps = _run(tmp_path, tmp_state, world)
        got += _decisions(_lines_of(tmp_state, res))
        assert deps.launcher.calls == []
    assert got == [
        (9, "already_dispatched"),
        (9, "already_dispatched"),
        (9, "implement_source_invalid"),
    ]
    assert _entry(tmp_state, 9).state == "claimed"


def test_an_advance_marker_newer_than_the_last_observation_ends_implement_coordinator_move__b4(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world, advance_markers=[_mark(_SEEN_AT + timedelta(minutes=1))])
    seeded = _claimed_run(tmp_state)
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_coordinator_move")]
    assert deps.launcher.calls == []
    _untouched(tmp_state, seeded, before)


def test_a_persons_move_after_an_old_advance_marker_still_launches__b4(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world, advance_markers=[_mark(_SEEN_AT - timedelta(minutes=10))])
    _claimed_run(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]


# -- the Status mover: only an approver's move re-arms (issue 891 follow-up) ----


def test_an_approvers_move_re_arms_and_the_status_events_are_read_after_the_advance_marker__i891(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world)  # the default world serves an authorized approver move
    _claimed_run(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]
    assert _reads(world, 9)[:3] == ["items", "advance", "status"]
    assert tmp_state.load().rearmed == {9: CYCLE_NOW}


_NON_APPROVER = 4242
_OLD = CYCLE_NOW - timedelta(minutes=2)


@pytest.mark.parametrize(
    "events",
    [
        pytest.param([{"actor_id": _NON_APPROVER}], id="non-approver-user"),
        pytest.param([{"actor_type": "Bot"}], id="bot"),
        pytest.param([{"actor_type": None}], id="deleted-actor"),
        pytest.param([{"automated": True}], id="automated-move"),
        pytest.param([{"status": "Plan"}], id="newest-event-not-implement"),
        pytest.param([], id="no-event"),
        pytest.param([{"project_id": "PVT_other"}], id="event-of-another-project"),
        pytest.param(
            [
                {"created_at": _OLD},
                {
                    "actor_id": _NON_APPROVER,
                    "created_at": CYCLE_NOW - timedelta(seconds=1),
                },
            ],
            id="older-approver-move-then-newer-non-approver-move",
        ),
    ],
)
def test_a_move_not_made_by_an_approver_ends_implement_mover_unauthorized_and_leaves_the_store__i891(
    tmp_path, tmp_state, gh_world, events
):
    world = _world(gh_world, status_events=events)
    seeded = _claimed_run(tmp_state)
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [
        (9, "implement_mover_unauthorized")
    ]
    assert deps.launcher.calls == []
    assert _reads(world, 9)[:3] == ["items", "advance", "status"]
    _untouched(tmp_state, seeded, before)
    assert tmp_state.load().rearmed == {}


def test_an_excluded_id_that_moves_the_issue_to_implement_is_refused__t_verdict(
    tmp_path, tmp_state, gh_world
):
    """FR-004: the mover is on the approvers file but excluded, so it does not re-arm."""
    config = make_config(tmp_path, approval_excluded_ids=frozenset({APPROVER_ID}))
    world = gh_world(config=config)
    other = 4242  # approves the issue; the excluded APPROVER_ID is the Status mover
    approvers = config.approvers_file
    approvers.write_text(f"{APPROVER_ID}\n{other}\n", encoding="utf-8")
    approvers.chmod(0o600)
    world.issue(
        9,
        items=[{"status": "Implement", "pipeline": "Worktree"}],
        markers=[_mark(_T_MARK)],
        events=_ev(world, approver=other),
    )
    seeded = _claimed_run(tmp_state)
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [
        (9, "implement_mover_unauthorized")
    ]
    assert deps.launcher.calls == []
    _untouched(tmp_state, seeded, before)
    assert tmp_state.load().rearmed == {}


def test_an_unreadable_status_events_read_ends_events_unreadable_and_a_later_cycle_launches__i891(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world)
    seeded = _claimed_run(tmp_state)
    before = tmp_state.load()
    world.fail("status_events", "timeout", n=9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "events_unreadable")]
    assert deps.launcher.calls == []
    _untouched(tmp_state, seeded, before)
    world.clock.advance(60)
    res, deps = _run(tmp_path, tmp_state, world)  # the read works again
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]


def test_a_coordinator_move_makes_no_status_events_read__i891(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world, advance_markers=[_mark(_SEEN_AT + timedelta(minutes=1))])
    _claimed_run(tmp_state)
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_coordinator_move")]
    assert "status" not in _reads(world, 9)


@pytest.mark.parametrize("status", ["Research", "Spec", "Plan", "Debug"])
def test_the_other_statuses_of_a_claimed_issue_make_no_status_events_read__i891(
    tmp_path, tmp_state, gh_world, status
):
    world = _world(gh_world, status=status)
    _claimed_run(tmp_state)
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert "status" not in _reads(world, 9)


def test_a_first_claim_at_implement_makes_no_status_events_read__i891(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world, markers=[])
    _fresh(tmp_state, "In review")
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]
    assert "status" not in _reads(world, 9)


# -- F-04, M-03, M-06: a skip or a stop before mark_pending --------------------


def _marker_unreadable(world):
    world.fail("comments", "failed", n=9)


def _edited_after_approval(world):
    world.update(9, edits={"edited_at": T_APPROVED + timedelta(minutes=5)})


def _budget_gone(world):
    _on_nth(world, "comments", 9, 1, lambda: world.clock.advance(236))


@pytest.mark.parametrize(
    ("break_it", "mend", "reason"),
    [
        (_marker_unreadable, lambda w: None, "marker_unreadable"),
        (
            _edited_after_approval,
            lambda w: w.update(9, edits=None),
            "edited_after_approval",
        ),
        (_budget_gone, lambda w: None, "budget_exhausted"),
    ],
    ids=["marker_unreadable", "edited_after_approval", "budget_exhausted"],
)
def test_a_skip_after_the_move_undoes_the_rearm_and_a_later_cycle_launches__f04_m03(
    tmp_path, tmp_state, gh_world, break_it, mend, reason
):
    world = _world(gh_world)
    seeded = _claimed_run(tmp_state)
    before = tmp_state.load()
    break_it(world)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
    assert deps.launcher.calls == []
    after = _untouched(tmp_state, seeded, before)
    assert after.seen_status[9][0] == "In review"
    mend(world)
    world.clock.advance(60)
    res, deps = _run(tmp_path, tmp_state, world)  # no second move needed
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]


def test_a_rate_limit_after_the_rearm_restores_eligibility_and_keeps_next_permitted_at__m06(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world)
    seeded = _claimed_run(tmp_state)
    before = tmp_state.load()
    world.fail("events", "rate", n=9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert res.reason == "rate_limit_clamped"
    assert deps.launcher.calls == []
    after = _untouched(tmp_state, seeded, before)
    assert after.next_permitted_at == CYCLE_NOW + cycle._RATE_CLAMP  # kept (M-06)
    res, deps = _run(tmp_path, tmp_state, world)  # still inside the wait
    assert res.reason == "rate_limit_clamped"  # the guess stays this repository's
    assert deps.launcher.calls == []
    world.clock.advance(cycle._RATE_CLAMP.total_seconds() + 1)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]


def test_an_unlaunched_level_gate_ends_level_gated_and_undoes_the_rearm__r33(
    tmp_path, tmp_state, gh_world, monkeypatch
):
    monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", False)
    world = _world(gh_world)
    seeded = _claimed_run(tmp_state)
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "level_gated")]
    assert deps.launcher.calls == []
    _untouched(tmp_state, seeded, before)


@pytest.mark.parametrize("entry", ["claimed", "none"])
def test_a_status_moved_between_examine_and_launch_ends_revalidation_failed__f04(
    tmp_path, tmp_state, gh_world, entry
):
    if entry == "claimed":
        world = _world(gh_world)
        seeded = _claimed_run(tmp_state)
    else:
        world = _world(gh_world, markers=[])
        seeded = None
        _fresh(tmp_state, "In review")
    before = tmp_state.load()
    _on_nth(world, "items", 9, 2, lambda: _status(world, "Plan"))  # the re-read
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_failed")]
    assert deps.launcher.calls == []
    after = _untouched(tmp_state, seeded, before)
    assert after.seen_status[9][0] == "In review"  # Implement is not recorded
    _status(world, "Implement")
    world.clock.advance(60)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]


def test_a_transient_failure_retries_after_the_backoff_and_is_abandoned_after_three__m03(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world)
    world.fail("reread", "timeout", n=9, times=3)
    _claimed_run(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "revalidation_transient")]
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.attempts) == ("failed", 1)
    assert tmp_state.load().seen_status[9][0] == "In review"
    world.clock.advance(
        60
    )  # inside the backoff: the first run's marker is below the floor
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "in_backoff")]
    assert _entry(tmp_state, 9) == entry
    for _ in (2, 3):
        world.clock.advance(record.BACKOFF.total_seconds() + 1)
        res, deps = _run(tmp_path, tmp_state, world)
        assert deps.launcher.calls == []
        assert tmp_state.load().seen_status[9][0] == "In review"
    last = _entry(tmp_state, 9)
    assert (last.state, last.attempts, last.last_reason) == (
        "abandoned",
        3,
        "attempts_exhausted",
    )
    # recovered by reset: the retry launches on the same earlier Status
    tmp_state.save(record.reset_entry(tmp_state.load(), 9, world.clock.now()))
    world.clock.advance(60)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]


def test_an_invalid_prompt_leaves_a_failed_entry_that_retries_after_the_backoff__m03(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world, pipeline="Bogus")
    _claimed_run(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "prompt_invalid")]
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.attempts) == ("failed", 1)
    assert tmp_state.load().seen_status[9][0] == "In review"
    _status(world, "Implement")  # the Pipeline is repaired
    world.clock.advance(record.BACKOFF.total_seconds() + 1)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]


@pytest.mark.parametrize(
    ("make_outcome", "reason", "state"),
    [
        (spawn_error_outcome, "spawn_error", "abandoned"),
        (unknown_outcome, "launch_unknown", "unknown"),
    ],
)
def test_a_failed_implement_launch_keeps_the_source_status_for_a_reset_retry(
    tmp_path, tmp_state, gh_world, make_outcome, reason, state
):
    """Issue 944 review: ``Implement`` must not stay recorded when no child runs."""
    world = _world(gh_world)
    _claimed_run(tmp_state)
    prior = tmp_state.load().seen_status[9]
    res, deps = _run(
        tmp_path, tmp_state, world, launcher=FakeLauncher([make_outcome()])
    )
    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
    assert _entry(tmp_state, 9).state == state
    assert tmp_state.load().seen_status[9] == prior  # In review, not Implement
    # the operator's reset removes the entry; the retry needs no Status detour
    tmp_state.save(record.reset_entry(tmp_state.load(), 9, world.clock.now()))
    world.clock.advance(60)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]


@pytest.mark.parametrize("kind", ["spawn_error", "unknown", "launched"])
def test_an_earlier_runs_claim_marker_does_not_confirm_a_rearmed_launch__pr944(
    tmp_path, tmp_state, gh_world, kind
):
    """The five-minute skew of the pending window must not admit a pre-re-arm marker."""
    pending = CYCLE_NOW - timedelta(minutes=1)
    rearmed = pending - timedelta(seconds=10)
    old_marker = pending - timedelta(minutes=2)  # inside the skew, before the re-arm
    world = _world(gh_world, markers=[_mark(old_marker)])
    _seed(tmp_state, 9, kind, pending)
    _seed_doc(tmp_state, rearmed={9: rearmed})
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert _entry(tmp_state, 9).state != "claimed"
    assert deps.launcher.calls == []


def test_a_marker_after_the_rearm_still_confirms_the_launch__pr944(
    tmp_path, tmp_state, gh_world
):
    pending = CYCLE_NOW - timedelta(minutes=1)
    rearmed = pending - timedelta(seconds=10)
    new_marker = pending + timedelta(seconds=20)
    world = _world(gh_world, markers=[_mark(new_marker)])
    _seed(tmp_state, 9, "launched", pending)
    _seed_doc(tmp_state, rearmed={9: rearmed})
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    assert _entry(tmp_state, 9).state == "claimed"


def test_a_marker_in_the_same_second_as_the_rearm_confirms_the_launch__pr944_followup(
    tmp_path, tmp_state, gh_world
):
    """The re-arm time and GitHub's stamp are both whole seconds: equal counts."""
    pending = CYCLE_NOW - timedelta(minutes=1)
    rearmed = pending - timedelta(seconds=10)
    world = _world(gh_world, markers=[_mark(rearmed)])  # same second as the re-arm
    _seed(tmp_state, 9, "launched", pending)
    _seed_doc(tmp_state, rearmed={9: rearmed})
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    assert _entry(tmp_state, 9).state == "claimed"


def test_a_marker_one_second_before_the_rearm_does_not_confirm_the_launch__pr944_followup(
    tmp_path, tmp_state, gh_world
):
    pending = CYCLE_NOW - timedelta(minutes=1)
    rearmed = pending - timedelta(seconds=10)
    world = _world(gh_world, markers=[_mark(rearmed - timedelta(seconds=1))])
    _seed(tmp_state, 9, "launched", pending)
    _seed_doc(tmp_state, rearmed={9: rearmed})
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert _entry(tmp_state, 9).state != "claimed"
    assert deps.launcher.calls == []


def test_a_launched_implement_keeps_implement_recorded(tmp_path, tmp_state, gh_world):
    world = _world(gh_world)
    _claimed_run(tmp_state)
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert tmp_state.load().seen_status[9][0] == "Implement"


def test_implement_launch_unknown_then_claimed_is_not_rearmed_by_the_same_move(
    tmp_path, tmp_state, gh_world
):
    """Source 4.9.3 step 1: the move that caused a launch must not re-arm it.

    An Implement launch ends ``unknown`` (``_launch`` puts the source Status back
    into ``seen_status``), the claim marker then appears and T-10 gives
    ``claimed``. The live Status is still the approver's move to Implement, made
    before the entry's ``pending_at``: it is not newer than the launch.
    """
    world = _world(gh_world, markers=[])
    _fresh(tmp_state, "In review")
    launcher = FakeLauncher(
        lambda i: unknown_outcome() if i == 1 else launched_outcome()
    )
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)  # cycle 1
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launch_unknown")]
    unknown = _entry(tmp_state, 9)
    assert unknown.state == "unknown"
    assert tmp_state.load().seen_status[9][0] == "In review"  # restored
    assert unknown.pending_at is not None
    status_event = github.status_events(
        world.runner, github.CallBudget(), 9, lambda: 10.0, repo=github.REPO
    ).value[0]
    assert status_event.created_at < unknown.pending_at  # the move came first

    world.update(9, markers=[_mark(unknown.pending_at + timedelta(seconds=30))])
    world.clock.advance(60)
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)  # cycle 2: T-10
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    claimed = _entry(tmp_state, 9)
    assert claimed.state == "claimed"

    world.clock.advance(60)
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)  # cycle 3
    assert len(launcher.calls) == 1, "a second Implement session was launched"
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_move_not_newer")]
    assert _entry(tmp_state, 9) == claimed
    assert _entry(tmp_state, 9).launches == claimed.launches
    assert tmp_state.load().rearmed == {}  # the refusal did not re-arm


def test_an_approvers_move_after_the_launch_still_re_arms_a_claimed_implement_entry(
    tmp_path, tmp_state, gh_world
):
    """The passing direction: a move later than ``pending_at`` plus the allowance re-arms."""
    world = _world(gh_world, markers=[])
    _fresh(tmp_state, "In review")
    launcher = FakeLauncher(
        lambda i: unknown_outcome() if i == 1 else launched_outcome()
    )
    _run(tmp_path, tmp_state, world, launcher=launcher)  # cycle 1: unknown
    pending_at = _entry(tmp_state, 9).pending_at
    assert pending_at is not None
    world.update(9, markers=[_mark(pending_at + timedelta(seconds=30))])
    world.clock.advance(60)
    _run(tmp_path, tmp_state, world, launcher=launcher)  # cycle 2: claimed
    assert _entry(tmp_state, 9).state == "claimed"

    later = pending_at + timedelta(seconds=cycle.SKEW_WARN_S + 1)
    world.update(9, status_events=[{"created_at": later}])
    world.clock.advance(60)
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)  # cycle 3
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert len(launcher.calls) == 2
    assert 9 in tmp_state.load().rearmed


# -- Issue 1057: a Ready claim, no stage ------------------------------------------


@pytest.mark.parametrize(
    ("pipeline", "level"),
    [("Worktree", "worktree"), ("Full", "full"), ("Full Submit", "full --submit")],
)
def test_a_ready_item_launches_the_claim_without_a_stage__i1057(
    tmp_path, tmp_state, gh_world, pipeline, level
):
    world = gh_world()
    world.issue(9, items=[{"status": "Ready", "pipeline": pipeline}])
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [f"/sc:issue --claim 9 --pipeline {level}"]
    assert tmp_state.load().seen_status[9][0] == "Ready"


@pytest.mark.parametrize("pipeline", [None, "", "None"])
def test_a_ready_item_at_pipeline_none_starts_nothing__i1057(
    tmp_path, tmp_state, gh_world, pipeline
):
    """Owner: 'A Pipeline is required, so no claim starts.'"""
    world = gh_world()
    world.issue(9, items=[{"status": "Ready", "pipeline": pipeline}])
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "ready_level_none")]
    assert deps.launcher.calls == []
    assert tmp_state.load().entries == {}


def test_a_claimed_ready_entry_stays_dispatched_while_the_item_is_at_ready__i1057(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world, status="Ready")
    _claimed_run(tmp_state, seen=None)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert deps.launcher.calls == []
    assert tmp_state.load().seen_status[9] == ("Ready", CYCLE_NOW)


# -- level none and the unchanged checks --------------------------------------


@pytest.mark.parametrize("pipeline", [None, "None"])
def test_implement_at_level_none_ends_implement_level_none_before_any_rearm__ac(
    tmp_path, tmp_state, gh_world, pipeline
):
    world = _world(gh_world, pipeline=pipeline)
    seeded = _claimed_run(tmp_state)
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_level_none")]
    assert deps.launcher.calls == []
    assert "advance" not in _reads(world, 9)  # nothing past the Status read
    _untouched(tmp_state, seeded, before)


@pytest.mark.parametrize(
    ("name", "spec", "reason"),
    [
        ("unapproved", lambda w: {"events": _ev(w, approval=None)}, "not_approved"),
        ("unassigned", lambda w: {"assignees": ["someone-else"]}, "assigned_other"),
        (
            "edited_after_approval",
            lambda w: {"edits": {"edited_at": T_APPROVED + timedelta(minutes=5)}},
            "edited_after_approval",
        ),
        ("unlabelled", lambda w: {"events": _ev(w, trigger=None)}, None),
    ],
)
def test_an_issue_that_fails_a_unchanged_check_does_not_launch__ac(
    tmp_path, tmp_state, gh_world, name, spec, reason
):
    world = _world(gh_world)
    world.update(9, **spec(world))
    seeded = _claimed_run(tmp_state)
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world)
    (decision,) = _decisions(_lines_of(tmp_state, res))
    assert decision[1] != "launched"
    if reason is not None:
        assert decision == (9, reason)
    assert deps.launcher.calls == []
    _untouched(tmp_state, seeded, before)


def test_an_approval_granted_after_the_move_fails_closed_with_implement_source_unknown(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world, markers=[])
    world.update(9, events=_ev(world, approval=None))
    res, deps = _run(tmp_path, tmp_state, world)  # unapproved: Project never read
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
    assert "items" not in _reads(world, 9)
    assert tmp_state.load().seen_status == {}
    world.update(9, events=_ev(world))  # now approved, the move is already past
    world.clock.advance(60)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_source_unknown")]
    assert deps.launcher.calls == []


def test_every_status_read_is_recorded_but_implement__ac(tmp_path, tmp_state, gh_world):
    world = _world(gh_world, status="In review", markers=[])
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "project_mismatch")]
    assert tmp_state.load().seen_status == {9: ("In review", CYCLE_NOW)}


def test_the_dry_run_and_the_real_run_agree_for_the_same_store_state__ac(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world)
    _claimed_run(tmp_state)
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
    assert res.would_launch == 9
    assert deps.launcher.calls == []
    assert tmp_state.load() == before  # a dry run writes no store
    res, deps = _run(tmp_path, tmp_state, world)
    assert res.launched_issue == 9
    assert _prompts(deps) == [_PROMPT]


def test_a_dry_run_on_a_store_no_real_cycle_has_seen_shows_the_unknown_source__ac(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world, markers=[])
    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
    assert res.would_launch is None
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_source_unknown")]
    assert deps.launcher.calls == []


# -- classify_cycle and cycle_streak (issue 816, W8) ---------------------------------
# The expected values below are literals worked out from design 6.1 and 6.2 and the
# edge-case matrix E1 to E28 of the requirements; none is computed by the code under
# test and none is read from ``audit.REASON_TABLE``.

_STREAK_FILES = ("audit.jsonl",)
_DEFAULT_REASON = {
    0: "cycle_complete",
    1: "cycle_crashed",
    2: "config_invalid",
    3: "gh_timeout",
    4: "truncated",
    5: "rate_limited",
    6: "state_dir_unwritable",
    7: "spawn_error",
    75: "lock_held",
    99: "gh_timeout",
}


def _cyc(code, reason=None, *, dry_run=False) -> dict:
    """A minimal ``cycle`` line: only the keys the reducer reads."""
    return {
        "kind": "cycle",
        "exit": code,
        "reason": _DEFAULT_REASON[code] if reason is None else reason,
        "dry_run": dry_run,
    }


def _streak(lines, **facts) -> dict:
    facts.setdefault("files_read", _STREAK_FILES)
    return cycle.cycle_streak(lines, **facts).as_json()


@pytest.mark.parametrize(
    ("reason", "code", "expected"),
    [
        ("config_invalid", 2, "neutral"),
        ("approvers_invalid", 2, "neutral"),
        ("platform_unsupported", 2, "neutral"),
        ("worktree_invalid", 2, "neutral"),
        ("origin_mismatch", 2, "neutral"),
        ("orca_not_found", 2, "neutral"),
        ("account_id_mismatch", 2, "neutral"),
        ("store_invalid", 6, "bad"),
        ("store_missing", 6, "bad"),
        ("lock_missing", 6, "bad"),
        ("lock_invalid", 6, "bad"),
        ("state_dir_unwritable", 6, "bad"),
        ("login_invalid", 3, "bad"),
        ("gh_auth_failed", 3, "bad"),
        ("gh_timeout", 3, "bad"),
        ("gh_non_json", 3, "bad"),
        ("project_read_failed", 3, "bad"),
        ("truncated", 4, "bad"),
        ("discovery_duplicate", 4, "bad"),
        ("rate_limited", 5, "bad"),
        ("rate_limit_clamped", 5, "bad"),
        ("prompt_invalid", 7, "bad"),
        ("revalidation_transient", 7, "bad"),
        ("spawn_error", 7, "bad"),
        ("launch_unknown", 7, "bad"),
        ("lock_held", 75, "neutral"),
        ("cycle_crashed", 1, "neutral"),
        ("cycle_complete", 0, "good"),
        ("disabled", 0, "neutral"),
        ("disabled_mid_cycle", 0, "neutral"),
        ("not_enabled", 0, "neutral"),
        ("not_a_known_reason", 0, "neutral"),
    ],
)
def test_classify_cycle_covers_every_exit_and_exit_0_reason(reason, code, expected):
    assert cycle.classify_cycle(_cyc(code, reason)) == expected


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        (_cyc(3, dry_run=True), "neutral"),  # a dry run neither raises nor clears
        (_cyc(0, dry_run=True), "neutral"),
        (_cyc(99), "neutral"),  # outside the table: neither good nor bad
        (_cyc(True), None),  # a bool is not an exit code (E18)
        (_cyc(3, dry_run="false"), None),  # a string is not a bool (E20)
        (_cyc(3, dry_run=None), None),
        (_cyc("3", "gh_timeout"), None),
        ({"kind": "cycle", "reason": "gh_timeout", "dry_run": False}, None),
    ],
)
def test_classify_cycle_dry_runs_and_malformed_lines(line, expected):
    assert cycle.classify_cycle(line) == expected


def test_alert_exits_and_the_exit_values_of_the_reason_table_are_pinned():
    assert cycle.ALERT_EXITS == frozenset({3, 4, 5, 6, 7})
    assert cycle.ALERT_EXITS <= frozenset(range(1, 8))
    assert cycle.STREAK_THRESHOLD == 3
    exits = {exit_code for _kind, exit_code in audit.REASON_TABLE.values()}
    # A new reason with a new exit value fails here until it is classified.
    assert exits <= {0, 1, 2, 3, 4, 5, 6, 7, 75}


def _streak_expect(count, evidence, *, alert=False, reason=None, skipped=0, unknown=0):
    return {
        "count": count,
        "alert": alert,
        "last_bad_reason": reason,
        "window_complete": evidence == "complete",
        "skipped_lines": skipped,
        "unknown_exits": unknown,
        "evidence": evidence,
    }


_NOT_ENABLED = _cyc(0, "not_enabled")
_FUTURE_KIND = {"kind": "note", "reason": "re-approved", "dry_run": False}


@pytest.mark.parametrize(
    ("lines", "facts", "expected"),
    [
        pytest.param(
            [], {"files_read": ()}, _streak_expect(0, "missing"), id="E1-empty"
        ),
        pytest.param([_cyc(0)], {}, _streak_expect(0, "complete"), id="E2-one-good"),
        pytest.param(
            [_cyc(5)],
            {},
            _streak_expect(1, "short", reason="rate_limited"),
            id="E3-one-bad",
        ),
        pytest.param(
            [_cyc(3), _cyc(4), _cyc(0)],
            {},
            _streak_expect(0, "complete"),
            id="E4-cleared",
        ),
        pytest.param(
            [_cyc(3), _cyc(4), _cyc(5)],
            {},
            _streak_expect(3, "complete", alert=True, reason="rate_limited"),
            id="E5-alert",
        ),
        pytest.param(
            [_cyc(3), _FUTURE_KIND, _cyc(4), _FUTURE_KIND, _cyc(5)],
            {},
            _streak_expect(3, "complete", alert=True, reason="rate_limited"),
            id="E8-other-kinds-ignored",
        ),
        pytest.param(
            [_cyc(3), _cyc(75), _cyc(4), _cyc(75), _cyc(5)],
            {},
            _streak_expect(3, "complete", alert=True, reason="rate_limited"),
            id="E9-75-neutral",
        ),
        pytest.param(
            [_cyc(3), _cyc(1), _cyc(4), _cyc(2), _cyc(5)],
            {},
            _streak_expect(3, "complete", alert=True, reason="rate_limited"),
            id="E10-1-and-2-neutral",
        ),
        pytest.param(
            [_cyc(3), _cyc(3), _cyc(0)],
            {},
            _streak_expect(0, "complete"),
            id="E11-good",
        ),
        pytest.param(
            [_cyc(3), _cyc(3), _cyc(3), _cyc(0), _cyc(4), _cyc(5)],
            {},
            _streak_expect(2, "complete", reason="rate_limited"),
            id="E12-cleared-then-two",
        ),
        pytest.param(
            [_cyc(5), _cyc(4), _cyc(3)],
            {"files_read": ("audit.jsonl.1", "audit.jsonl")},
            _streak_expect(3, "complete", alert=True, reason="gh_timeout"),
            id="E13-across-the-file-boundary",
        ),
        pytest.param(
            [_cyc(4), _cyc(3)],
            {},
            _streak_expect(2, "short", reason="gh_timeout"),
            id="E14-two-bad-and-nothing-older",
        ),
        pytest.param(
            [_cyc(3, dry_run=True)] * 3,
            {},
            _streak_expect(0, "short"),
            id="E16-dry-run-bad-excluded",
        ),
        pytest.param(
            [_cyc(3), _cyc(4), _cyc(0, dry_run=True)],
            {},
            _streak_expect(2, "short", reason="truncated"),
            id="E17-dry-run-cannot-clear",
        ),
        pytest.param(
            [_cyc(True)],
            {},
            _streak_expect(0, "short", skipped=1),
            id="E18-bool-exit",
        ),
        pytest.param(
            [_cyc(99)],
            {},
            _streak_expect(0, "short", unknown=1),
            id="E19-unknown-exit",
        ),
        pytest.param(
            [_cyc(3, dry_run="false")],
            {},
            _streak_expect(0, "short", skipped=1),
            id="E20-string-dry-run",
        ),
        pytest.param(
            [_cyc(6)],
            {},
            _streak_expect(1, "short", reason="state_dir_unwritable"),
            id="E26-exit-6-counts",
        ),
        pytest.param(
            [_cyc(3), _cyc(4), _cyc(5), _NOT_ENABLED],
            {},
            _streak_expect(3, "complete", alert=True, reason="rate_limited"),
            id="E27-planned-stop-cannot-clear",
        ),
        pytest.param(
            [_cyc(4), _cyc(5), _cyc(3), _cyc(75), _cyc(75)],
            {"files_read": ("audit.jsonl.1", "audit.jsonl")},
            _streak_expect(3, "complete", alert=True, reason="gh_timeout"),
            id="E28-neutral-exits-do-not-decide",
        ),
        pytest.param(
            [_cyc(3), _cyc(4), _cyc(5), _cyc(0)],
            {},
            _streak_expect(0, "complete"),
            id="three-bad-then-one-good-clears",
        ),
        pytest.param(
            [_cyc(3), _cyc(4)],
            {"exhausted": True},
            _streak_expect(2, "limited", reason="truncated"),
            id="two-bad-with-a-cut-window-is-limited",
        ),
        pytest.param(
            [_cyc(3, "not_in_the_table")],
            {},
            _streak_expect(1, "short", reason="unknown_reason"),
            id="bad-line-with-an-unknown-reason",
        ),
        pytest.param(
            [_cyc(3, ["unhashable"])],
            {},
            _streak_expect(1, "short", reason="unknown_reason"),
            id="bad-line-with-a-non-string-reason",
        ),
        pytest.param(
            [_cyc(0)],
            {"skipped": 4, "files_read": ()},
            _streak_expect(0, "complete", skipped=4),
            id="reader-skips-are-carried",
        ),
    ],
)
def test_cycle_streak_table(lines, facts, expected):
    assert _streak(lines, **facts) == expected


def test_a_decided_window_wins_over_a_read_error():
    streak = _streak([_cyc(3), _cyc(4), _cyc(5)], read_error="audit_unreadable")
    assert streak["evidence"] == "complete"
    assert streak["alert"] is True
    assert streak["read_error"] == "audit_unreadable"


def test_an_undecided_window_with_a_read_error_is_an_error_and_never_alerts():
    streak = _streak([_cyc(3), _cyc(4)], read_error="audit_unreadable")
    assert streak["evidence"] == "error"
    assert streak["alert"] is False


def test_as_json_holds_only_ints_bools_and_closed_tokens():
    plain = _streak([_cyc(3)])
    assert "read_error" not in plain
    for key, value in plain.items():
        assert isinstance(value, (int, bool, str, type(None))), key
    assert set(plain) == {
        "count",
        "alert",
        "last_bad_reason",
        "window_complete",
        "skipped_lines",
        "unknown_exits",
        "evidence",
    }
    assert _streak([], files_read=(), read_error="audit_unreadable")["read_error"] == (
        "audit_unreadable"
    )


# -- the cycle_streak key of status_report ------------------------------------------

_DEFAULT_STREAK = {
    "count": 0,
    "alert": False,
    "last_bad_reason": None,
    "window_complete": False,
    "skipped_lines": 0,
    "unknown_exits": 0,
    "evidence": "missing",
}


def _status_store(tmp_state):
    """The store of ``tmp_state`` with a cycle completed at ``FIXED_NOW``."""
    tmp_state.save(replace(tmp_state.load(), last_completed_cycle_at=FIXED_NOW))
    return tmp_state


def _bad_audit_line(i: int, code: int, reason: str) -> dict:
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
    )


def test_status_report_cycle_streak_default_without_an_audit_log(tmp_state):
    store = _status_store(tmp_state)
    report = cycle.status_report(store, None, FIXED_NOW + timedelta(seconds=120))
    assert report["cycle_streak"] == _DEFAULT_STREAK


def test_status_report_cycle_streak_default_for_a_state_dir_with_no_audit_file(
    tmp_state,
):
    store = _status_store(tmp_state)
    log = audit.AuditLog(tmp_state.state_dir)
    report = cycle.status_report(store, log, FIXED_NOW + timedelta(seconds=120))
    assert report["cycle_streak"] == _DEFAULT_STREAK
    assert "read_error" not in report["cycle_streak"]
    assert not (tmp_state.state_dir / "audit.jsonl").exists()  # a read creates nothing


def test_status_report_cycle_streak_counts_three_bad_lines_and_keeps_healthy(
    tmp_state,
):
    store = _status_store(tmp_state)
    log = audit.AuditLog(tmp_state.state_dir)
    for i, (code, reason) in enumerate(
        [(3, "gh_timeout"), (5, "rate_limited"), (7, "spawn_error")], start=1
    ):
        log.append(_bad_audit_line(i, code, reason))
    report = cycle.status_report(store, log, FIXED_NOW + timedelta(seconds=120))
    assert report["healthy"] is True  # age 120 s: the age rule is unchanged
    assert report["cycle_streak"] == {
        "count": 3,
        "alert": True,
        "last_bad_reason": "spawn_error",  # the reason of the newest bad line
        "window_complete": True,
        "skipped_lines": 0,
        "unknown_exits": 0,
        "evidence": "complete",
    }


def test_status_report_reads_the_store_first_so_a_store_error_wins(
    tmp_path, monkeypatch
):
    def forbidden(self, **kwargs):
        raise AssertionError("the audit log must not be read when the store fails")

    monkeypatch.setattr(audit.AuditLog, "read_tail", forbidden)
    log = audit.AuditLog(tmp_path / "state")
    with pytest.raises(record.StoreError):
        cycle.status_report(record.FileStore(tmp_path / "state"), log, FIXED_NOW)


def test_status_report_contains_an_injected_permission_error_on_the_audit_open(
    tmp_state, monkeypatch
):
    store = _status_store(tmp_state)
    log = audit.AuditLog(tmp_state.state_dir)
    log.append(_bad_audit_line(1, 3, "gh_timeout"))

    def denied(*args, **kwargs):
        raise PermissionError("denied")

    monkeypatch.setattr(audit, "open", denied, raising=False)
    report = cycle.status_report(store, log, FIXED_NOW + timedelta(seconds=120))
    assert report["cycle_streak"]["evidence"] == "error"
    assert report["cycle_streak"]["read_error"] == "audit_unreadable"
    assert report["cycle_streak"]["alert"] is False


def test_status_report_contains_an_oserror_raised_by_read_tail_itself(
    tmp_state, monkeypatch
):
    store = _status_store(tmp_state)

    def denied(self, **kwargs):
        raise PermissionError("denied")

    monkeypatch.setattr(audit.AuditLog, "read_tail", denied)
    log = audit.AuditLog(tmp_state.state_dir)
    report = cycle.status_report(store, log, FIXED_NOW + timedelta(seconds=120))
    assert report["cycle_streak"]["evidence"] == "error"
    assert report["cycle_streak"]["read_error"] == "audit_unreadable"
    assert report["cycle_streak"]["alert"] is False


def test_status_report_does_not_hide_a_programming_error_in_the_audit_read(
    tmp_state, monkeypatch
):
    store = _status_store(tmp_state)

    def broken(self, **kwargs):
        raise RuntimeError("a bug")

    monkeypatch.setattr(audit.AuditLog, "read_tail", broken)
    with pytest.raises(RuntimeError):
        cycle.status_report(store, audit.AuditLog(tmp_state.state_dir), FIXED_NOW)


# ------------------------------------------------------------------------------
# Issue 1105, Task 2: one audit tail read per status call, and the reason guard.
# Every case with a pending retry opens the retry gate (the ``gate_open`` fixture
# below) and seeds the entry with ``_seed_unknown``: the shipped gate is closed, so
# without both the pending branch is never reached.
# ------------------------------------------------------------------------------


def _status_decision(i: int, issue: int, reason: str, *, dry_run: bool = False) -> dict:
    return audit.decision_line(
        ts="2026-11-07T12:00:00Z",
        host="test-host",
        login="owner-login",
        cycle_id=f"{i:032x}",
        dry_run=dry_run,
        reason=reason,
        issue=issue,
    )


def _status_roles_warning(i: int, kind: str, wait: int | None = None) -> dict:
    return audit.warning_line(
        ts="2026-11-07T12:00:00Z",
        host="test-host",
        login="owner-login",
        cycle_id=f"{i:032x}",
        dry_run=False,
        reason="approver_roles_unreadable",
        role_read_kind=kind,
        wait_s=wait,
    )


def _seed_status_unknown(tmp_state, world, n: int = 9):
    """An ``unknown`` entry whose id was made at ``FIXED_NOW``.

    The status cases read at ``FIXED_NOW`` plus 120 s. ``retry_due`` refuses an id
    time more than 5 minutes after ``now``, and ``_seed_unknown`` makes its id at
    ``CYCLE_NOW`` minus 10 minutes (50 minutes after these cases' ``now``).
    """
    return _seed_unknown(tmp_state, world, n, op=orca_id_at(FIXED_NOW, n))


def _pending_retry_item(report: dict, issue: int = 9) -> dict:
    """The ``retry`` row of ``issue``; asserts the retry is pending first."""
    (item,) = [r for r in report["retry"] if r["issue"] == issue]
    assert item["retry_state"] == "pending"
    return item


def test_status_report_reads_the_tail_once(
    tmp_path, tmp_state, gh_world, gate_open, monkeypatch
):
    world = gh_world()
    now = FIXED_NOW + timedelta(seconds=120)
    log = audit.AuditLog(tmp_state.state_dir)
    log.append(_bad_audit_line(1, 3, "gh_timeout"))
    _seed_status_unknown(tmp_state, world, 9)
    store = _status_store(tmp_state)
    real_read_tail = audit.AuditLog.read_tail
    calls: list[int] = []

    def counting(self, **kwargs):
        calls.append(1)
        return real_read_tail(self, **kwargs)

    monkeypatch.setattr(audit.AuditLog, "read_tail", counting)

    _pending_retry_item(cycle.status_report(store, log, now))  # a pending retry
    assert len(calls) == 1
    calls.clear()  # the counter restarts for every case

    tmp_state.save(replace(tmp_state.load(), entries={}))  # no retry at all
    assert cycle.status_report(store, log, now)["retry"] == []
    assert len(calls) == 1
    calls.clear()

    cycle.status_report(store, None, now)  # no audit log: nothing to read
    assert calls == []

    with pytest.raises(record.StoreError):  # the store is read first and wins
        cycle.status_report(record.FileStore(tmp_path / "no-store"), log, now)
    assert calls == []


def test_status_report_feeds_every_consumer_from_the_one_tail_it_read(
    tmp_state, gh_world, gate_open, monkeypatch
):
    world = gh_world()
    _seed_status_unknown(tmp_state, world, 9)
    store = _status_store(tmp_state)
    files = ("audit.jsonl",)
    first = audit.AuditTail(
        (
            _status_decision(1, 9, "not_approved"),
            _bad_audit_line(2, 3, "gh_timeout"),
            _status_roles_warning(3, "gh_timeout", 30),
        ),
        0,
        files,
        False,
        None,
    )
    later = audit.AuditTail(
        (
            _status_decision(4, 9, "assigned_other"),
            _bad_audit_line(5, 5, "rate_limited"),
            _bad_audit_line(6, 7, "spawn_error"),
            _status_roles_warning(7, "rate_limited", 99),
        ),
        0,
        files,
        False,
        None,
    )
    tails = iter([first, later, later, later])
    calls: list[int] = []

    def spy(self, **kwargs):
        calls.append(1)
        return next(tails)

    monkeypatch.setattr(audit.AuditLog, "read_tail", spy)
    report = cycle.status_report(
        store,
        audit.AuditLog(tmp_state.state_dir),
        FIXED_NOW + timedelta(seconds=120),
    )
    assert len(calls) == 1  # a consumer that read again would have got `later`
    assert _pending_retry_item(report)["retry_reason"] == "not_approved"
    assert (
        report["cycle_streak"]
        == cycle.cycle_streak(first.lines, files_read=files).as_json()
    )
    assert report["cycle_streak"]["count"] == 1
    assert report["cycle_streak"]["last_bad_reason"] == "gh_timeout"
    assert report["approver_roles_warning"] == {
        "role_read_kind": "gh_timeout",
        "wait_s": 30,
    }


def test_status_report_keeps_the_streak_retry_reason_and_roles_warning_values(
    tmp_state, gh_world, gate_open
):
    world = gh_world()
    _seed_status_unknown(tmp_state, world, 9)
    store = _status_store(tmp_state)
    log = audit.AuditLog(tmp_state.state_dir)
    for line in (
        audit.cycle_line(  # a dry-run cycle line, oldest
            ts="2026-11-07T12:00:00Z",
            host="test-host",
            login="owner-login",
            cycle_id=f"{0:032x}",
            dry_run=True,
            exit_code=0,
            reason="cycle_complete",
            gh_calls=1,
            duration_ms=1,
        ),
        _bad_audit_line(1, 3, "gh_timeout"),
        _status_decision(2, 9, "not_approved"),
        _status_roles_warning(3, "rate_limited", 120),  # settled by the next cycle line
        _bad_audit_line(4, 5, "rate_limited"),
        _status_decision(5, 9, "assigned_other", dry_run=True),  # a dry-run skip
        _bad_audit_line(6, 7, "spawn_error"),
        _status_roles_warning(7, "gh_timeout"),  # pending: no cycle line follows
    ):
        log.append(line)
    report = cycle.status_report(store, log, FIXED_NOW + timedelta(seconds=120))
    assert report["cycle_streak"] == {
        "count": 3,
        "alert": True,
        "last_bad_reason": "spawn_error",
        "window_complete": True,
        "skipped_lines": 0,
        "unknown_exits": 0,
        "evidence": "complete",
    }
    # the newest skip of the issue wins, and a dry-run skip still counts for it
    assert _pending_retry_item(report)["retry_reason"] == "assigned_other"
    assert report["approver_roles_warning"] == {
        "role_read_kind": "gh_timeout",
        "wait_s": None,
    }


def test_status_report_ignores_a_list_or_dict_reason_for_a_pending_retry(
    tmp_state, gh_world, gate_open
):
    world = gh_world()
    _seed_status_unknown(tmp_state, world, 9)
    store = _status_store(tmp_state)
    log = audit.AuditLog(tmp_state.state_dir)
    log.append(dict(_status_decision(1, 9, "not_approved"), reason=["x"]))
    log.append(dict(_status_decision(2, 9, "not_approved"), reason={"a": 1}))
    report = cycle.status_report(store, log, FIXED_NOW + timedelta(seconds=120))
    assert _pending_retry_item(report)["retry_reason"] is None


# ------------------------------------------------------------------------------
# Issue 1105, Task 6: the pure reducers behind ``last_discovery`` and ``skip_counts``.
# They take hand-built ``audit.AuditTail`` values (no files), except the one case
# that appends a raw line through ``AuditLog`` to register a synthetic reason.
# ------------------------------------------------------------------------------

_FILES = ("audit.jsonl",)


def _reducer_tail(
    *lines: dict,
    skipped: int = 0,
    files_read: tuple[str, ...] = _FILES,
    exhausted: bool = False,
    read_error: str | None = None,
    torn: bool = False,
) -> audit.AuditTail:
    return audit.AuditTail(
        tuple(lines), skipped, files_read, exhausted, read_error, torn
    )


def _status_cycle(
    i: int,
    exit_code: int = 0,
    reason: str = "cycle_complete",
    count: int | None = None,
    *,
    dry_run: bool = False,
    **override,
) -> dict:
    line = audit.cycle_line(
        ts="2026-11-07T12:00:00Z",
        host="test-host",
        login="owner-login",
        cycle_id=f"{i:032x}",
        dry_run=dry_run,
        exit_code=exit_code,
        reason=reason,
        gh_calls=1,
        duration_ms=1,
        discovery_count=count,
    )
    return dict(line, **override)


def _truncated(i: int, **override) -> dict:
    """A newer cycle line with no discovery count (exit 4, ``truncated``)."""
    return _status_cycle(i, 4, "truncated", **override)


def _dec(**override) -> dict:
    """A valid decision line of issue 7 (reason ``not_approved``) with overrides."""
    return dict(_status_decision(1, 7, "not_approved"), **override)


@pytest.mark.parametrize(
    ("tail", "ignored", "expected"),
    [
        pytest.param(
            _reducer_tail(files_read=(), read_error="audit_unreadable"),
            0,
            "error",
            id="error-with-no-data",
        ),
        pytest.param(
            _reducer_tail(_status_cycle(1, count=5), read_error="audit_unreadable"),
            0,
            "error",
            id="error-after-data",
        ),
        pytest.param(_reducer_tail(files_read=()), 0, "missing", id="missing"),
        pytest.param(_reducer_tail(torn=True), 0, "partial", id="torn-ending"),
        pytest.param(_reducer_tail(), 1, "partial", id="one-ignored-line"),
        pytest.param(_reducer_tail(exhausted=True), 0, "limited", id="budget-cut"),
        pytest.param(_reducer_tail(), 0, "complete", id="complete"),
        pytest.param(
            _reducer_tail(skipped=2, exhausted=True),
            2,
            "partial",
            id="damage-plus-a-cut-is-partial",
        ),
        pytest.param(
            _reducer_tail(torn=True, exhausted=True), 0, "partial", id="torn-plus-a-cut"
        ),
        pytest.param(
            _reducer_tail(files_read=(), read_error="audit_unreadable", torn=True),
            3,
            "error",
            id="error-beats-everything",
        ),
        pytest.param(
            _reducer_tail(files_read=(), torn=True),
            3,
            "missing",
            id="missing-beats-partial",
        ),
    ],
)
def test_tail_evidence_gives_the_first_matching_token(tail, ignored, expected):
    assert cycle._tail_evidence(tail, ignored) == expected


def test_an_error_after_data_keeps_the_numbers_read_and_tags_them_error():
    tail = _reducer_tail(
        _status_cycle(1, count=90),
        _status_decision(2, 7, "not_approved"),
        read_error="audit_unreadable",
    )
    discovery, skips = cycle._tail_facts(tail)
    assert discovery == {
        "count": 90,
        "sample": "latest",
        "warning": True,
        "evidence": "error",
    }
    assert skips == {
        "by_reason": {"not_approved": 1},
        "evidence": "error",
        "ignored_lines": 0,
    }


def test_the_streak_can_be_complete_while_the_tail_evidence_is_limited():
    tail = _reducer_tail(
        _bad_audit_line(1, 3, "gh_timeout"),
        _bad_audit_line(2, 5, "rate_limited"),
        _bad_audit_line(3, 7, "spawn_error"),
        exhausted=True,
    )
    assert cycle._streak_for(tail).as_json()["evidence"] == "complete"
    assert cycle._tail_evidence(tail, 0) == "limited"


def _sample(count, sample, rejected=0):
    return (count, sample, rejected)


@pytest.mark.parametrize(
    ("lines", "expected"),
    [
        pytest.param((), _sample(None, "unknown"), id="no-line-at-all"),
        pytest.param((_status_cycle(1),), _sample(None, "unknown"), id="no-count"),
        pytest.param(
            (_status_cycle(1, count=0),), _sample(0, "latest"), id="explicit-zero"
        ),
        pytest.param((_status_cycle(1, count=79),), _sample(79, "latest"), id="79"),
        pytest.param((_status_cycle(1, count=80),), _sample(80, "latest"), id="80"),
        pytest.param(
            (_status_cycle(1, count=95),), _sample(95, "latest"), id="above-80"
        ),
        pytest.param(
            (_status_cycle(1, count=80), _status_cycle(2, count=79)),
            _sample(79, "latest"),
            id="80-then-79",
        ),
        pytest.param(
            (_status_cycle(1, count=80), _status_cycle(2, count=0)),
            _sample(0, "latest"),
            id="80-then-0",
        ),
        pytest.param(
            (_truncated(1),), _sample(None, "unknown"), id="truncated-no-earlier-sample"
        ),
        pytest.param(
            (_status_cycle(1, count=85), _truncated(2)),
            _sample(85, "previous"),
            id="truncated-after-a-sample",
        ),
        pytest.param(
            (_status_cycle(1, count=85), _status_cycle(2, discovery_count=True)),
            _sample(85, "previous", 1),
            id="newer-bool-count",
        ),
        pytest.param(
            (_status_cycle(1, count=85), _status_cycle(2, discovery_count="85")),
            _sample(85, "previous", 1),
            id="newer-string-count",
        ),
        pytest.param(
            (_status_cycle(1, count=85), _status_cycle(2, discovery_count=-1)),
            _sample(85, "previous", 1),
            id="newer-negative-count",
        ),
        pytest.param(
            (_status_cycle(1, count=85), _status_cycle(2, discovery_count=[85])),
            _sample(85, "previous", 1),
            id="newer-list-count",
        ),
        pytest.param(
            (_status_cycle(1, count=85), _truncated(2, exit="4")),
            _sample(85, "latest", 1),
            id="newer-cycle-with-a-string-exit",
        ),
        pytest.param(
            (_truncated(1, exit="4"), _status_cycle(2, count=85)),
            _sample(85, "latest", 1),
            id="malformed-cycle-line-older-than-the-sample",
        ),
        pytest.param(
            (_status_cycle(1, count=85), _status_cycle(2, discovery_count=None)),
            _sample(85, "previous"),
            id="present-null-count",
        ),
        pytest.param(
            (_status_cycle(1, count=90, dry_run=True),),
            _sample(None, "unknown"),
            id="dry-run-cycles-only",
        ),
        pytest.param(
            (_status_cycle(1, count=85), _status_cycle(2, count=99, dry_run=True)),
            _sample(85, "latest"),
            id="newer-dry-run-cycle",
        ),
        pytest.param(
            (
                audit.warning_line(
                    ts="2026-11-07T12:00:00Z",
                    host="test-host",
                    login="owner-login",
                    cycle_id=f"{1:032x}",
                    dry_run=False,
                    reason="discovery_count",
                    discovery_count=85,
                ),
            ),
            _sample(None, "unknown"),
            id="warning-line-only",
        ),
        pytest.param(
            (
                _status_cycle(1, count=70, ts="2026-11-07T13:00:00Z"),
                _status_cycle(2, count=85, ts="2026-11-07T11:00:00Z"),
            ),
            _sample(85, "latest"),
            id="reversed-timestamps-physical-order-wins",
        ),
    ],
)
def test_discovery_sample_follows_the_rules_of_the_design(lines, expected):
    assert cycle._discovery_sample(_reducer_tail(*lines)) == expected


@pytest.mark.parametrize(
    ("lines", "warning"),
    [
        pytest.param((_status_cycle(1, count=79),), False, id="79-is-below"),
        pytest.param((_status_cycle(1, count=80),), True, id="80-is-at-the-threshold"),
        pytest.param((_status_cycle(1, count=95),), True, id="above-the-threshold"),
        pytest.param(
            (_status_cycle(1, count=80), _status_cycle(2, count=70)),
            False,
            id="the-warning-clears-with-the-displayed-count",
        ),
        pytest.param((_status_cycle(1, count=0),), False, id="zero-is-no-warning"),
        pytest.param(
            (_status_cycle(1, count=85), _truncated(2)),
            True,
            id="a-previous-sample-keeps-its-warning",
        ),
        pytest.param((_status_cycle(1),), None, id="no-sample-gives-no-verdict"),
    ],
)
def test_the_warning_follows_the_displayed_count_at_the_threshold(lines, warning):
    discovery, _ = cycle._tail_facts(_reducer_tail(*lines))
    assert cycle.DISCOVERY_WARN == 80
    assert discovery["warning"] is warning


@pytest.mark.parametrize(
    ("line", "counts", "rejected"),
    [
        pytest.param(_status_cycle(1), {}, 0, id="rule1-cycle-line"),
        pytest.param(
            audit.warning_line(
                ts="2026-11-07T12:00:00Z",
                host="test-host",
                login="owner-login",
                cycle_id=f"{1:032x}",
                dry_run=False,
                reason="clock_skew",
            ),
            {},
            0,
            id="rule1-warning-line",
        ),
        pytest.param(_dec(dry_run="yes"), {}, 1, id="rule2-dry-run-a-string"),
        pytest.param(_dec(dry_run=1), {}, 1, id="rule2-dry-run-an-int"),
        pytest.param(_dec(dry_run=True), {}, 0, id="rule3-dry-run-is-ignored"),
        pytest.param(_dec(issue=0), {}, 1, id="rule4-issue-0"),
        pytest.param(_dec(issue=-5), {}, 1, id="rule4-negative-issue"),
        pytest.param(
            _dec(issue=predicates.MAX_ISSUE_NUMBER + 1),
            {},
            1,
            id="rule4-issue-above-the-maximum",
        ),
        pytest.param(_dec(issue=True), {}, 1, id="rule4-issue-a-bool"),
        pytest.param(_dec(issue="7"), {}, 1, id="rule4-issue-a-string"),
        pytest.param(_dec(issue=1), {"not_approved": 1}, 0, id="rule4-smallest-issue"),
        pytest.param(
            _dec(issue=predicates.MAX_ISSUE_NUMBER),
            {"not_approved": 1},
            0,
            id="rule4-largest-issue",
        ),
        pytest.param(_dec(reason=["x"]), {}, 1, id="rule5-list-reason"),
        pytest.param(_dec(reason={"a": 1}), {}, 1, id="rule5-dict-reason"),
        pytest.param(_dec(reason=5), {}, 1, id="rule5-int-reason"),
        pytest.param(_dec(reason="not_in_the_table"), {}, 1, id="rule5-unknown-reason"),
        pytest.param(_dec(), {"not_approved": 1}, 0, id="rule6-skip-reason-counted"),
        pytest.param(_dec(reason="launch_unknown"), {}, 0, id="rule6-entry-kind"),
        pytest.param(
            _dec(reason="operator_reset"), {}, 0, id="rule6-skip-warning-kind-excluded"
        ),
    ],
)
def test_skip_counts_follows_one_row_per_rule_of_the_ladder(line, counts, rejected):
    assert cycle._skip_counts(_reducer_tail(line)) == (counts, rejected)


def test_skip_counts_gives_two_and_one_in_reason_order():
    tail = _reducer_tail(
        _status_decision(1, 11, "not_approved"),
        _status_decision(2, 12, "not_approved"),
        _status_decision(3, 13, "assigned_other"),
    )
    counts, rejected = cycle._skip_counts(tail)
    assert counts == {"assigned_other": 1, "not_approved": 2}
    assert list(counts) == ["assigned_other", "not_approved"]  # ordered by reason name
    assert rejected == 0


def test_skip_counts_counts_occurrences_whatever_the_cycle_exit_code():
    tail = _reducer_tail(
        _status_decision(1, 11, "not_approved"),
        _status_cycle(2, 0, "cycle_complete"),  # the same issue, three cycles
        _status_decision(3, 11, "not_approved"),
        _status_cycle(4, 4, "truncated"),
        _status_decision(5, 11, "not_approved"),
        _status_cycle(6, 3, "gh_timeout"),
        _status_decision(7, 12, "assigned_other"),  # a cycle in progress: no line after
    )
    assert cycle._skip_counts(tail) == (
        {"assigned_other": 1, "not_approved": 3},
        0,
    )


def test_every_reason_the_table_marks_skip_is_counted_without_naming_any():
    skip_reasons = {r for r, (k, _) in audit.REASON_TABLE.items() if k == "skip"}
    assert skip_reasons  # the live table has skip reasons
    tail = _reducer_tail(*(_dec(reason=r) for r in sorted(skip_reasons)))
    counts, rejected = cycle._skip_counts(tail)
    assert counts == {r: 1 for r in sorted(skip_reasons)}
    assert rejected == 0


def test_a_new_skip_reason_is_counted_with_no_edit_to_code_or_tests(
    tmp_state, monkeypatch
):
    monkeypatch.setitem(audit.REASON_TABLE, "zz_new_skip", ("skip", 0))
    log = audit.AuditLog(tmp_state.state_dir)
    log.append(_dec(reason="zz_new_skip"))
    assert cycle._skip_counts(log.read_tail()) == ({"zz_new_skip": 1}, 0)


def test_a_new_reason_of_another_kind_is_not_counted(tmp_state, monkeypatch):
    monkeypatch.setitem(audit.REASON_TABLE, "zz_new_entry", ("entry", 0))
    log = audit.AuditLog(tmp_state.state_dir)
    log.append(_dec(reason="zz_new_entry"))
    assert cycle._skip_counts(log.read_tail()) == ({}, 0)


def test_ignored_lines_add_the_reader_damage_and_both_rejection_counts():
    tail = _reducer_tail(
        _status_cycle(1, count=85),
        _truncated(2, exit="x"),  # a rejected cycle line
        _dec(dry_run="no"),  # a rejected decision line
        _dec(reason=["x"]),  # a second rejected decision line
        _status_decision(5, 7, "not_approved"),  # counted
        skipped=2,  # damaged lines the reader counted
    )
    discovery, skips = cycle._tail_facts(tail)
    assert discovery == {
        "count": 85,
        "sample": "latest",
        "warning": True,
        "evidence": "partial",
    }
    assert skips == {
        "by_reason": {"not_approved": 1},
        "evidence": "partial",
        "ignored_lines": 5,
    }


def test_decisions_only_gives_a_breakdown_and_no_discovery_sample():
    discovery, skips = cycle._tail_facts(
        _reducer_tail(_status_decision(1, 11, "not_approved"))
    )
    assert discovery == {
        "count": None,
        "sample": "unknown",
        "warning": None,
        "evidence": "complete",
    }
    assert skips == {
        "by_reason": {"not_approved": 1},
        "evidence": "complete",
        "ignored_lines": 0,
    }


def test_a_file_read_with_no_decision_gives_an_empty_object_not_null():
    discovery, skips = cycle._tail_facts(_reducer_tail(_status_cycle(1)))
    assert skips == {"by_reason": {}, "evidence": "complete", "ignored_lines": 0}
    assert discovery["count"] is None and discovery["sample"] == "unknown"


def test_no_file_read_gives_null_values_never_a_zero():
    discovery, skips = cycle._tail_facts(_reducer_tail(files_read=()))
    assert discovery == {
        "count": None,
        "sample": "unknown",
        "warning": None,
        "evidence": "missing",
    }
    assert skips == {"by_reason": None, "evidence": "missing", "ignored_lines": 0}


# ------------------------------------------------------------------------------
# Issue 1105, Task 10: ``status_report`` over real audit files in the state dir.
# Every case asserts both objects exactly, evidence included.
# ------------------------------------------------------------------------------

_BREAKDOWN_2_AND_1 = {"assigned_other": 1, "not_approved": 2}


def _skip_lines(first: int = 1) -> list[dict]:
    """Two ``not_approved`` decisions (issues 11 and 12), one ``assigned_other`` (13)."""
    return [
        _status_decision(first, 11, "not_approved"),
        _status_decision(first + 1, 12, "not_approved"),
        _status_decision(first + 2, 13, "assigned_other"),
    ]


def _write_audit(path: Path, *lines: dict, raw: bytes = b"") -> None:
    path.write_bytes(b"".join(audit._encode(line) for line in lines) + raw)


def _write_sized_audit(path: Path, size: int, *tail_lines: dict) -> None:
    """``audit.jsonl`` of exactly ``size`` bytes: whole cycle lines with no count, then
    ``tail_lines`` last. One filler line carries a longer ``host`` to take the remainder."""
    tail = b"".join(audit._encode(line) for line in tail_lines)
    base = len(audit._encode(_status_cycle(1)))
    whole, extra = divmod(size - len(tail), base)
    lines = [_status_cycle(i) for i in range(1, whole)]
    lines.append(_status_cycle(whole, host="h" * (len("test-host") + extra)))
    _write_audit(path, *lines)
    with open(path, "ab") as handle:
        handle.write(tail)
    assert path.stat().st_size == size


def _status_of(tmp_state, log) -> dict:
    store = _status_store(tmp_state)
    return cycle.status_report(store, log, FIXED_NOW + timedelta(seconds=120))


@pytest.mark.parametrize(
    "extra",
    [
        pytest.param(4096, id="larger-than-the-budget"),
        pytest.param(0, id="exactly-the-budget"),
    ],
)
def test_a_budget_limited_tail_is_limited_not_complete(tmp_state, extra):
    path = tmp_state.state_dir / "audit.jsonl"
    # Complete newline-terminated JSON object lines, so torn is false and nothing is ignored.
    _write_sized_audit(
        path,
        audit.STATUS_TAIL_BYTES + extra,
        *_skip_lines(),
        _status_cycle(9, 0, "cycle_complete", count=85),
    )
    report = _status_of(tmp_state, audit.AuditLog(tmp_state.state_dir))
    assert report["last_discovery"] == {
        "count": 85,
        "sample": "latest",
        "warning": True,
        "evidence": "limited",
    }
    assert report["skip_counts"] == {
        "by_reason": _BREAKDOWN_2_AND_1,
        "evidence": "limited",
        "ignored_lines": 0,
    }


def test_a_sample_in_the_older_file_is_previous_after_a_newer_cycle_without_a_count(
    tmp_state,
):
    older = tmp_state.state_dir / "audit.jsonl.1"
    _write_audit(
        older,
        _status_decision(1, 11, "not_approved"),
        _status_decision(2, 12, "not_approved"),
        _status_cycle(3, 0, "cycle_complete", count=85),
    )
    _write_audit(
        tmp_state.state_dir / "audit.jsonl",
        _status_decision(4, 13, "assigned_other"),
        _status_cycle(5, 4, "truncated"),
    )
    report = _status_of(tmp_state, audit.AuditLog(tmp_state.state_dir))
    assert report["last_discovery"] == {
        "count": 85,
        "sample": "previous",  # never shown as a new count
        "warning": True,
        "evidence": "complete",
    }
    assert report["skip_counts"] == {
        "by_reason": _BREAKDOWN_2_AND_1,
        "evidence": "complete",
        "ignored_lines": 0,
    }


def test_a_torn_current_ending_gives_partial_and_an_empty_object_is_never_complete(
    tmp_state,
):
    _write_audit(
        tmp_state.state_dir / "audit.jsonl",
        _status_cycle(1, 0, "cycle_complete", count=85),
        raw=audit._encode(_status_cycle(2, 0, "cycle_complete"))[:-7],  # no newline
    )
    report = _status_of(tmp_state, audit.AuditLog(tmp_state.state_dir))
    assert report["last_discovery"] == {
        "count": 85,
        "sample": "latest",
        "warning": True,
        "evidence": "partial",
    }
    assert report["skip_counts"] == {
        "by_reason": {},  # a verified-looking zero is qualified, never complete
        "evidence": "partial",
        "ignored_lines": 0,
    }


def test_a_failure_to_open_the_older_file_gives_error_with_the_numbers_read(
    tmp_state, monkeypatch
):
    current = tmp_state.state_dir / "audit.jsonl"
    _write_audit(
        current,
        *_skip_lines(),
        _status_cycle(9, 0, "cycle_complete", count=85),
    )
    _write_audit(tmp_state.state_dir / "audit.jsonl.1", _status_cycle(0))

    def fake_open(path, mode="r", *args, **kwargs):
        if Path(path).name == "audit.jsonl.1":
            raise PermissionError("denied")
        return open(path, mode, *args, **kwargs)

    monkeypatch.setattr(audit, "open", fake_open, raising=False)
    report = _status_of(tmp_state, audit.AuditLog(tmp_state.state_dir))
    assert report["last_discovery"] == {
        "count": 85,
        "sample": "latest",
        "warning": True,
        "evidence": "error",
    }
    assert report["skip_counts"] == {
        "by_reason": _BREAKDOWN_2_AND_1,
        "evidence": "error",
        "ignored_lines": 0,
    }


def test_a_decision_only_file_gives_a_breakdown_and_an_unknown_discovery(tmp_state):
    _write_audit(tmp_state.state_dir / "audit.jsonl", *_skip_lines())
    report = _status_of(tmp_state, audit.AuditLog(tmp_state.state_dir))
    assert report["last_discovery"] == {
        "count": None,
        "sample": "unknown",
        "warning": None,
        "evidence": "complete",
    }
    assert report["skip_counts"] == {
        "by_reason": _BREAKDOWN_2_AND_1,
        "evidence": "complete",
        "ignored_lines": 0,
    }


def test_the_store_is_read_first_so_a_store_error_wins_over_any_audit_file(
    tmp_path, tmp_state
):
    _write_audit(tmp_state.state_dir / "audit.jsonl", *_skip_lines())
    with pytest.raises(record.StoreError):
        cycle.status_report(
            record.FileStore(tmp_path / "no-store"),
            audit.AuditLog(tmp_state.state_dir),
            FIXED_NOW,
        )


# ==============================================================================
# Issue 819, Task 9: the W11 recovery pass and the replay (source 4.2 to 4.7)
#
# ``launch.AUTO_RETRY_ALLOWED`` is False in the source. Every case that exercises the
# pass opens the gate with ``monkeypatch`` (the ``gate_open`` fixture); the one case
# that leaves it closed is ``test_retry_gate_closed_is_today``. No case starts Orca:
# the launcher is ``FakeLauncher`` (or ``OrcaLauncher`` over a scripted ``FakeRunner``).
# ==============================================================================


def _op(n: int = 9) -> str:
    """An operation id in Orca's (unverified) format, made ten minutes before the cycle."""
    return orca_id_at(CYCLE_NOW - timedelta(minutes=10), n)


_OP = _op(9)


def _rprompt(n: int = 9) -> str:
    return f"/sc:issue --claim {n} --pipeline none --stage research"


@pytest.fixture
def gate_open(monkeypatch):
    monkeypatch.setattr(cycle.launch, "AUTO_RETRY_ALLOWED", True)


def _lost(n: int = 9) -> LaunchOutcome:
    """A first launch whose reply was lost but whose id is known."""
    return LaunchOutcome("unknown", _op(n), "timeout")


def _replied(kind: str = "launched", detail: str = "ok") -> RetryOutcome:
    return RetryOutcome(kind, detail)  # type: ignore[arg-type]


def _seed_unknown(
    tmp_state, world, n: int = 9, *, prompt: object = "auto", op: object = "auto"
):
    """An ``unknown`` entry written ten minutes ago that the pass may replay."""
    ctx = record.PendingContext(
        approver_id=APPROVER_ID,
        approval_event_id=_APPROVAL_ID,
        approved_at=T_APPROVED,
        launch_cwd=str(world.config.worktree),
        launch_login=OWN_LOGIN,
        launch_account_id=OWN_ID,
        launch_prompt=_rprompt(n) if prompt == "auto" else prompt,  # type: ignore[arg-type]
    )
    doc = record.mark_pending(tmp_state.load(), n, ctx, _PENDING_AT)
    doc = record.mark_unknown(
        doc,
        n,
        _op(n) if op == "auto" else op,  # type: ignore[arg-type]
        _PENDING_AT,
    )
    tmp_state.save(doc)
    return doc.entries[n]


def _again(tmp_path, tmp_state, world, launcher, seconds: float = 300):
    """Move the clock on, then run one more real cycle."""
    world.clock.advance(seconds)
    return _run(tmp_path, tmp_state, world, launcher=launcher)


def test_retry_gate_closed_is_today(tmp_path, tmp_state, gh_world):
    """FR-10: the shipped gate is False, so an eligible ``unknown`` entry is left alone."""
    assert cycle.launch.AUTO_RETRY_ALLOWED is False
    world = gh_world()
    world.issue(9)
    seeded = _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert _trace(world) == ["user", "origin", "discover", "comments:9"]
    assert launcher.calls == [] and launcher.retry_calls == []
    assert _entry(tmp_state, 9) == seeded


def test_retry_first_lost_then_retry_launched(tmp_path, tmp_state, gh_world, gate_open):
    world = gh_world()
    world.issue(9)
    launcher = FakeLauncher([_lost()], retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)  # a real first launch
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launch_unknown")]
    first = _entry(tmp_state, 9)
    # The entry keeps the id the watcher made and sent, not the one the lost
    # outcome carried (``_OP``), and the replay below uses that saved id.
    (saved,) = launcher.operation_ids
    assert saved == orca_id_at(CYCLE_NOW, 1) and saved != _OP
    assert (first.state, first.operation_id, first.launches) == ("unknown", saved, 1)
    assert first.launch_prompt == _rprompt(9) and first.retry_at is None

    res, _ = _again(tmp_path, tmp_state, world, launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]
    assert (res.exit_code, res.launched_issue, res.attempted_issue) == (0, 9, None)
    worktree = str(world.config.worktree)
    assert launcher.retry_calls == [
        (ORCA_PATH, worktree, _rprompt(9), saved, cycle.LAUNCH_TIMEOUT_S)
    ]
    assert launcher.retry_argvs == [
        cycle.launch.retry_argv(ORCA_PATH, worktree, _rprompt(9), saved)
    ]
    assert len(launcher.calls) == 1  # the replay is not a fresh launch
    now = world.clock.now()
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.last_reason) == ("launched", "retry_launched")
    assert (entry.operation_id, entry.launches) == (saved, 1)
    assert (entry.retry_at, entry.updated_at) == (now, now)
    assert entry.lease_expires_at == now + record.LEASE
    assert entry.pending_at == first.pending_at


def test_retry_also_lost(tmp_path, tmp_state, gh_world, gate_open):
    world = gh_world()
    world.issue(9)
    seeded = _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied("unknown", "timeout")])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_unknown")]
    assert (res.exit_code, res.reason) == (7, "retry_unknown")
    assert (res.attempted_issue, res.launched_issue) == (9, None)
    assert _entry(tmp_state, 9) == replace(
        seeded, retry_at=world.clock.now(), last_reason="retry_unknown"
    )
    after = _entry(tmp_state, 9)
    res, _ = _again(tmp_path, tmp_state, world, launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert len(launcher.retry_calls) == 1  # the allowance is spent
    assert _entry(tmp_state, 9) == after


def test_retry_refused_unknown_id(tmp_path, tmp_state, gh_world, gate_open):
    """A refusal (Orca does not know the id) is recorded and never retried again."""
    world = gh_world()
    world.issue(9)
    seeded = _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied("refused", "refused")])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_refused")]
    assert (res.exit_code, res.reason, res.attempted_issue) == (7, "retry_refused", 9)
    entry = _entry(tmp_state, 9)
    assert entry == replace(
        seeded, retry_at=world.clock.now(), last_reason="retry_refused"
    )
    assert (entry.state, entry.operation_id, entry.launches) == ("unknown", _OP, 1)
    _again(tmp_path, tmp_state, world, launcher)
    assert len(launcher.retry_calls) == 1


@pytest.mark.parametrize(
    ("outcome", "reason", "state"),
    [
        (_replied("launched", "ok"), "retry_launched", "launched"),
        (_replied("unknown", "timeout"), "retry_unknown", "unknown"),
        (_replied("unknown", "non_json"), "retry_unknown", "unknown"),
        (_replied("refused", "refused"), "retry_refused", "unknown"),
        (
            _replied("protocol_fault", "error_envelope"),
            "retry_protocol_fault",
            "unknown",
        ),
        (_replied("protocol_fault", "id_mismatch"), "retry_protocol_fault", "unknown"),
        (_replied("spawn_error", "spawn_error"), "retry_spawn_error", "unknown"),
    ],
)
def test_retry_outcome_reasons_and_exit_codes(
    tmp_path, tmp_state, gh_world, gate_open, outcome, reason, state
):
    world = gh_world()
    world.issue(9)
    _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[outcome])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
    assert res.exit_code == (0 if reason == "retry_launched" else 7)
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.last_reason) == (state, reason)


def test_retry_skipped_marker_present(tmp_path, tmp_state, gh_world, gate_open):
    """FR-6: a claim marker means the session ran: T-10, no replay, nothing spent."""
    world = gh_world()
    seeded = _seed_unknown(tmp_state, world)
    world.issue(9, listed=0, markers=[_mark(seeded.pending_at + timedelta(seconds=30))])
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.retry_at) == ("claimed", None)
    assert launcher.retry_calls == [] and launcher.calls == []
    assert not _probed(world) and "reread" not in _reads(world, 9)


@pytest.mark.parametrize(
    "outcome",
    [
        _replied("launched", "ok"),
        _replied("unknown", "timeout"),
        _replied("refused", "refused"),
        _replied("protocol_fault", "error_envelope"),
        _replied("spawn_error", "spawn_error"),
    ],
)
def test_retry_never_reaches_failed_state(
    tmp_path, tmp_state, gh_world, gate_open, outcome
):
    """No reply reaches ``failed``, ``abandoned`` or a fresh ``pending`` (T-4)."""
    world = gh_world()
    world.issue(9)
    seeded = _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[outcome])
    for _ in range(4):
        _run(tmp_path, tmp_state, world, launcher=launcher)
        world.clock.advance(300)
        entry = _entry(tmp_state, 9)
        assert entry.state in ("unknown", "launched")
        assert (entry.attempts, entry.launches) == (0, 1)
        assert (entry.pending_at, entry.consumed_at) == (
            seeded.pending_at,
            seeded.consumed_at,
        )
        assert entry.operation_id == _OP
    assert len(launcher.retry_calls) == 1 and launcher.calls == []


def test_marker_read_failure_defers_unspent(tmp_path, tmp_state, gh_world, gate_open):
    """An unreadable marker defers that entry only; the pass goes on to the next."""
    world = gh_world()
    world.issue(9)
    world.issue(10)
    nine = _seed_unknown(tmp_state, world, 9)
    _seed_unknown(tmp_state, world, 10)
    world.fail("comments", "timeout", n=9)
    launcher = FakeLauncher(retry_outcomes=[_replied(), _replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [
        (9, "marker_unreadable"),
        (10, "retry_launched"),
    ]
    assert _entry(tmp_state, 9) == nine  # no write, the allowance is not spent
    assert _reads(world, 9) == ["comments"]
    assert [c[2:4] for c in launcher.retry_calls] == [(_rprompt(10), _op(10))]
    res, _ = _again(tmp_path, tmp_state, world, launcher)  # the read works now
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]
    assert len(launcher.retry_calls) == 2


def test_one_replay_halts_all_dispatch(tmp_path, tmp_state, gh_world, gate_open):
    """A replay uses the launch slot: no fresh launch and no second revalidation."""
    world = gh_world()
    world.issue(9)
    world.issue(10)  # a fresh, fully eligible issue
    world.issue(11)
    _seed_unknown(tmp_state, world, 9)
    eleven = _seed_unknown(tmp_state, world, 11)
    launcher = FakeLauncher(retry_outcomes=[_replied(), _replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]
    assert res.launched_issue == 9
    assert launcher.calls == []
    assert len(launcher.retry_calls) == 1
    assert _reads(world, 10) == [] and _reads(world, 11) == []
    assert _entry(tmp_state, 10) is None
    assert _entry(tmp_state, 11) == eleven  # waits for the next cycle (D-2)
    res, _ = _again(tmp_path, tmp_state, world, launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(11, "retry_launched")]


def test_returned_recovery_text_is_never_executed(
    tmp_path, tmp_state, gh_world, gate_open
):
    """FR-12: ``recoveryCommand``, ``nextSteps`` and ``launchRequest`` are only text."""
    world = gh_world()
    world.issue(9)
    _seed_unknown(tmp_state, world)
    worktree = world.config.worktree
    argv = tuple(cycle.launch.retry_argv(ORCA_PATH, worktree, _rprompt(9), _OP))
    other = orca_id_at(CYCLE_NOW - timedelta(minutes=10), 0xFFFF)
    reply = {
        "ok": False,
        "error": {"code": "operation_unknown", "message": "no such launch"},
        "recoveryCommand": "touch /tmp/iw-pwned",
        "nextSteps": [f"{ORCA_PATH} agent launch --retry-launch {other}", "rm -rf /"],
        "launchRequest": {"argv": [ORCA_PATH, "agent", "launch", "--prompt", "x"]},
    }
    # The launcher has its own runner: the replay's 120 s timeout is not a gh timeout.
    orca = FakeRunner({argv: command_result(stdout=json.dumps(reply), returncode=1)})
    res, _ = _run(tmp_path, tmp_state, world, launcher=cycle.launch.OrcaLauncher(orca))
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_refused")]
    assert orca.calls == [(argv, str(worktree))]  # the one stored-values argv, once
    assert orca.unexpected == []
    flat = " ".join(" ".join(a) for a, _ in [*world.runner.calls, *orca.calls])
    assert "pwned" not in flat and other not in flat and "rm -rf" not in flat


# -- probe cases -----------------------------------------------------------------


def test_a_stale_prompt_slot_gives_no_replay(tmp_path, tmp_state, gh_world, gate_open):
    """The entry has no bound prompt: ``launch-prompts.json`` is not a replay source."""
    world = gh_world()
    world.issue(9)
    seeded = _seed_unknown(tmp_state, world, prompt=None)
    cycle._remember_prompt(tmp_state.state_dir, 9, _rprompt(9))  # a valid kept prompt
    assert record.retry_due(seeded, world.clock.now()) == "retry_no_prompt"
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert launcher.retry_calls == [] and not _probed(world)
    assert "reread" not in _reads(world, 9)
    assert _entry(tmp_state, 9) == seeded


def test_stage_drift_after_approval_closes_the_allowance(
    tmp_path, tmp_state, gh_world, gate_open
):
    """The Status moved to Spec after the research launch: ``retry_stage_changed``."""
    world = gh_world()
    world.issue(9, items=[{"status": "Spec", "pipeline": None}], listed=0)
    seeded = _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_stage_changed")]
    assert res.exit_code == 0
    assert _entry(tmp_state, 9) == replace(
        seeded, retry_at=world.clock.now(), last_reason="retry_not_attempted"
    )
    assert launcher.retry_calls == []
    assert _trace(world).count("origin") == 1  # the origin gate was never reached
    _again(tmp_path, tmp_state, world, launcher)
    assert launcher.retry_calls == []  # closed for good


_AFTER_APPROVAL = T_APPROVED + timedelta(minutes=5)


@pytest.mark.parametrize(
    "edits",
    [
        {"edited_at": _AFTER_APPROVAL},
        {
            "comments": [
                {
                    "id": 5,
                    "author": "other-user",
                    "created_at": _AFTER_APPROVAL,
                    "edited_at": None,
                }
            ]
        },
    ],
    ids=["body_edited", "foreign_comment"],
)
def test_edit_after_approval_closes_the_allowance_without_a_replay(
    tmp_path, tmp_state, gh_world, gate_open, edits
):
    """The approval binds the content: a non-approver's edit after it ends the replay."""
    world = gh_world()
    world.issue(9, listed=0, edits=edits)
    seeded = _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "edited_after_approval")]
    assert res.exit_code == 0 and launcher.retry_calls == [] and launcher.calls == []
    assert _entry(tmp_state, 9) == replace(
        seeded, retry_at=world.clock.now(), last_reason="retry_not_attempted"
    )
    assert _trace(world).count("origin") == 1  # the origin gate was never reached
    _again(tmp_path, tmp_state, world, launcher)
    assert launcher.retry_calls == []  # closed for good


@pytest.mark.parametrize("how", ["withdrawn", "replaced"])
def test_approval_changed_after_revalidation_closes_the_allowance_without_a_replay(
    tmp_path, tmp_state, gh_world, gate_open, how
):
    """Step 4 re-validates the approval against its own events read."""
    world = gh_world()
    other = 4242
    approvers = world.config.approvers_file
    approvers.write_text(f"{APPROVER_ID}\n{other}\n", encoding="utf-8")
    approvers.chmod(0o600)
    world.issue(9, listed=0)
    if how == "withdrawn":
        after = _ev(world, approval=None)
    else:
        later = label_event(
            3,
            "labeled",
            world.config.approval_label,
            T_APPROVED + timedelta(minutes=1),
            actor_id=other,
            actor_login=OWN_LOGIN,
        )
        after = [*_ev(world), later]
    seeded = _seed_unknown(tmp_state, world)
    # The 1st events read is the revalidation's, the 2nd is step 4's.
    _on_nth(world, "events", 9, 2, lambda: world.update(9, events=after))
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_not_attempted")]
    assert res.exit_code == 0 and launcher.retry_calls == []
    assert _entry(tmp_state, 9) == replace(
        seeded, retry_at=world.clock.now(), last_reason="retry_not_attempted"
    )


@pytest.mark.parametrize("which", ["trigger_label", "approval_label"])
def test_label_removed_after_revalidation_closes_the_allowance_without_a_replay(
    tmp_path, tmp_state, gh_world, gate_open, which
):
    """A label taken off between the re-read and step 4's events read ends the replay."""
    world = gh_world()
    world.issue(9, listed=0)
    removed = label_event(
        3,
        "unlabeled",
        getattr(world.config, which),
        T_APPROVED + timedelta(minutes=1),
        actor_id=2001,
        actor_login="issue-author",
    )
    after = [*_ev(world), removed]
    seeded = _seed_unknown(tmp_state, world)
    # The 1st events read is the revalidation's, the 2nd is step 4's.
    _on_nth(world, "events", 9, 2, lambda: world.update(9, events=after))
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_not_attempted")]
    assert res.exit_code == 0 and launcher.retry_calls == []
    assert _entry(tmp_state, 9) == replace(
        seeded, retry_at=world.clock.now(), last_reason="retry_not_attempted"
    )


def test_a_label_removed_in_the_same_second_it_was_added_counts_as_removed(
    tmp_path, tmp_state, gh_world, gate_open
):
    """Equal timestamps have no tie order: the removal wins (the safe reading)."""
    world = gh_world()
    world.issue(9, listed=0)
    when = T_APPROVED + timedelta(minutes=1)
    name = world.config.trigger_label
    pair = [
        label_event(3, "unlabeled", name, when, actor_id=2001, actor_login="a"),
        label_event(4, "labeled", name, when, actor_id=2001, actor_login="a"),
    ]
    after = [*_ev(world), *pair]
    seeded = _seed_unknown(tmp_state, world)
    _on_nth(world, "events", 9, 2, lambda: world.update(9, events=after))
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_not_attempted")]
    assert launcher.retry_calls == []
    assert _entry(tmp_state, 9) == replace(
        seeded, retry_at=world.clock.now(), last_reason="retry_not_attempted"
    )


def test_an_edit_made_after_the_origin_gate_still_closes_the_allowance(
    tmp_path, tmp_state, gh_world, gate_open
):
    """Step 7b repeats the edit check right before the durable save and the replay."""
    world = gh_world()
    world.issue(9, listed=0)
    seeded = _seed_unknown(tmp_state, world)
    # The 1st edits read is step 4's, the 2nd is step 7b's.
    _on_nth(
        world,
        "edits",
        9,
        2,
        lambda: world.update(9, edits={"edited_at": _AFTER_APPROVAL}),
    )
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "edited_after_approval")]
    assert launcher.retry_calls == []
    assert _entry(tmp_state, 9) == replace(
        seeded, retry_at=world.clock.now(), last_reason="retry_not_attempted"
    )


def test_own_comment_after_approval_does_not_block_the_replay(
    tmp_path, tmp_state, gh_world, gate_open
):
    """The watcher's own comments (its claim marker) are not an edit by a person."""
    world = gh_world()
    own = {
        "id": 6,
        "author": OWN_LOGIN,
        "created_at": _AFTER_APPROVAL,
        "edited_at": None,
    }
    world.issue(9, listed=0, edits={"comments": [own]})
    _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]
    assert len(launcher.retry_calls) == 1


def test_edits_read_failure_defers_the_replay_unspent(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9, listed=0)
    world.fail("edits", "failed", n=9)
    seeded = _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "edits_unreadable")]
    assert launcher.retry_calls == []
    assert _entry(tmp_state, 9) == seeded  # no write, the allowance is not spent


@pytest.mark.parametrize(
    "spec",
    [
        lambda w: {"reread": {"state": "closed"}},
        lambda w: {"assignees": ["someone-else"]},
        lambda w: {"assignees": []},
        lambda w: {"events": _ev(w, approval=None)},
        lambda w: {"labels": [w.config.trigger_label]},
    ],
    ids=["closed", "assigned_other", "unassigned", "approval_removed", "label_removed"],
)
def test_a_definite_no_closes_the_allowance_without_a_replay(
    tmp_path, tmp_state, gh_world, gate_open, spec
):
    world = gh_world()
    world.issue(9, listed=0)
    world.update(9, **spec(world))
    seeded = _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_not_attempted")]
    assert res.exit_code == 0 and launcher.retry_calls == []
    assert _entry(tmp_state, 9) == replace(
        seeded, retry_at=world.clock.now(), last_reason="retry_not_attempted"
    )
    _again(tmp_path, tmp_state, world, launcher)
    assert launcher.retry_calls == []


def test_two_unknown_entries_first_closed_by_a_definite_no_second_replayed_next_cycle(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9, listed=0, reread={"state": "closed"})
    world.issue(10, listed=0)
    nine = _seed_unknown(tmp_state, world, 9)
    ten = _seed_unknown(tmp_state, world, 10)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_not_attempted")]
    assert launcher.retry_calls == [] and not res.launched_issue
    assert _entry(tmp_state, 9).retry_at == world.clock.now()
    assert _entry(tmp_state, 10) == ten and _reads(world, 10) == []  # D-2
    res, _ = _again(tmp_path, tmp_state, world, launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(10, "retry_launched")]
    assert [c[2:4] for c in launcher.retry_calls] == [(_rprompt(10), _op(10))]
    assert _entry(tmp_state, 9).retry_at is not None and nine.retry_at is None


def test_a_transient_read_defers_with_no_write(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9, listed=0)
    seeded = _seed_unknown(tmp_state, world)
    world.fail("reread", "timeout", n=9)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == []
    assert launcher.retry_calls == [] and _entry(tmp_state, 9) == seeded
    res, _ = _again(tmp_path, tmp_state, world, launcher)  # the read works now
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]


def test_the_ship_gate_defers_a_replay_unspent(
    tmp_path, tmp_state, gh_world, gate_open, monkeypatch
):
    monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", False)
    world = gh_world()
    world.issue(9, listed=0, items=[{"status": "Spec", "pipeline": "Worktree"}])
    prompt = "/sc:issue --claim 9 --pipeline worktree --stage spec"
    seeded = _seed_unknown(tmp_state, world, prompt=prompt)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "level_gated")]
    assert launcher.retry_calls == [] and _entry(tmp_state, 9) == seeded
    monkeypatch.setattr(cycle.launch, "GOVERNED_LEVELS_ALLOWED", True)
    res, _ = _again(tmp_path, tmp_state, world, launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]


def test_a_clock_step_does_not_open_a_second_replay(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9)
    _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied("unknown", "timeout")])
    _run(tmp_path, tmp_state, world, launcher=launcher)
    spent = _entry(tmp_state, 9)
    for step in (-7200, +3600, +90000, -90000):  # back, forward, past 24 h, back
        _again(tmp_path, tmp_state, world, launcher, step)
        assert _entry(tmp_state, 9) == spent
    assert len(launcher.retry_calls) == 1


@pytest.mark.parametrize(
    "op",
    [
        "op-test-0001",
        "1764662400009-" + "G" * 32,
        "1764662400009-" + "a" * 31,
        "x" * 128,
    ],
)
def test_a_malformed_id_never_reaches_orca(
    tmp_path, tmp_state, gh_world, gate_open, op
):
    world = gh_world()
    world.issue(9)
    seeded = _seed_unknown(tmp_state, world, op=op)
    assert record.retry_due(seeded, world.clock.now()) == "retry_id_unusable"
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert launcher.retry_calls == [] and not _probed(world)
    assert _entry(tmp_state, 9) == seeded


def test_a_replay_ends_launched_then_claimed_and_no_rearm_follows(
    tmp_path, tmp_state, gh_world, gate_open
):
    """Source 4.9.3 step 3: lost, replayed, claimed; the old move does not re-arm."""
    world = _world(
        gh_world, markers=[]
    )  # Implement, Worktree; Status move before launch
    _fresh(tmp_state, "In review")
    launcher = FakeLauncher([_lost()], retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launch_unknown")]
    assert _entry(tmp_state, 9).launch_prompt == _PROMPT

    res, _ = _again(tmp_path, tmp_state, world, launcher, 60)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]
    launched = _entry(tmp_state, 9)
    assert launched.state == "launched"
    assert launcher.retry_calls[0][2] == _PROMPT

    world.update(9, markers=[_mark(launched.pending_at + timedelta(seconds=30))])
    res, _ = _again(tmp_path, tmp_state, world, launcher, 60)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    claimed = _entry(tmp_state, 9)

    res, _ = _again(tmp_path, tmp_state, world, launcher, 60)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_move_not_newer")]
    assert _entry(tmp_state, 9) == claimed
    assert len(launcher.calls) == 1 and len(launcher.retry_calls) == 1
    assert tmp_state.load().rearmed == {}


def test_a_move_made_before_the_replay_is_consumed_by_the_replay(
    tmp_path, tmp_state, gh_world, gate_open
):
    """A move later than the skew allowance but before the replay is not a new move."""
    world = _world(gh_world, markers=[])
    _fresh(tmp_state, "In review")
    launcher = FakeLauncher([_lost(), launched_outcome()], retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launch_unknown")]
    pending_at = _entry(tmp_state, 9).pending_at
    assert pending_at is not None

    move = pending_at + timedelta(seconds=cycle.SKEW_WARN_S + 30)  # before the replay
    world.update(9, status_events=[{"created_at": move}])
    res, _ = _again(tmp_path, tmp_state, world, launcher, 120)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]
    launched = _entry(tmp_state, 9)
    assert launched.retry_at is not None and launched.retry_at > move

    world.update(9, markers=[_mark(launched.retry_at + timedelta(seconds=30))])
    res, _ = _again(tmp_path, tmp_state, world, launcher, 60)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    claimed = _entry(tmp_state, 9)

    res, _ = _again(tmp_path, tmp_state, world, launcher, 60)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "implement_move_not_newer")]
    assert _entry(tmp_state, 9) == claimed
    assert len(launcher.calls) == 1 and len(launcher.retry_calls) == 1
    assert tmp_state.load().rearmed == {}

    later = launched.retry_at + timedelta(seconds=cycle.SKEW_WARN_S + 1)
    world.update(9, status_events=[{"created_at": later}])
    res, _ = _again(tmp_path, tmp_state, world, launcher, 60)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]  # a later move
    assert len(launcher.calls) == 2


# -- M-12: a retained entry whose issue left discovery ------------------------------


def test_retained_undiscovered_entry_requires_all_current_guards(
    tmp_path, tmp_state, gh_world, monkeypatch
):
    """M-12. Discovery lists open issues with the trigger label assigned to the
    watcher (``argv_discover``); ``set_seen_status`` keeps the Status record only of
    issues in that list whenever any issue is observed or launched. So a replayed
    Implement entry whose issue left discovery, in a cycle that examined another issue
    first, has no record: the replay is deferred by ``implement_source_unknown``."""
    world = _world(gh_world, markers=[], listed=0)  # issue 9 left discovery
    world.issue(10)  # an unrelated, discovered and eligible issue
    _seed_unknown(tmp_state, world, prompt=_PROMPT)
    _seed_doc(tmp_state, seen_status={9: ("In review", _SEEN_AT)})
    # The gate is closed: this cycle is today's flow and launches issue 10.
    _run(tmp_path, tmp_state, world, launcher=FakeLauncher([launched_outcome()]))
    after_prune = tmp_state.load()
    assert 9 not in after_prune.seen_status and 10 in after_prune.seen_status
    seeded = _entry(tmp_state, 9)

    monkeypatch.setattr(cycle.launch, "AUTO_RETRY_ALLOWED", True)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _again(tmp_path, tmp_state, world, launcher)
    lines = _lines_of(tmp_state, res)
    assert [d for d in _decisions(lines) if d[0] == 9] == [
        (9, "implement_source_unknown")
    ]
    assert launcher.retry_calls == []
    assert _entry(tmp_state, 9) == seeded and seeded.retry_at is None  # unspent


def test_a_retained_undiscovered_entry_with_its_status_record_still_replays(
    tmp_path, tmp_state, gh_world, gate_open
):
    """The record is still there in the first cycle after the issue left discovery."""
    world = _world(gh_world, markers=[], listed=0)
    _seed_unknown(tmp_state, world, prompt=_PROMPT)
    _seed_doc(tmp_state, seen_status={9: ("In review", _SEEN_AT)})
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]
    assert _reads(world, 9) == [
        "comments",
        "reread",
        "events",
        "items",
        "blockers",
        "edits",
        "events",
        "edits",  # step 7b repeats the check just before the replay
        "events",
    ]
    assert _entry(tmp_state, 9).state == "launched"


@pytest.mark.parametrize(
    ("seen", "reason"),
    [
        (None, "implement_source_unknown"),
        ("Research", "implement_source_invalid"),
        ("Implement", "implement_source_invalid"),
    ],
)
def test_an_implement_source_skip_defers_without_spending_the_retry(
    tmp_path, tmp_state, gh_world, gate_open, seen, reason
):
    """M-09: only a person's action closes the allowance; a source skip defers."""
    world = _world(gh_world, markers=[], listed=0)
    seeded = _seed_unknown(tmp_state, world, prompt=_PROMPT)
    if seen is not None:
        _seed_doc(tmp_state, seen_status={9: (seen, _SEEN_AT)})
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
    assert launcher.retry_calls == [] and _entry(tmp_state, 9) == seeded


# -- the save, the deadline and the day cap ---------------------------------------------


def test_retry_reservation_save_failure_starts_no_process(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9)
    seeded = _seed_unknown(tmp_state, world)
    store = FailingStore(tmp_state, fail_saves=(1,))  # the T-14 reservation save
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res = cycle.run_cycle(world.deps(tmp_path, store, launcher=launcher), False)
    assert (res.exit_code, res.reason) == (6, "state_dir_unwritable")
    assert launcher.retry_calls == [] and store.saves == 1
    assert tmp_state.load().entries[9] == seeded  # nothing reserved on disk


class _ClockedStore(FailingStore):
    """A store whose ``at_save``-th save also moves the clock on by ``seconds``."""

    def __init__(self, real, clock, at_save: int, seconds: float) -> None:
        super().__init__(real)
        self.clock, self.at_save, self.seconds = clock, at_save, seconds
        self.saved: list[record.StoreDoc] = []

    def save(self, doc) -> None:
        super().save(doc)
        self.saved.append(doc)
        if self.saves == self.at_save:
            self.clock.advance(self.seconds)


def test_retry_deadline_deferral_and_rollback_after_save(
    tmp_path, tmp_state, gh_world, gate_open
):
    # (a) the 120 s cut-off passes during the origin check: deferred, nothing written
    world = gh_world()
    world.issue(9, listed=0)
    seeded = _seed_unknown(tmp_state, world)
    _on_nth(world, "origin", None, 2, lambda: world.clock.advance(130))
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "budget_exhausted")]
    assert launcher.retry_calls == [] and _entry(tmp_state, 9) == seeded

    # (b) it passes during the reservation save: the document is put back, unspent
    world = gh_world()
    world.issue(9, listed=0)
    store = _ClockedStore(tmp_state, world.clock, at_save=1, seconds=130)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res = cycle.run_cycle(world.deps(tmp_path, store, launcher=launcher), False)
    assert [d for d in _decisions(_lines_of(tmp_state, res))] == [
        (9, "budget_exhausted")
    ]
    reserved = store.saved[0].entries[9]  # the reservation was saved first
    assert reserved.last_reason == "retry_started" and reserved.retry_at is not None
    assert store.saved[1].entries[9] == seeded  # the rollback save
    assert launcher.retry_calls == [] and _entry(tmp_state, 9) == seeded
    world.clock.advance(300)  # the next cycle replays: the retry was not spent
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]


def test_retry_is_not_charged_to_the_day_cap(
    tmp_path, tmp_state, gh_world, gate_open, monkeypatch
):
    monkeypatch.setattr(cycle, "DAY_CAP", 1)  # the one launch of the entry used it
    world = gh_world()
    world.issue(9)
    seeded = _seed_unknown(tmp_state, world)
    assert record.day_cap_count(tmp_state.load(), world.clock.now()) == 1
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]
    doc = tmp_state.load()
    entry = doc.entries[9]
    assert (entry.launches, entry.consumed_at) == (1, seeded.consumed_at)
    assert record.day_cap_count(doc, world.clock.now()) == 1  # unchanged
    assert doc.consumed_log == ()


def test_retry_success_then_lease_expiry_and_late_marker(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9)
    seeded = _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    _run(tmp_path, tmp_state, world, launcher=launcher)
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.lease_expires_at) == (
        "launched",
        world.clock.now() + record.LEASE,
    )
    res, _ = _again(tmp_path, tmp_state, world, launcher, 3601)  # the lease ran out
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, "claim_not_observed"), (9, "already_dispatched")]
    abandoned = _entry(tmp_state, 9)
    assert (abandoned.state, abandoned.last_reason) == (
        "abandoned",
        "claim_not_observed",
    )
    world.update(9, markers=[_mark(seeded.pending_at + timedelta(seconds=45))])
    res, _ = _again(tmp_path, tmp_state, world, launcher, 60)  # the late marker
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    assert _entry(tmp_state, 9).state == "claimed"
    assert len(launcher.retry_calls) == 1 and launcher.calls == []


# -- the reply envelopes, mapped by ``retry_outcome_of`` and never to launched wrongly --

_OTHER_ID = orca_id_at(CYCLE_NOW - timedelta(minutes=10), 0xFFFF)
_ENVELOPES = {
    "id_on_stderr_only": dict(
        stdout="", stderr=json.dumps({"result": {"operationId": _OP}}), code=0
    ),
    "conflicting_ids": dict(
        stdout=json.dumps({"result": {"operationId": _OTHER_ID}}),
        stderr=json.dumps({"result": {"operationId": _OP}}),
        code=0,
    ),
    "id_beside_an_error_object": dict(
        stdout=json.dumps(
            {
                "result": {"operationId": _OP},
                "error": {"code": "x", "operationId": _OTHER_ID},
            }
        ),
        stderr="",
        code=0,
    ),
    "valid_id_in_the_launch_envelope": dict(
        stdout=json.dumps({"receipt": {"operation_id": _OP}}), stderr="", code=0
    ),
    "valid_id_at_the_top_level": dict(
        stdout=json.dumps({"operationId": _OP}), stderr="", code=0
    ),
}
_ENVELOPE_REASONS = {
    "id_on_stderr_only": "retry_unknown",
    "conflicting_ids": "retry_protocol_fault",
    "id_beside_an_error_object": "retry_protocol_fault",
    "valid_id_in_the_launch_envelope": "retry_unknown",
    "valid_id_at_the_top_level": "retry_unknown",
}


@pytest.mark.parametrize("name", list(_ENVELOPES))
def test_a_misplaced_or_conflicting_id_is_never_a_launch(
    tmp_path, tmp_state, gh_world, gate_open, name
):
    spec = _ENVELOPES[name]
    world = gh_world()
    world.issue(9)
    _seed_unknown(tmp_state, world)
    argv = tuple(
        cycle.launch.retry_argv(ORCA_PATH, world.config.worktree, _rprompt(9), _OP)
    )
    reply = command_result(
        stdout=spec["stdout"], stderr=spec["stderr"], returncode=spec["code"]
    )
    launcher = cycle.launch.OrcaLauncher(FakeRunner({argv: reply}))
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    reason = _ENVELOPE_REASONS[name]
    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.last_reason) == ("unknown", reason)
    assert res.launched_issue is None and res.exit_code == 7


def test_no_fresh_relaunch_across_failures_and_restarts(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9)
    first = FakeLauncher([_lost()], retry_outcomes=[_replied("refused", "refused")])
    _run(tmp_path, tmp_state, world, launcher=first)  # the first launch is lost
    _again(tmp_path, tmp_state, world, first)  # the replay is refused
    assert (len(first.calls), len(first.retry_calls)) == (1, 1)
    spent = _entry(tmp_state, 9)
    later: list[FakeLauncher] = []
    for seconds in (300, 3600, 100_000, 100_000):  # restarts, past the 24 h limit too
        restarted = FakeLauncher()  # any launch or replay would fail the test
        later.append(restarted)
        world.clock.advance(seconds)
        deps = world.deps(
            tmp_path, record.FileStore(tmp_state.state_dir), launcher=restarted
        )
        cycle.run_cycle(deps, False)
        assert _entry(tmp_state, 9) == spent
    assert all(not f.calls and not f.retry_calls for f in later)


# -- the dry run (N-01, B1, B2) ------------------------------------------------------------


def _state_files(tmp_state) -> dict[str, bytes]:
    return _snapshot(tmp_state)


def test_a_dry_run_of_a_replay_changes_no_store_and_no_shadow_file(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9)
    _seed_unknown(tmp_state, world)
    before = _state_files(tmp_state)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True, launcher=launcher)
    assert res.exit_code == 0 and res.would_launch == 9 and res.probe == "skipped"
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_due")]
    assert all(ln["dry_run"] for ln in res.lines)
    assert _state_files(tmp_state) == before  # the store bytes are unchanged
    assert not (tmp_state.state_dir / record.DRY_RUN_FILE).exists()
    assert launcher.retry_calls == [] and launcher.calls == [] and not _probed(world)


def test_a_dry_run_of_a_replay_leaves_a_prior_shadow_file_as_it_was(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9)
    _seed_unknown(tmp_state, world)
    earlier = CYCLE_NOW - timedelta(hours=2)
    record.save_dry_run(
        tmp_state.state_dir,
        record.DryRunDoc(considered={9: earlier}, shadow_launches=(earlier,)),
    )
    before = _state_files(tmp_state)
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    assert res.would_launch == 9
    assert _state_files(tmp_state) == before  # dispatch.json and dry-run.json alike


def test_a_mixed_dry_run_reports_the_replay_and_adds_no_shadow_launch(
    tmp_path, tmp_state, gh_world, gate_open
):
    """N-01: a replay-eligible entry N and an eligible fresh issue M."""
    world = gh_world()
    world.issue(9)  # N: the replay-eligible ``unknown`` entry
    world.issue(10)  # M: a fresh, eligible issue
    _seed_unknown(tmp_state, world)
    before = _state_files(tmp_state)
    deps = world.deps(tmp_path, tmp_state, launcher=FakeLauncher())
    cyc = cycle._Cycle(deps, True)
    res = cyc.run()
    assert res.would_launch == 9  # N's issue number, not M's
    assert cyc.would_retry is True and cyc.halt is True
    assert cyc.shadow is not None and cyc.shadow.shadow_launches == ()
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_due")]
    assert _reads(world, 10) == []  # M was never examined
    assert _state_files(tmp_state) == before
    assert not (tmp_state.state_dir / record.DRY_RUN_FILE).exists()
    assert not any("would retry" in json.dumps(ln) for ln in res.lines)


def test_a_dry_run_with_the_gate_closed_is_today(tmp_path, tmp_state, gh_world):
    """Gate False: a dry run reports the fresh issue and saves its shadow file."""
    world = gh_world()
    world.issue(9)
    world.issue(10)
    _seed_unknown(tmp_state, world)
    deps = world.deps(tmp_path, tmp_state, launcher=FakeLauncher())
    cyc = cycle._Cycle(deps, True)
    res = cyc.run()
    assert (res.would_launch, cyc.would_retry) == (10, False)
    assert cyc.shadow is not None and len(cyc.shadow.shadow_launches) == 1
    assert (tmp_state.state_dir / record.DRY_RUN_FILE).exists()


# ==============================================================================
# Issue 753, Task 9: one role snapshot per cycle, and the retry re-check deferral
# ==============================================================================

_ROLE_HEAD = ["Content-Type: application/json"]
_ROLE_RATE_STDERR = "gh: API rate limit exceeded (HTTP 403)"
_ROLE_ONLY = 21
_SECOND_ROLE_ONLY = 22


def _role_row(i: int, role: str) -> dict:
    perms = {"admin": role == "admin", "maintain": True}
    return {
        "login": f"user-{i}",
        "id": i,
        "type": "User",
        "role_name": role,
        "permissions": perms,
    }


class _Roles:
    """The two collaborator lists of one world, editable between cycles.

    ``fail`` (a ``CommandResult``) is served for every read while it is set.
    """

    def __init__(self, world, maintain=(), admin=()) -> None:
        self.maintain = list(maintain)
        self.admin = list(admin)
        self.fail = None
        for permission in github.ROLE_PERMISSIONS:
            for page in range(1, github.PAGE_CAP + 1):
                argv = tuple(
                    github.argv_role_holders(world.config.repo, permission, page)
                )
                world.runner.script[argv] = lambda a, cwd, p=permission: self._reply(
                    p, a
                )

    def _reply(self, permission, argv):
        if self.fail is not None:
            return replace(self.fail, argv=tuple(argv))
        ids = self.maintain if permission == "maintain" else self.admin
        rows = [_role_row(i, permission) for i in ids]
        return role_reply(rows, _ROLE_HEAD, argv=tuple(argv))


def _roles_world(gh_world, tmp_path, maintain=(), admin=(), **config_over):
    config = make_config(tmp_path, approver_roles=True, **config_over)
    world = gh_world(config=config)
    return world, _Roles(world, maintain, admin)


def _role_calls(world) -> list[tuple[str, ...]]:
    return [
        argv
        for argv, _ in world.runner.calls
        if argv[0] == "gh" and len(argv) > 4 and argv[4].endswith("/collaborators")
    ]


def _unreadable_roster():
    return command_result(timed_out=True)


def _rate_limited_roster():
    return role_reply(
        {"message": "API rate limit exceeded"},
        ["Retry-After: 120"],
        status="HTTP/2.0 403 Forbidden",
        returncode=1,
        stderr=_ROLE_RATE_STDERR,
    )


def _seed_role_unknown(tmp_state, world, n=9, *, approver=_ROLE_ONLY, prompt=None):
    """An ``unknown`` entry approved by ``approver``, written ten minutes ago."""
    ctx = record.PendingContext(
        approver_id=approver,
        approval_event_id=_APPROVAL_ID,
        approved_at=T_APPROVED,
        launch_cwd=str(world.config.worktree),
        launch_login=OWN_LOGIN,
        launch_account_id=OWN_ID,
        launch_prompt=_rprompt(n) if prompt is None else prompt,
    )
    doc = record.mark_pending(tmp_state.load(), n, ctx, _PENDING_AT)
    doc = record.mark_unknown(doc, n, _op(n), _PENDING_AT)
    tmp_state.save(doc)
    return doc.entries[n]


def _direct_cycle(world, tmp_path, tmp_state, *, state, ids=()):
    """A ``_Cycle`` with a hand-made snapshot, to call one re-check on its own."""
    cyc = cycle._Cycle(world.deps(tmp_path, tmp_state), False)
    cyc.login, cyc.account_id = OWN_LOGIN, OWN_ID
    cyc.doc = tmp_state.load()
    policy = cycle.approver_policy(
        world.config, frozenset({APPROVER_ID}), launch_ids=frozenset({OWN_ID})
    )
    cyc.snapshot = cycle.predicates.ApproverSnapshot(
        policy,
        role_ids=frozenset(ids) if state == "ok" else None,
        role_state=state,
        role_read_kind=None if state == "ok" else "gh_timeout",
    )
    approval = cycle.predicates.ApprovalResult(
        True, None, _ROLE_ONLY, _APPROVAL_ID, T_APPROVED
    )
    return cyc, cycle._Cand(9, None, None, approval=approval)


def test_roles_off_makes_no_role_read__t_off(tmp_path, tmp_state, gh_world):
    world = gh_world()
    world.issue(9)
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _role_calls(world) == []
    assert not any("collaborators" in " ".join(a) for a, _ in world.runner.calls)


# -- source mode: the list is read from the trusted branch (issue 900, Task 7) ---


def _source_world(gh_world, tmp_path, **config_over):
    """A source-mode world whose host account is not the listed approver (1001).

    A host that is on the list does not approve its own launches in source mode
    (``approver_policy``), so the default world's host (``OWN_ID`` = 1001) is moved.
    """
    config = make_config(
        tmp_path, approvers_file=None, approvers_source=SRC, **config_over
    )
    return gh_world(config=config, account_id=OWN_ID + 1)


def _warnings_of(lines, reason):
    return [w for w in _of_kind(lines, "warning") if w["reason"] == reason]


def test_source_mode_accepts_a_listed_approver_and_refuses_an_unlisted_one__issue900(
    tmp_path, tmp_state, gh_world
):
    world = _source_world(gh_world, tmp_path)
    world.issue(10, events=_ev(world, approver=777))  # not on the list
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(10, "not_approved")]
    assert _entry(tmp_state, 10) is None
    world.issue(9, events=_ev(world))  # APPROVER_ID is on the list
    world.clock.advance(60)
    res, _ = _run(tmp_path, tmp_state, world)
    assert (9, "launched") in _decisions(_lines_of(tmp_state, res))


def test_source_mode_refuses_an_approval_from_the_listed_host_account__issue900(
    tmp_path, tmp_state, gh_world
):
    world = _source_world(gh_world, tmp_path)
    world.account_id = APPROVER_ID  # the host signs in as a listed approver
    world.issue(9, events=_ev(world))  # approved by that same account
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
    assert _entry(tmp_state, 9) is None


def test_source_mode_cycle_line_names_the_commit_and_costs_one_call__issue900(
    tmp_path, tmp_state, gh_world
):
    off = gh_world()
    off.issue(9)
    off_res, _ = _run(tmp_path, tmp_state, off)
    off_line = _the_cycle_line(_lines_of(tmp_state, off_res))
    assert "approvers_commit" not in off_line  # file mode: unchanged lines
    state2 = record.init_state(tmp_path / "state2", FIXED_NOW)
    world = _source_world(gh_world, tmp_path)
    world.issue(9)
    res = cycle.run_cycle(world.deps(tmp_path, state2), False)
    line = _the_cycle_line(_lines_of(state2, res))
    assert line["approvers_commit"] == world.approvers_commit
    assert line["gh_calls"] == off_line["gh_calls"] + 1
    assert len(world.gh_argvs) == len(off.gh_argvs) + 1


def test_source_mode_failed_fetch_without_a_copy_stops_the_cycle__issue900(
    tmp_path, tmp_state, gh_world
):
    world = _source_world(gh_world, tmp_path)
    world.issue(9)
    world.fail("approvers", "failed", times=None)
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (3, "approvers_unreadable")
    assert res.launched_issue is None
    assert _decisions(_lines_of(tmp_state, res)) == []
    assert "approvers_commit" not in _the_cycle_line(_lines_of(tmp_state, res))


def test_source_mode_bad_list_text_without_a_copy_is_exit_2__issue900(
    tmp_path, tmp_state, gh_world
):
    world = _source_world(gh_world, tmp_path)
    world.issue(9)
    world.approvers_text = "octocat\n"
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (2, "approvers_invalid")
    assert res.launched_issue is None


def test_source_mode_saved_copy_inside_the_window_warns_once_and_goes_on__issue900(
    tmp_path, tmp_state, gh_world
):
    world = _source_world(gh_world, tmp_path)
    world.issue(9, events=_ev(world))
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    world.fail("approvers", "failed", times=None)
    world.issue(10, events=_ev(world))
    world.clock.advance(120)
    res, _ = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    (warn,) = _warnings_of(lines, "approvers_stale")
    assert warn["approvers_commit"] == world.approvers_commit
    assert warn["approvers_age_s"] == 120
    assert res.exit_code == 0
    assert _the_cycle_line(lines)["approvers_commit"] == world.approvers_commit
    assert (10, "launched") in _decisions(lines)  # the copy still approves 1001


def test_source_mode_saved_copy_past_the_window_stops_the_cycle__issue900(
    tmp_path, tmp_state, gh_world
):
    world = _source_world(gh_world, tmp_path)
    _run(tmp_path, tmp_state, world)
    world.fail("approvers", "failed", times=None)
    world.clock.advance(cycle.APPROVERS_STALE_S + 1)
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (3, "approvers_unreadable")


def test_source_mode_dry_run_writes_no_copy__issue900(tmp_path, tmp_state, gh_world):
    world = _source_world(gh_world, tmp_path)
    world.issue(9)
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    assert _the_cycle_line(_lines_of(tmp_state, res))["approvers_commit"]
    assert not (tmp_state.state_dir / cycle.APPROVERS_CACHE_FILE).exists()
    res, _ = _run(tmp_path, tmp_state, world)
    assert (tmp_state.state_dir / cycle.APPROVERS_CACHE_FILE).exists()


def test_roles_on_costs_exactly_two_more_gh_calls_for_one_candidate__t_cost(
    tmp_path, tmp_state, gh_world
):
    off = gh_world()
    off.issue(9)
    _run(tmp_path, tmp_state, off)
    state2 = record.init_state(tmp_path / "state2", FIXED_NOW)
    world, _ = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    res = cycle.run_cycle(world.deps(tmp_path, state2), False)
    assert _decisions(_lines_of(state2, res)) == [(9, "launched")]
    assert len(_role_calls(world)) == 2  # one page per filter
    assert len(world.gh_argvs) == len(off.gh_argvs) + 2


def test_roles_on_accepts_a_role_only_approver_at_every_call_site__t_cycle(
    tmp_path, tmp_state, gh_world, gate_open
):
    """Issue 8 passes the retry re-checks, issue 9 the first approval and the re-read."""
    world, _ = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
    stage_changed = _rprompt(8).replace("research", "spec")
    world.issue(8, listed=0, events=_ev(world, approver=_ROLE_ONLY))
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    _seed_role_unknown(tmp_state, world, 8, prompt=stage_changed)
    launcher = FakeLauncher(lambda n: launched_outcome(), retry_outcomes=[])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    # retry_stage_changed comes after both approval re-checks of the replay.
    assert _decisions(_lines_of(tmp_state, res)) == [
        (8, "retry_stage_changed"),
        (9, "launched"),
    ]
    assert len(_role_calls(world)) == 2  # one snapshot for the whole cycle


def test_a_promoted_approver_is_accepted_in_the_next_cycle_with_no_file_change__t_cycle(
    tmp_path, tmp_state, gh_world
):
    world, roles = _roles_world(gh_world, tmp_path)
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    approvers = world.config.approvers_file.read_bytes()
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
    assert _entry(tmp_state, 9) is None
    roles.maintain.append(_ROLE_ONLY)
    world.clock.advance(60)
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert world.config.approvers_file.read_bytes() == approvers


def test_a_demoted_approver_stops_approving_a_new_candidate__t_cycle(
    tmp_path, tmp_state, gh_world
):
    world, roles = _roles_world(gh_world, tmp_path, admin=[_SECOND_ROLE_ONLY])
    world.issue(9, events=_ev(world, approver=_SECOND_ROLE_ONLY))
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    roles.admin.clear()
    world.issue(10, events=_ev(world, approver=_SECOND_ROLE_ONLY))
    world.clock.advance(60)
    res, deps = _run(tmp_path, tmp_state, world)
    assert (10, "not_approved") in _decisions(_lines_of(tmp_state, res))
    assert _entry(tmp_state, 10) is None
    assert all("claim 10" not in p for p in _prompts(deps))


def _rearm_by(gh_world, tmp_path, tmp_state, mover, **roster):
    world, roles = _roles_world(gh_world, tmp_path, **roster)
    world.issue(
        9,
        items=[{"status": "Implement", "pipeline": "Worktree"}],
        markers=[_mark(_T_MARK)],
        status_events=[{"actor_id": mover}],
    )
    return world, roles, _claimed_run(tmp_state)


def test_a_role_only_mover_re_arms_while_it_holds_the_role__t_cycle(
    tmp_path, tmp_state, gh_world
):
    world, _, _ = _rearm_by(
        gh_world, tmp_path, tmp_state, _SECOND_ROLE_ONLY, maintain=[_SECOND_ROLE_ONLY]
    )
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert tmp_state.load().rearmed == {9: CYCLE_NOW}


@pytest.mark.parametrize("how", ["demoted", "unreadable"])
def test_a_role_only_mover_without_a_readable_role_is_refused__t_cycle(
    tmp_path, tmp_state, gh_world, gate_open, how
):
    world, roles, seeded = _rearm_by(
        gh_world, tmp_path, tmp_state, _SECOND_ROLE_ONLY, maintain=[]
    )
    if how == "unreadable":
        roles.fail = _unreadable_roster()
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [
        (9, "implement_mover_unauthorized")
    ]
    assert deps.launcher.calls == []
    _untouched(tmp_state, seeded, before)
    assert tmp_state.load().rearmed == {}


def test_a_demoted_approver_closes_the_retry_allowance__t_cycle(
    tmp_path, tmp_state, gh_world, gate_open
):
    world, _ = _roles_world(gh_world, tmp_path, maintain=[])
    world.issue(9, listed=0, events=_ev(world, approver=_SECOND_ROLE_ONLY))
    seeded = _seed_role_unknown(tmp_state, world, 9, approver=_SECOND_ROLE_ONLY)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_not_attempted")]
    assert launcher.retry_calls == []
    assert _entry(tmp_state, 9) == replace(
        seeded, retry_at=world.clock.now(), last_reason="retry_not_attempted"
    )
    cyc, c = _direct_cycle(world, tmp_path, tmp_state, state="ok", ids=())
    assert cyc._approval_still_binds(c, T_APPROVED) == "retry_not_attempted"


@pytest.mark.parametrize("fail", [_unreadable_roster, _rate_limited_roster])
def test_a_failed_role_read_denies_a_role_only_approver_and_stops_nothing__t_cycle(
    tmp_path, tmp_state, gh_world, fail
):
    world, roles = _roles_world(gh_world, tmp_path)
    roles.fail = fail()
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    world.issue(10)  # approved by a person on the approvers file
    next_at = tmp_state.load().next_permitted_at
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [
        (9, "not_approved"),
        (10, "launched"),
    ]
    assert _entry(tmp_state, 9) is None
    assert _prompts(deps) == ["/sc:issue --claim 10 --pipeline none --stage research"]
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert tmp_state.load().next_permitted_at == next_at
    assert len(_role_calls(world)) == 1  # the first failure ends the read


def test_an_unreadable_roster_at_the_retry_re_check_leaves_the_allowance__t_cycle(
    tmp_path, tmp_state, gh_world, gate_open
):
    world, roles = _roles_world(gh_world, tmp_path)
    roles.fail = _unreadable_roster()
    world.issue(9, listed=0, events=_ev(world, approver=_ROLE_ONLY))
    seeded = _seed_role_unknown(tmp_state, world, 9)
    before = tmp_state.load()
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == []  # a deferral writes no line
    assert launcher.retry_calls == [] and launcher.calls == []
    assert _entry(tmp_state, 9) == seeded
    assert tmp_state.load().entries == before.entries
    world.clock.advance(300)  # the allowance is still there once the roster reads
    roles.fail, roles.maintain = None, [_ROLE_ONLY]
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]


def test_both_retry_re_checks_defer_on_an_unreadable_roster__t_cycle(
    tmp_path, tmp_state, gh_world, gate_open
):
    world, _ = _roles_world(gh_world, tmp_path)
    world.issue(9, listed=0, events=_ev(world, approver=_ROLE_ONLY))
    _seed_role_unknown(tmp_state, world, 9)
    before = tmp_state.load()
    for call, args in (
        ("_revalidate", ()),
        ("_approval_still_binds", (T_APPROVED,)),
    ):
        cyc, c = _direct_cycle(world, tmp_path, tmp_state, state="unreadable")
        with pytest.raises(cycle._Transient):
            getattr(cyc, call)(c, *args)
        assert cyc.lines == [] and not cyc.dirty and cyc.doc == before
    assert tmp_state.load() == before
    # A readable roster that does not list the actor still closes the allowance.
    cyc, c = _direct_cycle(world, tmp_path, tmp_state, state="ok", ids=())
    assert cyc._approval_still_binds(c, T_APPROVED) == "retry_not_attempted"
    with pytest.raises(cycle._Skip) as skip:
        cyc._revalidate(c)
    assert skip.value.reason == "revalidation_failed"


def test_an_unreadable_roster_on_the_first_launch_path_records_nothing__t_cycle(
    tmp_path, tmp_state, gh_world
):
    world, roles = _roles_world(gh_world, tmp_path)
    roles.fail = _unreadable_roster()
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert deps.launcher.calls == [] and _entry(tmp_state, 9) is None
    assert tmp_state.load().entries == before.entries
    assert not _probed(world)


def test_a_slow_role_read_stops_after_the_total_and_keeps_the_launch_window__t_cost(
    tmp_path, tmp_state, gh_world
):
    world, _ = _roles_world(gh_world, tmp_path)

    def slow(argv, cwd):
        world.clock.advance(35)
        page = int(next(a for a in argv if a.startswith("page=")).split("=")[1])
        perm = next(a for a in argv if a.startswith("permission=")).split("=")[1]
        base = page * 1000 + (0 if perm == "maintain" else 500)
        rows = [_role_row(base + i, perm) for i in range(github.PAGE_SIZE)]
        return role_reply(rows, _ROLE_HEAD, argv=tuple(argv))

    for permission in github.ROLE_PERMISSIONS:
        for page in range(1, github.PAGE_CAP + 1):
            argv = github.argv_role_holders(world.config.repo, permission, page)
            world.runner.script[tuple(argv)] = slow
    world.issue(9)  # a person on the approvers file approved it
    res, _ = _run(tmp_path, tmp_state, world)
    role_argvs = set(_role_calls(world))
    seen = [
        timeout
        for (argv, _), timeout in zip(world.runner.calls, world.runner.timeouts)
        if argv in role_argvs
    ]
    assert seen == [20.0, 20.0]  # the third call would start after the 60 s total
    assert world.clock.monotonic() == 70.0
    assert world.clock.monotonic() < cycle.LAUNCH_CUTOFF_S
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert (res.exit_code, res.reason) == (0, "cycle_complete")


def test_two_repositories_never_share_a_snapshot__t_iso(tmp_path, tmp_state, gh_world):
    world_a, _ = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
    world_a.issue(9, events=_ev(world_a, approver=_ROLE_ONLY))
    res, _ = _run(tmp_path, tmp_state, world_a)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    other = "IronbellyGroup/Other-Repo"
    state_b = record.init_state(tmp_path / "state_b", FIXED_NOW)
    world_b, _ = _roles_world(gh_world, tmp_path, repo=other, maintain=[])
    world_b.issue(9, events=_ev(world_b, approver=_ROLE_ONLY))
    res = cycle.run_cycle(world_b.deps(tmp_path, state_b), False)
    assert _decisions(_lines_of(state_b, res)) == [(9, "not_approved")]
    assert all(f"repos/{other}/" in argv[4] for argv in _role_calls(world_b))


def test_two_hosts_never_share_a_snapshot__t_iso(tmp_path, tmp_state, gh_world):
    world, roles = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    deps = world.deps(tmp_path, tmp_state, host="host-a")
    res = cycle.run_cycle(deps, False)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    roles.maintain.clear()
    world.issue(10, events=_ev(world, approver=_ROLE_ONLY))
    world.clock.advance(60)
    res = cycle.run_cycle(world.deps(tmp_path, tmp_state, host="host-b"), False)
    assert (10, "not_approved") in _decisions(_lines_of(tmp_state, res))
    assert len(_role_calls(world)) == 4


def test_a_changed_credential_builds_a_fresh_snapshot__t_iso(
    tmp_path, tmp_state, gh_world
):
    world, _ = _roles_world(
        gh_world,
        tmp_path,
        maintain=[_ROLE_ONLY, 1002],
        approval_launch_account_allowed=False,  # so the new launch account is refused
    )
    world.issue(9, events=_ev(world, approver=1002))
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]  # a role
    assert len(_role_calls(world)) == 2
    world.login, world.account_id = "other-login", 1002  # 1002 is the launch account
    world.issue(10, events=_ev(world, approver=1002))
    world.clock.advance(60)
    res, _ = _run(tmp_path, tmp_state, world)
    assert (10, "not_approved") in _decisions(_lines_of(tmp_state, res))
    assert len(_role_calls(world)) == 4  # a second read, not the first snapshot


@pytest.mark.parametrize(
    ("over", "expect"),
    [
        pytest.param({}, (True, "allowed", "role"), id="key-absent-role-held"),
        pytest.param(
            {"approval_launch_account_allowed": False},
            (False, "launch_account", "none"),
            id="explicit-false-opts-out",
        ),
        pytest.param(
            {"approval_excluded_ids": frozenset({OWN_ID})},
            (False, "excluded", "none"),
            id="excluded-id-still-refused",
        ),
        pytest.param(
            {"approver_roles": False},
            (False, "not_member", "none"),
            id="role-rule-off-no-role-approval",
        ),
    ],
)
def test_the_launch_account_approves_through_its_role_by_default__t_launchrole(
    tmp_path, over, expect
):
    """The key absent: a launch account holding maintain or admin approves; ``false`` opts out."""
    config = make_config(tmp_path, **{"approver_roles": True, **over})
    policy = cycle.approver_policy(
        config, frozenset({4242}), launch_ids=frozenset({OWN_ID})
    )
    snapshot = ApproverSnapshot(policy, role_ids=frozenset({OWN_ID}), role_state="ok")
    got = verdict(snapshot, OWN_ID)
    assert (got.allowed, got.reason, got.source) == expect


def _launch_account_mover_world(gh_world, tmp_path, **config_over):
    """Issue 9 approved by 4242; the launch account (a maintain holder) moves it to Implement.

    The default status event is a User move by ``OWN_ID``, the world's launch account,
    and the approvers file lists only 4242, so ``OWN_ID`` can approve only through its role.
    """
    config = make_config(tmp_path, approver_roles=True, **config_over)
    config.approvers_file.write_text("4242\n", encoding="utf-8")
    config.approvers_file.chmod(0o600)
    world = gh_world(config=config)
    _Roles(world, maintain=[OWN_ID])
    world.issue(
        9,
        items=[{"status": "Implement", "pipeline": "Worktree"}],
        markers=[_mark(_T_MARK)],
        events=_ev(world, approver=4242),
    )
    return world


def test_a_launch_account_move_to_implement_re_arms_by_default__t_launchrole(
    tmp_path, tmp_state, gh_world
):
    """The Implement re-arm judges the Status mover with the same verdict (``implement_mover``)."""
    world = _launch_account_mover_world(gh_world, tmp_path)
    _claimed_run(tmp_state)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]
    assert tmp_state.load().rearmed == {9: CYCLE_NOW}


def test_a_launch_account_move_to_implement_is_refused_after_the_opt_out__t_launchrole(
    tmp_path, tmp_state, gh_world
):
    world = _launch_account_mover_world(
        gh_world, tmp_path, approval_launch_account_allowed=False
    )
    seeded = _claimed_run(tmp_state)
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [
        (9, "implement_mover_unauthorized")
    ]
    assert deps.launcher.calls == []
    _untouched(tmp_state, seeded, before)
    assert tmp_state.load().rearmed == {}


def test_a_replayed_approval_keeps_the_fail_closed_answer__t_replay(
    tmp_path, tmp_state, gh_world
):
    world, roles = _roles_world(gh_world, tmp_path)
    roles.fail = _unreadable_roster()
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    for _ in range(2):  # the same approval event is read again by the next cycle
        res, _ = _run(tmp_path, tmp_state, world)
        assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
        assert _entry(tmp_state, 9) is None
        world.clock.advance(60)


def test_a_crash_between_the_role_read_and_the_commit_keeps_the_fail_closed_answer__t_replay(
    tmp_path, tmp_state, gh_world
):
    world, roles = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    crashing = replace(
        world.deps(tmp_path, tmp_state), store=CrashingStore(tmp_state, "C1")
    )
    with pytest.raises(SystemExit):
        cycle.run_cycle(crashing, False)
    assert _entry(tmp_state, 9) is None  # nothing of the role read was stored
    roles.fail = _unreadable_roster()
    world.clock.advance(60)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
    assert deps.launcher.calls == [] and _entry(tmp_state, 9) is None


# ==============================================================================
# Issue 753, Task 10: approver detail on decision lines, the roster warning
# ==============================================================================


def _roles_warnings(lines) -> list[dict]:
    return [
        ln
        for ln in _of_kind(lines, "warning")
        if ln["reason"] == "approver_roles_unreadable"
    ]


def _status_warning(tmp_state, world):
    store = _status_store(tmp_state)
    log = audit.AuditLog(tmp_state.state_dir)
    return cycle.status_report(store, log, world.clock.now())["approver_roles_warning"]


def test_unreadable_roster_two_role_only_candidates_one_warning__t_cycle(
    tmp_path, tmp_state, gh_world
):
    world, roles = _roles_world(gh_world, tmp_path)
    roles.fail = _unreadable_roster()
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    world.issue(10, events=_ev(world, approver=_SECOND_ROLE_ONLY))
    res, _ = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    decisions = _of_kind(lines, "decision")
    assert [(d["issue"], d["reason"]) for d in decisions] == [
        (9, "not_approved"),
        (10, "not_approved"),
    ]
    for d in decisions:
        assert d["approver_detail"] == "roles_unreadable"
        assert d["role_read_kind"] == "gh_timeout"
    (warning,) = _roles_warnings(lines)
    assert warning["role_read_kind"] == "gh_timeout" and "wait_s" not in warning
    assert lines.index(warning) < lines.index(_the_cycle_line(lines))


def test_unreadable_roster_without_candidates_still_warns__t_cycle(
    tmp_path, tmp_state, gh_world
):
    world, roles = _roles_world(gh_world, tmp_path)
    roles.fail = _unreadable_roster()
    res, _ = _run(tmp_path, tmp_state, world)
    (warning,) = _roles_warnings(_lines_of(tmp_state, res))
    assert warning["role_read_kind"] == "gh_timeout"


def test_rate_limited_roster_warns_with_wait_and_keeps_next_permitted__t_cycle(
    tmp_path, tmp_state, gh_world
):
    world, roles = _roles_world(gh_world, tmp_path)
    roles.fail = _rate_limited_roster()
    next_at = tmp_state.load().next_permitted_at
    res, _ = _run(tmp_path, tmp_state, world)
    (warning,) = _roles_warnings(_lines_of(tmp_state, res))
    assert warning["role_read_kind"] == "rate_limited" and warning["wait_s"] == 120
    assert tmp_state.load().next_permitted_at == next_at


def test_accepted_and_denied_decisions_carry_source_and_detail__t_cycle(
    tmp_path, tmp_state, gh_world
):
    world, _ = _roles_world(gh_world, tmp_path, maintain=[_ROLE_ONLY])
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    res, _ = _run(tmp_path, tmp_state, world)
    (role_line,) = _of_kind(_lines_of(tmp_state, res), "decision")
    assert role_line["approver_source"] == "role"
    assert "role_read_kind" not in role_line
    world.issue(10)  # the static approver, in the next cycle (one launch per cycle)
    world.clock.advance(60)
    res, _ = _run(tmp_path, tmp_state, world)
    by_issue = {d["issue"]: d for d in _of_kind(_lines_of(tmp_state, res), "decision")}
    assert by_issue[10]["approver_source"] == "static"
    world2, _ = _roles_world(
        gh_world,
        tmp_path,
        maintain=[_ROLE_ONLY],
        approval_excluded_ids=frozenset({_ROLE_ONLY}),
    )
    world2.issue(9, events=_ev(world2, approver=_ROLE_ONLY))
    state2 = record.init_state(tmp_path / "state2", FIXED_NOW)
    res = cycle.run_cycle(world2.deps(tmp_path, state2), False)
    (denied,) = _of_kind(_lines_of(state2, res), "decision")
    assert denied["reason"] == "not_approved"
    assert denied["approver_detail"] == "excluded"


def test_rule_off_writes_no_warning_and_only_source_and_detail__t_off(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    res, _ = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert _roles_warnings(lines) == []
    (d,) = _of_kind(lines, "decision")
    assert d["approver_source"] == "static" and d["approver_detail"] == "allowed"
    assert "role_read_kind" not in d
    assert _status_warning(tmp_state, world) is None


def test_status_roster_warning_follows_the_last_cycle__t_status(
    tmp_path, tmp_state, gh_world
):
    world, roles = _roles_world(gh_world, tmp_path)
    roles.fail = _unreadable_roster()
    _run(tmp_path, tmp_state, world)  # an outage cycle with no candidate
    assert _status_warning(tmp_state, world) == {
        "role_read_kind": "gh_timeout",
        "wait_s": None,
    }
    world.clock.advance(60)
    roles.fail = _rate_limited_roster()
    _run(tmp_path, tmp_state, world)
    assert _status_warning(tmp_state, world) == {
        "role_read_kind": "rate_limited",
        "wait_s": 120,
    }
    world.clock.advance(300)
    roles.fail = None
    _run(tmp_path, tmp_state, world)  # a readable roster clears it
    assert _status_warning(tmp_state, world) is None


def test_status_roster_warning_pending_cycle_in_progress__t_status(tmp_state):
    log = audit.AuditLog(tmp_state.state_dir)
    log.append(
        audit.warning_line(
            ts="2026-11-07T12:00:00Z",
            host="h",
            login="l",
            cycle_id="a" * 32,
            dry_run=False,
            reason="approver_roles_unreadable",
            role_read_kind="gh_timeout",
        )
    )
    assert cycle._roles_warning(log.read_tail()) == {
        "role_read_kind": "gh_timeout",
        "wait_s": None,
    }


def test_read_prompts_is_public_and_the_private_name_is_gone__i770(tmp_state):
    assert callable(cycle.read_prompts)
    assert not hasattr(cycle, "_read_prompts")


def test_read_prompts_reads_none_for_a_missing_or_bad_file__i770(tmp_state):
    prompts = tmp_state.state_dir / cycle.PROMPTS_FILE
    assert cycle.read_prompts(tmp_state.state_dir) == {}  # missing file
    prompts.write_text("{not json", encoding="utf-8")
    assert cycle.read_prompts(tmp_state.state_dir) == {}  # invalid JSON
    prompts.write_text('["a", "b"]', encoding="utf-8")
    assert cycle.read_prompts(tmp_state.state_dir) == {}  # not an object


def test_read_prompts_keeps_only_the_string_pairs__i770(tmp_state):
    prompts = tmp_state.state_dir / cycle.PROMPTS_FILE
    prompts.write_text(
        json.dumps({"9": "/sc:issue --claim 9", "10": 5, "11": None, "12": "ok"}),
        encoding="utf-8",
    )
    assert cycle.read_prompts(tmp_state.state_dir) == {
        "9": "/sc:issue --claim 9",
        "12": "ok",
    }


def test_read_prompts_returns_a_valid_file_unchanged__i770(tmp_state):
    prompts = tmp_state.state_dir / cycle.PROMPTS_FILE
    data = {"7": "/sc:issue --claim 7 --pipeline none --stage plan"}
    prompts.write_text(json.dumps(data), encoding="utf-8")
    assert cycle.read_prompts(tmp_state.state_dir) == data


# ==============================================================================
# Task 6 (issue 1062): the id-maker dependency and the launcher fake's keyword
# ==============================================================================


def test_deps_without_new_operation_id_uses_the_real_id_maker__i1062(
    tmp_path, tmp_state
):
    deps = make_deps(tmp_path, tmp_state)
    bare = cycle.Deps(
        runner=deps.runner,
        store=deps.store,
        launcher=deps.launcher,
        clock=deps.clock,
        audit=deps.audit,
        config=deps.config,
        which=deps.which,
        host=deps.host,
    )
    assert bare.new_operation_id is launch.new_operation_id


def test_make_deps_ids_match_the_strict_pattern_and_differ_per_call__i1062(
    tmp_path, tmp_state
):
    deps = make_deps(tmp_path, tmp_state)
    ids = [deps.new_operation_id(CYCLE_NOW) for _ in range(3)]
    assert all(ORCA_ID_PATTERN.fullmatch(i) for i in ids)
    assert len(set(ids)) == 3
    # the id's time stays at the time asked for
    assert predicates.orca_id_time(ids[0]) - CYCLE_NOW < timedelta(seconds=1)


def test_fake_launcher_records_the_operation_id_and_a_14_element_argv__i1062():
    op_id = orca_id_at(CYCLE_NOW)
    fake = FakeLauncher([launched_outcome(), launched_outcome()])
    work = Path("/work/tree")
    prompt = "/sc:issue --claim 9 --pipeline none --stage research"
    fake.launch(ORCA_PATH, work, prompt, 120.0, operation_id=op_id)
    fake.launch(ORCA_PATH, work, prompt, 120.0)
    assert fake.operation_ids == [op_id, None]
    assert len(fake.argvs[0]) == 14
    assert fake.argvs[0][fake.argvs[0].index("--retry-launch") + 1] == op_id
    assert len(fake.argvs[1]) == 12
    assert all(len(call) == 4 for call in fake.calls)


# ==============================================================================
# Task 8 (issue 1062): one legacy relaunch when the host refuses the replay marker
# locally (nothing was started, so a send without the id cannot duplicate)
# ==============================================================================


def _refusal_outcome(sent_id: str = _SAVED_ID) -> LaunchOutcome:
    """The ``unknown``/``replay_refused_locally`` outcome of the assumed refusal reply."""
    fixture = load_fixture("orca_launch_replay_refused_locally.json")
    return launch.outcome_of(
        command_result(
            stdout=json.dumps(fixture["payload"]), returncode=fixture["exit"]
        ),
        sent_id=sent_id,
    )


def _on_disk(tmp_state) -> dict:
    return json.loads((tmp_state.state_dir / "dispatch.json").read_text("utf-8"))


class _FailSecondPendingSave:
    """A ``Store`` over ``real`` whose second save of a pending issue-9 entry raises."""

    def __init__(self, real) -> None:
        self._real = real
        self.pending_saves = 0

    def __getattr__(self, name):
        return getattr(self._real, name)

    def save(self, doc) -> None:
        entry = doc.entries.get(9)
        if entry is not None and entry.state == "pending":
            self.pending_saves += 1
            if self.pending_saves == 2:
                raise OSError("fake: disk full")
        self._real.save(doc)


def test_the_refusal_outcome_is_the_local_refusal_from_the_assumed_fixture__issue_1062():
    got = _refusal_outcome()
    assert got == LaunchOutcome("unknown", None, "replay_refused_locally")


def test_a_local_replay_refusal_clears_the_id_and_relaunches_once_without_it__issue_1062(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    seen: list[dict] = []
    launcher = FakeLauncher(
        [_refusal_outcome(), launched_outcome()],
        on_call=lambda: seen.append(_on_disk(tmp_state)),
    )
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (res.exit_code, res.launched_issue) == (0, 9)
    # exactly two calls: the first with the saved id (14 elements), then none (12)
    assert launcher.operation_ids == [_SAVED_ID, None]
    assert [len(a) for a in launcher.argvs] == [14, 12]
    assert launcher.calls[0] == launcher.calls[1]  # same orca, worktree, prompt, 120 s
    # the entry written for the second call equals the first, whole document and
    # every field, except operation_id (the seen-status write is repeated too)
    first, second = seen
    assert first["entries"]["9"]["operation_id"] == _SAVED_ID
    assert second["entries"]["9"]["operation_id"] is None
    assert second["entries"]["9"]["state"] == "pending"
    first["entries"]["9"]["operation_id"] = None
    assert first == second
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.launches) == ("launched", 1)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]


def test_the_legacy_relaunch_goes_through_the_real_launcher_argvs__issue_1062(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    worktree = world.config.worktree
    with_id = tuple(launch.retry_argv(ORCA_PATH, worktree, _CLAIM_9, _SAVED_ID))
    legacy = tuple(launch.launch_argv(ORCA_PATH, worktree, _CLAIM_9))
    fixture = load_fixture("orca_launch_replay_refused_locally.json")
    world.runner.script[with_id] = command_result(
        stdout=json.dumps(fixture["payload"]), returncode=fixture["exit"]
    )
    world.runner.script[legacy] = command_result(
        stdout=json.dumps(load_fixture("orca_launch_success.json")["payload"])
    )
    deps = replace(
        world.deps(tmp_path, tmp_state, launcher=launch.OrcaLauncher(world.runner)),
        new_operation_id=lambda when: _SAVED_ID,
    )
    res = cycle.run_cycle(deps, False)
    assert world.runner.unexpected == []
    sent = [c[0] for c in world.runner.calls if c[0] in (with_id, legacy)]
    assert sent == [with_id, legacy]
    assert (len(with_id), len(legacy)) == (14, 12)
    assert world.runner.timeouts[-2:] == [120.0, 120.0]
    del world.runner.timeouts[-2:]  # the teardown allows only the 5 to 20 s calls
    assert (res.exit_code, res.launched_issue) == (0, 9)
    assert _entry(tmp_state, 9).state == "launched"


@pytest.mark.parametrize(
    ("second", "state", "reason"),
    [
        pytest.param(
            lambda: launch.outcome_of(command_result(timed_out=True)),
            "unknown",
            "launch_unknown",
            id="timeout",
        ),
        pytest.param(spawn_error_outcome, "abandoned", "spawn_error", id="spawn_error"),
    ],
)
def test_a_failed_legacy_relaunch_ends_with_no_id__issue_1062(
    tmp_path, tmp_state, gh_world, second, state, reason
):
    world = gh_world()
    world.issue(9)
    launcher = FakeLauncher([_refusal_outcome(), second()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (res.exit_code, res.reason, res.launched_issue) == (7, reason, None)
    assert launcher.operation_ids == [_SAVED_ID, None]  # no third call
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.launches, entry.last_reason) == (state, 1, reason)
    assert entry.operation_id is None
    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
    # a store reload gives an equal entry
    tmp_state.save(tmp_state.load())
    assert _entry(tmp_state, 9) == entry


def test_a_disable_marker_made_during_the_refused_call_stops_the_second_call__issue_1062(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    launcher = FakeLauncher(
        [_refusal_outcome(), launched_outcome()],
        on_call=lambda: (tmp_state.state_dir / "DISABLED").write_text(
            "", encoding="utf-8"
        ),
    )
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (res.exit_code, res.reason, res.launched_issue) == (
        0,
        "disabled_mid_cycle",
        None,
    )
    assert launcher.operation_ids == [_SAVED_ID]  # no second call
    assert tmp_state.load().entries == {}  # the pending entry went back


def test_a_deadline_passed_after_the_refusal_makes_no_second_call__issue_1062(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _seed_doc(tmp_state)  # dispatch.json exists before the cycle
    before = tmp_state.load()
    store = _SlowPendingSaveStore(tmp_state, world.clock, 0)
    launcher = FakeLauncher(
        [_refusal_outcome()], on_call=lambda: world.clock.advance(121)
    )
    deps = replace(world.deps(tmp_path, tmp_state, launcher=launcher), store=store)
    res = cycle.run_cycle(deps, False)
    assert res.exit_code == 0 and res.launched_issue is None
    assert launcher.operation_ids == [_SAVED_ID]  # zero further launcher calls
    pending = [d for d in store.saved if 9 in d.entries]
    assert [d.entries[9].operation_id for d in pending] == [_SAVED_ID, None]
    restored = store.saved[store.saved.index(pending[-1]) + 1]  # the undo's save
    assert 9 not in restored.entries  # the earlier document, no entry and no id
    assert restored == replace(before, seen_status=restored.seen_status)
    (decision,) = _of_kind(_lines_of(tmp_state, res), "decision")
    assert (decision["issue"], decision["reason"]) == (9, "budget_exhausted")
    assert "state" not in decision
    stored = tmp_state.load()
    assert stored.entries == {} and 9 not in stored.considered


def test_a_failed_save_while_clearing_the_id_makes_no_second_call__issue_1062(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    store = _FailSecondPendingSave(tmp_state)
    launcher = FakeLauncher([_refusal_outcome()])
    deps = replace(world.deps(tmp_path, tmp_state, launcher=launcher), store=store)
    res = cycle.run_cycle(deps, False)
    assert (res.exit_code, res.reason, res.launched_issue) == (
        6,
        "state_dir_unwritable",
        None,
    )
    assert store.pending_saves == 2
    assert launcher.operation_ids == [_SAVED_ID]  # zero further launcher calls
    assert _entry(tmp_state, 9).operation_id == _SAVED_ID  # the file is as it was


def test_a_refusal_with_other_wording_keeps_the_id_and_makes_one_call__issue_1062(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    fixture = load_fixture("orca_launch_replay_refused_locally.json")
    reworded = json.dumps(fixture["payload"]).replace(
        "This host cannot replay", "This machine is unable to replay"
    )
    other = launch.outcome_of(
        command_result(stdout=reworded, returncode=fixture["exit"]),
        sent_id=_SAVED_ID,
    )
    assert other == LaunchOutcome("unknown", None, "op_unknown")
    launcher = FakeLauncher([other])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (res.exit_code, res.reason) == (7, "launch_unknown")
    assert launcher.operation_ids == [_SAVED_ID]
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.launches) == ("unknown", 1)
    assert entry.operation_id == _SAVED_ID


def test_the_launch_cutoff_leaves_room_for_one_more_launch_call__issue_1062():
    # launch_allowed() alone caps the legacy relaunch only while this holds
    assert cycle.DEADLINE_TOTAL_S - cycle.LAUNCH_CUTOFF_S >= cycle.LAUNCH_TIMEOUT_S


# ---------------------------------------------- W13: the store size bound (issue 821)

_W13_PAST = CYCLE_NOW - timedelta(days=2)  # a failed entry written then is past backoff


def _w13_seed(
    tmp_state,
    *,
    failed=(),
    claimed=(),
    exhausted=(),
    in_backoff=(),
    over=None,
    claimed_age_days=2,
) -> None:
    """Seed ``dispatch.json`` for the trim tests.

    ``failed``: launch-free ``failed`` entries written two days ago (past backoff);
    ``in_backoff``: the same, written a minute before the cycle; ``exhausted``: the
    ``attempts_exhausted`` tombstone; ``claimed``: a launched entry that was claimed
    (it keeps its launch fields). ``over`` pads the absolute ``launch_cwd`` of the first
    claimed entry with plain letters (one byte each) so that the saved file is exactly
    ``STORE_SIZE_LIMIT + over`` bytes; ``None`` leaves the store small.
    """
    doc = tmp_state.load()
    claimed_at = CYCLE_NOW - timedelta(days=claimed_age_days)
    for n in claimed:
        doc = record.mark_pending(doc, n, _ctx(), claimed_at)
        doc = record.mark_launched(doc, n, f"op-w13-{n:05d}", claimed_at)
        doc = record.mark_claimed(doc, n, claimed_at)
    for n in failed:
        doc = record.fail(doc, n, "revalidation_transient", _W13_PAST)
    for n in exhausted:
        for _ in range(record.MAX_ATTEMPTS):
            doc = record.fail(doc, n, "revalidation_transient", _W13_PAST)
    for n in in_backoff:
        doc = record.fail(
            doc, n, "revalidation_transient", CYCLE_NOW - timedelta(minutes=1)
        )
    if over is not None:
        first = doc.entries[claimed[0]]
        pad = record.STORE_SIZE_LIMIT + over - len(record.serialize_store(doc))
        assert pad > 0
        padded = replace(first, launch_cwd=first.launch_cwd + "a" * pad)
        doc = replace(doc, entries={**doc.entries, first.issue: padded})
    tmp_state.save(doc)
    if over is not None:
        size = (tmp_state.state_dir / "dispatch.json").stat().st_size
        assert size == record.STORE_SIZE_LIMIT + over


def _w13_file(tmp_state):
    return tmp_state.state_dir / "dispatch.json"


def test_a_cycle_over_the_limit_trims_and_warns_once__w13(
    tmp_path, tmp_state, gh_world
):
    _w13_seed(tmp_state, claimed=(500,), failed=(101, 102, 103), over=1)
    res, _ = _run(tmp_path, tmp_state, gh_world())  # discovery lists nothing
    assert res.exit_code == 0
    lines = _lines_of(tmp_state, res)
    [warning] = _warnings_of(lines, "store_size_limit")
    saved = _w13_file(tmp_state).stat().st_size
    assert saved <= record.STORE_SIZE_LIMIT
    assert (warning["store_bytes"], warning["trimmed_entries"]) == (saved, 3)
    assert lines[-2] == warning and lines[-1]["kind"] == "cycle"  # then the cycle line
    assert sorted(tmp_state.load().entries) == [500]


def test_a_discovered_past_backoff_failed_entry_survives_a_trim__w13(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    for n in range(
        1, 13
    ):  # 12 discovered issues; only MAX_CANDIDATES (10) are examined
        world.issue(n, assignees=["other-user"])
    _w13_seed(tmp_state, claimed=(500,), failed=(11, 12, 101), over=1)
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    [warning] = _warnings_of(_lines_of(tmp_state, res), "store_size_limit")
    assert warning["trimmed_entries"] == 1  # only issue 101 is absent from discovery
    stored = tmp_state.load().entries
    assert sorted(stored) == [11, 12, 500]  # 11 and 12 are discovered, so they stay
    assert {stored[11].state, stored[12].state} == {"failed"}


def test_an_empty_discovery_read_trims_eligible_entries__w13(
    tmp_path, tmp_state, gh_world
):
    _w13_seed(
        tmp_state,
        claimed=(500, 501),
        exhausted=(600,),
        in_backoff=(700,),
        failed=(101, 102),
        over=1,
    )
    before = tmp_state.load().entries
    res, _ = _run(tmp_path, tmp_state, gh_world())  # a successful read with no result
    assert res.exit_code == 0
    stored = tmp_state.load().entries
    assert sorted(stored) == [500, 501, 600, 700]  # every protected entry stays
    for n in (500, 501, 600, 700):
        assert stored[n] == before[n]
    [warning] = _warnings_of(_lines_of(tmp_state, res), "store_size_limit")
    assert warning["trimmed_entries"] == 2


def test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13(
    tmp_path, tmp_state, gh_world
):
    _w13_seed(tmp_state, claimed=(500,), in_backoff=(600,), over=1)
    before = tmp_state.load().entries
    res, _ = _run(tmp_path, tmp_state, gh_world())
    assert res.exit_code == 0 and res.reason == "cycle_complete"
    lines = _lines_of(tmp_state, res)
    assert _the_cycle_line(lines)["exit"] == 0
    [warning] = _warnings_of(lines, "store_size_limit")
    saved = _w13_file(tmp_state).stat().st_size
    assert saved > record.STORE_SIZE_LIMIT  # nothing could go, so it stays above
    assert (warning["store_bytes"], warning["trimmed_entries"]) == (saved, 0)
    assert tmp_state.load().entries == before


def test_a_dry_run_over_the_limit_writes_no_store__w13(tmp_path, tmp_state, gh_world):
    _w13_seed(tmp_state, claimed=(500,), failed=(101,), over=1)
    before = _w13_file(tmp_state).read_bytes()
    res, _ = _run(tmp_path, tmp_state, gh_world(), dry_run=True)
    assert res.exit_code == 0
    assert _w13_file(tmp_state).read_bytes() == before  # the real store is untouched
    assert _warnings_of(res.lines, "store_size_limit") == []


def test_a_failed_save_before_the_replace_keeps_the_old_file_and_logs_no_warning__w13(
    tmp_path, tmp_state, gh_world, monkeypatch, capsys
):
    _w13_seed(tmp_state, claimed=(500,), failed=(101,), over=1)
    before = _w13_file(tmp_state).read_bytes()

    def boom(*args, **kwargs):
        raise OSError("disk full")

    monkeypatch.setattr("superclaude.cli.swarm.atomic.write_prepared_bytes", boom)
    res, _ = _run(tmp_path, tmp_state, gh_world())
    assert (res.exit_code, res.reason) == (6, "state_dir_unwritable")
    assert _w13_file(tmp_state).read_bytes() == before  # the old bytes survive
    # audit.jsonl is empty on this path (stderr only), so only res.lines can show a
    # warning that was appended too early.
    assert _audit_lines(tmp_state) == []
    assert _warnings_of(res.lines, "store_size_limit") == []
    assert _stderr_fallback(capsys)["reason"] == "state_dir_unwritable"


def test_a_failed_discovery_over_a_clean_store_saves_nothing_and_warns_nothing__w13(
    tmp_path, tmp_state, gh_world
):
    _w13_seed(tmp_state, claimed=(500,), failed=(101,))  # a small, clean store
    before = _w13_file(tmp_state).read_bytes()
    res, _ = _run(tmp_path, tmp_state, gh_world().fail("discover", "timeout"))
    assert res.exit_code != 0  # discovery failed, so the cycle stopped
    assert _w13_file(tmp_state).read_bytes() == before  # nothing was saved
    assert _warnings_of(res.lines, "store_size_limit") == []


# W13 stage 2: the commit point compacts what a trim cannot drop


def test_a_cycle_over_the_limit_compacts_and_reports_the_count__w13s2(
    tmp_path, tmp_state, gh_world
):
    _w13_seed(
        tmp_state, claimed=(500, 501), exhausted=(600,), over=1, claimed_age_days=40
    )
    cap = record.day_cap_count(tmp_state.load(), CYCLE_NOW)
    res, _ = _run(tmp_path, tmp_state, gh_world())  # discovery lists nothing
    assert res.exit_code == 0
    lines = _lines_of(tmp_state, res)
    [warning] = _warnings_of(lines, "store_size_limit")
    saved = _w13_file(tmp_state).stat().st_size
    assert saved <= record.STORE_SIZE_LIMIT
    assert (
        warning["store_bytes"],
        warning["trimmed_entries"],
        warning["compacted_entries"],
    ) == (saved, 0, 3)
    assert lines[-2] == warning and lines[-1]["kind"] == "cycle"  # then the cycle line
    stored = tmp_state.load()
    assert stored.entries == {} and sorted(stored.completed) == [500, 501, 600]
    assert record.day_cap_count(stored, CYCLE_NOW) == cap


def test_a_tombstone_only_store_over_the_limit_is_compacted_to_a_row__w13s2(
    tmp_path, tmp_state, gh_world
):
    _w13_seed(tmp_state, claimed=(500,), exhausted=(600,), over=1)
    res, _ = _run(tmp_path, tmp_state, gh_world())  # tombstone 600 is absent
    assert res.exit_code == 0
    [warning] = _warnings_of(_lines_of(tmp_state, res), "store_size_limit")
    assert (warning["trimmed_entries"], warning["compacted_entries"]) == (0, 1)
    saved = _w13_file(tmp_state).stat().st_size
    assert saved <= record.STORE_SIZE_LIMIT and warning["store_bytes"] == saved
    stored = tmp_state.load()
    assert sorted(stored.completed) == [600] and sorted(stored.entries) == [500]
    assert stored.completed[600].kind == "exhausted"


def _w13s2_big_store(tmp_state) -> list[int]:
    """About 1,500 claimed entries 40 days old, 300 tombstones and protected entries of
    four kinds (launched, unknown, spawn_error, a failed one in backoff), over 1 MiB.
    Returns the issue numbers that must stay represented (every claimed and tombstone)."""
    doc = tmp_state.load()
    at = _PENDING_AT
    for n in range(1000, 2500):
        doc = record.mark_pending(doc, n, _ctx(), _W13S2_OLD)
        doc = record.mark_launched(doc, n, f"op-big-{n:05d}", _W13S2_OLD)
        doc = record.mark_claimed(doc, n, _W13S2_OLD)
    for n in range(5000, 5300):
        for _ in range(record.MAX_ATTEMPTS):
            doc = record.fail(doc, n, "revalidation_transient", _W13_PAST)
    for i in range(3):
        n = 3000 + i
        doc = record.mark_pending(doc, n, _ctx(), at)
        doc = record.mark_launched(doc, n, f"op-big-{n:05d}", at)
        n = 3010 + i
        doc = record.mark_pending(doc, n, _ctx(), at)
        doc = record.mark_unknown(doc, n, f"op-big-{n:05d}", at)
        n = 3020 + i
        doc = record.mark_pending(doc, n, _ctx(), at)
        doc = record.mark_spawn_error(doc, n, at)
        doc = record.fail(doc, 3030 + i, "revalidation_transient", CYCLE_NOW)
    tmp_state.save(doc)
    assert _w13_file(tmp_state).stat().st_size > record.STORE_SIZE_LIMIT
    return [*range(1000, 2500), *range(5000, 5300)]


def test_a_seeded_store_over_one_mib_is_trimmed_without_losing_a_blocker__w13s2(
    tmp_path, tmp_state, gh_world
):
    blockers = _w13s2_big_store(tmp_state)
    before = tmp_state.load()
    cap = record.day_cap_count(before, CYCLE_NOW)
    res, deps = _run(tmp_path, tmp_state, gh_world())  # every issue is absent
    assert res.exit_code == 0 and deps.launcher.calls == []
    [warning] = _warnings_of(_lines_of(tmp_state, res), "store_size_limit")
    saved = _w13_file(tmp_state).stat().st_size
    assert saved <= record.STORE_SIZE_LIMIT and warning["store_bytes"] == saved
    assert warning["compacted_entries"] == len(blockers)
    after = tmp_state.load()
    for n in blockers:  # the blocking issues are all still represented
        assert n in after.entries or n in after.completed
    for n in (*range(3000, 3003), *range(3010, 3013), *range(3020, 3023)):
        assert (
            after.entries[n] == before.entries[n]
        )  # every protected kind is as it was
    assert all(after.entries[n].state == "failed" for n in range(3030, 3033))
    assert record.day_cap_count(after, CYCLE_NOW) == cap


def test_a_protected_only_store_over_the_limit_reports_zero_counts__w13s2(
    tmp_path, tmp_state, gh_world
):
    _w13_seed(tmp_state, claimed=(500,), in_backoff=(600,), over=1)
    res, _ = _run(tmp_path, tmp_state, gh_world())
    assert res.exit_code == 0
    [warning] = _warnings_of(_lines_of(tmp_state, res), "store_size_limit")
    saved = _w13_file(tmp_state).stat().st_size
    assert saved > record.STORE_SIZE_LIMIT  # nothing could go or be compacted
    assert (
        warning["store_bytes"],
        warning["trimmed_entries"],
        warning["compacted_entries"],
    ) == (saved, 0, 0)
    assert tmp_state.load().completed == {}


def test_a_cycle_with_failed_discovery_compacts_nothing__w13s2(
    tmp_path, tmp_state, gh_world
):
    _w13_seed(tmp_state, claimed=(500,), exhausted=(600,), over=1, claimed_age_days=40)
    before = _w13_file(tmp_state).read_bytes()
    res, _ = _run(tmp_path, tmp_state, gh_world().fail("discover", "timeout"))
    assert res.exit_code != 0  # discovery failed, so the cycle stopped
    assert _w13_file(tmp_state).read_bytes() == before  # no store was written
    assert _warnings_of(res.lines, "store_size_limit") == []
    assert tmp_state.load().completed == {}


def test_a_dry_run_over_the_limit_compacts_and_writes_nothing__w13s2(
    tmp_path, tmp_state, gh_world
):
    _w13_seed(tmp_state, claimed=(500,), exhausted=(600,), over=1, claimed_age_days=40)
    before = _w13_file(tmp_state).read_bytes()
    res, _ = _run(tmp_path, tmp_state, gh_world(), dry_run=True)
    assert res.exit_code == 0
    assert _w13_file(tmp_state).read_bytes() == before
    assert _warnings_of(res.lines, "store_size_limit") == []
    assert tmp_state.load().completed == {}


def test_a_failed_save_logs_no_compaction_warning__w13s2(
    tmp_path, tmp_state, gh_world, capsys
):
    _w13_seed(tmp_state, claimed=(500,), exhausted=(600,), over=1, claimed_age_days=40)
    before = _w13_file(tmp_state).read_bytes()
    deps = gh_world().deps(tmp_path, tmp_state)
    deps = replace(deps, store=FailingStore(tmp_state, fail_saves=(1,)))
    res = cycle.run_cycle(deps, False)
    assert (res.exit_code, res.reason) == (6, "state_dir_unwritable")
    assert _w13_file(tmp_state).read_bytes() == before  # the old bytes survive
    # audit.jsonl is empty on this path (stderr only), so only res.lines can show a
    # warning that was appended too early.
    assert _warnings_of(res.lines, "store_size_limit") == []
    assert _stderr_fallback(capsys)["reason"] == "state_dir_unwritable"


# W13: what a trim must not change (launch safety, re-arm, replay)


def _w13_failed_for_9(
    tmp_path,
    gh_world,
    state,
    *,
    attempts,
    trim,
    failed_at=_T_OLD,
    clock=None,
    fail=False,
):
    """Issue 9 has a ``failed`` entry (``attempts`` attempts, written at ``failed_at``); with
    ``trim`` the real ``record.trim_store`` removes it first (limit 0, a complete empty read).
    Issue 9 then comes back and one cycle runs. Returns ``(result, deps, state)``."""
    doc = state.load()
    for _ in range(attempts):
        doc = record.fail(doc, 9, "revalidation_transient", failed_at)
    if trim:
        doc, removed, _ = record.trim_store(doc, frozenset(), CYCLE_NOW, 0)
        assert removed == (9,)
    state.save(doc)
    world = gh_world(clock=clock)
    world.issue(9)
    if fail:
        world.fail("reread", "timeout", n=9, times=None)
    res, deps = _run(tmp_path, state, world)
    return res, deps, state


def _w13_paired(tmp_path, tmp_state, gh_world, **kwargs):
    other = record.init_state(tmp_path / "state-b", FIXED_NOW)
    kept = _w13_failed_for_9(tmp_path, gh_world, other, trim=False, **kwargs)
    cut = _w13_failed_for_9(tmp_path, gh_world, tmp_state, trim=True, **kwargs)
    return kept, cut


def test_a_trim_launches_nothing_for_protected_entries__w13(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    for n in (1, 2, 3, 4, 5):
        world.issue(
            n
        )  # discovered and fully eligible: only its entry can stop a launch
    _seed(tmp_state, 1, "claimed", _PENDING_AT)
    _seed(tmp_state, 2, "launched", _PENDING_AT)
    _seed(tmp_state, 3, "unknown", _PENDING_AT)
    _seed(tmp_state, 4, "exhausted", _T_OLD)
    _seed(tmp_state, 5, "pending", _PENDING_AT)
    swept, _ = record.sweep(tmp_state.load(), _PENDING_AT)  # a stored pending_orphan
    tmp_state.save(swept)
    _w13_seed(tmp_state, claimed=(500,), failed=tuple(range(601, 641)), over=1)
    before = tmp_state.load().entries
    launcher = FakeLauncher()
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert res.exit_code == 0
    lines = _lines_of(tmp_state, res)
    assert sorted(_decisions(lines)) == [(n, "already_dispatched") for n in range(1, 6)]
    assert launcher.calls == [] and launcher.retry_calls == []
    [warning] = _warnings_of(lines, "store_size_limit")
    assert warning["trimmed_entries"] == 40
    after = tmp_state.load().entries
    assert sorted(after) == [1, 2, 3, 4, 5, 500]
    for n in (1, 2, 3, 4, 500):
        assert after[n] == before[n]
    assert (after[5].state, after[5].last_reason) == ("abandoned", "pending_orphan")


def test_the_first_returning_cycle_makes_the_same_launcher_calls__w13(
    tmp_path, tmp_state, gh_world
):
    (kept, kept_deps, kept_state), (cut, cut_deps, cut_state) = _w13_paired(
        tmp_path, tmp_state, gh_world, attempts=1
    )
    assert (kept.exit_code, cut.exit_code) == (0, 0)
    assert len(kept_deps.launcher.calls) == 1
    assert cut_deps.launcher.calls == kept_deps.launcher.calls
    assert cut_deps.launcher.operation_ids == kept_deps.launcher.operation_ids
    assert _decisions(_lines_of(cut_state, cut)) == [(9, "launched")]
    assert _decisions(_lines_of(kept_state, kept)) == [(9, "launched")]
    # Only this first returning cycle is claimed: the entries agree on what matters here.
    a, b = cut_state.load().entries[9], kept_state.load().entries[9]
    assert (a.state, a.launches, a.operation_id) == (
        b.state,
        b.launches,
        b.operation_id,
    )


def test_the_attempt_count_restart_is_the_documented_difference__w13(
    tmp_path, tmp_state, gh_world
):
    (kept, _, kept_state), (cut, _, cut_state) = _w13_paired(
        tmp_path, tmp_state, gh_world, attempts=2, fail=True
    )
    assert (kept.exit_code, cut.exit_code) == (7, 7)  # the same transient failure
    untrimmed = kept_state.load().entries[9]
    assert (untrimmed.state, untrimmed.last_reason) == (
        "abandoned",
        "attempts_exhausted",
    )  # the third failure writes the tombstone
    trimmed = cut_state.load().entries[9]
    assert (trimmed.state, trimmed.attempts) == ("failed", 1)  # the count restarted
    assert trimmed.last_reason == "revalidation_transient"


def test_a_clock_rollback_after_a_trim_pins_the_documented_behaviour__w13(
    tmp_path, tmp_state, gh_world
):
    removed_at = CYCLE_NOW  # 10:10 in the design's example; the backoff just ended
    res, deps, state = _w13_failed_for_9(
        tmp_path,
        gh_world,
        tmp_state,
        attempts=1,
        trim=True,
        failed_at=removed_at - record.BACKOFF,
        clock=FakeClock(removed_at - timedelta(minutes=1)),  # rediscovered at 10:09
    )
    # Documented: the first launch happens inside what would have been the backoff.
    # It is a first launch, not a duplicate, and nothing here claims the untrimmed
    # store behaves the same.
    assert res.exit_code == 0
    assert _decisions(_lines_of(state, res)) == [(9, "launched")]
    assert len(deps.launcher.calls) == 1
    assert state.load().entries[9].launches == 1


def test_the_rearm_still_works_after_a_trim__w13(tmp_path, tmp_state, gh_world):
    world = _world(gh_world)  # issue 9 moved to Implement by a person
    _claimed_run(tmp_state)
    _w13_seed(tmp_state, claimed=(500,), failed=(601, 602, 603), over=1)
    before = tmp_state.load()
    cap = record.day_cap_count(before, CYCLE_NOW)
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]  # one launch, once
    [warning] = _warnings_of(lines, "store_size_limit")
    assert warning["trimmed_entries"] == 3
    after = tmp_state.load()
    assert sorted(after.entries) == [9, 500]  # only the three failed entries went
    assert after.rearmed == {9: CYCLE_NOW}
    trimmed_before, removed, _ = record.trim_store(before, frozenset({9}), CYCLE_NOW, 0)
    assert removed == (601, 602, 603)
    assert record.day_cap_count(trimmed_before, CYCLE_NOW) == cap  # the trim adds none
    assert record.day_cap_count(after, CYCLE_NOW) == cap + 1  # only the launch itself


def test_the_unknown_replay_still_runs_after_a_trim__w13(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9)
    _seed_unknown(tmp_state, world)
    _w13_seed(tmp_state, claimed=(500,), failed=(601, 602, 603), over=1)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, "retry_launched")]
    assert len(launcher.retry_calls) == 1 and launcher.calls == []
    [warning] = _warnings_of(lines, "store_size_limit")
    assert warning["trimmed_entries"] == 3
    stored = tmp_state.load().entries
    assert sorted(stored) == [9, 500]
    assert (stored[9].state, stored[9].last_reason) == ("launched", "retry_launched")


# ------------------------------- W13 stage 2: a row turns back into its entry (issue 821)

_W13S2_OLD = CYCLE_NOW - timedelta(days=40)  # old enough for a claimed entry to compact


def _w13s2_rows(tmp_state, *, claimed=(), exhausted=()) -> None:
    """Store the given issues as compact rows: a claimed entry 40 days old, a tombstone."""
    for n in claimed:
        _seed(tmp_state, n, "claimed", _W13S2_OLD)
    for n in exhausted:
        _seed(tmp_state, n, "exhausted", _W13_PAST)
    doc, done, _ = record.compact_store(tmp_state.load(), frozenset(), CYCLE_NOW, 0)
    assert done == tuple(sorted((*claimed, *exhausted)))
    tmp_state.save(doc)
    stored = tmp_state.load()
    assert sorted(stored.completed) == sorted((*claimed, *exhausted))
    assert not set(stored.completed) & set(stored.entries)


def test_an_examined_issue_with_a_row_gets_its_entry_back__w13s2(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)  # the claimed one: one Project read, then it stays dispatched
    world.issue(10)  # the tombstone
    _w13s2_rows(tmp_state, claimed=(9,), exhausted=(10,))
    before = tmp_state.load().completed
    assert sorted(before) == [9, 10] and 9 not in tmp_state.load().entries
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(_lines_of(tmp_state, res)) == [
        (9, "already_dispatched"),
        (10, "already_dispatched"),
    ]
    saved = tmp_state.load()
    assert saved.completed == {}  # both rows are gone
    claimed, tombstone = saved.entries[9], saved.entries[10]
    assert claimed.state == "claimed" and claimed.updated_at == before[9].since
    assert tombstone.state == "abandoned"
    assert tombstone.last_reason == "attempts_exhausted"
    assert deps.launcher.calls == []


def test_an_unexamined_discovered_row_stays__w13s2(tmp_path, tmp_state, gh_world):
    world = gh_world()
    for n in range(
        1, 13
    ):  # 12 discovered issues; only MAX_CANDIDATES (10) are examined
        world.issue(n, assignees=["other-user"])
    _w13s2_rows(tmp_state, exhausted=(3, 12))
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    decided = [n for n, _ in _decisions(_lines_of(tmp_state, res))]
    assert 3 in decided and 12 not in decided  # 12 is past the cut
    saved = tmp_state.load()
    assert sorted(saved.completed) == [
        12
    ]  # the examined one came back, the other stays
    assert sorted(saved.entries) == [3]


def test_a_dry_run_turns_the_row_back_in_memory_and_writes_nothing__w13s2(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    _w13s2_rows(tmp_state, claimed=(9,))
    before = _w13_file(tmp_state).read_bytes()
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    assert res.exit_code == 0
    assert _decisions(res.lines) == [(9, "already_dispatched")]  # it was examined
    assert _w13_file(tmp_state).read_bytes() == before  # and nothing was written
    assert sorted(tmp_state.load().completed) == [9]


def test_the_unknown_replay_still_runs_with_rows_present__w13s2(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9)
    _seed_unknown(tmp_state, world)
    _w13s2_rows(tmp_state, claimed=(500,), exhausted=(600,))
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]
    assert len(launcher.retry_calls) == 1 and launcher.calls == []
    stored = tmp_state.load()
    assert sorted(stored.completed) == [500, 600]  # rows of undiscovered issues stay
    assert (stored.entries[9].state, stored.entries[9].last_reason) == (
        "launched",
        "retry_launched",
    )


def test_status_counts_rows_as_the_entries_they_stand_for__w13s2(tmp_state):
    _seed(tmp_state, 9, "claimed", _W13S2_OLD)
    _seed(tmp_state, 10, "exhausted", _W13_PAST)
    store = _status_store(tmp_state)
    before = cycle.status_report(store, None, CYCLE_NOW)
    assert before["counts"] == {"claimed": 1, "abandoned": 1}
    doc, done, _ = record.compact_store(tmp_state.load(), frozenset(), CYCLE_NOW, 0)
    assert done == (9, 10)
    tmp_state.save(doc)
    stored = tmp_state.load()  # both are rows now, and no entry is left
    assert sorted(stored.completed) == [9, 10] and stored.entries == {}
    after = cycle.status_report(store, None, CYCLE_NOW)
    assert after["counts"] == before["counts"]
    assert after == before  # nothing else in the report differs


def test_slo_stale_count_ignores_rows__w13s2(tmp_state):
    _seed(tmp_state, 8, "unknown", CYCLE_NOW - timedelta(days=2))  # stale: over 24 h
    log = audit.AuditLog(tmp_state.state_dir)
    before = cycle.slo_report(tmp_state, log, CYCLE_NOW)
    assert before["stale_count"] == 1
    _w13s2_rows(tmp_state, claimed=(9,), exhausted=(10,))
    after = cycle.slo_report(tmp_state, log, CYCLE_NOW)
    assert after["stale_count"] == 1  # a row is never stale
    assert sorted(tmp_state.load().completed) == [9, 10]


# ---------------- W13 stage 2: a row refuses and re-arms like the full entry (issue 821)


def _aged_claimed_run(tmp_state, days=40):
    """The store after a first run that ended ``days`` days ago: a ``claimed`` entry."""
    at = CYCLE_NOW - timedelta(days=days)
    _seed(tmp_state, 9, "launched", at)
    doc = record.mark_claimed(tmp_state.load(), 9, at + timedelta(minutes=1))
    tmp_state.save(record.set_seen_status(doc, 9, "In review", _SEEN_AT))


def _aged_tombstone(tmp_state, days=40):
    _seed(tmp_state, 9, "exhausted", CYCLE_NOW - timedelta(days=days))


def _w13s2_pair(tmp_path, tmp_state, seed):
    """Two stores seeded alike: ``full`` keeps the entry, ``row`` holds its compact row."""
    full = record.init_state(tmp_path / "state-b", FIXED_NOW)
    seed(full)
    seed(tmp_state)
    doc, done, _ = record.compact_store(tmp_state.load(), frozenset(), CYCLE_NOW, 0)
    assert done == (9,)
    tmp_state.save(doc)
    assert sorted(tmp_state.load().completed) == [9] and not tmp_state.load().entries
    assert 9 in full.load().entries and not full.load().completed
    return full, tmp_state


def _w13s2_both(tmp_path, pair, make_world):
    """Run one cycle on each store of the pair; return ``[(result, deps, state)]``."""
    out = []
    for state in pair:
        res, deps = _run(tmp_path, state, make_world())
        out.append((res, deps, state))
    return out


def test_a_compacted_tombstone_refuses_like_the_full_one__w13s2(
    tmp_path, tmp_state, gh_world
):
    def eligible():
        world = gh_world()
        world.issue(9)  # approved and fully eligible: only the stored entry can stop it
        return world

    pair = _w13s2_pair(tmp_path, tmp_state, _aged_tombstone)
    (full, full_deps, full_state), (row, row_deps, row_state) = _w13s2_both(
        tmp_path, pair, eligible
    )
    assert (full.exit_code, row.exit_code) == (0, 0)
    pairs = _decisions(_lines_of(full_state, full))
    assert pairs == [(9, "already_dispatched")]
    assert _decisions(_lines_of(row_state, row)) == pairs  # (issue, reason) pairs
    assert full_deps.launcher.calls == [] and row_deps.launcher.calls == []
    a, b = full_state.load(), row_state.load()
    assert a.rearmed == b.rearmed == {}
    assert record.day_cap_count(a, CYCLE_NOW) == record.day_cap_count(b, CYCLE_NOW)
    assert b.completed == {} and 9 in b.entries  # the entry is back, the row is gone
    assert (b.entries[9].state, b.entries[9].attempts, b.entries[9].last_reason) == (
        a.entries[9].state,
        a.entries[9].attempts,
        a.entries[9].last_reason,
    )


def test_a_compacted_claimed_entry_is_not_launched_again__w13s2(
    tmp_path, tmp_state, gh_world
):
    def eligible():
        world = gh_world()
        world.issue(9)  # approved and fully eligible, Status Research
        return world

    pair = _w13s2_pair(tmp_path, tmp_state, _aged_claimed_run)
    (full, full_deps, full_state), (row, row_deps, row_state) = _w13s2_both(
        tmp_path, pair, eligible
    )
    pairs = _decisions(_lines_of(full_state, full))
    assert pairs == [(9, "already_dispatched")]
    assert _decisions(_lines_of(row_state, row)) == pairs
    assert full_deps.launcher.calls == [] and row_deps.launcher.calls == []
    after, kept = row_state.load(), full_state.load()
    assert after.completed == {} and after.entries[9].state == "claimed"
    assert after.rearmed == kept.rearmed == {}
    assert record.day_cap_count(after, CYCLE_NOW) == record.day_cap_count(
        kept, CYCLE_NOW
    )


def test_the_rearm_after_a_compaction_launches_once_with_the_same_floor__w13s2(
    tmp_path, tmp_state, gh_world
):
    pair = _w13s2_pair(tmp_path, tmp_state, _aged_claimed_run)
    (full, full_deps, full_state), (row, row_deps, row_state) = _w13s2_both(
        tmp_path,
        pair,
        lambda: _world(gh_world),  # a person moved issue 9 to Implement
    )
    pairs = _decisions(_lines_of(full_state, full))
    assert pairs == [(9, "launched")]
    assert _decisions(_lines_of(row_state, row)) == pairs
    assert _prompts(full_deps) == _prompts(row_deps) == [_PROMPT]  # once, once
    a, b = full_state.load(), row_state.load()
    assert a.rearmed == b.rearmed == {9: CYCLE_NOW}
    assert record.day_cap_count(a, CYCLE_NOW) == record.day_cap_count(b, CYCLE_NOW)
    assert b.completed == {} and b.entries[9].state == a.entries[9].state == "launched"


def test_a_reset_tombstone_row_lets_the_issue_launch_again__w13s2(
    tmp_path, tmp_state, gh_world
):
    _aged_tombstone(tmp_state)
    doc, done, _ = record.compact_store(tmp_state.load(), frozenset(), CYCLE_NOW, 0)
    assert done == (9,)
    tmp_state.save(record.reset_entry(doc, 9, CYCLE_NOW))  # what `reset 9` does
    stored = tmp_state.load()
    assert 9 not in stored.completed and 9 not in stored.entries  # the row is gone
    world = gh_world()
    world.issue(9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]  # treated as new
    assert len(deps.launcher.calls) == 1
    assert tmp_state.load().entries[9].state == "launched"


# -- roles only and the retired source in a full cycle (issue 1715) ----------------


def test_a_cycle_on_the_ignored_source_reads_no_list_and_no_saved_copy(
    tmp_path, tmp_state, gh_world
):
    (tmp_path / "wt").mkdir()
    path = _write_config(
        tmp_path,
        drop=("approvers_file",),
        enabled=True,
        approvers_source=SOURCE,
        approver_roles="on",
        state_dir=str(tmp_path / "state"),
    )
    config = cycle.load_config(path)
    copy = config.state_dir / cycle.APPROVERS_CACHE_FILE
    saved = {
        "schema": 1,
        "source": SOURCE,
        "commit": "a" * 40,
        "fetched_at": format_utc(FIXED_NOW),
        "text": f"{APPROVER_ID}\n",  # a local edit must add no approver
    }
    copy.write_text(json.dumps(saved), encoding="utf-8")
    copy.chmod(0o600)
    world = gh_world(config=config, account_id=OWN_ID + 1)
    _Roles(world)
    world.issue(9, events=_ev(world))
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.exit_code == 0
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "not_approved")]
    assert not [a for a in world.gh_argvs if any("object(expression" in x for x in a)]


@pytest.mark.parametrize("dry_run", [False, True])
def test_a_role_only_approver_is_refused_once_the_role_is_gone(
    tmp_path, tmp_state, gh_world, dry_run
):
    world, roles = _roles_world(
        gh_world, tmp_path, maintain=[_ROLE_ONLY], approvers_file=None
    )
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    res, _ = _run(tmp_path, tmp_state, world, dry_run=dry_run)
    wanted = (9, "launched")
    assert res.would_launch == 9 if dry_run else wanted in _decisions(res.lines)
    roles.maintain = []
    world.issue(10, events=_ev(world, approver=_ROLE_ONLY))
    world.clock.advance(60)
    res, _ = _run(tmp_path, tmp_state, world, dry_run=dry_run)
    assert (10, "not_approved") in _decisions(res.lines)


@pytest.mark.parametrize(
    ("admin", "allowed", "launched"),
    [
        ((), True, False),  # write access only
        ((OWN_ID,), True, True),
        ((OWN_ID,), False, False),
    ],
)
def test_the_launch_account_on_a_roles_only_config_needs_its_own_role(
    tmp_path, tmp_state, gh_world, admin, allowed, launched
):
    world, _ = _roles_world(
        gh_world,
        tmp_path,
        admin=admin,
        approvers_file=None,
        approval_launch_account_allowed=allowed,
    )
    world.issue(9, events=_ev(world, approver=OWN_ID))
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.launched_issue == 9) is launched


# -- a roles-only cycle with no readable role list (issue 1715) --------------------


def _cannot_list_roster():
    return command_result(
        stderr=load_fixture("gh_stderr_http_403_plain.json")["stderr"], returncode=1
    )


def _roles_only_world(gh_world, tmp_path):
    world, roles = _roles_world(
        gh_world, tmp_path, maintain=[_ROLE_ONLY], approvers_file=None
    )
    world.issue(9, events=_ev(world, approver=_ROLE_ONLY))
    return world, roles


@pytest.mark.parametrize("dry_run", [False, True])
@pytest.mark.parametrize(
    ("failure", "code", "reason"),
    [
        (_unreadable_roster, 3, "approvers_unreadable"),
        (_cannot_list_roster, 3, "approvers_unreadable"),
        (_rate_limited_roster, 5, "rate_limited"),
    ],
)
def test_a_roles_only_cycle_stops_when_the_role_list_cannot_be_read(
    tmp_path, tmp_state, gh_world, failure, code, reason, dry_run
):
    world, roles = _roles_only_world(gh_world, tmp_path)
    roles.fail = failure()
    _seed(tmp_state, 8, "pending", world.clock.now())  # an old entry to clean up
    res, deps = _run(tmp_path, tmp_state, world, dry_run=dry_run)
    assert (res.exit_code, res.reason) == (code, reason)
    assert res.launched_issue is None and res.would_launch is None
    assert deps.launcher.calls == []
    assert _decisions(res.lines) == [(8, "pending_orphan")]  # cleanup ran first
    assert _entry(tmp_state, 8).state == ("pending" if dry_run else "abandoned")
    assert _discover_argv(world) not in world.gh_argvs  # no issue was looked for
    assert not [a for a in world.gh_argvs if any("/events" in x for x in a)]
    (warning,) = _roles_warnings(res.lines)
    waits = code == 5
    assert warning.get("wait_s") == (120 if waits else None)
    stored = tmp_state.load().next_permitted_at
    if waits and not dry_run:
        assert stored == world.clock.now() + timedelta(seconds=120)
    else:
        assert stored is None
    # a good read after the wait approves the same issue
    roles.fail = None
    world.clock.advance(121)
    res, _ = _run(tmp_path, tmp_state, world, dry_run=dry_run)
    assert res.would_launch == 9 if dry_run else res.launched_issue == 9


def test_a_clamped_role_wait_is_stored_and_reported_as_clamped(
    tmp_path, tmp_state, gh_world
):
    world, roles = _roles_only_world(gh_world, tmp_path)
    roles.fail = role_reply(
        {"message": "API rate limit exceeded"},
        ["Retry-After: 99999"],
        status="HTTP/2.0 403 Forbidden",
        returncode=1,
        stderr=_ROLE_RATE_STDERR,
    )
    res, _ = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (5, "rate_limit_clamped")
    (warning,) = _roles_warnings(res.lines)
    assert warning["wait_s"] == 3600
    assert tmp_state.load().next_permitted_at == world.clock.now() + timedelta(
        seconds=3600
    )


# ==============================================================================
# Cancelled approvals in the result (issue 775): the cycle only reports them
# ==============================================================================

_FOREIGN_COMMENT = {
    "comments": [
        {
            "id": 5,
            "author": "other-user",
            "created_at": _AFTER_APPROVAL,
            "edited_at": None,
        }
    ]
}


def test_a_cancelled_approval_is_returned_and_the_cycle_runs_the_same_commands__i775(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, edits=_FOREIGN_COMMENT)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "edited_after_approval")]
    assert res.exit_code == 0 and deps.launcher.calls == []
    assert res.cancelled_approvals == ((9, _APPROVAL_ID),)
    assert res.own_login == OWN_LOGIN
    # the reads of the skip as before this change, and no write of any kind
    assert _reads(world, 9) == ["comments", "events", "edits"]
    assert not any("POST" in argv for argv in world.gh_argvs)
    assert not (tmp_state.state_dir / "approval-cancelled.json").exists()


def test_a_cycle_without_a_cancelled_approval_returns_none__i775(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    res, _ = _run(tmp_path, tmp_state, world)
    assert res.launched_issue == 9
    assert res.cancelled_approvals == () and res.own_login == OWN_LOGIN


def test_the_retry_recheck_reports_no_cancelled_approval__i775(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9, listed=0, edits=_FOREIGN_COMMENT)
    _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "edited_after_approval")]
    assert res.cancelled_approvals == ()


def test_a_claimed_issue_rearmed_and_then_found_cancelled_is_returned__i775(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world)
    _claimed_run(tmp_state)
    _edited_after_approval(world)
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "edited_after_approval")]
    assert deps.launcher.calls == []
    assert res.cancelled_approvals == ((9, _APPROVAL_ID),)


def test_run_cycle_without_a_deadline_behaves_as_with_a_fresh_one__i775(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, edits=_FOREIGN_COMMENT)
    deps = world.deps(tmp_path, tmp_state)
    plain = cycle.run_cycle(deps, False)
    calls = len(world.runner.calls)
    world.clock.advance(60)
    given = cycle.run_cycle(deps, False, cycle.Deadline(deps.clock))
    assert (given.exit_code, given.reason) == (plain.exit_code, plain.reason)
    assert given.cancelled_approvals == plain.cancelled_approvals
    assert len(world.runner.calls) == 2 * calls
    # a deadline that started earlier is the one the cycle uses
    old = cycle.Deadline(deps.clock)
    world.clock.advance(cycle.DEADLINE_TOTAL_S)
    late = cycle.run_cycle(deps, False, old)
    assert late.reason == "gh_timeout" and late.cancelled_approvals == ()
    assert len(world.runner.calls) == 2 * calls


def _clamp_by_call(tmp_path, tmp_state, gh_world):
    world = gh_world()
    world.issue(9)
    world.fail("events", "rate", n=9)
    return world, lambda: _run(tmp_path, tmp_state, world)[0]


def _clamp_by_login(tmp_path, tmp_state, gh_world):
    world = gh_world()
    world.issue(9)
    world.fail(
        "user",
        command_result(
            stdout="HTTP/2.0 429 Too Many Requests\n\n{}",
            stderr="gh: API rate limit exceeded (HTTP 429)",
            returncode=1,
        ),
    )
    return world, lambda: _run(tmp_path, tmp_state, world)[0]


def _clamp_by_role_read(tmp_path, tmp_state, gh_world):
    world, roles = _roles_only_world(gh_world, tmp_path)
    roles.fail = role_reply(
        {"message": "API rate limit exceeded"},
        ["Retry-After: 99999"],
        status="HTTP/2.0 403 Forbidden",
        returncode=1,
        stderr=_ROLE_RATE_STDERR,
    )
    return world, lambda: _run(tmp_path, tmp_state, world)[0]


def _clamp_by_notice(tmp_path, tmp_state, gh_world):
    world = gh_world()
    world.issue(9)

    def first():
        notice._store_wait(tmp_state, world.clock.now())

    return world, first


@pytest.mark.parametrize(
    "writer", [_clamp_by_call, _clamp_by_login, _clamp_by_role_read, _clamp_by_notice]
)
def test_a_guessed_wait_never_becomes_the_account_wait(
    tmp_path, tmp_state, gh_world, writer
):
    """C-0444: two sweeps after each writer of a guessed wait."""
    world, first = writer(tmp_path, tmp_state, gh_world)
    clamped = first()
    assert clamped is None or clamped.reason == "rate_limit_clamped"
    fleet = dispatch_tests.World(
        tmp_path / "fleet", dispatch_tests.NAMES[:3], FakeClock(CYCLE_NOW)
    )
    dispatch_tests.prepare(fleet)
    for _ in range(2):
        world.clock.advance(60)
        res = _run(tmp_path, tmp_state, world)[0]  # still inside the wait
        assert res.reason == "rate_limit_clamped"
        fleet.child("Alpha", stdout=f"cycle: {res.reason}\nexit: 5\n", code=5)
        out = dispatch_tests.sweep(fleet)
        assert out.waiting_until is None
        assert sorted(c.name for c in out.children) == ["Alpha", "Beta", "Gamma"]
    assert not dispatch_tests._wait_file(fleet).exists()


# ==============================================================================
# Issue 999: an issue with an open blocker is not launched
# ==============================================================================


def _blocker_warnings(lines) -> list[int]:
    return [
        w["issue"]
        for w in _of_kind(lines, "warning")
        if w["reason"] == "blockers_unreadable"
    ]


@pytest.mark.parametrize(
    "blockers", [["open"], ["closed", "open"]], ids=["open", "one-of-two-open"]
)
def test_an_open_blocker_skips_the_launch__i999(
    tmp_path, tmp_state, gh_world, blockers
):
    world = gh_world()
    world.issue(9, blockers=blockers)
    consumed = tmp_state.load().consumed_log
    res, deps = _run(tmp_path, tmp_state, world)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, "blocked")]
    assert _the_cycle_line(lines)["blocker_reads"] == 1
    assert _reads(world, 9) == [*_FULL_READS, "blockers"]
    assert cycle.exit_for("blocked") == 0
    assert deps.launcher.calls == [] and res.launched_issue is None
    doc = tmp_state.load()
    assert 9 not in doc.entries
    assert doc.consumed_log == consumed
    assert doc.considered == {9: CYCLE_NOW}


def test_the_same_store_launches_once_the_blocker_closes__i999(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, blockers=["open"])
    for seconds in (0, 60):
        world.clock.advance(seconds)
        res, deps = _run(tmp_path, tmp_state, world)
        assert _decisions(_lines_of(tmp_state, res)) == [(9, "blocked")]
        assert deps.launcher.calls == []
    world.clock.advance(60)
    world.update(9, blockers=["closed"])
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, "launched")]
    assert _the_cycle_line(lines)["blocker_reads"] == 2
    assert _blocker_warnings(lines) == []
    assert len(deps.launcher.calls) == 1
    assert _entry(tmp_state, 9).state == "launched"


def test_a_blocked_first_candidate_leaves_the_second_to_launch__i999(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, blockers=["open"])
    world.issue(10)
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, "blocked"), (10, "launched")]
    assert _the_cycle_line(lines)["blocker_reads"] == 3
    assert res.launched_issue == 10 and len(deps.launcher.calls) == 1
    assert _entry(tmp_state, 9) is None


@pytest.mark.parametrize(
    ("blockers", "reason", "would"),
    [(["open"], "blocked", None), ([], "launched", 9)],
    ids=["blocked", "clear"],
)
def test_a_dry_run_reads_blockers_once_and_leaves_the_store__i999(
    tmp_path, tmp_state, gh_world, blockers, reason, would
):
    world = gh_world()
    world.issue(9, blockers=blockers)
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world, dry_run=True)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, reason)]
    assert res.would_launch == would and deps.launcher.calls == []
    assert _the_cycle_line(lines)["blocker_reads"] == 1
    assert _reads(world, 9).count("blockers") == 1
    assert tmp_state.load() == before


def test_a_blocker_added_before_the_re_read_stops_the_launch__i999(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9)
    world.issue(10)
    _on_nth(world, "blockers", 9, 2, lambda: world.update(9, blockers=["open"]))
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines) == [(9, "blocked")]
    assert _reads(world, 9)[-1] == "blockers"
    assert _reads(world, 9).count("blockers") == 2
    assert _the_cycle_line(lines)["blocker_reads"] == 2
    assert _reads(world, 10) == []  # the cycle starts nothing else
    assert deps.launcher.calls == [] and _entry(tmp_state, 9) is None


@pytest.mark.parametrize("read", [1, 2], ids=["first-read", "re-read"])
def test_a_blocked_re_arm_is_undone_and_launches_after_the_blocker_closes__i999(
    tmp_path, tmp_state, gh_world, read
):
    world = _world(gh_world)
    _on_nth(world, "blockers", 9, read, lambda: world.update(9, blockers=["open"]))
    seeded = _claimed_run(tmp_state)
    before = tmp_state.load()
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "blocked")]
    assert deps.launcher.calls == []
    _untouched(tmp_state, seeded, before)
    world.clock.advance(60)
    world.update(9, blockers=[])
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]


def test_a_blocked_implement_seen_in_backlog_launches_after_the_blocker_closes__i999(
    tmp_path, tmp_state, gh_world
):
    world = _world(gh_world, status="Backlog", markers=[], blockers=["open"])
    res, deps = _run(tmp_path, tmp_state, world)  # an earlier cycle sees Backlog
    assert deps.launcher.calls == []
    assert tmp_state.load().seen_status[9][0] == "Backlog"
    world.clock.advance(60)
    _status(world, "Implement")
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "blocked")]
    assert deps.launcher.calls == []
    assert tmp_state.load().seen_status[9][0] == "Backlog"
    world.clock.advance(60)
    world.update(9, blockers=["closed"])
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
    assert _prompts(deps) == [_PROMPT]


def test_a_failed_entry_whose_wait_ended_stays_as_it_is_while_blocked__i999(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, blockers=["open"])
    seeded = _seed(tmp_state, 9, "failed", CYCLE_NOW - timedelta(days=1))
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "blocked")]
    assert deps.launcher.calls == [] and _entry(tmp_state, 9) == seeded


def test_a_claim_marker_is_still_recorded_on_a_blocked_issue__i999(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, blockers=["open"], markers=[_mark(_T_MARK)])
    res, deps = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    assert deps.launcher.calls == [] and _entry(tmp_state, 9).state == "claimed"


_UNREADABLE_BLOCKERS = {
    "refused": command_result(stderr="gh: Forbidden (HTTP 403)", returncode=1),
    "missing": command_result(stderr="gh: Not Found (HTTP 404)", returncode=1),
    "malformed": "non_json",
    "timeout": "timeout",
    "server-error": command_result(stderr="gh: Bad Gateway (HTTP 502)", returncode=1),
    "too-many-pages": None,
}


@pytest.mark.parametrize("shape", list(_UNREADABLE_BLOCKERS))
def test_an_unreadable_blocker_list_starts_with_one_warning__i999(
    tmp_path, tmp_state, gh_world, shape
):
    world = gh_world()
    how = _UNREADABLE_BLOCKERS[shape]
    if how is None:  # five full pages: the page cap
        world.issue(9, blockers=["closed"] * (github.PAGE_SIZE * github.PAGE_CAP))
    else:
        world.issue(9)
        world.fail("blockers", how, 9, times=None)
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert (res.exit_code, res.reason) == (0, "cycle_complete")
    assert _decisions(lines) == [(9, "launched")]
    assert _blocker_warnings(lines) == [9]
    assert _the_cycle_line(lines)["blocker_reads"] == _reads(world, 9).count("blockers")
    assert len(deps.launcher.calls) == 1


@pytest.mark.parametrize("after", [0, 1], ids=["first-read", "re-read"])
def test_a_throttled_blocker_read_stops_the_run__i999(
    tmp_path, tmp_state, gh_world, after
):
    world = gh_world()
    world.issue(9)
    world.issue(10)
    world.fail("blockers", "rate", 9, after=after)
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert res.reason == "rate_limit_clamped"
    assert _decisions(lines) == [] and _reads(world, 10) == []
    assert _the_cycle_line(lines)["blocker_reads"] == after + 1
    assert deps.launcher.calls == [] and _entry(tmp_state, 9) is None


def test_a_spent_budget_at_the_first_blocker_read_starts_nothing__i999(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issues_from(range(1, 6), items=[{"status": "In progress"}])  # 5 x 5 = 25
    world.issue(6)  # its five checks use the last ordinary calls
    res, deps = _run(tmp_path, tmp_state, world)
    lines = _lines_of(tmp_state, res)
    assert _decisions(lines)[-1] == (6, "budget_exhausted")
    assert _reads(world, 6) == _FULL_READS
    assert _the_cycle_line(lines)["blocker_reads"] == 0
    assert _blocker_warnings(lines) == []
    assert 6 not in tmp_state.load().considered
    assert deps.launcher.calls == [] and _entry(tmp_state, 6) is None


def test_a_blocked_unknown_entry_keeps_its_one_retry__i999(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9, blockers=["open"])
    seeded = _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    assert (9, "blocked") in _decisions(_lines_of(tmp_state, res))
    assert launcher.retry_calls == [] and _entry(tmp_state, 9) == seeded
    world.update(9, blockers=["closed"])
    res, _ = _again(tmp_path, tmp_state, world, launcher)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "retry_launched")]
    assert len(launcher.retry_calls) == 1


def test_a_blocked_retry_gives_up_the_one_re_check_once_marked__i999(
    tmp_path, tmp_state, gh_world, gate_open
):
    """The lowest-numbered due entry takes each cycle's one re-check until marked."""
    world = gh_world()
    world.issue(9, blockers=["open"])
    world.issue(10)
    _seed_unknown(tmp_state, world, 9)
    _seed_unknown(tmp_state, world, 10)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    for seconds in (0, 3600):  # the second of these cycles also marks issue 9
        res, _ = _again(tmp_path, tmp_state, world, launcher, seconds)
        assert (9, "blocked") in _decisions(_lines_of(tmp_state, res))
        assert "reread" not in _reads(world, 10)
    assert record.is_blocked_entry(_entry(tmp_state, 9))
    res, _ = _again(tmp_path, tmp_state, world, launcher)
    assert (10, "retry_launched") in _decisions(_lines_of(tmp_state, res))
    assert len(launcher.retry_calls) == 1
    assert record.is_blocked_entry(_entry(tmp_state, 9))


def test_an_unreadable_blocker_list_lets_the_retry_go_on__i999(
    tmp_path, tmp_state, gh_world, gate_open
):
    world = gh_world()
    world.issue(9)
    world.fail("blockers", "failed", 9, times=None)
    _seed_unknown(tmp_state, world)
    launcher = FakeLauncher(retry_outcomes=[_replied()])
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    lines = _lines_of(tmp_state, res)
    assert (9, "retry_launched") in _decisions(lines)
    assert _blocker_warnings(lines) == [9]
    assert len(launcher.retry_calls) == 1


# -- the hand-back: mark a started claim that a blocker stopped (issue 999) ---

_DUE_AT = CYCLE_NOW - timedelta(hours=2)  # a seeded start older than the lease
_PAST_LEASE = 61 * 60


def _due_unknown(tmp_state, gh_world, **spec):
    """Issue 9 with a two-hour-old ``unknown`` start; blocked unless ``spec`` says."""
    world = gh_world()
    world.issue(9, **{"blockers": ["open"], **spec})
    return world, _seed(tmp_state, 9, "unknown", _DUE_AT)


@pytest.mark.parametrize(
    ("outcome", "started"),
    [(launched_outcome, "launched"), (unknown_outcome, "unknown")],
    ids=["good-reply", "unclear-reply"],
)
def test_a_claim_stopped_by_a_blocker_gives_its_start_back__i999(
    tmp_path, tmp_state, gh_world, outcome, started
):
    world = gh_world()
    world.issue(9)
    launcher = FakeLauncher([outcome()])
    _run(tmp_path, tmp_state, world, launcher=launcher)
    assert _entry(tmp_state, 9).state == started
    assert record.day_cap_count(tmp_state.load(), world.clock.now()) == 1
    world.update(9, blockers=["open"])  # the claim session stops on it
    res, _ = _again(tmp_path, tmp_state, world, launcher, _PAST_LEASE)
    lines = _lines_of(tmp_state, res)
    # a good reply's expired lease is swept first, in the same cycle
    swept = [(9, "claim_not_observed")] if started == "launched" else []
    assert _decisions(lines) == [*swept, (9, "blocked")]
    assert _of_kind(lines, "decision")[-1]["state"] == "abandoned"
    assert _the_cycle_line(lines)["blocker_reads"] == 1
    entry = _entry(tmp_state, 9)
    assert (entry.state, entry.last_reason) == ("abandoned", "blocked")
    assert record.day_cap_count(tmp_state.load(), world.clock.now()) == 0
    assert len(launcher.calls) == 1


def test_a_marked_entry_stays_blocked_after_the_blocker_closes__i999(
    tmp_path, tmp_state, gh_world, gate_open
):
    world, _ = _due_unknown(tmp_state, gh_world)
    launcher = FakeLauncher()
    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
    marked = _entry(tmp_state, 9)
    assert marked.last_reason == "blocked"
    world.update(9, blockers=["closed"])
    for seconds in (300, 48 * 3600):
        res, _ = _again(tmp_path, tmp_state, world, launcher, seconds)
        lines = _lines_of(tmp_state, res)
        assert _decisions(lines) == [(9, "blocked")]
        assert _the_cycle_line(lines)["blocker_reads"] == 0
        assert _entry(tmp_state, 9) == marked
    assert launcher.calls == [] and launcher.retry_calls == []


def test_a_blocker_closed_after_the_start_marks__i999(tmp_path, tmp_state, gh_world):
    closed = {"state": "closed", "closed_at": _DUE_AT + timedelta(minutes=1)}
    world, _ = _due_unknown(tmp_state, gh_world, blockers=[closed])
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "blocked")]
    assert _entry(tmp_state, 9).last_reason == "blocked"


@pytest.mark.parametrize(
    ("spec", "fail", "reason"),
    [
        ({"blockers": []}, None, "already_dispatched"),
        ({"blockers": ["closed"]}, None, "already_dispatched"),  # before the start
        ({}, ("blockers", "failed"), "already_dispatched"),
        ({}, ("comments", "failed"), "marker_unreadable"),
    ],
    ids=["no-blocker", "closed-before-start", "incomplete-read", "comments-unread"],
)
def test_a_missing_mark_condition_marks_nothing__i999(
    tmp_path, tmp_state, gh_world, spec, fail, reason
):
    world, seeded = _due_unknown(tmp_state, gh_world, **spec)
    if fail is not None:
        world.fail(*fail, n=9)
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
    assert _entry(tmp_state, 9) == seeded


def test_a_start_younger_than_the_lease_is_not_marked__i999(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issue(9, blockers=["open"])
    seeded = _seed(tmp_state, 9, "unknown", CYCLE_NOW - timedelta(minutes=59))
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
    assert _reads(world, 9) == ["comments"]
    assert _entry(tmp_state, 9) == seeded


def test_a_claim_comment_wins_over_the_mark__i999(tmp_path, tmp_state, gh_world):
    world, _ = _due_unknown(tmp_state, gh_world, markers=[_mark(_DUE_AT)])
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    assert "blockers" not in _reads(world, 9)


def test_a_claim_comment_after_the_mark_records_claimed__i999(
    tmp_path, tmp_state, gh_world
):
    world, _ = _due_unknown(tmp_state, gh_world)
    _run(tmp_path, tmp_state, world)
    assert _entry(tmp_state, 9).last_reason == "blocked"
    world.clock.advance(60)
    world.update(9, markers=[_mark(world.clock.now())])
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
    assert _entry(tmp_state, 9).state == "claimed"
    assert record.day_cap_count(tmp_state.load(), world.clock.now()) == 1


def test_a_throttled_blocker_read_on_the_hand_back_stops_the_run__i999(
    tmp_path, tmp_state, gh_world
):
    world, seeded = _due_unknown(tmp_state, gh_world)
    world.issue(10)
    world.fail("blockers", "rate", n=9)
    res, deps = _run(tmp_path, tmp_state, world)
    assert res.reason == "rate_limit_clamped"
    assert _decisions(_lines_of(tmp_state, res)) == []
    assert _reads(world, 10) == [] and deps.launcher.calls == []
    assert _entry(tmp_state, 9) == seeded


def test_a_spent_budget_on_the_hand_back_marks_nothing__i999(
    tmp_path, tmp_state, gh_world
):
    world = gh_world()
    world.issues_from(range(1, 6), items=[{"status": "In progress"}])  # 5 x 5 = 25
    for n in range(6, 10):  # a claimed entry costs one items read: 4 x 1 = 4
        world.issue(n)
        _seed(tmp_state, n, "claimed", CYCLE_NOW - timedelta(days=2))
    world.issue(10, blockers=["open"])  # its comments read is the thirtieth call
    seeded = _seed(tmp_state, 10, "unknown", _DUE_AT)
    res, _ = _run(tmp_path, tmp_state, world)
    assert _decisions(_lines_of(tmp_state, res))[-1] == (10, "budget_exhausted")
    assert _reads(world, 10) == ["comments"]
    assert _entry(tmp_state, 10) == seeded


def test_a_dry_run_over_a_due_entry_leaves_the_store__i999(
    tmp_path, tmp_state, gh_world
):
    world, _ = _due_unknown(tmp_state, gh_world)
    before = tmp_state.load()
    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
    assert _decisions(_lines_of(tmp_state, res)) == [(9, "blocked")]
    assert tmp_state.load() == before
