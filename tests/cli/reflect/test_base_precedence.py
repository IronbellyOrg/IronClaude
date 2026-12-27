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
from superclaude.cli.reflect.commands import reflect_group
from superclaude.cli.reflect.config import resolve_config
from superclaude.cli.reflect.models import Verdict
from superclaude.cli.reflect.runner import ReflectRunner, _tasklist_digest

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


_SHOW = ("show", "refs/remotes/origin/HEAD:.github/branch-roles.conf")


def _strict_git(monkeypatch, roles_text, calls, merge_base=_FAKE_BASE) -> None:
    """Recording fake of ``_git``: roles come from ``origin/HEAD`` only, and any other call fails."""
    answers = {
        ("rev-parse", "HEAD"): _FAKE_HEAD,
        ("merge-base", "HEAD", "trunk"): merge_base,
    }
    if roles_text is not None:
        answers[_SHOW] = roles_text

    def fake(cwd, *args):
        calls.append(args)
        if args not in answers:
            raise subprocess.CalledProcessError(128, ["git", *args])
        return answers[args]

    monkeypatch.setattr(config_mod, "_git", fake)


def test_merge_base_fallback(temp_tasklist, monkeypatch) -> None:
    """No --base AND no frontmatter start_commit -> merge-base of the development role."""
    calls: list = []
    _strict_git(monkeypatch, _ROLES, calls)
    _blank(temp_tasklist)
    assert _config(temp_tasklist).base == _FAKE_BASE  # via the merge-base fake
    assert ("merge-base", "HEAD", "trunk") in calls  # the configured branch


@pytest.mark.parametrize(
    "feature_roles",
    [_ROLES, "[roles]\n\tdevelopment = HEAD\n", "[roles]\n\tdevelopment = feature\n"],
    ids=["same-roles", "audited-branch-says-HEAD", "audited-branch-names-itself"],
)
def test_default_base_comes_from_the_remote_default_branch(
    tmp_path, monkeypatch, feature_roles
) -> None:
    """The branch being audited cannot choose the default base: trunk's roles file decides."""
    for var in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", "/dev/null")
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    root = tmp_path / "repo"
    (root / ".github").mkdir(parents=True)
    roles_file = root / ".github/branch-roles.conf"
    roles_file.write_text(_ROLES)
    ident = "-c user.name=t -c user.email=t@t -c commit.gpgsign=false".split()

    def git(*args):
        cmd = ["git", "-C", str(root), *ident, *args]
        return subprocess.run(cmd, capture_output=True, text=True)

    def run(*args):
        assert git(*args).returncode == 0, args

    for args in (("init", "-b", "trunk"), ("add", "."), ("commit", "-m", "init")):
        run(*args)
    trunk = git("rev-parse", "HEAD").stdout.strip()
    run("update-ref", "refs/remotes/origin/trunk", trunk)
    run("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/trunk")
    run("switch", "-c", "feature")
    roles_file.write_text(feature_roles)
    (root / "change.txt").write_text("change\n")
    run("add", ".")
    run("commit", "-m", "feature work")
    tasklist = root / "tasks" / "deep" / "TASK-REAL-0001.md"
    tasklist.parent.mkdir(parents=True)
    tasklist.write_text(
        '---\nid: "TASK-REAL-0001"\ntitle: "real"\nstart_commit: ""\nspec_path: ""\n---\n'
    )
    base = _config(tasklist).base
    assert base == trunk != git("rev-parse", "HEAD").stdout.strip()


@pytest.mark.parametrize(
    "shadow_ref",
    ["refs/heads/origin/HEAD", "refs/tags/origin/HEAD", "refs/origin/HEAD"],
    ids=["local-branch", "tag", "refs-origin"],
)
def test_a_local_ref_named_origin_head_cannot_choose_the_audit_base(
    tmp_path, monkeypatch, shadow_ref
) -> None:
    """G3 (issue 1618): a ref spelled ``origin/HEAD`` must not shadow the remote default branch.

    git resolves the short name ``origin/HEAD`` through refs/, refs/tags/ and refs/heads/ before
    refs/remotes/, so the roles file was read from the audited commit and its own role won.
    """
    for var in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", "/dev/null")
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    root = tmp_path / "repo"
    (root / ".github").mkdir(parents=True)
    roles_file = root / ".github/branch-roles.conf"
    roles_file.write_text(_ROLES)  # trunk's roles name the local branch trunk
    ident = "-c user.name=t -c user.email=t@t -c commit.gpgsign=false".split()

    def git(*args):
        cmd = ["git", "-C", str(root), *ident, *args]
        return subprocess.run(cmd, capture_output=True, text=True)

    def run(*args):
        assert git(*args).returncode == 0, args

    for args in (("init", "-b", "trunk"), ("add", "."), ("commit", "-m", "init")):
        run(*args)
    trunk = git("rev-parse", "HEAD").stdout.strip()
    run("update-ref", "refs/remotes/origin/trunk", trunk)
    run("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/trunk")
    run("switch", "-c", "feature")
    roles_file.write_text("[roles]\n\tdevelopment = origin/HEAD\n")
    (root / "change.txt").write_text("change\n")
    run("add", ".")
    run("commit", "-m", "feature work")
    feature = git("rev-parse", "HEAD").stdout.strip()
    run("update-ref", shadow_ref, feature)  # the shadow points at the audited commit
    base = config_mod._resolve_base(root, {})
    assert base == trunk
    assert base != feature
    # the effective input: the diff against the base must still contain the feature's file
    assert "change.txt" in git("diff", "--name-only", base).stdout.split()


@pytest.mark.parametrize(
    "roles_text",
    [None, "# no section\n", "[roles]\n\tdevelopment = HEAD\n"],
    ids=["no-origin-head-file", "no-roles-section", "development-is-HEAD"],
)
def test_unresolvable_default_is_base_unresolved(
    temp_tasklist, monkeypatch, roles_text
) -> None:
    _strict_git(monkeypatch, roles_text, [])
    _blank(temp_tasklist)
    with pytest.raises(ValueError, match="^base-unresolved:") as err:
        _config(temp_tasklist)
    assert "--base" in str(err.value) and "start_commit" in str(err.value)


def test_base_equal_to_head_still_audits_uncommitted_work(
    temp_tasklist, monkeypatch
) -> None:
    """A branch with only uncommitted changes has merge-base == HEAD; that stays valid."""
    _strict_git(monkeypatch, _ROLES, [], merge_base=_FAKE_HEAD)
    _blank(temp_tasklist)
    assert _config(temp_tasklist).base == _FAKE_HEAD


def test_explicit_base_and_start_commit_need_no_roles_file(
    temp_tasklist, monkeypatch
) -> None:
    """--base and start_commit win with no roles file: only ``rev-parse`` may run."""
    calls: list = []
    _strict_git(monkeypatch, None, calls)
    assert _config(temp_tasklist, base_override=_EXPLICIT).base == _EXPLICIT
    assert _config(temp_tasklist).base == _FAKE_BASE  # start_commit from the tasklist
    assert {args[0] for args in calls} == {"rev-parse"}


def test_caller_base_branch_beats_the_development_role(
    temp_tasklist, monkeypatch
) -> None:
    """A caller-supplied ``base_branch`` wins over the roles file (which names trunk)."""
    calls: list = []
    _strict_git(monkeypatch, _ROLES, calls)
    _blank(temp_tasklist)
    with pytest.raises(ValueError, match="'elsewhere' did not resolve"):
        _config(temp_tasklist, base_branch="elsewhere")
    assert ("merge-base", "HEAD", "elsewhere") in calls
    assert _SHOW not in calls  # the role was never read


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


def _record_digest(path) -> None:
    """Give the hand-written prior pass the digest a real write-back stores."""
    line = f'  task_sha256: "{_tasklist_digest(path)}"\n'
    path.write_text(
        path.read_text(encoding="utf-8").replace("  head:", line + "  head:"),
        encoding="utf-8",
    )


def test_base_with_resume_still_short_circuits_clean_head(
    tmp_path, patch_git, patch_runner_env, make_claude_process_stub
) -> None:
    """U7: --base <ref> --resume still short-circuits on a clean matching HEAD.

    --base changes only the audit DIFF scope, not HEAD, so the resume clean-HEAD
    short-circuit (prior reflect_post.head == config.head) still fires -> no launch.
    """
    path = tmp_path / "TASK-RESUME-BASE-0001.md"
    path.write_text(_RESUME_TASKLIST.format(head=_FAKE_HEAD), encoding="utf-8")
    _record_digest(path)
    config = _config(path, resume=True, base_override=_EXPLICIT)
    factory = make_claude_process_stub("pass.yaml", rc=0)
    with patch(
        "superclaude.cli.reflect.runner.ClaudeProcess", side_effect=factory
    ) as mock_cls:
        result = ReflectRunner(config).run()
    assert result.verdict is Verdict.PASS
    assert result.verdict.exit_code == 0
    mock_cls.assert_not_called()  # resume short-circuit fired despite --base


@pytest.mark.parametrize("source", ["--base", "frontmatter"])
def test_option_like_base_is_refused(
    temp_tasklist, patch_git, monkeypatch, cli_runner, source
) -> None:
    """Exit 2, and git never sees the value."""
    import superclaude.cli.reflect.config as config_mod

    seen: list = []
    fake = config_mod._git

    def spy(cwd, *args, **kwargs):
        seen.extend(args)
        return fake(cwd, *args, **kwargs)

    monkeypatch.setattr(config_mod, "_git", spy)
    argv = ["run", str(temp_tasklist), "--dry-run"]
    if source == "--base":
        argv += ["--base", "--output=/tmp/x"]
    else:
        text = temp_tasklist.read_text(encoding="utf-8")
        temp_tasklist.write_text(
            text.replace(f'start_commit: "{_FAKE_BASE}"', 'start_commit: "-x"'),
            encoding="utf-8",
        )

    result = cli_runner.invoke(reflect_group, argv)

    assert result.exit_code == 2
    assert "starts with '-'" in result.output
    assert not {"--output=/tmp/x", "-x"} & set(seen)
