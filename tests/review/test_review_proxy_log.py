"""The shared reader of the gateway proxy's log."""

from __future__ import annotations

import ast
from pathlib import Path

from superclaude.cli.review import proxy_log as pl


def line(agent: str, served: str) -> str:
    return (
        f"2026-12-30T10:00:00 AGENT asked=claude-gw-x agent={agent} served={served}\n"
    )


def _no_named_file(monkeypatch) -> None:
    monkeypatch.delenv("GW_PROXY_LOGFILE", raising=False)
    monkeypatch.delenv("XDG_CACHE_HOME", raising=False)


def test_the_named_file_wins(tmp_path, monkeypatch):
    _no_named_file(monkeypatch)
    cache = tmp_path / "cache" / "ccsession"
    cache.mkdir(parents=True)
    (cache / "proxy.log").write_text(line("a1", "from-the-cache"))
    named = tmp_path / "named.log"
    named.write_text(line("a1", "from-the-named-file"))
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    monkeypatch.setenv("GW_PROXY_LOGFILE", str(named))
    assert pl.proxy_slice("a1") == line("a1", "from-the-named-file")


def test_without_a_named_file_the_xdg_cache_is_read(tmp_path, monkeypatch):
    _no_named_file(monkeypatch)
    cache = tmp_path / "cache" / "ccsession"
    cache.mkdir(parents=True)
    (cache / "proxy.log").write_text(line("a1", "glm-5.4"))
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
    assert pl.proxy_slice("a1") == line("a1", "glm-5.4")


def test_without_either_variable_the_home_cache_is_read(tmp_path, monkeypatch):
    _no_named_file(monkeypatch)
    monkeypatch.setenv("HOME", str(tmp_path))
    cache = tmp_path / ".cache" / "ccsession"
    cache.mkdir(parents=True)
    (cache / "proxy.log").write_text(line("a1", "glm-5.4"))
    assert pl.proxy_slice("a1") == line("a1", "glm-5.4")


def test_the_rotated_copy_is_read_first_and_only_the_asked_agent_is_returned(
    tmp_path, monkeypatch
):
    log = tmp_path / "proxy.log"
    monkeypatch.setenv("GW_PROXY_LOGFILE", str(log))
    (tmp_path / "proxy.log.1").write_text(line("a1", "older") + line("a2", "other"))
    log.write_text(line("a10", "other") + line("a1", "newer"))
    assert pl.proxy_slice("a1") == line("a1", "older") + line("a1", "newer")
    assert pl.AGENT_LINE.findall(pl.proxy_slice("a1")) == [
        ("a1", "older"),
        ("a1", "newer"),
    ]


def test_no_matching_line_and_no_log_give_none(tmp_path, monkeypatch):
    log = tmp_path / "proxy.log"
    monkeypatch.setenv("GW_PROXY_LOGFILE", str(log))
    assert pl.proxy_slice("a1") is None
    log.write_text(line("a2", "glm-5.4"))
    assert pl.proxy_slice("a1") is None


def test_same_model_ignores_only_the_context_mark():
    assert pl.same_model("claude-sonnet-5-6[1m]", "claude-sonnet-5-6")
    assert not pl.same_model("claude-sonnet-5-6", "claude-sonnet-5-5")
    assert not pl.same_model("sonnet", "claude-sonnet-5-6")
    assert not pl.same_model(None, "x")
    assert not pl.same_model("x", "")


def test_the_module_imports_nothing_from_the_decide_package():
    tree = ast.parse(Path(pl.__file__).read_text(encoding="utf-8"))
    names = [
        alias.name
        for node in ast.walk(tree)
        if isinstance(node, ast.Import)
        for alias in node.names
    ] + [
        node.module or "" for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
    ]
    assert not [n for n in names if "superclaude" in n or "decide" in n]
