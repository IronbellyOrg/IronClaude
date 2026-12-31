"""Tier mode for ccsession: tier settings, launch selection, picker and failover.

Tier mode is the Coder-workspace behaviour (models and windows come from the
workspace env file); the Mac keeps profiles. These tests never touch the real
workspace env file, the network, or the model-data cache.
"""

from __future__ import annotations

import errno
import gzip
import http.server
import io
import json
import os
import random
import re
import runpy
import signal
import socket
import ssl
import stat
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "ccsession-tag"
sys.path.insert(0, str(SKILL_DIR))
import models  # noqa: E402

# The Coder env block (spec 12.1, layout of central defaults release 20261110-1: Tier 2b added, Tier 3 two
# slots, Tier 4 three), as it appears in defaults.sh.
TIER_BLOCK = """\
# AI defaults (non-secret)
export T0Model01_WINDOW_DOC=ignored
export T0_WINDOW=850000
export T0Model01=gpt-6.3-astra
export T0Model01_WINDOW=850000
export T0Model02=claude-fable-5-1
export T0Model02_WINDOW=1000000
export T1a_WINDOW=850000
export T1aModel01=claude-opus-5-6
export T1aModel01_WINDOW=1000000
export T1aModel02=claude-sonnet-5-6
export T1aModel02_WINDOW=1000000
export T1b_WINDOW=850000
export T1bModel01=claude-sonnet-5-6
export T1bModel01_WINDOW=1000000
export T1bModel02="gpt-6.1-sol"
export T1bModel02_WINDOW=850000
export T1bModel03=muse-wonder-full-1.0
export T1bModel03_WINDOW=1000000
export T2_WINDOW=500000
export T2Model01=muse-spark-1.3
export T2Model01_WINDOW=950000
export T2Model02=grok-4.7
export T2Model02_WINDOW=500000
export T2Model03='Qwen3.8-max'
export T2Model03_WINDOW=1000000
export T2Model04=glm-5.3
export T2Model04_WINDOW=1000000
export T2Model05=muse-wonder-1.0
export T2Model05_WINDOW=1000000
export T2Model06=gpt-6.1-sol
export T2Model06_WINDOW=850000
export T2b_WINDOW=900000
export T2bModel01=gpt-6.1-terra
export T2bModel01_WINDOW=850000
export T2bModel02=glm-5.3
export T2bModel02_WINDOW=1000000
export T2bModel03='Qwen3.8-max'
export T2bModel03_WINDOW=1000000
export T2bModel04=muse-wonder-1.0
export T2bModel04_WINDOW=1000000
export T3_WINDOW=900000
export T3Model01=glm-5.3
export T3Model01_WINDOW=1000000
export T3Model02='Qwen3.8-max'
export T3Model02_WINDOW=1000000
export T4_WINDOW=500000
export T4Model01=gpt-6-luna
export T4Model01_WINDOW=850000
export T4Model02=claude-haiku-5-5
export T4Model02_WINDOW=900000
export T4Model03=grok-4.7
export T4Model03_WINDOW=500000
export T4Model04=muse-ember-1.1
export T4Model04_WINDOW=1000000
export CCSESSION_DEFAULT_TIER=tier2
export ANTHROPIC_MODEL="grok-4.6[1m]"
echo not-an-export
"""

# Today's Coder env (before the env change): tier models but no windows.
TODAY_BLOCK = """\
export T00Model01=gpt-6-astra
export T0Model01=gpt-6-sol
export T0Model02=claude-opus-5-6
export T1Model01=gpt-6-terra
export T2Model01=grok-4.7
export codex=gpt-codex
"""


@pytest.fixture(autouse=True)
def _isolated(monkeypatch, tmp_path_factory):
    """No network, private cache, and no tier settings unless a test adds them."""
    monkeypatch.setenv("CCSESSION_MODELS_REFRESH", "0")
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path_factory.mktemp("cache")))
    monkeypatch.setenv(
        "AIDEV_AI_DEFAULTS_PATH", "/nonexistent/ccsession-test/defaults.sh"
    )
    for name in list(os.environ):
        if name.startswith("T") and ("Model" in name or name.endswith("_WINDOW")):
            monkeypatch.delenv(name)
    for name in (
        "ANTHROPIC_MODEL",
        "CCSESSION_DEFAULT_TIER",
        "CCSESSION_SHOW_ALL_MODELS",
        "CCSESSION_TIERS",
        "CCSESSION_ACCESS",
        "CCSESSION_TIER_RULES",
        "CCSESSION_MODEL_ORDER",
        "CODER_WORKSPACE_OWNER_NAME",
        "CODER_WORKSPACE_OWNER_ROLES",
        # Shim tuning read by models._settings_key: exported in a shell, they
        # would change the settings port that a test computes in this process.
        "CCSESSION_COOLDOWN_SECONDS",
        "CCSESSION_FIRST_BYTE_TIMEOUT",
        "CCSESSION_FAILS_BEFORE_SWITCH",
        "CCSESSION_PARK_SECONDS",
        "CCSESSION_PARK_MAX_SECONDS",
        # A permission choice or flag override exported in the developer's shell
        # would change the flags the launch tests expect (and a bad value makes
        # ccsession exit 2).
        "CCSESSION_PERMISSIONS",
        "CC_CLAUDE_FLAGS",
    ):
        monkeypatch.delenv(name, raising=False)


TIER_IDS = [f"claude-gw-tier{n}[1m]" for n in ("0", "1a", "1b", "2", "2b", "3", "4")]


def _defaults(tmp_path: Path, text: str = TIER_BLOCK) -> Path:
    path = tmp_path / "aienv.d" / "defaults.sh"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return path


def _allowed_env(**extra: str) -> dict[str, str]:
    """A short allowed environment for a script under test: PATH and the names `_isolated` sets."""
    env = {
        k: os.environ[k]
        for k in (
            "PATH",
            "CCSESSION_MODELS_REFRESH",
            "XDG_CACHE_HOME",
            "AIDEV_AI_DEFAULTS_PATH",
        )
        if k in os.environ
    }
    env.update(extra)
    return env


# --- tier settings (models.py) -------------------------------------------------


def test_defaults_file_is_parsed_not_sourced(tmp_path: Path) -> None:
    values = models.read_defaults_file(_defaults(tmp_path))
    assert values["T1bModel02"] == "gpt-6.1-sol"  # double quotes dropped
    assert values["T2Model03"] == "Qwen3.8-max"  # single quotes dropped
    assert values["T2_WINDOW"] == "500000"
    assert values["CCSESSION_DEFAULT_TIER"] == "tier2"
    # Only tier settings are taken; other exports and commands are ignored.
    assert "ANTHROPIC_MODEL" not in values
    assert "T0Model01_WINDOW_DOC" not in values
    assert models.read_defaults_file(tmp_path / "missing.sh") == {}


def test_todays_coder_env_keeps_tier_mode_off(tmp_path: Path, monkeypatch) -> None:
    """Coder already sets T0Model01; only a tier window may switch tier mode on."""
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path, TODAY_BLOCK)))
    assert not models.tier_mode()
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    assert models.tier_mode()
    monkeypatch.setenv("CCSESSION_TIERS", "0")
    assert not models.tier_mode()


def test_defaults_file_wins_over_stale_shell_env(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setenv("T2Model01", "old-model")
    monkeypatch.setenv("T2_WINDOW", "200000")
    assert models.tier_mode()  # env fallback when there is no file
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    tiers = models.resolve_tiers()
    assert tiers["tier2"]["models"][0] == ("T2Model01", "muse-spark-1.3", 950000)
    assert tiers["tier2"]["window"] == 500000
    assert [m for _, m, _ in tiers["tier1b"]["models"]] == [
        "claude-sonnet-5-6",
        "gpt-6.1-sol",
        "muse-wonder-full-1.0",
    ]
    assert list(tiers) == [
        "tier0",
        "tier1a",
        "tier1b",
        "tier2",
        "tier2b",
        "tier3",
        "tier4",
    ]


def test_missing_tier_variable_is_named(tmp_path: Path, monkeypatch) -> None:
    text = TIER_BLOCK.replace("export T2Model03_WINDOW=1000000\n", "")
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path, text)))
    with pytest.raises(ValueError, match="T2Model03_WINDOW"):
        models.resolve_tiers()
    text = TIER_BLOCK.replace("export T1a_WINDOW=850000\n", "")
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path, text)))
    with pytest.raises(ValueError, match="T1a_WINDOW"):
        models.resolve_tiers()


def test_shipped_data_defines_tier2b_between_tier2_and_tier3() -> None:
    data = json.loads(models.BUNDLED.read_text())
    assert list(data["tiers"]) == [
        "tier0",
        "tier1a",
        "tier1b",
        "tier2",
        "tier2b",
        "tier3",
        "tier4",
    ]
    slots = {k: v["models_env"] for k, v in data["tiers"].items()}
    assert slots["tier2b"] == [f"T2bModel0{i}" for i in range(1, 5)]
    assert slots["tier3"] == ["T3Model01", "T3Model02"]
    assert slots["tier4"] == ["T4Model01", "T4Model04", "T4Model02", "T4Model03"]


def test_workspace_env_without_t2b_slots_names_the_missing_slot(
    tmp_path: Path, monkeypatch
) -> None:
    # Merge-order hazard (issue 488): this JSON reaches every workspace from
    # master, so a workspace still on the pre-20261110-1 env file fails loudly
    # and names the slot instead of silently dropping the tier.
    lines = [
        ln
        for ln in TIER_BLOCK.splitlines(keepends=True)
        if not ln.startswith(("export T2bModel", "export T2b_WINDOW"))
    ]
    monkeypatch.setenv(
        "AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path, "".join(lines)))
    )
    with pytest.raises(ValueError, match="T2bModel01 is not set"):
        models.resolve_tiers()


def test_tier4_order_is_luna_ember_haiku_grok(tmp_path: Path, monkeypatch) -> None:
    # Issue 523: Tier 4 lists T4Model01, T4Model04, T4Model02, T4Model03, so the slot
    # numbers read out of order; ccsession orders a tier by the slot names in the list.
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    tier4 = models.resolve_tiers()["tier4"]
    assert tier4["models"] == [
        ("T4Model01", "gpt-6-luna", 850000),
        ("T4Model04", "muse-ember-1.1", 1000000),
        ("T4Model02", "claude-haiku-5-5", 900000),
        ("T4Model03", "grok-4.7", 500000),
    ]
    assert tier4["window"] == 500000


def test_workspace_env_without_t4model04_names_the_missing_slot(
    tmp_path: Path, monkeypatch
) -> None:
    # Merge-order hazard (issue 523): this JSON reaches every workspace from master, so a
    # workspace whose env file has no T4Model04 fails loudly and names the slot and tier.
    lines = [
        ln
        for ln in TIER_BLOCK.splitlines(keepends=True)
        if not ln.startswith("export T4Model04")
    ]
    monkeypatch.setenv(
        "AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path, "".join(lines)))
    )
    with pytest.raises(ValueError, match=r"T4Model04 is not set.*tier4"):
        models.resolve_tiers()


def test_ember_window_comes_from_t4model04(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    assert models.model_window("muse-ember-1.1") == (1000000, "T4Model04")
    # With no tier settings the model is still on the shipped 1M list.
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(tmp_path / "missing.sh"))
    assert models.model_window("muse-ember-1.1") == (
        models.ONE_MILLION,
        "not in any tier; 1M list",
    )


def test_shipped_picker_lists_muse_ember() -> None:
    picker = json.loads(models.BUNDLED.read_text())["picker"]
    assert picker["show"].index("muse-ember-1.1") == 12
    assert "muse-ember-1.1" in picker["one_million_context"]
    assert picker["display_overrides"]["muse-ember-1.1"] == "Muse Ember 1.1"


def test_shipped_picker_lists_astra_6_3_not_the_old_astra() -> None:
    picker = json.loads(models.BUNDLED.read_text())["picker"]
    # Astra 6.3 takes the picker slot the old Astra held (second, after Opus 5.6).
    assert picker["show"].index("gpt-6.3-astra") == 1
    assert "gpt-6-astra" not in picker["show"]
    assert "gpt-6.3-astra" in picker["one_million_context"]
    assert picker["display_overrides"]["gpt-6.3-astra"] == "GPT 6.3 Astra"


def test_shipped_picker_lists_opus_and_sonnet_5_6_not_5_5() -> None:
    picker = json.loads(models.BUNDLED.read_text())["picker"]
    # 5.6 takes the picker slots 5.5 held: Opus first, Sonnet ninth (issue 1643).
    assert picker["show"].index("claude-opus-5-6") == 0
    assert picker["show"].index("claude-sonnet-5-6") == 8
    for old in ("claude-opus-5-5", "claude-sonnet-5-5"):
        assert old not in picker["show"]
        assert old not in picker["one_million_context"]
        assert old not in picker["display_overrides"]
    assert "claude-opus-5-6" in picker["one_million_context"]
    assert "claude-sonnet-5-6" in picker["one_million_context"]
    assert picker["display_overrides"]["claude-opus-5-6"] == "Claude Opus 5.6"
    assert picker["display_overrides"]["claude-sonnet-5-6"] == "Claude Sonnet 5.6"
    # Astra keeps the slot the Astra 6.3 change gave it.
    assert picker["show"].index("gpt-6.3-astra") == 1
    profile = json.loads(models.BUNDLED.read_text())["profiles"]["claude"]
    assert profile["model"] == "claude-opus-5-6[1m]"
    assert profile["label"] == "Opus 5.6 and 1M context"


def test_tier_rule_naming_tier2b_needs_it_defined(tmp_path: Path, monkeypatch) -> None:
    text = TIER_BLOCK + 'export CCSESSION_ACCESS="bob=tier2b:tier2b,tier3"\n'
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path, text)))
    monkeypatch.setenv("CODER_WORKSPACE_OWNER_NAME", "bob")
    assert list(models.resolve_tiers()) == ["tier2b", "tier3"]
    data = json.loads(models.BUNDLED.read_text())
    del data["tiers"]["tier2b"]
    with pytest.raises(ValueError, match="tier2b is not a defined tier"):
        models.resolve_tiers(data)


def test_named_model_window_comes_from_its_tier_slot(
    tmp_path: Path, monkeypatch
) -> None:
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    assert models.model_window("gpt-6.3-astra") == (850000, "T0Model01")
    assert models.model_window("claude-fable-5-1") == (1000000, "T0Model02")
    assert models.model_window("grok-4.7") == (500000, "T2Model02")
    assert models.model_window("some-new-model") == (200000, "not in any tier")
    data = json.loads(models.BUNDLED.read_text())
    data["picker"]["one_million_context"].append("big-new-model")
    assert models.model_window("big-new-model", data=data) == (
        models.ONE_MILLION,
        "not in any tier; 1M list",
    )


def test_named_model_window_ignores_slots_no_tier_uses(
    tmp_path: Path, monkeypatch
) -> None:
    # The workspace file keeps the old T1Model0N slots for older ccsession;
    # they sort before T1aModel01 but no tier reads them, so a model picked by
    # name must take the same window as the picker (compact_settings).
    text = (
        TIER_BLOCK
        + "export T1Model01=claude-opus-5-6\nexport T1Model01_WINDOW=300000\n"
    )
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path, text)))
    window = models.compact_settings()["modelSettings"]["claude-opus-5-6"]
    assert window["autoCompactWindow"] == 1000000
    assert models.model_window("claude-opus-5-6") == (1000000, "T1aModel01")


def test_version_order_is_numeric() -> None:
    assert models._version_key("2026-10-01.10") > models._version_key("2026-10-01.9")
    assert models._version_key("2026-10-02.1") > models._version_key("2026-10-01.99")


def test_load_prefers_numerically_newer_copy(tmp_path: Path, monkeypatch) -> None:
    bundled = json.loads(models.BUNDLED.read_text())
    cache = Path(os.environ["XDG_CACHE_HOME"]) / "ccsession"
    cache.mkdir(parents=True)
    predecessor = json.loads(
        json.dumps(bundled)
        .replace("glm-5.4", "glm-5.3")
        .replace("qwen4-max", "Qwen3.8-max")
    )
    predecessor["version"] = "2026-11-11.1"
    assert models.validate(predecessor) == ""
    (cache / "models.json").write_text(json.dumps(predecessor))
    active, source = models.load()
    assert source == "bundled" and active == bundled
    assert active["profiles"]["glm"]["model"] == "glm-5.4"
    assert active["profiles"]["qwen"]["model"] == "qwen4-max"
    newer = dict(bundled, version=bundled["version"].split(".")[0] + ".10")
    (cache / "models.json").write_text(json.dumps(newer))
    monkeypatch.setattr(models, "BUNDLED", tmp_path / "bundled.json")
    (tmp_path / "bundled.json").write_text(
        json.dumps(dict(bundled, version=bundled["version"].split(".")[0] + ".9"))
    )
    assert models.load()[0]["version"].endswith(".10")


def test_old_picker_keys_are_rejected() -> None:
    data = json.loads(models.BUNDLED.read_text())
    assert models.validate(data) == ""
    data["picker"]["remove"] = []
    assert "replaced by picker.show" in models.validate(data)
    data = json.loads(models.BUNDLED.read_text())
    data["tiers"]["tier9"] = {"models_env": ["ANTHROPIC_MODEL"]}
    assert "models_env" in models.validate(data)


def test_shim_port_separates_show_all_and_env_settings(
    tmp_path: Path, monkeypatch
) -> None:
    path = _defaults(tmp_path)
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(path))
    # A file other than the standard one is a different setting.
    assert models.shim_port(4010) != 4010
    monkeypatch.setattr(models, "DEFAULTS_FILE", str(path))
    assert models.shim_port(4010) == 4010
    shared = models.settings_digest()
    monkeypatch.setenv("CCSESSION_SHOW_ALL_MODELS", "1")
    assert models.settings_digest() != shared
    show_all = models.shim_port(4010)
    assert 4011 <= show_all <= 4107
    monkeypatch.delenv("CCSESSION_SHOW_ALL_MODELS")
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(tmp_path / "none.sh"))
    monkeypatch.setenv("T2_WINDOW", "500000")
    first = models.shim_port(4010)
    monkeypatch.setenv("T2_WINDOW", "400000")
    assert first != 4010 and models.shim_port(4010) != first


def test_refresh_never_replaces_a_newer_cache(tmp_path: Path, monkeypatch) -> None:
    """A CDN node still serving the previous file must not roll the cache back."""
    bundled = json.loads(models.BUNDLED.read_text())
    cache = Path(os.environ["XDG_CACHE_HOME"]) / "ccsession"
    cache.mkdir(parents=True)
    newer = dict(bundled, version="2099-01-01.2")
    (cache / "models.json").write_text(json.dumps(newer))
    older = json.dumps(dict(bundled, version="2099-01-01.1")).encode()

    class Old(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("ETag", '"old"')
            self.end_headers()
            self.wfile.write(older)

        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Old)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        result = {}
        models._fetch(f"http://127.0.0.1:{server.server_port}/m.json", result)
    finally:
        server.shutdown()
    assert result["status"] == "older than cached"
    assert json.loads((cache / "models.json").read_text())["version"] == "2099-01-01.2"


# --- launch selection (ccsession) ---------------------------------------------


def _launch(
    tmp_path: Path, *args: str, defaults: str | None = TIER_BLOCK, **extra: str
):
    """Run ccsession with a fake claude and a fake running shim; return (rc, out, err, seen)."""
    env = _launch_env(tmp_path, defaults, **extra)
    proc = subprocess.run(
        [str(SKILL_DIR / "ccsession"), *args],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )
    seen = (
        json.loads((tmp_path / "seen.json").read_text())
        if (tmp_path / "seen.json").exists()
        else None
    )
    return proc.returncode, proc.stdout, proc.stderr, seen


def _launch_env(
    tmp_path: Path, defaults: str | None = TIER_BLOCK, **extra: str
) -> dict[str, str]:
    """The environment of _launch: a fake claude that writes seen.json and a fake running shim."""
    home = tmp_path / "home"
    home.mkdir(exist_ok=True)
    fake_claude = tmp_path / "claude"
    fake_claude.write_text(
        """#!/usr/bin/env python3
import json, os, sys
json.dump({
    "argv": sys.argv[1:],
    "context": os.environ.get("CLAUDE_CODE_MAX_CONTEXT_TOKENS", ""),
    "compact": os.environ.get("CLAUDE_CODE_AUTO_COMPACT_WINDOW", ""),
    "settings": sys.argv[sys.argv.index("--settings") + 1] if "--settings" in sys.argv else "",
    "custom": os.environ.get("ANTHROPIC_CUSTOM_MODEL_OPTION", ""),
    "base_url": os.environ.get("ANTHROPIC_BASE_URL", ""),
    "api_key": os.environ.get("ANTHROPIC_API_KEY", ""),
    "auth_token": os.environ.get("ANTHROPIC_AUTH_TOKEN", ""),
    "opus_model": os.environ.get("ANTHROPIC_DEFAULT_OPUS_MODEL", ""),
    "sonnet_model": os.environ.get("ANTHROPIC_DEFAULT_SONNET_MODEL", ""),
    "haiku_model": os.environ.get("ANTHROPIC_DEFAULT_HAIKU_MODEL", ""),
}, open(os.environ["SEEN_FILE"], "w"))
"""
    )
    fake_lsof = tmp_path / "lsof"
    fake_lsof.write_text("#!/bin/sh\nprintf '4242\\n'\n")
    fake_curl = tmp_path / "curl"
    # A running shim with this session's settings (digest from models.py).
    fake_curl.write_text(
        f"#!/bin/sh\nd=$(python3 {SKILL_DIR / 'models.py'} settings-digest)\n"
        f"c=$(python3 {SKILL_DIR / 'models.py'} code-digest "
        f"{SKILL_DIR / 'local-gateway-alias-proxy.py'})\n"
        'printf \'{"service":"ccsession-gateway-alias-proxy",'
        '"upstream":"http://gateway.example:4000/cli","port":4555,'
        '"model_data":"t","tiers":{},"show_all":false,"settings":"%s",'
        '"code":"%s"}\' "$d" "$c"\n'
    )
    for f in (fake_claude, fake_lsof, fake_curl):
        f.chmod(f.stat().st_mode | stat.S_IXUSR)
    env = _allowed_env()
    env.update(
        {
            "HOME": str(home),
            "CLAUDE_BIN": str(fake_claude),
            "PATH": f"{tmp_path}:{env['PATH']}",
            "ANTHROPIC_BASE_URL": "http://gateway.example:4000/cli",
            "CC_SHIM_PORT": "4555",
            "CC_SHIM_SCRIPT": str(SKILL_DIR / "local-gateway-alias-proxy.py"),
            "SEEN_FILE": str(tmp_path / "seen.json"),
            "AIDEV_AI_DEFAULTS_PATH": str(_defaults(tmp_path, defaults))
            if defaults is not None
            else str(tmp_path / "no-defaults.sh"),
        }
    )
    env.update(extra)
    (tmp_path / "seen.json").unlink(missing_ok=True)
    return env


def _compact(seen: dict, model: str) -> int:
    """The auto-compact window ccsession passed for one model (--settings)."""
    settings = json.loads(seen["settings"])
    return settings["modelSettings"][model]["autoCompactWindow"]


def _model_arg(seen: dict) -> str:
    argv = seen["argv"]
    return argv[argv.index("--model") + 1]


def test_default_tier_sets_model_and_tier_window(tmp_path: Path) -> None:
    rc, out, err, seen = _launch(tmp_path, "work")
    assert rc == 0, err
    assert _model_arg(seen) == "claude-gw-tier2[1m]"
    assert seen["context"] == "500000"
    # One window per tier and model, so a /model switch takes the new
    # tier's window; no env value pins one window for the whole session.
    assert seen["compact"] == ""
    assert _compact(seen, "claude-gw-tier2") == 500000
    assert _compact(seen, "claude-gw-tier1a") == 850000
    assert seen["custom"] == ""  # tiers are already in the picker
    assert seen["base_url"] == "http://127.0.0.1:4555"  # shim is always on
    assert "tier2" in err and "muse-spark-1.3" in err
    assert out == ""


def test_orca_relaunch_reopens_the_tabs_session_on_the_default_tier(
    tmp_path: Path,
) -> None:
    # Coder #433 in a tier-mode workspace: after a restart Orca relaunches the
    # tab with ccsession-orca and its default option only; the tab's recorded
    # session is resumed by name, with the tier settings of a normal launch.
    import fcntl
    import pty
    import termios

    session = "abc12345-0000-0000-0000-000000000000"
    env = _launch_env(tmp_path)
    for name in (
        "CLAUDECODE",
        "XDG_STATE_HOME",
        "CCSESSION_ASK_TIMEOUT",
        "CCSESSION_NAME",
    ):
        env.pop(name, None)
    env.update(ORCA_PANE_KEY="tab-1:leaf-1", ORCA_TERMINAL_HANDLE="term_after")
    folder = str(tmp_path.resolve())
    projects = tmp_path / "home" / ".claude" / "projects" / folder.replace("/", "-")
    (projects / "topics").mkdir(parents=True)
    (projects / "topics" / "brain.txt").write_text(f"{session}\n")
    (projects / f"{session}.jsonl").write_text("{}\n")
    tabs = tmp_path / "home" / ".local" / "state" / "ccsession" / "orca-tabs"
    tabs.mkdir(parents=True)
    (tabs / "tab-1+leaf-1").write_text(f"{session}\n{folder}\nterm_before\n")
    master, slave = pty.openpty()
    proc = subprocess.Popen(
        [str(SKILL_DIR / "ccsession-orca"), "--dangerously-skip-permissions"],
        cwd=tmp_path,
        env=env,
        stdin=slave,
        stdout=slave,
        stderr=slave,
        start_new_session=True,
        preexec_fn=lambda: fcntl.ioctl(0, termios.TIOCSCTTY, 0),
    )
    os.close(slave)
    output = b""
    try:
        while True:
            try:
                chunk = os.read(master, 4096)
            except OSError:
                break
            if not chunk:
                break
            output += chunk
        assert proc.wait(timeout=60) == 0, output
    finally:
        if proc.poll() is None:
            proc.kill()
        os.close(master)
    assert b"Session name" not in output
    seen = json.loads((tmp_path / "seen.json").read_text())
    assert seen["argv"][-5:] == [
        "--name",
        "brain",
        "--resume",
        session,
        "--dangerously-skip-permissions",
    ]
    assert _model_arg(seen) == "claude-gw-tier2[1m]"
    assert _compact(seen, "claude-gw-tier2") == 500000
    assert seen["base_url"] == "http://127.0.0.1:4555"


def test_orca_launch_with_a_prompt_in_tier_mode_is_auto_named_and_goes_through_the_shim(
    tmp_path: Path,
) -> None:
    # Issue 315 in a tier-mode workspace: an agent launch that carries its task
    # is not asked for a name; it gets an automatic one, the prompt stays the
    # last argument, and Claude starts through the shim on the default tier.
    env = _launch_env(tmp_path)
    for name in (
        "CLAUDECODE",
        "XDG_STATE_HOME",
        "CCSESSION_ASK_TIMEOUT",
        "CCSESSION_NAME",
    ):
        env.pop(name, None)
    prompt = "fix the login bug"
    proc = subprocess.run(
        [str(SKILL_DIR / "ccsession-orca"), "--dangerously-skip-permissions", prompt],
        cwd=tmp_path,
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert proc.returncode == 0, proc.stderr
    assert "Session name" not in proc.stdout + proc.stderr
    seen = json.loads((tmp_path / "seen.json").read_text())
    argv = seen["argv"]
    assert argv.count("--name") == 1
    label = argv[argv.index("--name") + 1]
    # <folder>-<task words>-<MMDD-HHMMSS>-<4 hex>
    assert re.fullmatch(
        r"[A-Za-z0-9-]+-fix-the-login-bug-\d{4}-\d{6}-[0-9a-f]{4}", label
    ), label
    assert argv[-1] == prompt
    assert "--dangerously-skip-permissions" in argv
    assert _model_arg(seen) == "claude-gw-tier2[1m]"
    assert seen["base_url"] == "http://127.0.0.1:4555"


def test_tier_flag_and_named_model(tmp_path: Path) -> None:
    rc, _, err, seen = _launch(tmp_path, "work", "--tier", "tier0")
    assert rc == 0, err
    assert _model_arg(seen) == "claude-gw-tier0[1m]"
    assert seen["context"] == "850000"
    rc, _, err, seen = _launch(tmp_path, "work", "--tier", "1A")
    assert rc == 0 and _model_arg(seen) == "claude-gw-tier1a[1m]"
    rc, _, err, seen = _launch(tmp_path, "work", "--tier", "tier4")
    assert rc == 0 and _model_arg(seen) == "claude-gw-tier4[1m]"
    rc, _, err, seen = _launch(tmp_path, "work", "--model", "gpt-6.3-astra")
    assert rc == 0, err
    assert _model_arg(seen) == "gpt-6.3-astra"
    assert seen["context"] == "850000" and _compact(seen, "gpt-6.3-astra") == 850000
    assert seen["custom"] == "gpt-6.3-astra"
    rc, _, err, seen = _launch(tmp_path, "work", "--model", "claude-opus-5-6")
    assert rc == 0 and _model_arg(seen) == "claude-opus-5-6[1m]"
    assert seen["context"] == "1000000"
    rc, _, err, seen = _launch(tmp_path, "work", "--model", "brand-new-model")
    assert rc == 0 and seen["context"] == "200000"
    assert _compact(seen, "brand-new-model") == 200000
    assert "not in any tier" in err


@pytest.mark.parametrize(
    "tier,window",
    [
        ("0", 850000),
        ("1a", 850000),
        ("1b", 850000),
        ("2", 500000),
        ("2b", 900000),
        ("3", 900000),
        ("4", 500000),
    ],
)
@pytest.mark.parametrize("suffix", ["", "[1m]"])
def test_named_tier_uses_its_own_window(
    tmp_path: Path, monkeypatch, tier, window, suffix
) -> None:
    model = f"claude-gw-tier{tier}{suffix}"
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    assert models.model_window(model) == (window, f"T{tier}_WINDOW")
    rc, _, err, seen = _launch(tmp_path, "work", "--model", model)
    assert rc == 0, err
    assert _model_arg(seen) == f"claude-gw-tier{tier}[1m]"
    assert seen["context"] == str(window)
    assert _compact(seen, f"claude-gw-tier{tier}") == window


@pytest.mark.parametrize("tier", ["1a", "2", "7"])
@pytest.mark.parametrize("suffix", ["", "[1m]"])
def test_named_tier_checks_definition_and_owner(tmp_path: Path, tier, suffix) -> None:
    rc, _, err, seen = _launch(
        tmp_path,
        "work",
        "--model",
        f"claude-gw-tier{tier}{suffix}",
        defaults=ACCESS_BLOCK,
        CODER_WORKSPACE_OWNER_NAME="bob",
    )
    assert (rc == 0) == (tier == "2"), err
    if tier == "2":
        assert seen["context"] == "500000"
    else:
        assert seen is None and ("not available" in err or "not defined" in err)


def test_tier_launch_permissions_default_keeps_tier_routing(tmp_path: Path) -> None:
    # CCSESSION_PERMISSIONS=default drops only the bypass flag: the tier model,
    # its settings and the shim address are the control launch's. Neither launch
    # passes a flag of its own.
    rc, _, err, control = _launch(tmp_path, "work", "--tier", "tier0")
    assert rc == 0, err
    rc, _, err, opted_in = _launch(
        tmp_path, "work", "--tier", "tier0", CCSESSION_PERMISSIONS="default"
    )
    assert rc == 0, err
    assert control["argv"][0] == "--dangerously-skip-permissions"
    assert opted_in["argv"][0] == "--allowedTools=Grep"
    assert "--dangerously-skip-permissions" not in opted_in["argv"]
    assert opted_in["settings"] == control["settings"]
    assert _model_arg(opted_in) == _model_arg(control) == "claude-gw-tier0[1m]"
    assert opted_in["base_url"] == control["base_url"] == "http://127.0.0.1:4555"


def test_tier_mode_refuses_profiles_and_bad_tiers(tmp_path: Path) -> None:
    rc, _, err, seen = _launch(tmp_path, "work", "--profile", "gpt", "--shim")
    assert rc == 2 and seen is None
    assert "--tier" in err and "--model" in err
    rc, _, err, seen = _launch(tmp_path, "work", "--tier", "tier7")
    assert rc == 2 and seen is None and "tier7" in err
    broken = TIER_BLOCK.replace("export T2Model02_WINDOW=500000\n", "")
    rc, _, err, seen = _launch(tmp_path, "work", defaults=broken)
    assert rc == 2 and seen is None and "T2Model02_WINDOW" in err


def test_mac_and_todays_coder_env_keep_profiles(tmp_path: Path) -> None:
    for defaults in (None, TODAY_BLOCK):
        rc, out, err, seen = _launch(
            tmp_path, "work", "--profile", "gpt", "--shim", defaults=defaults
        )
        assert rc == 0, err
        assert _model_arg(seen) == "gpt-6.1-sol"
        assert seen["context"] == "850000"
        # Without tier mode --model is Claude Code's flag, passed through as given.
        rc, _, err, seen = _launch(
            tmp_path, "work", "--model", "sonnet", defaults=defaults
        )
        assert rc == 0, err
        assert _model_arg(seen) == "sonnet" and seen["context"] == ""
        rc, _, err, _ = _launch(tmp_path, "work", "--tier", "tier2", defaults=defaults)
        assert rc == 2 and "T<N>_WINDOW" in err


def test_help_lists_tiers_in_tier_mode(tmp_path: Path) -> None:
    rc, out, err, _ = _launch(tmp_path, "--help")
    assert rc == 0, err
    assert "* ccsession --tier tier2" in out
    assert "gpt-6-luna" in out and "--profile" in out  # usage text still mentions it
    rc, out, _, _ = _launch(tmp_path, "--help", defaults=None)
    assert "ccsession --profile gpt --shim" in out and "--tier tier" not in out


# --- picker and failover (shim) -------------------------------------------------

OK_SSE = (
    b'event: message_start\ndata: {"type":"message_start","message":{"model":"%s"}}\n\n'
    b'event: message_stop\ndata: {"type":"message_stop"}\n\n'
)
COOLING = (
    429,
    b'{"type":"error","error":{"type":"rate_limit_error","message":"All credentials for model x are cooling down"}}',
)
RATE_LIMITED = (
    429,
    b'{"type":"error","error":{"type":"rate_limit_error","message":"Rate limited"}}',
)
SERVER_ERROR = (
    500,
    b'{"type":"error","error":{"type":"api_error","message":"Internal server error"}}',
)
TOO_LONG = (
    400,
    b'{"type":"error","error":{"type":"invalid_request_error","message":"prompt is too long: 900000 tokens"}}',
)
TEXT_ONLY = (  # the gateway's answer when a text-only model (GLM 5.3) is sent an image
    400,
    b'{"type":"error","error":{"type":"invalid_request_error","message":"messages.content.type is invalid, allowed values: [\'text\']"}}',
)


class StandInGateway:
    """Scripted gateway: per model, a list of replies used in order (last repeats)."""

    def __init__(self):
        self.script: dict[str, list] = {}
        self.calls: list[tuple[str, dict]] = []
        self.listed = ["claude-opus-5-6", "gpt-6.1-sol", "grok-4.7", "kimi-k3"]
        gateway = self

        class Handler(http.server.BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.0"

            def log_message(self, *args):
                pass

            def do_GET(self):
                body = json.dumps(
                    {"data": [{"id": m} for m in gateway.listed]}
                ).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(body)

            def do_POST(self):
                req = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                gateway.calls.append((self.path, req))
                steps = gateway.script.get(req["model"], [])
                step = steps.pop(0) if len(steps) > 1 else (steps[0] if steps else None)
                if step and step[0] == "sleep":
                    time.sleep(step[1])
                    step = None
                if step and step[0] in ("pause-stream", "cut-stream"):
                    # Headers and the first event, then a pause; then either
                    # the rest (pause-stream) or a dropped connection.
                    self.send_response(200)
                    self.send_header("Content-Type", "text/event-stream")
                    self.end_headers()
                    first, rest = (OK_SSE % req["model"].encode()).split(b"\n\n", 1)
                    self.wfile.write(first + b"\n\n")
                    self.wfile.flush()
                    time.sleep(step[1])
                    if step[0] == "pause-stream":
                        self.wfile.write(rest)
                    return
                if step and step[0] == "cut-chunked":
                    # One whole chunk, then a close without the last chunk:
                    # reading on raises in the proxy.
                    self.send_response(200)
                    self.send_header("Content-Type", "text/event-stream")
                    self.send_header("Transfer-Encoding", "chunked")
                    self.end_headers()
                    data = OK_SSE % req["model"].encode()
                    self.wfile.write(b"%x\r\n%s\r\n" % (len(data), data))
                    return
                if step is None:
                    self.send_response(200)
                    self.send_header("Content-Type", "text/event-stream")
                    self.end_headers()
                    self.wfile.write(OK_SSE % req["model"].encode())
                    return
                status, body, *headers = step
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                for k, v in (headers[0] if headers else {}).items():
                    self.send_header(k, v)
                self.end_headers()
                self.wfile.write(body)

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/cli"

    def models_called(self):
        return [body["model"] for _, body in self.calls]

    def close(self):
        self.server.shutdown()
        self.server.server_close()


_FREE_PORT_FLOOR = 10000  # lowest base port the shim window search draws
_FREE_PORT_TRIES = 50  # draws before the search gives up and falls back to bind(0)


def _ephemeral_low() -> int:
    """First port the kernel hands to outgoing connections (32768 if unreadable)."""
    try:
        text = Path("/proc/sys/net/ipv4/ip_local_port_range").read_text()
        return int(text.split()[0])
    except (OSError, ValueError, IndexError):
        return 32768  # below the macOS range too


def _window_binds(base: int) -> bool:
    """Whether every port of the shim window that starts at base can be bound."""
    for k in range(models.SHIM_PORT_ATTEMPTS):
        with socket.socket() as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # as the shim does
            try:
                s.bind(("127.0.0.1", base + models.SHIM_PORT_STEP * k))
            except OSError:
                return False
    return True


def _free_port() -> int:
    # #352: a bind(0) base lies in the range the kernel uses for outgoing
    # connections, and base + 101 then collides with other processes' connections.
    # Draw the base below that range, and keep it only if the whole window binds.
    top = _ephemeral_low() - 1 - models.SHIM_PORT_STEP * (models.SHIM_PORT_ATTEMPTS - 1)
    if top >= _FREE_PORT_FLOOR:
        for _ in range(_FREE_PORT_TRIES):
            base = random.randrange(_FREE_PORT_FLOOR, top + 1)
            if _window_binds(base):
                return base
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


_FREE_PORT_CLEAR_OF_TRIES = 50


def _free_port_clear_of(gateway_url: str) -> int:
    # #443: the gateway and shim ports come from separate random binds, so they can collide.
    rejected = []
    for _ in range(_FREE_PORT_CLEAR_OF_TRIES):
        port = _free_port()
        if models.shim_upstream_problem(gateway_url, port) == "":
            return port
        rejected.append(port)
    pytest.fail(
        f"no shim base port clear of {gateway_url} after "
        f"{_FREE_PORT_CLEAR_OF_TRIES} tries; rejected {rejected}"
    )


@pytest.fixture
def shim(tmp_path: Path):
    """Start the real shim against a stand-in gateway in tier mode."""
    gateway = StandInGateway()
    port = _free_port()
    procs = []

    def start(defaults: str = TIER_BLOCK, **extra: str):
        env = _allowed_env()
        env.update(
            {
                "GW_PROXY_UPSTREAM": gateway.url,
                "GW_PROXY_PORT": str(port),
                "CCSESSION_DIR": str(SKILL_DIR),
                "AIDEV_AI_DEFAULTS_PATH": str(_defaults(tmp_path, defaults)),
                "CCSESSION_COOLDOWN_SECONDS": "3600",
                "CCSESSION_FIRST_BYTE_TIMEOUT": "2",
            }
        )
        env.update(extra)
        proc = subprocess.Popen(
            [sys.executable, str(SKILL_DIR / "local-gateway-alias-proxy.py")],
            env=env,
            stderr=open(tmp_path / "shim.log", "w"),
        )
        procs.append(proc)
        for _ in range(50):
            try:
                urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/__ccsession_shim", timeout=1
                )
                break
            except OSError:
                time.sleep(0.1)
        return f"http://127.0.0.1:{port}"

    yield gateway, start, tmp_path / "shim.log"
    for proc in procs:
        proc.terminate()
        proc.wait(timeout=5)
    gateway.close()


def _ask(
    base: str,
    model: str,
    extra: dict | None = None,
    headers: dict | None = None,
):
    body = {
        "model": model,
        "max_tokens": 10,
        "stream": True,
        "messages": [{"role": "user", "content": "hi"}],
    }
    body.update(extra or {})
    req = urllib.request.Request(
        f"{base}/v1/messages",
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "x-api-key": "test",
            **(headers or {}),
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


def test_a_call_by_name_is_still_answered_by_glm(shim) -> None:
    gateway, start, _ = shim
    base = start(TIER_BLOCK.replace("glm-5.3", "glm-5.4"))
    status, _ = _ask(base, "claude-gw-glm-5.4")
    assert status == 200 and gateway.models_called() == ["glm-5.4"]


# Tier 2b of TIER_BLOCK: GPT Terra (too small for the tier window), GLM, Qwen, Muse Wonder.
_NOT_GLM_2B = ["gpt-6.1-terra", "Qwen3.8-max", "muse-wonder-1.0"]


def test_a_tier_request_reaches_glm_only_after_every_other_model(shim) -> None:
    gateway, start, log = shim
    for model in _NOT_GLM_2B:
        gateway.script[model] = [COOLING]
    status, _ = _ask(start(), "claude-gw-tier2b")
    assert status == 200
    assert gateway.models_called() == [*_NOT_GLM_2B[1:], "glm-5.3"]
    assert "TIER tier2b: T2bModel02 -> glm-5.3; answered" in log.read_text()


def test_a_model_called_by_name_never_backs_up_onto_glm(shim) -> None:
    gateway, start, _ = shim
    for model in _NOT_GLM_2B:
        gateway.script[model] = [COOLING]
    _ask(start(), "claude-gw-gpt-6.1-terra")
    assert gateway.models_called() == _NOT_GLM_2B


def test_picker_shows_tiers_and_show_all_adds_env_models(shim) -> None:
    gateway, start, _ = shim
    base = start()
    listing = json.loads(urllib.request.urlopen(f"{base}/v1/models", timeout=5).read())[
        "data"
    ]
    ids = [m["id"] for m in listing]
    assert ids == TIER_IDS
    assert "Muse Spark 1.3" in listing[3]["display_name"]
    health = json.loads(
        urllib.request.urlopen(f"{base}/__ccsession_shim", timeout=5).read()
    )
    assert health["tier_mode"] is True and health["show_all"] is False
    assert health["tiers"]["tier1b"] == [
        "claude-sonnet-5-6",
        "gpt-6.1-sol",
        "muse-wonder-full-1.0",
    ]


def test_show_all_lists_every_tier_model_with_env_windows(shim) -> None:
    gateway, start, _ = shim
    base = start(CCSESSION_SHOW_ALL_MODELS="1")
    ids = [
        m["id"]
        for m in json.loads(
            urllib.request.urlopen(f"{base}/v1/models", timeout=5).read()
        )["data"]
    ]
    assert ids[:7] == TIER_IDS
    # No CCSESSION_MODEL_ORDER in this file: each model once, in tier order.
    assert ids[7:] == [
        "claude-gw-gpt-6.3-astra[1m]",
        "claude-fable-5-1[1m]",
        "claude-opus-5-6[1m]",
        "claude-sonnet-5-6[1m]",
        "claude-gw-gpt-6.1-sol[1m]",
        "claude-gw-muse-wonder-full-1.0[1m]",
        "claude-gw-muse-spark-1.3[1m]",
        "claude-gw-grok-4.7[1m]",
        "claude-gw-qwen3.8-max[1m]",
        "claude-gw-glm-5.3[1m]",
        "claude-gw-muse-wonder-1.0[1m]",
        "claude-gw-gpt-6.1-terra[1m]",
        "claude-gw-gpt-6-luna[1m]",
        "claude-gw-muse-ember-1.1[1m]",
        "claude-haiku-5-5[1m]",
    ]
    # A model listed only by show-all, and a hidden gateway model, both route.
    status, _ = _ask(base, "claude-gw-glm-5.3")
    status2, _ = _ask(base, "claude-gw-kimi-k3")
    assert status == status2 == 200
    assert gateway.models_called() == ["glm-5.3", "kimi-k3"]


def test_out_of_usage_switches_and_cools_down(shim) -> None:
    gateway, start, log = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [COOLING]
    thinking = {
        "messages": [
            {"role": "user", "content": "hi"},
            {
                "role": "assistant",
                "content": [
                    {
                        "type": "thinking",
                        "thinking": "x",
                        "signature": "sig-from-claude",
                    },
                    {
                        "type": "tool_use",
                        "id": "t1",
                        "name": "Read",
                        "input": {"path": "a"},
                    },
                ],
            },
            {
                "role": "user",
                "content": [
                    {"type": "tool_result", "tool_use_id": "t1", "content": "ok"}
                ],
            },
        ]
    }
    status, body = _ask(base, "claude-gw-tier2", thinking)
    assert status == 200 and b"grok-4.7" in body
    assert gateway.models_called() == ["muse-spark-1.3", "grok-4.7"]
    # The backup gets the same conversation; only the model name changes.
    first, second = gateway.calls[0][1], gateway.calls[1][1]
    assert {**first, "model": "x"} == {**second, "model": "x"}
    # Cooling down: the next request skips Muse without asking the gateway.
    status, _ = _ask(base, "claude-gw-tier2")
    assert status == 200 and gateway.models_called()[-1] == "grok-4.7"
    assert gateway.models_called().count("muse-spark-1.3") == 1
    assert (
        "T2Model01 muse-spark-1.3 -> next model (429 all accounts out of usage)"
        in log.read_text()
    )


@pytest.mark.parametrize(
    "reply",
    [
        COOLING,
        (429, b"You exceed your account's rate limit"),
        (429, b'{"error":{"type":"usage_limit_reached"}}'),
        (503, b'{"error":{"message":"auth_unavailable: no account"}}'),
        (402, b"payment required"),
        (400, b'{"error":{"type":"billing_error"}}'),
        (403, b"weekly usage limit reached"),
        (529, b"busy"),
        (500, b'{"error":{"type":"overloaded_error","message":"Overloaded"}}'),
        (400, b"unknown provider for model muse-spark-1.3"),
        (502, b"unknown provider for model muse-spark-1.3"),
        (404, b'{"error":{"type":"not_found_error"}}'),
        (401, b"Incorrect API key provided"),
        (426, b'{"error":"Your Grok CLI version (0.2.120) is outdated."}'),
    ],
)
def test_every_switch_rule_moves_to_the_next_model(shim, reply) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [reply]
    status, _ = _ask(base, "claude-gw-tier2")
    assert status == 200
    assert gateway.models_called() == ["muse-spark-1.3", "grok-4.7"]


@pytest.mark.parametrize(
    "reply",
    [
        RATE_LIMITED,
        SERVER_ERROR,
        TOO_LONG,
        (400, b'{"error":{"message":"context_management is not supported"}}'),
    ],
)
def test_errors_outside_the_rules_pass_back_unchanged(shim, reply) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [reply]
    for _ in range(2):
        assert _ask(base, "claude-gw-tier2") == reply
    status, body = _ask(base, "claude-gw-tier2")
    if reply in (RATE_LIMITED, SERVER_ERROR):
        assert status == 200 and b"grok-4.7" in body
        assert gateway.models_called() == ["muse-spark-1.3"] * 3 + ["grok-4.7"]
    else:
        assert (status, body) == reply
        assert gateway.models_called() == ["muse-spark-1.3"] * 3


def test_backup_too_small_for_the_tier_is_never_used(shim) -> None:
    gateway, start, _ = shim
    # Tier 0 window 850000: shrink Fable's own window (the backup) below it.
    base = start(
        TIER_BLOCK.replace("T0Model02_WINDOW=1000000", "T0Model02_WINDOW=400000")
    )
    gateway.script["gpt-6.3-astra"] = [COOLING]
    status, body = _ask(base, "claude-gw-tier0")
    assert status == 429 and b"all Tier 0 models are out of usage" in body
    assert gateway.models_called() == ["gpt-6.3-astra"]


def test_backup_rejecting_size_tries_the_next_one(shim) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [COOLING]
    gateway.script["grok-4.7"] = [TOO_LONG]
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 200 and b"Qwen3.8-max" in body
    assert gateway.models_called() == ["muse-spark-1.3", "grok-4.7", "Qwen3.8-max"]
    # Muse is now cooling, so Grok is the first model tried. Too large is not
    # out of usage (Grok is not cooling) and the next backup still answers.
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 200 and b"Qwen3.8-max" in body
    assert gateway.models_called()[3:] == ["grok-4.7", "Qwen3.8-max"]


def test_no_backup_can_hold_it_passes_the_error_back(shim) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [COOLING]
    for m in ("grok-4.7", "Qwen3.8-max", "glm-5.3", "muse-wonder-1.0", "gpt-6.1-sol"):
        gateway.script[m] = [TOO_LONG]
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 400
    message = json.loads(body)["error"]["message"]
    assert "prompt is too long" in message and "can hold this conversation" in message
    # Muse really is out of usage; the size problem comes first.
    assert message.index("can hold this conversation") < message.index("out of usage")


def test_text_only_model_rejecting_an_image_moves_on_without_parking(shim) -> None:
    gateway, start, log = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [TEXT_ONLY]
    for _ in range(2):
        status, body = _ask(base, "claude-gw-tier2")
        assert status == 200 and b"grok-4.7" in body
    # Not parked: the text-only model is asked first again on the next request,
    # so a session without an image in it still gets that model.
    assert gateway.models_called() == ["muse-spark-1.3", "grok-4.7"] * 2
    assert "takes only text" in log.read_text()


def test_every_model_text_only_says_so_not_out_of_usage(shim) -> None:
    gateway, start, _ = shim
    base = start()
    for m in (
        "muse-spark-1.3",
        "grok-4.7",
        "Qwen3.8-max",
        "glm-5.3",
        "muse-wonder-1.0",
        "gpt-6.1-sol",
    ):
        gateway.script[m] = [TEXT_ONLY]
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 400
    message = json.loads(body)["error"]["message"]
    assert "allowed values: ['text']" in message
    assert "accepts an image in this conversation" in message
    assert "out of usage" not in message


def test_text_only_model_plus_models_out_of_usage_is_a_wait_not_a_refusal(shim) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [TEXT_ONLY]
    for m in ("grok-4.7", "Qwen3.8-max", "glm-5.3", "muse-wonder-1.0", "gpt-6.1-sol"):
        gateway.script[m] = [COOLING]
    status, body = _ask(base, "claude-gw-tier2")
    # The parked models were never asked about the image, so this is a 429
    # (Claude Code retries it), not a 400 telling the user to drop the image.
    assert status == 429
    message = json.loads(body)["error"]["message"]
    assert "out of usage; next retry at" in message
    assert "accepts an image" not in message


EFFORT_400 = (  # an always-thinking model (GLM 5.3) answering the default medium effort
    400,
    b'{"type":"error","error":{"type":"invalid_request_error","message":"This model always engages in thinking and cannot be disabled; please use low, high, or max"}}',
)
MEDIUM = {"thinking": {"type": "adaptive"}, "output_config": {"effort": "medium"}}
HIGH = {"thinking": {"type": "adaptive"}, "output_config": {"effort": "high"}}


@pytest.mark.parametrize("stream", [True, False])
def test_effort_rejection_moves_on_without_parking(shim, stream) -> None:
    gateway, start, log = shim
    base = start()
    # Rejects once (the list's last entry repeats), so the second request can
    # only reach it if the first rejection did not park it.
    gateway.script["muse-spark-1.3"] = [EFFORT_400, None]
    status, body = _ask(base, "claude-gw-tier2", {**MEDIUM, "stream": stream})
    assert status == 200 and b"grok-4.7" in body
    # Not parked: a following high-effort request is answered by the first model.
    status, body = _ask(base, "claude-gw-tier2", {**HIGH, "stream": stream})
    assert status == 200 and b"muse-spark-1.3" in body
    assert gateway.models_called() == ["muse-spark-1.3", "grok-4.7", "muse-spark-1.3"]
    text = log.read_text()
    assert "rejects this thinking effort" in text
    # The cooldown and failure maps live in the proxy process, so read them
    # through its audit log: no park line, and the failure count stayed 0.
    assert "cooling down until" not in text and "park_seconds" not in text
    assert "muse-spark-1.3 status=400 kind=request count=0" in text
    assert "kind=server" not in text


def test_every_model_rejecting_effort_says_so_not_out_of_usage(shim) -> None:
    gateway, start, _ = shim
    base = start()
    for m in (
        "muse-spark-1.3",
        "grok-4.7",
        "Qwen3.8-max",
        "glm-5.3",
        "muse-wonder-1.0",
        "gpt-6.1-sol",
    ):
        gateway.script[m] = [EFFORT_400]
    status, body = _ask(base, "claude-gw-tier2", MEDIUM)
    assert status == 400
    message = json.loads(body)["error"]["message"]
    assert "always engages in thinking" in message
    assert "accepts this thinking effort" in message
    assert "out of usage" not in message and "image" not in message


def test_effort_rejection_plus_models_out_of_usage_is_a_wait(shim) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [EFFORT_400]
    for m in ("grok-4.7", "Qwen3.8-max", "glm-5.3", "muse-wonder-1.0", "gpt-6.1-sol"):
        gateway.script[m] = [COOLING]
    status, body = _ask(base, "claude-gw-tier2", MEDIUM)
    assert status == 429
    assert "out of usage; next retry at" in json.loads(body)["error"]["message"]


def test_named_model_rejecting_effort_moves_on_without_parking(shim) -> None:
    gateway, start, log = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [EFFORT_400, None]
    status, body = _ask(base, "muse-spark-1.3", MEDIUM)
    assert status == 200 and b"muse-spark-1.3" not in body
    status, body = _ask(base, "muse-spark-1.3", HIGH)
    assert status == 200 and b"muse-spark-1.3" in body
    called = gateway.models_called()
    assert called[0] == "muse-spark-1.3" and called[-1] == "muse-spark-1.3"
    assert "cooling down until" not in log.read_text()


def test_only_model_rejecting_effort_passes_the_400_back_with_a_note(shim) -> None:
    gateway, start, _ = shim
    # Tier 3's second model is too small for the tier's window, so the first
    # model is the only one that can be asked.
    one = TIER_BLOCK.replace(
        "export T3Model02_WINDOW=1000000", "export T3Model02_WINDOW=1000"
    )
    assert one != TIER_BLOCK
    base = start(one)
    gateway.script["glm-5.3"] = [EFFORT_400]
    status, body = _ask(base, "claude-gw-tier3", MEDIUM)
    assert status == 400
    assert gateway.models_called() == ["glm-5.3"]
    message = json.loads(body)["error"]["message"]
    assert "always engages in thinking" in message
    assert "accepts this thinking effort" in message
    assert "out of usage" not in message


def test_effort_and_image_rejections_together_say_this_request(shim) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [EFFORT_400]
    for m in ("grok-4.7", "Qwen3.8-max", "glm-5.3", "muse-wonder-1.0", "gpt-6.1-sol"):
        gateway.script[m] = [TEXT_ONLY]
    status, body = _ask(base, "claude-gw-tier2", MEDIUM)
    assert status == 400
    message = json.loads(body)["error"]["message"]
    assert "accepts this request" in message
    assert "out of usage" not in message


def test_all_models_out_returns_last_error_with_note(shim) -> None:
    gateway, start, _ = shim
    base = start()
    for m in (
        "muse-spark-1.3",
        "grok-4.7",
        "Qwen3.8-max",
        "glm-5.3",
        "muse-wonder-1.0",
        "gpt-6.1-sol",
    ):
        gateway.script[m] = [COOLING]
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 429
    message = json.loads(body)["error"]["message"]
    assert (
        "cooling down" in message
        and "all Tier 2 models are out of usage; next retry at" in message
    )
    calls = len(gateway.calls)
    status, body = _ask(base, "claude-gw-tier2")  # everything cooling: nothing sent
    assert status == 429 and len(gateway.calls) == calls
    assert json.loads(body)["error"]["type"] == "rate_limit_error"


def test_cooldown_expires_and_repeats(shim) -> None:
    gateway, start, _ = shim
    base = start(CCSESSION_COOLDOWN_SECONDS="1")
    gateway.script["muse-spark-1.3"] = [COOLING, COOLING, ("ok",)]
    gateway.script["muse-spark-1.3"][-1] = None  # third try succeeds
    _ask(base, "claude-gw-tier2")
    time.sleep(1.2)
    _ask(base, "claude-gw-tier2")  # retried once, still out: cools again
    _ask(base, "claude-gw-tier2")  # within the new cooldown: skipped
    time.sleep(1.2)
    status, body = _ask(base, "claude-gw-tier2")  # back in use
    assert status == 200 and b"muse-spark-1.3" in body
    assert gateway.models_called().count("muse-spark-1.3") == 3


def test_retry_after_sets_the_cooldown(shim) -> None:
    gateway, start, _ = shim
    base = start()  # default cooldown is an hour
    gateway.script["muse-spark-1.3"] = [(*COOLING, {"Retry-After": "1"}), None]
    _ask(base, "claude-gw-tier2")
    time.sleep(1.2)
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 200 and b"muse-spark-1.3" in body


def test_no_reply_before_timeout_switches(shim) -> None:
    gateway, start, log = shim
    base = start(CCSESSION_FIRST_BYTE_TIMEOUT="1")
    gateway.script["muse-spark-1.3"] = [("sleep", 3)]
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 200 and b"grok-4.7" in body
    assert "gave no reply in 1s" in log.read_text()


def test_unreachable_gateway_is_not_a_switch(shim, tmp_path) -> None:
    gateway, start, _ = shim
    upstream = f"http://127.0.0.1:{_free_port()}/cli"
    base = start(GW_PROXY_UPSTREAM=upstream)
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 502 and b"gateway unreachable" in body
    # Claude Code shows only the shim's address, so the error names the upstream.
    assert upstream.encode() in body


def test_named_model_uses_its_best_position_tier(shim) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["gpt-6.1-sol"] = [COOLING]
    status, _ = _ask(base, "gpt-6.1-sol")
    # Fixture Sol is second in 1b, sixth in 2; Sonnet is 1b's first backup.
    assert status == 200
    assert gateway.models_called() == ["gpt-6.1-sol", "claude-sonnet-5-6"]


def test_changed_env_file_applies_to_a_running_shim(shim, tmp_path) -> None:
    gateway, start, _ = shim
    base = start()
    _defaults(
        tmp_path, TIER_BLOCK.replace("T2Model01=muse-spark-1.3", "T2Model01=kimi-k3")
    )
    _ask(base, "claude-gw-tier2")
    assert gateway.models_called() == ["kimi-k3"]


def test_long_pause_after_a_reply_starts_is_not_cut(shim) -> None:
    """The first-byte limit applies only until the reply starts (QA F2)."""
    gateway, start, _ = shim
    base = start(CCSESSION_FIRST_BYTE_TIMEOUT="1")
    gateway.script["muse-spark-1.3"] = [("pause-stream", 2.5)]
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 200 and b"message_stop" in body
    assert gateway.models_called() == ["muse-spark-1.3"]


def test_failure_after_the_reply_starts_passes_through(shim) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [("cut-stream", 0.2)]
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 200 and b"message_start" in body and b"message_stop" not in body
    assert gateway.models_called() == ["muse-spark-1.3"]  # no switch mid-stream


def test_connect_timeout_is_unreachable_not_a_switch(shim) -> None:
    """A gateway that cannot be reached must not cool down every model (QA F1)."""
    gateway, start, log = shim
    # 192.0.2.1 is TEST-NET-1: connection attempts hang until the timeout.
    base = start(
        GW_PROXY_UPSTREAM="http://192.0.2.1:9/cli", _CCSESSION_TEST_CONNECT_TIMEOUT="1"
    )
    for _ in range(2):
        status, body = _ask(base, "claude-gw-tier2")
        assert status == 502 and b"gateway unreachable" in body
    assert "cooling down" not in log.read_text()


def test_cooldown_with_an_injected_clock() -> None:
    module = runpy.run_path(
        str(SKILL_DIR / "local-gateway-alias-proxy.py"), run_name="clock_test"
    )

    class Clock:
        now = 1000.0

        def time(self):
            return self.now

    clock = Clock()
    module["cool_down"].__globals__["time"] = clock
    module["cool_down"]("m1")
    assert module["cooling_until"]("m1") == 1000.0 + module["COOLDOWN_SECONDS"]
    clock.now += module["COOLDOWN_SECONDS"] - 1
    assert module["cooling_until"]("m1")
    clock.now += 2
    assert not module["cooling_until"]("m1")
    module["cool_down"]("m1", retry_after=30)
    clock.now += 31
    assert not module["cooling_until"]("m1")


def test_compact_overrides_still_apply_in_tier_mode(tmp_path: Path) -> None:
    rc, _, err, seen = _launch(tmp_path, "work", CCSESSION_COMPACT_WINDOW="300000")
    assert rc == 0, err
    assert seen["context"] == "500000" and seen["compact"] == "300000"


@pytest.mark.parametrize(
    "case",
    [
        "ordinary",
        "show-all",
        "member-models",
        "restricted",
        "compact-override",
        "individual",
        "non-tier",
        "warmup-failure",
    ],
)
def test_native_picker_uses_current_curated_rows(
    tmp_path: Path, monkeypatch, case
) -> None:
    defaults = None if case == "non-tier" else TIER_BLOCK
    extra = {}
    args = ["work"]
    if case == "non-tier":
        args += ["--profile", "gpt", "--shim"]
    if case == "individual":
        args += ["--model", "gpt-6.1-sol"]
    if case == "show-all":
        extra["CCSESSION_SHOW_ALL_MODELS"] = "1"
    if case in ("member-models", "restricted"):
        defaults += (
            'export CCSESSION_ACCESS="bob=tier2:tier2,tier3'
            + ("+models" if case == "member-models" else "")
            + '"\n'
        )
        extra["CODER_WORKSPACE_OWNER_NAME"] = "bob"
    if case == "compact-override":
        extra["CCSESSION_COMPACT_WINDOW"] = "300000"
    user_settings = '{"effortLevel":"high"}'
    args += ["--settings", user_settings]
    env = _launch_env(tmp_path, defaults, **extra)
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", env["AIDEV_AI_DEFAULTS_PATH"])
    for key, value in extra.items():
        monkeypatch.setenv(key, value)
    module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
    rows = module["transform_models"](
        {"data": [{"id": "gpt-6.1-sol", "description": "Actual upstream description"}]}
    )["data"]

    class Models(http.server.BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            assert self.path == "/v1/models?limit=1000"
            self.send_response(200)
            self.end_headers()
            self.wfile.write(
                json.dumps({"data": [] if case == "warmup-failure" else rows}).encode()
            )

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Models)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    env["CC_SHIM_PORT"] = str(server.server_port)
    curl = tmp_path / "curl"
    curl.write_text(
        curl.read_text()
        .replace('"port":4555', f'"port":{server.server_port}')
        .replace(
            '"show_all":false',
            '"show_all":true' if case == "show-all" else '"show_all":false',
        )
    )
    cache = tmp_path / "home/.claude/cache/gateway-models.json"
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(
        json.dumps(
            {"baseUrl": "http://foreign.invalid", "models": [{"id": "foreign-stale"}]}
        )
    )
    try:
        proc = subprocess.run(
            [str(SKILL_DIR / "ccsession"), *args],
            cwd=tmp_path,
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
        )
    finally:
        server.shutdown()
        server.server_close()
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout == ""
    seen = json.loads((tmp_path / "seen.json").read_text())
    assert seen["argv"][-2:] == ["--settings", user_settings]
    settings = json.loads(seen["settings"])
    if case in ("warmup-failure", "non-tier"):
        assert "modelPicker" not in settings
        if case == "warmup-failure":
            assert "could not pre-load" in proc.stderr
            assert _compact(seen, "claude-gw-tier2") == 500000
            assert "foreign-stale" not in seen["settings"]
        else:
            assert seen["compact"] == "850000"
        return
    expected = [
        {
            "model": row["id"],
            **({"label": row["display_name"]} if row.get("display_name") else {}),
            **({"description": row["description"]} if row.get("description") else {}),
        }
        for row in rows
    ]
    assert settings["modelPicker"] == {
        "replaceBuiltInOptions": True,
        "options": expected,
    }
    if case == "compact-override":
        assert seen["compact"] == "300000" and "modelSettings" not in settings
    else:
        assert _compact(seen, "claude-gw-tier2") == 500000
    if case == "individual":
        assert _model_arg(seen) == "gpt-6.1-sol"
    if case in ("ordinary", "restricted"):
        assert all(option["model"].startswith("claude-gw-tier") for option in expected)
    if case == "restricted":
        assert [row["model"] for row in expected] == [
            "claude-gw-tier2[1m]",
            "claude-gw-tier3[1m]",
        ]
    if case in ("show-all", "member-models"):
        assert any(
            not option["model"].startswith("claude-gw-tier") for option in expected
        )


def test_addon_profile_on_a_tier_machine_skips_tier_mode(tmp_path: Path) -> None:
    profiles = tmp_path / "home" / ".config" / "ccsession" / "profiles.d"
    profiles.mkdir(parents=True)
    addon = profiles / "mine.sh"
    addon.write_text(
        'ccsession_profile_mine() { PROFILE_MODEL="addon-model"; PROFILE_CONTEXT=123456;'
        " PROFILE_COMPACT_WINDOW=123456; PROFILE_REQUIRES_SHIM=0; }\n"
    )
    addon.chmod(0o600)
    rc, _, err, seen = _launch(tmp_path, "work", "--profile", "mine")
    assert rc == 0, err
    assert _model_arg(seen) == "addon-model" and seen["context"] == "123456"
    assert seen["base_url"] == "http://gateway.example:4000/cli"  # no tier shim


def test_model_with_1m_suffix_finds_its_tier_window(
    tmp_path: Path, monkeypatch
) -> None:
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    assert models.model_window("claude-opus-5-6[1m]") == (1000000, "T1aModel01")


def test_show_all_launch_runs_its_own_shim(tmp_path: Path) -> None:
    """Through the real script and a real shim: show-all gets another port."""
    home = tmp_path / "home"
    home.mkdir()
    fake_claude = tmp_path / "bin" / "claude"
    fake_claude.parent.mkdir()
    fake_claude.write_text('#!/bin/sh\necho "$ANTHROPIC_BASE_URL" > "$SEEN_FILE"\n')
    fake_claude.chmod(0o755)
    path = _defaults(tmp_path)
    shim_copy = tmp_path / "shim-under-test.py"
    shim_copy.write_text((SKILL_DIR / "local-gateway-alias-proxy.py").read_text())
    env = _allowed_env()
    env.update(
        HOME=str(home),
        CLAUDE_BIN=str(fake_claude),
        ANTHROPIC_BASE_URL="http://127.0.0.1:9/cli",
        # A private copy, so cleanup can find exactly this shim (the Coder
        # image has no lsof).
        CC_SHIM_SCRIPT=str(shim_copy),
        CCSESSION_DIR=str(SKILL_DIR),
        SEEN_FILE=str(tmp_path / "seen"),
        AIDEV_AI_DEFAULTS_PATH=str(path),
        CCSESSION_SHOW_ALL_MODELS="1",
    )
    expected = subprocess.run(
        [sys.executable, str(SKILL_DIR / "models.py"), "shim-port", "4010"],
        env=env,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    assert expected != "4010"
    with socket.socket() as probe:
        if probe.connect_ex(("127.0.0.1", int(expected))) == 0:
            pytest.skip(f"port {expected} is in use by a real shim on this machine")
    try:
        proc = subprocess.run(
            [str(SKILL_DIR / "ccsession"), "work"],
            cwd=tmp_path,
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
        )
        assert proc.returncode == 0, proc.stderr
        assert (tmp_path / "seen").read_text().strip() == f"http://127.0.0.1:{expected}"
        health = json.loads(
            urllib.request.urlopen(
                f"http://127.0.0.1:{expected}/__ccsession_shim", timeout=5
            ).read()
        )
        assert health["show_all"] is True and health["port"] == int(expected)
    finally:
        subprocess.run(["pkill", "-f", str(shim_copy)], check=False)


def _ask_raw(base: str, model: str, stream: bool, timeout: float = 120):
    body = {
        "model": model,
        "max_tokens": 10,
        "stream": stream,
        "messages": [{"role": "user", "content": "hi"}],
    }
    req = urllib.request.Request(
        f"{base}/v1/messages",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-api-key": "test"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.read()


@pytest.mark.parametrize(
    "model", ["claude-gw-tier2", "claude-gw-kimi-k3", "gpt-6.1-sol"]
)
def test_no_time_limit_once_a_reply_starts(shim, model) -> None:
    """Silence mid-reply, longer than every shim timer, never cuts the reply.

    Covers the tier path and the plain forwarding path (aliased and real
    names). Timers are shrunk to 1s; the gateway goes quiet for 3s.
    """
    gateway, start, _ = shim
    base = start(CCSESSION_FIRST_BYTE_TIMEOUT="1", _CCSESSION_TEST_CONNECT_TIMEOUT="1")
    for m in ("muse-spark-1.3", "kimi-k3", "gpt-6.1-sol"):
        gateway.script[m] = [("pause-stream", 3)]
    status, body = _ask_raw(base, model, stream=True)
    assert status == 200 and b"message_stop" in body
    assert len(gateway.calls) == 1


def test_non_streamed_tier_request_waits_without_limit(shim) -> None:
    """A non-streamed request only answers when done; never treated as stalled."""
    gateway, start, log = shim
    base = start(CCSESSION_FIRST_BYTE_TIMEOUT="1")
    gateway.script["muse-spark-1.3"] = [("sleep", 2.5)]  # still 2.5x the 1s timer
    status, body = _ask_raw(base, "claude-gw-tier2", stream=False)
    assert status == 200
    assert gateway.models_called() == ["muse-spark-1.3"]
    assert "gave no reply" not in log.read_text()


# --- round 2 review findings ------------------------------------------------


class ChunkedGateway:
    """HTTP/1.1 chunked stand-in: one small event, a pause, then the rest."""

    def __init__(self, pause: float):
        self.first_seen = None

        class Handler(http.server.BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *args):
                pass

            def do_POST(self):
                self.rfile.read(int(self.headers["Content-Length"]))
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Transfer-Encoding", "chunked")
                self.end_headers()

                def chunk(data: bytes):
                    self.wfile.write(b"%x\r\n%s\r\n" % (len(data), data))
                    self.wfile.flush()

                chunk(b'event: ping\ndata: {"type":"ping"}\n\n')
                time.sleep(pause)
                chunk(b'event: message_stop\ndata: {"type":"message_stop"}\n\n')
                self.wfile.write(b"0\r\n\r\n")

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/cli"

    def close(self):
        self.server.shutdown()
        self.server.server_close()


@pytest.mark.parametrize("model", ["claude-gw-tier2", "gpt-6.1-sol"])
def test_small_streamed_events_are_passed_on_at_once(shim, model) -> None:
    """A lone keep-alive or thinking event must not wait for 8 KB (round 2 C2)."""
    _, start, _ = shim
    gateway = ChunkedGateway(pause=4)
    try:
        base = start(GW_PROXY_UPSTREAM=gateway.url)
        body = json.dumps(
            {
                "model": model,
                "max_tokens": 5,
                "stream": True,
                "messages": [{"role": "user", "content": "hi"}],
            }
        ).encode()
        req = urllib.request.Request(
            f"{base}/v1/messages",
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        t0 = time.time()
        with urllib.request.urlopen(req, timeout=30) as resp:
            first = resp.fp.read1(4096) if hasattr(resp.fp, "read1") else resp.read(10)
            first_at = time.time() - t0
            rest = resp.read()
        assert b"ping" in first and first_at < 2, (first, first_at)
        assert b"message_stop" in rest
    finally:
        gateway.close()


class GzipGateway:
    """Compresses error bodies when the client accepts gzip (like real servers)."""

    def __init__(self):
        gateway = self
        self.calls = []

        class Handler(http.server.BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.0"

            def log_message(self, *args):
                pass

            def do_POST(self):
                req = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                gateway.calls.append(
                    (req["model"], self.headers.get_all("Accept-Encoding"))
                )
                if req["model"] == "muse-spark-1.3":
                    body = COOLING[1]
                    if "gzip" in (self.headers.get("Accept-Encoding") or ""):
                        body = gzip.compress(body)
                        self.send_response(429)
                        self.send_header("Content-Encoding", "gzip")
                    else:
                        self.send_response(429)
                    self.end_headers()
                    self.wfile.write(body)
                    return
                self.send_response(200)
                self.end_headers()
                self.wfile.write(OK_SSE % req["model"].encode())

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/cli"

    def close(self):
        self.server.shutdown()
        self.server.server_close()


def test_lowercase_accept_encoding_still_fails_over(shim) -> None:
    """Round 2 H2: a client header `accept-encoding: gzip` must not disable failover."""
    _, start, _ = shim
    gateway = GzipGateway()
    try:
        base = start(GW_PROXY_UPSTREAM=gateway.url)
        conn = __import__("http.client").client.HTTPConnection(
            "127.0.0.1", int(base.rsplit(":", 1)[1])
        )
        body = json.dumps(
            {
                "model": "claude-gw-tier2",
                "max_tokens": 5,
                "stream": True,
                "messages": [{"role": "user", "content": "hi"}],
            }
        )
        conn.putrequest("POST", "/v1/messages", skip_accept_encoding=True)
        conn.putheader("content-type", "application/json")
        conn.putheader("accept-encoding", "gzip, br")
        conn.putheader("content-length", str(len(body)))
        conn.endheaders(body.encode())
        resp = conn.getresponse()
        data = resp.read()
        assert resp.status == 200 and b"grok-4.7" in data
        assert [m for m, _ in gateway.calls] == ["muse-spark-1.3", "grok-4.7"]
        assert all(enc == ["identity"] for _, enc in gateway.calls)
    finally:
        gateway.close()


def test_plain_body_decodes_a_compressed_error() -> None:
    module = runpy.run_path(
        str(SKILL_DIR / "local-gateway-alias-proxy.py"), run_name="gz_test"
    )
    raw, headers = module["plain_body"](
        {"Content-Encoding": "gzip", "X": "1"}, gzip.compress(b"cooling")
    )
    assert (
        raw == b"cooling" and "Content-Encoding" not in headers and headers["X"] == "1"
    )


def test_headers_slow_after_the_first_byte_are_not_a_stall(shim, tmp_path) -> None:
    """Round 2 M1: once the gateway sends its first byte, nothing is timed."""
    _, start, log = shim
    srv = socket.socket()
    srv.bind(("127.0.0.1", 0))
    srv.listen(1)
    calls = []

    def serve():
        conn, _ = srv.accept()
        data = b""
        while b"\r\n\r\n" not in data:
            data += conn.recv(65536)
        head, _, body = data.partition(b"\r\n\r\n")
        length = int(
            [h for h in head.split(b"\r\n") if h.lower().startswith(b"content-length")][
                0
            ].split(b":")[1]
        )
        while len(body) < length:
            body += conn.recv(65536)
        calls.append(json.loads(body)["model"])
        conn.sendall(b"HTTP/1.0 200 OK\r\n")
        time.sleep(3)  # longer than the 1s start-of-reply limit
        conn.sendall(
            b"Content-Type: text/event-stream\r\n\r\n" + OK_SSE % b"muse-spark-1.3"
        )
        conn.close()

    threading.Thread(target=serve, daemon=True).start()
    try:
        base = start(
            GW_PROXY_UPSTREAM=f"http://127.0.0.1:{srv.getsockname()[1]}/cli",
            CCSESSION_FIRST_BYTE_TIMEOUT="1",
        )
        status, body = _ask_raw(base, "claude-gw-tier2", stream=True)
        assert status == 200 and b"message_stop" in body
        assert calls == ["muse-spark-1.3"] and "gave no reply" not in log.read_text()
    finally:
        srv.close()


def test_huge_retry_after_is_capped() -> None:
    module = runpy.run_path(
        str(SKILL_DIR / "local-gateway-alias-proxy.py"), run_name="ra_test"
    )
    assert module["retry_after_seconds"]("99999999999999") == module["MAX_COOLDOWN"]
    until = module["cool_down"]("m", module["retry_after_seconds"]("99999999999999"))
    assert module["clock"](until)  # formats without error


def test_default_tier_unset_or_invalid_is_reported(tmp_path: Path) -> None:
    text = TIER_BLOCK.replace("export CCSESSION_DEFAULT_TIER=tier2\n", "")
    rc, _, err, seen = _launch(tmp_path, "work", defaults=text)
    assert rc == 0 and "CCSESSION_DEFAULT_TIER is not set" in err
    assert _model_arg(seen) == "claude-gw-tier2[1m]"
    bad = TIER_BLOCK.replace(
        "CCSESSION_DEFAULT_TIER=tier2", "CCSESSION_DEFAULT_TIER=fast"
    )
    rc, _, err, seen = _launch(tmp_path, "work", defaults=bad)
    assert rc == 2 and seen is None and "CCSESSION_DEFAULT_TIER" in err
    # A well-formed name that is not a defined tier (round 3 R3-4).
    undefined = TIER_BLOCK.replace(
        "CCSESSION_DEFAULT_TIER=tier2", "CCSESSION_DEFAULT_TIER=tier9"
    )
    rc, _, err, seen = _launch(tmp_path, "work", defaults=undefined)
    assert rc == 2 and seen is None
    assert "CCSESSION_DEFAULT_TIER='tier9' is not a defined tier" in err


def test_settings_that_change_the_shim_get_their_own_shim(
    tmp_path, monkeypatch
) -> None:
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    monkeypatch.setattr(
        models, "DEFAULTS_FILE", str(tmp_path / "aienv.d" / "defaults.sh")
    )
    shared = models.settings_digest()
    for name, value in (
        ("CCSESSION_TIERS", "0"),
        ("CCSESSION_COOLDOWN_SECONDS", "60"),
        ("CCSESSION_FIRST_BYTE_TIMEOUT", "30"),
    ):
        monkeypatch.setenv(name, value)
        assert models.settings_digest() != shared, name
        assert models.shim_port(4010) != 4010, name
        monkeypatch.delenv(name)
    assert models.settings_digest() == shared


def _real_launch(tmp_path: Path, port: int | None, *args: str, **extra: str):
    """Launch the real script (fake claude) so it starts or reuses real shims.

    port None leaves CC_SHIM_PORT unset, so the script picks the port itself.
    Returns the launcher's standard error (its status lines) and the base URL
    the fake claude saw.
    """
    fake = tmp_path / "bin" / "claude"
    fake.parent.mkdir(exist_ok=True)
    fake.write_text('#!/bin/sh\necho "$ANTHROPIC_BASE_URL" > "$SEEN_FILE"\n')
    fake.chmod(0o755)
    upstream = extra.pop("upstream")
    # A short allowed list, not the tester's whole environment (no token, CODER_*, ORCA_*).
    env = {k: os.environ[k] for k in ("PATH",) if k in os.environ}
    env.update(
        HOME=str(tmp_path / "home"),
        CLAUDE_BIN=str(fake),
        ANTHROPIC_BASE_URL=upstream,
        CC_SHIM_SCRIPT=str(tmp_path / "shim-under-test.py"),
        SEEN_FILE=str(tmp_path / "seen"),
        AIDEV_AI_DEFAULTS_PATH=str(_defaults(tmp_path)),
        CCSESSION_MODELS_REFRESH="0",
    )
    if port is not None:
        env["CC_SHIM_PORT"] = str(port)
    env.update(extra)
    (tmp_path / "home").mkdir(exist_ok=True)
    proc = subprocess.run(
        [str(SKILL_DIR / "ccsession"), *args, "work"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )
    try:
        gateway_port = urllib.parse.urlsplit(upstream).port
    except ValueError:
        gateway_port = None
    assert proc.returncode == 0, (
        f"gateway_port={'unobserved' if gateway_port is None else gateway_port} "
        f"shim_base_port={'unobserved' if port is None else port} "
        f"upstream={upstream}\n{proc.stderr}"
    )
    assert proc.stdout == ""  # the fake claude prints nothing; status is on stderr
    return proc.stderr, (tmp_path / "seen").read_text().strip()


def test_real_launch_gives_the_script_only_an_allowed_environment(
    tmp_path, monkeypatch
):
    leaks = {
        n: f"sentinel-{n.lower()}"
        for n in (
            "ANTHROPIC_AUTH_TOKEN",
            "ANTHROPIC_API_KEY",
            "LITELLM_API_KEY",
            "GITHUB_TOKEN",
            "CODER_WORKSPACE_OWNER_NAME",
            "ORCA_TERMINAL_HANDLE",
            "CCSESSION_COOLDOWN_SECONDS",
            "CC_SHIM_PORT",
            "SENTINEL_UNRELATED",
        )
    }
    for name, value in leaks.items():
        monkeypatch.setenv(name, value)
    seen = {}

    def fake_run(cmd, **kwargs):
        seen["env"] = kwargs["env"]
        (tmp_path / "seen").write_text("http://127.0.0.1:1\n")
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

    monkeypatch.setattr(subprocess, "run", fake_run)
    _real_launch(
        tmp_path, None, "--shim", upstream="http://127.0.0.1:1", CCSESSION_TIERS="0"
    )
    env = seen["env"]
    # Every assertion below names variables only: a failing run must never print
    # the environment's values, which can hold real credentials.
    leaked_names = sorted(set(leaks) & set(env))
    assert not leaked_names, f"names that reached the script: {leaked_names}"
    leaked_values = sorted(
        n for n, v in leaks.items() if any(v in x for x in env.values())
    )
    assert not leaked_values, f"values that reached the script: {leaked_values}"
    assert env["PATH"] == os.environ["PATH"]
    assert env["CCSESSION_TIERS"] == "0"
    assert env["CCSESSION_MODELS_REFRESH"] == "0"
    allowed = {
        "PATH",
        "HOME",
        "CLAUDE_BIN",
        "ANTHROPIC_BASE_URL",
        "CC_SHIM_SCRIPT",
        "SEEN_FILE",
        "AIDEV_AI_DEFAULTS_PATH",
        "CCSESSION_MODELS_REFRESH",
        "CCSESSION_TIERS",
    }
    extra = sorted(set(env) - allowed)
    assert not extra, f"names outside the allowed list: {extra}"


def test_free_port_clear_of_skips_a_port_in_the_shim_window(monkeypatch) -> None:
    url = "http://127.0.0.1:33361"
    ports = iter([33356, 45000])
    calls = []

    def fake_free_port() -> int:
        calls.append(1)
        return next(ports)

    monkeypatch.setattr(sys.modules[__name__], "_free_port", fake_free_port)
    assert _free_port_clear_of(url) == 45000
    assert len(calls) == 2
    assert models.shim_upstream_problem(url, 33356) != ""


def test_free_port_clear_of_fails_loudly_at_the_bound(monkeypatch) -> None:
    url = "http://127.0.0.1:33361"
    calls = []

    def fake_free_port() -> int:
        calls.append(1)
        return 33356

    monkeypatch.setattr(sys.modules[__name__], "_free_port", fake_free_port)
    with pytest.raises(pytest.fail.Exception) as excinfo:
        _free_port_clear_of(url)
    assert url in str(excinfo.value)
    assert len(calls) == _FREE_PORT_CLEAR_OF_TRIES


def test_free_port_window_lies_below_the_ephemeral_range() -> None:
    """#352: the kernel gives outgoing connections the ports above `low`, so a
    shim window up there collides with other processes' connections."""
    try:
        low = int(Path("/proc/sys/net/ipv4/ip_local_port_range").read_text().split()[0])
    except (OSError, ValueError, IndexError):
        pytest.skip("the local port range is not readable")
    reach = models.SHIM_PORT_STEP * (models.SHIM_PORT_ATTEMPTS - 1)
    if low - 1 - reach < 10000:
        pytest.skip("no room for a shim window below the local port range")
    for _ in range(20):
        assert _free_port() + reach < low


def test_free_port_skips_a_window_whose_attempt_port_is_a_client_local_port(
    monkeypatch,
) -> None:
    """#352: a port that is another socket's local port refuses connect probes
    but fails the shim's SO_REUSEADDR bind, so its window must be skipped."""
    reach = models.SHIM_PORT_STEP * (models.SHIM_PORT_ATTEMPTS - 1)
    if _ephemeral_low() - 1 - reach < _FREE_PORT_FLOOR:
        pytest.skip("no room for a shim window below the local port range")
    span = models.SHIM_PORT_STEP * models.SHIM_PORT_ATTEMPTS
    clear_base = _free_port()
    for _ in range(50):
        held_base = _free_port()
        if abs(held_base - clear_base) > span:
            break
    else:
        pytest.skip("could not draw two windows that do not overlap")
    held = held_base + models.SHIM_PORT_STEP
    listener, client = socket.socket(), socket.socket()
    conn, probes = None, []
    try:
        try:
            listener.bind(("127.0.0.1", 0))
            listener.listen(1)
            client.bind(("127.0.0.1", held))
            client.connect(listener.getsockname())
            conn, _ = listener.accept()
        except OSError as exc:
            pytest.skip(f"cannot make port {held} a client's local port: {exc}")
        probes.append(socket.socket())
        if probes[-1].connect_ex(("127.0.0.1", held)) != errno.ECONNREFUSED:
            pytest.skip(f"a connect probe to port {held} was not refused")
        probes.append(socket.socket())
        probes[-1].setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            probes[-1].bind(("127.0.0.1", held))
        except OSError as exc:
            if exc.errno != errno.EADDRINUSE:
                pytest.skip(f"the SO_REUSEADDR bind of port {held} failed: {exc}")
        else:
            pytest.skip(f"a SO_REUSEADDR bind of the client's port {held} worked")
        draws = iter([held_base])
        monkeypatch.setattr(
            random, "randrange", lambda start, stop: next(draws, clear_base)
        )
        assert _free_port() == clear_base
    finally:
        for sock in (conn, listener, *probes, client):
            if sock is not None:
                sock.close()


def test_forced_in_window_shim_port_is_skipped(tmp_path: Path, monkeypatch) -> None:
    """#443: a first shim port inside the gateway's shim window is skipped, not launched."""
    module = sys.modules[__name__]
    real_free_port = _free_port
    seen = {}
    calls = []

    class RecordingGateway(StandInGateway):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            seen["gateway_port"] = self.server.server_port
            seen["url"] = self.url

    def forced_free_port() -> int:
        calls.append(1)
        if len(calls) == 1 and "gateway_port" in seen:
            seen["forced"] = seen["gateway_port"] - 5  # inside window k=0
            return seen["forced"]
        return real_free_port()

    monkeypatch.setattr(module, "StandInGateway", RecordingGateway)
    monkeypatch.setattr(module, "_free_port", forced_free_port)
    test_a_busy_shim_is_never_stopped_by_a_new_launch(tmp_path)
    assert "forced" in seen
    assert models.shim_upstream_problem(seen["url"], seen["forced"]) != ""


def test_a_busy_shim_is_never_stopped_by_a_new_launch(tmp_path: Path) -> None:
    """Round 2 C1: a launch with other settings must not cut other sessions' replies."""
    (tmp_path / "shim-under-test.py").write_text(
        (SKILL_DIR / "local-gateway-alias-proxy.py").read_text()
    )
    gateway = StandInGateway()
    gateway.script["muse-spark-1.3"] = [("pause-stream", 6)]
    port = _free_port_clear_of(gateway.url)
    try:
        out, url = _real_launch(tmp_path, port, upstream=gateway.url)
        assert url == f"http://127.0.0.1:{port}"
        result = {}
        streaming = threading.Thread(
            target=lambda: result.update(
                r=_ask_raw(url, "claude-gw-tier2", stream=True)
            )
        )
        streaming.start()
        time.sleep(1)  # the reply has started and is paused
        out, url2 = _real_launch(
            tmp_path, port, upstream=gateway.url, CCSESSION_SHOW_ALL_MODELS="1"
        )
        assert url2 == f"http://127.0.0.1:{port + 101}", out
        assert "leaving it running" in out
        streaming.join(30)
        status, body = result["r"]
        assert status == 200 and b"message_stop" in body  # never cut
        # Now idle, but sessions still point at it: a launch with other
        # settings moves on again and never stops it (round 3 N1/R3-2).
        out, url3 = _real_launch(
            tmp_path, port, upstream=gateway.url, CCSESSION_COOLDOWN_SECONDS="60"
        )
        assert url3 == f"http://127.0.0.1:{port + 202}", out
        gateway.script["muse-spark-1.3"] = [None]
        status, body = _ask_raw(url, "claude-gw-tier2", stream=True)
        assert status == 200 and b"muse-spark-1.3" in body
    finally:
        subprocess.run(
            ["pkill", "-f", str(tmp_path / "shim-under-test.py")], check=False
        )
        gateway.close()


def _descendants(root: int) -> set[int]:
    """Every process whose parent chain leads to root (root excluded)."""
    children: dict[int, list[int]] = {}
    out = subprocess.run(
        ["ps", "-axo", "pid=,ppid="], capture_output=True, text=True, check=True
    ).stdout
    for line in out.splitlines():
        pid, ppid = (int(x) for x in line.split())
        children.setdefault(ppid, []).append(pid)
    found, todo = set(), [root]
    while todo:
        for child in children.get(todo.pop(), []):
            if child not in found:
                found.add(child)
                todo.append(child)
    return found


def _is_running(pid: int, marker: str) -> bool:
    """True when pid is alive and its command line names marker (never reused pids)."""
    try:
        cmd = subprocess.run(
            # -ww: without it ps cuts the line at COLUMNS and loses the path's end.
            ["ps", "-ww", "-p", str(pid), "-o", "command="],
            capture_output=True,
            text=True,
        ).stdout
    except OSError:
        return False
    return marker in cmd


def test_shim_outlives_the_terminal_that_started_it(tmp_path: Path) -> None:
    """Issue #341: closing the terminal that launched the shim must not stop it.

    Orca closes a terminal by sending SIGTERM, then SIGKILL, to every
    descendant of the terminal's shell. A shim started by ccsession in that
    terminal is shared by other sessions, so it must not be one of them.
    """
    shim_copy = tmp_path / "shim-under-test.py"
    shim_copy.write_text((SKILL_DIR / "local-gateway-alias-proxy.py").read_text())
    fake = tmp_path / "bin" / "claude"
    fake.parent.mkdir()
    fake.write_text(
        '#!/bin/sh\necho "$ANTHROPIC_BASE_URL" > "$SEEN_FILE"\nexec sleep 60\n'
    )
    fake.chmod(0o755)
    (tmp_path / "home").mkdir()
    seen = tmp_path / "seen"
    shim_pid = None
    terminal = None
    gateway = StandInGateway()
    try:
        port = _free_port_clear_of(gateway.url)
        env = _allowed_env()
        env.update(
            HOME=str(tmp_path / "home"),
            CLAUDE_BIN=str(fake),
            CC_SHIM_SCRIPT=str(shim_copy),
            CC_SHIM_PORT=str(port),
            SEEN_FILE=str(seen),
            AIDEV_AI_DEFAULTS_PATH=str(_defaults(tmp_path)),
        )
        env["ANTHROPIC_BASE_URL"] = gateway.url
        # The terminal: its own session, like a shell in a new pty.
        with open(tmp_path / "terminal.log", "w") as log:
            terminal = subprocess.Popen(
                [str(SKILL_DIR / "ccsession"), "work"],
                cwd=tmp_path,
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=log,
                stderr=subprocess.STDOUT,
                start_new_session=True,
            )
        for _ in range(600):
            if seen.exists() and seen.read_text().strip():
                break
            assert terminal.poll() is None, (tmp_path / "terminal.log").read_text()
            time.sleep(0.1)
        url = seen.read_text().strip()
        assert url == f"http://127.0.0.1:{port}"
        health_url = f"{url}/__ccsession_shim"
        shim_pid = json.loads(urllib.request.urlopen(health_url, timeout=5).read())[
            "pid"
        ]

        gateway.script["muse-spark-1.3"] = [("pause-stream", 4)]
        result: dict = {}

        def ask():
            try:
                result["r"] = _ask_raw(url, "claude-gw-tier2", stream=True, timeout=30)
            except Exception as exc:  # recorded and asserted below
                result["e"] = exc

        streaming = threading.Thread(target=ask, daemon=True)
        streaming.start()
        time.sleep(1)  # the reply has started and is paused

        # Close the terminal the way Orca does.
        under_terminal = _descendants(terminal.pid)
        for pid in [*under_terminal, terminal.pid]:
            try:
                os.kill(pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
        time.sleep(0.5)
        for pid in [*_descendants(terminal.pid), terminal.pid]:
            try:
                os.kill(pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        terminal.wait(timeout=10)
        streaming.join(30)

        assert shim_pid not in under_terminal
        assert _is_running(shim_pid, str(shim_copy))
        assert os.getsid(shim_pid) != terminal.pid  # not in the terminal's session
        assert "e" not in result, result.get("e")
        status, body = result["r"]
        assert status == 200 and b"message_stop" in body  # never cut
        health = json.loads(urllib.request.urlopen(health_url, timeout=5).read())
        assert health["pid"] == shim_pid
    finally:
        if shim_pid and _is_running(shim_pid, str(shim_copy)):
            os.kill(shim_pid, signal.SIGKILL)
        subprocess.run(["pkill", "-f", str(shim_copy)], check=False)
        gateway.close()
        if terminal is not None and terminal.poll() is None:
            terminal.kill()
            terminal.wait(timeout=10)


def test_a_directly_started_shim_leaves_the_launchers_session(shim) -> None:
    """Issue #341: signals aimed at the starter's session or group miss the shim."""
    _, start, _ = shim
    base = start()
    health = json.loads(
        urllib.request.urlopen(f"{base}/__ccsession_shim", timeout=5).read()
    )
    pid = health["pid"]
    assert os.getsid(pid) != os.getsid(0)
    assert os.getpgid(pid) != os.getpgid(0)


# --- review round 3 -----------------------------------------------------------


class RawGateway:
    """Gateway on a raw socket (optionally TLS): respond(conn, model) answers."""

    def __init__(self, respond, tls_context=None):
        self.srv = socket.socket()
        self.srv.bind(("127.0.0.1", 0))
        self.srv.listen(8)
        self.calls: list[str] = []
        self.respond = respond
        self.ctx = tls_context
        threading.Thread(target=self._loop, daemon=True).start()
        scheme = "https" if tls_context else "http"
        self.url = f"{scheme}://127.0.0.1:{self.srv.getsockname()[1]}/cli"

    def _loop(self):
        while True:
            try:
                conn, _ = self.srv.accept()
            except OSError:
                return
            threading.Thread(target=self._one, args=(conn,), daemon=True).start()

    def _one(self, conn):
        try:
            if self.ctx:
                conn = self.ctx.wrap_socket(conn, server_side=True)
            data = b""
            while b"\r\n\r\n" not in data:
                chunk = conn.recv(65536)
                if not chunk:
                    return
                data += chunk
            head, _, body = data.partition(b"\r\n\r\n")
            lengths = [
                int(h.split(b":")[1])
                for h in head.split(b"\r\n")
                if h.lower().startswith(b"content-length")
            ]
            while lengths and len(body) < lengths[0]:
                body += conn.recv(65536)
            model = json.loads(body)["model"] if body else ""
            self.calls.append(model)
            self.respond(conn, model)
        except (OSError, ValueError):
            pass
        finally:
            try:
                conn.close()
            except OSError:
                pass

    def close(self):
        self.srv.close()


@pytest.fixture
def tls_cert(tmp_path: Path):
    """A throwaway self-signed certificate for 127.0.0.1 (deleted with tmp_path)."""
    cert, key = tmp_path / "gw-cert.pem", tmp_path / "gw-key.pem"
    try:
        subprocess.run(
            [
                "openssl",
                "req",
                "-x509",
                "-newkey",
                "rsa:2048",
                "-nodes",
                "-keyout",
                str(key),
                "-out",
                str(cert),
                "-days",
                "1",
                "-subj",
                "/CN=127.0.0.1",
                "-addext",
                "subjectAltName=IP:127.0.0.1",
            ],
            check=True,
            capture_output=True,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        pytest.skip("openssl cannot make a test certificate here")
    ctx = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_3  # sends session tickets
    ctx.load_cert_chain(cert, key)
    return cert, ctx


def test_https_gateway_start_timer_switches(shim, tls_cert) -> None:
    """Round 3 N2: TLS session tickets are not the first reply byte."""
    _, start, log = shim
    cert, ctx = tls_cert

    def respond(conn, model):
        if model == "muse-spark-1.3":
            time.sleep(8)  # request read, never answers
            return
        conn.sendall(b"HTTP/1.0 200 OK\r\n")
        time.sleep(2)  # longer than the 1s timer, after the first byte
        conn.sendall(
            b"Content-Type: text/event-stream\r\n\r\n" + OK_SSE % model.encode()
        )

    gw = RawGateway(respond, ctx)
    try:
        base = start(
            GW_PROXY_UPSTREAM=gw.url,
            CCSESSION_FIRST_BYTE_TIMEOUT="1",
            SSL_CERT_FILE=str(cert),
        )
        began = time.monotonic()
        status, body = _ask_raw(base, "claude-gw-tier2", stream=True)
        assert status == 200 and b"grok-4.7" in body and b"message_stop" in body
        assert gw.calls == ["muse-spark-1.3", "grok-4.7"]
        assert "muse-spark-1.3 gave no reply in 1s" in log.read_text()
        assert time.monotonic() - began < 7
    finally:
        gw.close()


@pytest.mark.parametrize(
    "retry_after", ["9" * 5000, "\u00b2"], ids=["5000-digits", "non-ascii-digit"]
)
def test_odd_retry_after_still_fails_over(shim, retry_after) -> None:
    """Round 3 N3: a Retry-After int() cannot parse never stops failover."""
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [(*COOLING, {"Retry-After": retry_after})]
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 200 and b"grok-4.7" in body
    assert gateway.models_called() == ["muse-spark-1.3", "grok-4.7"]


def test_cut_off_error_reply_gets_a_readable_error(shim) -> None:
    """Round 3 N4: an error body dropped part-way is answered, not dropped."""
    _, start, log = shim

    def respond(conn, model):
        body = COOLING[1]
        conn.sendall(
            b"HTTP/1.0 429 Too Many Requests\r\nContent-Type: application/json\r\n"
            b"Content-Length: %d\r\n\r\n" % (len(body) + 500) + body
        )

    gw = RawGateway(respond)
    try:
        base = start(GW_PROXY_UPSTREAM=gw.url)
        status, body = _ask(base, "claude-gw-tier2")
        assert status == 502 and b"cut off" in body
        assert "Traceback" not in log.read_text()
    finally:
        gw.close()


def test_malformed_status_line_gets_a_readable_error(shim) -> None:
    """Round 3 N4: a broken status line is reported, not a dropped connection."""
    _, start, log = shim
    gw = RawGateway(lambda conn, model: conn.sendall(b"garbage\r\n\r\n"))
    try:
        base = start(GW_PROXY_UPSTREAM=gw.url)
        status, body = _ask(base, "claude-gw-tier2")
        assert status == 502 and b"gateway unreachable" in body
        assert "Traceback" not in log.read_text()
    finally:
        gw.close()


def _shim_copy(tmp_path: Path) -> Path:
    copy = tmp_path / "shim-under-test.py"
    copy.write_text((SKILL_DIR / "local-gateway-alias-proxy.py").read_text())
    return copy


def test_tiers_off_launch_never_takes_over_a_tier_shim(tmp_path: Path) -> None:
    """Round 3 R3-2: tier sessions keep their shim when a tiers-off session starts."""
    _shim_copy(tmp_path)
    gateway = StandInGateway()
    port = _free_port_clear_of(gateway.url)
    try:
        _, url = _real_launch(tmp_path, port, upstream=gateway.url)
        assert url == f"http://127.0.0.1:{port}"
        out, url2 = _real_launch(
            tmp_path, port, "--shim", upstream=gateway.url, CCSESSION_TIERS="0"
        )
        assert url2 == f"http://127.0.0.1:{port + 101}", out
        status, body = _ask_raw(url, "claude-gw-tier2", stream=True)
        assert status == 200 and b"muse-spark-1.3" in body
    finally:
        subprocess.run(
            ["pkill", "-f", str(tmp_path / "shim-under-test.py")], check=False
        )
        gateway.close()


def test_every_shim_launch_gets_the_port_for_its_settings(
    tmp_path: Path, monkeypatch
) -> None:
    """Round 3 R3-2: a non-tier shim launch also uses its settings port."""
    _shim_copy(tmp_path)
    gateway = StandInGateway()
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    monkeypatch.setenv("CCSESSION_TIERS", "0")
    expected = models.shim_port(4010)
    assert expected != 4010
    try:
        out, url = _real_launch(
            tmp_path, None, "--shim", upstream=gateway.url, CCSESSION_TIERS="0"
        )
        assert url in {
            f"http://127.0.0.1:{expected + models.SHIM_PORT_STEP * attempt}"
            for attempt in range(models.SHIM_PORT_ATTEMPTS)
        }, out
    finally:
        subprocess.run(
            ["pkill", "-f", str(tmp_path / "shim-under-test.py")], check=False
        )
        gateway.close()


def test_upgraded_code_starts_a_new_shim_and_keeps_the_old(tmp_path: Path) -> None:
    """Round 3 R3-3: new code is never served by an old shim, and the old one stays."""
    copy = _shim_copy(tmp_path)
    gateway = StandInGateway()
    port = _free_port_clear_of(gateway.url)
    try:
        _, url = _real_launch(tmp_path, port, upstream=gateway.url)
        assert url == f"http://127.0.0.1:{port}"
        copy.write_text(copy.read_text() + "\n# upgraded\n")
        out, url2 = _real_launch(tmp_path, port, upstream=gateway.url)
        assert url2 == f"http://127.0.0.1:{port + 101}" and "older code" in out
        status, _ = _ask_raw(url, "claude-gw-tier2", stream=True)
        assert status == 200  # the old shim still serves its sessions
        out, url3 = _real_launch(tmp_path, port, upstream=gateway.url)
        assert url3 == url2 and "reusing" in out
    finally:
        subprocess.run(
            ["pkill", "-f", str(tmp_path / "shim-under-test.py")], check=False
        )
        gateway.close()


# --- PR #253 review ------------------------------------------------------------


def test_relative_defaults_path_keeps_each_directory_on_its_own_shim(
    tmp_path: Path,
) -> None:
    """A relative AIDEV_AI_DEFAULTS_PATH means the file in the launch directory."""
    _shim_copy(tmp_path)
    gateway = StandInGateway()
    port = _free_port_clear_of(gateway.url)
    runs = {}
    try:
        for name, first in (("a", "muse-spark-1.3"), ("b", "grok-4.7")):
            d = tmp_path / name
            d.mkdir()
            (d / "defaults.sh").write_text(
                TIER_BLOCK.replace("T2Model01=muse-spark-1.3", f"T2Model01={first}")
            )
            env = _allowed_env()
            env.update(
                HOME=str(tmp_path / "home"),
                CLAUDE_BIN=str(tmp_path / "bin" / "claude"),
                ANTHROPIC_BASE_URL=gateway.url,
                CC_SHIM_SCRIPT=str(tmp_path / "shim-under-test.py"),
                CC_SHIM_PORT=str(port),
                SEEN_FILE=str(tmp_path / "seen"),
                AIDEV_AI_DEFAULTS_PATH="defaults.sh",
            )
            (tmp_path / "bin").mkdir(exist_ok=True)
            (tmp_path / "bin" / "claude").write_text(
                '#!/bin/sh\necho "$ANTHROPIC_BASE_URL" > "$SEEN_FILE"\n'
            )
            (tmp_path / "bin" / "claude").chmod(0o755)
            (tmp_path / "home").mkdir(exist_ok=True)
            proc = subprocess.run(
                [str(SKILL_DIR / "ccsession"), "work"],
                cwd=d,
                env=env,
                capture_output=True,
                text=True,
                timeout=60,
            )
            assert proc.returncode == 0, proc.stderr
            url = (tmp_path / "seen").read_text().strip()
            gateway.calls.clear()
            status, _ = _ask_raw(url, "claude-gw-tier2", stream=True)
            runs[name] = (url, status, gateway.models_called()[:1])
        assert runs["a"][0] != runs["b"][0], runs  # b never reuses a's shim
        assert runs["a"][1:] == (200, ["muse-spark-1.3"])
        assert runs["b"][1:] == (200, ["grok-4.7"])  # b's shim reads b's file
    finally:
        subprocess.run(
            ["pkill", "-f", str(tmp_path / "shim-under-test.py")], check=False
        )
        gateway.close()


@pytest.mark.parametrize(
    "body",
    [
        b'{"error":"Your Grok CLI version is outdated."}',
        b'{"error":{"type":"rate_limit_error"}}',
        b'{"detail":"cooling down"}',
        b'{"message":"cooling down"}',
        b'["cooling down"]',
    ],
)
def test_note_keeps_every_json_error_valid_json(body: bytes) -> None:
    module = runpy.run_path(
        str(SKILL_DIR / "local-gateway-alias-proxy.py"), run_name="note_test"
    )
    out = module["with_note"](body, "ccsession: all Tier 2 models are out of usage")
    assert "out of usage" in json.dumps(json.loads(out))


def test_note_on_plain_text_stays_plain_text() -> None:
    module = runpy.run_path(
        str(SKILL_DIR / "local-gateway-alias-proxy.py"), run_name="note_test"
    )
    assert module["with_note"](b"Rate limited", "x") == b"Rate limited (x)"


def test_exhausted_tier_with_string_errors_returns_valid_json(shim) -> None:
    gateway, start, _ = shim
    base = start()
    outdated = (426, b'{"error":"Your Grok CLI version (0.2.120) is outdated."}')
    for model in (
        "muse-spark-1.3",
        "grok-4.7",
        "Qwen3.8-max",
        "glm-5.3",
        "muse-wonder-1.0",
        "gpt-6.1-sol",
    ):
        gateway.script[model] = [outdated]
    status, body = _ask(base, "claude-gw-tier2")
    error = json.loads(body)["error"]
    assert status == 426 and "outdated" in error and "out of usage" in error


def test_named_model_window_accepts_the_picker_id() -> None:
    tenv = {
        "T0_WINDOW": "850000",
        "T0Model01": "gpt-6.3-astra",
        "T0Model01_WINDOW": "850000",
        "T2Model03": "Qwen3.8-max",
        "T2Model03_WINDOW": "1000000",
    }
    data = models.load()[0]
    for name in (
        "gpt-6.3-astra",
        "claude-gw-gpt-6.3-astra",
        "claude-gw-gpt-6.3-astra[1m]",
    ):
        assert models.model_window(name, data=data, tenv=tenv) == (850000, "T0Model01")
    assert models.model_window("claude-gw-qwen3.8-max[1m]", data=data, tenv=tenv) == (
        1000000,
        "T2Model03",
    )
    module = runpy.run_path(
        str(SKILL_DIR / "local-gateway-alias-proxy.py"), run_name="alias_test"
    )
    assert module["sanitize"]("Qwen3.8-max") == models.gateway_alias("Qwen3.8-max")


def test_model_outside_tier_mode_stays_where_it_was_typed(tmp_path: Path) -> None:
    """PR #253 review: a prompt after --model must not become the topic."""
    rc, _, err, seen = _launch(
        tmp_path, "--model", "sonnet", "review this code", defaults=None
    )
    assert rc == 0, err
    assert seen["argv"][-3:] == ["--model", "sonnet", "review this code"]
    rc, out, err, seen = _launch(tmp_path, "work", "--model=sonnet", defaults=None)
    assert rc == 0, err
    assert "--model=sonnet" in seen["argv"] and "labeled 'work'" in err


def test_launch_never_attaches_to_a_shim_that_won_the_port_race(
    tmp_path: Path,
) -> None:
    """PR #253 review: the shim that comes up must carry this session's settings."""
    copy = _shim_copy(tmp_path)
    winner = tmp_path / "winner.sh"
    # Stands in for a simultaneous launch with other settings binding first.
    winner.write_text(
        f'#!/bin/sh\nexec env CCSESSION_COOLDOWN_SECONDS=7 "{sys.executable}" "{copy}"\n'
    )
    winner.chmod(0o755)
    gateway = StandInGateway()
    port = _free_port_clear_of(gateway.url)
    fake = tmp_path / "bin" / "claude"
    fake.parent.mkdir(exist_ok=True)
    fake.write_text('#!/bin/sh\necho "$ANTHROPIC_BASE_URL" > "$SEEN_FILE"\n')
    fake.chmod(0o755)
    env = _allowed_env()
    env.update(
        HOME=str(tmp_path / "home"),
        CLAUDE_BIN=str(fake),
        ANTHROPIC_BASE_URL=gateway.url,
        CC_SHIM_SCRIPT=str(copy),
        CC_SHIM_PORT=str(port),
        SEEN_FILE=str(tmp_path / "seen"),
        AIDEV_AI_DEFAULTS_PATH=str(_defaults(tmp_path)),
    )
    (tmp_path / "home").mkdir(exist_ok=True)
    # ccsession runs "python3 $CC_SHIM_SCRIPT"; a python3 shim on PATH that
    # execs the winner makes the started process carry other settings.
    shim_python = tmp_path / "pybin" / "python3"
    shim_python.parent.mkdir()
    real = sys.executable
    shim_python.write_text(
        f'#!/bin/sh\n[ "$1" = "{copy}" ] && exec "{winner}"\nexec "{real}" "$@"\n'
    )
    shim_python.chmod(0o755)
    env["PATH"] = f"{shim_python.parent}:{env['PATH']}"
    try:
        proc = subprocess.run(
            [str(SKILL_DIR / "ccsession"), "work"],
            cwd=tmp_path,
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
        )
        assert proc.returncode == 1, proc.stdout + proc.stderr
        assert "another shim took" in proc.stderr
        assert not (tmp_path / "seen").exists()  # claude never started
    finally:
        subprocess.run(["pkill", "-f", str(copy)], check=False)
        gateway.close()


def test_size_failure_is_reported_even_when_a_later_model_is_out_of_usage(
    shim,
) -> None:
    """PR #253 review: the reply must not depend on which model failed last."""
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [COOLING]
    gateway.script["grok-4.7"] = [TOO_LONG]
    gateway.script["Qwen3.8-max"] = [COOLING]
    gateway.script["glm-5.3"] = [COOLING]
    gateway.script["muse-wonder-1.0"] = [COOLING]
    gateway.script["gpt-6.1-sol"] = [COOLING]
    status, body = _ask(base, "claude-gw-tier2")
    message = json.loads(body)["error"]["message"]
    assert status == TOO_LONG[0]
    assert "can hold this conversation" in message
    assert "the others are out of usage" in message


def test_colliding_tier_model_names_get_the_shims_suffixed_ids(
    tmp_path: Path, monkeypatch
) -> None:
    """PR #258 review: the window map uses the same -2 id the shim shows."""
    text = (
        TIER_BLOCK.replace("T2Model03='Qwen3.8-max'", "T2Model03=foo/bar")
        .replace("T2Model03_WINDOW=1000000", "T2Model03_WINDOW=850000")
        .replace("T2Model04_WINDOW=1000000", "T2Model04_WINDOW=500000")
        .replace("T2Model04=glm-5.3", "T2Model04=foo-bar")
    )
    path = _defaults(tmp_path, text)
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(path))
    tenv = models.read_defaults_file(path)
    assert tenv["T2Model03"] == "foo/bar" and tenv["T2Model04"] == "foo-bar"
    data = models.load()[0]
    per_model = models.compact_settings(data=data, tenv=tenv)["modelSettings"]
    module = runpy.run_path(
        str(SKILL_DIR / "local-gateway-alias-proxy.py"), run_name="collide"
    )
    assert module["sanitize"]("foo/bar") == "claude-gw-foo-bar"
    # Tier models are named first, in tier order, whatever the gateway's list
    # order: foo/bar (T2Model03) is claude-gw-foo-bar, foo-bar is -2.
    assert tenv["T2Model03_WINDOW"] == "850000" and tenv["T2Model04_WINDOW"] == "500000"
    module["transform_models"]({"data": [{"id": "foo-bar"}, {"id": "foo/bar"}]})
    assert module["alias_to_real"]["claude-gw-foo-bar"] == "foo/bar"
    assert module["alias_to_real"]["claude-gw-foo-bar-2"] == "foo-bar"
    assert per_model["claude-gw-foo-bar"]["autoCompactWindow"] == 850000
    assert per_model["claude-gw-foo-bar-2"]["autoCompactWindow"] == 500000


def test_show_all_window_map_names_the_ids_the_picker_shows(
    tmp_path: Path, monkeypatch
) -> None:
    """PR #258 review: a gateway model outside the tiers listed first must not
    take the tier model's picker id; the tier model keeps its window."""
    text = TIER_BLOCK.replace("T2Model03='Qwen3.8-max'", "T2Model03=foo/bar").replace(
        "T2Model03_WINDOW=1000000", "T2Model03_WINDOW=500000"
    )
    path = _defaults(tmp_path, text)
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(path))
    monkeypatch.setenv("CCSESSION_SHOW_ALL_MODELS", "1")
    module = runpy.run_path(
        str(SKILL_DIR / "local-gateway-alias-proxy.py"), run_name="showall"
    )
    listing = module["transform_models"](
        {"data": [{"id": "foo-bar"}, {"id": "foo/bar"}, {"id": "grok-4.7"}]}
    )
    ids = {m["id"].removesuffix("[1m]") for m in listing["data"]}
    assert "claude-gw-foo-bar" in ids and "claude-gw-foo-bar-2" not in ids
    tenv = models.read_defaults_file(path)
    per_model = models.compact_settings(data=models.load()[0], tenv=tenv)
    assert (
        per_model["modelSettings"]["claude-gw-foo-bar"]["autoCompactWindow"] == 500000
    )
    assert module["alias_to_real"]["claude-gw-foo-bar"] == "foo/bar"


def test_windows_go_straight_to_claude_code_with_no_file(tmp_path: Path) -> None:
    """The per-model windows are one --settings JSON value built from the env
    at launch: nothing is written to disk, and a user's own --settings is
    passed through untouched (out of scope for the window switch)."""
    rc, _, err, seen = _launch(tmp_path, "work")
    assert rc == 0, err
    assert seen["argv"].count("--settings") == 1
    assert json.loads(seen["settings"])["modelSettings"]  # inline JSON, not a path
    assert not (tmp_path / "home" / ".cache" / "ccsession" / "settings").exists()
    rc, _, err, seen = _launch(
        tmp_path, "work", "--settings", '{"effortLevel": "high"}'
    )
    assert rc == 0, err
    assert seen["argv"][-2:] == ["--settings", '{"effortLevel": "high"}']


def test_provider_qualified_claude_model_also_gets_its_canonical_key(
    tmp_path: Path,
) -> None:
    """PR #258 review: Claude Code looks modelSettings up by canonical name."""
    text = TIER_BLOCK.replace(
        "T1aModel01=claude-opus-5-6", "T1aModel01=anthropic/claude-opus-5-6"
    ).replace("T1aModel01_WINDOW=1000000", "T1aModel01_WINDOW=500000")
    tenv = models.read_defaults_file(_defaults(tmp_path, text))
    assert tenv["T1aModel01"] == "anthropic/claude-opus-5-6"
    per_model = models.compact_settings(data=models.load()[0], tenv=tenv)[
        "modelSettings"
    ]
    assert per_model["anthropic/claude-opus-5-6"]["autoCompactWindow"] == 500000
    assert per_model["claude-opus-5-6"]["autoCompactWindow"] == 500000


def test_both_spellings_of_one_claude_model_share_the_smaller_window(
    tmp_path: Path,
) -> None:
    """PR #258 review: claude-opus-5-6 and anthropic/claude-opus-5-6 are one
    Claude Code entry, so it must never exceed either tier slot's window."""
    text = TIER_BLOCK.replace(
        "T1aModel01=claude-opus-5-6", "T1aModel01=anthropic/claude-opus-5-6"
    ).replace("T1aModel01_WINDOW=1000000", "T1aModel01_WINDOW=500000")
    # A slot tier2 really reads (models_env), holding the bare spelling at 1M.
    text = text.replace("T2Model03='Qwen3.8-max'", "T2Model03=claude-opus-5-6")
    tenv = models.read_defaults_file(_defaults(tmp_path, text))
    assert tenv["T2Model03"] == "claude-opus-5-6"
    assert tenv["T2Model03_WINDOW"] == "1000000"
    tiers = models.resolve_tiers(models.load()[0], tenv)
    assert ("T2Model03", "claude-opus-5-6", 1000000) in tiers["tier2"]["models"]
    per_model = models.compact_settings(data=models.load()[0], tenv=tenv)[
        "modelSettings"
    ]
    assert per_model["claude-opus-5-6"]["autoCompactWindow"] == 500000


def test_every_spelling_of_a_claude_model_gets_its_canonical_key() -> None:
    """PR #258 review: Claude Code matches dated, provider-qualified and
    versioned Claude ids to one canonical modelSettings entry."""
    for model, short in [
        ("claude-sonnet-4-5-20250929", "claude-sonnet-4-5"),
        ("anthropic/claude-opus-5-5", "claude-opus-5-5"),
        ("us.anthropic.claude-opus-5-5-v1:0", "claude-opus-5-5"),
        ("claude-opus-5-5@20260101", "claude-opus-5-5"),
        ("claude-opus-5-5[1m]", "claude-opus-5-5"),
        ("claude-opus-5-5", "claude-opus-5-5"),
        ("anthropic/claude-opus-5-6", "claude-opus-5-6"),
        ("us.anthropic.claude-opus-5-6-v1:0", "claude-opus-5-6"),
        ("claude-opus-5-6@20261222", "claude-opus-5-6"),
        ("claude-opus-5-6[1m]", "claude-opus-5-6"),
        ("claude-sonnet-5-6", "claude-sonnet-5-6"),
        ("grok-4.7", ""),
    ]:
        assert models.canonical_claude_name(model) == short, model


def test_dated_claude_tier_model_keeps_its_window(tmp_path: Path) -> None:
    text = TIER_BLOCK.replace(
        "T1aModel01=claude-opus-5-6", "T1aModel01=claude-sonnet-4-5-20250929"
    ).replace("T1aModel01_WINDOW=1000000", "T1aModel01_WINDOW=500000")
    tenv = models.read_defaults_file(_defaults(tmp_path, text))
    per_model = models.compact_settings(data=models.load()[0], tenv=tenv)[
        "modelSettings"
    ]
    assert per_model["claude-sonnet-4-5"]["autoCompactWindow"] == 500000


def test_shim_sessions_pass_the_gateway_key_as_a_bearer_token(tmp_path: Path) -> None:
    """Interactive Claude Code ignores an unapproved ANTHROPIC_API_KEY, so /model
    could not validate another tier in a fresh workspace; through the shim the
    key goes as ANTHROPIC_AUTH_TOKEN. Without the shim it is left as it was."""
    keys = {
        "LITELLM_API_KEY": "sk-gw-test",
        "ANTHROPIC_API_KEY": "",
        "ANTHROPIC_AUTH_TOKEN": "",
    }
    rc, _, err, seen = _launch(tmp_path, "work", **keys)
    assert rc == 0, err
    assert seen["auth_token"] == "sk-gw-test" and seen["api_key"] == ""
    rc, _, err, seen = _launch(tmp_path, "work", defaults=None, **keys)
    assert rc == 0, err
    assert seen["api_key"] == "sk-gw-test" and seen["auth_token"] == ""


# --- per-user access (CCSESSION_ACCESS) -------------------------------------------

# alice starts on Tier 1 with every tier; bob starts on Tier 2 with Tiers 2 and 3.
# Names match the Coder username without regard to case.
ACCESS_BLOCK = TIER_BLOCK + 'export CCSESSION_ACCESS="Alice=tier1a bob=2:tier2,3"\n'


def _access(owner: str, text: str = ACCESS_BLOCK, tmp_path: Path | None = None):
    tenv = models.read_defaults_file(_defaults(tmp_path, text))
    every = models._all_tiers(models.load()[0], tenv)
    return models.user_access(every, tenv, {"CODER_WORKSPACE_OWNER_NAME": owner})


def test_access_entry_sets_start_tier_and_tier_list(tmp_path: Path) -> None:
    alice = _access("alice", tmp_path=tmp_path)
    assert alice["listed"] and alice["start"] == "tier1a"
    assert alice["allowed"] == [
        "tier0",
        "tier1a",
        "tier1b",
        "tier2",
        "tier2b",
        "tier3",
        "tier4",
    ]  # no list = every tier
    bob = _access("bob", tmp_path=tmp_path)
    assert bob["start"] == "tier2" and bob["allowed"] == ["tier2", "tier3"]
    # Not listed, or no owner name: default tier with every tier.
    for owner in ("carol", ""):
        other = _access(owner, tmp_path=tmp_path)
        assert not other["listed"] and other["start"] == ""
        assert other["allowed"] == [
            "tier0",
            "tier1a",
            "tier1b",
            "tier2",
            "tier2b",
            "tier3",
            "tier4",
        ]


# Coder roles (CODER_WORKSPACE_OWNER_ROLES): anyone with a role above member
# starts on Tier 1; dave also has his own entry, which wins over his role.
ROLE_BLOCK = TIER_BLOCK + (
    'export CCSESSION_ACCESS="role:owner=tier1a role:user-admin=tier1a '
    'role:auditor=tier1a:tier1a,tier2 dave=tier3:tier3"\n'
)


def _role_access(owner: str, roles: str, text: str = ROLE_BLOCK, tmp_path=None):
    tenv = models.read_defaults_file(_defaults(tmp_path, text))
    every = models._all_tiers(models.load()[0], tenv)
    env = {"CODER_WORKSPACE_OWNER_NAME": owner, "CODER_WORKSPACE_OWNER_ROLES": roles}
    return models.user_access(every, tenv, env)


def test_role_entry_applies_to_everyone_with_that_role(tmp_path: Path) -> None:
    every = ["tier0", "tier1a", "tier1b", "tier2", "tier2b", "tier3", "tier4"]
    clay = _role_access("clay", "auditor,user-admin", tmp_path=tmp_path)
    # The first matching role entry in the file decides: user-admin before auditor.
    assert clay["listed"] and clay["start"] == "tier1a" and clay["allowed"] == every
    assert clay["via"] == "role:user-admin"
    erin = _role_access(
        "erin", " Auditor ", tmp_path=tmp_path
    )  # case and spaces ignored
    assert erin["start"] == "tier1a" and erin["allowed"] == ["tier1a", "tier2"]
    # A plain member holds no deployment role: default tier, every tier.
    for roles in ("", "organization-member", "template-admin"):
        member = _role_access("frank", roles, tmp_path=tmp_path)
        assert (
            not member["listed"]
            and member["start"] == ""
            and member["allowed"] == every
        )
    # A username entry wins over the owner's roles.
    dave = _role_access("dave", "owner", tmp_path=tmp_path)
    assert (
        dave["start"] == "tier3" and dave["allowed"] == ["tier3"] and dave["via"] == ""
    )
    # Roles without an owner name change nothing.
    assert not _role_access("", "owner", tmp_path=tmp_path)["listed"]


def test_a_broken_role_entry_stops_only_its_holders(tmp_path: Path) -> None:
    text = TIER_BLOCK + 'export CCSESSION_ACCESS="role:auditor=tier9 alice=tier1a"\n'
    with pytest.raises(ValueError, match="tier9 is not a defined tier"):
        _role_access("erin", "auditor", text, tmp_path)
    assert _role_access("alice", "auditor", text, tmp_path)["start"] == "tier1a"
    assert not _role_access("frank", "", text, tmp_path)["listed"]
    # A malformed role entry could be anyone's, so it stops every named owner.
    text = TIER_BLOCK + 'export CCSESSION_ACCESS="role:=tier1a alice=tier1a"\n'
    with pytest.raises(ValueError, match="role:<coder role>="):
        _role_access("frank", "", text, tmp_path)


def test_models_status_names_the_role_that_applied(tmp_path: Path) -> None:
    rc, out, err, _ = _launch(
        tmp_path,
        "--models-status",
        defaults=ROLE_BLOCK,
        CODER_WORKSPACE_OWNER_NAME="clay",
        CODER_WORKSPACE_OWNER_ROLES="auditor,user-admin",
    )
    assert rc == 0, err
    assert (
        "clay starts on tier1a; tiers: tier0, tier1a, tier1b, tier2, tier2b, tier3, tier4 "
        "(CCSESSION_ACCESS, role:user-admin)" in out
    )


def test_only_the_owners_broken_entry_stops_it(tmp_path: Path) -> None:
    for entry, why in (
        ("bob=tier1a:tier2,tier3", "start tier tier1a is not in its tier list"),
        ("bob=tier7", "tier7 is not a defined tier"),
        ("bob=tier2:tier2,tier9", "tier9 is not a defined tier"),
        ("bob=", "unknown tier"),
        ("bob=tier2:tier2,", "unknown tier"),
        ("bob=tier2:", "empty tier list"),
        ("bob=tier2:tier2 BOB=tier1a", "2 entries for bob"),
    ):
        text = TIER_BLOCK + f'export CCSESSION_ACCESS="alice=tier1a {entry}"\n'
        with pytest.raises(ValueError, match=why):
            _access("bob", text, tmp_path)
        assert _access("alice", text, tmp_path)["start"] == "tier1a"


def test_a_stray_piece_of_the_value_stops_every_listed_owner(tmp_path: Path) -> None:
    """A space inside an entry leaves a piece that could be anyone's, so nobody
    with an owner name is treated as not listed (that would open every tier)."""
    for value in ("bob=tier2: tier2,tier3", "bob=tier2 :tier2,tier3", "bob=tier2;"):
        text = TIER_BLOCK + f'export CCSESSION_ACCESS="alice=tier1a {value}"\n'
        for owner in ("bob", "alice", "carol"):
            with pytest.raises(ValueError, match="is not <username>="):
                _access(owner, text, tmp_path)
        assert not _access("", text, tmp_path)["listed"]  # no owner name: unchanged


def test_access_lines_bash_accepts_never_open_every_tier(tmp_path: Path) -> None:
    # An inline comment after the value is read as bash reads it.
    text = TIER_BLOCK + 'export CCSESSION_ACCESS="bob=tier2:tier2,tier3"  # limited\n'
    assert _access("bob", text, tmp_path)["allowed"] == ["tier2", "tier3"]
    text = TIER_BLOCK + "export CCSESSION_ACCESS=bob=tier2:tier2,tier3 # limited\n"
    assert _access("bob", text, tmp_path)["allowed"] == ["tier2", "tier3"]
    # The allowlist's guarded form is read like a plain export.
    guard = '[ -z "${CCSESSION_ACCESS:-}" ] && export CCSESSION_ACCESS='
    text = TIER_BLOCK + guard + '"bob=tier2:tier2"  # limited\n'
    assert _access("bob", text, tmp_path)["allowed"] == ["tier2"]
    assert not _access("bob", TIER_BLOCK + guard + '""\n', tmp_path)["listed"]
    # Without whitespace a `#` is part of the value in bash ("a"#b is a#b), so
    # it is never dropped as a comment: the whole value is refused instead.
    text = (
        TIER_BLOCK + 'export CCSESSION_ACCESS="alice=tier2:tier2"#bob=tier1a:tier1a\n'
    )
    for owner in ("alice", "bob", "carol"):
        with pytest.raises(ValueError, match="is not <username>="):
            _access(owner, text, tmp_path)
    # A value this parser does not evaluate stops the launch.
    text = (
        TIER_BLOCK + 'export CCSESSION_ACCESS="${CCSESSION_ACCESS:-bob=tier2:tier2}"\n'
    )
    with pytest.raises(ValueError, match="is not <username>="):
        _access("carol", text, tmp_path)
    # The name on any other line (a second assignment, or one bash would read
    # in another way) stops every launch with an owner name, before or after
    # the valid line.
    valid = 'export CCSESSION_ACCESS="bob=tier2:tier2"\n'
    for line in (
        guard + '""',  # bash keeps the earlier value; never guess
        'export CCSESSION_ACCESS=""',
        'export CCSESSION_ACCESS+=" carol=tier3:tier3"',
        'export CCSESSION_DEFAULT_TIER=tier2 CCSESSION_ACCESS="carol=tier3:tier3"',
        'export "CCSESSION_ACCESS=carol=tier3"',
        "eval 'export CCSESSION_ACCESS=carol=tier3'",
        "readonly CCSESSION_ACCESS",
        'export AIDEV_NOTE="see CCSESSION_ACCESS for tiers"',
        # Comments count too: telling a real one from a quoted # or a string
        # that spans lines needs a shell parser, and bash sets
        # CCSESSION_ACCESS on the first four of these.
        'export FOO="a\\" #" CCSESSION_ACCESS="carol=tier3:tier3"',
        'export FOO="a\\" # note\n# " CCSESSION_ACCESS="carol=tier3:tier3"',
        '\r#; export CCSESSION_ACCESS="carol=tier3:tier3"',
        "\x0b#; export CCSESSION_ACCESS=carol=tier3",
        "export kimi=kimi-k3  # per-user tiers: see CCSESSION_ACCESS above",
        '# export CCSESSION_ACCESS="carol=tier3:tier3"',
        "   # CCSESSION_ACCESS lists per-user tiers",
        # Bash joins these pieces into the same name.
        '\r#; export CCSESSION_""ACCESS="carol=tier3:tier3"',
        "export CCSESSION_ACCES\\S=carol=tier3",
        "export CCSESSION_$'ACCESS'=carol=tier3",
        'export FOO="a\\" #\n# " CCSESSION_${NOPE}ACCESS="carol=tier3:tier3"',
        "\r#; export CCSESSION_${NOPE}ACCESS=carol=tier3",
        "export CCSESSION_${NOPE:-}ACCESS=carol=tier3",
        "export CCSESSION_${NOPE-}ACCESS=carol=tier3",
        'export CCSESSION_$NOPE""ACCESS=carol=tier3',
    ):
        for text in (valid + line + "\n", line + "\n" + valid):
            for owner in ("bob", "carol"):
                with pytest.raises(ValueError, match="must be set by one line"):
                    _access(owner, TIER_BLOCK + text, tmp_path)
            assert not _access("", TIER_BLOCK + text, tmp_path)["listed"]
    # Other variables whose names only start with it, and odd characters in a
    # comment that does not name it, are ignored.
    for line in (
        "# per-user tiers\r\x0c  see above",
        "export CCSESSION_ACCESS_NOTE=x",
    ):
        text = TIER_BLOCK + valid + line + "\n"
        assert _access("bob", text, tmp_path)["allowed"] == ["tier2"]
        assert not _access("carol", text, tmp_path)["listed"]


def test_a_nul_byte_in_the_name_is_dropped_as_bash_drops_it(tmp_path: Path) -> None:
    path = _defaults(tmp_path, TIER_BLOCK)
    path.write_bytes(
        path.read_bytes() + b'export CCSESSION_\x00ACCESS="bob=tier2:tier2"\n'
    )
    tenv = models.read_defaults_file(path)
    assert tenv["CCSESSION_ACCESS"] == "bob=tier2:tier2"


def test_a_byte_that_is_not_utf8_keeps_the_limits(tmp_path: Path) -> None:
    path = _defaults(tmp_path, ACCESS_BLOCK)
    path.write_bytes(b"# caf\xe9\n" + path.read_bytes())
    tenv = models.read_defaults_file(path)
    assert tenv["CCSESSION_ACCESS"] == "Alice=tier1a bob=2:tier2,3"
    assert models.tier_mode(env={}, tenv=tenv)


def test_owner_unknown_with_access_set_says_so(tmp_path: Path) -> None:
    # Every launch path: default tier, --tier and --model.
    for args in (
        ("work",),
        ("work", "--tier", "tier0"),
        ("work", "--model", "grok-4.7"),
    ):
        rc, _, err, seen = _launch(tmp_path, *args, defaults=ACCESS_BLOCK)
        assert rc == 0 and seen is not None, err
        assert err.count("workspace owner unknown") == 1, args
    rc, _, err, _ = _launch(
        tmp_path, "work", defaults=ACCESS_BLOCK, CODER_WORKSPACE_OWNER_NAME="carol"
    )
    assert rc == 0 and "owner unknown" not in err


def test_access_in_the_shell_env_when_there_is_no_file(monkeypatch) -> None:
    """Without the workspace env file the settings come from the environment."""
    for line in ACCESS_BLOCK.splitlines():
        m = models._ENV_LINE.match(line)
        if m and models._ENV_NAME.match(m.group(1)):
            monkeypatch.setenv(m.group(1), m.group(2).strip("\"'"))
    monkeypatch.setenv("CODER_WORKSPACE_OWNER_NAME", "bob")
    assert list(models.resolve_tiers()) == ["tier2", "tier3"]


def test_listed_user_starts_on_their_tier(tmp_path: Path) -> None:
    rc, out, err, seen = _launch(
        tmp_path, "work", defaults=ACCESS_BLOCK, CODER_WORKSPACE_OWNER_NAME="alice"
    )
    assert rc == 0, err
    assert _model_arg(seen) == "claude-gw-tier1a[1m]" and seen["context"] == "850000"
    rc, _, err, seen = _launch(
        tmp_path, "--shim", defaults=ACCESS_BLOCK, CODER_WORKSPACE_OWNER_NAME="alice"
    )  # the untagged session the terminal starts on Enter
    assert rc == 0 and _model_arg(seen) == "claude-gw-tier1a[1m]", err
    rc, _, err, seen = _launch(
        tmp_path,
        "work",
        "--tier",
        "tier0",
        defaults=ACCESS_BLOCK,
        CODER_WORKSPACE_OWNER_NAME="alice",
    )
    assert rc == 0 and _model_arg(seen) == "claude-gw-tier0[1m]", err


def test_unlisted_user_starts_on_the_default_tier_with_every_tier(
    tmp_path: Path,
) -> None:
    for owner in ("carol", ""):
        rc, _, err, seen = _launch(
            tmp_path, "work", defaults=ACCESS_BLOCK, CODER_WORKSPACE_OWNER_NAME=owner
        )
        assert rc == 0 and _model_arg(seen) == "claude-gw-tier2[1m]", err
        assert _compact(seen, "claude-gw-tier0") == 850000
        rc, _, err, seen = _launch(
            tmp_path,
            "work",
            "--tier",
            "tier0",
            defaults=ACCESS_BLOCK,
            CODER_WORKSPACE_OWNER_NAME=owner,
        )
        assert rc == 0 and _model_arg(seen) == "claude-gw-tier0[1m]", err


def test_limited_user_gets_only_their_tiers(tmp_path: Path) -> None:
    bob = {"defaults": ACCESS_BLOCK, "CODER_WORKSPACE_OWNER_NAME": "bob"}
    rc, _, err, seen = _launch(tmp_path, "work", **bob)
    assert rc == 0 and _model_arg(seen) == "claude-gw-tier2[1m]", err
    # Window settings name only bob's tiers and their models.
    keys = json.loads(seen["settings"])["modelSettings"]
    assert "claude-gw-tier3" in keys and "claude-gw-tier1a" not in keys
    assert "claude-opus-5-6" not in keys
    rc, _, err, seen = _launch(tmp_path, "work", "--tier", "tier1a", **bob)
    assert rc == 2 and seen is None
    assert "tier1a is not available to bob (available: tier2, tier3)" in err
    rc, _, err, seen = _launch(tmp_path, "work", "--model", "claude-opus-5-6", **bob)
    assert rc == 2 and seen is None
    assert "claude-opus-5-6 is not in a tier available to bob" in err
    rc, _, err, seen = _launch(tmp_path, "work", "--model", "brand-new-model", **bob)
    assert rc == 2 and seen is None
    for model in ("grok-4.7", "claude-gw-glm-5.3[1m]"):
        rc, _, err, seen = _launch(tmp_path, "work", "--model", model, **bob)
        assert rc == 0, err
    # Terra is in Tier 2b only; bob has no Tier 2b (members get it with Coder release B).
    rc, _, err, seen = _launch(
        tmp_path, "work", "--model", "claude-gw-gpt-6.1-terra[1m]", **bob
    )
    assert rc == 2 and seen is None
    assert "gpt-6.1-terra is not in a tier available to bob" in err


def test_limited_user_may_name_a_suffixed_picker_id(tmp_path: Path) -> None:
    """Two allowed models whose names sanitize alike: the shim shows the second
    as -2, and --model accepts that id too (PR #310 review)."""
    # Tier 2 (bob's) gets grok-4.7 and grok/4.7: both sanitize to claude-gw-grok-4.7.
    text = ACCESS_BLOCK.replace("export T2Model04=glm-5.3", "export T2Model04=grok/4.7")
    bob = {"defaults": text, "CODER_WORKSPACE_OWNER_NAME": "bob"}
    # Each id gets its own model's window (grok-4.7: 500000, grok/4.7: 1000000).
    for model, window in (
        ("claude-gw-grok-4.7", "500000"),
        ("claude-gw-grok-4.7-2", "1000000"),
        ("grok/4.7", "1000000"),
    ):
        rc, _, err, seen = _launch(tmp_path, "work", "--model", model, **bob)
        assert rc == 0, (model, err)
        assert seen["context"] == window, (model, seen["context"])
    rc, _, err, _ = _launch(tmp_path, "work", "--model", "claude-gw-grok-4.7-3", **bob)
    assert rc == 2 and "not in a tier available to bob" in err


def test_broken_entry_stops_the_launch_with_the_reason(tmp_path: Path) -> None:
    text = TIER_BLOCK + 'export CCSESSION_ACCESS="bob=tier1a:tier2,tier3"\n'
    for args in (
        ("work",),
        ("work", "--tier", "tier2"),
        ("work", "--model", "grok-4.7"),
    ):
        rc, _, err, seen = _launch(
            tmp_path, *args, defaults=text, CODER_WORKSPACE_OWNER_NAME="bob"
        )
        assert rc == 2 and seen is None, args
        assert "start tier tier1a is not in its tier list" in err


def test_help_lists_only_the_owners_tiers(tmp_path: Path) -> None:
    rc, out, err, _ = _launch(
        tmp_path, "--help", defaults=ACCESS_BLOCK, CODER_WORKSPACE_OWNER_NAME="bob"
    )
    assert rc == 0, err
    assert "* ccsession --tier tier2" in out and "  ccsession --tier tier3" in out
    assert "--tier tier0" not in out and "--tier tier1a" not in out
    rc, out, _, _ = _launch(
        tmp_path, "--help", defaults=ACCESS_BLOCK, CODER_WORKSPACE_OWNER_NAME="alice"
    )
    assert "* ccsession --tier tier1a" in out and "  ccsession --tier tier0" in out


def test_models_status_reports_the_owners_access(tmp_path: Path) -> None:
    rc, out, err, _ = _launch(
        tmp_path,
        "--models-status",
        defaults=ACCESS_BLOCK,
        CODER_WORKSPACE_OWNER_NAME="bob",
    )
    assert rc == 0, err
    assert "bob starts on tier2; tiers: tier2, tier3 (CCSESSION_ACCESS)" in out
    rc, out, _, _ = _launch(tmp_path, "--models-status", defaults=ACCESS_BLOCK)
    assert "owner unknown" in out and "every tier" in out


def test_shim_applies_the_owners_role(shim, tmp_path) -> None:
    _, start, _ = shim
    base = start(
        ROLE_BLOCK,
        CODER_WORKSPACE_OWNER_NAME="erin",
        CODER_WORKSPACE_OWNER_ROLES="auditor",
        CCSESSION_SHOW_ALL_MODELS="1",
    )
    ids = [
        m["id"]
        for m in json.loads(
            urllib.request.urlopen(f"{base}/v1/models", timeout=5).read()
        )["data"]
    ]
    assert ids[:2] == ["claude-gw-tier1a[1m]", "claude-gw-tier2[1m]"]
    assert "claude-gw-tier0[1m]" not in ids and "claude-gw-tier3[1m]" not in ids
    status, body = _ask(base, "claude-gw-tier3")
    assert status == 400 and b"tier3 is not available to erin" in body


def test_owner_roles_are_part_of_the_shim_settings() -> None:
    """Two owners with different roles must not share one shim."""
    one = models.settings_digest({"CODER_WORKSPACE_OWNER_ROLES": "auditor"}, {})
    two = models.settings_digest({"CODER_WORKSPACE_OWNER_ROLES": ""}, {})
    assert one != two


# The workspace rules: anyone above member starts on Tier 1a with every tier and
# each model listed; everyone else starts on Tier 2 with Tiers 2-4 only.
MODEL_ORDER = (
    "claude-fable-5-1 claude-opus-5-6 claude-sonnet-5-6 claude-haiku-5-5 gpt-6.3-astra gpt-6.1-sol "
    "gpt-6.1-terra gpt-6-luna muse-wonder-full-1.0 muse-wonder-1.0 muse-spark-1.3 "
    "muse-ember-1.1 glm-5.3 grok-4.7 Qwen3.8-max"
)
RULES_BLOCK = TIER_BLOCK + (
    'export CCSESSION_ACCESS=""\n'
    'export CCSESSION_TIER_RULES="role:owner=tier1a+models role:user-admin=tier1a+models '
    "role:template-admin=tier1a+models role:auditor=tier1a+models "
    '*=tier2:tier2,tier3,tier4"\n'
    f'export CCSESSION_MODEL_ORDER="{MODEL_ORDER}"\n'
)
EVERY_TIER = ["tier0", "tier1a", "tier1b", "tier2", "tier2b", "tier3", "tier4"]


def test_tier_rules_give_roles_every_tier_and_members_tiers_2_to_4(tmp_path) -> None:
    clay = _role_access("clay", "auditor,user-admin", RULES_BLOCK, tmp_path)
    assert clay["start"] == "tier1a" and clay["allowed"] == EVERY_TIER
    assert clay["models"] and clay["via"] == "role:user-admin"
    assert clay["setting"] == "CCSESSION_TIER_RULES"
    ryan = _role_access("ryan", "owner", RULES_BLOCK, tmp_path)
    assert ryan["start"] == "tier1a" and ryan["models"]
    for roles in ("", "member", "organization-member"):
        member = _role_access("bruno", roles, RULES_BLOCK, tmp_path)
        assert member["listed"] and member["via"] == "*"
        assert member["start"] == "tier2" and not member["models"]
        assert member["allowed"] == ["tier2", "tier3", "tier4"]
    # A terminal that does not know its owner gets the * entry, never more.
    unknown = _role_access("", "", RULES_BLOCK, tmp_path)
    assert unknown["allowed"] == ["tier2", "tier3", "tier4"] and not unknown["models"]


def test_tier_rules_replace_the_old_access_line(tmp_path) -> None:
    """CCSESSION_ACCESS stays for older ccsession; when CCSESSION_TIER_RULES is
    present, it alone decides (a username entry there still wins over roles)."""
    text = TIER_BLOCK + (
        'export CCSESSION_ACCESS="bruno=tier0"\n'
        'export CCSESSION_TIER_RULES="bruno=tier1b:tier1b *=tier2:tier2,tier3,tier4"\n'
    )
    bruno = _role_access("bruno", "", text, tmp_path)
    assert bruno["start"] == "tier1b" and bruno["allowed"] == ["tier1b"]
    assert bruno["via"] == "" and not bruno["models"]
    old = TIER_BLOCK + 'export CCSESSION_ACCESS="bruno=tier0"\n'
    assert _role_access("bruno", "", old, tmp_path)["start"] == "tier0"


def test_tier_rules_line_follows_the_one_line_rule(tmp_path) -> None:
    for extra in (
        'export CCSESSION_TIER_RULES="*=tier2"\nexport CCSESSION_TIER_RULES="*=tier0"\n',
        'export CCSESSION_TIER_RULES="*=tier2"  # see CCSESSION_TIER_RULES\n'
        "# CCSESSION_TIER_RULES is set above\n",
        'CCSESSION_TIER_RULES+=" *=tier0"\n',
    ):
        # A terminal that does not know its owner stops too: the rules' * entry
        # was meant to limit it (PR #318 review).
        for owner in ("bruno", ""):
            with pytest.raises(
                ValueError, match="CCSESSION_TIER_RULES must be set by one line"
            ):
                _role_access(owner, "", TIER_BLOCK + extra, tmp_path)
    for value in ("*=tier2 *=tier3", "*=tier2+models+models", "role:=tier2"):
        text = TIER_BLOCK + f'export CCSESSION_TIER_RULES="{value}"\n'
        with pytest.raises(ValueError):
            _role_access("bruno", "", text, tmp_path)


def test_older_ccsession_ignores_the_rules_line(tmp_path) -> None:
    """Older copies treat any CCSESSION_..ACCESS name as their access line; the
    rules setting must not look like one to them."""
    for line in RULES_BLOCK.splitlines():
        if "CCSESSION_TIER_RULES" in line or "CCSESSION_MODEL_ORDER" in line:
            assert not models._names_access(re.sub(r"[\"'\\]", "", line)), line


def test_member_launches_on_tier2_and_cannot_pick_tier1a(tmp_path) -> None:
    rc, out, err, seen = _launch(
        tmp_path, "work", defaults=RULES_BLOCK, CODER_WORKSPACE_OWNER_NAME="bruno"
    )
    assert rc == 0, err
    assert _model_arg(seen) == "claude-gw-tier2[1m]" and seen["context"] == "500000"
    rc, _, err, seen = _launch(
        tmp_path,
        "work",
        "--tier",
        "1a",
        defaults=RULES_BLOCK,
        CODER_WORKSPACE_OWNER_NAME="bruno",
    )
    assert rc == 2 and seen is None
    assert "tier1a is not available to bruno (available: tier2, tier3, tier4)" in err


def test_role_holder_launches_on_tier1a_and_named_models_take_env_windows(
    tmp_path,
) -> None:
    env = {
        "CODER_WORKSPACE_OWNER_NAME": "clay",
        "CODER_WORKSPACE_OWNER_ROLES": "auditor,user-admin",
    }
    text = RULES_BLOCK
    rc, _, err, seen = _launch(tmp_path, "work", defaults=text, **env)
    assert rc == 0, err
    assert _model_arg(seen) == "claude-gw-tier1a[1m]" and seen["context"] == "850000"
    for model, window in (("grok-4.7", "500000"), ("gpt-6.1-terra", "850000")):
        rc, _, err, seen = _launch(
            tmp_path, "work", "--model", model, defaults=text, **env
        )
        assert rc == 0, err
        assert seen["context"] == window and _compact(seen, model) == int(window)


def test_shim_lists_each_model_by_provider_for_role_holders(shim) -> None:
    _, start, _ = shim
    base = start(
        RULES_BLOCK,
        CODER_WORKSPACE_OWNER_NAME="clay",
        CODER_WORKSPACE_OWNER_ROLES="auditor,user-admin",
    )
    listing = json.loads(urllib.request.urlopen(f"{base}/v1/models", timeout=5).read())[
        "data"
    ]
    ids = [m["id"] for m in listing]
    assert ids[:7] == TIER_IDS
    assert [m["display_name"] for m in listing[7:]] == [
        "Claude Fable 5.1",
        "Claude Opus 5.6",
        "Claude Sonnet 5.6",
        "Claude Haiku 5.5",
        "GPT 6.3 Astra",
        "GPT 6.1 Sol",
        "GPT 6.1 Terra",
        "GPT 6 Luna",
        "Muse Wonder Full 1.0",
        "Muse Wonder 1.0",
        "Muse Spark 1.3",
        "Muse Ember 1.1",
        "GLM 5.3",
        "Grok 4.7",
        "Qwen3.8 Max",  # Retired override; synthetic old-ID env uses pretty().
    ]
    assert listing[3]["display_name"].startswith("Tier 2: ")
    assert _ask(base, "claude-gw-tier1a")[0] == 200


def test_shim_gives_members_tiers_2_to_4_and_no_models(shim) -> None:
    _, start, _ = shim
    base = start(RULES_BLOCK, CODER_WORKSPACE_OWNER_NAME="bruno")
    ids = [
        m["id"]
        for m in json.loads(
            urllib.request.urlopen(f"{base}/v1/models", timeout=5).read()
        )["data"]
    ]
    assert ids == ["claude-gw-tier2[1m]", "claude-gw-tier3[1m]", "claude-gw-tier4[1m]"]
    status, body = _ask(base, "claude-gw-tier1a")
    assert status == 400 and b"tier1a is not available to bruno" in body


# Issue 932: the role limit is for the person's own choices. Claude Code sets
# x-claude-code-agent-id on every request an agent makes (and on no other), so
# the shim serves such a request from any defined tier.
AGENT = {"x-claude-code-agent-id": "a1b2c3d4e5f60718"}
AGENT_AUDIT = "agent request (x-claude-code-agent-id); role limit not applied"


def _model_ids(base: str) -> list[str]:
    listing = json.loads(urllib.request.urlopen(f"{base}/v1/models", timeout=5).read())
    return [m["id"] for m in listing["data"]]


def test_agent_request_is_served_from_a_tier_outside_the_role(shim) -> None:
    gateway, start, log = shim
    base = start(RULES_BLOCK, CODER_WORKSPACE_OWNER_NAME="bruno")
    # The person's own request, with no marker, an empty one or a blank one,
    # keeps the limit and never reaches the gateway.
    for headers in (
        None,
        {"x-claude-code-agent-id": ""},
        {"x-claude-code-agent-id": " "},
    ):
        status, body = _ask(base, "claude-gw-tier1a", headers=headers)
        assert status == 400 and b"tier1a is not available to bruno" in body
    assert gateway.models_called() == []
    assert AGENT_AUDIT not in log.read_text()
    # The same request made for an agent is served by tier 1a's first model.
    assert _ask(base, "claude-gw-tier1a", headers=AGENT)[0] == 200
    assert gateway.models_called() == ["claude-opus-5-6"]
    assert log.read_text().count(AGENT_AUDIT) == 1
    # An agent request inside the role is served as before and writes no line.
    assert _ask(base, "claude-gw-tier3", headers=AGENT)[0] == 200
    assert gateway.models_called()[-1] == "Qwen3.8-max"  # GLM is tried last
    assert log.read_text().count(AGENT_AUDIT) == 1
    # The picker and the health report are not widened by agent traffic.
    assert _model_ids(base) == [
        "claude-gw-tier2[1m]",
        "claude-gw-tier3[1m]",
        "claude-gw-tier4[1m]",
    ]
    health = json.loads(
        urllib.request.urlopen(f"{base}/__ccsession_shim", timeout=5).read()
    )
    assert list(health["tiers"]) == ["tier2", "tier3", "tier4"]


def test_agent_request_for_a_named_model_outside_the_role_uses_its_tier(shim) -> None:
    gateway, start, _ = shim
    base = start(RULES_BLOCK, CODER_WORKSPACE_OWNER_NAME="bruno")
    # claude-opus-5-6 is the first model of tier 1a and no Member tier lists it.
    # Its gateway answer is a switch error: only a request routed through tier
    # 1a's list moves on to the next model, so this tells the two paths apart.
    gateway.script["claude-opus-5-6"] = [COOLING]
    # The person's own request is forwarded unchanged: the 429 comes back.
    status, body = _ask(base, "claude-opus-5-6")
    assert status == 429 and b"cooling down" in body
    assert gateway.models_called() == ["claude-opus-5-6"]
    # The same request made for an agent fails over inside tier 1a's list.
    assert _ask(base, "claude-opus-5-6", headers=AGENT)[0] == 200
    assert gateway.models_called()[1:] == ["claude-opus-5-6", "claude-sonnet-5-6"]


@pytest.mark.parametrize("headers", [None, AGENT], ids=["person", "agent"])
def test_model_in_an_allowed_tier_keeps_its_in_role_failover(shim, headers) -> None:
    gateway, start, log = shim
    base = start(RULES_BLOCK, CODER_WORKSPACE_OWNER_NAME="bruno")
    # gpt-6.1-sol is in tier 2 (a Member tier, position 5) and in tier 1b (not a
    # Member tier, position 1). Tier 1b would win a search over every tier, so
    # the failover model tells the routes apart: tier 2's next model is
    # muse-spark-1.3, tier 1b's is claude-sonnet-5-6. An agent request must
    # stay in the role when an allowed tier lists the model, as the person's own
    # request does.
    gateway.script["gpt-6.1-sol"] = [COOLING]
    assert _ask(base, "gpt-6.1-sol", headers=headers)[0] == 200
    assert gateway.models_called() == ["gpt-6.1-sol", "muse-spark-1.3"]
    assert AGENT_AUDIT not in log.read_text()


def test_agent_request_with_a_broken_owner_entry_gets_the_same_400(shim) -> None:
    gateway, start, _ = shim
    base = start(
        TIER_BLOCK + 'export CCSESSION_ACCESS="bob=tier7"\n',
        CODER_WORKSPACE_OWNER_NAME="bob",
    )
    status, body = _ask(base, "claude-gw-tier2", headers=AGENT)
    assert status == 400 and b"tier7 is not a defined tier" in body
    assert gateway.models_called() == []


def test_shim_offers_and_routes_only_the_owners_tiers(shim, tmp_path) -> None:
    gateway, start, _ = shim
    base = start(
        ACCESS_BLOCK, CODER_WORKSPACE_OWNER_NAME="bob", CCSESSION_SHOW_ALL_MODELS="1"
    )
    ids = [
        m["id"]
        for m in json.loads(
            urllib.request.urlopen(f"{base}/v1/models", timeout=5).read()
        )["data"]
    ]
    assert ids[:2] == ["claude-gw-tier2[1m]", "claude-gw-tier3[1m]"]
    assert "claude-gw-tier1a[1m]" not in ids and "claude-opus-5-6[1m]" not in ids
    status, body = _ask(base, "claude-gw-tier1a")
    assert status == 400 and b"tier1a is not available to bob" in body
    assert _ask(base, "claude-gw-tier3")[0] == 200
    # Tier 3 lists GLM 5.3 first, and GLM is tried last.
    assert gateway.models_called() == ["Qwen3.8-max"]
    # A changed entry applies to the running shim on the next request.
    _defaults(tmp_path, ACCESS_BLOCK.replace("bob=2:tier2,3", "bob=1a:1a,2"))
    assert _ask(base, "claude-gw-tier1a")[0] == 200
    status, body = _ask(base, "claude-gw-tier3")
    assert status == 400 and b"tier3 is not available to bob" in body


def test_shim_refuses_tiers_while_the_owners_entry_is_broken(shim) -> None:
    gateway, start, _ = shim
    base = start(
        TIER_BLOCK + 'export CCSESSION_ACCESS="bob=tier7"\n',
        CODER_WORKSPACE_OWNER_NAME="bob",
    )
    status, body = _ask(base, "claude-gw-tier2")
    assert status == 400 and b"tier7 is not a defined tier" in body
    assert gateway.models_called() == []


def test_each_owner_gets_its_own_shim(tmp_path: Path) -> None:
    env = {"CCSESSION_SHOW_ALL_MODELS": ""}
    ports = {
        models.shim_port(4010, {**env, "CODER_WORKSPACE_OWNER_NAME": owner}, {"x": "1"})
        for owner in ("alice", "bob")
    }
    assert len(ports) == 2


ALIAS_VARIABLES = (
    "ANTHROPIC_DEFAULT_OPUS_MODEL",
    "ANTHROPIC_DEFAULT_SONNET_MODEL",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL",
)


def test_tier_launch_exports_the_alias_variables(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The harness copies os.environ and the workspace exports these three
    # variables, so remove them first: only the launcher may set them here.
    for name in ALIAS_VARIABLES:
        monkeypatch.delenv(name, raising=False)
    rc, out, err, seen = _launch(tmp_path, "work")
    assert rc == 0, err
    assert (seen["opus_model"], seen["sonnet_model"], seen["haiku_model"]) == (
        "claude-gw-tier1a[1m]",
        "claude-gw-tier1b[1m]",
        "claude-gw-tier2[1m]",
    )
    for alias, window in zip(_seen_aliases(seen), (850000, 850000, 500000)):
        assert _compact(seen, alias.removesuffix("[1m]")) == window


def test_non_tier_launch_leaves_the_alias_variables_unset(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    for name in ALIAS_VARIABLES:
        monkeypatch.delenv(name, raising=False)
    rc, out, err, seen = _launch(tmp_path, "work", defaults=None)
    assert rc == 0, err
    assert (seen["opus_model"], seen["sonnet_model"], seen["haiku_model"]) == (
        "",
        "",
        "",
    )


def _seen_aliases(seen) -> tuple:
    return (seen["opus_model"], seen["sonnet_model"], seen["haiku_model"])


def test_limited_owner_gets_only_the_haiku_alias_variable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # bob may use tier2 and tier3 only (ACCESS_BLOCK), so tier1a and tier1b are
    # not his: the opus and sonnet variables are not exported.
    for name in ALIAS_VARIABLES:
        monkeypatch.delenv(name, raising=False)
    rc, out, err, seen = _launch(
        tmp_path, "work", defaults=ACCESS_BLOCK, CODER_WORKSPACE_OWNER_NAME="bob"
    )
    assert rc == 0, err
    assert _seen_aliases(seen) == ("", "", "claude-gw-tier2[1m]")


def test_limited_owner_keeps_inherited_alias_values(tmp_path: Path) -> None:
    # A variable for a tier the owner may not use stays exactly as inherited;
    # the one for a tier the owner may use is set.
    rc, out, err, seen = _launch(
        tmp_path,
        "work",
        defaults=ACCESS_BLOCK,
        CODER_WORKSPACE_OWNER_NAME="bob",
        ANTHROPIC_DEFAULT_OPUS_MODEL="inherited-opus",
        ANTHROPIC_DEFAULT_SONNET_MODEL="inherited-sonnet",
        ANTHROPIC_DEFAULT_HAIKU_MODEL="inherited-haiku",
    )
    assert rc == 0, err
    assert _seen_aliases(seen) == (
        "inherited-opus",
        "inherited-sonnet",
        "claude-gw-tier2[1m]",
    )


def test_workspace_without_tier1a_and_tier1b_exports_only_its_tiers(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A newer cached model list without tier1a and tier1b (models.load() takes
    # the newest copy): the workspace has no such tiers, so for any owner only
    # the haiku variable is exported.
    data = json.loads((SKILL_DIR / "ccsession-models.json").read_text())
    for tier in ("tier1a", "tier1b"):
        del data["tiers"][tier]
    data["version"] = "2099-01-01.1"
    cache = Path(os.environ["XDG_CACHE_HOME"]) / "ccsession"
    cache.mkdir(parents=True, exist_ok=True)
    (cache / "models.json").write_text(json.dumps(data))
    loaded, source = models.load()
    assert source == "downloaded" and "tier1a" not in loaded["tiers"]

    # Inherited values unset ...
    for name in ALIAS_VARIABLES:
        monkeypatch.delenv(name, raising=False)
    unset_dir = tmp_path / "unset"
    unset_dir.mkdir()
    rc, out, err, seen = _launch(unset_dir, "work")
    assert rc == 0, err
    assert _seen_aliases(seen) == ("", "", "claude-gw-tier2[1m]")

    # ... and inherited values already set.
    set_dir = tmp_path / "set"
    set_dir.mkdir()
    rc, out, err, seen = _launch(
        set_dir,
        "work",
        ANTHROPIC_DEFAULT_OPUS_MODEL="inherited-opus",
        ANTHROPIC_DEFAULT_SONNET_MODEL="inherited-sonnet",
    )
    assert rc == 0, err
    assert _seen_aliases(seen) == (
        "inherited-opus",
        "inherited-sonnet",
        "claude-gw-tier2[1m]",
    )


# --- the workspace default model (ANTHROPIC_MODEL, issue 395) -------------------


def test_anthropic_model_is_the_default_when_in_an_allowed_tier(
    tmp_path: Path,
) -> None:
    rc, out, err, seen = _launch(tmp_path, "work", ANTHROPIC_MODEL="gpt-6.1-sol")
    assert rc == 0, err
    # Same launch as typing --model gpt-6.1-sol: its own window, in the picker.
    assert _model_arg(seen) == "gpt-6.1-sol"
    assert seen["context"] == "850000" and _compact(seen, "gpt-6.1-sol") == 850000
    assert seen["custom"] == "gpt-6.1-sol"
    assert "model gpt-6.1-sol" in err
    # A [1m] suffix on the variable is accepted as the same model.
    rc, _, err, seen = _launch(tmp_path, "work", ANTHROPIC_MODEL="gpt-6.1-sol[1m]")
    assert rc == 0, err
    assert seen["context"] == "850000" and "gpt-6.1-sol" in _model_arg(seen)


def test_model_and_tier_flags_win_over_anthropic_model(tmp_path: Path) -> None:
    rc, _, err, seen = _launch(
        tmp_path, "work", "--tier", "tier0", ANTHROPIC_MODEL="gpt-6.1-sol"
    )
    assert rc == 0, err
    assert _model_arg(seen) == "claude-gw-tier0[1m]"
    rc, _, err, seen = _launch(
        tmp_path, "work", "--model", "gpt-6.3-astra", ANTHROPIC_MODEL="gpt-6.1-sol"
    )
    assert rc == 0, err
    assert _model_arg(seen) == "gpt-6.3-astra"


@pytest.mark.parametrize(
    "value",
    ["", "brand-new-model", "grok-4.6[1m]", "bad name!", "tier1b"],
)
def test_anthropic_model_not_in_a_tier_keeps_the_tier_default(
    tmp_path: Path, value: str
) -> None:
    rc, _, err, seen = _launch(tmp_path, "work", ANTHROPIC_MODEL=value)
    assert rc == 0, err
    assert _model_arg(seen) == "claude-gw-tier2[1m]"
    assert seen["context"] == "500000"
    assert "not in any tier" not in err and "invalid model" not in err


def test_anthropic_model_from_a_tier_the_user_may_not_use_is_ignored(
    tmp_path: Path,
) -> None:
    # bob may use only tiers 2 and 3; gpt-6.3-astra is a tier 0 model.
    rc, _, err, seen = _launch(
        tmp_path,
        "work",
        defaults=ACCESS_BLOCK,
        ANTHROPIC_MODEL="gpt-6.3-astra",
        CODER_WORKSPACE_OWNER_NAME="bob",
    )
    assert rc == 0, err
    assert _model_arg(seen) == "claude-gw-tier2[1m]"
    assert "not in a tier available" not in err
    # alice has every tier, so the same variable is honored for her.
    rc, _, err, seen = _launch(
        tmp_path,
        "work",
        defaults=ACCESS_BLOCK,
        ANTHROPIC_MODEL="gpt-6.3-astra",
        CODER_WORKSPACE_OWNER_NAME="alice",
    )
    assert rc == 0, err
    assert _model_arg(seen) == "gpt-6.3-astra"


def test_anthropic_model_is_ignored_outside_tier_mode(tmp_path: Path) -> None:
    rc, _, err, seen = _launch(
        tmp_path, "work", defaults=None, ANTHROPIC_MODEL="gpt-6.1-sol"
    )
    assert rc == 0, err
    assert "--model" not in seen["argv"]


def test_in_my_tiers_command_is_silent_and_exit_coded(tmp_path: Path) -> None:
    env = _launch_env(tmp_path)

    def run(model: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SKILL_DIR / "models.py"), "in-my-tiers", model],
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )

    for model, code in (
        ("gpt-6.1-sol", 0),
        ("gpt-6.1-sol[1m]", 0),
        ("nope", 1),
        ("", 1),
    ):
        proc = run(model)
        assert proc.returncode == code, (model, proc.stderr)
        assert proc.stdout == "" and proc.stderr == ""


# --- issue 392: retry-then-switch, named fallback, kept logs --------------------


@pytest.mark.parametrize("status", [408, 429, 500, 502, 503, 504])
def test_server_failures_retry_twice_then_switch(shim, status) -> None:
    gateway, start, log = shim
    base = start()
    reply = (status, SERVER_ERROR[1])
    gateway.script["muse-spark-1.3"] = [reply]
    for _ in range(2):
        assert _ask(base, "claude-gw-tier2") == reply
    code, body = _ask(base, "claude-gw-tier2")
    assert code == 200 and b"grok-4.7" in body
    assert gateway.models_called() == ["muse-spark-1.3"] * 3 + ["grok-4.7"]
    _ask(base, "claude-gw-tier2")
    assert gateway.models_called()[-1] == "grok-4.7"
    text = log.read_text()
    assert "kind=server count=1" in text and "kind=server count=3" in text
    assert "park_seconds=300" in text and "Internal server error" in text


def test_success_resets_consecutive_failures(shim) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [
        SERVER_ERROR,
        SERVER_ERROR,
        None,
        SERVER_ERROR,
        SERVER_ERROR,
        SERVER_ERROR,
    ]
    assert [_ask(base, "claude-gw-tier2")[0] for _ in range(6)] == [
        500,
        500,
        200,
        500,
        500,
        200,
    ]
    assert gateway.models_called() == ["muse-spark-1.3"] * 6 + ["grok-4.7"]


@pytest.mark.parametrize("fault", [TOO_LONG, (400, b"malformed"), (413, b"too large")])
def test_request_faults_never_count_or_reset_server_failures(shim, fault) -> None:
    gateway, start, log = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [
        SERVER_ERROR,
        fault,
        fault,
        fault,
        SERVER_ERROR,
        SERVER_ERROR,
    ]
    assert _ask(base, "claude-gw-tier2") == SERVER_ERROR
    for _ in range(3):
        assert _ask(base, "claude-gw-tier2") == fault
    assert _ask(base, "claude-gw-tier2") == SERVER_ERROR
    assert _ask(base, "claude-gw-tier2")[0] == 200
    assert "kind=request count=1" in log.read_text()


def test_growing_parks_with_injected_clock(monkeypatch) -> None:
    module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
    state = module["cool_down"].__globals__
    now = [1000.0]
    monkeypatch.setattr(state["time"], "time", lambda: now[0])
    failed = module["model_failed"]
    for duration in (300, 600, 1200, 2400, 3600, 3600):
        assert failed("m1") == (1, 0)
        assert failed("m1") == (2, 0)
        assert failed("m1") == (3, now[0] + duration)
        assert module["cooling_until"]("m1") == now[0] + duration
        now[0] += duration + 1
        assert module["cooling_until"]("m1") == 0
    module["model_succeeded"]("m1")
    assert failed("m1", immediate=True) == (1, now[0] + 300)
    now[0] += 301
    assert failed("m1", immediate=True) == (1, now[0] + 600)
    module["model_succeeded"]("m2")
    now[0] += 601
    assert failed("m1", immediate=True) == (1, now[0] + 1200)


def test_cut_off_errors_count_then_switch(shim) -> None:
    _, start, _ = shim

    def respond(conn, model):
        if model == "muse-spark-1.3":
            conn.sendall(b"HTTP/1.0 500 Error\r\nContent-Length: 500\r\n\r\ncut")
        else:
            conn.sendall(b"HTTP/1.0 200 OK\r\n\r\n" + OK_SSE % model.encode())

    gateway = RawGateway(respond)
    try:
        base = start(GW_PROXY_UPSTREAM=gateway.url)
        for _ in range(2):
            status, body = _ask(base, "claude-gw-tier2")
            assert status == 502 and b"cut off" in body
        assert _ask(base, "claude-gw-tier2")[0] == 200
        assert gateway.calls == ["muse-spark-1.3"] * 3 + ["grok-4.7"]
    finally:
        gateway.close()


@pytest.mark.parametrize("requested", ["claude-opus-5-6", "claude-opus-5-6[1m]"])
def test_named_models_switch_and_share_parks_with_tiers(shim, requested) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["claude-opus-5-6"] = [COOLING]
    assert _ask(base, requested)[0] == 200
    assert gateway.models_called() == ["claude-opus-5-6", "claude-sonnet-5-6"]
    assert _ask(base, requested)[0] == 200
    assert _ask(base, "claude-gw-tier1a")[0] == 200
    assert gateway.models_called()[2:] == ["claude-sonnet-5-6"] * 2


def test_named_best_position_and_window_are_respected(shim) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["claude-sonnet-5-6"] = [COOLING]
    assert _ask(base, "claude-sonnet-5-6")[0] == 200
    # Sonnet is first in 1b, second in 1a. Sol has a smaller window, so skip it.
    assert gateway.models_called() == ["claude-sonnet-5-6", "muse-wonder-full-1.0"]


def test_named_best_position_beats_tier_order(shim) -> None:
    gateway, start, log = shim
    base = start()
    gateway.script["glm-5.3"] = [COOLING]
    assert _ask(base, "claude-gw-glm-5.3[1m]")[0] == 200
    assert gateway.models_called() == ["glm-5.3", "Qwen3.8-max"]
    assert "TIER tier3:" in log.read_text()


def test_named_tie_uses_higher_tier(shim) -> None:
    gateway, start, log = shim
    # glm-5.3 is T3Model01 (first in tier3); putting it first in tier2 too
    # makes a tie on list position, which the higher tier (tier2) wins.
    defaults = TIER_BLOCK.replace("T2Model01=muse-spark-1.3", "T2Model01=glm-5.3")
    defaults = defaults.replace("T2Model01_WINDOW=950000", "T2Model01_WINDOW=1000000")
    base = start(defaults)
    gateway.script["glm-5.3"] = [COOLING]
    assert _ask(base, "claude-gw-glm-5.3")[0] == 200
    assert gateway.models_called() == ["glm-5.3", "Qwen3.8-max"]
    assert "TIER tier2:" in log.read_text()


def test_named_model_outside_allowed_tiers_has_no_fallback(shim) -> None:
    gateway, start, _ = shim
    defaults = TIER_BLOCK + 'export CCSESSION_TIER_RULES="*=tier2:tier2,tier3,tier4"\n'
    base = start(defaults)
    gateway.script["claude-opus-5-6"] = [COOLING]
    assert _ask(base, "claude-opus-5-6") == COOLING
    assert gateway.models_called() == ["claude-opus-5-6"]


def test_named_model_chooses_only_allowed_tiers(shim) -> None:
    gateway, start, _ = shim
    # grok-4.7 holds a better position in tier2 (T2Model02) than in tier4
    # (T4Model03), but only tier4 is allowed, so its list is used.
    defaults = TIER_BLOCK + 'export CCSESSION_TIER_RULES="*=tier4:tier4"\n'
    base = start(defaults)
    gateway.script["grok-4.7"] = [COOLING]
    assert _ask(base, "claude-gw-grok-4.7")[0] == 200
    assert gateway.models_called() == ["grok-4.7", "gpt-6-luna"]


def test_tier4_falls_back_from_luna_to_ember(shim) -> None:
    gateway, start, _ = shim
    base = start(TIER_BLOCK + 'export CCSESSION_TIER_RULES="*=tier4:tier4"\n')
    gateway.script["gpt-6-luna"] = [COOLING]
    # Ember is the first backup in a tier request: its 1,000,000 window is not below
    # the Tier 4 window of 500,000.
    assert _ask(base, "claude-gw-tier4")[0] == 200
    assert gateway.models_called() == ["gpt-6-luna", "muse-ember-1.1"]


def test_named_ember_has_no_smaller_window_backup(shim) -> None:
    """Known limit (issue 523), not a design goal: a named request takes the window of
    the model it names, so Ember's 1,000,000 window is above every other Tier 4 slot
    and no backup is eligible."""
    gateway, start, _ = shim
    base = start(TIER_BLOCK + 'export CCSESSION_TIER_RULES="*=tier4:tier4"\n')
    gateway.script["muse-ember-1.1"] = [COOLING]
    # Status only: the proxy appends a ccsession note to the error message.
    assert _ask(base, "claude-gw-muse-ember-1.1")[0] == COOLING[0]
    assert gateway.models_called() == ["muse-ember-1.1"]


@pytest.mark.parametrize("tier_mode", ["0", "1"])
def test_unknown_named_model_stays_plain_forwarded(shim, tier_mode) -> None:
    gateway, start, _ = shim
    base = start(CCSESSION_TIERS=tier_mode)
    gateway.script["kimi-k3"] = [SERVER_ERROR]
    for _ in range(4):
        assert _ask(base, "claude-gw-kimi-k3") == SERVER_ERROR
    assert gateway.models_called() == ["kimi-k3"] * 4


@pytest.mark.parametrize("kind", ["overloaded_error", "api_error"])
def test_stream_error_events_are_passed_through_without_switch(shim, kind) -> None:
    gateway, start, _ = shim
    base = start()
    body = (
        b"event: error\ndata: "
        + json.dumps(
            {"type": "error", "error": {"type": kind, "message": "busy"}}
        ).encode()
        + b"\n\n"
    )
    gateway.script["muse-spark-1.3"] = [
        (200, body, {"Content-Type": "text/event-stream"})
    ]
    for _ in range(4):
        assert _ask(base, "claude-gw-tier2") == (200, body)
    assert gateway.models_called() == ["muse-spark-1.3"] * 4


def test_kept_log_defaults_rotates_and_excludes_request_secrets(
    shim, monkeypatch, tmp_path
) -> None:
    gateway, start, _ = shim
    monkeypatch.delenv("GW_PROXY_LOGFILE", raising=False)
    base = start()
    private = os.urandom(16).hex()
    request = urllib.request.Request(
        base + "/v1/messages?private=" + private,
        data=json.dumps(
            {
                "model": "claude-gw-tier2",
                "stream": True,
                "messages": [{"role": "user", "content": private}],
            }
        ).encode(),
        headers={"Authorization": "Bearer " + private, "x-api-key": private},
    )
    gateway.script["muse-spark-1.3"] = [COOLING]
    with urllib.request.urlopen(request, timeout=10) as reply:
        reply.read()
    path = Path(os.environ["XDG_CACHE_HOME"]) / "ccsession" / "proxy.log"
    assert path.exists()
    text = path.read_text()
    assert "kind=usage" in text and "grok-4.7" in text
    assert private not in text and "Authorization" not in text and "Bearer" not in text
    monkeypatch.setenv("GW_PROXY_LOGFILE", str(tmp_path / "rotate.log"))
    module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
    for _ in range(1300):
        module["audit"]("rotation " + "x" * 8192)
    rotated = tmp_path / "rotate.log.1"
    assert 5 * 1024 * 1024 < rotated.stat().st_size <= 10 * 1024 * 1024
    assert (tmp_path / "rotate.log").stat().st_size <= 10 * 1024 * 1024
    assert not (tmp_path / "rotate.log.2").exists()


@pytest.mark.parametrize(
    "setting",
    [
        "CCSESSION_FAILS_BEFORE_SWITCH",
        "CCSESSION_PARK_SECONDS",
        "CCSESSION_PARK_MAX_SECONDS",
    ],
)
def test_new_failure_settings_get_their_own_shim(setting, monkeypatch) -> None:
    before = models.settings_digest()
    monkeypatch.setenv(setting, "7")
    assert models.settings_digest() != before


def test_custom_failure_threshold_and_expiry(shim) -> None:
    gateway, start, log = shim
    base = start(
        CCSESSION_FAILS_BEFORE_SWITCH="2",
        CCSESSION_PARK_SECONDS="0.1",
        CCSESSION_PARK_MAX_SECONDS="0.2",
    )
    gateway.script["muse-spark-1.3"] = [
        SERVER_ERROR,
        SERVER_ERROR,
        None,
        SERVER_ERROR,
        SERVER_ERROR,
    ]
    assert _ask(base, "claude-gw-tier2") == SERVER_ERROR
    assert _ask(base, "claude-gw-tier2")[0] == 200
    time.sleep(0.15)
    assert b"muse-spark-1.3" in _ask(base, "claude-gw-tier2")[1]
    assert _ask(base, "claude-gw-tier2") == SERVER_ERROR
    assert _ask(base, "claude-gw-tier2")[0] == 200
    assert "kind=server count=2" in log.read_text()


def test_server_counts_are_shared_by_named_and_tier_requests(shim) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["claude-opus-5-6"] = [SERVER_ERROR]
    assert _ask(base, "claude-opus-5-6") == SERVER_ERROR
    assert _ask(base, "claude-gw-tier1a") == SERVER_ERROR
    assert _ask(base, "claude-opus-5-6")[0] == 200
    assert gateway.models_called() == ["claude-opus-5-6"] * 3 + ["claude-sonnet-5-6"]


def test_unwritable_log_does_not_break_requests(shim, tmp_path) -> None:
    gateway, start, _ = shim
    blocker = tmp_path / "not-a-directory"
    blocker.write_text("not a log folder")
    base = start(GW_PROXY_LOGFILE=str(blocker / "proxy.log"))
    gateway.script["muse-spark-1.3"] = [COOLING]
    assert _ask(base, "claude-gw-tier2")[0] == 200


def test_logs_redact_credentials_echoed_in_gateway_errors(shim, tmp_path) -> None:
    gateway, start, log = shim
    credential = os.urandom(24).hex()
    gateway.script["muse-spark-1.3"] = [
        (
            500,
            json.dumps(
                {
                    "error": {
                        "message": "Internal server error " + credential,
                        "type": "api_error",
                    },
                    "unrelated": "do-not-log-this-reply-field",
                }
            ).encode(),
        )
    ]
    base = start(
        GW_PROXY_LOGFILE=str(tmp_path / "audit.log"), ANTHROPIC_AUTH_TOKEN=credential
    )
    _ask(base, "claude-gw-tier2")
    for path in (log, tmp_path / "audit.log"):
        text = path.read_text()
        assert credential not in text
        assert "do-not-log-this-reply-field" not in text
        assert "<REDACTED>" in text


def test_plain_forwarding_preserves_unknown_suffix_and_body(shim) -> None:
    gateway, start, _ = shim
    base = start(CCSESSION_TIERS="0")
    assert _ask(base, "unknown-model[1m]")[0] == 200
    assert gateway.models_called() == ["unknown-model[1m]"]


def test_inflight_failures_do_not_multiply_an_existing_park(monkeypatch) -> None:
    module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
    state = module["cool_down"].__globals__
    now = [1000.0]
    monkeypatch.setattr(state["time"], "time", lambda: now[0])
    failed = module["model_failed"]
    first = failed("m1", immediate=True)[1]
    for _ in range(8):
        failed("m1", immediate=True)
    assert module["cooling_until"]("m1") == first == 1300
    now[0] = 1301
    assert failed("m1", immediate=True)[1] == 1901


# --- stand-in names for agent files (issue 1716) ----------------------------


def _stand_in_rules(tmp_path: Path, text: str = TIER_BLOCK, roles: str | None = None):
    """(model data, every tier, access) read once, as the proxy does for an agent."""
    tenv = models.read_defaults_file(_defaults(tmp_path, text))
    data = models.load()[0]
    every = models._all_tiers(data, tenv)
    env = {}
    if roles is not None:
        env = {
            "CODER_WORKSPACE_OWNER_NAME": "bruno",
            "CODER_WORKSPACE_OWNER_ROLES": roles,
        }
    return data, every, models.user_access(every, tenv, env)


def _held(text: str, slot: str, model: str) -> str:
    """TIER_BLOCK-style settings with one slot holding another model."""
    changed, count = re.subn(
        rf"^export {slot}=.*$", f"export {slot}={model}", text, flags=re.M
    )
    assert count == 1, slot
    return changed


def _entries(tier: dict) -> list:
    return [(slot, model) for slot, model, _ in tier["models"]]


@pytest.mark.parametrize(
    ("model", "family"),
    [
        ("claude-haiku-5-5", "claude-haiku"),
        ("claude-sonnet-4-5-20250929", "claude-sonnet"),
        ("anthropic/claude-haiku-5-5", "claude-haiku"),
        ("us.anthropic.claude-haiku-5-5-v1:0", "claude-haiku"),
        ("gpt-6.1-sol", "gpt-sol"),
        ("gpt-6-luna", "gpt-luna"),
        ("Qwen3.8-max", "qwen-max"),
        ("qwen4-max", "qwen-max"),
        ("muse-wonder-1.0", "muse-wonder"),
        ("muse-wonder-full-1.0", "muse-wonder-full"),
    ],
)
def test_model_family_is_the_name_without_its_version(model: str, family: str) -> None:
    assert models.model_family(model) == family


@pytest.mark.parametrize(
    ("newer", "older"),
    [
        ("qwen4-max", "Qwen3.8-max"),
        ("claude-haiku-6", "claude-haiku-5-5"),
        ("kimi-k2.7", "kimi-k2-0905"),
        ("qwen4-max", "qwen-max-2025-01-25"),
        # A date only breaks a tie.
        ("claude-sonnet-4-5-20250929", "claude-sonnet-4-5-20250101"),
        ("claude-haiku-6", "claude-haiku-5-5-20260101"),
    ],
)
def test_model_version_orders_newer_above_older(newer: str, older: str) -> None:
    assert models.model_version(newer) > models.model_version(older)


@pytest.mark.parametrize(
    "spelling",
    [
        "us.anthropic.claude-haiku-5-5-v1:0",
        "anthropic/claude-haiku-5-5",
        "claude-haiku-5-5[1m]",
    ],
)
def test_model_version_ignores_prefixes_and_endings(spelling: str) -> None:
    assert models.model_version(spelling) == models.model_version("claude-haiku-5-5")


def test_family_name_lists_that_family_newest_first(tmp_path: Path) -> None:
    text = _held(TIER_BLOCK, "T2Model01", "claude-haiku-6")
    text = _held(text, "T2Model05", "claude-haiku-4-0")
    text = _held(text, "T3Model02", "claude-haiku-4-0")
    data, every, access = _stand_in_rules(tmp_path, text)
    name, tier, passed = models.stand_in_tier(
        "claude-gw-current-claude-haiku", data, every, access
    )
    # claude-haiku-4-0 sits in two slots and is used at the better-ranked one.
    assert _entries(tier) == [
        ("T2Model01", "claude-haiku-6"),
        ("T4Model02", "claude-haiku-5-5"),
        ("T3Model02", "claude-haiku-4-0"),
    ]
    assert (name, passed) == ("tier2", None)
    assert tier["window"] == 950000 and tier["label"] == "claude-haiku family"


@pytest.mark.parametrize(
    ("family", "slot"), [("qwen-max", "T3Model02"), ("gpt-sol", "T1bModel02")]
)
def test_family_name_uses_the_slot_of_the_exact_name(
    tmp_path: Path, family: str, slot: str
) -> None:
    data, every, access = _stand_in_rules(tmp_path)
    _, tier, _ = models.stand_in_tier(
        f"claude-gw-current-{family}", data, every, access
    )
    model = tier["models"][0][1]
    assert tier["models"][0][0] == slot == models.best_slot(every, model)[3][0]


def test_family_name_looks_in_the_owners_tiers_first(tmp_path: Path) -> None:
    data, every, access = _stand_in_rules(tmp_path, RULES_BLOCK, roles="member")
    name, tier, _ = models.stand_in_tier(
        "claude-gw-current-gpt-sol", data, every, access
    )
    assert (name, tier["models"][0][0]) == ("tier2", "T2Model06")


def test_family_name_breaks_a_version_tie_by_owner_then_rank(tmp_path: Path) -> None:
    text = _held(RULES_BLOCK, "T1aModel02", "anthropic/claude-haiku-5-5")
    slots = {}
    for roles in ("member", "owner"):
        data, every, access = _stand_in_rules(tmp_path, text, roles=roles)
        _, tier, _ = models.stand_in_tier(
            "claude-gw-current-claude-haiku", data, every, access
        )
        slots[roles] = [slot for slot, _, _ in tier["models"]]
    # A member's own tiers come first; with every tier, the better rank does.
    assert slots == {
        "member": ["T4Model02", "T1aModel02"],
        "owner": ["T1aModel02", "T4Model02"],
    }


def test_family_name_gives_glm_when_glm_is_named(tmp_path: Path) -> None:
    text = _held(TIER_BLOCK, "T3Model01", "glm-9.9")
    data, every, access = _stand_in_rules(tmp_path, text)
    _, tier, passed = models.stand_in_tier("claude-gw-current-glm", data, every, access)
    assert tier["models"][0][1] == "glm-9.9" and passed is None
    assert all(models.model_family(m) == "glm" for _, m, _ in tier["models"])


def test_slot_name_walks_its_tier_with_the_named_slot_first(tmp_path: Path) -> None:
    data, every, access = _stand_in_rules(tmp_path)
    name, tier, passed = models.stand_in_tier(
        "claude-gw-t4model02", data, every, access
    )
    assert (name, passed, tier["window"]) == ("tier4", None, 900000)
    assert [slot for slot, _ in _entries(tier)] == [
        "T4Model02",
        "T4Model01",
        "T4Model04",
        "T4Model03",
    ]


def test_slot_name_passes_glm_over_and_tries_it_last(tmp_path: Path) -> None:
    text = _held(TIER_BLOCK, "T4Model02", "glm-9.9")
    text = _held(text, "T4Model04", "glm-9.9-flash")
    data, every, access = _stand_in_rules(tmp_path, text)
    _, tier, passed = models.stand_in_tier("claude-gw-t4model02", data, every, access)
    assert passed == ("T4Model02", "glm-9.9")
    assert [model for _, model in _entries(tier)] == [
        "gpt-6-luna",
        "grok-4.7",
        "glm-9.9",
        "glm-9.9-flash",
    ]
    assert tier["window"] == 850000
    # A GLM entry elsewhere in the tier goes last too.
    _, tier, passed = models.stand_in_tier("claude-gw-t4model03", data, every, access)
    assert passed is None
    assert [model for _, model in _entries(tier)] == [
        "grok-4.7",
        "gpt-6-luna",
        "glm-9.9-flash",
        "glm-9.9",
    ]


@pytest.mark.parametrize(
    ("name", "reason"),
    [
        ("claude-gw-t9model77", "T9Model77 is not a slot of any tier"),
        ("claude-gw-t2bmodel09", "T2bModel09 is not a slot of any tier"),
        ("claude-gw-t1amodel01", "tier1a is not available to bruno"),
        ("claude-gw-current-claude-fable", "no slot holds a claude-fable model"),
        ("claude-gw-t4model2", "not a stand-in name; use claude-gw-current-"),
    ],
)
def test_stand_in_name_that_cannot_be_resolved_raises(
    tmp_path: Path, name: str, reason: str
) -> None:
    data, every, access = _stand_in_rules(tmp_path, RULES_BLOCK, roles="member")
    mine = {k: v for k, v in every.items() if k in access["allowed"]}
    with pytest.raises(ValueError, match=re.escape(reason)):
        models.stand_in_tier(name, data, mine, access)


def test_stand_in_tier_changes_nothing_it_is_given(tmp_path: Path) -> None:
    data, every, access = _stand_in_rules(tmp_path, RULES_BLOCK, roles="member")
    before = json.dumps([data, every, access], sort_keys=True)
    for name in ("claude-gw-current-qwen-max", "claude-gw-t3model01"):
        models.stand_in_tier(name, data, every, access)
    assert json.dumps([data, every, access], sort_keys=True) == before


def _sent(gateway: StandInGateway, base: str, name: str, **kwargs) -> str:
    """Ask for a stand-in name and return the model the server received."""
    before = len(gateway.calls)
    status, body = _ask(base, name, **kwargs)
    assert status == 200, body
    assert len(gateway.calls) > before
    return gateway.models_called()[-1]


@pytest.mark.parametrize("suffix", ["", "[1m]"])
def test_shim_serves_a_family_name_with_its_newest_model(shim, suffix: str) -> None:
    gateway, start, log = shim
    base = start()
    name = "claude-gw-current-claude-haiku" + suffix
    assert _sent(gateway, base, name) == "claude-haiku-5-5"
    text = log.read_text()
    assert "TIER tier4: T4Model02 -> claude-haiku-5-5; answered" in text
    # No server model list is fetched and no alias line is written.
    assert "REQUEST alias=" not in text and "map refreshed" not in text
    _defaults(log.parent, _held(TIER_BLOCK, "T2Model01", "claude-haiku-6"))
    assert _sent(gateway, base, name) == "claude-haiku-6"


@pytest.mark.parametrize(
    ("family", "headers", "slot"),
    [
        ("qwen-max", None, "T3Model02"),
        ("gpt-sol", AGENT, "T2Model06"),
    ],
)
def test_shim_family_name_uses_the_slot_of_the_exact_name(
    shim, family: str, headers: dict | None, slot: str
) -> None:
    gateway, start, log = shim
    base = start(RULES_BLOCK, CODER_WORKSPACE_OWNER_NAME="bruno")
    model = _sent(gateway, base, f"claude-gw-current-{family}", headers=headers)
    assert f"{slot} -> {model}; answered" in log.read_text()


def test_shim_family_backups_are_older_versions_only(shim) -> None:
    gateway, start, _ = shim
    gateway.script["claude-haiku-5-5"] = [COOLING]
    base = start(_held(TIER_BLOCK, "T2Model05", "claude-haiku-4-0"))
    name = "claude-gw-current-claude-haiku"
    assert _sent(gateway, base, name) == "claude-haiku-4-0"


def test_shim_family_name_never_falls_to_another_family(shim) -> None:
    gateway, start, _ = shim
    gateway.script["claude-haiku-5-5"] = [COOLING]
    base = start()
    status, body = _ask(base, "claude-gw-current-claude-haiku")
    assert status == 429
    assert b"all claude-haiku family models are out of usage" in body
    assert gateway.models_called() == ["claude-haiku-5-5"]


def test_shim_slot_name_follows_the_slot(shim) -> None:
    gateway, start, log = shim
    base = start()
    assert _sent(gateway, base, "claude-gw-t3model02") == "Qwen3.8-max"
    _defaults(log.parent, _held(TIER_BLOCK, "T3Model02", "kimi-k3"))
    assert _sent(gateway, base, "claude-gw-t3model02[1m]") == "kimi-k3"


@pytest.mark.parametrize(
    ("luna_window", "backup"), [(850000, "muse-ember-1.1"), (900000, "gpt-6-luna")]
)
def test_shim_slot_backups_follow_the_tier_list_and_window(
    shim, luna_window: int, backup: str
) -> None:
    gateway, start, _ = shim
    gateway.script["claude-haiku-5-5"] = [COOLING]
    base = start(_held(TIER_BLOCK, "T4Model01_WINDOW", str(luna_window)))
    assert _sent(gateway, base, "claude-gw-t4model02") == backup
    assert gateway.models_called() == ["claude-haiku-5-5", backup]


def test_shim_slot_holding_glm_is_passed_over(shim) -> None:
    gateway, start, log = shim
    base = start(_held(TIER_BLOCK, "T4Model02", "glm-9.9"))
    assert _sent(gateway, base, "claude-gw-t4model02") == "gpt-6-luna"
    assert (
        "TIER tier4: asked=claude-gw-t4model02 agent=- T4Model02 glm-9.9 passed over"
        in log.read_text()
    )
    # GLM answers once Luna and Ember are out of use.
    gateway.script["gpt-6-luna"] = [COOLING]
    gateway.script["muse-ember-1.1"] = [COOLING]
    assert _sent(gateway, base, "claude-gw-t4model02") == "glm-9.9"


def test_shim_slot_name_tries_glm_elsewhere_in_the_tier_last(shim) -> None:
    gateway, start, _ = shim
    text = _held(TIER_BLOCK, "T4Model04", "glm-9.9-flash")
    gateway.script["claude-haiku-5-5"] = [COOLING]
    base = start(_held(text, "T4Model01_WINDOW", "900000"))
    assert _sent(gateway, base, "claude-gw-t4model02") == "gpt-6-luna"
    assert "glm-9.9-flash" not in gateway.models_called()
    # It is still tried once nothing else can answer.
    gateway.script["gpt-6-luna"] = [COOLING]
    assert _sent(gateway, base, "claude-gw-t4model02") == "glm-9.9-flash"


@pytest.mark.parametrize(
    "name", ["claude-gw-t1amodel01", "claude-gw-current-claude-opus"]
)
def test_shim_stand_in_names_keep_the_role_limit_for_a_person(shim, name: str) -> None:
    gateway, start, _ = shim
    base = start(RULES_BLOCK, CODER_WORKSPACE_OWNER_NAME="bruno")
    status, _ = _ask(base, name)
    assert status == 400 and gateway.calls == []
    assert _sent(gateway, base, name, headers=AGENT) == "claude-opus-5-6"


def test_stand_in_request_follows_one_settings_reading(tmp_path, monkeypatch) -> None:
    path = _defaults(tmp_path)
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(path))
    # Another test file may leave a temporary copy of models in sys.modules.
    monkeypatch.setitem(sys.modules, "models", models)
    module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
    state = module["curation"].__globals__
    read = state["curation"]
    readings = []

    def changing(agent=False):
        # Every reading after the first sees other models in Tier 4.
        if readings:
            later = _held(TIER_BLOCK, "T4Model02", "kimi-k3")
            path.write_text(_held(later, "T4Model04", "kimi-k2"))
        readings.append(agent)
        return read(agent)

    monkeypatch.setitem(state, "curation", changing)
    cooling = COOLING[1]

    class Reply:
        def __init__(self, status, raw):
            self.status, self.headers, self.raw = status, {}, raw

        def read(self):
            return self.raw

    sent = []

    def open_upstream(body, wait=None, identity=True):
        sent.append(json.loads(body)["model"])
        reply = Reply(429, cooling) if len(sent) == 1 else Reply(200, b"")
        conn = type("Conn", (), {"close": lambda self: None})()
        return "reply", conn, reply

    handler = module["Handler"].__new__(module["Handler"])
    handler.headers = {}
    handler._open_upstream = open_upstream
    handler._stream = lambda *args: None
    handler._redact_credentials = lambda text: text
    handler._forward_stand_in("claude-gw-t4model02", {"model": "x"}, False)
    assert sent == ["claude-haiku-5-5", "muse-ember-1.1"]


_NOT_A_NAME = "not a stand-in name; use claude-gw-current-<family> or claude-gw-t"
_BROKEN_RULES = TIER_BLOCK + 'export CCSESSION_TIER_RULES="role:=tier2"\n'
_UNSET = TIER_BLOCK.replace("export T2Model03='Qwen3.8-max'\n", "")


@pytest.mark.parametrize(
    ("name", "reason", "defaults", "extra"),
    [
        ("claude-gw-t4model2", _NOT_A_NAME, TIER_BLOCK, {}),
        ("claude-gw-t4-model02", _NOT_A_NAME, TIER_BLOCK, {}),
        ("claude-gw-t4model02-claude-haiku", _NOT_A_NAME, TIER_BLOCK, {}),
        ("claude-gw-current-claude-haiku-5", _NOT_A_NAME, TIER_BLOCK, {}),
        ("claude-gw-current-Claude", _NOT_A_NAME, TIER_BLOCK, {}),
        ("claude-gw-t9model77", "T9Model77 is not a slot", TIER_BLOCK, {}),
        ("claude-gw-current-nosuch", "no slot holds a nosuch model", TIER_BLOCK, {}),
        (
            "claude-gw-t1amodel01",
            "tier1a is not available to bruno",
            RULES_BLOCK,
            {"CODER_WORKSPACE_OWNER_NAME": "bruno"},
        ),
        (
            "claude-gw-t3model02",
            "tier routing is off",
            TIER_BLOCK,
            {"CCSESSION_TIERS": "0"},
        ),
        ("claude-gw-t3model02", "CCSESSION_TIER_RULES", _BROKEN_RULES, {}),
        (
            "claude-gw-t3model02",
            "T2Model03 is not set (needed by tier2)",
            _UNSET,
            {},
        ),
    ],
)
def test_shim_refuses_a_stand_in_it_cannot_resolve(
    shim, name: str, reason: str, defaults: str, extra: dict
) -> None:
    gateway, start, log = shim
    base = start(defaults, **extra)
    status, body = _ask(base, name)
    error = json.loads(body)["error"]
    assert status == 400 and error["type"] == "invalid_request_error"
    assert error["message"].startswith(f"ccsession {name}: ")
    assert reason in error["message"]
    assert gateway.calls == []
    lines = [ln for ln in log.read_text().splitlines() if "STAND-IN refused" in ln]
    assert len(lines) == 1
    assert f"STAND-IN refused asked={name} agent=-: " in lines[0]
    assert reason in lines[0]


@pytest.mark.parametrize(
    ("name", "asked"),
    [
        ("claude-gw-t4 model\n02\x1b", "claude-gw-t4model02"),
        ("claude-gw-t" + "4" * 500, ("claude-gw-t" + "4" * 500)[:128]),
    ],
)
def test_shim_cleans_the_name_in_a_refusal(shim, name: str, asked: str) -> None:
    gateway, start, log = shim
    base = start()
    status, body = _ask(
        base, name, headers={"x-claude-code-agent-id": "a1 b2;c3" + "d" * 100}
    )
    assert status == 400 and gateway.calls == []
    assert json.loads(body)["error"]["message"].startswith(f"ccsession {asked}: ")
    agent = ("a1b2c3" + "d" * 100)[:64]
    assert f"STAND-IN refused asked={asked} agent={agent}: " in log.read_text()


def test_shim_forwards_a_server_model_that_only_looks_like_a_stand_in(shim) -> None:
    gateway, start, log = shim
    gateway.listed.append("t1-mini")
    base = start()
    assert _sent(gateway, base, "claude-gw-t1-mini") == "t1-mini"
    assert "STAND-IN refused" not in log.read_text()


def test_shim_cuts_a_long_family_name_in_the_refusal(shim) -> None:
    gateway, start, log = shim
    base = start()
    family = "a" * 500
    status, body = _ask(base, f"claude-gw-current-{family}")
    assert status == 400 and gateway.calls == []
    message = json.loads(body)["error"]["message"]
    (line,) = [ln for ln in log.read_text().splitlines() if "STAND-IN refused" in ln]
    for said in (message, line):
        assert "no slot holds a " + "a" * 128 + " model" in said
        assert "a" * 129 not in said


_ASKED = "asked=claude-gw-current-claude-haiku"
_ANSWERED = "TIER tier4: T4Model02 -> claude-haiku-5-5; answered "


def _tier_lines(log: Path) -> list:
    """The TIER lines of the proxy's log, without the time stamp."""
    return [
        "TIER " + line.split(" TIER ", 1)[1]
        for line in log.read_text().splitlines()
        if " TIER " in line
    ]


@pytest.mark.parametrize(
    ("headers", "agent"), [(AGENT, "a1b2c3d4e5f60718"), (None, "-")]
)
def test_stand_in_answered_line_names_asked_and_served(shim, headers, agent) -> None:
    gateway, start, log = shim
    base = start()
    _sent(gateway, base, "claude-gw-current-claude-haiku", headers=headers)
    assert (
        f"{_ANSWERED}{_ASKED} agent={agent} served=claude-haiku-5-5 status=200 count=0"
        in _tier_lines(log)
    )
    assert log.read_text().count("RESPONSE backend served model=") == 1


def test_every_tier_line_of_a_stand_in_request_is_tagged(shim) -> None:
    gateway, start, log = shim
    long_error = (
        429,
        json.dumps(
            {
                "type": "error",
                "error": {
                    "type": "rate_limit_error",
                    "message": "credentials are cooling down " + "x" * 10000,
                },
            }
        ).encode(),
    )
    gateway.script["claude-haiku-5-5"] = [long_error]
    base = start()
    _sent(gateway, base, "claude-gw-t4model02", headers=AGENT)
    tag = "asked=claude-gw-t4model02 agent=a1b2c3d4e5f60718"
    lines = _tier_lines(log)
    assert len(lines) >= 2
    switched, answered = lines[0], lines[-1]
    assert switched.startswith(
        f"TIER tier4: {tag} T4Model02 claude-haiku-5-5 -> next model"
    )
    # The backup that answered is named, with the model in its reply.
    assert answered == (
        "TIER tier4: T4Model04 -> muse-ember-1.1; answered "
        f"{tag} served=muse-ember-1.1 status=200 count=0"
    )
    assert all(tag in line for line in lines)


@pytest.mark.parametrize(
    ("reply", "served"),
    [
        (b'{"type":"message"}', "unknown"),
        (b'{"model":"another model"}', "anothermodel"),
        (b'{"model":"' + b"m" * 300 + b'"}', "m" * 128),
    ],
)
def test_stand_in_served_is_the_model_the_reply_names(shim, reply, served) -> None:
    gateway, start, log = shim
    gateway.script["claude-haiku-5-5"] = [(200, reply)]
    base = start()
    assert _ask(base, "claude-gw-current-claude-haiku")[0] == 200
    assert f"{_ANSWERED}{_ASKED} agent=- served={served} status=200 count=0" in (
        _tier_lines(log)
    )


def test_stand_in_served_is_unknown_when_streaming_fails(
    tmp_path, monkeypatch, capsys
) -> None:
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    monkeypatch.setitem(sys.modules, "models", models)  # as above
    module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))

    class Reply:
        status, headers = 200, {}

    def fails(*args):
        raise OSError("dropped")

    handler = module["Handler"].__new__(module["Handler"])
    handler.headers = {}
    conn = type("Conn", (), {"close": lambda self: None})()
    handler._open_upstream = lambda *args, **kwargs: ("reply", conn, Reply())
    handler._stream = fails
    with pytest.raises(OSError, match="dropped"):
        handler._forward_stand_in("claude-gw-current-claude-haiku", {}, False)
    assert f"{_ANSWERED}{_ASKED} agent=- served=unknown status=200" in (
        capsys.readouterr().err
    )


def test_other_requests_keep_their_tier_lines(shim) -> None:
    gateway, start, log = shim
    base = start()
    assert _ask(base, "claude-gw-tier3", headers=AGENT)[0] == 200
    assert _tier_lines(log) == [
        "TIER tier3: T3Model02 -> Qwen3.8-max; answered status=200 count=0"
    ]


def test_allowed_files_eval_pattern_matches_a_stand_in_answered_line(shim) -> None:
    script = REPO_ROOT / "src/superclaude/skills/sc-issue-protocol/scripts"
    pattern = runpy.run_path(str(script / "eval_allowed_files.py"))["_TIER"]
    gateway, start, log = shim
    base = start()
    _sent(gateway, base, "claude-gw-current-claude-haiku", headers=AGENT)
    found = pattern.findall(log.read_text())
    assert found == [("tier4", "T4Model02", "claude-haiku-5-5")]


def test_compact_settings_gives_every_stand_in_name_a_window(
    tmp_path: Path, monkeypatch
) -> None:
    text = _held(TIER_BLOCK, "T4Model02", "glm-9.9")
    # A model id with no letters has no family name; it must not stop a launch.
    text = _held(text, "T1aModel02", "123")
    text += 'export CCSESSION_TIER_RULES="*=tier2:tier2"\n'
    monkeypatch.setenv("CODER_WORKSPACE_OWNER_NAME", "bruno")
    tenv = models.read_defaults_file(_defaults(tmp_path, text))
    data = models.load()[0]
    keys = models.compact_settings(data, tenv)["modelSettings"]
    windows = {key: value["autoCompactWindow"] for key, value in keys.items()}
    every = models._all_tiers(data, tenv)
    access = models.user_access(every, tenv)
    assert access["allowed"] == ["tier2"]
    names = set()
    for tier in every.values():
        for slot, model, _ in tier["models"]:
            names.add(f"claude-gw-{slot.lower()}")
            if family := models.model_family(model):
                names.add(f"claude-gw-current-{family}")
    assert names <= set(windows)
    assert "claude-gw-current-" not in windows
    for name in names:
        _, tier, _ = models.stand_in_tier(name, data, every, access)
        assert windows[name] == tier["window"], name
    # The GLM slot is passed over: its name takes the window of Luna.
    assert windows["claude-gw-t4model02"] == 850000
    assert windows["claude-gw-current-glm"] == 900000


def test_compact_settings_holds_the_family_name_for_haiku(tmp_path: Path) -> None:
    tenv = models.read_defaults_file(_defaults(tmp_path))
    keys = models.compact_settings(models.load()[0], tenv)["modelSettings"]
    for name in ("claude-gw-current-claude-haiku", "claude-gw-t4model02"):
        assert keys[name] == {"autoCompactWindow": 900000}


@pytest.mark.parametrize("suffix", ["", "[1m]"])
@pytest.mark.parametrize(
    "name", ["claude-gw-current-claude-haiku", "claude-gw-t3model02"]
)
def test_model_resolve_refuses_a_stand_in_name(
    tmp_path: Path, monkeypatch, capsys, name: str, suffix: str
) -> None:
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    assert models.main(["models.py", "model-resolve", name + suffix]) == 3
    captured = capsys.readouterr()
    assert captured.out == ""
    assert f"{name} is a stand-in name, for agent files only" in captured.err


def test_model_resolve_keeps_a_name_that_only_looks_like_a_stand_in(
    tmp_path: Path, monkeypatch, capsys
) -> None:
    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
    assert models.main(["models.py", "model-resolve", "claude-gw-t1-mini"]) == 0
    captured = capsys.readouterr()
    assert "PROFILE_MODEL=claude-gw-t1-mini\n" in captured.out
    assert "not in any tier" in captured.err


# ---- issue 1720: one AGENT line for each answered agent request ----


def _agent_lines(log: Path) -> list:
    """The AGENT lines of the proxy's log, without the time stamp."""
    return [
        "AGENT " + line.split(" AGENT ", 1)[1]
        for line in log.read_text().splitlines()
        if " AGENT " in line
    ]


@pytest.mark.parametrize(
    ("asked", "served"),
    [
        ("claude-gw-tier4", "gpt-6-luna"),  # tier
        ("claude-gw-kimi-k3", "kimi-k3"),  # named
        ("claude-haiku-5-5", "claude-haiku-5-5"),  # native
        ("claude-gw-current-claude-haiku", "claude-haiku-5-5"),  # stand-in
    ],
)
def test_an_answered_agent_request_writes_one_agent_line(shim, asked, served):
    gateway, start, log = shim
    base = start()
    assert _ask(base, f"{asked}[1m]", headers=AGENT)[0] == 200
    assert _agent_lines(log) == [
        f"AGENT asked={asked} agent=a1b2c3d4e5f60718 served={served}"
    ]


def test_each_request_of_an_agent_writes_its_own_line(shim) -> None:
    gateway, start, log = shim
    base = start()
    for _ in range(3):
        assert _ask(base, "claude-gw-tier4", headers=AGENT)[0] == 200
    assert len(_agent_lines(log)) == 3


@pytest.mark.parametrize("headers", [None, {"x-claude-code-agent-id": " "}])
def test_no_agent_line_without_the_agent_header(shim, headers) -> None:
    gateway, start, log = shim
    base = start()
    assert _ask(base, "claude-gw-tier4", headers=headers)[0] == 200
    assert _agent_lines(log) == []


def test_no_agent_line_for_a_token_count_or_a_refused_request(shim) -> None:
    gateway, start, log = shim
    gateway.script["claude-haiku-5-5"] = [(400, b'{"error": {"message": "no"}}')]
    base = start()
    assert _ask(base, "claude-haiku-5-5", headers=AGENT)[0] == 400
    count = urllib.request.Request(
        f"{base}/v1/messages/count_tokens",
        data=json.dumps({"model": "claude-gw-kimi-k3", "messages": []}).encode(),
        headers={"Content-Type": "application/json", "x-api-key": "test", **AGENT},
        method="POST",
    )
    with urllib.request.urlopen(count, timeout=20) as reply:
        reply.read()
    assert _agent_lines(log) == []


def test_the_agent_line_names_the_model_that_answered_after_a_switch(shim) -> None:
    gateway, start, log = shim
    gateway.script["claude-haiku-5-5"] = [COOLING]
    base = start()
    assert _ask(base, "claude-gw-t4model02", headers=AGENT)[0] == 200
    assert _agent_lines(log) == [
        "AGENT asked=claude-gw-t4model02 agent=a1b2c3d4e5f60718 served=muse-ember-1.1"
    ]


def test_header_and_model_name_cannot_imitate_another_log_line(shim) -> None:
    gateway, start, log = shim
    base = start()
    assert (
        _ask(
            base,
            "claude-haiku-5-5 REQUEST alias=x",
            headers={"x-claude-code-agent-id": "a1 b2;c3" + "d" * 100},
        )[0]
        == 200
    )
    (line,) = _agent_lines(log)
    agent = ("a1b2c3" + "d" * 100)[:64]
    assert line.startswith(
        f"AGENT asked=claude-haiku-5-5REQUESTaliasx agent={agent} served="
    )
    assert "REQUEST alias=" not in line and "RESPONSE backend served" not in line


def test_a_reply_that_breaks_off_still_writes_the_agent_line(shim) -> None:
    gateway, start, log = shim
    gateway.script["claude-haiku-5-5"] = [("cut-chunked",)]
    base = start()
    assert _ask(base, "claude-haiku-5-5", headers=AGENT)[0] == 200
    assert _agent_lines(log) == [
        "AGENT asked=claude-haiku-5-5 agent=a1b2c3d4e5f60718 served=claude-haiku-5-5"
    ]


# --- bad input gets an answer (issue 1779, part 05) ----------------------------


def _data_with_aliases(*value) -> dict:
    """The shipped model data with one profile's `aliases` replaced (or removed)."""
    data = json.loads(models.BUNDLED.read_text())
    profile = next(iter(data["profiles"].values()))
    profile.pop("aliases", None)
    if value:
        profile["aliases"] = value[0]
    return data


@pytest.mark.parametrize("aliases", [None, 5, True])
def test_validate_rejects_wrong_alias_types(aliases) -> None:
    assert models.validate(_data_with_aliases(aliases))


def test_validate_alias_checks_are_unchanged() -> None:
    for aliases in ("x", {}, [None], [[1]]):
        assert models.validate(_data_with_aliases(aliases)), aliases
    assert models.validate(_data_with_aliases()) == ""
    assert models.validate(_data_with_aliases([])) == ""


def _models_cli(tmp_path: Path, *args: str, **env: str):
    """Run models.py as a program with its own empty cache folder."""
    return subprocess.run(
        [sys.executable, str(SKILL_DIR / "models.py"), *args],
        env=_allowed_env(XDG_CACHE_HOME=str(tmp_path / "cache"), **env),
        capture_output=True,
        text=True,
        timeout=60,
    )


@pytest.fixture
def slow_model_data():
    """A local server that waits half a second, then serves valid model data."""
    body = models.BUNDLED.read_bytes()

    class Slow(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            time.sleep(0.5)
            try:
                self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            except OSError:
                pass  # the program under test stopped waiting and went away

        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Slow)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/m.json"
    server.shutdown()
    server.server_close()


@pytest.mark.parametrize(
    "args, code",
    [
        (("refresh", "--wait", "abc"), 0),
        (("refresh", "--wait", "nan"), 0),
        (("refresh", "--wait", "inf"), 0),
        (("refresh", "--wait", "-1"), 0),
        (("refresh", "--wait", "1e300"), 0),
        (("shim-port", "abc"), 2),
        (("shim-upstream-check", "http://127.0.0.1:9", "abc"), 2),
    ],
)
def test_bad_numbers_give_one_line(tmp_path: Path, slow_model_data, args, code) -> None:
    done = _models_cli(tmp_path, *args, CCSESSION_MODELS_URL=slow_model_data)
    assert "Traceback" not in done.stderr
    assert done.returncode == code
    (line,) = done.stderr.splitlines()
    assert args[-1] in line
    if args[0] == "refresh":
        # The default of 2 seconds was used: a wait of 0 would end before the
        # server answers and leave the cache folder empty.
        assert "2 seconds" in line
        assert (tmp_path / "cache" / "ccsession" / "models.json").is_file()


@pytest.mark.parametrize("wait", ["0", "2"])
def test_valid_waits_give_no_warning(tmp_path: Path, slow_model_data, wait) -> None:
    done = _models_cli(
        tmp_path, "refresh", "--wait", wait, CCSESSION_MODELS_URL=slow_model_data
    )
    assert (done.returncode, done.stderr) == (0, "")


def _raw_post(base: str, head: bytes, body: bytes = b"") -> bytes:
    """Send one hand-written POST in a single write and read the reply to its end."""
    port = int(base.rsplit(":", 1)[1])
    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:
        sock.sendall(b"POST /v1/messages HTTP/1.0\r\n" + head + b"\r\n\r\n" + body)
        reply = b""
        try:
            while chunk := sock.recv(65536):
                reply += chunk
        except (TimeoutError, ConnectionResetError):
            pass
    return reply


@pytest.mark.parametrize(
    "length, body", [(b"abc", b""), (b"-1", b""), (b"abc", b'{"model":"x"}')]
)
def test_bad_content_length_gets_400(shim, length, body) -> None:
    gateway, start, _ = shim
    base = start()
    reply = _raw_post(base, b"Content-Length: " + length, body)
    head, _, payload = reply.partition(b"\r\n\r\n")
    assert head.split(b"\r\n")[0].split()[1:2] == [b"400"], reply[:200]
    error = json.loads(payload)["error"]
    assert error["type"] == "invalid_request_error"
    assert "Content-Length" in error["message"]
    assert gateway.calls == []
    health = json.loads(urllib.request.urlopen(base + "/__ccsession_shim").read())
    assert health["active"] == 0


NOT_FOUND = (404, b'{"error":{"type":"not_found_error"}}')
TOKEN_COUNT = "/v1/messages/count_tokens"


def _post_to(base: str, path: str, model: str):
    """Like `_ask`, on any path."""
    req = urllib.request.Request(
        base + path,
        data=json.dumps(
            {"model": model, "messages": [{"role": "user", "content": "hi"}]}
        ).encode(),
        headers={"Content-Type": "application/json", "x-api-key": "test"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


def test_a_404_on_a_token_count_does_not_park_the_model(shim) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [NOT_FOUND, None]  # None: a normal reply
    assert _post_to(base, TOKEN_COUNT, "claude-gw-tier2") == NOT_FOUND
    assert gateway.models_called() == ["muse-spark-1.3"]
    assert _ask(base, "claude-gw-tier2")[0] == 200
    assert gateway.models_called() == ["muse-spark-1.3"] * 2


@pytest.mark.parametrize(
    "path, reply", [("/v1/messages?beta=true", NOT_FOUND), (TOKEN_COUNT, COOLING)]
)
def test_other_switches_still_move_to_the_next_model(shim, path, reply) -> None:
    gateway, start, _ = shim
    base = start()
    gateway.script["muse-spark-1.3"] = [reply]
    status, body = _post_to(base, path, "claude-gw-tier2")
    assert status == 200 and b"grok-4.7" in body
    assert gateway.models_called() == ["muse-spark-1.3", "grok-4.7"]


def _get(url: str):
    try:
        with urllib.request.urlopen(url, timeout=20) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


def _model_list_in_process(monkeypatch):
    """`/v1/models` answered inside the test, the gateway call timing out."""
    monkeypatch.setenv("GW_PROXY_UPSTREAM", "http://127.0.0.1:9")
    module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
    calls = []

    def timing_out(req, timeout=None):
        calls.append(req.full_url)
        raise TimeoutError("timed out")

    monkeypatch.setattr(urllib.request, "urlopen", timing_out)
    handler = module["Handler"].__new__(module["Handler"])
    handler.headers, handler.path = {}, "/v1/models"
    handler.request_version = handler.requestline = "HTTP/1.1"
    handler.wfile = io.BytesIO()
    handler._handle_models()
    assert calls == ["http://127.0.0.1:9/v1/models"]
    head, _, body = handler.wfile.getvalue().partition(b"\r\n\r\n")
    return int(head.split()[1]), body


@pytest.mark.parametrize(
    "case", ["closed-port", "cut-off-200", "cut-off-500", "timeout"]
)
def test_model_list_says_the_gateway_is_unreachable(shim, monkeypatch, case) -> None:
    _, start, _ = shim
    gateway = None
    if case == "timeout":
        status, body = _model_list_in_process(monkeypatch)
    elif case == "closed-port":
        closed = _free_port()
        status, body = _get(
            start(GW_PROXY_UPSTREAM=f"http://127.0.0.1:{closed}") + "/v1/models"
        )
    else:
        # The length header is what tells a cut-off reply from a complete one.
        line = b"200 OK" if case == "cut-off-200" else b"500 Error"
        gateway = RawGateway(
            lambda conn, _: conn.sendall(
                b"HTTP/1.0 " + line + b"\r\nContent-Length: 500\r\n\r\n{"
            )
        )
        status, body = _get(start(GW_PROXY_UPSTREAM=gateway.url) + "/v1/models")
    if gateway:
        gateway.close()
    assert status == 502
    assert "gateway unreachable" in json.loads(body)["error"]["message"]


def test_model_list_passes_on_a_complete_gateway_error(shim) -> None:
    _, start, _ = shim
    refused = b'{"error":{"type":"authentication_error"}}'
    gateway = RawGateway(
        lambda conn, _: conn.sendall(
            b"HTTP/1.0 401 Unauthorized\r\nContent-Length: %d\r\n\r\n" % len(refused)
            + refused
        )
    )
    try:
        assert _get(start(GW_PROXY_UPSTREAM=gateway.url) + "/v1/models") == (
            401,
            refused,
        )
    finally:
        gateway.close()


def test_model_refresh_logs_outside_the_lock(monkeypatch) -> None:
    gateway = StandInGateway()
    monkeypatch.setenv("GW_PROXY_UPSTREAM", gateway.url)
    module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
    state = module["Handler"]._refresh_models.__globals__
    writing, written, texts = threading.Event(), threading.Event(), []

    def slow_audit(text):
        texts.append(text)
        writing.set()
        written.wait(10)

    monkeypatch.setitem(state, "audit", slow_audit)
    handler = module["Handler"].__new__(module["Handler"])
    handler.headers = {}
    thread = threading.Thread(target=handler._refresh_models, daemon=True)
    thread.start()
    try:
        assert writing.wait(10), "the log line was never written"
        free = state["_lock"].acquire(timeout=2)
        if free:
            state["_lock"].release()
    finally:
        written.set()
        thread.join(10)
        gateway.close()
    assert texts[0].startswith("map refreshed: "), texts
    assert free, "the log line is written while the lock is held"


def test_port_in_use_is_reported() -> None:
    taken = socket.socket()
    taken.bind(("127.0.0.1", 0))
    taken.listen(1)
    try:
        done = subprocess.run(
            [sys.executable, str(SKILL_DIR / "local-gateway-alias-proxy.py")],
            env=_allowed_env(
                GW_PROXY_PORT=str(taken.getsockname()[1]),
                GW_PROXY_UPSTREAM="http://127.0.0.1:9/cli",  # made up, never called
            ),
            capture_output=True,
            text=True,
            timeout=30,
        )
    finally:
        taken.close()
    assert "Traceback" not in done.stderr
    assert done.returncode == 1
    assert "already in use" in done.stderr
    assert "kill" not in done.stderr
