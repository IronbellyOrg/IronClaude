"""Wave 8, the handoff files: owner, feature and story files built from the map, and `check handoffs` against that map."""

import json

import pytest
from lib import handoffs, render  # noqa: E402

from .test_map import clean_map  # noqa: E402


def built():
    inp, data, _plan, _overviews = clean_map()
    return inp, data, handoffs.build(inp, data, "run-1")


def test_the_owner_feature_and_story_files_agree_with_the_map_and_with_each_other():
    inp, data, files = built()
    assert handoffs.check(inp, data, files) == []
    st = data["stories"]
    assert {r for r in files if r.startswith("handoff/stories/")} == {
        f"handoff/stories/{k}.md" for k in st
    }  # one story file for each selected story, none for the unselected WEB-7
    for owner in ("lou", "max"):
        head = handoffs.header(files[f"handoff/owners/{owner}.md"])
        assert head["Stories"].split(", ") == sorted(
            k for k in st if st[k]["owner"] == owner
        )
    for f in data["features"]:
        head = handoffs.header(files[f"handoff/features/{f['id']}.md"])
        assert set(head["Stories"].split(", ")) == set(f["stories"])
    index = json.loads(files["handoff/stories.json"])
    assert [r["key"] for r in index] == sorted(st)
    assert index[0] == {
        "key": "WEB-1",
        "repo": "sample-org/web",
        "number": 1,
        "owner": "lou",
        "feature": "billing",
        "file": "handoff/stories/WEB-1.md",
    }
    story = files["handoff/stories/WEB-3.md"]
    assert (
        "Repository `sample-org/web`" in story
        and story.count("<!-- BUILT-START -->") == 1
    )
    assert (
        "gh issue view 1 --repo sample-org/web --json state" in story
    )  # the start check of a story that waits for another owner
    assert (
        "Which format?" in files["handoff/stories/WEB-1.md"]
        and "use csv" in files["handoff/stories/WEB-1.md"]
    )
    assert "Reproduce the fault first" in story  # the route of a bug-fix
    for text in files.values():
        assert render.problems(text) == []


def swap(rel, old, new):
    def mutate(files):
        files[rel] = files[rel].replace(old, new, 1)

    return mutate


def drop(rel):
    def mutate(files):
        del files[rel]

    return mutate


def add_story_file(files):
    files["handoff/stories/WEB-7.md"] = files["handoff/stories/WEB-1.md"].replace(
        "Story: WEB-1", "Story: WEB-7"
    )


@pytest.mark.parametrize(
    "mutate,fragment",
    [
        (
            swap("handoff/stories/WEB-3.md", "Owner: max", "Owner: lou"),
            "names owner lou, the map says max",
        ),
        (
            swap("handoff/stories/WEB-3.md", "Feature: web", "Feature: billing"),
            "names feature billing, the map says web",
        ),
        (
            swap(
                "handoff/stories/WEB-3.md",
                "Repository `sample-org/web`",
                "Repository `sample-org/docs`",
            ),
            "names repository sample-org/docs",
        ),
        (drop("handoff/stories/WEB-2.md"), "story WEB-2: it has 0 story files"),
        (add_story_file, "a file for WEB-7, which is not a selected story"),
        (
            swap(
                "handoff/owners/lou.md",
                "Stories: WEB-1, WEB-2, WEB-4",
                "Stories: WEB-1, WEB-2, WEB-3, WEB-4",
            ),
            "lists WEB-3",
        ),
        (
            swap(
                "handoff/owners/lou.md",
                "Stories: WEB-1, WEB-2, WEB-4",
                "Stories: WEB-1, WEB-2",
            ),
            "misses WEB-4",
        ),
        (
            swap("handoff/features/web.md", "Stories: WEB-3", "Stories: WEB-3, WEB-1"),
            "lists WEB-1",
        ),
        (
            swap("handoff/stories/WEB-1.md", "## Route", "## Route " + chr(0x2014)),
            "writing rules",
        ),
    ],
)
def test_check_handoffs_catches_each_kind_of_disagreement(mutate, fragment):
    inp, data, files = built()
    mutate(files)
    problems = handoffs.check(inp, data, files)
    assert any(fragment in p for p in problems), problems


def test_a_partial_dependency_between_owners_keeps_its_scope_in_the_start_check():
    inp, data, _ = built()
    story = {
        "start": {
            "after": [],
            "external": [],
            "between_people": [
                {"story": "WEB-12", "kind": "partial", "scope": "the form"},
                {"story": "WEB-13", "kind": "hard", "scope": ""},
            ],
        }
    }
    got = handoffs.check_commands(inp, story)
    assert "only" in got[0] and "the form" in got[0] and "does not wait" in got[0]
    assert got[1].endswith("it must print CLOSED") and "only" not in got[1]
