"""Agreement tests: the logic that release_prep.py repeats from its sibling copies.

The script repeats two things that exist elsewhere, and a change in one copy alone would
weaken the release backstop with no test failing:

* the five prep paths (the skill's stage line, the script, FIVE_PATHS of the skill test),
* the branch-role name rules (src/superclaude/cli/branch_roles.py).

The tag, changelog, retire-data and notes checks of release.sh and promote.sh are no longer
copies: both call ``check --at`` of this script. Nothing is written outside tmp_path and no
network is used.
"""

import re

import pytest

from superclaude.cli import branch_roles
from tests.release_prep.conftest import REL, ROOT, STG, rp
from tests.skills.test_release_prep_protocol import FIVE_PATHS

SKILL_MD = ROOT / "src/superclaude/skills/sc-release-prep-protocol/SKILL.md"


# --- the five prep paths ------------------------------------------------------------------------


def _stage_paths(skill_text: str) -> set[str]:
    """The paths the skill's stage line names (the line with the typed add command)."""
    line = next(ln for ln in skill_text.splitlines() if "`git add " in ln)
    found = re.search(r"`git add ([^`]+)`", line)
    assert found, line
    return set(found.group(1).split())


SCRIPT_PATHS = {*rp.PREP_PATHS, rp._notes_path("X.Y.Z")}


def test_the_skill_stage_line_and_the_script_name_the_same_five_paths():
    assert _stage_paths(SKILL_MD.read_text(encoding="utf-8")) == SCRIPT_PATHS


def test_the_skill_stage_line_and_the_skill_test_name_the_same_five_paths():
    assert _stage_paths(SKILL_MD.read_text(encoding="utf-8")) == set(FIVE_PATHS)


def test_the_script_and_the_skill_test_name_the_same_five_paths():
    assert SCRIPT_PATHS == set(FIVE_PATHS)
    assert len(FIVE_PATHS) == 5


@pytest.mark.parametrize("dropped", sorted(FIVE_PATHS))
def test_a_path_dropped_from_the_stage_line_makes_the_comparison_fail(dropped):
    text = SKILL_MD.read_text(encoding="utf-8").replace(f" {dropped}", "")
    assert dropped not in _stage_paths(text)
    assert _stage_paths(text) != SCRIPT_PATHS
    assert _stage_paths(text) != set(FIVE_PATHS)


# --- the branch-role names -------------------------------------------------------------------------

# (name, a plain branch name): the table both the script and branch_roles.py must agree on.
ROLE_NAMES = [
    ("integration-x", True),
    ("a", True),
    ("A_b-c.d", True),
    ("_lead", True),
    ("feature/x-1", True),
    ("release/6.x", True),
    ("x" * 255, True),
    ("x" * 256, False),
    ("", False),
    ("a b", False),
    ("-lead", False),
    ("--output=x", False),
    ("/lead", False),
    (".hidden", False),
    ("a..b", False),
    ("a//b", False),
    ("a/", False),
    ("a.", False),
    ("a/.b", False),
    ("x.lock", False),
    ("x.lock/y", False),
    ("a:b", False),
    ("a~b", False),
    ("a^b", False),
    ("a?b", False),
    ("a*b", False),
    ("a[b", False),
    ("a\\b", False),
    ("a@{b", False),
    ("ünï", False),
]


def _roles_file_accepts(tmp_path, name: str) -> bool:
    folder = tmp_path / ".github"
    folder.mkdir(exist_ok=True)
    (folder / "branch-roles.conf").write_text(
        f"[roles]\ndevelopment = {name}\nstaging = {STG}\nrelease = {REL}\n",
        encoding="utf-8",
    )
    try:
        branch_roles.roles(tmp_path, "development", "staging", "release")
    except ValueError:
        return False
    return True


def _script_accepts(world, call, name: str) -> bool:
    world.roles["development"] = name
    last = call("propose", "6.2.0")[1]
    return "token=no_role" not in last


@pytest.mark.parametrize(
    "name,plain",
    ROLE_NAMES,
    ids=[repr(name) if len(name) < 30 else f"x*{len(name)}" for name, _ in ROLE_NAMES],
)
def test_the_script_and_branch_roles_accept_and_reject_the_same_names(
    name, plain, world, call, tmp_path
):
    assert _roles_file_accepts(tmp_path, name) is plain
    assert _script_accepts(world, call, name) is plain


@pytest.mark.parametrize("role", ["development", "staging", "release"])
def test_a_bad_role_name_is_refused_and_the_next_text_names_the_role(role, world, call):
    world.roles[role] = "a b"
    code, last, _ = call("propose", "6.2.0")
    assert code == 1 and last.startswith("RELEASE_PREP REFUSED")
    assert "token=no_role" in last
    assert f"roles.{role}" in last.split("next:", 1)[1]
    assert not [c for c in world.calls if c[:2] == ["git", "fetch"]]


def test_a_bad_role_name_stops_check_too(world, call):
    world.roles["development"] = "-x"
    code, last, _ = call("check", "6.2.0")
    assert code == 1 and "token=no_role" in last
    assert "roles.development" in last.split("next:", 1)[1]


def test_the_two_role_rules_equal_those_of_branch_roles():
    assert rp._GIT_REJECTS.pattern == branch_roles._GIT_REJECTS.pattern
    anchored = branch_roles.BRANCH_NAME.pattern
    assert anchored == f"^{rp._PLAIN_NAME.pattern}$"
