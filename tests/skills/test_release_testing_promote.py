"""Tests for ``scripts/promote.sh`` of the sc-release-testing-protocol skill.

Task 7 covers ``check``: one test per refusal token, the pass case, the usage errors,
the no-write proof and the text checks on the script. Later tasks append the ``run``
and ``merge`` tests to this file and reuse ``tests/skills/release_testing_fakes.py``.

Each test builds a real scratch git repository (a bare ``origin``, a seed clone and a
work clone) in a pytest temporary directory under random role names, and runs the real
script with a fake ``gh`` and a thin ``git`` first on ``PATH``. No network, no real push.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

import pytest

from tests.skills.release_testing_fakes import (
    BASH,
    GIT,
    JQ,
    REPO_SLUG,
    Result,
    ScratchRepo,
    random_roles,
    version_files,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
SCRIPTS_DIR = SKILL_DIR / "scripts"
PROMOTE = SCRIPTS_DIR / "promote.sh"

pytestmark = pytest.mark.skipif(
    GIT is None or BASH is None or JQ is None,
    reason="git, bash and jq are all needed to run the promote script",
)

EM_DASH = chr(0x2014)
EN_DASH = chr(0x2013)


@pytest.fixture()
def repo(tmp_path: Path) -> ScratchRepo:
    return ScratchRepo(tmp_path, random_roles())


def check(
    repo: ScratchRepo,
    commit: str | None = None,
    *,
    drop: str | None = None,
    env: dict[str, str] | None = None,
) -> Result:
    """Run ``promote.sh check`` for ``commit`` (default: the ready candidate)."""
    args = ["check", "--commit", commit or repo.x, *repo.roles.args()]
    if drop is not None:
        i = args.index(drop)
        del args[i : i + 2]
    return repo.run(PROMOTE, *args, env=env)


def refused(res: Result, token: str) -> str:
    """Assert one ``REFUSE <token>:`` line, exit 1, nothing on stderr; return the line."""
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stderr == ""
    assert len(res.lines) == 1, res.stdout
    assert res.line.startswith(f"REFUSE {token}: "), res.line
    return res.line


# The three version_not_ready texts of D3.2, with V and <sha7> filled in.
ENTRIES_TEXT = (
    "REFUSE version_not_ready: on {sha7} pyproject.toml says {v} but "
    "'## [Unreleased]' still holds entries. If the prep PR for {v} is merged and "
    "development moved since, run '/sc:release-prep {v}' (it prints the prep merge sha) "
    "and rerun '/sc:release-testing --commit <that sha>'. If prep is not merged, run "
    "'/sc:release-prep {v}' and merge its PR first."
)
TAG_TEXT = (
    "REFUSE version_not_ready: tag v{v} exists, so no release prep is merged on "
    "{sha7}; start the next release with '/sc:release-prep' (no version prints a "
    "proposal)."
)


# ---------------------------------------------------------------------------
# The pass case
# ---------------------------------------------------------------------------


def test_pass_prints_the_commit_version_and_tree(repo: ScratchRepo) -> None:
    res = check(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    tree = repo.git(repo.work, "rev-parse", f"{repo.x}^{{tree}}")
    assert res.line == f"CHECK_OK commit={repo.x} version=6.2.0 tree={tree}"
    assert res.stderr == ""
    # The one gh call is a read of a path under repos/<R>/, with <R> read from origin.
    assert repo.gh.calls() == [
        ["api", f"repos/{REPO_SLUG}/git/ref/heads/{repo.roles.staging}", "--silent"]
    ]


def test_pass_accepts_a_short_sha_and_a_moved_development(repo: ScratchRepo) -> None:
    repo.commit(repo.roles.development, {"later.txt": "later\n"}, "development moved")
    res = check(repo, repo.x[:9])
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.line.startswith(f"CHECK_OK commit={repo.x} ")


def test_pass_after_an_earlier_promotion_only(repo: ScratchRepo) -> None:
    """Staging holding an earlier promotion adds nothing: the merged tree is X's."""
    earlier = repo.commit(
        repo.roles.development, {"earlier.txt": "e\n"}, "earlier candidate"
    )
    repo.push_branch(repo.roles.staging, earlier)
    repo.commit(repo.roles.development, version_files("6.3.0"), "prep 6.3.0")
    later = repo.git(repo.seed, "rev-parse", "HEAD")
    res = check(repo, later)
    assert res.code == 0, (res.stdout, res.stderr)
    assert " version=6.3.0 " in res.line


# ---------------------------------------------------------------------------
# One test per refusal token
# ---------------------------------------------------------------------------


def test_no_staging_when_the_remote_has_no_such_branch(repo: ScratchRepo) -> None:
    repo.delete_remote_branch(repo.roles.staging)  # the clone still holds a stale copy
    repo.gh_staging_exists(False)
    refused(check(repo), "no_staging")


def test_gh_failed_when_the_staging_read_fails_for_another_reason(
    repo: ScratchRepo,
) -> None:
    repo.gh.fail(r"api repos/", stderr="gh: Server Error (HTTP 500)")
    line = refused(check(repo), "gh_failed")
    assert "HTTP 500" in line


def test_gh_failed_when_gh_is_told_to_fail_every_call(repo: ScratchRepo) -> None:
    repo.gh.fail_all("gh: could not reach the server")
    refused(check(repo), "gh_failed")


def test_not_on_development_for_a_commit_on_another_branch(repo: ScratchRepo) -> None:
    side = repo.commit(
        "side-" + repo.roles.release, {"side.txt": "s\n"}, "side work", start=repo.base
    )
    refused(check(repo, side), "not_on_development")


def test_not_on_development_for_an_unknown_commit(repo: ScratchRepo) -> None:
    refused(check(repo, "0123456789abcdef"), "not_on_development")


def test_already_on_staging(repo: ScratchRepo) -> None:
    repo.push_branch(repo.roles.staging, repo.x)
    line = refused(check(repo), "already_on_staging")
    assert "nothing to promote" in line


def test_version_not_ready_entries_case(repo: ScratchRepo) -> None:
    sha = repo.commit(
        repo.roles.development,
        version_files("6.2.0", unreleased=("a new change",)),
        "change after prep",
    )
    line = refused(check(repo, sha), "version_not_ready")
    assert line == ENTRIES_TEXT.format(sha7=sha[:7], v="6.2.0")
    assert "/sc:release-prep 6.2.0" in line
    assert "--commit <that sha>" in line


@pytest.mark.parametrize("how", ["on origin", "injected ls-remote"])
def test_version_not_ready_tag_case(repo: ScratchRepo, how: str) -> None:
    env = None
    if how == "on origin":
        repo.tag_origin("v6.2.0", repo.x)
    else:
        env = {"FAKE_GIT_LS_REMOTE": f"{repo.x}\trefs/tags/v6.2.0"}
    line = refused(check(repo, env=env), "version_not_ready")
    assert line == TAG_TEXT.format(sha7=repo.x[:7], v="6.2.0")
    assert "/sc:release-prep" in line
    assert "--commit" not in line


def test_the_tag_case_wins_when_entries_and_the_tag_both_apply(
    repo: ScratchRepo,
) -> None:
    """A tagged version with new entries is the next release, not an open prep."""
    sha = repo.commit(
        repo.roles.development,
        version_files("6.2.0", unreleased=("next change",)),
        "work after the tagged release",
    )
    repo.tag_origin("v6.2.0", repo.x)
    line = refused(check(repo, sha), "version_not_ready")
    assert line == TAG_TEXT.format(sha7=sha[:7], v="6.2.0")


@pytest.mark.parametrize(
    ("changed", "name"),
    [
        (
            {"src/superclaude/__init__.py": '__version__ = "6.2.1"\n'},
            "src/superclaude/__init__.py",
        ),
        (
            {"CHANGELOG.md": version_files("6.3.0")["CHANGELOG.md"]},
            "CHANGELOG.md",
        ),
    ],
)
def test_version_not_ready_file_case(
    repo: ScratchRepo, changed: dict[str, str | None], name: str
) -> None:
    sha = repo.commit(repo.roles.development, changed, "versions drift apart")
    line = refused(check(repo, sha), "version_not_ready")
    assert f"on {sha[:7]} {name} says " in line
    assert "but pyproject.toml says 6.2.0" in line
    assert "'/sc:release-prep 6.2.0'" in line
    assert "--commit" not in line
    other = {"CHANGELOG.md", "src/superclaude/__init__.py"} - {name}
    assert not any(o in line for o in other)


def test_staging_differs_when_staging_holds_a_fix_development_lacks(
    repo: ScratchRepo,
) -> None:
    repo.commit(repo.roles.staging, {"fix.txt": "a fix\n"}, "fix on staging only")
    line = refused(check(repo), "staging_differs")
    assert "open a pull request from staging into development" in line


def test_staging_differs_when_the_merge_conflicts(repo: ScratchRepo) -> None:
    repo.commit(
        repo.roles.staging,
        {"pyproject.toml": '[project]\nname = "demo"\nversion = "6.1.1"\n'},
        "fix that touches the version line",
    )
    line = refused(check(repo), "staging_differs")
    assert "conflicts" in line


def test_release_not_contained(repo: ScratchRepo) -> None:
    repo.commit(repo.roles.release, {"hotfix.txt": "h\n"}, "release only change")
    line = refused(check(repo), "release_not_contained")
    assert repo.roles.release in line


@pytest.mark.parametrize(
    "version", ["git version 2.37.9", "git version 1.9.0", "git version x"]
)
def test_git_old(repo: ScratchRepo, version: str) -> None:
    res = check(repo, env={"FAKE_GIT_VERSION": version})
    refused(res, "git_old")
    # It stops before the first read of the remote.
    assert not [c for c in repo.git_calls() if c[0] in {"fetch", "ls-remote"}]
    assert repo.gh.calls() == []


@pytest.mark.parametrize(
    "version", ["git version 2.38.0", "git version 2.47.3 (Apple)"]
)
def test_git_new_enough_passes(repo: ScratchRepo, version: str) -> None:
    res = check(repo, env={"FAKE_GIT_VERSION": version})
    assert res.code == 0, (res.stdout, res.stderr)


def test_git_failed_when_the_fetch_fails(repo: ScratchRepo) -> None:
    refused(check(repo, env={"FAKE_GIT_FAIL_SUBCOMMAND": "fetch"}), "git_failed")


def test_git_failed_when_the_tag_listing_fails(repo: ScratchRepo) -> None:
    refused(check(repo, env={"FAKE_GIT_LS_REMOTE": "FAIL"}), "git_failed")


@pytest.mark.parametrize("url", ["none", "/srv/not/a/github/url", "git@example.com:x"])
def test_no_origin_when_the_origin_url_is_not_github(
    repo: ScratchRepo, url: str
) -> None:
    refused(check(repo, env={"FAKE_ORIGIN_URL": url}), "no_origin")


def test_the_repository_is_read_from_the_url_of_origin(repo: ScratchRepo) -> None:
    repo.gh.on(r"repos/other/place/", stdout="")
    check(repo, env={"FAKE_ORIGIN_URL": "https://github.com/other/place.git"})
    assert repo.gh.calls()[0][1].startswith("repos/other/place/")


# ---------------------------------------------------------------------------
# Usage errors
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "drop", ["--commit", "--development", "--staging", "--release"]
)
def test_a_missing_argument_is_a_usage_error(repo: ScratchRepo, drop: str) -> None:
    res = check(repo, drop=drop)
    assert res.code == 2
    assert res.stdout == ""
    assert f"missing {drop}" in res.stderr
    assert "usage:" in res.stderr
    # Nothing is read before the arguments are known.
    assert repo.git_calls() == []
    assert repo.gh.calls() == []


@pytest.mark.parametrize(
    "argv",
    [
        [],
        ["frobnicate"],
        ["check", "--bogus", "x"],
        ["check", "--pr", "3"],
        ["check", "--commit"],
        ["check", "--commit", "not-hex"],
        ["check", "--commit", "abc"],
        ["check", "--development", "--staging"],
        ["check", "--development", "-x", "--staging", "s", "--release", "r"],
        ["check", "--development", "a..b", "--staging", "s", "--release", "r"],
        ["check", "--development", "", "--staging", "s", "--release", "r"],
    ],
)
def test_bad_arguments_are_a_usage_error(repo: ScratchRepo, argv: list[str]) -> None:
    res = repo.run(PROMOTE, *argv)
    assert res.code == 2, (res.stdout, res.stderr)
    assert res.stdout == ""
    assert "usage:" in res.stderr
    assert repo.git_calls() == []


# ---------------------------------------------------------------------------
# check writes nothing
# ---------------------------------------------------------------------------

READ_ONLY_GIT = {
    "--version",
    "remote",
    "fetch",
    "rev-parse",
    "merge-base",
    "merge-tree",
    "show",
    "ls-remote",
}
GH_WRITE_FLAGS = {"-X", "--method", "-f", "-F", "--field", "--raw-field", "--input"}


@pytest.mark.parametrize("outcome", ["pass", "refusal"])
def test_check_creates_or_moves_no_ref_and_writes_no_remote(
    repo: ScratchRepo, outcome: str
) -> None:
    if outcome == "refusal":
        repo.commit(repo.roles.staging, {"fix.txt": "f\n"}, "fix on staging only")
    # A tag that only origin has: a plain 'git fetch' would follow it into refs/tags/.
    repo.tag_origin("v0.0.1", repo.base)
    repo.fetch()  # the clone is fetched first, so check's own fetch changes nothing
    before_local = repo.local_refs()
    before_remote = repo.remote_refs()
    before_remote_tracking = repo.git(
        repo.work, "for-each-ref", "--format=%(refname) %(objectname)", "refs/remotes/"
    )
    res = check(repo)
    assert res.code == (0 if outcome == "pass" else 1), (res.stdout, res.stderr)
    assert repo.local_refs() == before_local
    assert not any(r.startswith("refs/tags/") for r in repo.local_refs()), (
        "check must not fetch tags"
    )
    assert repo.remote_refs() == before_remote
    assert (
        repo.git(
            repo.work,
            "for-each-ref",
            "--format=%(refname) %(objectname)",
            "refs/remotes/",
        )
        == before_remote_tracking
    )
    assert repo.git(repo.work, "status", "--porcelain") == ""
    # Only read-only git subcommands ran, and the gh calls were plain reads.
    assert {c[0] for c in repo.git_calls()} <= READ_ONLY_GIT
    for call in repo.gh.calls():
        assert call[0] == "api"
        assert not GH_WRITE_FLAGS & set(call)
        assert call[1].startswith(f"repos/{REPO_SLUG}/")


# ---------------------------------------------------------------------------
# Text checks on the script and the harness
# ---------------------------------------------------------------------------

# Built by joining so that this file does not type the words it forbids.
BRANCH_WORDS = ["integ" + "ration", "mas" + "ter", "ma" + "in"]
BANNED_FLAGS = [
    "--" + w for w in ("ad" + "min", "squ" + "ash", "reb" + "ase", "au" + "to")
]
BANNED_FLAGS.append("--delete-" + "branch")

HARNESS_FILES = [
    Path(__file__).with_name("release_testing_fakes.py"),
    Path(__file__),
]


def script_files() -> list[Path]:
    return sorted(p for p in SCRIPTS_DIR.iterdir() if p.is_file())


def test_promote_is_executable_and_has_a_shebang() -> None:
    assert os.access(PROMOTE, os.X_OK)
    assert PROMOTE.read_text(encoding="utf-8").startswith("#!/bin/bash\n")


def test_no_file_types_a_branch_name() -> None:
    pattern = re.compile(r"\b(" + "|".join(BRANCH_WORDS) + r")\b")
    for path in [*script_files(), *HARNESS_FILES]:
        hits = pattern.findall(path.read_text(encoding="utf-8"))
        assert not hits, (path.name, hits)
    # A remote ref is always built from a variable, never from a typed name.
    for path in script_files():
        text = path.read_text(encoding="utf-8")
        assert not re.search(r"origin/[A-Za-z0-9]", text), path.name


def test_no_script_holds_a_banned_flag() -> None:
    for path in script_files():
        text = path.read_text(encoding="utf-8")
        for flag in BANNED_FLAGS:
            assert flag not in text, (path.name, flag)


def test_no_script_reads_the_identity_file() -> None:
    for path in script_files():
        text = path.read_text(encoding="utf-8")
        assert "branch-roles" not in text, path.name
        assert ".github/" not in text, path.name


def test_scripts_name_no_source_tree_path_and_no_dashes() -> None:
    for path in [*script_files(), *HARNESS_FILES]:
        text = path.read_text(encoding="utf-8")
        assert EM_DASH not in text and EN_DASH not in text, path.name
    for path in script_files():
        assert "src/superclaude/skills" not in path.read_text(encoding="utf-8")


def test_every_gh_call_reads_a_repos_path_of_origin() -> None:
    text = PROMOTE.read_text(encoding="utf-8")
    # A call is a line that runs gh: at the start of a command or inside $( ).
    calls = [
        line
        for line in text.splitlines()
        if re.search(r"(^\s*|\$\(|\|\s*)gh\s", line)
        and not line.lstrip().startswith("#")
    ]
    assert calls, "promote.sh should call gh"
    for line in calls:
        assert 'gh api "repos/$R/' in line, line


def test_the_fixture_roles_are_not_typed_in_the_script() -> None:
    text = PROMOTE.read_text(encoding="utf-8")
    roles = random_roles()
    for value in (roles.development, roles.staging, roles.release):
        assert value not in text
