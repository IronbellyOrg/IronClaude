"""CLAUDE.md, the PR template, the L2 pre-push hook and reflect's default must name one base branch.

The expected name is the development role of .github/branch-roles.conf. Each test fails if that
role is renamed while CLAUDE.md line 67, the PR template or the hook list keeps the old name.
"""

import re
from pathlib import Path

import superclaude.cli.reflect.config as config_mod
from superclaude.cli.branch_roles import roles

ROOT = Path(__file__).resolve().parents[2]


def _find(path: str, pattern: str) -> str:
    match = re.search(pattern, (ROOT / path).read_text(), re.M)
    assert match, f"{path}: no match for {pattern!r}"
    return match.group(1)


def test_base_branch_is_the_same_everywhere() -> None:
    dev = roles(ROOT, "development")["development"]
    claude_md = _find("CLAUDE.md", r"^gh pr create .*--base (\S+) ")
    template = _find(
        ".github/PULL_REQUEST_TEMPLATE.md", r"rebased onto `origin/([^`]+)`"
    )
    assert claude_md == template == dev, (
        f"CLAUDE.md={claude_md} PR template={template} roles.development={dev}"
    )
    hook = _find(
        "src/superclaude/hooks/scripts/launch-level-pre-push.sh",
        r"^L2_PROTECTED=\((.*)\)",  # the line ends with an identity-floor tag
    )
    assert f"refs/heads/{dev}" in hook.split(), hook


def test_reflect_default_base_is_the_development_role(monkeypatch) -> None:
    """Reflect's default base is the roles file as committed on origin/HEAD (strict fake of ``_git``)."""

    def fake(cwd, *args):
        assert args == (
            "show",
            "refs/remotes/origin/HEAD:.github/branch-roles.conf",
        ), args
        return (ROOT / ".github/branch-roles.conf").read_text()

    monkeypatch.setattr(config_mod, "_git", fake)
    assert (
        config_mod._development_branch(ROOT)
        == roles(ROOT, "development")["development"]
    )
