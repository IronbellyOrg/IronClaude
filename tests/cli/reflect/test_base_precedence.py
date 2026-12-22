"""AC-6: --base precedence (--base > frontmatter start_commit > merge-base) + de-range.

Exercises each precedence branch against the patch_git fixture (rev-parse HEAD ->
_FAKE_HEAD, merge-base -> _FAKE_BASE) and asserts the resolved `config.base`, plus
the F3 de-range invariant: the built `--diff` argument is a SINGLE ref (no `..`).
"""

from __future__ import annotations

import subprocess
from unittest.mock import patch

import pytest

import superclaude.cli.reflect.config as config_mod
from superclaude.cli.reflect.config import resolve_config
from superclaude.cli.reflect.models import Verdict
from superclaude.cli.reflect.runner import ReflectRunner

from .conftest import _FAKE_BASE, _FAKE_HEAD

_EXPLICIT = "deadbeefdeadbeefdeadbeefdeadbeefdeadbeef"

_RESUME_TASKLIST = """\
---
id: "TASK-RESUME-BASE-0001"
title: "Resume + base test"
status: "🟠 Doing"
start_commit: "1111111111111111111111111111111111111111"
spec_path: ""
reflect_post:
  verdict: pass
  status: success
  tier_reached: 2
  head: "{head}"
  deviations:
    authorized: 0
    necessary: 0
    drift: 0
    regression: 0
---

# Resume + base test

Body.
"""


def _config(tasklist, **overrides):
    params = dict(depth="standard", model="test-model")
    params.update(overrides)
    return resolve_config(str(tasklist), **params)


def test_base_override_beats_frontmatter(temp_tasklist, patch_git) -> None:
    """--base explicit ref wins over frontmatter start_commit."""
    config = _config(temp_tasklist, base_override=_EXPLICIT)
    assert config.base == _EXPLICIT


def test_frontmatter_start_commit_beats_merge_base(temp_tasklist, patch_git) -> None:
    """No --base -> frontmatter start_commit (_FAKE_BASE) wins over merge-base."""
    config = _config(temp_tasklist)  # temp_tasklist carries start_commit=_FAKE_BASE
    assert config.base == _FAKE_BASE


_ROLES = "[roles]\n\tdevelopment = trunk\n"


def _blank(tasklist) -> None:
    text = tasklist.read_text(encoding="utf-8")
    tasklist.write_text(
        text.replace(f'start_commit: "{_FAKE_BASE}"', 'start_commit: ""')
    )


def _strict_git(monkeypatch, top, calls) -> None:
    """Recording fake of ``_git``: unlike ``patch_git`` it fails on any branch but trunk."""
    answers = {
        ("rev-parse", "--show-toplevel"): top,
        ("rev-parse", "HEAD"): _FAKE_HEAD,
        ("merge-base", "HEAD", "trunk"): _FAKE_BASE,
    }

    def fake(cwd, *args):
        calls.append(args)
        if args not in answers:
            raise subprocess.CalledProcessError(128, ["git", *args])
        return answers[args]

    monkeypatch.setattr(config_mod, "_git", fake)


def _repo(tmp_path, roles_text=None) -> str:
    (tmp_path / ".github").mkdir()
    if roles_text is not None:
        (tmp_path / ".github/branch-roles.conf").write_text(roles_text)
    return str(tmp_path)


def test_merge_base_fallback(temp_tasklist, monkeypatch, tmp_path) -> None:
    """No --base AND no frontmatter start_commit -> merge-base of the development role."""
    calls: list = []
    _strict_git(monkeypatch, _repo(tmp_path, _ROLES), calls)
    _blank(temp_tasklist)
    assert _config(temp_tasklist).base == _FAKE_BASE  # via the merge-base fake
    assert ("merge-base", "HEAD", "trunk") in calls  # the configured branch


def test_default_base_follows_roles_in_a_real_repository(tmp_path, monkeypatch) -> None:
    """Fails with a fixed ``integration`` default: this repository has only ``trunk``."""
    for var in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", "/dev/null")
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    root = tmp_path / "repo"
    (root / ".github").mkdir(parents=True)
    (root / ".github/branch-roles.conf").write_text(_ROLES)
    ident = "-c user.name=t -c user.email=t@t -c commit.gpgsign=false".split()

    def git(*args):
        cmd = ["git", "-C", str(root), *ident, *args]
        return subprocess.run(cmd, capture_output=True, text=True)

    for args in (("init", "-b", "trunk"), ("add", "."), ("commit", "-m", "init")):
        assert git(*args).returncode == 0
    assert git("rev-parse", "--verify", "--quiet", "refs/heads/integration").returncode
    tasklist = root / "tasks" / "deep" / "TASK-REAL-0001.md"
    tasklist.parent.mkdir(parents=True)
    tasklist.write_text(
        '---\nid: "TASK-REAL-0001"\ntitle: "real"\nstart_commit: ""\nspec_path: ""\n---\n'
    )
    seen, real = [], config_mod._git
    monkeypatch.setattr(
        config_mod, "_git", lambda cwd, *a: seen.append(a) or real(cwd, *a)
    )
    assert _config(tasklist).base == git("rev-parse", "HEAD").stdout.strip()
    assert ("merge-base", "HEAD", "trunk") in seen


@pytest.mark.parametrize(
    "top, roles_text",
    [("repo", None), ("repo", "# no section\n"), ("", None), (".", None)],
    ids=["no-file", "no-roles-section", "empty-top-level", "relative-top-level"],
)
def test_unresolvable_default_is_base_unresolved(
    temp_tasklist, monkeypatch, tmp_path, top, roles_text
) -> None:
    root = _repo(tmp_path, roles_text)
    _strict_git(monkeypatch, root if top == "repo" else top, [])
    read, real = [], config_mod.roles
    monkeypatch.setattr(
        config_mod, "roles", lambda *a, **k: read.append(a) or real(*a, **k)
    )
    _blank(temp_tasklist)
    with pytest.raises(ValueError, match="^base-unresolved:") as err:
        _config(temp_tasklist)
    assert "--base" in str(err.value) and "start_commit" in str(err.value)
    # A bad top level never reads the live repository's roles file.
    assert bool(read) == (top == "repo") and (
        "branch-roles.conf" in str(err.value)
    ) == (top == "repo")


def test_explicit_base_and_start_commit_need_no_roles_file(
    temp_tasklist, monkeypatch, tmp_path
) -> None:
    """--base and start_commit win with no roles file: only ``rev-parse HEAD`` may run."""
    calls: list = []
    _strict_git(monkeypatch, _repo(tmp_path), calls)
    assert _config(temp_tasklist, base_override=_EXPLICIT).base == _EXPLICIT
    assert _config(temp_tasklist).base == _FAKE_BASE  # start_commit from the tasklist
    assert set(calls) == {("rev-parse", "HEAD")}


def test_caller_base_branch_beats_the_development_role(
    temp_tasklist, monkeypatch, tmp_path
) -> None:
    """A caller-supplied ``base_branch`` wins over the roles file (which names trunk)."""
    calls: list = []
    _strict_git(monkeypatch, _repo(tmp_path, _ROLES), calls)
    _blank(temp_tasklist)
    with pytest.raises(ValueError, match="'elsewhere' did not resolve"):
        _config(temp_tasklist, base_branch="elsewhere")
    assert ("merge-base", "HEAD", "elsewhere") in calls
    assert ("rev-parse", "--show-toplevel") not in calls  # the role was never read


def test_diff_arg_is_single_ref_no_range(temp_tasklist, patch_git) -> None:
    """F3 de-range: the built --diff argument is a SINGLE ref, never a `..` range."""
    config = _config(temp_tasklist, base_override=_EXPLICIT)
    prompt = ReflectRunner(config)._build_prompt()
    parts = prompt.split()
    diff_idx = parts.index("--diff")
    diff_value = parts[diff_idx + 1]
    assert diff_value == _EXPLICIT
    assert ".." not in diff_value


def test_base_override_range_value_stored_verbatim_not_split(
    temp_tasklist, patch_git
) -> None:
    """A range-looking --base value is stored VERBATIM (no split/de-range parsing)."""
    rangelike = f"{_FAKE_BASE}..HEAD"
    config = _config(temp_tasklist, base_override=rangelike)
    # Stored verbatim (the wrapper does not split ranges; corruption-prevention is
    # the generator contract's job per FR-6). This pins the no-`..`-parsing property.
    assert config.base == rangelike


def test_base_with_resume_still_short_circuits_clean_head(
    tmp_path, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    """U7: --base <ref> --resume still short-circuits on a clean matching HEAD.

    --base changes only the audit DIFF scope, not HEAD, so the resume clean-HEAD
    short-circuit (prior reflect_post.head == config.head) still fires -> no launch.
    """
    path = tmp_path / "TASK-RESUME-BASE-0001.md"
    path.write_text(_RESUME_TASKLIST.format(head=_FAKE_HEAD), encoding="utf-8")
    config = _config(path, resume=True, base_override=_EXPLICIT)
    factory = make_claude_process_stub("pass.yaml", rc=0)
    with patch(
        "superclaude.cli.reflect.runner.ClaudeProcess", side_effect=factory
    ) as mock_cls:
        result = ReflectRunner(config).run()
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0
    mock_cls.assert_not_called()  # resume short-circuit fired despite --base
