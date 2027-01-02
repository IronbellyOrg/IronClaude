"""Every requirement row in every state it can take."""

from pathlib import Path

import pytest

from superclaude.cli.issue_watch.runner import CommandResult
from superclaude.cli.project_setup import check, github
from superclaude.cli.project_setup.requirements import REQUIREMENTS, State

from .conftest import REPO, World, select

FORMS = ".github/ISSUE_TEMPLATE/"
SAME = lambda w: None  # noqa: E731
OTHER_ORIGIN = "git@github.com:IronbellyGroup/demo.git"


def states(found):
    return {r: f.state for r, f in found.rows.items()}


def drop(world, name):
    fields = world.projects["PVT_1"]["fields"]
    world.projects["PVT_1"]["fields"] = [f for f in fields if f["name"] != name]


def add_field(world, name="Iteration", kind="ITERATION"):
    world.projects["PVT_1"]["fields"].append(
        {"id": "I", "name": name, "dataType": kind}
    )


def add_file(path):
    return lambda w: w.files.update({path: "x"})


def fail(needle, message="boom"):
    return lambda w: w.fail.update({needle: message})


def test_a_complete_project_has_no_missing_row(inspect_world):
    found = inspect_world(World())
    assert list(found.rows) == [r.id for r in REQUIREMENTS]
    for rid in ("O-2", "O-5", "R-1", "R-4", "R-6", "P-1", "P-2", "P-3", "P-4"):
        assert found.state(rid) is State.PRESENT, rid
    assert found.state("P-6") is State.BY_HAND  # on, but its scope cannot be read


def test_a_bare_repository_reports_each_missing_item(inspect_world):
    found = inspect_world(World(complete=False))
    missing = "O-2 O-3 O-4 O-5 R-1 R-2 R-3 P-1 P-2 P-3 P-4 R-7".split()
    for rid in missing:
        assert found.state(rid) is State.MISSING, rid


@pytest.mark.parametrize(
    ("needle", "rows"),
    [
        ("repo view", "R-5 R-6 R-7 R-8 R-9 R-10 R-11 R-12 R-13 C-9"),
        ("issue-fields", "O-2 O-3 O-4"),
        ("issue-types", "O-5"),
        ("label list", "R-1 R-2 R-3"),
        ("collaborators", "R-4"),
        ("contents", "R-6 R-7 R-8 R-9 R-10 R-11 R-12"),
        ("repository(owner", "P-1 P-2 P-3 P-4 P-5 P-6 P-7 C-8"),
        ("items { totalCount } fields", "P-2 P-3 P-4 P-5"),
        ("auth status", "C-1"),
        ("orca repo", "C-4"),
        ("orca worktree", "C-5"),
    ],
)
def test_a_failed_read_is_unreadable_never_missing(inspect_world, needle, rows):
    world = World()
    world.fail = {needle: "HTTP 500"}
    got = states(inspect_world(world))
    for rid in rows.split():
        assert got[rid] is State.UNREADABLE, rid


@pytest.mark.parametrize(
    ("mutate", "rid", "state"),
    [
        (SAME, "O-1", State.PRESENT),
        (SAME, "O-3", State.PRESENT),
        (SAME, "O-4", State.PRESENT),
        (SAME, "R-2", State.PRESENT),
        (SAME, "R-3", State.PRESENT),
        (SAME, "R-5", State.PRESENT),
        (
            lambda w: (
                setattr(w, "private", True),
                w.fail.update({"orgs/IronbellyOrg": "x"}),
            ),
            "R-13",
            State.UNREADABLE,
        ),
        (lambda w: w.org_fields.pop(0), "O-2", State.MISSING),
        (lambda w: w.org_fields[0].update(data_type="text"), "O-2", State.CONFLICT),
        (lambda w: w.org_fields.pop(1), "O-3", State.MISSING),
        (lambda w: w.org_fields[1].update(data_type="text"), "O-3", State.CONFLICT),
        (lambda w: w.org_fields[2].update(options=[]), "O-4", State.MISSING),
        (lambda w: w.org_fields[2].update(data_type="text"), "O-4", State.CONFLICT),
        (lambda w: w.types.remove("Test"), "O-5", State.MISSING),
        (lambda w: w.types.__setitem__(0, "bug"), "O-5", State.CONFLICT),
        (lambda w: w.labels.remove("issue-watch:trigger"), "R-1", State.MISSING),
        (
            lambda w: w.labels.__setitem__(0, "Issue-Watch:Trigger"),
            "R-1",
            State.CONFLICT,
        ),
        (lambda w: w.labels.remove("bug"), "R-2", State.MISSING),
        (lambda w: w.labels.__setitem__(1, "Bug"), "R-2", State.CONFLICT),
        (lambda w: w.labels.remove("enhancement"), "R-3", State.MISSING),
        (lambda w: w.labels.__setitem__(2, "Enhancement"), "R-3", State.CONFLICT),
        (lambda w: w.people.clear(), "R-4", State.MISSING),
        (lambda w: setattr(w, "branch", ""), "R-5", State.MISSING),
        *[
            (lambda w: setattr(w, "branch", ""), f"R-{n}", State.MISSING)
            for n in range(6, 13)
        ],
        (lambda w: w.files.clear(), "R-6", State.MISSING),
        (
            lambda w: w.files.update(
                {".github/branch-roles.conf": "[roles]\n\tdevelopment = dev\n"}
            ),
            "R-6",
            State.PRESENT,
        ),
        (add_file(FORMS + "bug_report.yml"), "R-7", State.PRESENT),
        (SAME, "R-7", State.MISSING),
        (add_file(FORMS + "feature_request.yml"), "R-8", State.PRESENT),
        (SAME, "R-8", State.MISSING),
        (add_file(FORMS + "config.yml"), "R-9", State.PRESENT),
        (SAME, "R-9", State.MISSING),
        (add_file(".github/PULL_REQUEST_TEMPLATE.md"), "R-10", State.PRESENT),
        (SAME, "R-10", State.MISSING),
        (add_file(".github/workflows/pull-request-check.yml"), "R-11", State.PRESENT),
        (SAME, "R-11", State.MISSING),
        (add_file(".github/workflows/release.yml"), "R-12", State.BY_HAND),
        (SAME, "R-12", State.MISSING),
        (add_file(".github/workflows/pull-request-check.yml"), "R-12", State.MISSING),
        *[
            (
                lambda w: w.files.update(
                    {"owner-default-forms": [{"name": "bug.yml"}]}
                ),
                f"R-{n}",
                State.BY_HAND,
            )
            for n in (7, 8, 9)
        ],
        *[
            (fail("/.github/contents", "HTTP 500"), f"R-{n}", State.UNREADABLE)
            for n in (7, 8, 9)
        ],
        (SAME, "R-13", State.BY_HAND),
        (
            lambda w: (setattr(w, "private", True), setattr(w, "plan", "free")),
            "R-13",
            State.NOT_AVAILABLE,
        ),
        (lambda w: w.projects["PVT_1"].update(closed=True), "P-1", State.CONFLICT),
        (
            lambda w: w.projects["PVT_1"]["owner"].update(login="IronbellyGroup"),
            "P-1",
            State.BY_HAND,
        ),
        (lambda w: drop(w, "Status"), "P-2", State.MISSING),
        (
            lambda w: w.field("PVT_1", "Status")["options"][7].update(
                name="In Progress"
            ),
            "P-2",
            State.CONFLICT,
        ),
        (lambda w: drop(w, "Pipeline"), "P-3", State.MISSING),
        (
            lambda w: w.field("PVT_1", "Pipeline").update(dataType="TEXT"),
            "P-3",
            State.CONFLICT,
        ),
        (lambda w: drop(w, "Priority"), "P-4", State.MISSING),
        (
            lambda w: w.field("PVT_1", "Priority").update(dataType="TEXT"),
            "P-4",
            State.CONFLICT,
        ),
        (SAME, "P-5", State.MISSING),
        (add_field, "P-5", State.PRESENT),
        (lambda w: add_field(w, "iteration"), "P-5", State.CONFLICT),
        (lambda w: add_field(w, kind="TEXT"), "P-5", State.CONFLICT),
        (lambda w: add_field(w, "Sprint"), "P-5", State.MISSING),
        (lambda w: w.projects["PVT_1"].update(workflows=[]), "P-6", State.BY_HAND),
        (fail("workflows(", "forbidden"), "P-6", State.BY_HAND),
        (fail("workflows(", "forbidden"), "P-2", State.PRESENT),
        (
            lambda w: w.projects["PVT_1"]["workflows"].append(
                {"name": "Item closed", "enabled": True}
            ),
            "P-7",
            State.PRESENT,
        ),
        (SAME, "P-7", State.BY_HAND),
        (SAME, "C-1", State.PRESENT),
        (lambda w: setattr(w, "scopes", "'repo'"), "C-1", State.MISSING),
        (SAME, "C-2", State.BY_HAND),
        (SAME, "C-3", State.PRESENT),
        (SAME, "C-4", State.PRESENT),
        (lambda w: setattr(w, "orca_path", "/elsewhere"), "C-4", State.MISSING),
        (SAME, "C-5", State.PRESENT),
        (
            lambda w: setattr(w, "coordinator_origin", OTHER_ORIGIN),
            "C-5",
            State.MISSING,
        ),
        (SAME, "C-6", State.BY_HAND),
        (SAME, "C-7", State.BY_HAND),
        (SAME, "C-8", State.PRESENT),
        (lambda w: w.add_project("PVT_2", 2, linked=True), "C-8", State.MISSING),
        (SAME, "C-9", State.PRESENT),
        (lambda w: setattr(w, "permission", "READ"), "C-9", State.MISSING),
        *[(SAME, f"T-{n}", State.BY_HAND) for n in range(1, 6)],
    ],
)
def test_every_row_in_its_states(inspect_world, mutate, rid, state):
    world = World()
    mutate(world)
    assert inspect_world(world).state(rid) is state


def test_a_wrong_skill_script_is_missing_and_an_absent_one_unreadable(
    inspect_world, paths
):
    paths.issue_script.write_text('"Plan"', "utf-8")
    assert inspect_world(World()).state("C-3") is State.MISSING
    paths.issue_script.unlink()
    assert inspect_world(World()).state("C-3") is State.UNREADABLE


@pytest.mark.parametrize(
    "reply",
    [
        {"ok": True, "result": {"worktrees": [], "truncated": True}},
        {"ok": True, "result": {"worktrees": ["x"]}},
        {"ok": False, "result": {"worktrees": []}},
    ],
)
def test_a_bad_orca_reply_is_unreadable(inspect_world, reply):
    class Bad(World):
        def _answer(self, argv):
            return reply if argv[0] == "orca" else super()._answer(argv)

    assert inspect_world(Bad()).state("C-5") is State.UNREADABLE


def test_several_linked_projects_need_a_map_entry(inspect_world, paths):
    world = World()
    world.add_project("PVT_2", 2, linked=True, complete=True)
    assert inspect_world(world).state("P-1") is State.CONFLICT
    paths.config_dir.mkdir(parents=True)
    defaults = paths.config_dir / "issue-watch-defaults.json"
    defaults.write_text('{"projects": {"%s": "PVT_2"}}' % REPO, "utf-8")
    assert inspect_world(world).observed.project["id"] == "PVT_2"
    defaults.write_text("not json", "utf-8")
    broken = inspect_world(world)
    for rid in ("O-2", "R-1", "P-1", "P-2", "P-3", "P-4", "P-5", "C-8"):
        assert broken.state(rid) is State.UNREADABLE, rid


@pytest.mark.parametrize("nodes", [[{}], [{"title": "demo"}]])
def test_a_nameless_project_entry_is_unreadable(inspect_world, nodes):
    class Bad(World):
        def _query(self, argv):
            if any("projectsV2(first: 100, query" in a for a in argv):
                page = {"hasNextPage": False}
                return {
                    "organization": {"projectsV2": {"nodes": nodes, "pageInfo": page}}
                }
            return super()._query(argv)

    assert inspect_world(Bad(complete=False)).state("P-1") is State.UNREADABLE


@pytest.mark.parametrize(
    ("mutate", "rows"),
    [
        (lambda w: setattr(w, "org_fields", [{}]), "O-2 O-3 O-4"),
        (lambda w: setattr(w, "types", [None]), "O-5"),
        (lambda w: setattr(w, "people", [{}]), "R-4"),
        (lambda w: w.projects["PVT_1"].update(fields=[{}]), "P-2 P-3 P-4 P-5"),
        (lambda w: w.projects["PVT_1"].update(workflows=[{}]), ""),
    ],
)
def test_an_entry_without_its_name_is_unreadable(inspect_world, mutate, rows):
    world = World()
    mutate(world)
    found = inspect_world(world)
    for rid in rows.split():
        assert found.state(rid) is State.UNREADABLE, rid
    if not rows:
        assert found.state("P-6") is State.BY_HAND


def test_a_nameless_file_entry_is_unreadable(inspect_world):
    class Bad(World):
        def _get(self, path):
            return [{}] if path.endswith("contents/.github") else super()._get(path)

    assert inspect_world(Bad()).state("R-10") is State.UNREADABLE


def test_another_owners_project_given_by_number_is_by_hand_and_refused(inspect_world):
    world = World()
    world.projects["PVT_1"]["owner"]["login"] = "IronbellyGroup"
    found = inspect_world(world, 1)
    assert found.state("P-1") is State.BY_HAND and found.observed.stop


def test_status_field_is_read_by_name():
    fields = [select("f", "status", ("Done",))]
    assert check.field_state(fields, "Status", ("Done",))[0] is State.CONFLICT


@pytest.mark.parametrize(
    "origin", ["git@github.com:SuperClaude-Org/x.git", "git@github.com:other/x.git", ""]
)
def test_a_foreign_owner_makes_no_github_call(origin):
    world = World()
    world.origin = origin
    with pytest.raises(check.SetupRefused):
        check.target_repo(world, Path("/work/demo"))
    assert [c[0] for c in world.calls] == ["git"]


def test_a_closed_linked_project_counts_as_the_watcher_counts_it(inspect_world):
    world = World()
    world.add_project("PVT_2", 2, linked=True)
    world.projects["PVT_2"]["closed"] = True
    assert inspect_world(world).state("C-8") is State.MISSING


def test_an_unusual_default_branch_name_is_encoded_not_a_crash():
    seen = []

    class Seen:
        def run(self, argv, timeout):
            seen.append(argv[-1])
            return CommandResult((), 1, "", "HTTP 404", False, None, 0.0)

    assert github.contents(Seen(), "o/r", ".github/x", "a+b#c@d") is None
    assert seen == ["repos/o/r/contents/.github/x?ref=a%2Bb%23c%40d"]
