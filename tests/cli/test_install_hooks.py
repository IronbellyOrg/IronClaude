"""
Unit tests for install_hooks.py — the atomic additive-merge installer for
hook scripts and settings.json hook registrations.

Acceptance criteria (T04.01, freshness-system tasklist):
  Minimum 8 test cases covering:
    1. Empty target settings.json
    2. Existing top-level hooks key with unrelated events
    3. Existing same-event with different matcher
    4. Existing same-event+same-matcher (collision case)
    5. Malformed target JSON (graceful refuse)
    6. Missing target file (creates)
    7. Permission denied (clear error message)
    8. Atomic write rollback on crash

These tests use tempdir fixtures so they never touch a user's real
~/.claude/settings.json.
"""

from __future__ import annotations

import json
import os
import shlex
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

import pytest

from superclaude.cli.install_hooks import (
    _atomic_write_json,
    install_hooks,
)
from superclaude.cli.install_keep import _backup_target

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def fake_source_hooks(tmp_path, monkeypatch):
    """
    Stand up a fake src/superclaude/hooks/ tree (hooks.json + scripts/) and
    point install_hooks's source-locator functions at it.

    Returns (package_root, hooks_json_path, scripts_dir).
    """
    pkg_root = tmp_path / "pkg"
    hooks_pkg = pkg_root / "hooks"
    scripts_pkg = hooks_pkg / "scripts"
    legacy_scripts_pkg = pkg_root / "scripts"
    scripts_pkg.mkdir(parents=True)
    legacy_scripts_pkg.mkdir(parents=True)

    hooks_json = {
        "hooks": {
            "SessionStart": [
                {
                    "matcher": "*",
                    "hooks": [
                        {
                            "type": "command",
                            "command": "~/.claude/hooks/freshness-session-start.sh",
                            "timeout": 5,
                        }
                    ],
                }
            ],
            "PreToolUse": [
                {
                    "matcher": "Edit|Write",
                    "hooks": [
                        {
                            "type": "command",
                            "command": "~/.claude/hooks/freshness-pre-edit.sh",
                            "timeout": 1,
                        }
                    ],
                }
            ],
        }
    }
    (hooks_pkg / "hooks.json").write_text(json.dumps(hooks_json, indent=2))

    for name in [
        "freshness-session-start.sh",
        "freshness-user-prompt.sh",
        "freshness-pre-edit.sh",
        "freshness-post-read.sh",
        "freshness-file-changed.sh",
        "freshness-subagent-start.sh",
        "freshness-subagent-stop.sh",
        "auggie-flag-clear.sh",
        "reject-workspace-writes.sh",
        "sc-recommend-phase0.sh",
        "pragmatic-subagent.js",
        "codegraph-session-start.sh",
        "block-bare-python.sh",
        "require-orca-worktree-agent.sh",
        "coordinator-project-guard.py",
        "block-detached-background.sh",
        "launch-job-identity.sh",
        "launch-level-guard.sh",
        "launch-level-pre-push.sh",
        "run-ledger-record.sh",
        "estimate-agent-guard.sh",
        "worker-stop-guard.sh",
        "ask-format-check.sh",
    ]:
        (scripts_pkg / name).write_text("#!/usr/bin/env bash\nexit 0\n")
    (legacy_scripts_pkg / "session-init.sh").write_text("#!/usr/bin/env bash\nexit 0\n")

    # Seed data file (auggie-first-hook-proposal-v2.1.md §8): example file lives in
    # hooks/ root, not hooks/scripts/. _deploy_seed_files() copies it to the user's
    # ~/.claude/<dest_name> on install if absent.
    (hooks_pkg / "auggie-projects.txt.example").write_text(
        "/config/workspace/InfraDocs\n/config/workspace/IronClaude\n"
    )

    monkeypatch.setattr(
        "superclaude.cli.install_hooks._get_hooks_source",
        lambda: hooks_pkg / "hooks.json",
    )
    monkeypatch.setattr(
        "superclaude.cli.install_hooks._get_hooks_scripts_source",
        lambda: scripts_pkg,
    )
    monkeypatch.setattr(
        "superclaude.cli.install_hooks._get_legacy_scripts_source",
        lambda: legacy_scripts_pkg,
    )
    monkeypatch.setattr(
        "superclaude.cli.install_hooks._get_hooks_source_root",
        lambda: hooks_pkg,
    )

    return pkg_root


@pytest.fixture
def target_settings(tmp_path):
    """Return a Path pointing to a fresh, non-existent settings.json target."""
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)
    return home / ".claude" / "settings.json"


# ---------------------------------------------------------------------------
# Case 1: missing target file (creates)
# ---------------------------------------------------------------------------


def test_case_1_missing_target_creates(fake_source_hooks, target_settings):
    assert not target_settings.exists()

    ok, msg = install_hooks(target_path=target_settings, force=False)
    assert ok, msg
    assert target_settings.exists()

    data = json.loads(target_settings.read_text())
    assert "hooks" in data
    assert set(data["hooks"].keys()) == {"SessionStart", "PreToolUse"}
    # Scripts copied
    hooks_dir = target_settings.parent / "hooks"
    assert (hooks_dir / "freshness-pre-edit.sh").exists()
    assert (hooks_dir / "freshness-pre-edit.sh").stat().st_mode & 0o111


# ---------------------------------------------------------------------------
# Case 2: empty target file (parses as {}, gets merged)
# ---------------------------------------------------------------------------


def test_case_2_empty_target_settings(fake_source_hooks, target_settings):
    target_settings.write_text("{}\n")

    ok, msg = install_hooks(target_path=target_settings, force=False)
    assert ok, msg

    data = json.loads(target_settings.read_text())
    assert "hooks" in data and len(data["hooks"]) == 2


# ---------------------------------------------------------------------------
# Case 3: existing top-level hooks with unrelated events — preserved
# ---------------------------------------------------------------------------


def test_case_3_unrelated_events_preserved(fake_source_hooks, target_settings):
    target_settings.write_text(
        json.dumps(
            {
                "hooks": {
                    "Stop": [
                        {
                            "hooks": [
                                {
                                    "type": "command",
                                    "command": "~/my-stop.sh",
                                    "timeout": 1,
                                }
                            ]
                        }
                    ]
                },
                "unrelated_key": {"foo": "bar"},
            },
            indent=2,
        )
    )

    ok, msg = install_hooks(target_path=target_settings, force=False)
    assert ok, msg

    data = json.loads(target_settings.read_text())
    # Unrelated event preserved
    assert "Stop" in data["hooks"]
    assert data["hooks"]["Stop"][0]["hooks"][0]["command"] == "~/my-stop.sh"
    # Unrelated top-level key preserved
    assert data["unrelated_key"] == {"foo": "bar"}
    # New events added
    assert "SessionStart" in data["hooks"]
    assert "PreToolUse" in data["hooks"]


# ---------------------------------------------------------------------------
# Case 4a: existing same-event, DIFFERENT matcher — both kept
# ---------------------------------------------------------------------------


def test_case_4a_same_event_different_matcher(fake_source_hooks, target_settings):
    target_settings.write_text(
        json.dumps(
            {
                "hooks": {
                    "PreToolUse": [
                        {
                            "matcher": "Bash",
                            "hooks": [
                                {
                                    "type": "command",
                                    "command": "~/my-bash-prehook.sh",
                                    "timeout": 1,
                                }
                            ],
                        }
                    ]
                }
            },
            indent=2,
        )
    )

    ok, msg = install_hooks(target_path=target_settings, force=False)
    assert ok, msg

    data = json.loads(target_settings.read_text())
    matchers = [r.get("matcher") for r in data["hooks"]["PreToolUse"]]
    assert "Bash" in matchers  # user's existing hook preserved
    assert "Edit|Write" in matchers  # freshness hook added


# ---------------------------------------------------------------------------
# Case 4b: existing same-event, SAME matcher — skipped without force
# ---------------------------------------------------------------------------


def test_case_4b_same_matcher_preserved_without_force(
    fake_source_hooks, target_settings
):
    user_reg = {
        "matcher": "Edit|Write",
        "hooks": [{"type": "command", "command": "~/my-edit-hook.sh", "timeout": 2}],
    }
    target_settings.write_text(
        json.dumps({"hooks": {"PreToolUse": [user_reg]}}, indent=2)
    )

    ok, msg = install_hooks(target_path=target_settings, force=False)
    assert ok, msg

    data = json.loads(target_settings.read_text())
    registrations = data["hooks"]["PreToolUse"]
    assert len(registrations) == 2
    commands = [reg["hooks"][0]["command"] for reg in registrations]
    assert commands == [
        "~/my-edit-hook.sh",
        "~/.claude/hooks/freshness-pre-edit.sh",
    ]
    assert "added=2" in msg


def test_case_4c_same_matcher_preserved_with_force(fake_source_hooks, target_settings):
    user_reg = {
        "matcher": "Edit|Write",
        "hooks": [{"type": "command", "command": "~/my-edit-hook.sh", "timeout": 2}],
    }
    target_settings.write_text(
        json.dumps({"hooks": {"PreToolUse": [user_reg]}}, indent=2)
    )

    ok, msg = install_hooks(target_path=target_settings, force=True)
    assert ok, msg

    data = json.loads(target_settings.read_text())
    registrations = data["hooks"]["PreToolUse"]
    assert len(registrations) == 2
    commands = [reg["hooks"][0]["command"] for reg in registrations]
    assert commands == [
        "~/my-edit-hook.sh",
        "~/.claude/hooks/freshness-pre-edit.sh",
    ]
    assert "added=2" in msg


def test_force_refreshes_owned_hook_and_preserves_mixed_user_hook(
    fake_source_hooks, target_settings
):
    mixed_reg = {
        "matcher": "Edit|Write",
        "hooks": [
            {
                "type": "command",
                "command": "~/.claude/hooks/freshness-pre-edit.sh",
                "timeout": 99,
                "async": True,
            },
            {"type": "command", "command": "~/my-edit-hook.sh", "timeout": 2},
        ],
    }
    target_settings.write_text(
        json.dumps({"hooks": {"PreToolUse": [mixed_reg]}}, indent=2)
    )

    ok, msg = install_hooks(target_path=target_settings, force=True)
    assert ok, msg

    registrations = json.loads(target_settings.read_text())["hooks"]["PreToolUse"]
    assert len(registrations) == 2
    user_hooks = [
        hook
        for reg in registrations
        for hook in reg["hooks"]
        if hook["command"] == "~/my-edit-hook.sh"
    ]
    framework_hooks = [
        hook
        for reg in registrations
        for hook in reg["hooks"]
        if hook["command"] == "~/.claude/hooks/freshness-pre-edit.sh"
    ]
    assert user_hooks == [
        {"type": "command", "command": "~/my-edit-hook.sh", "timeout": 2}
    ]
    assert framework_hooks == [
        {
            "type": "command",
            "command": "~/.claude/hooks/freshness-pre-edit.sh",
            "timeout": 1,
        }
    ]
    assert "replaced=1" in msg


def test_force_refreshes_subagent_start_from_async_to_sync(
    fake_source_hooks, target_settings
):
    source_path = fake_source_hooks / "hooks" / "hooks.json"
    source = json.loads(source_path.read_text())
    source["hooks"]["SubagentStart"] = [
        {
            "hooks": [
                {
                    "type": "command",
                    "command": "~/.claude/hooks/freshness-subagent-start.sh",
                    "timeout": 1,
                }
            ]
        }
    ]
    source_path.write_text(json.dumps(source, indent=2))
    target_settings.write_text(
        json.dumps(
            {
                "hooks": {
                    "SubagentStart": [
                        {
                            "hooks": [
                                {
                                    "type": "command",
                                    "command": "~/.claude/hooks/freshness-subagent-start.sh",
                                    "timeout": 1,
                                    "async": True,
                                }
                            ]
                        },
                        {
                            "matcher": "*",
                            "hooks": [
                                {
                                    "type": "command",
                                    "command": "~/.claude/hooks/custom-reminder.sh",
                                }
                            ],
                        },
                    ]
                }
            },
            indent=2,
        )
    )

    ok, msg = install_hooks(target_path=target_settings, force=True)
    assert ok, msg

    registrations = json.loads(target_settings.read_text())["hooks"]["SubagentStart"]
    assert registrations[0]["hooks"][0]["command"] == (
        "~/.claude/hooks/freshness-subagent-start.sh"
    )
    framework = next(
        hook
        for reg in registrations
        for hook in reg["hooks"]
        if hook["command"] == "~/.claude/hooks/freshness-subagent-start.sh"
    )
    assert framework == {
        "type": "command",
        "command": "~/.claude/hooks/freshness-subagent-start.sh",
        "timeout": 1,
    }
    assert any(
        hook["command"] == "~/.claude/hooks/custom-reminder.sh"
        for reg in registrations
        for hook in reg["hooks"]
    )
    assert "replaced=1" in msg


# ---------------------------------------------------------------------------
# Case 5: malformed target JSON — graceful refuse, target untouched
# ---------------------------------------------------------------------------


def test_case_5_malformed_target_refused(fake_source_hooks, target_settings):
    target_settings.write_text("{not valid json...")

    ok, msg = install_hooks(target_path=target_settings, force=False)
    assert not ok
    assert "malformed" in msg.lower()
    # Backup was created BEFORE the refuse → preserves the bad file for the user
    backup_files = list(target_settings.parent.glob(f"{target_settings.name}.bak.*"))
    assert backup_files, "Backup should exist for malformed-target refusal"
    # Target itself is unchanged
    assert target_settings.read_text() == "{not valid json..."


# ---------------------------------------------------------------------------
# Case 6: permission denied (clear error message)
# ---------------------------------------------------------------------------


def test_case_6_permission_denied(fake_source_hooks, target_settings):
    target_settings.write_text(json.dumps({"hooks": {}}, indent=2))
    # Make parent dir read-only to fail the atomic write
    parent = target_settings.parent
    os.chmod(parent, 0o555)

    try:
        ok, msg = install_hooks(target_path=target_settings, force=False)
        assert not ok
        # Permission error should be in the message
        assert (
            "permission" in msg.lower()
            or "denied" in msg.lower()
            or "atomic write" in msg.lower()
            or "could not" in msg.lower()
        ), msg
    finally:
        os.chmod(parent, 0o755)


# ---------------------------------------------------------------------------
# Case 7: backup is created before any write to existing file
# ---------------------------------------------------------------------------


def test_case_7_backup_before_write(fake_source_hooks, target_settings):
    original_content = json.dumps({"hooks": {"Stop": []}, "marker": "user-value"})
    target_settings.write_text(original_content)

    ok, msg = install_hooks(target_path=target_settings, force=False)
    assert ok, msg

    backup_files = list(target_settings.parent.glob(f"{target_settings.name}.bak.*"))
    assert len(backup_files) == 1
    assert backup_files[0].read_text() == original_content


# ---------------------------------------------------------------------------
# Case 8: atomic write — no partial-write window on crash
# ---------------------------------------------------------------------------


def test_case_8_atomic_write_no_partial(tmp_path):
    target = tmp_path / "settings.json"
    target.write_text(json.dumps({"version": 1}))
    original = target.read_text()

    # Simulate a crash mid-write: patch os.replace to raise BEFORE rename.
    # The temp file should NOT have replaced the target.
    with patch(
        "superclaude.cli.install_hooks.os.replace",
        side_effect=OSError("simulated crash"),
    ):
        with pytest.raises(OSError):
            _atomic_write_json(target, {"version": 2})

    # Target still has the original (atomic guarantee)
    assert target.read_text() == original
    # Temp file cleaned up
    tmp_files = list(tmp_path.glob(f".{target.name}.tmp.*"))
    assert not tmp_files


# ---------------------------------------------------------------------------
# Bonus: backup-path helper produces unique, sortable names
# ---------------------------------------------------------------------------


def test_settings_backup_name_format(tmp_path):
    target = tmp_path / "settings.json"
    target.touch()
    b1 = _backup_target(target)
    # Has the .bak. prefix and a Zulu timestamp suffix
    assert ".bak." in b1.name
    assert b1.name.endswith("Z")


# ---------------------------------------------------------------------------
# End-to-end smoke: fresh + existing + force chain
# ---------------------------------------------------------------------------


def test_smoke_install_then_reinstall_force(fake_source_hooks, target_settings):
    ok1, msg1 = install_hooks(target_path=target_settings, force=False)
    assert ok1, msg1

    # Second run without force: exact framework commands are preserved.
    ok2, msg2 = install_hooks(target_path=target_settings, force=False)
    assert ok2, msg2
    assert "skipped-existing" in msg2

    # Third run with force: framework-owned registrations refresh in place.
    ok3, msg3 = install_hooks(target_path=target_settings, force=True)
    assert ok3, msg3
    assert "replaced=" in msg3

    data = json.loads(target_settings.read_text())
    assert set(data["hooks"].keys()) == {"SessionStart", "PreToolUse"}


# ---------------------------------------------------------------------------
# Regression guard: the real hooks.json must continue to gate Write
# (i.e., Proposal A is the chosen approach, not Proposal B which would have
# removed Write from the matcher).
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("force", [False, True])
@pytest.mark.parametrize("quote", ['"', "'"])
def test_ccsession_legacy_hook_is_owned(
    fake_source_hooks, target_settings, force, quote
):
    canonical = "~/.claude/skills/ccsession-tag/hooks/session-start.sh"
    source_path = fake_source_hooks / "hooks/hooks.json"
    source = json.loads(source_path.read_text())
    source["hooks"]["SessionStart"].append(
        {
            "matcher": "startup|resume",
            "hooks": [{"type": "command", "command": canonical, "timeout": 5}],
        }
    )
    source_path.write_text(json.dumps(source))
    legacy = f"bash {quote}{target_settings.parent / 'skills/ccsession-tag/hooks/session-start.sh'}{quote}"
    user = f"notify --about {legacy}"
    target_settings.write_text(
        json.dumps(
            {
                "hooks": {
                    "SessionStart": [
                        {
                            "matcher": "startup|resume",
                            "hooks": [
                                {"type": "command", "command": legacy, "timeout": 99},
                                {"type": "command", "command": user},
                            ],
                        }
                    ]
                }
            }
        )
    )

    ok, msg = install_hooks(target_path=target_settings, force=force)
    assert ok, msg
    commands = [
        h["command"]
        for reg in json.loads(target_settings.read_text())["hooks"]["SessionStart"]
        for h in reg["hooks"]
    ]
    assert commands.count(user) == 1
    assert commands.count(canonical) == (1 if force else 0)
    assert commands.count(legacy) == (0 if force else 1)
    assert len(commands) == 3  # freshness, ccsession, unrelated user hook


def test_ccsession_unrelated_command_is_not_owned(fake_source_hooks, target_settings):
    canonical = "~/.claude/skills/ccsession-tag/hooks/session-start.sh"
    source_path = fake_source_hooks / "hooks/hooks.json"
    source = json.loads(source_path.read_text())
    source["hooks"]["SessionStart"].append(
        {
            "matcher": "startup|resume",
            "hooks": [{"type": "command", "command": canonical}],
        }
    )
    source_path.write_text(json.dumps(source))
    user = 'bash "/tmp/ccsession-tag/hooks/session-start.sh" --custom'
    target_settings.write_text(
        json.dumps({"hooks": {"SessionStart": [{"hooks": [{"command": user}]}]}})
    )
    ok, msg = install_hooks(target_path=target_settings, force=True)
    assert ok, msg
    commands = [
        h["command"]
        for reg in json.loads(target_settings.read_text())["hooks"]["SessionStart"]
        for h in reg["hooks"]
    ]
    assert user in commands and canonical in commands


@pytest.mark.parametrize("force", [False, True])
def test_ccsession_standalone_name_hook_is_never_registered_twice(
    fake_source_hooks, target_settings, force
):
    # install.sh registers session-name.sh as bash "<path>"; a later native
    # install must treat that as the same hook, or it runs twice per prompt.
    canonical = "~/.claude/skills/ccsession-tag/hooks/session-name.sh"
    source_path = fake_source_hooks / "hooks/hooks.json"
    source = json.loads(source_path.read_text())
    events = ("UserPromptSubmit", "SessionEnd")
    for event in events:
        source["hooks"].setdefault(event, []).append(
            {"hooks": [{"type": "command", "command": canonical, "timeout": 5}]}
        )
    source_path.write_text(json.dumps(source))
    standalone = f'bash "{target_settings.parent / "skills/ccsession-tag/hooks/session-name.sh"}"'
    target_settings.write_text(
        json.dumps(
            {
                "hooks": {
                    event: [{"hooks": [{"type": "command", "command": standalone}]}]
                    for event in events
                }
            }
        )
    )
    ok, msg = install_hooks(target_path=target_settings, force=force)
    assert ok, msg
    hooks = json.loads(target_settings.read_text())["hooks"]
    for event in events:
        commands = [h["command"] for reg in hooks[event] for h in reg["hooks"]]
        ours = [c for c in commands if "ccsession-tag/hooks/session-name.sh" in c]
        assert ours == ([canonical] if force else [standalone])


def test_real_hooks_json_registers_ccsession():
    hooks_json = (
        Path(__file__).resolve().parents[2] / "src/superclaude/hooks/hooks.json"
    )
    registrations = json.loads(hooks_json.read_text())["hooks"]["SessionStart"]
    assert any(
        reg.get("matcher") == "startup|resume"
        and any(
            h.get("command") == "~/.claude/skills/ccsession-tag/hooks/session-start.sh"
            for h in reg["hooks"]
        )
        for reg in registrations
    )


_CODEGRAPH_HOOK = "~/.claude/hooks/codegraph-session-start.sh"


@pytest.mark.parametrize("tree", ["src", "plugins"])
def test_real_hooks_json_registers_codegraph_session_start(tree):
    hooks_json = (
        Path(__file__).resolve().parents[2] / tree / "superclaude/hooks/hooks.json"
    )
    registrations = json.loads(hooks_json.read_text())["hooks"]["SessionStart"]
    entries = [
        (reg.get("matcher"), h)
        for reg in registrations
        for h in reg["hooks"]
        if h.get("command") == _CODEGRAPH_HOOK
    ]
    assert len(entries) == 1
    matcher, hook = entries[0]
    assert matcher == "startup"
    assert hook == {"type": "command", "command": _CODEGRAPH_HOOK, "timeout": 5}


def test_codegraph_hook_script_is_packaged_listed_and_mirrored():
    from superclaude.cli import install_hooks

    root = Path(__file__).resolve().parents[2]
    source = root / "src/superclaude/hooks/scripts/codegraph-session-start.sh"
    mirror = root / "plugins/superclaude/hooks/scripts/codegraph-session-start.sh"
    assert "codegraph-session-start.sh" in install_hooks._FRESHNESS_SCRIPTS
    assert os.access(source, os.X_OK) and os.access(mirror, os.X_OK)
    assert source.read_bytes() == mirror.read_bytes()
    assert source.read_text().startswith("#!/bin/sh\n")


def test_project_settings_hooks_use_installed_copies():
    """The tracked project settings run installed hook copies, not .claude/hooks/."""
    from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS

    settings = Path(__file__).resolve().parents[2] / ".claude/settings.json"
    commands = [
        h["command"]
        for registrations in json.loads(settings.read_text())["hooks"].values()
        for reg in registrations
        for h in reg["hooks"]
    ]
    prefix = "$HOME/.claude/hooks/"
    guard = prefix + "reject-workspace-writes.sh"
    errors = []
    if guard not in commands:
        errors.append(f"Missing installed guard: {guard}")
    for command in commands:
        if ".claude/hooks/" in command:
            if not command.startswith(prefix):
                errors.append(f"Wrong hook path prefix: {command}")
            assert Path(command).name in _FRESHNESS_SCRIPTS, command
        # The installer registers this one for every project (hooks.json).
        assert "sc-recommend-phase0" not in command, command
    assert not errors, "\n".join(errors)


def test_real_hooks_json_gates_write_in_pre_tool_use():
    """Pin the matcher tools list so the gated set doesn't drift silently."""
    real_hooks = (
        Path(__file__).resolve().parents[2]
        / "src"
        / "superclaude"
        / "hooks"
        / "hooks.json"
    )
    assert real_hooks.exists(), real_hooks
    data = json.loads(real_hooks.read_text())
    pre_tool = data["hooks"]["PreToolUse"]
    fresh_registrations = [
        r
        for r in pre_tool
        if any(
            "freshness-pre-edit.sh" in h.get("command", "") for h in r.get("hooks", [])
        )
    ]
    assert len(fresh_registrations) == 1
    matcher_tools = set(fresh_registrations[0]["matcher"].split("|"))
    # Proposal A keeps Write in the matcher — script handles create-case.
    assert "Edit" in matcher_tools
    assert "Write" in matcher_tools


_BLOCK_BARE_PYTHON_HOOK = "~/.claude/hooks/block-bare-python.sh"


@pytest.mark.parametrize("tree", ["src", "plugins"])
def test_real_hooks_json_registers_block_bare_python(tree):
    hooks_json = (
        Path(__file__).resolve().parents[2] / tree / "superclaude/hooks/hooks.json"
    )
    registrations = json.loads(hooks_json.read_text())["hooks"]["PreToolUse"]
    entries = [
        (reg.get("matcher"), h)
        for reg in registrations
        for h in reg["hooks"]
        if h.get("command") == _BLOCK_BARE_PYTHON_HOOK
    ]
    assert len(entries) == 1
    matcher, hook = entries[0]
    assert matcher == "Bash"
    assert hook == {"type": "command", "command": _BLOCK_BARE_PYTHON_HOOK, "timeout": 3}


def test_block_bare_python_script_is_packaged_listed_and_mirrored():
    from superclaude.cli import install_hooks

    root = Path(__file__).resolve().parents[2]
    source = root / "src/superclaude/hooks/scripts/block-bare-python.sh"
    mirror = root / "plugins/superclaude/hooks/scripts/block-bare-python.sh"
    assert "block-bare-python.sh" in install_hooks._FRESHNESS_SCRIPTS
    assert os.access(source, os.X_OK) and os.access(mirror, os.X_OK)
    assert source.read_bytes() == mirror.read_bytes()


def _assert_block_bare_python_installed(claude_dir: Path) -> None:
    script = claude_dir / "hooks" / "block-bare-python.sh"
    assert script.is_file()
    assert os.access(script, os.X_OK)
    settings = json.loads((claude_dir / "settings.json").read_text())
    assert any(
        reg.get("matcher") == "Bash"
        and any(h.get("command") == _BLOCK_BARE_PYTHON_HOOK for h in reg["hooks"])
        for reg in settings["hooks"]["PreToolUse"]
    )


def test_install_hooks_installs_and_registers_block_bare_python(tmp_path, monkeypatch):
    live_settings = Path.home() / ".claude" / "settings.json"
    target = tmp_path / ".claude" / "settings.json"
    assert target.resolve() != live_settings.resolve()

    ok, message = install_hooks(target_path=target)
    assert ok, message
    _assert_block_bare_python_installed(tmp_path / ".claude")

    # The default target, as `superclaude install` calls it, follows $HOME.
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    monkeypatch.setenv("HOME", str(fake_home))
    ok, message = install_hooks()
    assert ok, message
    _assert_block_bare_python_installed(fake_home / ".claude")


_SC_RECOMMEND_PHASE0_HOOK = "~/.claude/hooks/sc-recommend-phase0.sh"


@pytest.mark.parametrize("force", [False, True])
def test_install_hooks_registers_sc_recommend_phase0_once(tmp_path, force):
    target = tmp_path / ".claude" / "settings.json"
    for _ in range(2):
        ok, message = install_hooks(target_path=target, force=force)
        assert ok, message

    registrations = json.loads(target.read_text())["hooks"]["PreToolUse"]
    entries = [
        (reg.get("matcher"), h)
        for reg in registrations
        for h in reg["hooks"]
        if h.get("command") == _SC_RECOMMEND_PHASE0_HOOK
    ]
    assert len(entries) == 1
    matcher, hook = entries[0]
    assert matcher == "Skill"
    assert hook == {
        "type": "command",
        "command": _SC_RECOMMEND_PHASE0_HOOK,
        "timeout": 3,
    }
    script = tmp_path / ".claude" / "hooks" / "sc-recommend-phase0.sh"
    assert script.is_file()
    assert os.access(script, os.X_OK)


_REQUIRE_ORCA_AGENT_HOOK = "~/.claude/hooks/require-orca-worktree-agent.sh"


@pytest.mark.parametrize("tree", ["src", "plugins"])
def test_real_hooks_json_registers_require_orca_worktree_agent(tree):
    hooks_json = (
        Path(__file__).resolve().parents[2] / tree / "superclaude/hooks/hooks.json"
    )
    registrations = json.loads(hooks_json.read_text())["hooks"]["PreToolUse"]
    entries = [
        (reg.get("matcher"), h)
        for reg in registrations
        for h in reg["hooks"]
        if h.get("command") == _REQUIRE_ORCA_AGENT_HOOK
    ]
    assert len(entries) == 1
    matcher, hook = entries[0]
    assert matcher == "Bash"
    assert hook == {
        "type": "command",
        "command": _REQUIRE_ORCA_AGENT_HOOK,
        "timeout": 3,
    }


def test_require_orca_worktree_agent_script_is_packaged_listed_and_mirrored():
    from superclaude.cli import install_hooks

    root = Path(__file__).resolve().parents[2]
    source = root / "src/superclaude/hooks/scripts/require-orca-worktree-agent.sh"
    mirror = root / "plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh"
    assert "require-orca-worktree-agent.sh" in install_hooks._FRESHNESS_SCRIPTS
    assert os.access(source, os.X_OK) and os.access(mirror, os.X_OK)
    assert source.read_bytes() == mirror.read_bytes()


def test_coordinator_project_guard_is_listed_mirrored_and_registered():
    from superclaude.cli import install_hooks

    root = Path(__file__).resolve().parents[2]
    name = "coordinator-project-guard.py"
    source = root / "src/superclaude/hooks/scripts" / name
    mirror = root / "plugins/superclaude/hooks/scripts" / name
    assert name in install_hooks._FRESHNESS_SCRIPTS
    assert source.read_bytes() == mirror.read_bytes()
    script = f'"$HOME/.claude/hooks/{name}"'
    # -I: an inherited PYTHONPATH must not supply the modules the hook imports.
    command = f"[ ! -f {script} ] || python3 -I {script}"
    for tree in ("src", "plugins"):
        data = json.loads((root / tree / "superclaude/hooks/hooks.json").read_text())
        matchers = [
            reg.get("matcher")
            for reg in data["hooks"]["PreToolUse"]
            for h in reg["hooks"]
            if h["command"] == command and h["timeout"] == 20
        ]
        assert matchers == ["^(Bash|Read|Grep|Glob)$"], tree


def test_coordinator_project_guard_command_allows_when_the_file_is_absent(tmp_path):
    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "src/superclaude/hooks/hooks.json").read_text())
    (command,) = [
        h["command"]
        for reg in data["hooks"]["PreToolUse"]
        for h in reg["hooks"]
        if "coordinator-project-guard" in h["command"]
    ]
    done = subprocess.run(["sh", "-c", command], env={"HOME": str(tmp_path)})
    assert done.returncode == 0


def test_run_ledger_record_script_is_packaged_listed_and_mirrored():
    from superclaude.cli import install_hooks

    root = Path(__file__).resolve().parents[2]
    source = root / "src/superclaude/hooks/scripts/run-ledger-record.sh"
    mirror = root / "plugins/superclaude/hooks/scripts/run-ledger-record.sh"
    assert "run-ledger-record.sh" in install_hooks._FRESHNESS_SCRIPTS
    assert os.access(source, os.X_OK) and os.access(mirror, os.X_OK)
    assert source.read_bytes() == mirror.read_bytes()
    # A separate change registers the hook; this change must not.
    assert (
        "run-ledger-record"
        not in (root / "src/superclaude/hooks/hooks.json").read_text()
    )


def _assert_require_orca_worktree_agent_installed(claude_dir: Path) -> None:
    script = claude_dir / "hooks" / "require-orca-worktree-agent.sh"
    assert script.is_file()
    assert os.access(script, os.X_OK)
    settings = json.loads((claude_dir / "settings.json").read_text())
    assert any(
        reg.get("matcher") == "Bash"
        and any(h.get("command") == _REQUIRE_ORCA_AGENT_HOOK for h in reg["hooks"])
        for reg in settings["hooks"]["PreToolUse"]
    )


def test_install_hooks_installs_and_registers_require_orca_worktree_agent(
    tmp_path, monkeypatch
):
    live_settings = Path.home() / ".claude" / "settings.json"
    target = tmp_path / ".claude" / "settings.json"
    assert target.resolve() != live_settings.resolve()

    ok, message = install_hooks(target_path=target)
    assert ok, message
    _assert_require_orca_worktree_agent_installed(tmp_path / ".claude")

    # The default target, as `superclaude install` calls it, follows $HOME.
    fake_home = tmp_path / "home"
    fake_home.mkdir()
    monkeypatch.setenv("HOME", str(fake_home))
    ok, message = install_hooks()
    assert ok, message
    _assert_require_orca_worktree_agent_installed(fake_home / ".claude")


def test_estimate_agent_guard_is_listed_executable_and_installed(tmp_path, monkeypatch):
    from superclaude.cli import install_hooks as install_module

    root = Path(__file__).resolve().parents[2]
    source = root / "src/superclaude/hooks/scripts/estimate-agent-guard.sh"
    assert "estimate-agent-guard.sh" in install_module._FRESHNESS_SCRIPTS
    assert os.access(source, os.X_OK)

    fake_home = tmp_path / "home"
    fake_home.mkdir()
    monkeypatch.setenv("HOME", str(fake_home))
    ok, message = install_hooks()
    assert ok, message
    installed = fake_home / ".claude" / "hooks" / "estimate-agent-guard.sh"
    assert installed.is_file()
    assert os.access(installed, os.X_OK)
    assert installed.read_bytes() == source.read_bytes()
    # The agent file declares the hook; settings.json never registers it.
    settings = (fake_home / ".claude" / "settings.json").read_text()
    assert "estimate-agent-guard" not in settings


_LAUNCH_IDENTITY_HOOK = "~/.claude/hooks/launch-job-identity.sh"


@pytest.mark.parametrize("tree", ["src", "plugins"])
def test_real_hooks_json_registers_launch_identity_without_replacing_policy(tree):
    root = Path(__file__).resolve().parents[2]
    pre_tool = json.loads((root / tree / "superclaude/hooks/hooks.json").read_text())[
        "hooks"
    ]["PreToolUse"]
    entries = [
        reg
        for reg in pre_tool
        if any(h.get("command") == _LAUNCH_IDENTITY_HOOK for h in reg["hooks"])
    ]
    assert entries == [
        {
            "matcher": "Bash",
            "hooks": [
                {"type": "command", "command": _LAUNCH_IDENTITY_HOOK, "timeout": 5}
            ],
        }
    ]
    assert pre_tool[-1] == entries[0]
    assert any(
        reg.get("matcher") == "Bash"
        and any(h.get("command") == _BLOCK_BARE_PYTHON_HOOK for h in reg["hooks"])
        for reg in pre_tool
    )
    assert any(
        reg.get("matcher") == "Edit|Write"
        and any(
            h.get("command") == "~/.claude/hooks/freshness-pre-edit.sh"
            for h in reg["hooks"]
        )
        for reg in pre_tool
    )


def test_launch_identity_script_is_packaged_listed_executable_and_mirrored():
    from superclaude.cli import install_hooks

    root = Path(__file__).resolve().parents[2]
    source = root / "src/superclaude/hooks/scripts/launch-job-identity.sh"
    mirror = root / "plugins/superclaude/hooks/scripts/launch-job-identity.sh"
    assert "launch-job-identity.sh" in install_hooks._FRESHNESS_SCRIPTS
    assert os.access(source, os.X_OK) and os.access(mirror, os.X_OK)
    assert source.read_bytes() == mirror.read_bytes()
    assert source.read_text().startswith("#!/bin/bash\n")


@pytest.mark.parametrize("force", [False, True])
def test_launch_identity_real_install_preserves_policies_and_is_idempotent(
    tmp_path, force
):
    root = Path(__file__).resolve().parents[2]
    home = tmp_path / "isolated-home"
    target = home / ".claude/settings.json"
    assert target.resolve() != (Path.home() / ".claude/settings.json").resolve()
    target.parent.mkdir(parents=True)
    source_hooks = json.loads((root / "src/superclaude/hooks/hooks.json").read_text())[
        "hooks"
    ]
    prior_policy = [
        reg
        for reg in source_hooks["PreToolUse"]
        if not any(h.get("command") == _LAUNCH_IDENTITY_HOOK for h in reg["hooks"])
    ]
    user_bash = {
        "matcher": "Bash",
        "hooks": [{"type": "command", "command": "/user/bash-policy", "timeout": 9}],
        "userMetadata": "preserve",
    }
    user_stop = {
        "hooks": [{"type": "command", "command": "/user/stop-policy", "timeout": 2}]
    }
    permissions = {"deny": ["Bash(rm *)"], "ask": ["Bash(git push *)"]}
    original = {
        "permissions": permissions,
        "customSetting": [1, "keep"],
        "hooks": {"PreToolUse": prior_policy + [user_bash], "Stop": [user_stop]},
    }
    target.write_text(json.dumps(original))

    for _ in range(2):
        ok, message = install_hooks(target_path=target, force=force)
        assert ok, message
        settings = json.loads(target.read_text())
        assert settings["permissions"] == permissions
        assert settings["customSetting"] == original["customSetting"]
        stop_list = settings["hooks"]["Stop"]
        assert stop_list[0] == user_stop
        assert (
            sum(
                h.get("command") == "~/.claude/hooks/worker-stop-guard.sh"
                for reg in stop_list
                for h in reg["hooks"]
            )
            == 1
        )
        assert len(stop_list) == 3
        assert stop_list[-1] == _ASK_FORMAT_STOP_REG
        registrations = settings["hooks"]["PreToolUse"]
        assert all(reg in registrations for reg in prior_policy + [user_bash])
        identity = [
            reg
            for reg in registrations
            if any(h.get("command") == _LAUNCH_IDENTITY_HOOK for h in reg["hooks"])
        ]
        assert identity == [
            {
                "matcher": "Bash",
                "hooks": [
                    {"type": "command", "command": _LAUNCH_IDENTITY_HOOK, "timeout": 5}
                ],
            }
        ]
        if _ == 0:
            first_install = settings
        else:
            assert settings == first_install

    installed = target.parent / "hooks/launch-job-identity.sh"
    source = root / "src/superclaude/hooks/scripts/launch-job-identity.sh"
    assert installed.read_bytes() == source.read_bytes()
    assert os.access(installed, os.X_OK)
    env = dict(
        os.environ,
        HOME=str(home),
        UV_PYTHON=sys.executable,
        UV_PYTHON_DOWNLOADS="never",
    )
    event = {
        "hook_event_name": "PreToolUse",
        "tool_name": "Bash",
        "session_id": "ordinary",
        "tool_use_id": "tool_install",
        "tool_input": {"command": "printf distributed"},
    }
    ordinary = subprocess.run(
        ["/bin/bash", str(installed)],
        input=json.dumps(event),
        capture_output=True,
        text=True,
        env=env,
        timeout=10,
    )
    assert (ordinary.returncode, ordinary.stdout, ordinary.stderr) == (0, "", "")
    state = home / ".claude/state/launch-level"
    assert not state.exists()

    (state / "sessions").mkdir(parents=True, mode=0o700)
    state.chmod(0o700)
    level = state / "sessions/installed"
    level.write_text("worktree\n")
    level.chmod(0o600)
    event["session_id"] = "installed"
    governed = subprocess.run(
        ["/bin/bash", str(installed)],
        input=json.dumps(event),
        capture_output=True,
        text=True,
        env=env,
        timeout=10,
    )
    assert governed.returncode == 0, governed.stderr
    output = json.loads(governed.stdout)["hookSpecificOutput"]
    assert "permissionDecision" not in output
    command = output["updatedInput"]["command"]
    assert shlex.split(command)[1] == str(installed)
    assert not (state / "requests").exists()
    executed = subprocess.run(
        ["/bin/bash", "-c", command],
        capture_output=True,
        text=True,
        env=env,
        cwd=tmp_path,
        timeout=10,
    )
    assert (executed.returncode, executed.stdout, executed.stderr) == (
        0,
        "distributed",
        "",
    )
    assert not list((state / "requests").iterdir())
    assert not list((state / "jobs").iterdir())


_LAUNCH_GUARD_HOOK = "~/.claude/hooks/launch-level-guard.sh"
_GUARD_EVENTS = ("UserPromptSubmit", "PreToolUse")


def _guard_count(registrations: list) -> int:
    return sum(
        h.get("command") == _LAUNCH_GUARD_HOOK
        for reg in registrations
        for h in reg.get("hooks", [])
    )


def _real_source_hooks() -> dict:
    root = Path(__file__).resolve().parents[2]
    return json.loads((root / "src/superclaude/hooks/hooks.json").read_text())["hooks"]


def test_launch_level_guard_script_is_packaged_listed_executable_and_mirrored():
    from superclaude.cli import install_hooks

    root = Path(__file__).resolve().parents[2]
    source = root / "src/superclaude/hooks/scripts/launch-level-guard.sh"
    mirror = root / "plugins/superclaude/hooks/scripts/launch-level-guard.sh"
    assert "launch-level-guard.sh" in install_hooks._FRESHNESS_SCRIPTS
    assert os.access(source, os.X_OK) and os.access(mirror, os.X_OK)
    assert source.read_bytes() == mirror.read_bytes()
    assert source.read_text().startswith("#!/bin/bash\n")


# T-23 / NFR-008: a byte change to the packaged L2 hook without a version bump
# fails here. Bump L2_VERSION_LINE in the hook and here, then re-pin the sha256.
L2_VERSION_LINE = "# launch-level-pre-push-version: 6"
L2_HOOK_SHA256 = "b7660113716ab322111639d8c44a44e1bbb80fe50c5d3b6c01c5df1679600985"


def test_launch_level_pre_push_script_is_packaged_listed_executable_and_mirrored():
    from superclaude.cli import install_hooks

    root = Path(__file__).resolve().parents[2]
    source = root / "src/superclaude/hooks/scripts/launch-level-pre-push.sh"
    mirror = root / "plugins/superclaude/hooks/scripts/launch-level-pre-push.sh"
    assert "launch-level-pre-push.sh" in install_hooks._FRESHNESS_SCRIPTS
    assert os.access(source, os.X_OK) and os.access(mirror, os.X_OK)
    assert source.read_bytes() == mirror.read_bytes()
    # OC-5: the hook's own shebang; the guard keeps its `#!/bin/bash\n` pin.
    assert source.read_text().startswith("#!/bin/bash -p\n")
    assert source.read_text().splitlines()[1] == L2_VERSION_LINE


def test_launch_level_pre_push_script_sha256_pin():
    import hashlib

    root = Path(__file__).resolve().parents[2]
    for rel in ("src", "plugins"):
        path = root / rel / "superclaude/hooks/scripts/launch-level-pre-push.sh"
        assert hashlib.sha256(path.read_bytes()).hexdigest() == L2_HOOK_SHA256, rel


@pytest.mark.parametrize("force", [False, True])
def test_launch_level_guard_real_install_registers_both_events_and_is_idempotent(
    tmp_path, force
):
    root = Path(__file__).resolve().parents[2]
    home = tmp_path / "isolated-home"
    target = home / ".claude/settings.json"
    assert target.resolve() != (Path.home() / ".claude/settings.json").resolve()
    target.parent.mkdir(parents=True)
    user_prompt = {
        "hooks": [{"type": "command", "command": "/user/prompt-policy", "timeout": 4}]
    }
    user_bash = {
        "matcher": "Bash",
        "hooks": [{"type": "command", "command": "/user/bash-policy", "timeout": 9}],
    }
    user_stop = {
        "hooks": [{"type": "command", "command": "/user/stop-policy", "timeout": 2}]
    }
    permissions = {"deny": ["Bash(rm *)"], "ask": ["Bash(git push *)"]}
    target.write_text(
        json.dumps(
            {
                "permissions": permissions,
                "hooks": {
                    "UserPromptSubmit": [user_prompt],
                    "PreToolUse": [user_bash],
                    "Stop": [user_stop],
                },
            }
        )
    )
    source_hooks = _real_source_hooks()

    ok, message = install_hooks(target_path=target, force=force)
    assert ok, message
    first_bytes = target.read_bytes()
    settings = json.loads(first_bytes)
    assert settings["permissions"] == permissions
    hooks = settings["hooks"]
    assert hooks["Stop"][0] == user_stop
    assert hooks["UserPromptSubmit"][0] == user_prompt
    assert hooks["PreToolUse"][0] == user_bash
    for event in _GUARD_EVENTS:
        assert _guard_count(hooks[event]) == 1
    for event, registrations in source_hooks.items():
        assert all(reg in hooks[event] for reg in registrations), event
    assert _LAUNCH_IDENTITY_HOOK in [
        h["command"] for h in hooks["PreToolUse"][-1]["hooks"]
    ]

    for second_force in (False, True):
        ok, message = install_hooks(target_path=target, force=second_force)
        assert ok, message
        assert target.read_bytes() == first_bytes

    installed = target.parent / "hooks/launch-level-guard.sh"
    source = root / "src/superclaude/hooks/scripts/launch-level-guard.sh"
    assert installed.read_bytes() == source.read_bytes()
    assert os.access(installed, os.X_OK)


_WORKER_STOP_COMMAND = "~/.claude/hooks/worker-stop-guard.sh"
_WORKER_STOP_REG = {
    "hooks": [{"type": "command", "command": _WORKER_STOP_COMMAND, "timeout": 5}]
}
# The ask format check (issue 1298) is registered on Stop after the worker guard.
_ASK_FORMAT_STOP_REG = {
    "hooks": [
        {
            "type": "command",
            "command": "~/.claude/hooks/ask-format-check.sh stop",
            "timeout": 5,
        }
    ]
}


def _assert_worker_stop_script_installed(target):
    root = Path(__file__).resolve().parents[2]
    installed = target.parent / "hooks/worker-stop-guard.sh"
    source = root / "src/superclaude/hooks/scripts/worker-stop-guard.sh"
    assert installed.read_bytes() == source.read_bytes()
    assert os.access(installed, os.X_OK)


@pytest.mark.parametrize("force", [False, True])
def test_worker_stop_guard_coexists_with_orca_shaped_user_stop_hook(tmp_path, force):
    target = tmp_path / "isolated-home/.claude/settings.json"
    assert target.resolve() != (Path.home() / ".claude/settings.json").resolve()
    target.parent.mkdir(parents=True)
    orca_stop = {
        "hooks": [
            {
                "type": "command",
                "command": (
                    'if [ -x "$HOME/.orca/agent-hooks/claude-hook.sh" ]; then '
                    '"$HOME/.orca/agent-hooks/claude-hook.sh"; fi'
                ),
                "timeout": 10,
            }
        ]
    }
    target.write_text(json.dumps({"hooks": {"Stop": [orca_stop]}}))

    ok, message = install_hooks(target_path=target, force=force)
    assert ok, message
    first_bytes = target.read_bytes()
    stop_list = json.loads(first_bytes)["hooks"]["Stop"]
    assert stop_list == [orca_stop, _WORKER_STOP_REG, _ASK_FORMAT_STOP_REG]

    for second_force in (False, True):
        ok, message = install_hooks(target_path=target, force=second_force)
        assert ok, message
        assert target.read_bytes() == first_bytes
    _assert_worker_stop_script_installed(target)


def test_worker_stop_guard_installs_alone_when_no_user_stop_hook(tmp_path):
    target = tmp_path / "isolated-home/.claude/settings.json"
    assert target.resolve() != (Path.home() / ".claude/settings.json").resolve()
    target.parent.mkdir(parents=True)
    target.write_text(json.dumps({"hooks": {}}))

    ok, message = install_hooks(target_path=target, force=False)
    assert ok, message
    assert json.loads(target.read_text())["hooks"]["Stop"] == [
        _WORKER_STOP_REG,
        _ASK_FORMAT_STOP_REG,
    ]
    _assert_worker_stop_script_installed(target)


@pytest.mark.parametrize("force", [False, True])
def test_launch_level_guard_upgrade_lands_before_launch_identity(tmp_path, force):
    """An install that predates the guard gains it in source order."""
    target = tmp_path / "isolated-home/.claude/settings.json"
    target.parent.mkdir(parents=True)
    source_hooks = _real_source_hooks()
    previous = {
        event: [
            reg
            for reg in registrations
            if not any(h.get("command") == _LAUNCH_GUARD_HOOK for h in reg["hooks"])
        ]
        for event, registrations in source_hooks.items()
    }
    assert all(_guard_count(previous[event]) == 0 for event in _GUARD_EVENTS)
    target.write_text(json.dumps({"hooks": previous}))

    ok, message = install_hooks(target_path=target, force=force)
    assert ok, message
    hooks = json.loads(target.read_text())["hooks"]
    for event in _GUARD_EVENTS:
        assert hooks[event] == source_hooks[event], event
    assert hooks["PreToolUse"][-1]["hooks"][0]["command"] == _LAUNCH_IDENTITY_HOOK


@pytest.mark.parametrize("force", [False, True])
def test_one_command_under_two_events_is_owned_per_event(
    fake_source_hooks, target_settings, force
):
    """The same command is registered and refreshed separately in each event."""
    shared = "~/.claude/hooks/launch-level-guard.sh"
    new_hook = {"type": "command", "command": shared, "timeout": 5}
    prompt_reg = {"hooks": [new_hook]}
    tool_reg = {"matcher": "^(Bash|Skill)$", "hooks": [new_hook]}
    (fake_source_hooks / "hooks/hooks.json").write_text(
        json.dumps(
            {"hooks": {"UserPromptSubmit": [prompt_reg], "PreToolUse": [tool_reg]}}
        )
    )
    stale_tool = {
        "matcher": "Bash",
        "hooks": [{"type": "command", "command": shared, "timeout": 1}],
    }
    user_same_matcher = {
        "matcher": "^(Bash|Skill)$",
        "hooks": [{"type": "command", "command": "/user/other", "timeout": 2}],
    }
    target_settings.write_text(
        json.dumps({"hooks": {"PreToolUse": [stale_tool, user_same_matcher]}})
    )

    for _ in range(2):
        ok, message = install_hooks(target_path=target_settings, force=force)
        assert ok, message
        hooks = json.loads(target_settings.read_text())["hooks"]
        assert hooks["UserPromptSubmit"] == [prompt_reg]
        expected_tool = tool_reg if force else stale_tool
        assert hooks["PreToolUse"] == [expected_tool, user_same_matcher]
