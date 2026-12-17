"""The C-1 replay on the Iteration 4 shaped plan (design sections 16 and 18, C-1 acceptance 1, 4 and 5).

``replay_kit.Replay`` runs ``intake``, ``read``, ``derive``, ``texts`` and ``preview`` through ``main`` on the made-up
Iteration 4 shaped planning run (5 feature items, 12 task items, 129 stories, 3 people) with no receipt imported, on the
fake ClickUp (reads only) and a fake GitHub reader. The text worker is a helper that fills the stub the same way every
time; the planning skill's ``worker`` verb is a fake that answers ``ok``. The replay's ``preview.json`` is compared with
the scrubbed copy of the hand-made Iteration 4 preview (``fixtures/preview/``): list id, due date, priority, tags,
Department ids and assignee ids, and the issue set of each task with the scrubbed receipt. Each name and description is
compared byte for byte with a golden file. The opt-in case at the end runs the same comparison against the real preview
file and prints no value from it, only the name of a field family that differs. Every id, name and url here is made up.
"""

import json
import os
import re
from pathlib import Path

import pytest

from .idrules import problems, string_problems
from .loader import load_lib
from .replay_kit import (
    PREVIEW_DIR,
    SCRUBBED_MD,
    Profile,
    Replay,
    compare,
    load_scrubbed,
)
from .runs import FOUR, entry_four

inputs = load_lib("inputs")
journal = load_lib("journal")
state = load_lib("state")

REAL_DIR_VARIABLE = "ITERCLICK_REAL_ITERATION4_DIR"
GOLDEN = PREVIEW_DIR / "iteration4-items-golden.json"
TEMPLATES = state.SKILL_BASE / "templates" / "build"
FAMILIES = (
    "count",
    "kind",
    "list_id",
    "due",
    "priority",
    "tags",
    "department",
    "assignees",
    "status",
    "issue_counts",
)
# The two header lines of DESIGN section 15 (status, priority, tags, Department and due on one line of the item). The
# hand-made preview prints those values once, on the "List:" line at its top, so these two lines have no counterpart.
HEADER_LINES = (
    "No assignee; time is logged on the person tasks below.",
    "Assignee: {{PERSON}}.",
)
MARKER = re.compile(r"\{\{[A-Z_]+\}\}")
OK_LINE = re.compile(r"ITERCLICK preview ok items=(\d+) creates=(\d+) unchanged=(\d+) ")


@pytest.fixture(scope="module")
def scrubbed():
    return load_scrubbed()


@pytest.fixture(scope="module")
def profile(scrubbed):
    return Profile(scrubbed)


@pytest.fixture
def replay(tmp_path, capsys, monkeypatch, profile):
    made = Replay.for_profile(profile, tmp_path, capsys, monkeypatch)
    made.done = made.go()
    return made


def without_due(value):
    """A copy of a preview value with every ``due`` key taken out (a date holds a four-digit year)."""
    if isinstance(value, dict):
        return {k: without_due(v) for k, v in value.items() if k != "due"}
    if isinstance(value, list):
        return [without_due(v) for v in value]
    return value


def md_lines():
    return SCRUBBED_MD.read_text(encoding="utf-8").splitlines()


def missing_fixed_lines(template, lines):
    """The lines of an item template that the scrubbed preview does not hold word for word.

    A line with no marker must be a line of the preview. A line with markers must match one with each marker taken for
    any text (the heading of an item is ``##`` or ``###`` in the hand-made preview). A line that is only a marker has
    no fixed words, and the two header lines of section 15 are named above.
    """
    missing = []
    for number, line in enumerate(template.splitlines()):
        if not line.strip() or MARKER.fullmatch(line) or line.startswith(HEADER_LINES):
            continue
        body = line[4:] if number == 0 and line.startswith("### ") else line
        pieces = [re.escape(p) for p in MARKER.split(body)]
        lead = "#{2,3} " if number == 0 else ""
        wanted = re.compile(f"^{lead}{'.+'.join(pieces)}$")
        if not any(wanted.match(x) for x in lines):
            missing.append(line)
    return missing


# ---------------------------------------------------------------------------------- the scrubbed files
def test_the_scrubbed_preview_files_hold_no_real_id_and_the_golden_none_at_all(
    scrubbed,
):
    text = SCRUBBED_MD.read_text(encoding="utf-8")
    # dates hold a four-digit year, so those files are scanned in the non-strict mode and a copy without the dates strict
    assert problems(scrubbed, strict=False) == []
    assert problems(without_due(scrubbed)) == []
    assert string_problems(text, strict=False) == []
    assert string_problems(text.replace("2027-01-15 10:00 UTC", "")) == []
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    assert problems(golden) == []


def test_the_scrubbed_preview_has_five_feature_items_and_twelve_task_items(
    scrubbed, profile
):
    assert scrubbed["mode"] == "preview" and scrubbed["approved_for_push"] is False
    assert [len(s["subtasks"]) for s in scrubbed["stories"]] == [3, 2, 2, 3, 2]
    assert len(profile.items) == 17
    heads = [x for x in md_lines() if x.startswith(("## ", "### "))]
    assert heads == [
        ("## " if i["item_type"] == "story" else "### ") + i["name"]
        for i in profile.items
    ]
    text = SCRUBBED_MD.read_text(encoding="utf-8")
    assert all(i["description"] in text for i in profile.items)
    assert "Department AI" in text and f"due {profile.due}" in text


# ---------------------------------------------------------------------------------- the replay
def test_the_replay_gives_17_items_equal_to_the_scrubbed_preview_in_the_six_field_families(
    replay, profile
):
    assert OK_LINE.match(replay.done.line).groups() == ("17", "17", "0")
    found = compare(profile, replay.preview_json(), replay.desired())
    assert sorted(found) == sorted(FAMILIES)
    assert found == dict.fromkeys(FAMILIES, True)
    kinds = [r["kind"] for r in replay.preview_json()["rows"]]
    assert (kinds.count("feature"), kinds.count("task")) == (5, 12)


def test_the_comparison_fails_on_a_family_that_differs_and_names_only_that_family(
    replay, profile, scrubbed
):
    other = json.loads(json.dumps(scrubbed))
    other["stories"][1]["subtasks"][0]["assignee_ids"] = [9000299]
    found = compare(Profile(other), replay.preview_json(), replay.desired())
    assert [k for k, v in found.items() if not v] == ["assignees"]
    other = json.loads(json.dumps(scrubbed))
    other["target"]["list_id"] = "9000104"
    found = compare(Profile(other), replay.preview_json(), replay.desired())
    assert [k for k, v in found.items() if not v] == ["list_id"]
    other = json.loads(json.dumps(scrubbed))
    other["stories"][2]["tags"] = ["internal"]
    found = compare(Profile(other), replay.preview_json(), replay.desired())
    assert [k for k, v in found.items() if not v] == ["tags"]


def test_the_replay_sends_get_requests_only(replay):
    methods = {m for m, _ in replay.requests()}
    assert methods == {"GET"}
    assert replay.fake.writes() == []


def test_every_item_name_is_the_name_the_scrubbed_preview_gives(replay, profile):
    names = [r["body"]["name"] for r in replay.preview_json()["rows"]]
    assert names == [i["name"] for i in profile.items]


def test_the_issue_set_of_each_task_equals_the_scrubbed_receipt_and_the_scrubbed_preview(
    replay, profile
):
    receipt = inputs.read_receipt(FOUR, "sample-org/web")
    # a task is found by its issue set (the hand-made receipt spells one name "(1 issues)", the template "(1 issue)")
    by_set = {
        frozenset(i["ref"] for i in e["issues"]): e
        for e in receipt["entries"]
        if e["type"] == "subtask"
    }
    assert len(by_set) == 12
    assert [e["type"] for e in receipt["entries"]].count("story") == 5
    rows = replay.preview_json()["rows"]
    tasks = [
        (r, w) for r, w in zip(rows, profile.items, strict=True) if r["kind"] == "task"
    ]
    assert len(tasks) == 12
    for row, wanted in tasks:
        assert len(set(row["issues"])) == len(row["issues"])
        assert frozenset(row["issues"]) in by_set
        assert sorted(row["issues"]) == sorted(wanted["github_issues"])
    assert {frozenset(r["issues"]) for r, _ in tasks} == set(by_set)
    every = [i for r, _ in tasks for i in r["issues"]]
    assert len(every) == len(set(every)) == 129
    parents = {e["clickup_id"]: e for e in receipt["entries"]}
    for row, _ in tasks:
        entry = by_set[frozenset(row["issues"])]
        assert parents[entry["parent"]]["type"] == "story"


# ---------------------------------------------------------------------------------- templates
def test_each_name_and_description_equals_its_golden_bytes(replay):
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    rows = replay.preview_json()["rows"]
    assert len(golden) == len(rows) == 17
    for row, gold in zip(rows, golden, strict=True):
        assert row["item_key"] == gold["key"]
        assert row["body"]["name"].encode("utf-8") == gold["name"].encode("utf-8")
        assert row["body"]["markdown_description"].encode("utf-8") == gold[
            "markdown_description"
        ].encode("utf-8")


def test_a_changed_byte_in_a_description_is_not_the_golden(replay):
    gold = json.loads(GOLDEN.read_text(encoding="utf-8"))[1]["markdown_description"]
    row = replay.preview_json()["rows"][1]["body"]["markdown_description"]
    assert row == gold
    assert row.replace("GitHub issues (16):", "GitHub issues (17):") != gold
    assert row.rstrip("\n") + "\n" != gold


def test_each_item_holds_its_recovery_line_where_the_template_puts_it(replay, profile):
    team = replay.team["team_slug"]
    key = replay.load("facts.json")["iteration"]["key"]
    for row in replay.preview_json()["rows"]:
        kind, *rest = row["item_key"]
        line = journal.recovery_line(
            team, key, kind, rest[0], rest[1] if kind == "task" else None
        )
        assert row["recovery_line"] == line
        paragraphs = row["body"]["markdown_description"].split("\n\n")
        # a task: the paragraph before the time line; a feature: the last paragraph
        place = -2 if kind == "task" else -1
        assert paragraphs[place] == line
        assert sum(p == line for p in paragraphs) == 1
        if kind == "task":
            assert paragraphs[-1] == "- Time for this work is logged on this task"


def test_every_fixed_line_of_the_two_templates_is_a_line_of_the_scrubbed_preview():
    lines = md_lines()
    for name in ("item-parent.md", "item-subtask.md"):
        template = (TEMPLATES / name).read_text(encoding="utf-8")
        assert missing_fixed_lines(template, lines) == []
    # the lines that are not checked are the two header lines and the marker-only lines, and the checked set is not empty
    checked = [
        x
        for name in ("item-parent.md", "item-subtask.md")
        for x in (TEMPLATES / name).read_text(encoding="utf-8").splitlines()
        if x.strip() and not MARKER.fullmatch(x) and not x.startswith(HEADER_LINES)
    ]
    assert len(checked) == 11


def test_a_template_with_one_more_fixed_line_or_one_changed_word_fails_the_check():
    lines = md_lines()
    template = (TEMPLATES / "item-subtask.md").read_text(encoding="utf-8")
    assert missing_fixed_lines(template, lines) == []
    extra = template.replace(
        "\n\nAcceptance criteria:", "\n\nOne more fixed line.\n\nAcceptance criteria:"
    )
    assert missing_fixed_lines(extra, lines) == ["One more fixed line."]
    changed = template.replace("All instructions,", "All the instructions,")
    assert len(missing_fixed_lines(changed, lines)) == 1
    heading = template.replace("### {{PERSON}}:", "### {{PERSON}} -")
    assert missing_fixed_lines(heading, lines)


def test_the_header_values_of_every_item_are_the_ones_on_the_list_line_of_the_scrubbed_preview(
    replay, profile
):
    text = SCRUBBED_MD.read_text(encoding="utf-8")
    line = next(x for x in text.splitlines() if x.startswith("List:"))
    tags = " and ".join(profile.tags["common"])
    assert (
        f"Status {profile.status}, priority {profile.priority_word}, tags {tags}"
        in line
    )
    assert f"Department {profile.department['name']}, due {profile.due}" in line
    # the replay's header line of each item says the same in the words of section 15
    desc = replay.preview_json()["rows"][0]["body"]
    assert desc["status"] == profile.status and desc["priority"] == 2
    preview_md = (replay.run_dir / "preview.md").read_text(encoding="utf-8")
    assert (
        f"Department {profile.department['name']}, due 15 January 2027 at 10:00 UTC"
        in preview_md
    )


def test_the_issue_lines_of_every_task_are_lines_of_the_scrubbed_preview(replay):
    lines = set(md_lines())
    seen = 0
    for row in replay.preview_json()["rows"]:
        if row["kind"] != "task":
            continue
        for line in row["body"]["markdown_description"].splitlines():
            if line.startswith("- web #"):
                assert line in lines
                seen += 1
    assert seen == 129


# ---------------------------------------------------------------------------------- the second case
def test_with_the_iteration_4_receipt_imported_as_the_runs_own_iteration_nothing_is_created(
    tmp_path, capsys, monkeypatch, profile
):
    made = Replay.for_profile(
        profile,
        tmp_path,
        capsys,
        monkeypatch,
        imports=[entry_four()],
        receipts=[FOUR],
    )
    done = made.go()
    assert OK_LINE.match(done.line).groups() == ("17", "0", "17")
    out = made.preview_json()
    assert out["rows"] == [] and len(out["unchanged"]) == 17
    assert {m for m, _ in made.requests()} == {"GET"}
    assert made.fake.writes() == []
    # every item is mapped to the id its receipt names, as an imported item
    mapping = json.loads(
        (made.state_root / "sample-iteration-4" / "mapping.json").read_text("utf-8")
    )
    assert len(mapping["items"]) == 17


# ---------------------------------------------------------------------------------- the opt-in case
def layout(value):
    """The key names, list lengths and value types of a JSON value, and none of its values."""
    if isinstance(value, dict):
        return {k: layout(v) for k, v in value.items()}
    if isinstance(value, list):
        return [layout(v) for v in value]
    return type(value).__name__


@pytest.mark.skipif(
    not os.environ.get(REAL_DIR_VARIABLE),
    reason=(
        f"{REAL_DIR_VARIABLE} is not set: the opt-in case compares the replay with the real Iteration 4 "
        "preview file (DV-D4), which only the builder holds; the ordinary suite skips it"
    ),
)
def test_opt_in_the_replay_equals_the_real_preview_file_in_the_six_field_families(
    tmp_path, capsys, monkeypatch, scrubbed
):
    """Compares with the real file by booleans only: no value of the file is in an assertion message or a report."""
    found = sorted(
        Path(os.environ[REAL_DIR_VARIABLE]).glob("*-iteration-4-*-preview.json")
    )
    single = len(found) == 1
    assert single, (
        "the folder holds no single Iteration 4 preview file (*-iteration-4-*-preview.json)"
    )
    real = json.loads(found[0].read_text(encoding="utf-8"))
    same_layout = layout(real) == layout(scrubbed)
    assert same_layout, (
        "the real preview file has another layout than the scrubbed copy"
    )
    profile = Profile(real)
    made = Replay.for_profile(profile, tmp_path, capsys, monkeypatch)
    made.go()
    families = compare(profile, made.preview_json(), made.desired())
    differ = sorted(k for k, ok in families.items() if not ok)
    assert not differ, "the replay differs from the real preview file in: " + ", ".join(
        differ
    )
    assert sorted(families) == sorted(FAMILIES)
