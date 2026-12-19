"""Tests for ``scripts/file-tests.sh`` of the sc-release-testing-protocol skill.

Task 10 covers ``propose`` (read-only), Task 11 ``open``; Task 12 appends the ``rows``
tests at the end (the plan keeps one test file for the three subcommands) and reuses the
helpers and the assignee-block text of the sections before it. The ``rows`` tests run a
copy of the skill folder whose catalogue is a small fixture, over fixture step files that
are committed in the scratch repository.

Each test builds a real scratch git repository under random role names, a team file in the
temporary home folder (the real ``~/.config`` is never read: ``HOME`` is the temporary
folder), and runs the real script with a fake ``gh`` and a thin ``git`` first on ``PATH``.
No network, no real push.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

from tests.skills.release_testing_fakes import (
    BASH,
    GIT,
    JQ,
    PREPARE_COMPLETE,
    REPO_SLUG,
    UPSTREAM_ORIGIN_URL,
    FakePrepare,
    Result,
    ScratchRepo,
    random_roles,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
FILE_TESTS = SKILL_DIR / "scripts" / "file-tests.sh"
CATALOGUE = SKILL_DIR / "templates" / "catalogue.md"

pytestmark = pytest.mark.skipif(
    GIT is None or BASH is None or JQ is None,
    reason="git, bash and jq are all needed to run the file-tests script",
)

ME = "relu"
CANDIDATE_TITLE = "[RELEASE TEST] candidate 1234567"
CANARY = "canary-team-file-secret-0007"


@pytest.fixture()
def repo(tmp_path: Path) -> ScratchRepo:
    r = ScratchRepo(tmp_path, random_roles())
    r.gh.on(r"^api user", stdout=f"{ME}\n")
    r.gh.on(r"^issue list ", stdout=[])
    return r


# ---------------------------------------------------------------------------
# Fixtures: the team file, the parent body, the runner
# ---------------------------------------------------------------------------


def person(pid: str, **kw: object) -> dict:
    p: dict = {
        "id": pid,
        "name": pid.title(),
        "login": f"{pid}-login",
        "role": "member",
        "status": "active",
        "access": {"WEB": "write"},
        "capabilities": [],
    }
    p.update(kw)
    return p


def team(people: list[dict], areas: list[dict] | None = None, **kw: object) -> dict:
    t: dict = {
        "schema": "iteration-plan/1",
        "repositories": [{"key": "WEB", "repo": REPO_SLUG}],
        "people": people,
        "areas": areas or [],
        "capability_tags": [],
    }
    t.update(kw)
    return t


def default_team_path(repo: ScratchRepo) -> Path:
    return repo.home / ".config" / "superclaude" / "iteration-plan.json"


def write_team(repo: ScratchRepo, data: object, path: Path | None = None) -> Path:
    path = path or default_team_path(repo)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        data if isinstance(data, str) else json.dumps(data), encoding="utf-8"
    )
    return path


def block(rows: dict[str, str], parent: str = "kim-login") -> str:
    """The assignee block in the one text form the script documents (D4.6)."""
    lines = [f"parent {parent}", *[f"{row} {who}" for row, who in rows.items()]]
    return "\n".join(["<!-- sc:release-testing assignees confirmed", *lines, "-->"])


def parent_issue(
    number: int = 41,
    *,
    body_block: str | None = None,
    author: str = ME,
    title: str = CANDIDATE_TITLE,
    marker: bool = True,
) -> dict:
    body = "## Feature Summary\nA candidate.\n"
    if body_block:
        body += body_block + "\n"
    if marker:
        body += f"<!-- sc:release-testing candidate X={'a' * 40} -->\n"
    body += "<!-- sc:issue:create template=issue-feature-simple -->\n"
    return {
        "number": number,
        "title": title,
        "body": body,
        "author": {"login": author},
    }


def list_issues(repo: ScratchRepo, *issues: dict) -> None:
    repo.gh.on(r"^issue list ", stdout=list(issues))


def propose(
    repo: ScratchRepo,
    *extra: str,
    commit: str | None = None,
    drop: str | None = None,
) -> Result:
    args = ["propose", "--commit", commit or repo.x, *repo.roles.args(), *extra]
    if drop is not None:
        i = args.index(drop)
        del args[i : i + 2]
    return repo.run(FILE_TESTS, *args)


def assigns(res: Result) -> dict[str, tuple[str, str]]:
    """The ASSIGN lines as {row: (login or none, reason)}."""
    out: dict[str, tuple[str, str]] = {}
    for line in res.lines:
        m = re.match(r"^ASSIGN (\S+) (\S+) (.*)$", line)
        if m:
            out[m.group(1)] = (m.group(2), m.group(3))
    return out


def catalogue_ids() -> list[str]:
    ids = []
    for line in CATALOGUE.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| ([A-Z][0-9A-Za-z]*) \|", line)
        if m:
            ids.append(m.group(1))
    return ids


WRITE_FLAGS = {"-X", "--method", "-f", "-F", "--field", "--raw-field", "--input"}


def is_prep_checkout(call: list[str], tmp: Path) -> bool:
    """The private detached checkout of the candidate that `check` makes and removes again."""
    # the script makes it under its TMPDIR, which the harness sets to a folder of the test
    folder = re.compile(re.escape(str(tmp)) + r"/promote-prep\.[A-Za-z0-9]{8}/checkout")
    if call[:3] == [
        "worktree",
        "add",
        "--detach",
    ]:  # path, then the commit: nothing else
        return len(call) == 5 and folder.fullmatch(call[3]) is not None
    return (
        call[:2] == ["worktree", "remove"]
        and len(call) == 3
        and folder.fullmatch(call[2]) is not None
    )


def assert_read_only(repo: ScratchRepo) -> None:
    """propose writes nothing: every gh call is a read, and no ref moved anywhere."""
    for call in repo.gh.calls():
        assert not WRITE_FLAGS & set(call), call
        if call[0] == "api":
            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
        else:
            assert call[:2] == ["issue", "list"], call
            assert call[call.index("--repo") + 1] == REPO_SLUG, call
    git_verbs = {
        c[0] for c in repo.git_calls() if c and not is_prep_checkout(c, repo.tmp)
    }
    assert not git_verbs & {"push", "commit", "tag", "branch", "worktree", "update-ref"}


# ---------------------------------------------------------------------------
# The team file rule (D4.6)
# ---------------------------------------------------------------------------


def test_area_owner_matched_by_whole_title_word(repo: ScratchRepo) -> None:
    write_team(
        repo,
        team(
            [person("kim", role="approver"), person("lou"), person("max")],
            areas=[
                {"id": "swarm-area", "owner": "lou", "title_words": ["SWARM"]},
                # "hook" is only part of "hooks" and of "freshness-hooks": no whole word
                {"id": "hook-area", "owner": "max", "title_words": ["hoo"]},
            ],
        ),
    )
    res = propose(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    got = assigns(res)
    assert got["G09"] == ("lou-login", "area swarm-area")
    assert got["G15"][0] == "none"  # "hoo" is not a whole word of "hooks"
    assert got["parent"] == ("kim-login", "approver")
    assert_read_only(repo)


def test_proposal_prints_the_team_line_the_check_line_and_every_row(
    repo: ScratchRepo,
) -> None:
    path = write_team(repo, team([person("kim", role="approver")]))
    res = propose(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.lines[0].startswith(f"CHECK_OK commit={repo.x} version=6.2.0 ")
    assert res.lines[1] == f"TEAM ok {path}"
    ids = [line.split()[1] for line in res.lines if line.startswith("ASSIGN ")]
    assert ids == ["parent", *catalogue_ids()]
    assert len(catalogue_ids()) == 31
    assert res.stderr == ""
    assert_read_only(repo)


def test_capability_fallback_when_no_area_matches(repo: ScratchRepo) -> None:
    write_team(
        repo,
        team(
            [
                person("kim", role="approver"),
                person("pat", capabilities=["zz-research"]),
            ],
            # the area owner exists, but no title word of it appears in G13
            areas=[{"id": "billing", "owner": "kim", "title_words": ["invoice"]}],
        ),
    )
    got = assigns(propose(repo))
    # The whole tag "zz-research" is in no row text; only its hyphen-separated part
    # "research" is a whole word of G13's name, so this passes through the hyphen rule only.
    assert got["G13"] == ("pat-login", "capability zz-research")
    assert got["G09"][0] == "none"


def test_area_owner_wins_over_a_capability(repo: ScratchRepo) -> None:
    write_team(
        repo,
        team(
            [
                person("kim", role="approver"),
                person("lou"),
                person("pat", capabilities=["swarm"]),
            ],
            areas=[{"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]}],
        ),
    )
    assert assigns(propose(repo))["G09"][0] == "lou-login"


def test_spread_by_share_among_equal_candidates(repo: ScratchRepo) -> None:
    write_team(
        repo,
        team(
            [
                person("kim", role="approver"),
                person("one", capabilities=["agents"], share=1),
                person("two", capabilities=["agents"], share=2),
            ]
        ),
    )
    got = assigns(propose(repo))
    picks = [
        who for row, (who, why) in got.items() if why.startswith("capability agents")
    ]
    assert picks[:3] == ["one-login", "two-login", "two-login"]
    ones, twos = picks.count("one-login"), picks.count("two-login")
    assert ones >= 3 and abs(twos - 2 * ones) <= 2, (ones, twos)
    assert set(picks) == {"one-login", "two-login"}


def test_read_access_and_leaving_status_are_never_proposed(repo: ScratchRepo) -> None:
    write_team(
        repo,
        team(
            [
                person("kim", role="approver"),
                person("lou", access={"WEB": "read"}),
                # these tags match G13 only through the hyphen part "research", so a person
                # who were not filtered out would be picked (and so would pat, the control)
                person("max", status="leaving", capabilities=["zz-research"]),
                person("ned", access={"OTHER": "write"}, capabilities=["zz-research"]),
                person("pat", capabilities=["zz-research"]),
            ],
            areas=[{"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]}],
        ),
    )
    res = propose(repo)
    got = assigns(res)
    assert got["G09"][0] == "none"  # the area owner has read access only
    # leaving, and write access to another key only: only pat is left to pick
    assert got["G13"] == ("pat-login", "capability zz-research")
    for login in ("lou-login", "max-login", "ned-login"):
        assert login not in res.stdout
    assert_read_only(repo)


def test_no_match_prints_none_with_a_reason(repo: ScratchRepo) -> None:
    write_team(repo, team([person("kim", role="approver")]))
    got = assigns(propose(repo))
    assert len(got) == 32
    who, why = got["G09"]
    assert who == "none" and "no area owner or capability matches" in why
    assert {v[0] for k, v in got.items() if k != "parent"} == {"none"}


def test_parent_is_proposed_to_the_approver_only_when_eligible(
    repo: ScratchRepo,
) -> None:
    write_team(
        repo,
        team([person("kim", role="approver", access={"WEB": "read"}), person("lou")]),
    )
    who, why = assigns(propose(repo))["parent"]
    assert who == "none" and "no active approver" in why


def test_pointer_file_is_followed_one_level(repo: ScratchRepo, tmp_path: Path) -> None:
    target = write_team(
        repo,
        team([person("kim", role="approver")]),
        path=tmp_path / "elsewhere" / "team.json",
    )
    write_team(repo, {"schema": "iteration-plan-pointer/1", "config_path": str(target)})
    res = propose(repo)
    assert f"TEAM ok {target}" in res.lines
    assert assigns(res)["parent"][0] == "kim-login"


@pytest.mark.parametrize(
    "pointer",
    [
        {"schema": "iteration-plan-pointer/1", "config_path": "relative/team.json"},
        {"schema": "iteration-plan-pointer/1", "config_path": "/x", "extra": 1},
        {"schema": "iteration-plan-pointer/1", "config_path": "/x/a\nb.json"},
        {"schema": "iteration-plan-pointer/1", "config_path": "/x/a.json\n"},
        {"schema": "iteration-plan-pointer/1", "config_path": "/x/a\tb.json"},
    ],
)
def test_bad_pointer_is_invalid(repo: ScratchRepo, pointer: dict) -> None:
    write_team(repo, pointer)
    res = propose(repo)
    assert any(line.startswith("TEAM invalid ") for line in res.lines), res.stdout
    assert not assigns(res)


def test_pointer_path_with_a_space_is_followed(
    repo: ScratchRepo, tmp_path: Path
) -> None:
    target = write_team(
        repo,
        team([person("kim", role="approver")]),
        path=tmp_path / "with space" / "t.json",
    )
    write_team(repo, {"schema": "iteration-plan-pointer/1", "config_path": str(target)})
    res = propose(repo)
    assert f"TEAM ok {target}" in res.lines, res.stdout
    assert assigns(res)["parent"][0] == "kim-login"


def test_pointer_home_path_with_a_space_is_followed(repo: ScratchRepo) -> None:
    target = write_team(
        repo,
        team([person("kim", role="approver")]),
        path=repo.home / "my team" / "t.json",
    )
    write_team(
        repo,
        {"schema": "iteration-plan-pointer/1", "config_path": "~/my team/t.json"},
    )
    assert f"TEAM ok {target}" in propose(repo).lines


def test_team_flag_with_a_control_character_is_a_usage_error(
    repo: ScratchRepo,
) -> None:
    res = propose(repo, "--team", "/x/a\nTEAM ok forged")
    assert res.code == 2 and res.stdout == ""


def test_pointer_to_a_pointer_is_invalid(repo: ScratchRepo, tmp_path: Path) -> None:
    inner = write_team(
        repo,
        {"schema": "iteration-plan-pointer/1", "config_path": "/nowhere/x.json"},
        path=tmp_path / "inner.json",
    )
    write_team(repo, {"schema": "iteration-plan-pointer/1", "config_path": str(inner)})
    res = propose(repo)
    assert "TEAM invalid a pointer file points at a pointer file" in res.lines


def test_pointer_to_a_missing_file_is_missing(
    repo: ScratchRepo, tmp_path: Path
) -> None:
    gone = tmp_path / "gone.json"
    write_team(repo, {"schema": "iteration-plan-pointer/1", "config_path": str(gone)})
    res = propose(repo)
    assert f"TEAM missing {gone}" in res.lines


def test_missing_file_lists_collaborators_with_push_and_proposes_nobody(
    repo: ScratchRepo,
) -> None:
    repo.gh.on(
        r"^api repos/acme/widgets/collaborators",
        stdout=[
            {"login": "pushy", "permissions": {"push": True, "pull": True}},
            {"login": "reader", "permissions": {"push": False, "pull": True}},
            {"login": "boss", "permissions": {"admin": True, "push": True}},
        ],
    )
    res = propose(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert f"TEAM missing {default_team_path(repo)}" in res.lines
    assert [line for line in res.lines if line.startswith("COLLAB ")] == [
        "COLLAB pushy",
        "COLLAB boss",
    ]
    assert not assigns(res)
    assert ["api", f"repos/{REPO_SLUG}/collaborators", "--paginate"] in repo.gh.calls()
    assert_read_only(repo)


def test_team_flag_names_the_file(repo: ScratchRepo, tmp_path: Path) -> None:
    other = write_team(
        repo, team([person("kim", role="approver")]), path=tmp_path / "t.json"
    )
    res = propose(repo, "--team", str(other))
    assert f"TEAM ok {other}" in res.lines


@pytest.mark.parametrize(
    ("content", "reason"),
    [
        (f"not json {CANARY}", "not a JSON object"),
        (json.dumps({"schema": "iteration-plan/9", "note": CANARY}), "schema is not"),
        (
            json.dumps({"schema": "iteration-plan/1", "people": [], "note": CANARY}),
            "repositories is not a list",
        ),
        (
            json.dumps(
                team([person("kim")], repositories=[{"key": "X", "repo": "o/r"}])
            ),
            f"no repository entry for {REPO_SLUG}",
        ),
        (json.dumps(team([person("kim")], areas="swarm")), "areas is not a list"),
    ],
)
def test_invalid_file_is_reported_without_echoing_its_text(
    repo: ScratchRepo, content: str, reason: str
) -> None:
    repo.gh.on(
        r"^api repos/acme/widgets/collaborators",
        stdout=[{"login": "pushy", "permissions": {"push": True}}],
    )
    write_team(repo, content)
    res = propose(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    invalid = [line for line in res.lines if line.startswith("TEAM invalid ")]
    assert len(invalid) == 1 and reason in invalid[0], res.stdout
    assert CANARY not in res.stdout + res.stderr
    assert "COLLAB pushy" in res.lines
    assert not assigns(res)


COLLABORATORS = [{"login": "pushy", "permissions": {"push": True}}]


def only_invalid_with_collaborators(repo: ScratchRepo, res: Result) -> str:
    """The team file is reported invalid (never ok first), the collaborators follow."""
    assert res.code == 0, (res.stdout, res.stderr)
    assert not any(line.startswith("TEAM ok") for line in res.lines), res.stdout
    invalid = [line for line in res.lines if line.startswith("TEAM invalid ")]
    assert len(invalid) == 1, res.stdout
    assert "COLLAB pushy" in res.lines
    assert not assigns(res)
    assert "REFUSE" not in res.stdout
    return invalid[0]


@pytest.mark.parametrize(
    ("data", "reason"),
    [
        (
            team([person("kim"), person("lou", capabilities=[1])]),
            "capabilities is not a list of text",
        ),
        (
            team([person("kim")], areas=[1]),
            "an area needs a text id and a list of title words",
        ),
        (
            team([person("kim")], areas=[{"owner": "kim", "title_words": ["a"]}]),
            "an area needs a text id and a list of title words",
        ),
        (
            team(
                [person("kim")], areas=[{"id": "a", "owner": "kim", "title_words": [1]}]
            ),
            "an area needs a text id and a list of title words",
        ),
        (
            team([person("kim")], repositories=[{"repo": REPO_SLUG}]),
            "the repository entry has no text key",
        ),
        (
            team([person("kim")], repositories=[{"repo": REPO_SLUG, "key": 5}]),
            "the repository entry has no text key",
        ),
        (
            team([person("kim"), person("lou", share=0)]),
            "share is not a positive number",
        ),
        (
            team([person("kim"), person("lou", share="big")]),
            "share is not a positive number",
        ),
        (
            team([person("kim"), person("lou", login=7)]),
            "a people entry needs a text id, login and status",
        ),
        (
            team([person("kim"), person("lou", status=None)]),
            "a people entry needs a text id, login and status",
        ),
    ],
)
def test_wrong_field_types_make_the_file_invalid_and_collaborators_follow(
    repo: ScratchRepo, data: dict, reason: str
) -> None:
    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
    write_team(repo, data)
    res = propose(repo)
    assert only_invalid_with_collaborators(repo, res) == f"TEAM invalid {reason}"


def test_a_jq_failure_building_the_proposal_never_follows_team_ok(
    repo: ScratchRepo,
) -> None:
    # A file that passes validation, and a jq that fails only the proposal program.
    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
    write_team(repo, team([person("kim", role="approver")]))
    wrapper = repo.bin_dir / "jq"
    wrapper.write_text(
        '#!/bin/bash\nfor a in "$@"; do [ "$a" = --slurpfile ] && exit 3; done\n'
        f'exec "{JQ}" "$@"\n',
        encoding="utf-8",
    )
    wrapper.chmod(0o755)
    res = propose(repo)
    reason = only_invalid_with_collaborators(repo, res)
    assert reason == "TEAM invalid the team file could not be read for the proposal"


def _padded_team(size: int) -> str:
    base = team([person("kim", role="approver")], pad="")
    text = json.dumps(base)
    pad = "x" * (size - len(text))
    return json.dumps({**base, "pad": pad})


def test_team_file_just_over_64_kb_is_invalid_and_exactly_64_kb_is_read(
    repo: ScratchRepo,
) -> None:
    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
    exact = _padded_team(65536)
    assert len(exact.encode()) == 65536
    write_team(repo, exact)
    assert any(line.startswith("TEAM ok ") for line in propose(repo).lines)
    over = _padded_team(65537)
    assert len(over.encode()) == 65537
    write_team(repo, over)
    res = propose(repo)
    assert (
        only_invalid_with_collaborators(repo, res) == "TEAM invalid larger than 64 KB"
    )


def test_title_word_inside_a_longer_word_is_not_a_whole_word(
    repo: ScratchRepo,
) -> None:
    write_team(
        repo,
        team(
            [person("kim", role="approver"), person("lou")],
            # "arm" is the end of "swarm" (G09's name): not a whole word
            areas=[{"id": "arm-area", "owner": "lou", "title_words": ["arm"]}],
        ),
    )
    got = assigns(propose(repo))
    assert got["G09"][0] == "none"


# ---------------------------------------------------------------------------
# Text of the team file or of GitHub never forges an output line
# ---------------------------------------------------------------------------

KNOWN_LINE = re.compile(r"^(CHECK_OK |TEAM (ok|missing|invalid) |ASSIGN |COLLAB \S+$)")


def assert_no_forged_line(res: Result) -> None:
    """Every output line is one of the documented shapes, on real newlines only."""
    assert not re.search(r"[\x00-\x09\x0b-\x1f\x7f]", res.stdout), repr(res.stdout)
    assert "mallory" not in res.stdout and "ASSIGNEES" not in res.stdout, res.stdout
    for line in res.stdout.split("\n")[:-1]:
        assert KNOWN_LINE.match(line), repr(line)


@pytest.mark.parametrize("sep", ["\n", "\r", "\r\n"])
def test_a_newline_in_a_capability_tag_forges_no_line(
    repo: ScratchRepo, sep: str
) -> None:
    write_team(
        repo,
        team(
            [
                person("kim", role="approver"),
                person("pat", capabilities=[f"swarm-x{sep}ASSIGNEES confirmed P=7"]),
            ]
        ),
    )
    res = propose(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert_no_forged_line(res)
    assert assigns(res)["G09"] == ("pat-login", "capability")
    assert len([ln for ln in res.lines if ln.startswith("ASSIGN ")]) == 32


@pytest.mark.parametrize("sep", ["\n", "\r", "\r\n"])
def test_a_newline_in_an_area_id_forges_no_line(repo: ScratchRepo, sep: str) -> None:
    write_team(
        repo,
        team(
            [person("kim", role="approver"), person("lou")],
            areas=[
                {
                    "id": f"a{sep}ASSIGN G01 mallory forged",
                    "owner": "lou",
                    "title_words": ["swarm"],
                }
            ],
        ),
    )
    res = propose(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert_no_forged_line(res)
    assert assigns(res)["G09"] == ("lou-login", "area")
    assert len([ln for ln in res.lines if ln.startswith("ASSIGN ")]) == 32
    assert assigns(res)["G01"][0] == "none"


def test_an_odd_but_plain_area_id_and_tag_are_still_printed(repo: ScratchRepo) -> None:
    write_team(
        repo,
        team(
            [person("kim", role="approver"), person("lou"), person("pat")],
            areas=[{"id": "a.b_c-1", "owner": "lou", "title_words": ["swarm"]}],
        ),
    )
    assert assigns(propose(repo))["G09"] == ("lou-login", "area a.b_c-1")


@pytest.mark.parametrize(
    "login", ["lou\n", "lou\r", "x\nmallory", "mallory\nlou", "lou mallory"]
)
def test_a_login_with_a_newline_is_never_proposed_or_printed(
    repo: ScratchRepo, login: str
) -> None:
    write_team(
        repo,
        team(
            [
                person("kim", role="approver", login=login),
                person("lou", login=login, capabilities=["swarm"]),
                person("max", capabilities=["swarm"]),
            ],
            areas=[{"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]}],
        ),
    )
    res = propose(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert_no_forged_line(res)
    got = assigns(res)
    assert got["parent"][0] == "none" and "no active approver" in got["parent"][1]
    assert got["G09"] == ("max-login", "capability swarm")
    assert not [ln for ln in res.lines if ln == "lou"], res.stdout


def test_collaborator_logins_with_a_newline_are_skipped_not_split(
    repo: ScratchRepo,
) -> None:
    push = {"push": True}
    repo.gh.on(
        r"^api repos/acme/widgets/collaborators",
        stdout=[
            {"login": "lou\n", "permissions": push},
            {"login": "x\nmallory", "permissions": push},
            {"login": "pushy", "permissions": push},
            {"login": "mallory\r", "permissions": push},
            {"login": 5, "permissions": push},
        ],
    )
    res = propose(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert_no_forged_line(res)
    assert [ln for ln in res.lines if ln.startswith("COLLAB ")] == ["COLLAB pushy"]


def test_a_running_login_with_a_newline_is_refused(repo: ScratchRepo) -> None:
    repo.gh.on(r"^api user", stdout="relu\nmallory\n")
    res = propose(repo)
    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")


# ---------------------------------------------------------------------------
# Human rows
# ---------------------------------------------------------------------------


def test_human_row_is_never_proposed(repo: ScratchRepo) -> None:
    person_only = "### Tier C\n#### [PERSON] open the app\n#### [PERSON] paste it\n"
    mixed = "### Tier C\n#### [PERSON] open the app\n#### Step 2\n"
    x = repo.commit(
        repo.roles.development,
        {
            "docs/testing/release/G09-swarm.md": person_only,
            "docs/testing/release/G13-research.md": mixed,
        },
        "add step files",
    )
    write_team(
        repo,
        team(
            [person("kim", role="approver"), person("lou"), person("pat")],
            areas=[
                {"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]},
                {"id": "res", "owner": "pat", "title_words": ["research"]},
            ],
        ),
    )
    res = propose(repo, commit=x)
    assert res.code == 0, (res.stdout, res.stderr)
    got = assigns(res)
    assert got["G09"][0] == "none" and got["G09"][1].startswith("human row")
    assert got["G13"][0] == "pat-login"  # one step needs no person: not human
    assert "lou-login" not in res.stdout


# ---------------------------------------------------------------------------
# The lookup of the open candidate parent (D4.2)
# ---------------------------------------------------------------------------


def test_confirmed_block_prints_assignees_confirmed_and_runs_no_check(
    repo: ScratchRepo,
) -> None:
    repo.push_branch(
        repo.roles.staging, repo.x
    )  # check would refuse already_on_staging
    repo.fetch()
    list_issues(repo, parent_issue(41, body_block=block({"G01": "lou-login"})))
    before = (repo.local_refs(), repo.remote_refs())
    res = propose(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.stdout == "ASSIGNEES confirmed P=41\n"
    assert res.stderr == ""
    calls = repo.gh.calls()
    assert not any("git/ref/heads" in " ".join(c) for c in calls)  # check not run
    assert not any(c[0] == "fetch" for c in repo.git_calls())
    assert calls[0] == ["api", "user", "-q", ".login"]
    assert calls[1] == [
        "issue",
        "list",
        "--repo",
        REPO_SLUG,
        "--state",
        "open",
        "--limit",
        "500",
        "--json",
        "number,title,body,author",
    ]
    assert (repo.local_refs(), repo.remote_refs()) == before
    assert_read_only(repo)


def test_a_full_500_issue_list_refuses_instead_of_reporting_no_candidate(
    repo: ScratchRepo,
) -> None:
    repo.push_branch(repo.roles.staging, repo.x)
    # 500 strangers' issues fill the cap; a real parent could be the 501st and be cut off.
    list_issues(repo, *[parent_issue(i, author="mallory") for i in range(1, 501)])
    res = propose(repo)
    assert res.code == 1
    assert res.line.startswith("REFUSE gh_failed: "), res.line
    assert "500" in res.line
    assert res.stderr == ""


def test_same_staging_without_a_parent_is_a_check_refusal(repo: ScratchRepo) -> None:
    repo.push_branch(repo.roles.staging, repo.x)
    res = propose(repo)
    assert res.code == 1
    assert res.line.startswith("REFUSE already_on_staging: ")
    assert res.stderr == ""


def test_stranger_lookalike_parent_is_ignored(repo: ScratchRepo) -> None:
    repo.push_branch(repo.roles.staging, repo.x)
    list_issues(
        repo,
        parent_issue(41, body_block=block({"G01": "mallory"}), author="mallory"),
    )
    res = propose(repo)
    assert "ASSIGNEES" not in res.stdout
    assert res.line.startswith("REFUSE already_on_staging: ")  # the check did run


@pytest.mark.parametrize(
    "lookalike",
    [
        {"title": "candidate 1234567"},
        {"marker": False},
    ],
)
def test_lookalike_without_the_title_or_marker_is_ignored(
    repo: ScratchRepo, lookalike: dict
) -> None:
    write_team(repo, team([person("kim", role="approver")]))
    list_issues(
        repo, parent_issue(41, body_block=block({"G01": "lou-login"}), **lookalike)
    )
    res = propose(repo)
    assert "ASSIGNEES" not in res.stdout
    assert any(line.startswith("TEAM ok ") for line in res.lines)


@pytest.mark.parametrize(
    "bad_block",
    [
        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou-login",
        "<!-- sc:release-testing assignees confirmed\nG01 lou-login\n-->",
        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou login\n-->",
        "<!-- sc:release-testing assignees\nparent kim-login\n-->",
        "<!-- sc:release-testing assignees confirmed\nparent -\nG01 lou-login\n-->",
        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nparent lou-login\n-->",
        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou-login\nG01 -\n-->",
        # no closing line, and only text that fits the line shape after the block
        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou-login\n\nG02 max\nG03 -",
    ],
)
def test_block_that_is_not_confirmed_or_not_well_formed_does_not_count(
    repo: ScratchRepo, bad_block: str
) -> None:
    write_team(repo, team([person("kim", role="approver")]))
    list_issues(repo, parent_issue(41, body_block=bad_block))
    res = propose(repo)
    assert "ASSIGNEES" not in res.stdout
    assert any(line.startswith("TEAM ok ") for line in res.lines)


def test_open_parent_without_a_block_still_asks(repo: ScratchRepo) -> None:
    write_team(repo, team([person("kim", role="approver")]))
    list_issues(repo, parent_issue(41))
    res = propose(repo)
    assert res.code == 0
    assert "ASSIGNEES" not in res.stdout
    assert assigns(res)["parent"][0] == "kim-login"


def test_two_open_candidate_parents_are_refused(repo: ScratchRepo) -> None:
    list_issues(repo, parent_issue(41), parent_issue(42))
    res = propose(repo)
    assert res.code == 1
    assert res.line.startswith("REFUSE candidate_open: ")
    assert "#41" in res.line and "#42" in res.line


def test_gh_failures_are_refusals(repo: ScratchRepo) -> None:
    repo.gh.fail(r"^api user", stderr="gh: bad credentials")
    res = propose(repo)
    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")


@pytest.mark.parametrize("sub", ["propose", "open", "rows"])
def test_an_origin_that_is_the_upstream_project_is_refused(
    repo: ScratchRepo, sub: str
) -> None:
    extra = {
        "propose": ["--commit", repo.x],
        "open": ["--commit", repo.x],
        "rows": ["--parent", "41", "--commit", repo.x],
    }[sub]
    res = repo.run(
        FILE_TESTS,
        sub,
        *extra,
        *repo.roles.args(),
        env={"FAKE_ORIGIN_URL": UPSTREAM_ORIGIN_URL},
    )
    assert res.code == 1 and res.stderr == "", (res.stdout, res.stderr)
    assert len(res.lines) == 1 and res.line.startswith("REFUSE upstream_origin: ")
    assert repo.gh.calls() == []  # nothing was asked of GitHub


# ---------------------------------------------------------------------------
# Read-only, usage, text checks
# ---------------------------------------------------------------------------


def test_propose_writes_nothing(repo: ScratchRepo) -> None:
    write_team(repo, team([person("kim", role="approver")]))
    list_issues(repo, parent_issue(41))
    before = (repo.local_refs(), repo.remote_refs())
    res = propose(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert repo.gh.calls(), "the fake gh recorded no call"
    assert_read_only(repo)
    assert (repo.local_refs(), repo.remote_refs()) == before


@pytest.mark.parametrize(
    "drop", ["--commit", "--development", "--staging", "--release"]
)
def test_a_missing_argument_is_a_usage_error(repo: ScratchRepo, drop: str) -> None:
    res = propose(repo, drop=drop)
    assert res.code == 2 and res.stdout == ""
    assert f"missing {drop}" in res.stderr
    assert repo.gh.calls() == []


def test_usage_errors_for_the_dispatcher_and_unknown_flags(repo: ScratchRepo) -> None:
    for args in ([], ["frobnicate"], ["propose", "--nope", "x"], ["propose", "--team"]):
        res = repo.run(FILE_TESTS, *args)
        assert res.code == 2 and res.stdout == "", args
        assert "usage: file-tests.sh" in res.stderr


def test_script_is_executable_and_has_no_forbidden_text() -> None:
    assert FILE_TESTS.stat().st_mode & 0o111
    text = FILE_TESTS.read_text(encoding="utf-8")
    assert text.startswith("#!/bin/bash\n")
    for banned in ("--admin", "--squash", "--rebase", "--auto", "--delete-branch"):
        assert banned not in text
    for dash in (chr(0x2014), chr(0x2013)):
        assert dash not in text
    assert "branch-roles" not in text
    assert "src/superclaude" not in text


# ---------------------------------------------------------------------------
# The assignee block: one writer, one reader (reused by open and rows)
# ---------------------------------------------------------------------------


def _bash(snippet: str, *args: str, stdin: str = "") -> subprocess.CompletedProcess:
    return subprocess.run(
        [str(BASH), "-c", f'source "{FILE_TESTS}"; {snippet}', "t", *args],
        input=stdin,
        text=True,
        capture_output=True,
        timeout=30,
    )


def test_block_round_trips_through_render_and_read(tmp_path: Path) -> None:
    table = tmp_path / "table.txt"
    table.write_text(
        "parent kim-login\nG01 lou-login\nG09 -\nC1 max\n", encoding="utf-8"
    )
    shown = _bash('render_assignee_block "$1"', str(table))
    assert shown.returncode == 0, shown.stderr
    assert shown.stdout == block({"G01": "lou-login", "G09": "-", "C1": "max"}) + "\n"
    body = f"## Heading\ntext\n{shown.stdout}more text\n"
    back = _bash("read_assignee_block", stdin=body)
    assert back.returncode == 0, back.stderr
    assert back.stdout == table.read_text(encoding="utf-8")


def test_render_refuses_a_table_without_a_parent_line(tmp_path: Path) -> None:
    table = tmp_path / "table.txt"
    table.write_text("G01 lou-login\n", encoding="utf-8")
    assert _bash('render_assignee_block "$1"', str(table)).returncode == 1


def test_read_accepts_crlf_bodies() -> None:
    body = block({"G01": "lou-login"}).replace("\n", "\r\n") + "\r\n"
    res = _bash("read_assignee_block", stdin=body)
    assert res.returncode == 0 and res.stdout == "parent kim-login\nG01 lou-login\n"


OPEN_LINE = "<!-- sc:release-testing assignees confirmed"


@pytest.mark.parametrize(
    "body",
    [
        f"{OPEN_LINE}\nparent -\nG01 lou-login\n-->\n",
        f"{OPEN_LINE}\nparent kim-login\nparent lou-login\n-->\n",
        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG01 lou-login\n-->\n",
        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG01 -\n-->\n",
        f"{OPEN_LINE}\nG01 lou-login\n-->\n",
        # no closing line: the lines after the opening fit the line shape, nothing closes it
        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG02 max\n",
        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\n\nmore text\nG02 max\n",
        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\n--> \n",
    ],
)
def test_read_refuses_a_block_that_is_not_confirmed_closed_and_unique(
    body: str,
) -> None:
    res = _bash("read_assignee_block", stdin=body)
    assert res.returncode == 1 and res.stdout == "", (body, res.stdout)


@pytest.mark.parametrize(
    "table",
    [
        "parent kim-login\nG01 lou-login\n-->\nG02 max\n",  # a closing line inside
        "parent -\nG01 lou-login\n",
        "parent kim-login\nparent lou-login\n",
        "parent kim-login\nG01 lou-login\nG01 max\n",
        "parent kim-login\nG01 lou login\n",  # a malformed row
        "parent kim-login\nG01\n",
        "parent kim-login\ng01 lou-login\n",
        "parent kim-login\nG01 -lou\n",  # a login that fails the login rule
        "parent kim-login\nG01 lou_login\n",
        "parent kim-login\n\nG01 lou-login\n",  # an empty line
        "G01 lou-login\n",
        "",
    ],
)
def test_render_refuses_a_table_that_does_not_read_back_identically(
    tmp_path: Path, table: str
) -> None:
    path = tmp_path / "table.txt"
    path.write_text(table, encoding="utf-8")
    res = _bash('render_assignee_block "$1"', str(path))
    assert res.returncode == 1 and res.stdout == "", (table, res.stdout)


@pytest.mark.parametrize(
    "table",
    [
        "parent kim-login\nG01 lou-login\nG09 -\nC1 max\n",
        "parent kim-login\nG09 lou-login\nG09C -\nG10 -\n",
        "parent kim-login\n",
    ],
)
def test_render_then_read_gives_the_same_table(tmp_path: Path, table: str) -> None:
    path = tmp_path / "table.txt"
    path.write_text(table, encoding="utf-8")
    shown = _bash('render_assignee_block "$1"', str(path))
    assert shown.returncode == 0, shown.stderr
    back = _bash("read_assignee_block", stdin=f"text\n{shown.stdout}text\n")
    assert back.returncode == 0 and back.stdout == table
    again = tmp_path / "again.txt"
    again.write_text(back.stdout, encoding="utf-8")
    assert _bash('render_assignee_block "$1"', str(again)).stdout == shown.stdout


# ---------------------------------------------------------------------------
# open (Task 11: D4.2, D4.5 parent column, D4.6 assignee block, D13 item 3a)
# ---------------------------------------------------------------------------

PARENT_TEMPLATE = SKILL_DIR / "templates" / "parent-body.md"
NEW_P = 57
TABLE = "parent kim-login\nG01 lou-login\nG09 -\n"
COLLABORATORS_OF_REPO = [
    {"login": "kim-login", "permissions": {"push": True}},
    {"login": "lou-login", "permissions": {"push": True, "admin": False}},
    {"login": "reader", "permissions": {"push": False, "pull": True}},
]
TRIGGER = "issue-watch:trigger"
CLOSING = "<!-- sc:issue:create template=issue-feature-simple -->"


@pytest.fixture()
def prep(repo: ScratchRepo) -> FakePrepare:
    p = FakePrepare(repo.bin_dir, repo.root)
    repo.extra_env.update(p.env())
    return p


def created_body(repo: ScratchRepo, x: str) -> str:
    """The body the script must create: the template with its three slots filled."""
    text = PARENT_TEMPLATE.read_text(encoding="utf-8")
    filled = block({"G01": "lou-login", "G09": "-"})
    return (
        text.replace("{{COMMIT}}", x)
        .replace("{{STAGING}}", repo.roles.staging)
        .replace("{{ASSIGNEES}}", filled)
    )


def view_json(
    body: str,
    type_name: str | None = "Task",
    labels: tuple[str, ...] = ("enhancement",),
) -> dict:
    return {
        "issueType": {"name": type_name} if type_name else None,
        "labels": [{"name": name} for name in labels],
        "body": body,
    }


def existing(
    repo: ScratchRepo,
    number: int,
    x: str,
    *,
    author: str = ME,
    body: str | None = None,
) -> dict:
    return {
        "number": number,
        "title": CANDIDATE_TITLE,
        "body": created_body(repo, x) if body is None else body,
        "author": {"login": author},
    }


def arm(repo: ScratchRepo, *, view: dict | None = None) -> None:
    """The answers of a repository where the parent can be created and read back."""
    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS_OF_REPO)
    repo.gh.on(
        r"^api repos/acme/widgets/issue-types",
        stdout=[{"name": "Task"}, {"name": "Test"}],
    )
    repo.gh.on(r"^label list ", stdout=[{"name": "enhancement"}, {"name": "bug"}])
    repo.gh.on(
        r"^issue create ", stdout=f"https://github.com/{REPO_SLUG}/issues/{NEW_P}\n"
    )
    repo.gh.on(
        rf"^issue view {NEW_P} ",
        stdout=view if view is not None else view_json(created_body(repo, repo.x)),
    )


def assignees_file(repo: ScratchRepo, text: str = TABLE) -> Path:
    path = repo.root / "assignees.txt"
    path.write_text(text, encoding="utf-8")
    return path


def run_open(
    repo: ScratchRepo,
    *extra: str,
    commit: str | bool | None = True,
    table: str | None = TABLE,
) -> Result:
    args = ["open", *repo.roles.args()]
    if commit is True:
        commit = repo.x
    if commit:
        args += ["--commit", str(commit)]
    if table is not None:
        args += ["--assignees", str(assignees_file(repo, table))]
    return repo.run(FILE_TESTS, *args, *extra)


def creates(repo: ScratchRepo) -> list[list[str]]:
    return [c for c in repo.gh.calls() if c[:2] == ["issue", "create"]]


OPEN_GH_READS = (
    ["issue", "list"],
    ["issue", "view"],
    ["label", "list"],
)


def assert_open_writes_at_most_the_parent(repo: ScratchRepo, n_create: int) -> None:
    """Every gh call is a read, except the counted 'issue create'; no git ref moved."""
    for call in repo.gh.calls():
        assert not WRITE_FLAGS & set(call), call
        if call[0] == "api":
            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
        else:
            assert call[:2] in [*OPEN_GH_READS, ["issue", "create"]], call
            assert call[call.index("--repo") + 1] == REPO_SLUG, call
    assert len(creates(repo)) == n_create
    git_verbs = {
        c[0] for c in repo.git_calls() if c and not is_prep_checkout(c, repo.tmp)
    }
    assert not git_verbs & {"push", "commit", "tag", "branch", "worktree", "update-ref"}


def unset_lines(res: Result) -> list[str]:
    return [line for line in res.lines if line.startswith("UNSET parent ")]


# -- state=new -----------------------------------------------------------------


def test_open_creates_the_parent_and_prints_state_new(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    res = run_open(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.stdout == f"PARENT {NEW_P} X={repo.x} state=new\n"
    assert res.stderr == ""
    # the exact argument vector of the one write
    (create,) = creates(repo)
    assert create[:-1] == [
        "issue",
        "create",
        "--repo",
        REPO_SLUG,
        "--type",
        "Task",
        "--label",
        "enhancement",
        "--title",
        f"[RELEASE TEST] candidate {repo.x[:7]}",
        "--body-file",
    ]
    # the body: the template with the three slots filled, the candidate marker and the block
    (sent,) = repo.gh.bodies()
    assert sent["argv"] == create
    assert sent["body"] == created_body(repo, repo.x)
    assert "{{" not in sent["body"]
    assert f"<!-- sc:release-testing candidate X={repo.x} -->\n" in sent["body"]
    assert block({"G01": "lou-login", "G09": "-"}) in sent["body"]
    assert f"promoted to {repo.roles.staging} for testing" in sent["body"]
    assert_open_writes_at_most_the_parent(repo, 1)


def test_open_runs_the_settings_pass_with_the_call_line_of_d45(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    assert run_open(repo).code == 0
    (call,) = prep.calls()
    assert call[:-1] == [
        str(prep.script),
        "--repo",
        REPO_SLUG,
        "--issue",
        str(NEW_P),
        "--no-label",
        "--assignee",
        "kim-login",
        "--priority",
        "high",
        "--complexity",
        "complex",
        "--status",
        "backlog",
        "--iteration",
        "current",
        "--membership-reads",
        "3",
        "--out",
    ]
    assert call[-1].endswith(f"prepare-{NEW_P}.json")
    (uv,) = prep.uv_calls()
    assert uv[:3] == ["run", "--no-project", "python"]
    # the helper ran after the parent was created, and the read-back came last
    names = [c[:2] for c in repo.gh.calls()]
    assert names.index(["issue", "create"]) < names.index(["issue", "view"])


def test_open_filling_the_body_never_interprets_a_value(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    # the role value of --staging is plain text in the body, whatever characters it holds
    roles = repo.roles
    assert roles.staging in created_body(repo, repo.x)
    arm(repo)
    assert run_open(repo).code == 0
    (sent,) = repo.gh.bodies()
    assert roles.staging in sent["body"]


# -- state=open, the rerun, the lock ---------------------------------------------


@pytest.mark.parametrize("commit", [True, None])
def test_open_with_an_open_parent_of_the_same_x_runs_the_pass_again(
    repo: ScratchRepo, prep: FakePrepare, commit: bool | None
) -> None:
    arm(repo)
    list_issues(repo, existing(repo, 41, repo.x))
    repo.gh.on(r"^issue view 41 ", stdout=view_json(created_body(repo, repo.x)))
    res = run_open(repo, commit=commit, table=None)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.stdout == f"PARENT 41 X={repo.x} state=open\n"
    (call,) = prep.calls()
    assert call[call.index("--issue") + 1] == "41"
    assert call[call.index("--assignee") + 1] == "kim-login"  # from the parent's block
    assert_open_writes_at_most_the_parent(repo, 0)
    flat = [" ".join(c) for c in repo.gh.calls()]
    assert not any("git/ref/heads" in c for c in flat)  # check not run
    assert not any("collaborators" in c for c in flat)


def test_open_finishes_a_parent_whose_first_settings_pass_failed(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    prep.reply(
        "prepared: assignee @kim-login\n"
        "not set: Iteration current: no iteration covers today\n"
        "prepare: partial\n"
    )
    first = run_open(repo)
    assert first.code == 1
    assert first.lines == [
        "UNSET parent Iteration current: no iteration covers today",
        f"PARENT {NEW_P} X={repo.x} state=new",
    ]
    # the parent exists now: a rerun finds it, runs the pass again, and still fails
    list_issues(repo, existing(repo, NEW_P, repo.x))
    second = run_open(repo, table=None)
    assert second.code == 1
    assert second.lines == [
        "UNSET parent Iteration current: no iteration covers today",
        f"PARENT {NEW_P} X={repo.x} state=open",
    ]
    assert len(prep.calls()) == 2
    # and once the setting can be made, the third run is clean
    prep.reply(PREPARE_COMPLETE)
    third = run_open(repo, table=None)
    assert third.code == 0 and third.stdout == f"PARENT {NEW_P} X={repo.x} state=open\n"
    assert len(prep.calls()) == 3
    assert_open_writes_at_most_the_parent(repo, 1)  # one create over the three runs


def test_open_refuses_another_x_naming_the_open_parent(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    other = "b" * 40
    list_issues(repo, existing(repo, 41, other))
    res = run_open(repo)
    assert res.code == 1
    assert res.stdout == f"REFUSE candidate_open P=41 X={other}\n"
    assert prep.calls() == []
    assert_open_writes_at_most_the_parent(repo, 0)
    assert not [c for c in repo.gh.calls() if c[:2] == ["issue", "view"]]


def test_open_accepts_a_short_commit_that_starts_the_parents_x(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    list_issues(repo, existing(repo, 41, repo.x))
    repo.gh.on(r"^issue view 41 ", stdout=view_json(created_body(repo, repo.x)))
    res = run_open(repo, commit=repo.x[:9].upper(), table=None)
    assert res.stdout == f"PARENT 41 X={repo.x} state=open\n"


def test_open_with_two_parents_refuses_naming_both(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    list_issues(repo, existing(repo, 41, repo.x), existing(repo, 42, "c" * 40))
    res = run_open(repo)
    assert res.code == 1
    assert res.line.startswith("REFUSE candidate_open: ")
    assert f"P=41 X={repo.x}" in res.line and f"P=42 X={'c' * 40}" in res.line
    assert prep.calls() == []
    assert_open_writes_at_most_the_parent(repo, 0)


def test_open_ignores_a_parent_of_another_author(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    # a stranger's lookalike (same title, same marker) neither locks nor becomes the state
    list_issues(repo, existing(repo, 41, "b" * 40, author="mallory"))
    res = run_open(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.stdout == f"PARENT {NEW_P} X={repo.x} state=new\n"
    assert_open_writes_at_most_the_parent(repo, 1)


def test_open_refuses_an_open_parent_without_the_assignee_block(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    bare = created_body(repo, repo.x).replace(
        block({"G01": "lou-login", "G09": "-"}), ""
    )
    list_issues(repo, existing(repo, 41, repo.x, body=bare))
    res = run_open(repo, table=None)
    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
    assert prep.calls() == []


# -- the check, the assignee table ------------------------------------------------


def test_open_stops_at_a_refusal_of_check_and_writes_nothing(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    repo.push_branch(repo.roles.staging, repo.x)
    res = run_open(repo)
    assert res.code == 1
    assert res.line.startswith("REFUSE already_on_staging: ")
    assert prep.calls() == []
    assert_open_writes_at_most_the_parent(repo, 0)
    assert not any("collaborators" in " ".join(c) for c in repo.gh.calls())


def test_open_without_assignees_is_no_assignees(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    res = run_open(repo, table=None)
    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
    assert prep.calls() == []
    assert_open_writes_at_most_the_parent(repo, 0)


@pytest.mark.parametrize(
    "table",
    [
        "G01 lou-login\n",  # no parent line
        "parent -\nG01 lou-login\n",
        "parent kim-login\nG01 lou login\n",  # not a well-formed line
        "parent kim-login\nG01 lou-login\nG01 -\n",  # a row twice
        "parent kim-login\n-->\nG02 lou-login\n",  # a closing line inside
        "",
    ],
)
def test_open_with_a_table_that_is_not_well_formed_is_no_assignees(
    repo: ScratchRepo, prep: FakePrepare, table: str
) -> None:
    arm(repo)
    res = run_open(repo, table=table)
    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: "), res.stdout
    assert_open_writes_at_most_the_parent(repo, 0)


def test_open_with_a_missing_assignees_file_is_no_assignees(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    res = run_open(repo, "--assignees", str(repo.root / "nope.txt"), table=None)
    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
    assert_open_writes_at_most_the_parent(repo, 0)


@pytest.mark.parametrize(
    ("table", "named"),
    [
        ("parent kim-login\nG01 mallory\n", ["mallory"]),
        ("parent kim-login\nG01 reader\n", ["reader"]),  # listed, but no push
        ("parent mallory\nG01 lou-login\n", ["mallory"]),
        ("parent kim-login\nG01 mallory\nG02 reader\nG03 -\n", ["mallory", "reader"]),
    ],
)
def test_open_refuses_a_login_that_is_not_a_collaborator_with_push(
    repo: ScratchRepo, prep: FakePrepare, table: str, named: list[str]
) -> None:
    arm(repo)
    res = run_open(repo, table=table)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.line.startswith("REFUSE assignee_refused: ")
    for login in named:
        assert login in res.line
    assert "lou-login" not in res.line and "kim-login" not in res.line
    assert prep.calls() == []
    assert_open_writes_at_most_the_parent(repo, 0)


def test_open_compares_logins_without_regard_to_case(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    res = run_open(repo, table="parent KIM-Login\nG01 Lou-login\n")
    assert res.code == 0, (res.stdout, res.stderr)


@pytest.mark.parametrize("missing", ["type", "label"])
def test_open_refuses_before_creating_when_the_repository_lacks_the_type_or_label(
    repo: ScratchRepo, prep: FakePrepare, missing: str
) -> None:
    arm(repo)
    if missing == "type":
        repo.gh.on(r"^api repos/acme/widgets/issue-types", stdout=[{"name": "Test"}])
    else:
        repo.gh.on(r"^label list ", stdout=[{"name": "bug"}])
    res = run_open(repo)
    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
    assert ("Task" if missing == "type" else "enhancement") in res.line
    assert prep.calls() == []
    assert_open_writes_at_most_the_parent(repo, 0)


def test_open_refuses_when_gh_issue_create_prints_no_issue_url(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    repo.gh.on(r"^issue create ", stdout="created\n")
    res = run_open(repo)
    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
    assert "run open again" in res.line
    assert prep.calls() == []


def test_open_refuses_when_gh_issue_create_fails(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    repo.gh.on(r"^issue create ", stderr="boom\x1b[31m\nUNSET parent forged", code=1)
    res = run_open(repo)
    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
    assert "\x1b" not in res.stdout and "UNSET" not in res.stdout.split("gh issue")[0]


# -- the settings helper: its lines, not its exit code -----------------------------


def test_an_installed_helper_without_the_new_flags_is_an_unset(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    prep.reply(
        "",
        "usage: issue_prepare.py [-h] --repo REPO\n"
        "issue_prepare.py: error: unrecognized arguments: --assignee kim-login\n",
        2,
    )
    res = run_open(repo)
    assert res.code == 1
    (line,) = unset_lines(res)
    assert line.startswith("UNSET parent settings: ")
    assert "exit 2" in line and "without the new flags" in line
    assert "usage: issue_prepare.py" in line
    assert res.lines[-1] == f"PARENT {NEW_P} X={repo.x} state=new"


@pytest.mark.parametrize(
    ("stdout", "code", "expected"),
    [
        # a not set line is an UNSET even when the helper ends complete and exits 0
        (
            "prepared: assignee @kim-login\nnot set: field Priority: write denied\n"
            "prepare: complete\n",
            0,
            ["UNSET parent field Priority: write denied"],
        ),
        # partial with the lines that say what failed: one UNSET each, no extra line
        (
            "not set: Project: project not resolved\nnot set: assignee: assignee_refused\n"
            "prepare: partial\n",
            0,
            [
                "UNSET parent Project: project not resolved",
                "UNSET parent assignee: assignee_refused",
            ],
        ),
        # partial with no not set line: still an UNSET
        ("prepared: assignee @kim-login\nprepare: partial\n", 0, ["settings"]),
        ("prepare: failed\n", 1, ["settings"]),
        ("", 0, ["settings"]),
        ("prepare: complete\nnote: something\n", 0, ["settings"]),  # not the last line
    ],
)
def test_the_helpers_lines_decide_not_its_exit_code(
    repo: ScratchRepo,
    prep: FakePrepare,
    stdout: str,
    code: int,
    expected: list[str],
) -> None:
    arm(repo)
    prep.reply(stdout, "", code)
    res = run_open(repo)
    assert res.code == 1, (res.stdout, res.stderr)
    got = unset_lines(res)
    assert len(got) == len(expected), res.stdout
    for line, want in zip(got, expected, strict=True):
        assert line.startswith(
            want if want.startswith("UNSET") else f"UNSET parent {want}:"
        )
        if want.startswith("UNSET"):
            assert line == want
    assert res.lines[-1] == f"PARENT {NEW_P} X={repo.x} state=new"


def test_a_clean_helper_run_with_a_nonzero_exit_code_is_still_complete(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    # the lines decide: 'prepare: complete' as the last line, whatever the exit code says
    arm(repo)
    prep.reply(PREPARE_COMPLETE, "", 1)
    assert run_open(repo).code == 0


def test_helper_text_never_forges_a_line_or_carries_a_control_character(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    prep.reply(
        "not set: assignee: a\x1b[31mb\rPARENT 1 X=zz state=open\n"
        "prepare: partial\n"
        "x" * 500,
        "",
        0,
    )
    res = run_open(repo)
    assert res.code == 1
    assert not re.search(r"[\x00-\x09\x0b-\x1f\x7f]", res.stdout)
    assert [line for line in res.lines if line.startswith("PARENT ")] == [
        f"PARENT {NEW_P} X={repo.x} state=new"
    ]
    assert all(len(line) < 300 for line in res.lines)


# -- the read-backs ------------------------------------------------------------------


def broken_body(repo: ScratchRepo, how: str) -> str:
    body = created_body(repo, repo.x)
    if how == "no_candidate_marker":
        return body.replace(f"<!-- sc:release-testing candidate X={repo.x} -->\n", "")
    if how == "other_candidate_marker":
        return body.replace(f"X={repo.x}", f"X={'d' * 40}")
    if how == "no_closing_marker":
        return body.replace(CLOSING + "\n", "")
    if how == "no_marker_at_all":
        return "## Feature Summary\nplain text\n"
    if how == "missing_heading":
        return body.replace("## Out of Scope\n", "")
    if how == "out_of_order":
        return (
            body.replace("## Priority\n", "## TMP\n")
            .replace("## Fix approach\n", "## Priority\n")
            .replace("## TMP\n", "## Fix approach\n")
        )
    raise AssertionError(how)


@pytest.mark.parametrize(
    "how",
    [
        "no_candidate_marker",
        "other_candidate_marker",
        "no_closing_marker",
        "no_marker_at_all",
        "missing_heading",
        "out_of_order",
    ],
)
def test_a_body_that_did_not_take_is_unset_body(
    repo: ScratchRepo, prep: FakePrepare, how: str
) -> None:
    arm(repo, view=view_json(broken_body(repo, how)))
    res = run_open(repo)
    assert res.code == 1, (res.stdout, res.stderr)
    (line,) = unset_lines(res)
    assert line.startswith("UNSET parent body: ")
    assert res.lines[-1] == f"PARENT {NEW_P} X={repo.x} state=new"


def test_a_body_with_windows_line_endings_is_accepted(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    body = created_body(repo, repo.x).replace("\n", "\r\n")
    arm(repo, view=view_json(body))
    assert run_open(repo).code == 0


def test_a_parent_without_a_type_is_unset_type(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo, view=view_json(created_body(repo, repo.x), type_name=None))
    res = run_open(repo)
    assert res.code == 1
    (line,) = unset_lines(res)
    assert line.startswith("UNSET parent type: ")


def test_a_parent_of_another_type_is_unset_type(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo, view=view_json(created_body(repo, repo.x), type_name="Bug"))
    res = run_open(repo)
    assert res.code == 1
    (line,) = unset_lines(res)
    assert line.startswith("UNSET parent type: ")


def test_a_parent_without_the_label_is_unset_label(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo, view=view_json(created_body(repo, repo.x), labels=()))
    res = run_open(repo)
    assert res.code == 1
    (line,) = unset_lines(res)
    assert line.startswith("UNSET parent label: ") and "enhancement" in line


def test_a_present_trigger_label_is_an_unset(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(
        repo,
        view=view_json(created_body(repo, repo.x), labels=("enhancement", TRIGGER)),
    )
    res = run_open(repo)
    assert res.code == 1
    (line,) = unset_lines(res)
    assert line.startswith("UNSET parent label: ") and TRIGGER in line


def test_a_failed_read_back_is_an_unset_for_type_label_and_body(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    repo.gh.fail(rf"^issue view {NEW_P} ", stderr="HTTP 502")
    res = run_open(repo)
    assert res.code == 1
    assert [line.split(":")[0] for line in unset_lines(res)] == [
        "UNSET parent type",
        "UNSET parent label",
        "UNSET parent body",
    ]


def test_a_rerun_repeats_an_unset_that_the_pass_cannot_repair(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    list_issues(repo, existing(repo, 41, repo.x))
    repo.gh.on(
        r"^issue view 41 ",
        stdout=view_json(created_body(repo, repo.x), type_name=None),
    )
    for _ in range(2):
        res = run_open(repo, table=None)
        assert res.code == 1
        assert res.lines[0].startswith("UNSET parent type: ")
        assert res.lines[-1] == f"PARENT 41 X={repo.x} state=open"


# -- finding the helper ------------------------------------------------------------------


def test_helper_is_not_found_refuses_before_anything_is_written(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    del repo.extra_env["RELEASE_TESTING_PREPARE_SCRIPT"]
    res = run_open(repo)
    assert res.code == 1 and res.line.startswith(
        "REFUSE gh_failed: cannot find issue_prepare.py"
    )
    assert_open_writes_at_most_the_parent(repo, 0)


def test_helper_is_found_in_the_home_copy_first_then_the_project_copy(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    del repo.extra_env["RELEASE_TESTING_PREPARE_SCRIPT"]
    rel = Path(".claude/skills/sc-issue-protocol/scripts/issue_prepare.py")
    project = prep.install_at(repo.work.resolve() / rel)
    res = run_open(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert prep.calls()[-1][0] == str(project)  # only the project copy exists
    home = prep.install_at(repo.home / rel)
    res = run_open(repo)
    assert res.code == 0, (res.stdout, res.stderr)
    assert prep.calls()[-1][0] == str(home)  # both exist: the installed copy wins


# -- usage and text --------------------------------------------------------------------


@pytest.mark.parametrize("drop", ["--development", "--staging", "--release"])
def test_open_with_a_missing_role_is_a_usage_error(
    repo: ScratchRepo, prep: FakePrepare, drop: str
) -> None:
    args = ["open", "--commit", repo.x, *repo.roles.args()]
    i = args.index(drop)
    del args[i : i + 2]
    res = repo.run(FILE_TESTS, *args)
    assert res.code == 2 and res.stdout == ""
    assert f"missing {drop}" in res.stderr
    assert repo.gh.calls() == []


def test_open_without_a_commit_and_without_a_parent_is_a_usage_error(
    repo: ScratchRepo, prep: FakePrepare
) -> None:
    arm(repo)
    res = run_open(repo, commit=None)
    assert res.code == 2 and res.stdout == ""
    assert "missing --commit" in res.stderr
    assert_open_writes_at_most_the_parent(repo, 0)


def test_flags_of_one_subcommand_are_refused_by_the_other(repo: ScratchRepo) -> None:
    res = repo.run(FILE_TESTS, "open", *repo.roles.args(), "--team", "x")
    assert res.code == 2 and "--team is not an option of open" in res.stderr
    res = repo.run(
        FILE_TESTS,
        "propose",
        "--commit",
        repo.x,
        *repo.roles.args(),
        "--assignees",
        "x",
    )
    assert res.code == 2 and "--assignees is not an option of propose" in res.stderr
    for bad in ("-x", "a\nb"):
        res = repo.run(FILE_TESTS, "open", *repo.roles.args(), "--assignees", bad)
        assert res.code == 2 and res.stdout == ""


def test_the_script_names_the_trigger_label_once_and_runs_the_helper_through_uv() -> (
    None
):
    text = FILE_TESTS.read_text(encoding="utf-8")
    assert text.count(TRIGGER) == 1
    assert "uv run --no-project python" in text
    assert text.count("RELEASE_TESTING_PREPARE_SCRIPT") >= 2  # documented, then read
    # nothing untrusted reaches a sed or awk program: the one awk program of the block
    # reader takes constants, and no sed program is used at all
    assert not re.search(r"\bsed\b", text.split("set -u -o pipefail")[1])
    assert "~/.claude/skills/sc-issue-protocol/scripts/" in text


def test_read_consumes_all_of_its_input_so_a_long_body_never_breaks_the_pipe() -> None:
    # An awk that exited at the closing line would let the writer of a long body die of
    # SIGPIPE, which pipefail turns into "no block" (seen as a rare failure of open).
    body = block({"G01": "lou-login"}) + "\n" + "filler line\n" * 40000
    res = _bash("read_assignee_block", stdin=body)
    assert res.returncode == 0, res.stderr
    assert res.stdout == "parent kim-login\nG01 lou-login\n"
    # the same for a second block after the first: only the first one counts
    twice = block({"G01": "lou-login"}) + "\n" + block({"G01": "max"}) + "\n"
    assert _bash("read_assignee_block", stdin=twice).stdout == res.stdout


def test_parent_login_reads_the_whole_table() -> None:
    res = _bash(
        "parent_login", stdin="G01 lou-login\nparent kim-login\n" + "G02 -\n" * 30000
    )
    assert res.returncode == 0 and res.stdout == "kim-login\n"
    assert _bash("parent_login", stdin="G01 lou-login\n").returncode == 1


# ---------------------------------------------------------------------------
# rows (Task 12: D4.3, D4.4, D4.5, D4.6, D13 items 3 and 3a)
# ---------------------------------------------------------------------------

ROW_TEMPLATE_FILE = SKILL_DIR / "templates" / "test-body.md"
PARENT_N = 41
SUBS_PATH = rf"^api repos/{REPO_SLUG}/issues/{PARENT_N}/sub_issues"

# (id, name, covers, steps file, paths, safety, complexity)
DEFAULT_CATALOGUE = [
    ("G01", "Routing and help", "cmd:help", "G01-a.md", "src/a/**", "no", "Medium"),
    ("G02", "Review", "cmd:review", "G02-b.md", "src/b/**", "no", "Simple"),
    ("C1", "CI green", "", "XC-cross-cutting.md", "**", "yes", "Simple"),
    ("U1", "Fresh install", "", "XC-cross-cutting.md", "**", "no", "Medium"),
]
G01_STEPS = """covers: cmd:help

### Tier A
#### cmd: help
**Do:**
```bash
echo "exit=$?"
```
**Expected result:** prints the usage block
**Result:**

### Tier B
#### Step 2
**Do:** run it
**Expected result:**
exit=0

### Tier C
#### cmd: recommend
**Expected result:** loads its skill
"""
G02_STEPS = """covers: cmd:review

### Tier A
#### cmd: review
**Expected result:** exits 0

### Tier C
"""
XC_STEPS = """# Cross-cutting rows

#### row: C1
**Do:** gate G2
**Expected result:** the newest attempt is success

#### row: U1
**Do:** install
**Expected result:** counts equal
"""
DEFAULT_STEPS = {
    "G01-a.md": G01_STEPS,
    "G02-b.md": G02_STEPS,
    "XC-cross-cutting.md": XC_STEPS,
}
DEFAULT_IDS = ["G01", "G01C", "G02", "C1", "U1"]
ROW_TABLE = {"G01": "lou-login", "G02": "-", "C1": "kim-login", "U1": "max-login"}
STEP_DIR = "docs/testing/release"


@pytest.fixture()
def skill(tmp_path: Path) -> Path:
    """A copy of the skill folder, so a test can give it its own catalogue."""
    dest = tmp_path / "skill-copy"
    shutil.copytree(SKILL_DIR, dest, ignore=shutil.ignore_patterns("__pycache__"))
    return dest


def make_world(
    repo: ScratchRepo,
    skill: Path,
    rows: list[tuple] | None = None,
    steps: dict[str, str] | None = None,
) -> str:
    """Write the fixture catalogue, commit the fixture step files, return X."""
    head = "| id | name | covers | steps | paths | safety | complexity |\n"
    lines = [head, "|---|---|---|---|---|---|---|\n"]
    for rid, name, covers, step, paths, safety, cx in rows or DEFAULT_CATALOGUE:
        lines.append(
            f"| {rid} | {name} | {covers} | {STEP_DIR}/{step} | {paths} "
            f"| {safety} | {cx} |\n"
        )
    (skill / "templates" / "catalogue.md").write_text(
        "<!-- fixture catalogue -->\n\n" + "".join(lines), encoding="utf-8"
    )
    files: dict[str, str | None] = {
        f"{STEP_DIR}/{name}": text
        for name, text in (DEFAULT_STEPS if steps is None else steps).items()
    }
    x = repo.commit(repo.roles.development, files, "fixture step files")
    repo.fetch()
    return x


def rows_parent(
    x: str,
    table: dict[str, str] | None = None,
    *,
    author: str = ME,
    number: int = PARENT_N,
    no_block: bool = False,
) -> dict:
    body = "## Feature Summary\nA candidate.\n"
    if not no_block:
        body += block(ROW_TABLE if table is None else table) + "\n"
    body += f"<!-- sc:release-testing candidate X={x} -->\n{CLOSING}\n"
    return {
        "number": number,
        "title": CANDIDATE_TITLE,
        "body": body,
        "author": {"login": author},
    }


def row_body(row_id: str, parent: int = PARENT_N) -> str:
    """A row body that the read-back accepts: the template with every slot filled."""
    text = ROW_TEMPLATE_FILE.read_text(encoding="utf-8")
    text = text.replace("{{ROW}}", row_id).replace("{{PARENT}}", str(parent))
    return re.sub(r"\{\{[A-Z_]+\}\}", "v", text)


def sub_issue(
    number: int, row_id: str, *, author: str = ME, parent: int = PARENT_N
) -> dict:
    return {
        "number": number,
        "title": f"[TEST {row_id}] something",
        "user": {"login": author},
        "body": row_body(row_id, parent),
    }


def arm_rows(
    repo: ScratchRepo,
    ids: list[str] | None = None,
    *,
    existing: dict[str, int] | None = None,
    first: int = 101,
    unlisted: tuple[str, ...] = (),
    views: dict[str, dict] | None = None,
    promotion: object = None,
) -> dict[str, int]:
    """The answers of a repository where the rows can be listed, created and read back.

    ``existing`` rows are in the first read of the sub-issue list; the others are created
    with the numbers ``first``, ``first + 1`` ...; the second read lists the created rows
    except those in ``unlisted``. ``views`` replaces the read-back JSON of a row.
    """
    ids = ids or DEFAULT_IDS
    existing = existing or {}
    numbers = dict(existing)
    new = [rid for rid in ids if rid not in existing]
    for k, rid in enumerate(new):
        numbers[rid] = first + k
    repo.gh.on(r"^api repos/acme/widgets/issue-types", stdout=[{"name": "Test"}])
    repo.gh.on(r"^label list ", stdout=[{"name": "enhancement"}])
    repo.gh.on(
        r"^pr list ",
        stdout=(
            [
                {"number": 33, "author": {"login": ME}},
                {"number": 99, "author": {"login": "stranger"}},
            ]
            if promotion is None
            else promotion
        ),
    )
    first_read = [sub_issue(n, rid) for rid, n in existing.items()]
    second_read = first_read + [
        sub_issue(numbers[rid], rid) for rid in new if rid not in unlisted
    ]
    repo.gh.on_seq(
        SUBS_PATH,
        [{"stdout": json.dumps(first_read)}, {"stdout": json.dumps(second_read)}],
    )
    if new:
        repo.gh.on_seq(
            r"^issue create ",
            [
                {"stdout": f"https://github.com/{REPO_SLUG}/issues/{numbers[rid]}\n"}
                for rid in new
            ],
        )
    for rid, n in numbers.items():
        view = (views or {}).get(rid) or view_json(
            row_body(rid), type_name="Test", labels=("enhancement",)
        )
        repo.gh.on(rf"^issue view {n} ", stdout=view)
    return numbers


def setup_rows(
    repo: ScratchRepo,
    skill: Path,
    *,
    rows: list[tuple] | None = None,
    steps: dict[str, str] | None = None,
    table: dict[str, str] | None = None,
    ids: list[str] | None = None,
    parent: dict | None = None,
    **arm_kw: object,
) -> tuple[str, dict[str, int]]:
    x = make_world(repo, skill, rows, steps)
    list_issues(repo, parent or rows_parent(x, table))
    return x, arm_rows(repo, ids, **arm_kw)  # type: ignore[arg-type]


def run_rows(
    repo: ScratchRepo,
    skill: Path,
    x: str,
    *extra: str,
    parent: str = str(PARENT_N),
    drop: str | None = None,
) -> Result:
    args = ["rows", "--parent", parent, "--commit", x, *repo.roles.args(), *extra]
    if drop is not None:
        i = args.index(drop)
        del args[i : i + 2]
    return repo.run(skill / "scripts" / "file-tests.sh", *args)


def row_lines(res: Result, word: str) -> list[str]:
    return [line for line in res.lines if line.startswith(f"{word} ")]


def helper_args(prep: FakePrepare) -> dict[str, list[str]]:
    """The settings helper calls as {issue number: arguments after --repo R}."""
    out = {}
    for call in prep.calls():
        out[call[call.index("--issue") + 1]] = call[1:]
    return out


def create_bodies(repo: ScratchRepo) -> dict[str, str]:
    """The text sent with each 'gh issue create', keyed by row id (from its title)."""
    out = {}
    for sent in repo.gh.bodies():
        title = sent["argv"][sent["argv"].index("--title") + 1]
        out[re.match(r"\[TEST (\S+)\]", title).group(1)] = sent["body"]  # type: ignore[union-attr]
    return out


ROWS_GH_READS = (
    ["issue", "list"],
    ["issue", "view"],
    ["label", "list"],
    ["pr", "list"],
)


def assert_rows_writes_only_the_creates(repo: ScratchRepo, n_create: int) -> None:
    for call in repo.gh.calls():
        assert not WRITE_FLAGS & set(call), call
        if call[0] == "api":
            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
        else:
            assert call[:2] in [*ROWS_GH_READS, ["issue", "create"]], call
            assert call[call.index("--repo") + 1] == REPO_SLUG, call
    assert len(creates(repo)) == n_create
    git_verbs = {
        c[0] for c in repo.git_calls() if c and not is_prep_checkout(c, repo.tmp)
    }
    assert not git_verbs & {"push", "commit", "tag", "branch", "worktree", "update-ref"}


# -- FILED, the summary and the exact calls -----------------------------------------


def test_rows_files_every_row_and_prints_the_summary(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, nums = setup_rows(repo, skill)
    res = run_rows(repo, skill, x)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.stderr == ""
    assert res.lines == [
        "FILED G01 #101",
        "FILED G01C #102",
        "FILED G02 #103",
        "FILED C1 #104",
        "FILED U1 #105",
        *[f"SET {rid} #{nums[rid]} ok" for rid in DEFAULT_IDS],
        "ROWS filed=5 exists=0 orphan=0 unset=0",
    ]
    assert_rows_writes_only_the_creates(repo, 5)


def test_rows_create_argument_vector_is_exact(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, _ = setup_rows(repo, skill)
    assert run_rows(repo, skill, x).code == 0
    made = creates(repo)
    titles = [
        "[TEST G01] Routing and help (candidate #41)",
        "[TEST G01C] Routing and help (Tier C, live session) (candidate #41)",
        "[TEST G02] Review (candidate #41)",
        "[TEST C1] CI green (candidate #41)",
        "[TEST U1] Fresh install (candidate #41)",
    ]
    assert len(made) == 5
    for call, title, rid in zip(made, titles, DEFAULT_IDS, strict=True):
        assert call[:-1] == [
            "issue",
            "create",
            "--repo",
            REPO_SLUG,
            "--type",
            "Test",
            "--label",
            "enhancement",
            "--parent",
            "41",
            "--title",
            title,
            "--body-file",
        ]
        assert call[-1].endswith(f"row-{rid}.md")


def test_rows_body_is_the_template_filled(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, _ = setup_rows(repo, skill)
    assert run_rows(repo, skill, x).code == 0
    bodies = create_bodies(repo)
    g01 = bodies["G01"]
    assert g01.startswith("Runner: agent\nSafety: no\n## Feature Summary\n")
    assert "{{" not in g01
    assert "- [ ] cmd: help. Expected result: prints the usage block" in g01
    assert "- [ ] Step 2. Expected result: exit=0" in g01
    assert "cmd: recommend" not in g01  # a Tier C step is not a criterion of G01
    assert "Parent: #41. Promotion pull request: #33; no search is run." in g01
    assert f"Repo: {REPO_SLUG}. Base branch: {repo.roles.staging}." in g01
    assert "Covers: cmd:help. Paths: src/a/**." in g01
    assert "## Priority\nHigh: " in g01
    assert g01.endswith(f"<!-- sc:release-testing row=G01 parent=41 -->\n{CLOSING}\n")
    g01c = bodies["G01C"]
    assert g01c.startswith("Runner: live\nSafety: no\n")
    assert "- [ ] cmd: recommend. Expected result: loads its skill" in g01c
    assert "cmd: help" not in g01c.split("## Acceptance Criteria")[1].split("##")[0]
    assert g01c.endswith(f"<!-- sc:release-testing row=G01C parent=41 -->\n{CLOSING}\n")
    c1 = bodies["C1"]
    assert c1.startswith("Runner: agent\nSafety: yes\n")
    assert "## Priority\nUrgent: " in c1
    assert "- [ ] row: C1. Expected result: the newest attempt is success" in c1
    assert "Covers: CI green. Paths: **." in c1  # a cell with no names falls back
    for rid, text in bodies.items():
        assert f"<!-- sc:release-testing row={rid} parent=41 -->" in text.splitlines()


def test_rows_runs_the_helper_after_all_rows_are_created(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, nums = setup_rows(repo, skill)
    assert run_rows(repo, skill, x).code == 0
    names = [c[:2] for c in repo.gh.calls()]
    last_create = max(i for i, n in enumerate(names) if n == ["issue", "create"])
    assert names.index(["issue", "view"]) > last_create
    calls = helper_args(prep)
    assert list(calls) == [str(nums[r]) for r in DEFAULT_IDS]  # catalogue order
    assert len(prep.uv_calls()) == 5

    def vec(n: int, who: list[str], prio: str, cx: str) -> list[str]:
        return [
            "--repo",
            REPO_SLUG,
            "--issue",
            str(n),
            "--no-label",
            *who,
            "--priority",
            prio,
            "--complexity",
            cx,
            "--status",
            "backlog",
            "--iteration",
            "current",
            "--membership-reads",
            "3",
        ]

    want = {
        "G01": vec(101, ["--assignee", "lou-login"], "high", "medium"),
        "G01C": vec(102, ["--assignee", "lou-login"], "high", "complex"),
        "G02": vec(103, ["--no-assign"], "high", "simple"),
        "C1": vec(104, ["--assignee", "kim-login"], "urgent", "simple"),
        "U1": vec(105, ["--assignee", "max-login"], "high", "medium"),
    }
    for rid, args in want.items():
        got = calls[str(nums[rid])]
        assert got[:-2] == args, rid
        assert got[-2] == "--out" and got[-1].endswith(f"prepare-{nums[rid]}.json")


def test_rows_group_tier_c_row_takes_its_own_line_else_the_groups(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    table = {**ROW_TABLE, "G01C": "kim-login"}
    x, nums = setup_rows(repo, skill, table=table)
    assert run_rows(repo, skill, x).code == 0
    calls = helper_args(prep)
    assert calls[str(nums["G01C"])][
        calls[str(nums["G01C"])].index("--assignee") + 1
    ] == ("kim-login")
    assert calls[str(nums["G01"])][calls[str(nums["G01"])].index("--assignee") + 1] == (
        "lou-login"
    )


# -- the expansion on fixtures ---------------------------------------------------------


def test_rows_expansion_group_with_and_without_tier_c(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    # G01 has a Tier C entry (two rows); G02 has an empty Tier C heading (one row)
    x, _ = setup_rows(repo, skill)
    res = run_rows(repo, skill, x)
    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
    # a group with entries in Tier C only: its Gnn row still exists, with the fixed note
    steps = {**DEFAULT_STEPS, "G02-b.md": "### Tier C\n#### cmd: review\n"}
    repo2 = repo
    x2, _ = setup_rows(
        repo2, skill, steps=steps, ids=["G01", "G01C", "G02", "G02C", "C1", "U1"]
    )
    res2 = run_rows(repo2, skill, x2)
    assert [line.split()[1] for line in row_lines(res2, "FILED")] == [
        "G01",
        "G01C",
        "G02",
        "G02C",
        "C1",
        "U1",
    ]
    assert "The step file has no step of this tier" in create_bodies(repo2)["G02"]


def test_rows_a_heading_inside_a_fenced_block_is_not_a_step(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    steps = {
        **DEFAULT_STEPS,
        "G02-b.md": "### Tier A\n#### cmd: review\n**Expected result:** ok\n"
        "```\n### Tier C\n#### cmd: fake\n```\n",
    }
    x, _ = setup_rows(repo, skill, steps=steps)
    res = run_rows(repo, skill, x)
    assert res.code == 0, res.stdout
    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS


def test_rows_cross_cutting_rows_are_taken_as_they_are(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    rows = [r for r in DEFAULT_CATALOGUE if r[0] in ("C1", "U1")]
    x, _ = setup_rows(repo, skill, rows=rows, ids=["C1", "U1"])
    res = run_rows(repo, skill, x)
    assert res.code == 0, res.stdout
    assert [line.split()[1] for line in row_lines(res, "FILED")] == ["C1", "U1"]


# -- EXISTS, a rerun, a lookalike -----------------------------------------------------


def test_rows_rerun_finds_every_row_by_its_marker_and_creates_nothing(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    existing = {rid: 201 + k for k, rid in enumerate(DEFAULT_IDS)}
    x, _ = setup_rows(repo, skill, existing=existing)
    res = run_rows(repo, skill, x)
    assert res.code == 0, (res.stdout, res.stderr)
    assert res.lines == [
        *[f"EXISTS {rid} #{n}" for rid, n in existing.items()],
        *[f"SET {rid} #{n} ok" for rid, n in existing.items()],
        "ROWS filed=0 exists=5 orphan=0 unset=0",
    ]
    assert creates(repo) == []
    assert_rows_writes_only_the_creates(repo, 0)
    # the settings pass still ran for every row (a half-set row is finished)
    assert sorted(helper_args(prep)) == sorted(str(n) for n in existing.values())


def test_rows_a_partial_rerun_files_only_the_missing_rows(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, nums = setup_rows(repo, skill, existing={"G01": 201, "C1": 202})
    res = run_rows(repo, skill, x)
    assert res.code == 0, res.stdout
    assert row_lines(res, "EXISTS") == ["EXISTS G01 #201", "EXISTS C1 #202"]
    assert [line.split()[1] for line in row_lines(res, "FILED")] == [
        "G01C",
        "G02",
        "U1",
    ]
    assert res.lines[-1] == "ROWS filed=3 exists=2 orphan=0 unset=0"
    assert len(creates(repo)) == 3


def test_rows_ignores_a_lookalike_of_another_author_or_another_parent(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, nums = setup_rows(repo, skill)
    foreign = [
        sub_issue(301, "G01", author="stranger"),  # same marker, other author
        sub_issue(302, "G02", parent=99),  # marker of another parent
        {**sub_issue(303, "C1"), "user": None},  # no author at all
    ]
    repo.gh.on_seq(
        SUBS_PATH,
        [
            {"stdout": json.dumps(foreign)},
            {
                "stdout": json.dumps(
                    foreign + [sub_issue(n, r) for r, n in nums.items()]
                )
            },
        ],
    )
    res = run_rows(repo, skill, x)
    assert res.code == 0, res.stdout
    assert row_lines(res, "EXISTS") == []
    assert len(row_lines(res, "FILED")) == 5


def test_rows_reads_a_paginated_sub_issue_list(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    existing = {rid: 201 + k for k, rid in enumerate(DEFAULT_IDS)}
    x, _ = setup_rows(repo, skill, existing=existing)
    items = [sub_issue(n, r) for r, n in existing.items()]
    # gh api --paginate prints one JSON array per page, one after the other
    repo.gh.on(SUBS_PATH, stdout=json.dumps(items[:2]) + json.dumps(items[2:]))
    res = run_rows(repo, skill, x)
    assert res.code == 0, res.stdout
    assert res.lines[-1] == "ROWS filed=0 exists=5 orphan=0 unset=0"
    call = next(c for c in repo.gh.calls() if c[0] == "api" and "sub_issues" in c[1])
    assert call == ["api", f"repos/{REPO_SLUG}/issues/41/sub_issues", "--paginate"]


# -- orphan ------------------------------------------------------------------------------


def test_rows_a_created_row_that_is_not_listed_is_an_orphan(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, nums = setup_rows(repo, skill, unlisted=("C1",))
    res = run_rows(repo, skill, x)
    assert res.code == 1, (res.stdout, res.stderr)
    (orphan,) = row_lines(res, "orphan")
    assert orphan.startswith("orphan C1 #104: ")
    assert "BEFORE any rerun" in orphan and "duplicate" in orphan
    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=1 unset=0"
    # the orphan is still given its settings
    assert "SET C1 #104 ok" in res.lines
    assert res.lines.index(orphan) < res.lines.index("SET G01 #101 ok")
    # the list is read twice and no more
    reads = [c for c in repo.gh.calls() if c[0] == "api" and "sub_issues" in c[1]]
    assert len(reads) == 2


def test_rows_with_nothing_created_reads_the_list_once(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    existing = {rid: 201 + k for k, rid in enumerate(DEFAULT_IDS)}
    x, _ = setup_rows(repo, skill, existing=existing)
    assert run_rows(repo, skill, x).code == 0
    reads = [c for c in repo.gh.calls() if c[0] == "api" and "sub_issues" in c[1]]
    assert len(reads) == 1


# -- the settings pass: a failure never stops it ------------------------------------------

SELECTIVE_PREPARE = r"""
import json
import os
import sys

args = sys.argv[1:]
issue = args[args.index("--issue") + 1]
with open(os.environ["SEL_CALLS"], "a", encoding="utf-8") as fh:
    fh.write(issue + "\n")
out, code, err = json.loads(os.environ["SEL_BAD"]).get(
    issue, ["prepared: assignee @x\nprepare: complete\n", 0, ""]
)
sys.stdout.write(out)
sys.stderr.write(err)
sys.exit(code)
"""


def selective_prepare(repo: ScratchRepo, bad: dict[int, tuple[str, int, str]]) -> Path:
    """A settings helper that fails for the named issues only; returns its call log."""
    script = repo.root / "selective_prepare.py"
    script.write_text(SELECTIVE_PREPARE, encoding="utf-8")
    calls = repo.root / "selective-calls.log"
    calls.write_text("", encoding="utf-8")
    repo.extra_env.update(
        {
            "RELEASE_TESTING_PREPARE_SCRIPT": str(script),
            "SEL_CALLS": str(calls),
            "SEL_BAD": json.dumps({str(k): list(v) for k, v in bad.items()}),
        }
    )
    return calls


@pytest.mark.parametrize(
    ("reply", "line"),
    [
        (
            (
                "prepared: assignee @x\n"
                "not set: Iteration current: no iteration covers today\n"
                "prepare: partial\n",
                0,
                "",
            ),
            "UNSET G02 #103 Iteration current: no iteration covers today",
        ),
        (("prepare: partial\n", 0, ""), "UNSET G02 #103 settings: "),
        (
            ("", 2, "unrecognized arguments: --assignee x\n"),
            "UNSET G02 #103 settings: ",
        ),
    ],
)
def test_rows_a_failed_set_on_one_row_never_stops_the_pass(
    repo: ScratchRepo,
    prep: FakePrepare,
    skill: Path,
    reply: tuple[str, int, str],
    line: str,
) -> None:
    x, nums = setup_rows(repo, skill)
    calls = selective_prepare(repo, {nums["G02"]: reply})
    res = run_rows(repo, skill, x)
    assert res.code == 1, (res.stdout, res.stderr)
    (got,) = row_lines(res, "UNSET")
    assert got.startswith(line)
    # every other row was visited and is SET; the failed row has no SET line
    assert [x.split()[1] for x in row_lines(res, "SET")] == [
        "G01",
        "G01C",
        "C1",
        "U1",
    ]
    assert calls.read_text(encoding="utf-8").split() == [
        str(nums[r]) for r in DEFAULT_IDS
    ]
    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=0 unset=1"
    # the failed row stays filed: a rerun repeats the call
    assert len(creates(repo)) == 5


def test_rows_unset_counts_every_unset_line_and_exit_code_follows(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, nums = setup_rows(repo, skill)
    selective_prepare(
        repo,
        {
            nums["G01"]: ("not set: a: x\nnot set: b: y\nprepare: partial\n", 0, ""),
            nums["U1"]: ("not set: c: z\nprepare: partial\n", 0, ""),
        },
    )
    res = run_rows(repo, skill, x)
    assert res.code == 1
    assert row_lines(res, "UNSET") == [
        "UNSET G01 #101 a: x",
        "UNSET G01 #101 b: y",
        "UNSET U1 #105 c: z",
    ]
    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=0 unset=3"


def test_rows_read_back_failures_are_unset_lines_of_the_row(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    views = {
        "G01": view_json(row_body("G01"), type_name=None),
        "G01C": view_json(
            row_body("G01C"), type_name="Test", labels=("enhancement", TRIGGER)
        ),
        "G02": view_json("## Feature Summary\nplain text\n", type_name="Test"),
        "C1": view_json(
            row_body("C1").replace("<!-- sc:release-testing row=C1", "<!-- x"),
            type_name="Test",
        ),
        "U1": view_json(row_body("U1"), type_name="Task"),
    }
    x, _ = setup_rows(repo, skill, views=views)
    res = run_rows(repo, skill, x)
    assert res.code == 1
    got = row_lines(res, "UNSET")
    assert [line.split(": ")[0] for line in got] == [
        "UNSET G01 #101 type",
        "UNSET G01C #102 label",
        "UNSET G02 #103 body",
        "UNSET C1 #104 body",
        "UNSET U1 #105 type",
    ]
    assert "the row marker for C1 is missing" in got[3]
    assert TRIGGER in got[1]
    assert row_lines(res, "SET") == []
    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=0 unset=5"


def test_rows_a_failed_view_is_an_unset_for_type_label_and_body(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, nums = setup_rows(repo, skill)
    repo.gh.fail(rf"^issue view {nums['U1']} ", stderr="HTTP 502")
    res = run_rows(repo, skill, x)
    assert res.code == 1
    assert [line.split(":")[0] for line in row_lines(res, "UNSET")] == [
        "UNSET U1 #105 type",
        "UNSET U1 #105 label",
        "UNSET U1 #105 body",
    ]
    assert len(row_lines(res, "SET")) == 4


# -- no_assignees, human rows, safety ---------------------------------------------------------


def test_rows_without_an_assignee_block_refuses_before_any_create(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x = make_world(repo, skill)
    list_issues(repo, rows_parent(x, no_block=True))
    arm_rows(repo)
    res = run_rows(repo, skill, x)
    assert res.code == 1
    assert res.line.startswith("REFUSE no_assignees: ")
    assert creates(repo) == [] and prep.calls() == []
    assert_rows_writes_only_the_creates(repo, 0)


def test_rows_with_a_block_that_is_not_confirmed_is_no_assignees(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x = make_world(repo, skill)
    parent = rows_parent(x)
    parent["body"] = parent["body"].replace(" confirmed", "")
    list_issues(repo, parent)
    arm_rows(repo)
    res = run_rows(repo, skill, x)
    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
    assert creates(repo) == []


def test_rows_a_row_with_no_line_in_the_block_refuses_naming_it(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    table = {k: v for k, v in ROW_TABLE.items() if k not in ("C1", "G02")}
    x, _ = setup_rows(repo, skill, table=table)
    res = run_rows(repo, skill, x)
    assert res.code == 1
    assert res.line.startswith("REFUSE no_assignees: ")
    assert " G02 C1;" in res.line or " G02 C1" in res.line
    assert creates(repo) == [] and prep.calls() == []


HUMAN_STEPS = """covers: cmd:person

### Tier A
#### Step 1 [PERSON]
**Expected result:** the person says yes

### Tier C
#### Step 2 [PERSON]
**Expected result:** the person says yes
"""
HUMAN_ROWS = [
    ("G03", "Person check", "cmd:person", "G03-p.md", "src/p/**", "no", "Simple")
]


@pytest.mark.parametrize("table", [{"G03": "-"}, {}])
def test_rows_a_human_row_is_left_unassigned(
    repo: ScratchRepo, prep: FakePrepare, skill: Path, table: dict[str, str]
) -> None:
    x, nums = setup_rows(
        repo,
        skill,
        rows=HUMAN_ROWS,
        steps={"G03-p.md": HUMAN_STEPS},
        table=table,
        ids=["G03", "G03C"],
    )
    res = run_rows(repo, skill, x)
    assert res.code == 0, (res.stdout, res.stderr)
    assert [line.split()[1] for line in row_lines(res, "FILED")] == ["G03", "G03C"]
    for n in nums.values():
        args = helper_args(prep)[str(n)]
        assert "--no-assign" in args and "--assignee" not in args
        assert args[args.index("--complexity") + 1] == "complex"
    titles = [c[c.index("--title") + 1] for c in creates(repo)]
    assert titles == [
        "[TEST G03] Person check (human) (candidate #41)",
        "[TEST G03C] Person check (Tier C, live session) (human) (candidate #41)",
    ]
    for text in create_bodies(repo).values():
        assert text.startswith("Runner: human\n")


def test_rows_a_person_named_for_a_human_row_is_used(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, nums = setup_rows(
        repo,
        skill,
        rows=HUMAN_ROWS,
        steps={"G03-p.md": HUMAN_STEPS},
        table={"G03": "lou-login"},
        ids=["G03", "G03C"],
    )
    assert run_rows(repo, skill, x).code == 0
    args = helper_args(prep)[str(nums["G03"])]
    assert args[args.index("--assignee") + 1] == "lou-login"


def test_rows_a_group_with_one_agent_step_is_not_human(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    steps = {"G03-p.md": HUMAN_STEPS.replace("Step 2 [PERSON]", "Step 2")}
    x, _ = setup_rows(
        repo,
        skill,
        rows=HUMAN_ROWS,
        steps=steps,
        table={"G03": "lou-login"},
        ids=["G03", "G03C"],
    )
    assert run_rows(repo, skill, x).code == 0
    assert create_bodies(repo)["G03"].startswith("Runner: agent\n")
    assert create_bodies(repo)["G03C"].startswith("Runner: live\n")


def test_rows_a_safety_row_gets_urgent_and_the_others_high(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, nums = setup_rows(repo, skill)
    assert run_rows(repo, skill, x).code == 0
    calls = helper_args(prep)
    prios = {
        rid: calls[str(n)][calls[str(n)].index("--priority") + 1]
        for rid, n in nums.items()
    }
    assert prios == {
        "G01": "high",
        "G01C": "high",
        "G02": "high",
        "C1": "urgent",
        "U1": "high",
    }
    bodies = create_bodies(repo)
    assert "## Priority\nUrgent: " in bodies["C1"]
    assert all("## Priority\nHigh: " in bodies[r] for r in ("G01", "G01C", "G02", "U1"))
    assert "Safety: yes\n" in bodies["C1"] and "Safety: no\n" in bodies["U1"]


# -- the promotion pull request -----------------------------------------------------------------


def test_rows_promotion_pr_is_the_newest_one_of_the_running_login(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    promotion = [
        {"number": 31, "author": {"login": ME}},
        {"number": 36, "author": {"login": ME}},
        {"number": 90, "author": {"login": "stranger"}},
    ]
    x, _ = setup_rows(repo, skill, promotion=promotion)
    res = run_rows(repo, skill, x)
    assert res.code == 0
    assert row_lines(res, "WARN") == []
    assert "Promotion pull request: #36;" in create_bodies(repo)["G01"]
    (call,) = [c for c in repo.gh.calls() if c[:2] == ["pr", "list"]]
    assert call == [
        "pr",
        "list",
        "--repo",
        REPO_SLUG,
        "--state",
        "merged",
        "--head",
        f"promote-{x[:7]}",
        "--base",
        repo.roles.staging,
        "--json",
        "number,author",
    ]


@pytest.mark.parametrize("how", ["empty", "stranger", "fails", "not_json"])
def test_rows_no_promotion_pr_fills_none_found_and_warns_once(
    repo: ScratchRepo, prep: FakePrepare, skill: Path, how: str
) -> None:
    promotion = {
        "empty": [],
        "stranger": [{"number": 90, "author": {"login": "stranger"}}],
        "fails": [],
        "not_json": "<html>",
    }[how]
    x, _ = setup_rows(repo, skill, promotion=promotion)
    if how == "fails":
        repo.gh.fail(r"^pr list ", stderr="HTTP 502")
    res = run_rows(repo, skill, x)
    assert res.code == 0, (res.stdout, res.stderr)
    (warn,) = row_lines(res, "WARN")
    assert res.lines[0] == warn and warn.startswith("WARN promotion_pr: ")
    assert f"promote-{x[:7]}" in warn
    for text in create_bodies(repo).values():
        assert "Promotion pull request: #none found;" in text


# -- the parent and the commit -----------------------------------------------------------------------


def test_rows_refuses_a_parent_that_is_not_an_open_candidate_of_the_login(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x = make_world(repo, skill)
    arm_rows(repo)
    for issues in (
        [],
        [rows_parent(x, author="stranger")],
        [rows_parent(x, number=40)],
    ):
        list_issues(repo, *issues)
        res = run_rows(repo, skill, x)
        assert res.code == 1 and res.line.startswith("REFUSE no_parent: #41 ")
    assert creates(repo) == []


def test_rows_refuses_a_commit_that_is_not_the_parents(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, _ = setup_rows(repo, skill)
    other = "d" * 40
    res = run_rows(repo, skill, other)
    assert res.code == 1
    assert res.line == f"REFUSE candidate_open P=41 X={x}"
    assert creates(repo) == []
    # a short commit that starts the parent's X is accepted
    assert run_rows(repo, skill, x[:9].upper()).code == 0


def test_rows_unreadable_step_file_refuses_before_any_create(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    steps = {k: v for k, v in DEFAULT_STEPS.items() if k != "G02-b.md"}
    x, _ = setup_rows(repo, skill, steps=steps)
    res = run_rows(repo, skill, x)
    assert res.code == 1
    assert res.line.startswith(
        "REFUSE no_steps: cannot read docs/testing/release/G02-b.md"
    )
    assert creates(repo) == []


def test_rows_a_cross_cutting_row_without_its_entry_refuses(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    steps = {
        **DEFAULT_STEPS,
        "XC-cross-cutting.md": XC_STEPS.replace("row: U1", "row: B9"),
    }
    x, _ = setup_rows(repo, skill, steps=steps)
    res = run_rows(repo, skill, x)
    assert res.code == 1
    assert "has no entry '#### row: U1'" in res.line
    assert creates(repo) == []


def test_rows_a_malformed_catalogue_row_refuses(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    rows = [("G01", "Routing", "cmd:help", "G01-a.md", "src/a/**", "maybe", "Medium")]
    x, _ = setup_rows(repo, skill, rows=rows)
    res = run_rows(repo, skill, x)
    assert res.code == 1 and res.line.startswith("REFUSE bad_catalogue: ")
    rows = [("G01", "Routing", "cmd:help", "../x.md", "src/a/**", "no", "Medium")]
    steps = {"G01-a.md": G01_STEPS + "\n"}  # another commit for the second catalogue
    x, _ = setup_rows(repo, skill, rows=rows, steps=steps)
    assert run_rows(repo, skill, x).line.startswith("REFUSE bad_catalogue: ")
    assert creates(repo) == []


def test_rows_more_than_100_rows_refuses_before_any_create(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    ids = [f"C{k}" for k in range(1, 102)]
    rows = [
        (i, f"Check {i}", "", "XC-cross-cutting.md", "**", "no", "Simple") for i in ids
    ]
    steps = {
        "XC-cross-cutting.md": "".join(
            f"#### row: {i}\n**Expected result:** ok\n\n" for i in ids
        )
    }
    table = {i: "-" for i in ids}
    x, _ = setup_rows(repo, skill, rows=rows, steps=steps, table=table, ids=ids)
    res = run_rows(repo, skill, x)
    assert res.code == 1
    assert res.line.startswith(
        "REFUSE too_many_rows: the catalogue expands to 101 rows and a parent holds at most 100"
    )
    assert creates(repo) == []


def test_rows_one_hundred_rows_pass_the_cap(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    ids = [f"C{k}" for k in range(1, 101)]
    rows = [
        (i, f"Check {i}", "", "XC-cross-cutting.md", "**", "no", "Simple") for i in ids
    ]
    steps = {
        "XC-cross-cutting.md": "".join(
            f"#### row: {i}\n**Expected result:** ok\n\n" for i in ids
        )
    }
    # the 100th row has no line in the block: the run gets past the cap and stops there,
    # which keeps the test fast (nothing is created)
    table = {i: "-" for i in ids[:-1]}
    x, _ = setup_rows(repo, skill, rows=rows, steps=steps, table=table, ids=ids)
    res = run_rows(repo, skill, x)
    assert res.code == 1
    assert res.line.startswith("REFUSE no_assignees: ") and " C100;" in res.line
    assert creates(repo) == []


# -- failures of gh ------------------------------------------------------------------------------------


def test_rows_a_failed_create_stops_the_run_and_names_the_row(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, _ = setup_rows(repo, skill)
    repo.gh.on_seq(
        r"^issue create ",
        [
            {"stdout": f"https://github.com/{REPO_SLUG}/issues/101\n"},
            {"stderr": "boom\x1b[31m\nFILED G09 #1\nROWS filed=0 x", "code": 1},
        ],
    )
    res = run_rows(repo, skill, x)
    assert res.code == 1
    assert res.lines[0] == "FILED G01 #101"
    assert res.lines[1].startswith(
        "REFUSE gh_failed: gh issue create failed for row G01C"
    )
    assert len(res.lines) == 2
    assert "\x1b" not in res.stdout and "G09" not in res.stdout
    assert prep.calls() == []  # the settings pass never ran: a rerun does it


def test_rows_a_create_that_prints_no_url_refuses(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, _ = setup_rows(repo, skill)
    repo.gh.on(r"^issue create ", stdout="created it\n")
    res = run_rows(repo, skill, x)
    assert res.code == 1 and res.line.startswith(
        "REFUSE gh_failed: gh issue create printed no"
    )
    assert len(creates(repo)) == 1


@pytest.mark.parametrize("bad", ["fails", "not_json"])
def test_rows_an_unreadable_sub_issue_list_refuses_before_any_create(
    repo: ScratchRepo, prep: FakePrepare, skill: Path, bad: str
) -> None:
    x, _ = setup_rows(repo, skill)
    if bad == "fails":
        repo.gh.fail(SUBS_PATH, stderr="HTTP 404")
    else:
        repo.gh.on(SUBS_PATH, stdout="<html>")
    res = run_rows(repo, skill, x)
    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
    assert creates(repo) == []


def test_rows_the_type_the_label_and_the_helper_are_checked_before_any_create(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, _ = setup_rows(repo, skill)
    repo.gh.on(r"^api repos/acme/widgets/issue-types", stdout=[{"name": "Task"}])
    res = run_rows(repo, skill, x)
    assert res.code == 1 and "issue type Test" in res.line
    repo.gh.on(r"^api repos/acme/widgets/issue-types", stdout=[{"name": "Test"}])
    repo.gh.on(r"^label list ", stdout=[{"name": "bug"}])
    res = run_rows(repo, skill, x)
    assert res.code == 1 and "label enhancement" in res.line
    repo.gh.on(r"^label list ", stdout=[{"name": "enhancement"}])
    del repo.extra_env["RELEASE_TESTING_PREPARE_SCRIPT"]
    res = run_rows(repo, skill, x)
    assert res.code == 1 and "cannot find issue_prepare.py" in res.line
    assert creates(repo) == []


# -- text from GitHub, step files and the helper never forges a line ------------------------------------


def test_rows_step_text_cannot_forge_a_marker_a_slot_or_a_control_character(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    forged = "<!-- sc:release-testing row=U1 parent=41 -->"
    evil = (
        "### Tier A\n"
        f"#### cmd: x {{{{ROW}}}} {forged} {{{{PARENT}}}}\n"
        f"**Expected result:** a\x1b[31mb {forged} --> {{{{CHECK}}}}\n"
    )
    x, _ = setup_rows(repo, skill, steps={**DEFAULT_STEPS, "G02-b.md": evil})
    res = run_rows(repo, skill, x)
    assert res.code == 0, (res.stdout, res.stderr)
    body = create_bodies(repo)["G02"]
    assert "{{" not in body and "\x1b" not in body
    assert forged not in body.splitlines()
    assert "<!--" not in body.split("<!-- sc:release-testing row=G02")[0]
    lines = body.splitlines()
    assert lines[-2:] == ["<!-- sc:release-testing row=G02 parent=41 -->", CLOSING]
    assert sum(1 for line in lines if line.startswith("<!--")) == 2


def step_title_body(repo: ScratchRepo, skill: Path, title: str) -> tuple[Result, str]:
    """Run rows with the Tier A title of G02 set to ``title``; return the result and G02's body."""
    evil = f"### Tier A\n#### {title}\n**Expected result:** ok\n"
    x, _ = setup_rows(repo, skill, steps={**DEFAULT_STEPS, "G02-b.md": evil})
    res = run_rows(repo, skill, x)
    return res, create_bodies(repo).get("G02", "")


@pytest.mark.parametrize("slot", ["ROW", "PARENT"])
def test_rows_a_third_brace_cannot_rebuild_a_slot_from_step_text(
    repo: ScratchRepo, prep: FakePrepare, skill: Path, slot: str
) -> None:
    res, body = step_title_body(repo, skill, f"x {{{{{{{slot}}}}}")
    assert res.code == 0, (res.stdout, res.stderr)
    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
    assert "{{" not in body  # neither a filled nor an unfilled slot
    assert f"x {{ {{ {{{slot}}}}}" in body
    assert "{G02" not in body and "{41" not in body


def test_rows_a_run_of_braces_is_neutralised_to_the_end(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    res, body = step_title_body(repo, skill, "x " + "{" * 6 + " y")
    assert res.code == 0, (res.stdout, res.stderr)
    assert "{{" not in body and "x { { { { { { y" in body


def test_rows_comment_marks_in_step_text_are_neutralised_in_the_body(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    res, body = step_title_body(repo, skill, "a --> b <!-- c <<!---- d --->")
    assert res.code == 0, (res.stdout, res.stderr)
    assert "a -- > b <! -- c <<! ---- d --- >" in body
    assert "-->" not in body.split("<!-- sc:release-testing row=G02")[0]


def test_rows_without_the_marker_replacement_the_raw_text_reaches_the_body(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    """The mutant: the '-->' replacement removed from a copy of the library (``neutral``)."""
    script = skill / "scripts" / "common.sh"
    lines = script.read_text(encoding="utf-8").splitlines(keepends=True)
    kept = [ln for ln in lines if "'-->'/'-- >'" not in ln]
    assert len(kept) == len(lines) - 1
    script.write_text("".join(kept), encoding="utf-8")
    res, body = step_title_body(repo, skill, "a --> b")
    assert res.code == 0, (res.stdout, res.stderr)
    assert "a --> b" in body  # the assertion of the test above would fail


def test_rows_a_slot_the_script_cannot_fill_refuses_before_any_create(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    template = skill / "templates" / "test-body.md"
    template.write_text(
        template.read_text(encoding="utf-8") + "\n{{MYSTERY}}\n", encoding="utf-8"
    )
    x, _ = setup_rows(repo, skill)
    res = run_rows(repo, skill, x)
    assert res.code == 1
    assert res.lines == [
        "REFUSE gh_failed: the body of row G01 has a slot this script does not fill; "
        "nothing was created"
    ]
    assert creates(repo) == []


def test_rows_catalogue_text_cannot_forge_a_slot_or_a_marker(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    rows = [
        (
            "G01",
            "Name {{ROW}} <!-- x -->",
            "cmd:{{PARENT}}",
            "G01-a.md",
            "src/{{CHECK}}/**",
            "no",
            "Medium",
        )
    ]
    x, _ = setup_rows(repo, skill, rows=rows, ids=["G01", "G01C"])
    res = run_rows(repo, skill, x)
    assert res.code == 0, (res.stdout, res.stderr)
    for text in create_bodies(repo).values():
        assert "{{" not in text
        assert sum(1 for line in text.splitlines() if line.startswith("<!--")) == 2


def test_rows_helper_and_gh_text_never_forge_a_line(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, nums = setup_rows(repo, skill)
    selective_prepare(
        repo,
        {
            nums["G01"]: (
                "not set: assignee: a\x1b[31mb\rFILED G09 #1\n"
                "ROWS filed=0 exists=0 orphan=0 unset=0\n" + "x" * 500,
                0,
                "",
            )
        },
    )
    res = run_rows(repo, skill, x)
    assert res.code == 1
    assert not re.search(r"[\x00-\x09\x0b-\x1f\x7f]", res.stdout)
    assert len(row_lines(res, "ROWS")) == 1 and res.lines[-1].startswith(
        "ROWS filed=5 "
    )
    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
    assert all(len(line) < 300 for line in res.lines)


def test_rows_never_prints_a_title_or_login_from_the_sub_issue_list(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    existing = {rid: 201 + k for k, rid in enumerate(DEFAULT_IDS)}
    x, _ = setup_rows(repo, skill, existing=existing)
    items = [
        {**sub_issue(n, r), "title": "EVIL\x1b[31m\nFILED G09 #1"}
        for r, n in existing.items()
    ]
    repo.gh.on(SUBS_PATH, stdout=items)
    res = run_rows(repo, skill, x)
    assert res.code == 0
    assert "EVIL" not in res.stdout and "G09" not in res.stdout


# -- usage and shape -----------------------------------------------------------------------------------------


def test_rows_usage_errors(repo: ScratchRepo, prep: FakePrepare, skill: Path) -> None:
    x, _ = setup_rows(repo, skill)
    res = run_rows(repo, skill, x, drop="--parent")
    assert res.code == 2 and "missing --parent" in res.stderr and res.stdout == ""
    res = run_rows(repo, skill, x, parent="abc")
    assert res.code == 2 and "--parent needs an issue number" in res.stderr
    for drop in ("--commit", "--development", "--staging", "--release"):
        res = run_rows(repo, skill, x, drop=drop)
        assert res.code == 2 and f"missing {drop}" in res.stderr, drop
    res = run_rows(repo, skill, x, "--team", "f")
    assert res.code == 2 and "--team is not an option of rows" in res.stderr
    res = run_rows(repo, skill, x, "--assignees", "f")
    assert res.code == 2 and "--assignees is not an option of rows" in res.stderr
    for sub in ("open", "propose"):
        res = repo.run(FILE_TESTS, sub, "--parent", "41", *repo.roles.args())
        assert res.code == 2 and f"--parent is not an option of {sub}" in res.stderr
    assert repo.gh.calls() == []


def test_rows_reuses_the_read_back_and_the_settings_call_of_open() -> None:
    text = FILE_TESTS.read_text(encoding="utf-8")
    # one copy of the read-back, one helper call, two parent/row creates
    assert text.count("--json issueType,labels,body") == 1
    assert text.count('uv run --no-project python "$PREPARE"') == 1
    assert text.count("$(gh issue create --repo") == 2


# -- values larger than one command-line argument can carry ----------------------------------

# Linux refuses one command-line argument above 131072 bytes, so a jq call that is given the
# catalogue rows, the human-row list or the criteria text of a row as one --arg/--argjson stops
# with "Argument list too long". These tests give each real parser a value above that size.
ARG_LIMIT = 131072


def write_catalogue(skill: Path, *, pad: int, rows: int = 6) -> int:
    """A catalogue of ``rows`` cross-cutting rows whose names carry ``pad`` filler characters;
    returns the size of the catalogue text in bytes."""
    lines = [
        "| id | name | covers | steps | paths | safety | complexity |\n",
        "|---|---|---|---|---|---|---|\n",
    ]
    filler = f" {'z' * pad}" if pad else ""
    for k in range(1, rows + 1):
        lines.append(
            f"| C{k} | Check {k}{filler} | | {STEP_DIR}/XC-cross-cutting.md | ** "
            "| no | Simple |\n"
        )
    text = "".join(lines)
    (skill / "templates" / "catalogue.md").write_text(text, encoding="utf-8")
    return len(text.encode("utf-8"))


def propose_with(repo: ScratchRepo, skill: Path) -> Result:
    return repo.run(
        skill / "scripts" / "file-tests.sh",
        "propose",
        "--commit",
        repo.x,
        *repo.roles.args(),
    )


def test_propose_prints_the_same_assign_lines_for_rows_larger_than_one_argument(
    repo: ScratchRepo, skill: Path
) -> None:
    # collaborators are stubbed only in case the proposal falls back to listing them
    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
    write_team(
        repo,
        team(
            [person("kim", role="approver"), person("lou")],
            areas=[{"id": "checks", "owner": "lou", "title_words": ["check"]}],
        ),
    )
    small_size = write_catalogue(skill, pad=0)
    small = propose_with(repo, skill)
    assert small.code == 0, (small.stdout, small.stderr)
    assert assigns(small)["C6"] == ("lou-login", "area checks")
    big_size = write_catalogue(skill, pad=40_000)
    assert small_size < ARG_LIMIT < big_size
    big = propose_with(repo, skill)
    assert big.code == 0, (big.stdout[-600:], big.stderr[-600:])
    assert any(line.startswith("TEAM ok ") for line in big.lines), big.lines
    assert assigns(big) == assigns(small)


def long_step_file(entries: int) -> str:
    """A Tier A step file with ``entries`` steps, each as long as the criteria text allows
    (200 characters of title and 300 of expected result)."""
    steps = [
        f"#### Step {k:03d} {'t' * 180}\n**Expected result:** {'e' * 290}\n"
        for k in range(entries)
    ]
    return "covers: cmd:help\n\n### Tier A\n" + "\n".join(steps)


def test_rows_files_a_row_whose_criteria_are_larger_than_one_argument(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    # A real parent accepts at most 65536 characters of body, so a row this long could not be
    # filed on GitHub; the script itself puts no limit on it, and the limit of one argument
    # would stop it first. 300 steps give about 150 KB of criteria text.
    rows = [("G01", "Routing", "cmd:help", "G01-a.md", "src/a/**", "no", "Medium")]
    x, _ = setup_rows(
        repo,
        skill,
        rows=rows,
        steps={"G01-a.md": long_step_file(300)},
        table={"G01": "lou-login"},
        ids=["G01"],
    )
    res = run_rows(repo, skill, x)
    assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
    assert res.lines[0] == "FILED G01 #101"
    body = create_bodies(repo)["G01"]
    checkboxes = [line for line in body.splitlines() if line.startswith("- [ ] Step ")]
    assert len(checkboxes) == 300
    assert "- [ ] Step 299 " in checkboxes[-1]
    assert sum(len(c.encode("utf-8")) for c in checkboxes) > ARG_LIMIT


def test_rows_a_jq_failure_reading_the_criteria_is_still_a_refusal(
    repo: ScratchRepo, prep: FakePrepare, skill: Path
) -> None:
    x, _ = setup_rows(repo, skill)
    wrapper = repo.bin_dir / "jq"
    wrapper.write_text(
        '#!/bin/bash\nfor a in "$@"; do [ "$a" = --rawfile ] && exit 3; done\n'
        f'exec "{JQ}" "$@"\n',
        encoding="utf-8",
    )
    wrapper.chmod(0o755)
    res = run_rows(repo, skill, x)
    assert res.code == 1, (res.stdout, res.stderr)
    assert res.line == "REFUSE gh_failed: jq failed while expanding the catalogue"
    assert creates(repo) == []


def test_the_human_row_list_cannot_reach_one_argument_so_its_transport_is_pinned() -> (
    None
):
    # $humans holds only ids of rows whose step file is all [PERSON] steps, so no real
    # catalogue makes it larger than one argument; the script text pins how it is passed.
    text = FILE_TESTS.read_text(encoding="utf-8")
    assert "--argjson rows" not in text and "--argjson humans" not in text
    assert "--slurpfile rows" in text and "--slurpfile humans" in text
    assert "--arg crit" not in (SKILL_DIR / "scripts" / "common.sh").read_text(
        encoding="utf-8"
    )
