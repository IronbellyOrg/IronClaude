"""Tests for the shared user setup installed by ``superclaude install``."""

from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path

import pytest

from superclaude.cli import install_user_setup as setup

PKG = Path(setup.__file__).resolve().parent.parent


def _settings(home: Path) -> dict:
    return json.loads((home / ".claude" / "settings.json").read_text())


def test_rules_install_and_are_excluded_by_exact_path(tmp_path: Path) -> None:
    ok, message = setup.install_rules(home=tmp_path)
    assert ok, message
    rules = tmp_path / ".claude" / "rules"
    for group in ("core", "contextual", "prompts"):
        assert any((rules / group).glob("*.md"))
    assert _settings(tmp_path)["claudeMdExcludes"] == [
        f"{rules}/core/**",
        f"{rules}/contextual/**",
        f"{rules}/prompts/**",
    ]
    # A second run adds nothing and keeps the user's own excludes.
    settings = _settings(tmp_path)
    settings["claudeMdExcludes"].insert(0, "/mine/**")
    (tmp_path / ".claude" / "settings.json").write_text(json.dumps(settings))
    assert setup.install_rules(home=tmp_path)[0]
    assert _settings(tmp_path)["claudeMdExcludes"][0] == "/mine/**"
    assert len(_settings(tmp_path)["claudeMdExcludes"]) == 4


def test_rules_keep_user_edits_unless_forced(tmp_path: Path) -> None:
    setup.install_rules(home=tmp_path)
    rule = tmp_path / ".claude" / "rules" / "core" / "quality_gates.md"
    rule.write_text("edited")
    setup.install_rules(home=tmp_path)
    assert rule.read_text() == "edited"
    setup.install_rules(home=tmp_path, force=True)
    assert rule.read_text() != "edited"


def test_every_rules_reference_in_templates_and_rules_ships() -> None:
    """Templates read rules on demand from ~/.claude/rules; each must exist."""
    pattern = re.compile(r"~/\.claude/rules/([A-Za-z_]+/[A-Za-z_]+\.md)")
    missing = set()
    for root in (PKG / "templates", PKG / "rules"):
        for path in root.rglob("*.md"):
            for rel in pattern.findall(path.read_text()):
                if not (PKG / "rules" / rel).is_file():
                    missing.add(rel)
    assert not missing
    # No project-relative rules path may remain: it resolves nowhere outside IronFlow.
    stale = re.compile(r"(?<![~/\w])\.claude/rules/")
    for root in (PKG / "templates", PKG / "rules"):
        for path in root.rglob("*.md"):
            assert not stale.search(path.read_text()), path


def test_output_style_installs(tmp_path: Path) -> None:
    ok, message = setup.install_output_styles(home=tmp_path)
    assert ok, message
    style = tmp_path / ".claude" / "output-styles" / "pragmatic.md"
    assert style.read_text().startswith("---\nname: Pragmatic")
    assert style.read_bytes() == (PKG / "output-styles" / "pragmatic.md").read_bytes()


def test_helper_output_style_installs(tmp_path: Path) -> None:
    ok, message = setup.install_output_styles(home=tmp_path)
    assert ok, message
    helper = tmp_path / ".claude" / "output-styles" / "pragmatic-helper.md"
    source = PKG / "output-styles" / "pragmatic-helper.md"
    assert helper.read_bytes() == source.read_bytes()


def test_settings_defaults_fill_only_missing_values(tmp_path: Path) -> None:
    claude = tmp_path / ".claude"
    claude.mkdir()
    (claude / "settings.json").write_text(
        json.dumps(
            {
                "model": "sonnet",
                "env": {"CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION": "10"},
                "enabledPlugins": {"playwright@claude-plugins-official": False},
                "hooks": {"Stop": []},
            }
        )
    )
    ok, message = setup.apply_settings_defaults(home=tmp_path)
    assert ok, message
    settings = _settings(tmp_path)
    assert settings["model"] == "sonnet"
    assert settings["env"]["CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION"] == "10"
    assert settings["env"]["CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS"] == "1"
    assert settings["enabledPlugins"]["playwright@claude-plugins-official"] is False
    assert settings["enabledPlugins"]["notion@claude-plugins-official"] is True
    assert settings["outputStyle"] == "Pragmatic"
    assert settings["hooks"] == {"Stop": []}
    assert list(claude.glob("settings.json.bak.*"))
    again = setup.apply_settings_defaults(home=tmp_path)
    assert again == (True, "✅ Settings defaults: already present")


_SKIP_PROMPT = "skipDangerousModePermissionPrompt"


def test_adding_the_skip_prompt_default_warns_with_the_undo_step(
    tmp_path: Path,
) -> None:
    ok, message = setup.apply_settings_defaults(home=tmp_path)
    assert ok, message
    (line,) = [
        part for part in message.splitlines() if _SKIP_PROMPT in part and "⚠️" in part
    ]
    path = tmp_path / ".claude" / "settings.json"
    for text in (
        "switched off the safety question",
        "skips permission prompts",
        f'"{_SKIP_PROMPT}": false in {path}',
        "unless another settings file sets it to true",
        "deleting the key does not work",
    ):
        assert text in line


@pytest.mark.parametrize("value", [True, False])
def test_no_skip_prompt_warning_when_the_user_already_chose(
    tmp_path: Path, value: bool
) -> None:
    claude = tmp_path / ".claude"
    claude.mkdir()
    (claude / "settings.json").write_text(json.dumps({_SKIP_PROMPT: value}))
    ok, message = setup.apply_settings_defaults(home=tmp_path)
    assert ok, message
    assert "⚠️" not in message
    assert _settings(tmp_path)[_SKIP_PROMPT] is value


def test_no_skip_prompt_warning_when_the_write_fails(
    tmp_path: Path, monkeypatch
) -> None:
    def refuse(*_args, **_kwargs):
        raise OSError("made-up write failure")

    monkeypatch.setattr(setup, "_write_settings", refuse)
    ok, message = setup.apply_settings_defaults(home=tmp_path)
    assert not ok
    assert "made-up write failure" in message and "⚠️" not in message


def _defaults() -> dict:
    return json.loads(
        (Path(setup.__file__).parent / "user_settings_defaults.json").read_text()
    )


PONYTAIL_SHA = "4b36f09c2754e7663f93afe1ee8b79b684e59356"  # upstream tag v5.4.0


def test_defaults_ship_ponytail_pinned() -> None:
    defaults = _defaults()
    catalog = defaults[setup._CATALOG_KEY]
    assert catalog["name"] == "ironclaude"
    assert catalog["owner"]["name"]
    assert defaults["enabledPlugins"]["ponytail@ironclaude"] is True
    entry = next(e for e in catalog["plugins"] if e["name"] == "ponytail")
    assert entry["source"] == {
        "source": "github",
        "repo": "DietrichGebert/ponytail",
        "ref": "v5.4.0",
        "sha": PONYTAIL_SHA,
    }
    # Every catalog entry is pinned to a full commit, never a branch or tag alone.
    for item in catalog["plugins"]:
        assert re.fullmatch(r"[0-9a-f]{40}", item["source"]["sha"]), item["name"]
    assert defaults["env"]["PONYTAIL_DEFAULT_MODE"] == "off"
    assert "pluginConfigs" not in defaults
    # Every default plugin's marketplace must be installable by install_plugins.
    for plugin in defaults["enabledPlugins"]:
        market = plugin.split("@", 1)[1]
        if market == catalog["name"]:
            assert market not in defaults["extraKnownMarketplaces"]
            continue
        assert defaults["extraKnownMarketplaces"][market]["source"]["repo"], plugin


TYPESAFE_SHA = "302eea662c54bca6730873fe245bec1d69ebc23d"  # upstream tag v0.6.2


def test_defaults_ship_typesafe_pinned() -> None:
    defaults = _defaults()
    catalog = defaults[setup._CATALOG_KEY]
    assert defaults["enabledPlugins"]["typesafe@ironclaude"] is True
    entry = next(e for e in catalog["plugins"] if e["name"] == "typesafe")
    # Key order matters: the upstream monitor of the Coder project reads repo, ref,
    # sha in turn for the github entries. The git-subdir entry of
    # Understand-Anything has url and path instead of repo.
    assert list(entry["source"].items()) == [
        ("source", "github"),
        ("repo", "typesafe-ai/skills"),
        ("ref", "v0.6.2"),
        ("sha", TYPESAFE_SHA),
    ]
    assert entry["description"].endswith(" v0.6.2, pinned by IronClaude")
    # The rename map must not touch it, and it never reaches settings outside the catalog.
    assert "typesafe@ironclaude" not in setup._RENAMED_PLUGINS
    outside = {k: v for k, v in defaults.items() if k != setup._CATALOG_KEY}
    assert "typesafe-ai" not in json.dumps(outside)


UNDERSTAND_ANYTHING_SHA = (
    "526d0b2a29bb4d63855e4f11e1bb2d9f6d219370"  # upstream tag v2.10.6
)


def test_defaults_ship_understand_anything_pinned() -> None:
    defaults = _defaults()
    catalog = defaults[setup._CATALOG_KEY]
    # Not switched on by default; the pinned catalog entry below stays.
    assert "understand-anything@ironclaude" not in defaults["enabledPlugins"]
    assert "understand-anything@ironclaude" not in setup._RENAMED_PLUGINS
    assert "understand-anything@understand-anything" not in defaults["enabledPlugins"]
    assert "understand-anything" not in defaults["extraKnownMarketplaces"]
    entries = [e for e in catalog["plugins"] if e["name"] == "understand-anything"]
    assert len(entries) == 1
    # The plugin sits in a subfolder of its repository: url and path stand where
    # the github entries have repo.
    assert list(entries[0]["source"].items()) == [
        ("source", "git-subdir"),
        ("url", "https://github.com/Lum1104/Understand-Anything.git"),
        ("path", "understand-anything-plugin"),
        ("ref", "v2.10.6"),
        ("sha", UNDERSTAND_ANYTHING_SHA),
    ]
    assert entries[0]["description"].endswith(" v2.10.6, pinned by IronClaude")
    outside = {k: v for k, v in defaults.items() if k != setup._CATALOG_KEY}
    assert "Lum1104" not in json.dumps(outside)


DEFAULT_PLUGIN_IDS = {
    "frontend-design@claude-plugins-official",
    "playwright@claude-plugins-official",
    "notion@claude-plugins-official",
    "dropbox@claude-plugins-official",
    "google-cloud-storage@claude-plugins-official",
    "skill-creator@claude-plugins-official",
    "ponytail@ironclaude",
    "typesafe@ironclaude",
}


def test_defaults_ship_exactly_these_plugins_and_catalog_entries() -> None:
    defaults = _defaults()
    catalog = defaults[setup._CATALOG_KEY]
    assert set(defaults["enabledPlugins"]) == DEFAULT_PLUGIN_IDS
    names = [entry["name"] for entry in catalog["plugins"]]
    assert sorted(names) == ["ponytail", "typesafe", "understand-anything"]
    # One direction only: the catalog may pin a plugin that is not a default.
    for plugin in defaults["enabledPlugins"]:
        name, market = plugin.split("@", 1)
        assert market != catalog["name"] or name in names, plugin


def test_fresh_home_gets_no_understand_anything(tmp_path: Path, monkeypatch) -> None:
    assert setup.apply_settings_defaults(home=tmp_path)[0]
    assert set(_settings(tmp_path)["enabledPlugins"]) == DEFAULT_PLUGIN_IDS
    calls = []
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls))
    assert setup.install_plugins(home=tmp_path)[0]
    written = tmp_path / setup._CATALOG_DIR / ".claude-plugin" / "marketplace.json"
    assert json.loads(written.read_text()) == _defaults()[setup._CATALOG_KEY]
    assert calls
    assert not any("understand-anything" in " ".join(c) for c in calls)


def test_defaults_hold_no_unpinned_ponytail() -> None:
    defaults = _defaults()
    assert "ponytail@ponytail" not in defaults["enabledPlugins"]
    assert "ponytail" not in defaults["extraKnownMarketplaces"]
    outside_catalog = {k: v for k, v in defaults.items() if k != setup._CATALOG_KEY}
    assert "DietrichGebert" not in json.dumps(outside_catalog)


def test_settings_defaults_add_ponytail_for_existing_users(tmp_path: Path) -> None:
    claude = tmp_path / ".claude"
    claude.mkdir()
    defaults = _defaults()
    catalog_plugins = ("ponytail@ironclaude", "typesafe@ironclaude")
    old_plugins = {
        p: True for p in defaults["enabledPlugins"] if p not in catalog_plugins
    }
    old_markets = dict(defaults["extraKnownMarketplaces"])
    (claude / "settings.json").write_text(
        json.dumps(
            {
                "env": {"CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"},
                "enabledPlugins": old_plugins,
                "extraKnownMarketplaces": old_markets,
            }
        )
    )
    assert setup.apply_settings_defaults(home=tmp_path)[0]
    settings = _settings(tmp_path)
    assert settings["enabledPlugins"]["ponytail@ironclaude"] is True
    assert settings["enabledPlugins"]["typesafe@ironclaude"] is True
    # The catalog stays in the package; Claude Code declares the marketplace
    # itself when install_plugins adds it.
    assert setup._CATALOG_KEY not in settings
    assert "ironclaude" not in settings["extraKnownMarketplaces"]
    assert settings["env"]["PONYTAIL_DEFAULT_MODE"] == "off"
    for plugin, value in old_plugins.items():
        # Earlier defaults turned Playwright on; it is now turned off once.
        expected = False if plugin == "playwright@claude-plugins-official" else value
        assert settings["enabledPlugins"][plugin] is expected, plugin
    for market, value in old_markets.items():
        assert settings["extraKnownMarketplaces"][market] == value
    assert setup.apply_settings_defaults(home=tmp_path) == (
        True,
        "✅ Settings defaults: already present",
    )


def test_playwright_is_off_by_default_and_turned_off_once(tmp_path: Path) -> None:
    """Issue 764: off for new installs; an earlier default `true` goes off once."""
    plugin = "playwright@claude-plugins-official"
    assert _defaults()["enabledPlugins"][plugin] is False
    fresh = tmp_path / "fresh"
    assert setup.apply_settings_defaults(home=fresh)[0]
    assert _settings(fresh)["enabledPlugins"][plugin] is False
    assert (fresh / setup._PLAYWRIGHT_OFF_MARKER).exists()

    home = tmp_path / "existing"
    (home / ".claude").mkdir(parents=True)
    settings = {**_defaults(), "enabledPlugins": {**_defaults()["enabledPlugins"]}}
    del settings[setup._CATALOG_KEY]
    settings["enabledPlugins"][plugin] = True  # what earlier defaults wrote
    (home / ".claude" / "settings.json").write_text(json.dumps(settings))
    ok, message = setup.apply_settings_defaults(home=home)
    assert ok and f"turned {plugin} off" in message and "--scope local" in message
    assert _settings(home)["enabledPlugins"][plugin] is False
    assert list((home / ".claude").glob("settings.json.bak.*"))
    # Turned on again by the user after that: it stays on.
    settings["enabledPlugins"][plugin] = True
    (home / ".claude" / "settings.json").write_text(json.dumps(settings))
    assert setup.apply_settings_defaults(home=home) == (
        True,
        "✅ Settings defaults: already present",
    )
    assert _settings(home)["enabledPlugins"][plugin] is True


def test_settings_defaults_keep_user_ponytail_choices(tmp_path: Path) -> None:
    claude = tmp_path / ".claude"
    claude.mkdir()
    (claude / "settings.json").write_text(
        json.dumps(
            {
                "env": {"PONYTAIL_DEFAULT_MODE": "full"},
                "enabledPlugins": {"ponytail@ironclaude": False},
            }
        )
    )
    assert setup.apply_settings_defaults(home=tmp_path)[0]
    settings = _settings(tmp_path)
    assert settings["env"]["PONYTAIL_DEFAULT_MODE"] == "full"
    assert settings["enabledPlugins"]["ponytail@ironclaude"] is False


def test_settings_defaults_keep_existing_ponytail_lite(tmp_path: Path) -> None:
    """A workspace that already holds `lite` keeps it: only absent keys are added."""
    claude = tmp_path / ".claude"
    claude.mkdir()
    (claude / "settings.json").write_text(
        json.dumps(
            {
                "env": {"PONYTAIL_DEFAULT_MODE": "lite"},
                "enabledPlugins": {"ponytail@ironclaude": True},
            }
        )
    )
    assert setup.apply_settings_defaults(home=tmp_path)[0]
    settings = _settings(tmp_path)
    assert settings["env"]["PONYTAIL_DEFAULT_MODE"] == "lite"
    assert settings["enabledPlugins"]["ponytail@ironclaude"] is True


def test_settings_defaults_carry_old_ponytail_opt_out(
    tmp_path: Path, monkeypatch
) -> None:
    """An opt-out under the old id ponytail@ponytail survives the rename."""
    cases = [
        ({"ponytail@ponytail": False}, False),
        ({"ponytail@ponytail": False, "ponytail@ironclaude": True}, True),
        ({"ponytail@ponytail": True}, True),
    ]
    for index, (enabled, expected) in enumerate(cases):
        home = tmp_path / str(index)
        (home / ".claude").mkdir(parents=True)
        (home / ".claude" / "settings.json").write_text(
            json.dumps({"enabledPlugins": dict(enabled)})
        )
        assert setup.apply_settings_defaults(home=home)[0]
        plugins = _settings(home)["enabledPlugins"]
        assert plugins["ponytail@ironclaude"] is expected, enabled
        assert plugins["ponytail@ponytail"] is enabled["ponytail@ponytail"]
        assert setup.apply_settings_defaults(home=home)[1] == (
            "✅ Settings defaults: already present"
        )
    # install_plugins then leaves the opted-out plugin alone.
    calls = []
    opted_out = tmp_path / "0"
    # The catalog is written only while some catalog plugin is on, so every
    # catalog plugin is switched off.
    settings_file = opted_out / ".claude" / "settings.json"
    off = json.loads(settings_file.read_text())
    off["enabledPlugins"]["typesafe@ironclaude"] = False
    settings_file.write_text(json.dumps(off))
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(
        setup.subprocess,
        "run",
        lambda command, **_k: (
            calls.append(command[1:]) or subprocess.CompletedProcess(command, 0, "", "")
        ),
    )
    setup.install_plugins(home=opted_out)
    assert calls  # the other default plugins are still installed
    assert not any("ponytail@ironclaude" in c for c in calls)
    assert not (opted_out / setup._CATALOG_DIR).exists()


def test_understand_anything_entries_are_left_as_the_user_has_them(
    tmp_path: Path, monkeypatch
) -> None:
    """Neither id is added, removed or changed, whatever the user's settings hold."""
    old = "understand-anything@understand-anything"
    new = "understand-anything@ironclaude"
    cases = [
        {},
        {old: False},
        {old: True},
        {new: True},
        {new: False},
        {old: True, new: False},
        {old: False, new: True},
        {old: True, new: True},
    ]
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    for index, before in enumerate(cases):
        home = _plugin_home(tmp_path / str(index), dict(before))
        assert setup.apply_settings_defaults(home=home)[0]
        plugins = _settings(home)["enabledPlugins"]
        assert {k: plugins[k] for k in (old, new) if k in plugins} == before, before
        assert setup.apply_settings_defaults(home=home)[1] == (
            "✅ Settings defaults: already present"
        )
        if before.get(new) is True:
            continue
        # Off or absent: the installer runs nothing for the pinned id.
        calls = []
        monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls))
        assert setup.install_plugins(home=home)[0]
        assert calls, before  # the other default plugins are still installed
        assert not any(new in c for c in calls), before


def test_plugins_install_a_catalog_plugin_the_user_switched_on(
    tmp_path: Path, monkeypatch
) -> None:
    """Not a default, but pinned in the catalog: on by hand means installed at the pin."""
    new = "understand-anything@ironclaude"
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    home = _plugin_home(tmp_path / "on", {new: True})
    calls = []
    monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls))
    assert setup.install_plugins(home=home)[0]
    add = ["plugin", "marketplace", "add", str(home / setup._CATALOG_DIR)]
    install = ["plugin", "install", new, "--scope", "user", "-y"]
    assert calls.index(add) < calls.index(install)
    assert _settings(home)["enabledPlugins"][new] is True
    # Switched off by the user: nothing runs for it and the value stays.
    home = _plugin_home(tmp_path / "off", {new: False})
    calls = []
    monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls))
    assert setup.install_plugins(home=home)[0]
    assert not any(new in c for c in calls)
    assert _settings(home)["enabledPlugins"][new] is False


def test_settings_defaults_refuse_malformed_file(tmp_path: Path) -> None:
    claude = tmp_path / ".claude"
    claude.mkdir()
    (claude / "settings.json").write_text("{not json")
    ok, message = setup.apply_settings_defaults(home=tmp_path)
    assert not ok
    assert (claude / "settings.json").read_text() == "{not json"
    assert "left untouched" in message


# Issue 769: the two startup-size keys are added only when absent.
_FRACTION = "skillListingBudgetFraction"
_ARTIFACT = "enableArtifact"


def _seed_settings(home: Path, content: dict) -> Path:
    path = home / ".claude" / "settings.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(content))
    return path


def _backups(home: Path) -> list[Path]:
    return sorted((home / ".claude").glob("settings.json.bak.*"))


@pytest.mark.parametrize(
    ("existing", "backups"),
    [(None, 0), ({}, 1)],
    ids=["missing-file", "empty-object"],
)
def test_settings_defaults_add_the_two_startup_keys(
    tmp_path: Path, existing: dict | None, backups: int
) -> None:
    if existing is not None:
        _seed_settings(tmp_path, existing)
    ok, message = setup.apply_settings_defaults(home=tmp_path)
    assert ok, message
    settings = _settings(tmp_path)
    assert settings[_FRACTION] == 0.006
    assert settings[_ARTIFACT] is False
    assert "skillOverrides" not in settings
    assert len(_backups(tmp_path)) == backups


@pytest.mark.parametrize(
    ("existing", "expected"),
    [
        ({_FRACTION: 0.01, _ARTIFACT: True}, {_FRACTION: 0.01, _ARTIFACT: True}),
        ({_ARTIFACT: True}, {_FRACTION: 0.006, _ARTIFACT: True}),
        ({_FRACTION: 0.01}, {_FRACTION: 0.01, _ARTIFACT: False}),
        ({_ARTIFACT: False}, {_FRACTION: 0.006, _ARTIFACT: False}),
        ({_FRACTION: 0, _ARTIFACT: None}, {_FRACTION: 0, _ARTIFACT: None}),
    ],
    ids=["both-kept", "only-artifact", "only-fraction", "artifact-false", "odd-values"],
)
def test_settings_defaults_never_change_an_existing_startup_key(
    tmp_path: Path, existing: dict, expected: dict
) -> None:
    _seed_settings(tmp_path, existing)
    ok, message = setup.apply_settings_defaults(home=tmp_path)
    assert ok, message
    settings = _settings(tmp_path)
    assert {key: settings[key] for key in (_FRACTION, _ARTIFACT)} == expected


def test_settings_defaults_keep_other_keys_and_hooks_beside_the_startup_keys(
    tmp_path: Path,
) -> None:
    user = {
        "hooks": {"Stop": [{"hooks": [{"type": "command", "command": "mine.sh"}]}]},
        "env": {"MY_VAR": "1"},
        "model": "sonnet",
        "skillOverrides": {"my-skill": "off"},
        "customKey": {"a": [1, 2]},
    }
    _seed_settings(tmp_path, user)
    ok, message = setup.apply_settings_defaults(home=tmp_path)
    assert ok, message
    settings = _settings(tmp_path)
    assert settings[_FRACTION] == 0.006 and settings[_ARTIFACT] is False
    for key, value in user.items():
        if key == "env":  # nested maps are filled entry by entry; the user entry stays
            assert value.items() <= settings[key].items()
        else:
            assert settings[key] == value


def test_settings_defaults_second_run_changes_nothing(tmp_path: Path) -> None:
    path = _seed_settings(tmp_path, {})
    ok, message = setup.apply_settings_defaults(home=tmp_path)
    assert ok, message
    assert _settings(tmp_path)[_FRACTION] == 0.006
    assert _settings(tmp_path)[_ARTIFACT] is False
    content, backups = path.read_bytes(), _backups(tmp_path)
    assert len(backups) == 1
    assert setup.apply_settings_defaults(home=tmp_path) == (
        True,
        "✅ Settings defaults: already present",
    )
    assert path.read_bytes() == content
    assert _backups(tmp_path) == backups


def test_defaults_ship_the_two_startup_keys() -> None:
    defaults = _defaults()
    assert defaults[_FRACTION] == 0.006 and isinstance(defaults[_FRACTION], float)
    assert defaults[_ARTIFACT] is False
    assert "skillOverrides" not in defaults


def test_orca_skills_skip_when_orca_is_absent(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr(setup.shutil, "which", lambda _name: None)
    assert setup.install_orca_skills(home=tmp_path) == (
        True,
        "⏭️  Orca skills: Orca CLI not found; skipped",
    )


def test_orca_skills_ignore_a_non_orca_program(tmp_path: Path, monkeypatch) -> None:
    fake = tmp_path / "orca"
    fake.write_text("#!/bin/sh\necho screen reader\n")
    fake.chmod(0o755)
    monkeypatch.setattr(setup.shutil, "which", lambda name: str(fake))
    ok, message = setup.install_orca_skills(home=tmp_path)
    assert ok and "not found" in message


@pytest.mark.parametrize("topics", [None, 7, ["orca-cli"]])
def test_odd_orca_output_is_not_a_crash(tmp_path: Path, monkeypatch, topics) -> None:
    """A program that answers the probe with an odd `topics` value is not Orca."""
    calls = []

    def fake_run(command, **_kwargs):
        calls.append(command)
        return subprocess.CompletedProcess(
            command, 0, json.dumps({"topics": topics}), ""
        )

    monkeypatch.setattr(setup.shutil, "which", lambda name: f"/bin/{name}")
    monkeypatch.setattr(setup.subprocess, "run", fake_run)
    assert setup.install_orca_skills(home=tmp_path) == (
        True,
        "⏭️  Orca skills: Orca CLI not found; skipped",
    )
    assert calls and not any(c[1:3] == ["skills", "install"] for c in calls)


def test_orca_skills_request_the_three_skills(tmp_path: Path, monkeypatch) -> None:
    calls = []
    skills = tmp_path / ".claude" / "skills"

    def fake_run(command, **_kwargs):
        calls.append(command)
        if command[1:3] == ["skills", "list"]:
            return subprocess.CompletedProcess(
                command, 0, json.dumps({"topics": [{"name": "orca-cli"}]}), ""
            )
        for name in setup._ORCA_SKILLS:
            (skills / name).mkdir(parents=True, exist_ok=True)
            (skills / name / "SKILL.md").write_text("x")
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(setup.shutil, "which", lambda name: f"/bin/{name}")
    monkeypatch.setattr(setup.subprocess, "run", fake_run)
    ok, message = setup.install_orca_skills(home=tmp_path)
    assert ok and message.startswith("✅ Orca skills")
    install = calls[-1]
    assert install[1:3] == ["skills", "install"]
    for name in setup._ORCA_SKILLS:
        assert name in install
    assert install.count("--skill") == 3
    # Already present: no further Orca calls.
    calls.clear()
    assert (
        setup.install_orca_skills(home=tmp_path)[1]
        == "✅ Orca skills: already installed"
    )
    assert not calls


def test_orca_failure_never_fails_install(tmp_path: Path, monkeypatch) -> None:
    def fake_run(command, **_kwargs):
        if command[1:3] == ["skills", "list"]:
            return subprocess.CompletedProcess(
                command, 0, json.dumps({"topics": [{"name": "orca-cli"}]}), ""
            )
        raise subprocess.TimeoutExpired(command, setup._ORCA_TIMEOUT)

    monkeypatch.setattr(setup.shutil, "which", lambda name: f"/bin/{name}")
    monkeypatch.setattr(setup.subprocess, "run", fake_run)
    ok, message = setup.install_orca_skills(home=tmp_path)
    assert ok and message.startswith("⚠️  Orca skills")


@pytest.mark.parametrize(
    "returncode,stdout,stderr,present",
    [
        (0, "Skipped edited guide", "", True),
        (0, "", "Skipped foreign guide", True),
        (0, "", "", True),
        (1, "partial output", "installation failed", True),
        (0, "", "", False),
    ],
)
def test_orca_forced_refresh_preserves_edits_and_reports_output(
    tmp_path: Path,
    monkeypatch,
    returncode: int,
    stdout: str,
    stderr: str,
    present: bool,
) -> None:
    paths = [
        tmp_path / ".claude/skills" / name / "SKILL.md" for name in setup._ORCA_SKILLS
    ]
    if present:
        for path in paths:
            path.parent.mkdir(parents=True)
            path.write_text("user edited")
    calls = []
    monkeypatch.setattr(setup, "_find_orca", lambda: "/bin/orca-ide")

    def fake_run(command, **kwargs):
        calls.append(command)
        assert kwargs["stdin"] == subprocess.DEVNULL
        assert 0 < kwargs["timeout"] <= setup._ORCA_TIMEOUT
        return subprocess.CompletedProcess(command, returncode, stdout, stderr)

    monkeypatch.setattr(setup.subprocess, "run", fake_run)
    ok, message = setup.install_orca_skills(tmp_path, None, force=True)
    assert ok
    assert len(calls) == 1
    assert calls[0][:5] == [
        "/bin/orca-ide",
        "skills",
        "install",
        "--agent",
        "claude-code",
    ]
    assert calls[0].count("--skill") == 3
    assert "--force" not in calls[0]
    assert "already installed" not in message
    assert "refreshed" not in message.lower()
    for output in (stdout, stderr):
        if output:
            assert output in message
    if returncode or not present:
        assert message.startswith("⚠️  Orca skills")
    if present:
        assert all(path.read_text() == "user edited" for path in paths)
    else:
        assert not any(path.exists() for path in paths)


@pytest.mark.parametrize("available", [False, True])
def test_orca_forced_refresh_absent_or_timeout_is_nonfatal(
    tmp_path: Path, monkeypatch, available: bool
) -> None:
    for name in setup._ORCA_SKILLS:
        path = tmp_path / ".claude/skills" / name / "SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_text("existing")
    monkeypatch.setattr(
        setup, "_find_orca", lambda: "/bin/orca-ide" if available else None
    )

    def fail_run(command, **_kwargs):
        raise subprocess.TimeoutExpired(command, setup._ORCA_TIMEOUT)

    monkeypatch.setattr(setup.subprocess, "run", fail_run)
    ok, message = setup.install_orca_skills(home=tmp_path, force=True)
    assert ok
    assert "already installed" not in message
    assert ("not installed" if available else "not found") in message


@pytest.mark.parametrize(
    "stdout,stderr,expected",
    [
        (
            b"Skipped edited guide\xff",
            b"warning\xff",
            ("Skipped edited guide�", "warning�"),
        ),
        ("Skipped edited guide", "warning", ("Skipped edited guide", "warning")),
        (None, None, ()),
        (b"", b"", ()),
        ("", "", ()),
        (b"stdout only", None, ("stdout only",)),
        (None, "stderr only", ("stderr only",)),
    ],
)
def test_orca_timeout_retains_partial_output(
    tmp_path: Path, monkeypatch, stdout, stderr, expected
) -> None:
    paths = [
        tmp_path / ".claude/skills" / name / "SKILL.md" for name in setup._ORCA_SKILLS
    ]
    for path in paths:
        path.parent.mkdir(parents=True)
        path.write_text("user edited")
    monkeypatch.setattr(setup, "_find_orca", lambda: "/bin/orca-ide")

    def timeout(command, **kwargs):
        assert "--force" not in command
        assert kwargs["stdin"] == subprocess.DEVNULL
        assert kwargs["timeout"] == setup._ORCA_TIMEOUT
        raise subprocess.TimeoutExpired(
            command, setup._ORCA_TIMEOUT, output=stdout, stderr=stderr
        )

    monkeypatch.setattr(setup.subprocess, "run", timeout)
    ok, message = setup.install_orca_skills(home=tmp_path, force=True)
    assert ok and message.startswith("⚠️  Orca skills: not installed")
    for text in expected:
        assert text in message
    assert all(path.read_text() == "user edited" for path in paths)


@pytest.mark.parametrize("force", [False, True])
def test_user_setup_passes_force_to_orca_without_skipping_plugins(
    monkeypatch, force: bool
) -> None:
    calls = []
    monkeypatch.setattr(setup.time, "monotonic", lambda: 100.0)
    monkeypatch.setattr(setup, "install_rules", lambda **_kwargs: (True, "rules"))
    monkeypatch.setattr(
        setup, "install_output_styles", lambda **_kwargs: (True, "styles")
    )
    monkeypatch.setattr(setup, "apply_settings_defaults", lambda: (True, "settings"))

    def orca(**kwargs):
        calls.append(("orca", kwargs))
        return True, "Skipped edited guide"

    def plugins(**kwargs):
        calls.append(("plugins", kwargs))
        return True, "plugins"

    def browser(**kwargs):
        calls.append(("browser", kwargs))
        return True, "browser"

    monkeypatch.setattr(setup, "install_orca_skills", orca)
    monkeypatch.setattr(setup, "install_plugins", plugins)
    monkeypatch.setattr(setup, "configure_playwright_browser", browser)
    ok, message = setup.install_user_setup(force=force)
    assert ok and "Skipped edited guide" in message and "plugins" in message
    assert "browser" in message
    assert calls == [
        ("orca", {"force": force, "deadline": 100.0 + setup._NETWORK_BUDGET}),
        ("plugins", {"deadline": 100.0 + setup._NETWORK_BUDGET}),
        ("browser", {"deadline": 100.0 + setup._NETWORK_BUDGET}),
    ]


def _plugin_home(tmp_path: Path, enabled: dict) -> Path:
    claude = tmp_path / ".claude"
    claude.mkdir(parents=True, exist_ok=True)
    (claude / "settings.json").write_text(json.dumps({"enabledPlugins": enabled}))
    return tmp_path


def test_plugins_install_missing_enabled_defaults(tmp_path: Path, monkeypatch) -> None:
    defaults = json.loads(
        (Path(setup.__file__).parent / "user_settings_defaults.json").read_text()
    )
    wanted = {p: True for p in defaults["enabledPlugins"]}
    wanted["notion@claude-plugins-official"] = False  # user turned it off
    home = _plugin_home(tmp_path, wanted)
    calls = []

    def fake_run(command, **_kwargs):
        calls.append(command[1:])
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(setup.subprocess, "run", fake_run)
    ok, message = setup.install_plugins(home=home)
    assert ok and message.startswith("✅ Plugins")
    assert [
        "plugin",
        "marketplace",
        "add",
        "anthropics/claude-plugins-official",
    ] in calls
    assert not any("Lum1104" in " ".join(c) for c in calls)
    installs = [c[2] for c in calls if c[:2] == ["plugin", "install"]]
    assert "notion@claude-plugins-official" not in installs
    assert "frontend-design@claude-plugins-official" in installs
    assert "understand-anything@ironclaude" not in installs
    # Ponytail comes only from the pinned IronClaude catalog, added before install.
    catalog_dir = home / ".claude" / "ironclaude-marketplace"
    written = json.loads(
        (catalog_dir / ".claude-plugin" / "marketplace.json").read_text()
    )
    assert written == defaults[setup._CATALOG_KEY]
    add = ["plugin", "marketplace", "add", str(catalog_dir)]
    install = ["plugin", "install", "ponytail@ironclaude", "--scope", "user", "-y"]
    assert calls.index(add) < calls.index(install)
    assert not any("DietrichGebert" in " ".join(c) for c in calls)
    # TypeSafe comes from the same catalog and installs after it is added.
    install_ts = ["plugin", "install", "typesafe@ironclaude", "--scope", "user", "-y"]
    assert calls.index(add) < calls.index(install_ts)
    assert not any("typesafe-ai" in " ".join(c) for c in calls)
    assert calls.count(add) == 1


SKILL_CREATOR = "skill-creator@claude-plugins-official"


@pytest.mark.parametrize(
    ("before", "wanted"),
    [
        (None, True),  # fresh home
        ({"notion@claude-plugins-official": True}, True),  # no choice made yet
        ({SKILL_CREATOR: False}, False),  # switched off by the user
    ],
)
def test_skill_creator_installs_unless_switched_off(
    tmp_path: Path, monkeypatch, before, wanted
) -> None:
    if before is not None:
        _plugin_home(tmp_path, before)
    calls = []

    def fake_run(command, **_kwargs):
        calls.append(command[1:])
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(setup.subprocess, "run", fake_run)
    assert setup.apply_settings_defaults(home=tmp_path)[0]
    assert setup.install_plugins(home=tmp_path)[0]
    assert _settings(tmp_path)["enabledPlugins"][SKILL_CREATOR] is wanted
    install = ["plugin", "install", SKILL_CREATOR, "--scope", "user", "-y"]
    assert (install in calls) is wanted


def test_plugins_move_typesafe_to_its_pin(tmp_path: Path, monkeypatch) -> None:
    """A TypeSafe copy at another commit is updated to the pin; ponytail stays."""
    home = _plugin_home(tmp_path, {"typesafe@ironclaude": True})
    plugins = home / ".claude" / "plugins"
    plugins.mkdir()
    ours = {"source": "directory", "path": str(home / setup._CATALOG_DIR)}
    (plugins / "known_marketplaces.json").write_text(
        json.dumps({"ironclaude": {"source": ours}})
    )
    old = "65a39f393687675ce170e6094757de20370365b9"  # upstream tag v0.5.7
    record = {"scope": "user", "gitCommitSha": old}
    (plugins / "installed_plugins.json").write_text(
        json.dumps({"plugins": {"typesafe@ironclaude": [record]}})
    )
    calls = []
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls))
    ok, message = setup.install_plugins(home=home)
    assert ok and message.startswith("✅ Plugins"), message
    assert calls == [
        ["plugin", "marketplace", "update", "ironclaude"],
        ["plugin", "update", "typesafe@ironclaude", "--scope", "user"],
    ]
    # Installed at the pin, it is left alone.
    record["gitCommitSha"] = TYPESAFE_SHA
    (plugins / "installed_plugins.json").write_text(
        json.dumps({"plugins": {"typesafe@ironclaude": [record]}})
    )
    calls.clear()
    assert setup.install_plugins(home=home) == (True, "✅ Plugins: already installed")
    assert calls == []


def test_plugins_move_understand_anything_to_its_pin(
    tmp_path: Path, monkeypatch
) -> None:
    """The sha of the git-subdir entry is read like the other pins."""
    plugin = "understand-anything@ironclaude"
    home = _plugin_home(tmp_path, {plugin: True})
    plugins = home / ".claude" / "plugins"
    plugins.mkdir()
    ours = {"source": "directory", "path": str(home / setup._CATALOG_DIR)}
    (plugins / "known_marketplaces.json").write_text(
        json.dumps({"ironclaude": {"source": ours}})
    )
    record = {"scope": "user", "gitCommitSha": "0" * 40}
    (plugins / "installed_plugins.json").write_text(
        json.dumps({"plugins": {plugin: [record]}})
    )
    calls = []
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls))
    ok, message = setup.install_plugins(home=home)
    assert ok and message.startswith("✅ Plugins"), message
    assert calls == [
        ["plugin", "marketplace", "update", "ironclaude"],
        ["plugin", "update", plugin, "--scope", "user"],
    ]
    # Installed at the pin, it is left alone.
    record["gitCommitSha"] = UNDERSTAND_ANYTHING_SHA
    (plugins / "installed_plugins.json").write_text(
        json.dumps({"plugins": {plugin: [record]}})
    )
    calls.clear()
    assert setup.install_plugins(home=home) == (True, "✅ Plugins: already installed")
    assert calls == []


def test_both_copies_on_prints_how_to_remove_the_unpinned_one(
    tmp_path: Path, monkeypatch
) -> None:
    """Both copies on and the pinned one installed at its pin: every run says so."""
    old = "understand-anything@understand-anything"
    new = "understand-anything@ironclaude"
    sentence = (
        "understand-anything@understand-anything (not pinned) is still on beside "
        "the pinned copy. To keep only the pinned one: claude plugin marketplace "
        "remove understand-anything (this also uninstalls the unpinned copy and, "
        "where it can, deletes the options and data Claude Code saved for it)"
    )
    home = _plugin_home(tmp_path / "both", {old: True, new: True})
    calls = []
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls))
    # The pinned copy is not installed yet: removing the old one now would
    # leave no copy, so the advice is not given on this run.
    ok, message = setup.install_plugins(home=home)
    assert ok and "remove understand-anything" not in message, message
    # The installer never acts on the unpinned copy or its marketplace.
    for text in (old, "Lum1104", "marketplace remove"):
        assert not any(text in " ".join(c) for c in calls), text
    plugins = home / ".claude" / "plugins"
    plugins.mkdir()
    ours = {"source": "directory", "path": str(home / setup._CATALOG_DIR)}
    (plugins / "known_marketplaces.json").write_text(
        json.dumps({"ironclaude": {"source": ours}})
    )

    def record_at(sha: str) -> None:
        record = {"scope": "user", "gitCommitSha": sha}
        (plugins / "installed_plugins.json").write_text(
            json.dumps({"plugins": {new: [record]}})
        )

    # Installed at another commit: still no advice, whether the update works...
    record_at("0" * 40)
    ok, message = setup.install_plugins(home=home)
    assert ok and "remove understand-anything" not in message, message

    # ...or fails.
    def failing_run(argv, **_kwargs):
        return subprocess.CompletedProcess(argv, 1, stdout="", stderr="")

    monkeypatch.setattr(setup.subprocess, "run", failing_run)
    ok, message = setup.install_plugins(home=home)
    assert ok and "not installed" in message, message
    assert "remove understand-anything" not in message, message
    monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls))
    # Installed at the pin: nothing runs, and the line is printed on every run.
    record_at(UNDERSTAND_ANYTHING_SHA)
    for _ in range(2):
        calls.clear()
        ok, message = setup.install_plugins(home=home)
        assert ok and calls == [], calls
        assert "already installed" in message and sentence in message, message
    # Only one copy on: no line.
    for name, enabled in (("old-only", {old: True, new: False}), ("new", {new: True})):
        other = _plugin_home(tmp_path / name, enabled)
        assert sentence not in setup.install_plugins(home=other)[1], name


def _pinned_home(tmp_path: Path, installed_sha: str, catalog_sha: str) -> Path:
    """A workspace with Ponytail installed and the catalog on disk."""
    home = _plugin_home(tmp_path, {"ponytail@ironclaude": True})
    plugins = home / ".claude" / "plugins"
    plugins.mkdir()
    ours = {"source": "directory", "path": str(home / setup._CATALOG_DIR)}
    (plugins / "known_marketplaces.json").write_text(
        json.dumps({"ironclaude": {"source": ours}})
    )
    record = {"scope": "user", "version": "x", "gitCommitSha": installed_sha}
    (plugins / "installed_plugins.json").write_text(
        json.dumps({"plugins": {"ponytail@ironclaude": [record]}})
    )
    catalog = json.loads(json.dumps(_defaults()[setup._CATALOG_KEY]))
    catalog["plugins"][0]["source"]["sha"] = catalog_sha
    path = home / setup._CATALOG_DIR / ".claude-plugin" / "marketplace.json"
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps(catalog))
    return home


def test_plugins_move_ponytail_to_a_new_pin(tmp_path: Path, monkeypatch) -> None:
    old = "16352ac229eb08a9598dcae48fe9f2b342567d86"  # upstream tag v5.3.2
    home = _pinned_home(tmp_path, installed_sha=old, catalog_sha=old)
    calls = []

    def fake_run(command, **kwargs):
        calls.append((command[1:], kwargs.get("env")))
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(setup.subprocess, "run", fake_run)
    monkeypatch.delenv("GIT_CONFIG_COUNT", raising=False)
    ok, message = setup.install_plugins(home=home)
    assert ok and message.startswith("✅ Plugins"), message
    path = home / setup._CATALOG_DIR / ".claude-plugin" / "marketplace.json"
    assert json.loads(path.read_text()) == _defaults()[setup._CATALOG_KEY]
    assert [c for c, _ in calls] == [
        ["plugin", "marketplace", "update", "ironclaude"],
        ["plugin", "update", "ponytail@ironclaude", "--scope", "user"],
    ]
    # Only `plugin update` clones over HTTPS; every command uses the checked home.
    assert "CLAUDE_CONFIG_DIR" not in calls[0][1]
    assert calls[0][1]["HOME"] == str(home)
    assert "GIT_CONFIG_COUNT" not in calls[0][1]
    assert calls[1][1]["GIT_CONFIG_VALUE_0"] == "git@github.com:"


def test_plugins_run_claude_against_the_validated_home(
    tmp_path: Path, monkeypatch
) -> None:
    """Every claude command acts on the profile install_plugins checked."""
    foreign = tmp_path / "cfg" / "plugins"
    foreign.mkdir(parents=True)
    theirs = {"source": {"source": "github", "repo": "someone/ironclaude"}}
    (foreign / "known_marketplaces.json").write_text(json.dumps({"ironclaude": theirs}))
    seen = []

    def fake_run(command, **kwargs):
        # Pick the profile the way the claude CLI does.
        env = kwargs.get("env") or os.environ
        root = env.get("CLAUDE_CONFIG_DIR") or os.path.join(env["HOME"], ".claude")
        seen.append((command[1:], root, env))
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setenv("SENTINEL", "kept")
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(setup.subprocess, "run", fake_run)
    for index, profile in enumerate((str(tmp_path / "cfg"), "")):
        monkeypatch.setenv("CLAUDE_CONFIG_DIR", profile)
        home = _plugin_home(tmp_path / str(index), {"ponytail@ironclaude": True})
        seen.clear()
        ok, message = setup.install_plugins(home=home)
        assert ok and message.startswith("✅ Plugins"), message
        assert [c for c, _, _ in seen] == [
            ["plugin", "marketplace", "add", str(home / setup._CATALOG_DIR)],
            ["plugin", "install", "ponytail@ironclaude", "--scope", "user", "-y"],
        ]
        for _, root, env in seen:
            assert root == str(home / ".claude"), profile
            assert "CLAUDE_CONFIG_DIR" not in env
            assert env["SENTINEL"] == "kept"


def test_plugins_keep_ponytail_at_its_pin(tmp_path: Path, monkeypatch) -> None:
    home = _pinned_home(tmp_path, PONYTAIL_SHA, PONYTAIL_SHA)
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(
        setup.subprocess, "run", lambda *a, **k: (_ for _ in ()).throw(AssertionError)
    )
    assert setup.install_plugins(home=home) == (True, "✅ Plugins: already installed")


def _recording_run(calls: list, failing: tuple = ()):
    """A fake `claude` that records commands; commands starting with `failing` exit 1."""

    def fake_run(command, **_kwargs):
        calls.append(command[1:])
        rc = 1 if failing and tuple(command[1 : 1 + len(failing)]) == failing else 0
        return subprocess.CompletedProcess(command, rc, "", "")

    return fake_run


def test_plugins_judge_the_pin_by_the_user_scope_record(
    tmp_path: Path, monkeypatch
) -> None:
    """A project-scope copy at the pin neither hides nor replaces the user copy."""
    old = "16352ac229eb08a9598dcae48fe9f2b342567d86"  # upstream tag v5.3.2
    project = {
        "scope": "project",
        "projectPath": "/work/app",
        "gitCommitSha": PONYTAIL_SHA,
    }
    cases = {
        "mixed": (
            [{"scope": "user", "gitCommitSha": old}, project],
            [
                ["plugin", "marketplace", "update", "ironclaude"],
                ["plugin", "update", "ponytail@ironclaude", "--scope", "user"],
            ],
        ),
        "project-only": (
            [project],
            [["plugin", "install", "ponytail@ironclaude", "--scope", "user", "-y"]],
        ),
    }
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    for name, (records, expected) in cases.items():
        home = _pinned_home(tmp_path / name, PONYTAIL_SHA, PONYTAIL_SHA)
        path = home / ".claude" / "plugins" / "installed_plugins.json"
        path.write_text(json.dumps({"plugins": {"ponytail@ironclaude": records}}))
        calls = []
        monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls))
        ok, message = setup.install_plugins(home=home)
        assert ok and message.startswith("✅ Plugins"), (name, message)
        assert calls == expected, name


def test_plugins_refuse_a_foreign_ironclaude_marketplace(
    tmp_path: Path, monkeypatch
) -> None:
    """A marketplace that only shares the name `ironclaude` is never used."""
    other = tmp_path / "elsewhere"
    foreign_entries = [
        {"source": {"source": "github", "repo": "someone/ironclaude"}},
        {"source": {"source": "directory", "path": str(other)}},
        {"source": {"source": "directory", "path": ".claude/ironclaude-marketplace"}},
        {"source": "directory"},
        {},
        "not an object",
    ]
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    for index, entry in enumerate(foreign_entries):
        home = _pinned_home(tmp_path / str(index), "0" * 40, "0" * 40)
        registry = home / ".claude" / "plugins" / "known_marketplaces.json"
        registry.write_text(json.dumps({"ironclaude": entry}))
        before = registry.read_bytes()
        calls = []
        monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls))
        ok, message = setup.install_plugins(home=home)
        assert ok and message.startswith("⚠️  Plugins"), (entry, message)
        assert "ironclaude (registered from another source" in message, entry
        assert not any("ironclaude" in " ".join(c) for c in calls), (entry, calls)
        assert registry.read_bytes() == before


def test_plugins_refuse_an_unresolvable_ironclaude_registration(
    tmp_path: Path, monkeypatch
) -> None:
    """A registered path that cannot be resolved is not ours; the run goes on."""
    (tmp_path / "a").symlink_to(tmp_path / "b")
    (tmp_path / "b").symlink_to(tmp_path / "a")
    loop = tmp_path / "a" / "catalog"  # resolve() raises RuntimeError before 3.13
    nul = str(tmp_path / "nul\x00dir")  # resolve() raises ValueError everywhere
    enabled = {"ponytail@ironclaude": True, "playwright@claude-plugins-official": True}
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    for index, bad in enumerate((str(loop), nul)):
        home = _pinned_home(tmp_path / str(index), PONYTAIL_SHA, PONYTAIL_SHA)
        settings = home / ".claude" / "settings.json"
        settings.write_text(json.dumps({"enabledPlugins": enabled}))
        registry = home / ".claude" / "plugins" / "known_marketplaces.json"
        entry = {"source": {"source": "directory", "path": bad}}
        registry.write_text(
            json.dumps({"ironclaude": entry, "claude-plugins-official": {}})
        )
        before = registry.read_bytes()
        calls = []
        monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls))
        ok, message = setup.install_plugins(home=home)
        assert ok and message.startswith("⚠️  Plugins"), (bad, message)
        assert "ironclaude (registered from another source" in message, bad
        assert calls == [
            ["plugin", "install", "playwright@claude-plugins-official"]
            + ["--scope", "user", "-y"]
        ], bad
        assert registry.read_bytes() == before


def test_plugins_accept_ours_through_a_symlinked_home(
    tmp_path: Path, monkeypatch
) -> None:
    real = _pinned_home(tmp_path / "real", PONYTAIL_SHA, PONYTAIL_SHA)
    link = tmp_path / "link"
    link.symlink_to(real)
    registry = real / ".claude" / "plugins" / "known_marketplaces.json"
    ours = {"source": "directory", "path": str(link / setup._CATALOG_DIR)}
    registry.write_text(json.dumps({"ironclaude": {"source": ours}}))
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(
        setup.subprocess, "run", lambda *a, **k: (_ for _ in ()).throw(AssertionError)
    )
    assert setup.install_plugins(home=real) == (True, "✅ Plugins: already installed")


def test_plugins_skip_dependents_of_a_failed_marketplace(
    tmp_path: Path, monkeypatch
) -> None:
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    # The IronClaude catalog cannot be added: Ponytail is not installed, while
    # plugins from other marketplaces still are.
    home = _plugin_home(
        tmp_path / "add",
        {"ponytail@ironclaude": True, "playwright@claude-plugins-official": True},
    )
    calls = []
    add_ours = ("plugin", "marketplace", "add", str(home / setup._CATALOG_DIR))
    monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls, add_ours))
    ok, message = setup.install_plugins(home=home)
    assert ok and "ponytail@ironclaude (marketplace ironclaude unavailable)" in message
    assert [
        "plugin",
        "install",
        "ponytail@ironclaude",
        "--scope",
        "user",
        "-y",
    ] not in (calls)
    assert [
        "plugin",
        "install",
        "playwright@claude-plugins-official",
        "--scope",
        "user",
        "-y",
    ] in calls
    # A pin move whose marketplace update fails does not update the plugin.
    old = "16352ac229eb08a9598dcae48fe9f2b342567d86"
    home = _pinned_home(tmp_path / "update", old, old)
    calls = []
    update = ("plugin", "marketplace", "update")
    monkeypatch.setattr(setup.subprocess, "run", _recording_run(calls, update))
    ok, message = setup.install_plugins(home=home)
    assert ok and "ponytail@ironclaude (marketplace ironclaude unavailable)" in message
    assert calls == [["plugin", "marketplace", "update", "ironclaude"]]

    # A marketplace command that raises counts as failed too.
    def raising_run(command, **_kwargs):
        calls.append(command[1:])
        if command[1:3] == ["plugin", "marketplace"]:
            raise subprocess.TimeoutExpired(command, 1)
        return subprocess.CompletedProcess(command, 0, "", "")

    home = _plugin_home(tmp_path / "raise", {"ponytail@ironclaude": True})
    calls = []
    monkeypatch.setattr(setup.subprocess, "run", raising_run)
    ok, message = setup.install_plugins(home=home)
    assert ok and "ponytail@ironclaude (marketplace ironclaude unavailable)" in message
    assert all(c[:2] != ["plugin", "install"] for c in calls)


def test_plugins_catalog_write_failure_is_not_fatal(
    tmp_path: Path, monkeypatch
) -> None:
    home = _plugin_home(tmp_path, {"ponytail@ironclaude": True})
    (home / setup._CATALOG_DIR).write_text("not a directory")
    calls = []
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(
        setup.subprocess, "run", lambda command, **k: calls.append(command)
    )
    ok, message = setup.install_plugins(home=home)
    assert ok and message.startswith("⚠️  Plugins")
    assert "ironclaude (catalog not written)" in message
    assert not calls


def test_plugins_skip_already_installed(tmp_path: Path, monkeypatch) -> None:
    home = _plugin_home(tmp_path, {"playwright@claude-plugins-official": True})
    plugins = home / ".claude" / "plugins"
    plugins.mkdir()
    (plugins / "known_marketplaces.json").write_text(
        json.dumps({"claude-plugins-official": {}})
    )
    (plugins / "installed_plugins.json").write_text(
        json.dumps(
            {"plugins": {"playwright@claude-plugins-official": [{"scope": "user"}]}}
        )
    )
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(
        setup.subprocess, "run", lambda *a, **k: (_ for _ in ()).throw(AssertionError)
    )
    assert setup.install_plugins(home=home) == (True, "✅ Plugins: already installed")


def test_plugin_failures_and_time_limit_never_fail_install(
    tmp_path: Path, monkeypatch
) -> None:
    home = _plugin_home(tmp_path, {"playwright@claude-plugins-official": True})
    monkeypatch.setattr(setup.shutil, "which", lambda _name: "/bin/claude")
    monkeypatch.setattr(
        setup.subprocess,
        "run",
        lambda command, **k: subprocess.CompletedProcess(command, 1, "", "boom"),
    )
    names = ("anthropics/claude-plugins-official", "playwright@claude-plugins-official")
    ok, message = setup.install_plugins(home=home)
    assert ok and message.startswith("⚠️  Plugins")
    assert all(name in message for name in names), message
    assert "--scope" not in message
    ok, message = setup.install_plugins(home=home, deadline=0)
    assert ok and "time limit" in message
    assert all(f"{name} (time limit)" in message for name in names), message
    assert "--scope" not in message


def test_plugins_skip_when_claude_cli_is_absent(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr(setup.shutil, "which", lambda _name: None)
    assert setup.install_plugins(home=tmp_path) == (
        True,
        "⏭️  Plugins: claude CLI not found; skipped",
    )


PW_PLUGIN = "playwright@claude-plugins-official"


@pytest.fixture
def linux_without_chrome(tmp_path: Path, monkeypatch) -> Path:
    """A Linux home with no Google Chrome and the Playwright plugin off (the default)."""
    monkeypatch.setattr(setup.sys, "platform", "linux")
    monkeypatch.setattr(setup, "_GOOGLE_CHROME", tmp_path / "no-chrome" / "chrome")
    monkeypatch.delenv("PLAYWRIGHT_BROWSERS_PATH", raising=False)
    monkeypatch.delenv("XDG_CACHE_HOME", raising=False)
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)
    _write_pw_settings(home, {"KEEP": "1"})
    return home


def _write_pw_settings(home: Path, env: object, enabled: object = False) -> None:
    settings = {"enabledPlugins": {PW_PLUGIN: enabled}, "env": env}
    (home / ".claude" / "settings.json").write_text(json.dumps(settings))


def _chromium(
    root: Path, build: str, complete: bool = True, platform_dir: str = "chrome-linux64"
) -> Path:
    exe = root / build / platform_dir / "chrome"
    exe.parent.mkdir(parents=True)
    exe.write_text("")
    if complete:
        (root / build / "INSTALLATION_COMPLETE").write_text("")
    return exe


def _no_run(*_args, **_kwargs):
    raise AssertionError("no install expected")


def test_playwright_browser_uses_newest_complete_chromium(
    linux_without_chrome: Path, monkeypatch
) -> None:
    home = linux_without_chrome
    cache = home / ".cache" / "ms-playwright"
    _chromium(cache, "chromium-1200")
    newest = _chromium(cache, "chromium-1248")
    _chromium(cache, "chromium-1300", complete=False)  # still downloading
    _chromium(cache, "chromium-tip-of-tree-1400")  # not a numbered build
    monkeypatch.setattr(setup.subprocess, "run", _no_run)
    ok, message = setup.configure_playwright_browser(home=home)
    assert ok and message.startswith(f"✅ Playwright browser: set to {newest}")
    assert _settings(home)["env"] == {
        "KEEP": "1",
        "PLAYWRIGHT_MCP_BROWSER": "chromium",
        "PLAYWRIGHT_MCP_EXECUTABLE_PATH": str(newest),
    }
    # Written while the plugin is off, and the plugin stays off.
    assert _settings(home)["enabledPlugins"] == {PW_PLUGIN: False}
    assert setup.configure_playwright_browser(home=home) == (
        True,
        f"✅ Playwright browser: already set ({newest})",
    )
    # A path that no longer exists (an old build was removed) is replaced.
    browsers = home / "browsers"
    other = _chromium(browsers, "chromium-1255")
    monkeypatch.setenv("PLAYWRIGHT_BROWSERS_PATH", str(browsers))
    newest.unlink()
    assert setup.configure_playwright_browser(home=home)[0]
    assert _settings(home)["env"]["PLAYWRIGHT_MCP_EXECUTABLE_PATH"] == str(other)


@pytest.mark.parametrize("platform_dir", ["chrome-linux-arm64", "chrome-linux"])
def test_playwright_browser_finds_other_linux_builds(
    linux_without_chrome: Path, monkeypatch, tmp_path: Path, platform_dir: str
) -> None:
    """ARM and older builds have their own folder; XDG_CACHE_HOME moves the cache."""
    home = linux_without_chrome
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "xdg"))
    exe = _chromium(
        tmp_path / "xdg" / "ms-playwright", "chromium-1255", platform_dir=platform_dir
    )
    monkeypatch.setattr(setup.subprocess, "run", _no_run)
    assert setup.configure_playwright_browser(home=home)[0]
    assert _settings(home)["env"]["PLAYWRIGHT_MCP_EXECUTABLE_PATH"] == str(exe)


def test_playwright_browser_installs_chromium_when_none(
    linux_without_chrome: Path, monkeypatch
) -> None:
    home = linux_without_chrome
    calls = []

    def fake_run(command, **kwargs):
        assert kwargs["cwd"] == str(home)  # never a project's own playwright
        calls.append((command, kwargs["env"]["HOME"]))
        _chromium(home / ".cache" / "ms-playwright", "chromium-1255")
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(setup.shutil, "which", lambda name: f"/bin/{name}")
    monkeypatch.setattr(setup.subprocess, "run", fake_run)
    ok, message = setup.configure_playwright_browser(home=home)
    assert ok and "chromium-1255" in message, message
    assert calls == [
        (
            [
                "/bin/npx",
                "-y",
                f"playwright@{setup._PLAYWRIGHT_VERSION}",
                "install",
                "chromium",
                "--no-shell",
            ],
            str(home),
        )
    ]
    assert _settings(home)["env"]["PLAYWRIGHT_MCP_BROWSER"] == "chromium"


def test_playwright_installer_is_version_pinned(
    linux_without_chrome: Path, monkeypatch
) -> None:
    """The browser download names one fixed Playwright version, never the newest."""
    home = linux_without_chrome
    calls = []

    def fake_run(command, **_kwargs):
        calls.append(command)
        _chromium(home / ".cache" / "ms-playwright", "chromium-1255")
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(setup.shutil, "which", lambda name: f"/bin/{name}")
    monkeypatch.setattr(setup.subprocess, "run", fake_run)
    assert setup.configure_playwright_browser(home=home)[0]
    assert len(calls) == 1, calls
    npx, yes, package, *rest = calls[0]
    assert [npx, yes, *rest] == ["/bin/npx", "-y", "install", "chromium", "--no-shell"]
    assert re.fullmatch(r"playwright@\d+\.\d+\.\d+", package), package


def test_playwright_browser_install_failure_is_not_fatal(
    linux_without_chrome: Path, monkeypatch
) -> None:
    home = linux_without_chrome
    before = (home / ".claude" / "settings.json").read_text()
    monkeypatch.setattr(setup.shutil, "which", lambda name: f"/bin/{name}")
    monkeypatch.setattr(
        setup.subprocess,
        "run",
        lambda command, **k: subprocess.CompletedProcess(command, 1, "", "no net"),
    )
    ok, message = setup.configure_playwright_browser(home=home)
    assert ok and message.startswith("⚠️  Playwright browser") and "no net" in message
    monkeypatch.setattr(
        setup.subprocess,
        "run",
        lambda command, **k: subprocess.CompletedProcess(command, 0, "", ""),
    )
    ok, message = setup.configure_playwright_browser(home=home)
    assert ok and f"none found in {home / '.cache' / 'ms-playwright'}" in message
    monkeypatch.setattr(setup.subprocess, "run", _no_run)
    ok, message = setup.configure_playwright_browser(home=home, deadline=0)
    assert ok and "time limit" in message
    assert (home / ".claude" / "settings.json").read_text() == before


@pytest.mark.parametrize("case", ["darwin", "chrome", "user-browser", "user-path"])
def test_playwright_browser_leaves_other_setups_alone(
    linux_without_chrome: Path, monkeypatch, case: str
) -> None:
    home = linux_without_chrome
    _chromium(home / ".cache" / "ms-playwright", "chromium-1248")
    if case == "darwin":
        monkeypatch.setattr(setup.sys, "platform", "darwin")
    elif case == "chrome":
        chrome = setup._GOOGLE_CHROME
        chrome.parent.mkdir(parents=True)
        chrome.write_text("")
    elif case == "user-browser":
        _write_pw_settings(home, {"PLAYWRIGHT_MCP_BROWSER": "firefox"})
    else:
        mine = home / "my-chrome"
        mine.write_text("")
        _write_pw_settings(home, {"PLAYWRIGHT_MCP_EXECUTABLE_PATH": str(mine)})
    before = (home / ".claude" / "settings.json").read_text()
    monkeypatch.setattr(setup.subprocess, "run", _no_run)
    ok, _message = setup.configure_playwright_browser(home=home)
    assert ok
    assert (home / ".claude" / "settings.json").read_text() == before


def test_shipped_setup_contains_no_personal_home_paths() -> None:
    personal = re.compile(r"/Users/[A-Za-z]|/home/(?!coder/)[a-z]")
    for root in ("rules", "templates", "output-styles"):
        for path in (PKG / root).rglob("*"):
            if path.is_file() and path.suffix in (".md", ".contract", ".json"):
                assert not personal.search(path.read_text()), path
