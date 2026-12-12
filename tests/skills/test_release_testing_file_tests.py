"""Tests for ``scripts/file-tests.sh`` of the sc-release-testing-protocol skill.

Task 10 covers ``propose`` (read-only), Task 11 ``open`` (the section at the end of this
file); Task 12 appends the ``rows`` tests (the plan keeps one test file for the three
subcommands) and reuses the helpers and the assignee-block text below.

Each test builds a real scratch git repository under random role names, a team file in the
temporary home folder (the real ``~/.config`` is never read: ``HOME`` is the temporary
folder), and runs the real script with a fake ``gh`` and a thin ``git`` first on ``PATH``.
No network, no real push.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import pytest

from tests.skills.release_testing_fakes import (
    BASH,
    GIT,
    JQ,
    PREPARE_COMPLETE,
    REPO_SLUG,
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


def assert_read_only(repo: ScratchRepo) -> None:
    """propose writes nothing: every gh call is a read, and no ref moved anywhere."""
    for call in repo.gh.calls():
        assert not WRITE_FLAGS & set(call), call
        if call[0] == "api":
            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
        else:
            assert call[:2] == ["issue", "list"], call
            assert call[call.index("--repo") + 1] == REPO_SLUG, call
    git_verbs = {c[0] for c in repo.git_calls() if c}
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
    git_verbs = {c[0] for c in repo.git_calls() if c}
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
