"""Tests for ``scripts/promote.sh`` of the sc-release-testing-protocol skill.

Task 7 covers ``check``: one test per refusal token, the pass case, the usage errors,
the no-write proof and the text checks on the script. Later tasks append the ``run``
and ``merge`` tests to this file and reuse ``tests/skills/release_testing_fakes.py``.

Each test builds a real scratch git repository (a bare ``origin``, a seed clone and a
work clone) in a pytest temporary directory under random role names, and runs the real
script with a fake ``gh`` and a thin ``git`` first on ``PATH``. No network, no real push.
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import sys
import time
from pathlib import Path

import pytest

from tests.skills.release_testing_fakes import (
    BASH,
    GIT,
    JQ,
    REPO_SLUG,
    UPSTREAM_ORIGIN_URL,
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
    "development moved since, pass the merge commit of that pull request as --commit "
    "(the prep check at the start of /sc:release-testing prints it). If prep is not "
    "merged, run '/sc:release-prep {v}' and merge its PR first."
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
    assert "pass the merge commit of that pull request as --commit" in line


def _release_prep_module():
    """Load scripts/release_prep.py under its own name (it is not a package)."""
    path = REPO_ROOT / "scripts" / "release_prep.py"
    spec = importlib.util.spec_from_file_location("release_prep_for_promote", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.parametrize(
    "body",
    ["", "### Added\n", "<!-- nothing yet -->\n", "- one entry\n"],
    ids=["empty", "heading-only", "comment-only", "one-entry"],
)
def test_unreleased_rule_matches_release_prep(repo: ScratchRepo, body: str) -> None:
    """promote.sh refuses exactly where release_prep says [Unreleased] is not empty."""
    changelog = version_files("6.2.0")["CHANGELOG.md"].replace(
        "## [Unreleased]\n\n", f"## [Unreleased]\n\n{body}\n", 1
    )
    sha = repo.commit(
        repo.roles.development,
        {"CHANGELOG.md": changelog, "note.txt": "n\n"},
        "changelog variant",
    )
    ok, _ = _release_prep_module()._leg_unreleased_empty({"get": lambda _p: changelog})
    res = check(repo, sha)
    if ok:
        assert res.code == 0, (res.stdout, res.stderr)
    else:
        line = refused(res, "version_not_ready")
        assert line == ENTRIES_TEXT.format(sha7=sha[:7], v="6.2.0")


def test_promote_and_release_count_unreleased_lines_by_the_same_predicate() -> None:
    """The awk of promote.sh and of release.sh both count every non-blank line."""
    release = (
        REPO_ROOT / "src/superclaude/skills/sc-release-protocol/scripts/release.sh"
    ).read_text(encoding="utf-8")
    promote = PROMOTE.read_text(encoding="utf-8")
    rel = [
        ln.strip()
        for ln in release.splitlines()
        if ln.strip().startswith("found && NF")
    ]
    pro = [
        ln.strip() for ln in promote.splitlines() if ln.strip().startswith("in_u && NF")
    ]
    assert rel == ["found && NF { n++ }"], rel
    assert pro == ["in_u && NF { n++ }"], pro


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


def test_gh_failed_when_the_fetch_fails(repo: ScratchRepo) -> None:
    refused(check(repo, env={"FAKE_GIT_FAIL_SUBCOMMAND": "fetch"}), "gh_failed")


def test_gh_failed_when_the_tag_listing_fails(repo: ScratchRepo) -> None:
    refused(check(repo, env={"FAKE_GIT_LS_REMOTE": "FAIL"}), "gh_failed")


@pytest.mark.parametrize("url", ["none", "/srv/not/a/github/url", "git@example.com:x"])
def test_no_origin_when_the_origin_url_is_not_github(
    repo: ScratchRepo, url: str
) -> None:
    refused(check(repo, env={"FAKE_ORIGIN_URL": url}), "no_origin")


@pytest.mark.parametrize(
    "url",
    [
        UPSTREAM_ORIGIN_URL,
        UPSTREAM_ORIGIN_URL + ".git",
        "git@github.com:superclaude-org/superclaude_framework.git",
        "ssh://git@github.com/SUPERCLAUDE-ORG/SuperClaude_Framework",
    ],
)
def test_upstream_origin_when_the_origin_is_the_public_upstream_project(
    repo: ScratchRepo, url: str
) -> None:
    line = refused(check(repo, env={"FAKE_ORIGIN_URL": url}), "upstream_origin")
    assert "upstream" in line
    assert repo.gh.calls() == []  # nothing was asked of GitHub


def test_a_fork_of_the_upstream_project_is_not_the_upstream_origin(
    repo: ScratchRepo,
) -> None:
    repo.gh.on(r"repos/someone/SuperClaude_Framework/", stdout="")
    res = check(
        repo,
        env={"FAKE_ORIGIN_URL": "https://github.com/someone/SuperClaude_Framework"},
    )
    assert res.code == 0, (res.stdout, res.stderr)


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
        # Either a gh api path under repos/<R>/ or a command that carries --repo <R>.
        assert 'gh api "repos/$R/' in line or '--repo "$R"' in line, line


def test_the_fixture_roles_are_not_typed_in_the_script() -> None:
    text = PROMOTE.read_text(encoding="utf-8")
    roles = random_roles()
    for value in (roles.development, roles.staging, roles.release):
        assert value not in text


# ---------------------------------------------------------------------------
# run (Task 8)
# ---------------------------------------------------------------------------

PARENT = "41"
PR_NUMBER = 7
PR_URL = f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}"
MERGE_CALL = rf"^pr merge {PR_NUMBER} "
# A short bound and interval, so the 30 minute wait of the real script takes a moment.
POLL_BOUND = "0.6"
POLL_INTERVAL = "0.1"


def bookmark(repo: ScratchRepo) -> str:
    return f"promote-{repo.x[:7]}"


def poll_json(
    head: str,
    state: str = "clean",
    workflows: tuple[str, ...] = ("Tests",),
    bucket: str = "pass",
) -> dict:
    """One line of poll-ci-checks.sh output."""
    return {
        "pr": PR_NUMBER,
        "head_sha": head,
        "source": "ci",
        "state": state,
        "checks": [
            {"name": "unit", "state": "X", "bucket": bucket, "link": "", "workflow": w}
            for w in workflows
        ],
        "merge_state": {"mergeable": "MERGEABLE", "status": "CLEAN"},
    }


class Poll:
    """A fake poll-ci-checks.sh that answers its i-th call with ``outputs[i]``."""

    def __init__(
        self, repo: ScratchRepo, outputs: list[dict], delay: float = 0
    ) -> None:
        """``delay``: seconds each fake poll itself takes before it answers."""
        self.dir = repo.root / "poll"
        self.dir.mkdir()
        for i, out in enumerate(outputs):
            (self.dir / f"poll-{i}.json").write_text(json.dumps(out), encoding="utf-8")
        self.script = self.dir / "poll.sh"
        self.script.write_text(
            "#!/bin/bash\n"
            f"sleep {delay}\n"
            'dir=$(dirname "$0")\n'
            'n=$(cat "$dir/count" 2>/dev/null || echo 0)\n'
            'echo $((n + 1)) > "$dir/count"\n'
            'printf \'%s\\n\' "$*" >> "$dir/args"\n'
            'f="$dir/poll-$n.json"\n'
            '[ -f "$f" ] || f=$(ls "$dir"/poll-*.json | sort -V | tail -n 1)\n'
            'cat "$f"\n',
            encoding="utf-8",
        )
        self.script.chmod(0o755)

    def env(self) -> dict[str, str]:
        return {
            "RELEASE_TESTING_POLL_SCRIPT": str(self.script),
            "RELEASE_TESTING_POLL_BOUND": POLL_BOUND,
            "RELEASE_TESTING_POLL_INTERVAL": POLL_INTERVAL,
        }

    @property
    def count(self) -> int:
        path = self.dir / "count"
        return int(path.read_text(encoding="utf-8")) if path.exists() else 0

    @property
    def args(self) -> list[str]:
        path = self.dir / "args"
        return path.read_text(encoding="utf-8").splitlines() if path.exists() else []


def view_json(
    state: str, head: str, review: str, merge: str | None, base: str = ""
) -> dict:
    """One ``gh pr view`` answer; ``base`` (the pull request's base branch) is optional."""
    return {
        "state": state,
        "headRefOid": head,
        "reviewDecision": review,
        "mergeCommit": {"oid": merge} if merge else None,
        "url": PR_URL,
        **({"baseRefName": base} if base else {}),
    }


def gh_pr(
    repo: ScratchRepo,
    *,
    state: str = "OPEN",
    head: str | None = None,
    review: str = "APPROVED",
    merge: str | None = None,
    listed: bool = True,
) -> None:
    """Teach the fake gh the pull request of the bookmark (or that there is none)."""
    row = {"number": PR_NUMBER, "state": state, "url": PR_URL}
    repo.gh.on(r"^pr list ", stdout=[row] if listed else [])
    repo.gh.on(
        rf"^pr view {PR_NUMBER} ",
        stdout=view_json(state, head or repo.x, review, merge, repo.roles.staging),
    )


def gh_merge_flow(
    repo: ScratchRepo, merge: str, *, head: str | None = None, review: str = "APPROVED"
) -> None:
    """An open pull request that the fake ``gh pr merge`` really merges (lands ``merge``)."""
    gh_pr(repo, head=head, review=review)
    repo.gh.on(MERGE_CALL, run=repo.land_commands(merge))
    repo.gh.on(
        rf"^pr view {PR_NUMBER} ",
        stdout=view_json("MERGED", head or repo.x, review, merge, repo.roles.staging),
        after=MERGE_CALL,
    )


def run_cmd(
    repo: ScratchRepo,
    poll: Poll | None = None,
    *,
    drop: str | None = None,
    env: dict[str, str] | None = None,
) -> Result:
    args = ["run", "--parent", PARENT, "--commit", repo.x, *repo.roles.args()]
    if drop is not None:
        i = args.index(drop)
        del args[i : i + 2]
    return repo.run(PROMOTE, *args, env={**(poll.env() if poll else {}), **(env or {})})


def run_refused(res: Result, token: str) -> str:
    """Assert that ``run`` ended on a ``REFUSE <token>:`` line (its last), exit 1."""
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stderr == ""
    assert res.lines[-1].startswith(f"REFUSE {token}: "), res.stdout
    assert [x for x in res.lines if x.startswith("REFUSE")] == [res.lines[-1]]
    return res.lines[-1]


def merge_calls(repo: ScratchRepo) -> list[list[str]]:
    return [c for c in repo.gh.calls() if c[:2] == ["pr", "merge"]]


def checkout_path(res: Result) -> str:
    """The temporary checkout, from the line the script prints for it."""
    for line in res.lines:
        if line.startswith(("done checkout path=", "already_final checkout path=")):
            return line.split("path=", 1)[1]
    raise AssertionError(res.stdout)


def bookmark_on_origin(repo: ScratchRepo) -> bool:
    return any(
        r.startswith(f"refs/heads/{bookmark(repo)} ") for r in repo.remote_refs()
    )


def checkout_exists(repo: ScratchRepo) -> bool:
    listing = repo.git(repo.work, "worktree", "list", "--porcelain")
    return f"branch refs/heads/{bookmark(repo)}" in listing.splitlines()


def assert_kept(repo: ScratchRepo, path: str) -> None:
    assert bookmark_on_origin(repo)
    assert checkout_exists(repo)
    assert Path(path).is_dir()


def assert_gone(repo: ScratchRepo, path: str) -> None:
    assert not bookmark_on_origin(repo)
    assert not checkout_exists(repo)
    assert not Path(path).exists()


def test_run_pushes_the_bookmark_and_prints_next_open_pr(repo: ScratchRepo) -> None:
    gh_pr(repo, listed=False)
    owner_branch = repo.git(repo.work, "symbolic-ref", "--short", "HEAD")
    res = run_cmd(repo)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.stderr == ""
    path = checkout_path(res)
    i = res.lines.index("NEXT open_pr")
    # One pr-submit line follows and it carries the checkout as --worktree: no cd line.
    assert not [ln for ln in res.lines if ln.startswith("cd ")], res.stdout
    submit = res.lines[i + 1]
    assert submit.startswith(
        f"/sc:pr-submit --monitor 3 --frozen-head --worktree {path} "
        f"--head {bookmark(repo)} --base {repo.roles.staging} "
    )
    assert f"Parent: #{PARENT}" in submit
    # The review log must outlive the checkout that step_cleanup removes (row R1 reads it).
    assert f" --output-dir {path}-pr-monitor " in submit
    assert not f"{path}-pr-monitor".startswith(f"{path}/")
    assert_kept(repo, path)
    tip = [
        r for r in repo.remote_refs() if r.startswith(f"refs/heads/{bookmark(repo)} ")
    ]
    assert tip == [f"refs/heads/{bookmark(repo)} {repo.x}"]
    # The checkout is made as D3.3 says, and the owner's checkout is never switched.
    assert ["worktree", "add", "-b", bookmark(repo), path, repo.x] in repo.git_calls()
    assert repo.git(repo.work, "symbolic-ref", "--short", "HEAD") == owner_branch
    assert repo.git(repo.work, "status", "--porcelain") == ""
    assert merge_calls(repo) == []


def test_run_twice_before_the_pull_request_repeats_no_write(repo: ScratchRepo) -> None:
    gh_pr(repo, listed=False)
    first = run_cmd(repo)
    before = repo.remote_refs()
    pushes = [c for c in repo.git_calls() if c[0] == "push"]
    second = run_cmd(repo)
    assert second.code == 1
    path = checkout_path(first)
    assert (
        f"already_final bookmark branch={bookmark(repo)} commit={repo.x}"
        in second.lines
    )
    assert f"already_final checkout path={path}" in second.lines
    assert "NEXT open_pr" in second.lines
    assert repo.remote_refs() == before
    assert [c for c in repo.git_calls() if c[0] == "push"] == pushes
    assert len([c for c in repo.git_calls() if c[:2] == ["worktree", "add"]]) == 1


def test_run_refuses_red_checks_and_keeps_the_bookmark(repo: ScratchRepo) -> None:
    gh_pr(repo)
    poll = Poll(repo, [poll_json(repo.x, "findings", bucket="fail")])
    res = run_cmd(repo, poll)
    line = run_refused(res, "checks_not_green")
    assert "red" in line and "(unit)" in line
    assert bookmark_on_origin(repo) and checkout_exists(repo)
    assert merge_calls(repo) == []


def test_run_refuses_when_no_tests_run_is_listed(repo: ScratchRepo) -> None:
    gh_pr(repo)
    poll = Poll(repo, [poll_json(repo.x, "clean", workflows=("Lint",))])
    res = run_cmd(repo, poll)
    line = run_refused(res, "checks_not_green")
    assert "Tests" in line
    assert poll.count > 1, "the loop should poll until its bound"
    assert bookmark_on_origin(repo) and checkout_exists(repo)
    assert merge_calls(repo) == []


def test_run_polls_the_pr_of_origin_until_the_checks_are_clean(
    repo: ScratchRepo,
) -> None:
    gh_pr(repo, review="REVIEW_REQUIRED")
    poll = Poll(repo, [poll_json(repo.x, "polling"), poll_json(repo.x, "clean")])
    run_cmd(repo, poll)
    assert poll.count == 2
    assert poll.args == [f"--pr {PR_NUMBER} --repo {REPO_SLUG}"] * 2


def test_the_ci_wait_is_bounded_by_wall_time_not_by_attempts(
    repo: ScratchRepo,
) -> None:
    """Each fake poll takes 1 s, the bound is 2 s: counting attempts (4) would wait 5 s or more."""
    gh_pr(repo)
    poll = Poll(repo, [poll_json(repo.x, "polling")], delay=1)
    env = {
        **poll.env(),
        "RELEASE_TESTING_POLL_BOUND": "2",
        "RELEASE_TESTING_POLL_INTERVAL": "0.5",
    }
    began = time.monotonic()
    res = run_cmd(repo, env=env)
    took = time.monotonic() - began
    line = run_refused(res, "checks_not_green")
    assert poll.count == 2, "stops after the poll that passes the bound"
    assert took < 2 + 1 + 1.5, f"took {took:.1f}s: more than the bound plus one poll"
    waited = re.search(r"after waiting (\d+) seconds \(the bound is 2\)", line)
    assert waited and 2 <= int(waited.group(1)) <= 4, line


def test_the_ci_wait_always_makes_one_poll(repo: ScratchRepo) -> None:
    gh_pr(repo, review="REVIEW_REQUIRED")
    poll = Poll(repo, [poll_json(repo.x)], delay=1)
    env = {**poll.env(), "RELEASE_TESTING_POLL_BOUND": "0"}
    res = run_cmd(repo, env=env)
    assert poll.count == 1
    assert f"WAITING needs_approval pr={PR_NUMBER}" in res.lines


def test_a_rerun_with_an_open_pull_request_prints_already_final_open_pr_once(
    repo: ScratchRepo,
) -> None:
    gh_pr(repo, review="REVIEW_REQUIRED")
    poll = Poll(repo, [poll_json(repo.x)])
    res = run_cmd(repo, poll)
    assert res.lines.count(f"already_final open_pr pr={PR_NUMBER}") == 1, res.stdout
    assert "NEXT open_pr" not in res.lines
    assert res.lines.index(f"already_final open_pr pr={PR_NUMBER}") < res.lines.index(
        f"WAITING needs_approval pr={PR_NUMBER}"
    )


@pytest.mark.parametrize("where", ["pull request", "poll"])
def test_run_refuses_a_moved_head(repo: ScratchRepo, where: str) -> None:
    other = repo.base
    if where == "pull request":
        gh_pr(repo, head=other)
        poll = Poll(repo, [poll_json(repo.x)])
    else:
        gh_pr(repo)
        poll = Poll(repo, [poll_json(other)])
    res = run_cmd(repo, poll)
    line = run_refused(res, "pr_head_moved")
    assert other[:7] in line
    assert bookmark_on_origin(repo) and checkout_exists(repo)
    assert merge_calls(repo) == []
    if where == "pull request":
        assert poll.count == 0, "a moved head is refused before any wait"


@pytest.mark.parametrize("review", ["REVIEW_REQUIRED", "CHANGES_REQUESTED", ""])
def test_run_waits_for_an_approval_and_never_merges(
    repo: ScratchRepo, review: str
) -> None:
    gh_pr(repo, review=review)
    poll = Poll(repo, [poll_json(repo.x)])
    res = run_cmd(repo, poll)
    assert res.code == 1, (res.stdout, res.stderr)
    assert f"WAITING needs_approval pr={PR_NUMBER}" in res.lines
    assert not any(line.startswith(("REFUSE", "PROMOTED")) for line in res.lines)
    assert bookmark_on_origin(repo) and checkout_exists(repo)
    assert merge_calls(repo) == []
    # The script never approves: every gh call is a read (the repeated check reads one api path).
    for call in repo.gh.calls():
        assert call[:2] in (["pr", "list"], ["pr", "view"]) or (
            call[0] == "api" and not GH_WRITE_FLAGS & set(call)
        ), call


def test_run_merges_verifies_and_cleans_up(repo: ScratchRepo) -> None:
    m = repo.make_merge()
    gh_merge_flow(repo, m)
    poll = Poll(repo, [poll_json(repo.x, "polling"), poll_json(repo.x)])
    res = run_cmd(repo, poll)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.stderr == ""
    assert res.lines[-1] == f"PROMOTED commit={m} source={repo.x} pr={PR_NUMBER}"
    assert f"MERGED pr={PR_NUMBER} commit={m} head={repo.x}" in res.lines
    # The exact merge line, pinned to the head, and no other flag anywhere.
    assert merge_calls(repo) == [
        [
            "pr",
            "merge",
            str(PR_NUMBER),
            "--repo",
            REPO_SLUG,
            "--merge",
            "--match-head-commit",
            repo.x,
        ]
    ]
    used = {arg for call in repo.gh.calls() for arg in call}
    assert not used & set(BANNED_FLAGS)
    for call in repo.gh.calls():
        assert "--repo" in call or call[1].startswith(f"repos/{REPO_SLUG}/"), call
    # The merge commit is on staging with X as second parent and the tree of X.
    assert repo.git(repo.work, "rev-parse", f"{m}^2") == repo.x
    assert repo.git(repo.work, "rev-parse", f"{m}^{{tree}}") == repo.git(
        repo.work, "rev-parse", f"{repo.x}^{{tree}}"
    )
    # The bookmark and the checkout are gone, the local branch with them.
    assert not bookmark_on_origin(repo)
    assert not checkout_exists(repo)
    assert not Path(repo.tmp / f"promote-{repo.x[:7]}").exists()
    assert not [p for p in repo.tmp.iterdir() if p.name.startswith("promote-")]
    assert not repo.git(repo.work, "branch", "--list", bookmark(repo))
    assert ["push", "origin", "--delete", bookmark(repo)] in repo.git_calls()


def test_the_merge_checkout_and_bookmark_exist_until_the_merge(
    repo: ScratchRepo,
) -> None:
    """A run stopped before the merge keeps both; the run that merges removes both."""
    gh_pr(repo, review="REVIEW_REQUIRED")
    poll = Poll(repo, [poll_json(repo.x)])
    waiting = run_cmd(repo, poll)
    path = checkout_path(waiting)
    assert_kept(repo, path)
    m = repo.make_merge()
    gh_merge_flow(repo, m)
    done = run_cmd(repo, poll)
    assert done.code == 0, (done.stdout, done.stderr)
    assert (
        f"already_final bookmark branch={bookmark(repo)} commit={repo.x}" in done.lines
    )
    assert checkout_path(done) == path
    assert done.lines[-1].startswith("PROMOTED ")
    assert_gone(repo, path)


@pytest.mark.parametrize("leftovers", [True, False])
def test_a_pull_request_merged_by_hand_is_already_final(
    repo: ScratchRepo, leftovers: bool
) -> None:
    path = ""
    if leftovers:
        gh_pr(repo, listed=False)
        path = checkout_path(run_cmd(repo))
        assert_kept(repo, path)
    m = repo.make_merge()
    repo.land(m)
    gh_pr(repo, state="MERGED", merge=m)
    poll = Poll(repo, [poll_json(repo.x)])
    calls_before = len(repo.git_calls())
    res = run_cmd(repo, poll)
    assert res.code == 0, (res.stdout, res.stderr)
    assert f"already_final merge pr={PR_NUMBER} commit={m}" in res.lines
    assert res.lines[-1] == f"PROMOTED commit={m} source={repo.x} pr={PR_NUMBER}"
    assert merge_calls(repo) == []
    assert poll.count == 0
    assert not bookmark_on_origin(repo) and not checkout_exists(repo)
    if leftovers:
        assert not Path(path).exists()
    else:
        # Nothing was written: no bookmark, no checkout, no push.
        new = repo.git_calls()[calls_before:]
        assert not [c for c in new if c[0] == "push" or c[:2] == ["worktree", "add"]]


def test_run_repeats_check_before_the_merge(repo: ScratchRepo) -> None:
    """A fix that reached staging after the pull request opened stops the merge."""
    gh_merge_flow(repo, repo.make_merge())
    repo.commit(repo.roles.staging, {"fix.txt": "a fix\n"}, "fix on staging only")
    poll = Poll(repo, [poll_json(repo.x)])
    run_refused(run_cmd(repo, poll), "staging_differs")
    assert merge_calls(repo) == []
    assert bookmark_on_origin(repo) and checkout_exists(repo)


@pytest.mark.parametrize("flaw", ["second parent", "tree"])
def test_run_refuses_a_merge_commit_that_is_not_the_candidate(
    repo: ScratchRepo, flaw: str
) -> None:
    if flaw == "second parent":
        side = repo.commit(
            "side-" + repo.roles.release, {"side.txt": "s\n"}, "side", start=repo.base
        )
        m = repo.make_merge(second=side)
    else:
        m = repo.make_merge(extra={"extra.txt": "not in the candidate\n"})
    gh_merge_flow(repo, m)
    poll = Poll(repo, [poll_json(repo.x)])
    res = run_cmd(repo, poll)
    line = run_refused(res, "tree_differs")
    assert m[:7] in line
    assert "PROMOTED" not in res.stdout
    assert "merge_commit_off" not in res.stdout


def test_a_hand_merge_that_is_not_a_merge_of_the_candidate_is_tree_differs(
    repo: ScratchRepo,
) -> None:
    """A squash-like commit has no second parent at all."""
    repo.git(repo.seed, "checkout", "-q", "-B", "tmp-flat", repo.x)
    repo.git(repo.seed, "commit", "-q", "--allow-empty", "-m", "flat")
    flat = repo.git(repo.seed, "rev-parse", "HEAD")
    repo.git(repo.seed, "checkout", "-q", repo.roles.development)
    repo.land(flat)
    gh_pr(repo, state="MERGED", merge=flat)
    run_refused(run_cmd(repo), "tree_differs")


def test_a_failed_gh_merge_is_gh_failed_and_keeps_everything(
    repo: ScratchRepo,
) -> None:
    gh_pr(repo)
    repo.gh.on(MERGE_CALL, stderr="gh: merge blocked by a rule", code=1)
    poll = Poll(repo, [poll_json(repo.x)])
    line = run_refused(run_cmd(repo, poll), "gh_failed")
    assert "merge blocked by a rule" in line
    assert bookmark_on_origin(repo) and checkout_exists(repo)


def test_a_closed_pull_request_is_ignored_and_a_new_one_is_asked_for(
    repo: ScratchRepo,
) -> None:
    repo.gh.on(
        r"^pr list ",
        stdout=[{"number": PR_NUMBER, "state": "CLOSED", "url": PR_URL}],
    )
    res = run_cmd(repo)
    assert res.code == 1
    assert "NEXT open_pr" in res.lines


def test_a_pull_request_url_outside_origin_is_refused(repo: ScratchRepo) -> None:
    repo.gh.on(
        r"^pr list ",
        stdout=[
            {
                "number": PR_NUMBER,
                "state": "OPEN",
                "url": f"https://github.com/other/place/pull/{PR_NUMBER}",
            }
        ],
    )
    run_refused(run_cmd(repo), "gh_failed")


def test_a_failed_cleanup_is_a_warning_not_a_refusal(repo: ScratchRepo) -> None:
    gh_pr(repo, listed=False)
    path = checkout_path(run_cmd(repo))  # leaves the bookmark and the checkout
    gh_merge_flow(repo, repo.make_merge())
    poll = Poll(repo, [poll_json(repo.x)])
    res = run_cmd(repo, poll, env={"FAKE_GIT_FAIL_SUBCOMMAND": "push"})
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.lines[-1].startswith("PROMOTED commit=")
    assert "warning: could not delete the bookmark" in res.stderr
    assert bookmark_on_origin(repo)
    assert not Path(path).exists(), "the checkout is still removed"


def test_run_without_a_required_argument_is_a_usage_error(repo: ScratchRepo) -> None:
    for drop in ["--parent", "--commit", "--development", "--staging", "--release"]:
        res = run_cmd(repo, drop=drop)
        assert res.code == 2, drop
        assert f"missing {drop}" in res.stderr
    assert repo.git_calls() == []
    assert repo.gh.calls() == []


def test_run_takes_no_pr_argument(repo: ScratchRepo) -> None:
    res = repo.run(
        PROMOTE,
        "run",
        "--parent",
        PARENT,
        "--commit",
        repo.x,
        "--pr",
        "3",
        *repo.roles.args(),
    )
    assert res.code == 2
    assert "not an option of run" in res.stderr


def test_a_bad_poll_setting_is_a_usage_error(repo: ScratchRepo) -> None:
    gh_pr(repo)
    poll = Poll(repo, [poll_json(repo.x)])
    res = run_cmd(repo, poll, env={"RELEASE_TESTING_POLL_BOUND": "soon"})
    assert res.code == 2
    assert "RELEASE_TESTING_POLL_BOUND" in res.stderr


def test_the_wait_and_merge_steps_live_in_one_function() -> None:
    """Task 9 (merge) calls the same function, so the merge line exists once."""
    text = PROMOTE.read_text(encoding="utf-8")
    assert text.count("wait_and_merge() {") == 1
    assert text.count("gh pr merge") >= 1
    assert len(re.findall(r"^\s*out=\$\(gh pr merge ", text, flags=re.M)) == 1


# ---------------------------------------------------------------------------
# merge (Task 9)
# ---------------------------------------------------------------------------


def merge_cmd(
    repo: ScratchRepo,
    poll: Poll | None = None,
    *,
    drop: str | None = None,
    env: dict[str, str] | None = None,
    script: Path = PROMOTE,
) -> Result:
    args = ["merge", "--pr", str(PR_NUMBER), *repo.roles.args()]
    if drop is not None:
        i = args.index(drop)
        del args[i : i + 2]
    return repo.run(script, *args, env={**(poll.env() if poll else {}), **(env or {})})


def gh_fix_pr(
    repo: ScratchRepo,
    *,
    state: str = "OPEN",
    head: str | None = None,
    review: str = "APPROVED",
    merge: str | None = None,
    base: str | None = None,
    merges: bool = False,
) -> str:
    """Teach the fake gh a fix pull request (base: the staging branch unless given).

    With ``merges`` the fake ``gh pr merge`` succeeds and later reads answer MERGED.
    Returns the head sha of the pull request.
    """
    head = head or repo.base
    base = base or repo.roles.staging
    repo.gh.on(
        rf"^pr view {PR_NUMBER} ",
        stdout=view_json(state, head, review, merge, base),
    )
    if merges:
        fix_merge = merge or "f" * 40
        repo.gh.on(MERGE_CALL)
        repo.gh.on(
            rf"^pr view {PR_NUMBER} ",
            stdout=view_json("MERGED", head, review, fix_merge, base),
            after=MERGE_CALL,
        )
    return head


def test_merge_waits_for_the_checks_and_merges_pinned_to_the_head(
    repo: ScratchRepo,
) -> None:
    head = gh_fix_pr(repo, merges=True, merge="a" * 40)
    poll = Poll(repo, [poll_json(head, "polling"), poll_json(head)])
    # A long bound: the second poll is clean, so the bound is never reached (no flake on a slow host).
    res = merge_cmd(repo, poll, env={"RELEASE_TESTING_POLL_BOUND": "60"})
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.stderr == ""
    assert res.lines[-1] == f"MERGED pr={PR_NUMBER} commit={'a' * 40} head={head}"
    assert merge_calls(repo) == [
        [
            "pr",
            "merge",
            str(PR_NUMBER),
            "--repo",
            REPO_SLUG,
            "--merge",
            "--match-head-commit",
            head,
        ]
    ]
    used = {arg for call in repo.gh.calls() for arg in call}
    assert not used & set(BANNED_FLAGS)
    assert poll.count == 2
    assert poll.args == [f"--pr {PR_NUMBER} --repo {REPO_SLUG}"] * 2
    # merge reads the pull request by its number: no search, no bookmark, no checkout.
    assert [c for c in repo.gh.calls() if c[:2] == ["pr", "list"]] == []
    assert [c for c in repo.git_calls() if c[0] in ("push", "worktree")] == []
    assert not [r for r in repo.local_refs() if "promote-" in r]


def test_merge_waits_for_an_approval_and_never_merges(repo: ScratchRepo) -> None:
    head = gh_fix_pr(repo, review="REVIEW_REQUIRED")
    poll = Poll(repo, [poll_json(head)])
    res = merge_cmd(repo, poll)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.lines[0] == f"WAITING needs_approval pr={PR_NUMBER}"
    assert not any(line.startswith(("REFUSE", "MERGED")) for line in res.lines)
    assert merge_calls(repo) == []
    for call in repo.gh.calls():
        assert call[:2] == ["pr", "view"], call


def test_merge_prints_already_final_for_a_pull_request_merged_by_hand(
    repo: ScratchRepo,
) -> None:
    m = "b" * 40
    gh_fix_pr(repo, state="MERGED", merge=m)
    poll = Poll(repo, [poll_json(repo.base)])
    res = merge_cmd(repo, poll)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.lines == [f"already_final merge pr={PR_NUMBER} commit={m}"]
    assert poll.count == 0
    assert merge_calls(repo) == []


def test_merge_refuses_red_checks(repo: ScratchRepo) -> None:
    head = gh_fix_pr(repo)
    poll = Poll(repo, [poll_json(head, "findings", bucket="fail")])
    line = run_refused(merge_cmd(repo, poll), "checks_not_green")
    assert "red" in line and "(unit)" in line
    assert merge_calls(repo) == []


def test_merge_refuses_when_no_tests_run_is_listed(repo: ScratchRepo) -> None:
    head = gh_fix_pr(repo)
    poll = Poll(repo, [poll_json(head, "clean", workflows=("Lint",))])
    line = run_refused(merge_cmd(repo, poll), "checks_not_green")
    assert "Tests" in line
    assert poll.count > 1
    assert merge_calls(repo) == []


def gh_pr_whose_base_moves(
    repo: ScratchRepo, head: str, good_reads: int, moved_state: str = "OPEN"
) -> None:
    """A pull request into staging whose base becomes development after ``good_reads`` reads.

    ``moved_state``: the state the pull request has once its base moved (MERGED = it was
    retargeted and merged elsewhere, which must not count as an already-final promotion).
    """

    def view(base: str, state: str = "OPEN") -> dict:
        merge = "c" * 40 if state == "MERGED" else None
        return {
            "stdout": view_json(state, head, "APPROVED", merge, base),
            "stderr": "",
            "code": 0,
            "run": [],
        }

    repo.gh.on(
        r"^pr list ",
        stdout=[{"number": PR_NUMBER, "state": "OPEN", "url": PR_URL}],
    )
    repo.gh.on_seq(
        rf"^pr view {PR_NUMBER} ",
        [view(repo.roles.staging)] * good_reads
        + [view(repo.roles.development, moved_state)],
    )


# good_reads: how many reads still show staging. merge reads once in cmd_merge, then once at the
# start of the wait, then once after the checks; run has no cmd_merge read. 1 = the gap between
# the earlier staging check and the wait's own first read; 2 = during the checks; 3 = after the
# slow check, at the last read before the merge call.
@pytest.mark.parametrize("moved_state", ["OPEN", "MERGED"])
@pytest.mark.parametrize("good_reads", [1, 2, 3])
def test_merge_refuses_when_the_base_changes_after_the_staging_check(
    repo: ScratchRepo, good_reads: int, moved_state: str
) -> None:
    """A head pin does not pin the base: a retarget in the gap or during the wait must stop it,
    also when the pull request was merged into the other branch meanwhile."""
    head = repo.base
    gh_pr_whose_base_moves(repo, head, good_reads=good_reads, moved_state=moved_state)
    poll = Poll(repo, [poll_json(head)])
    line = run_refused(merge_cmd(repo, poll), "gh_failed")
    assert f"now goes into {repo.roles.development}" in line
    assert "Nothing was merged" in line
    assert merge_calls(repo) == []


@pytest.mark.parametrize("moved_state", ["OPEN", "MERGED"])
@pytest.mark.parametrize("good_reads", [0, 1, 2])
def test_run_refuses_when_the_base_changes_after_the_staging_filter(
    repo: ScratchRepo, good_reads: int, moved_state: str
) -> None:
    """run finds its pull request by the staging base once (a list); the reads must agree."""
    gh_pr_whose_base_moves(repo, repo.x, good_reads=good_reads, moved_state=moved_state)
    poll = Poll(repo, [poll_json(repo.x)])
    line = run_refused(run_cmd(repo, poll), "gh_failed")
    assert f"now goes into {repo.roles.development}" in line
    assert merge_calls(repo) == []


def test_run_never_reports_a_promotion_merged_into_another_branch(
    repo: ScratchRepo,
) -> None:
    """The base can change inside the merge call itself: the read after it must catch that."""
    gh_pr(repo)
    repo.gh.on(
        MERGE_CALL
    )  # the merge succeeds; the pull request is then found on another base
    repo.gh.on(
        rf"^pr view {PR_NUMBER} ",
        stdout=view_json(
            "MERGED", repo.x, "APPROVED", "f" * 40, repo.roles.development
        ),
        after=MERGE_CALL,
    )
    poll = Poll(repo, [poll_json(repo.x)])
    res = run_cmd(repo, poll)
    line = run_refused(res, "gh_failed")
    assert f"into {repo.roles.development}, not into the staging branch" in line
    assert "Nothing was promoted" in line
    assert not any(ln.startswith(("MERGED ", "PROMOTED ")) for ln in res.lines)
    assert len(merge_calls(repo)) == 1


def test_merge_refuses_when_the_checks_ran_on_another_head(repo: ScratchRepo) -> None:
    gh_fix_pr(repo)
    poll = Poll(repo, [poll_json(repo.x)])
    line = run_refused(merge_cmd(repo, poll), "pr_head_moved")
    assert repo.x[:7] in line
    assert merge_calls(repo) == []


@pytest.mark.parametrize("state", ["OPEN", "MERGED"])
def test_merge_refuses_a_pull_request_that_does_not_go_into_staging(
    repo: ScratchRepo, state: str
) -> None:
    """A wrong number must not be waited on, merged, or reported as already final."""
    gh_fix_pr(repo, state=state, merge="c" * 40, base=repo.roles.development)
    poll = Poll(repo, [poll_json(repo.base)])
    line = run_refused(merge_cmd(repo, poll), "gh_failed")
    assert f"goes into {repo.roles.development}, not into the staging branch" in line
    assert poll.count == 0
    assert merge_calls(repo) == []
    assert "already_final" not in line


def test_merge_refuses_when_gh_prints_no_base(repo: ScratchRepo) -> None:
    repo.gh.on(
        rf"^pr view {PR_NUMBER} ",
        stdout=view_json("OPEN", repo.base, "APPROVED", None),
    )
    line = run_refused(merge_cmd(repo, Poll(repo, [poll_json(repo.base)])), "gh_failed")
    assert "unknown branch" in line


def test_merge_without_a_required_argument_is_a_usage_error(repo: ScratchRepo) -> None:
    for drop in ["--pr", "--development", "--staging", "--release"]:
        res = merge_cmd(repo, drop=drop)
        assert res.code == 2, drop
        assert f"missing {drop}" in res.stderr
    assert repo.git_calls() == []
    assert repo.gh.calls() == []


def test_merge_takes_no_commit_or_parent_argument(repo: ScratchRepo) -> None:
    for extra in (["--commit", repo.x], ["--parent", PARENT]):
        res = repo.run(
            PROMOTE, "merge", "--pr", str(PR_NUMBER), *extra, *repo.roles.args()
        )
        assert res.code == 2
        assert "not an option of merge" in res.stderr


def stubbed_copy(repo: ScratchRepo, merge_sha: str) -> Path:
    """A copy of promote.sh whose ``wait_and_merge`` is replaced by a recording stub.

    The stub is defined just before the final ``dispatch`` line, so it wins over the real
    function (bash resolves a function name at call time). It prints its arguments and the
    PRE_MERGE_CHECK flag, sets MERGE_SHA as the real function would, and returns.
    """
    text = PROMOTE.read_text(encoding="utf-8")
    tail = 'dispatch "$@"\n'
    assert text.endswith(tail)
    stub = (
        "wait_and_merge() {\n"
        '    printf "STUB wait_and_merge pr=%s expect=%s precheck=%s\\n"'
        ' "$1" "$2" "$PRE_MERGE_CHECK"\n'
        f"    MERGE_SHA={merge_sha}\n"
        "}\n"
    )
    # The copy sources common.sh from its own folder, so the library is copied beside it.
    folder = repo.root / "promote-stubbed"
    folder.mkdir()
    (folder / "common.sh").write_text(
        (SCRIPTS_DIR / "common.sh").read_text(encoding="utf-8"), encoding="utf-8"
    )
    copy = folder / "promote.sh"
    copy.write_text(text[: -len(tail)] + stub + tail, encoding="utf-8")
    copy.chmod(0o755)
    return copy


def test_merge_and_run_call_the_one_shared_wait_and_merge_function(
    repo: ScratchRepo,
) -> None:
    """Both commands reach the steps 3 and 4 only through ``wait_and_merge``."""
    m = repo.make_merge()
    repo.land(m)  # the stub merges nothing, but run's step 5 reads the merge commit
    copy = stubbed_copy(repo, m)
    # merge: no expected head, no repeated check, and no merge call of its own.
    gh_fix_pr(repo)
    res = merge_cmd(repo, script=copy)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.lines == [f"STUB wait_and_merge pr={PR_NUMBER} expect= precheck=0"]
    assert merge_calls(repo) == []
    # run: the expected head is the candidate and the repeated check is on.
    gh_pr(repo)
    res = repo.run(
        copy, "run", "--parent", PARENT, "--commit", repo.x, *repo.roles.args()
    )
    assert res.code == 0, (res.stdout, res.stderr)
    assert f"STUB wait_and_merge pr={PR_NUMBER} expect={repo.x} precheck=1" in res.lines
    assert res.lines[-1] == f"PROMOTED commit={m} source={repo.x} pr={PR_NUMBER}"
    assert merge_calls(repo) == []


def test_the_merge_line_exists_once_and_both_commands_call_the_shared_function() -> (
    None
):
    text = PROMOTE.read_text(encoding="utf-8")

    def body(name: str) -> str:
        m = re.search(rf"^{name}\(\) \{{\n(.*?)^\}}\n", text, flags=re.M | re.S)
        assert m, name
        return m.group(1)

    assert len(re.findall(r"^\s*out=\$\(gh pr merge ", text, flags=re.M)) == 1
    assert "gh pr merge" not in body("cmd_run") + body("cmd_merge")
    assert 'wait_and_merge "$PR"' in body("cmd_run")
    assert 'wait_and_merge "$PR"' in body("cmd_merge")
