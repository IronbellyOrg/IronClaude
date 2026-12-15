"""The prep tree against the real version rule of release-testing (promote.sh check).

promote.sh is not source-safe (it runs its dispatcher on load) and its check reads GitHub
through gh, so the tests run ``promote.sh check`` end to end with the harness of
tests/skills/test_release_testing_promote.py: a scratch git repository under tmp_path, a
fake gh and a thin git first on PATH. No network, no write outside tmp_path.

``RELEASE_PREP_PROMOTE_SH`` points the tests at another promote.sh (a scratch copy with a
changed rule, to prove these tests can fail).
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from tests.release_prep.test_check import GOOD, prep
from tests.skills.release_testing_fakes import (
    BASH,
    GIT,
    JQ,
    Result,
    ScratchRepo,
    random_roles,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
REAL_PROMOTE = (
    REPO_ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-release-testing-protocol"
    / "scripts"
    / "promote.sh"
)
PROMOTE = Path(os.environ.get("RELEASE_PREP_PROMOTE_SH", REAL_PROMOTE))

needs_tools = pytest.mark.skipif(
    GIT is None or BASH is None or JQ is None,
    reason="git, bash and jq are all needed to run the promote script",
)


@pytest.fixture()
def repo(tmp_path: Path) -> ScratchRepo:
    return ScratchRepo(tmp_path, random_roles())


def check_prep_tree(repo: ScratchRepo, **changed: str) -> tuple[str, Result]:
    """Commit the prep tree (GOOD, with ``changed`` files replaced) on development and run
    the real ``promote.sh check`` for that commit."""
    sha = repo.commit(
        repo.roles.development, {**GOOD, **changed}, "prep: version 6.2.0"
    )
    res = repo.run(PROMOTE, "check", "--commit", sha, *repo.roles.args())
    return sha, res


def refused_version_not_ready(res: Result) -> str:
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stderr == ""
    assert len(res.lines) == 1, res.stdout
    assert res.line.startswith("REFUSE version_not_ready: "), res.line
    return res.line


@needs_tools
def test_the_prep_tree_passes_the_real_check_version_files(repo: ScratchRepo) -> None:
    sha, res = check_prep_tree(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    tree = repo.git(repo.work, "rev-parse", f"{sha}^{{tree}}")
    assert res.line == f"CHECK_OK commit={sha} version=6.2.0 tree={tree}"


@needs_tools
def test_a_different_pyproject_version_is_version_not_ready(repo: ScratchRepo) -> None:
    _, res = check_prep_tree(repo, **{"pyproject.toml": 'version = "6.1.0"\n'})
    line = refused_version_not_ready(res)
    assert "but pyproject.toml says 6.1.0" in line


@needs_tools
def test_a_non_empty_unreleased_is_version_not_ready(repo: ScratchRepo) -> None:
    changelog = GOOD["CHANGELOG.md"].replace(
        "[Unreleased]\n", "[Unreleased]\n- stray\n"
    )
    _, res = check_prep_tree(repo, **{"CHANGELOG.md": changelog})
    line = refused_version_not_ready(res)
    assert "'## [Unreleased]' still holds entries" in line


@needs_tools
def test_an_existing_tag_is_version_not_ready(repo: ScratchRepo) -> None:
    repo.tag_origin("v6.2.0", repo.base)
    _, res = check_prep_tree(repo)
    line = refused_version_not_ready(res)
    assert "tag v6.2.0 exists" in line


def test_the_same_prep_tree_passes_the_script_check(world, call) -> None:
    prep(world)
    code, last, _ = call("check", "6.2.0", "--pr", "7")
    assert code == 0 and "PREP_MERGED" in last
