"""Scaffold checks for `review decide`: the layer rule (NFR-A-001), `_proc.py`, the help output."""

from __future__ import annotations

import ast
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review.decide.eval import _proc

EVAL_DIR = (
    Path(__file__).resolve().parents[3] / "src/superclaude/cli/review/decide/eval"
)
PKG = "superclaude.cli.review.decide.eval"
CORE = (
    "cases",
    "probes",
    "harvest",
    "leak",
    "stats",
    "score",
    "judge",
    "calls",
    "freeze",
    "report",
)
LIVE = (
    "runner",
    "runner_env",
    "runner_judge",
    "runner_supervisor",
    "runner_decide",
    "evidence",
    "proxy",
    "case_audit",
)
FORBIDDEN_MODULES = {f"{PKG}.{m}" for m in LIVE} | {
    "superclaude.cli.pipeline.process",
    "subprocess",
}
EVAL_SUBCOMMANDS = (
    "harvest",
    "select",
    "canary",
    "fetch-comments",
    "build-case",
    "build-probes",
    "leak-check",
    "freeze",
    "verify",
    "leak-guard",
    "calibrate",
    "run",
    "case-audit",
    "judge",
    "audit",
    "score",
    "report",
)


def imported_names(source: str, package: str = PKG) -> set[str]:
    """Every dotted module an import statement names, plus `from m import x` as `m.x`.

    A relative import is resolved against `package`, the package the source lives in.
    """
    found: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                parts = package.split(".")
                parent = ".".join(parts[: len(parts) - node.level + 1])
                base = f"{parent}.{base}" if base else parent
            found.add(base)
            found.update(f"{base}.{a.name}" for a in node.names)
    return found


def uses_os_system(source: str) -> bool:
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Attribute) and node.attr == "system":
            if isinstance(node.value, ast.Name) and node.value.id == "os":
                return True
        if isinstance(node, ast.ImportFrom) and node.module == "os":
            if any(a.name == "system" for a in node.names):
                return True
    return False


def test_import_walker_catches_each_forbidden_form():
    assert f"{PKG}.runner" in imported_names(f"from {PKG} import runner")
    assert f"{PKG}.runner" in imported_names(f"import {PKG}.runner")
    assert "subprocess" in imported_names("import subprocess")
    assert f"{PKG}.runner" in imported_names("from .runner import run_main")
    assert f"{PKG}.runner" in imported_names("from . import runner")
    assert f"{PKG}.runner" in imported_names("from ..eval.runner import x")
    assert uses_os_system("import os\nos.system('x')")
    assert uses_os_system("from os import system")
    assert not uses_os_system("import os\nos.getcwd()")


@pytest.mark.parametrize("name", CORE)
def test_core_module_does_not_import_live_or_subprocess(name):
    path = EVAL_DIR / f"{name}.py"
    assert path.is_file(), f"missing CORE module {path}"
    source = path.read_text(encoding="utf-8")
    bad = imported_names(source) & FORBIDDEN_MODULES
    assert not bad, f"{name}.py imports {sorted(bad)}"
    assert not uses_os_system(source), f"{name}.py uses os.system"


@pytest.mark.parametrize("name", LIVE)
def test_live_module_exists(name):
    assert (EVAL_DIR / f"{name}.py").is_file()


@pytest.mark.parametrize(
    "argv",
    [
        [],
        ["rm", "-rf", "x"],
        ["python", "-c", "1"],
        ["bash", "-c", "git log"],
        ["git", "push"],
        ["git", "commit", "-m", "x"],
        ["gh", "pr", "create"],
        ["gh", "api", "repos/o/r", "-X", "POST"],
        ["gh", "issue", "comment", "1"],
        ["superclaude", "review", "panel", "run"],
        ["claude", "--help"],
        ["gh", "repo", "fork", "o/r"],
        ["gh", "repo", "sync"],
        ["gh", "pr", "update-branch", "1"],
        ["gh", "pr", "checkout", "1"],
        ["gh", "issue", "pin", "1"],
        ["git", "remote", "update"],
        ["git", "remote", "remove", "origin"],
        ["git", "remote", "rename", "a", "b"],
        ["git", "remote", "set-head", "origin", "x"],
        ["gh", "api", "repos/o/r", "-XPOST"],
        ["gh", "api", "repos/o/r", "-fkey=value"],
        ["gh", "api", "repos/o/r", "-Fkey=value"],
    ],
)
def test_proc_refuses_commands_off_the_allow_list(argv):
    with pytest.raises(_proc.ProcRefused):
        _proc.run_readonly(argv)


@pytest.mark.parametrize(
    "argv",
    [
        ["git", "log", "-1"],
        ["gh", "issue", "view", "1"],
        ["gh", "pr", "list"],
        ["superclaude", "review", "panel", "resolve", "--help"],
        ["claude", "--version"],
        ["gh", "repo", "view", "o/r"],
        ["gh", "pr", "view", "1"],
        ["gh", "pr", "diff", "1"],
        ["gh", "api", "repos/o/r/issues"],
        ["git", "remote", "get-url", "origin"],
        ["git", "remote", "-v"],
        ["git", "log", "--format=%H", "-1"],
    ],
)
def test_proc_accepts_allowed_read_commands(argv):
    _proc.check_allowed(argv)


def test_proc_runs_an_allowed_command():
    result = _proc.run_readonly(
        ["git", "rev-parse", "--is-inside-work-tree"], cwd=str(EVAL_DIR)
    )
    assert result.returncode == 0
    assert result.stdout.strip() == "true"


def test_decide_help_lists_the_subcommands():
    out = CliRunner().invoke(main, ["review", "decide", "--help"])
    assert out.exit_code == 0
    for name in ("intake", "finalize", "eval"):
        assert name in out.output


def test_eval_help_lists_all_seventeen_subcommands():
    out = CliRunner().invoke(main, ["review", "decide", "eval", "--help"])
    assert out.exit_code == 0
    listed = [
        ln.split()[0]
        for ln in out.output.split("Commands:")[1].splitlines()
        if ln.strip()
    ]
    assert sorted(listed) == sorted(EVAL_SUBCOMMANDS)
    assert len(EVAL_SUBCOMMANDS) == 17


def test_unknown_eval_subcommand_exits_2_with_a_usage_error():
    out = CliRunner().invoke(main, ["review", "decide", "eval", "no-such-command"])
    assert out.exit_code == 2
    assert "No such command" in out.output
    assert "not built yet" not in out.output


def test_case_audit_is_built_and_needs_a_study_folder():
    out = CliRunner().invoke(main, ["review", "decide", "eval", "case-audit"])
    assert out.exit_code == 2
    assert "not built yet" not in out.output
