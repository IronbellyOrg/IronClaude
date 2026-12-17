"""The ``preview`` verb of ``scripts/iterclick.py`` (design 6 step S4, 10.1, 10.2 and 10.5, 7 "A re-run for the same
iteration", 8 and 9).

Every case runs the verbs through ``main`` (``verbs.VerbRunner``) on a run folder that the ``derive`` verb really made
(``preview_kit.py``: a small made-up plan, a temporary state root, the fake ClickUp transport) with a ``texts.md`` the test
fills the way the text worker would. The runner asserts after each call that the fake saw no ``POST``, ``PUT`` or
``DELETE``; the cases here also show that ``preview`` makes no ClickUp request at all. Every id, name and url is made up.
"""

import json

import pytest

from .journal_kit import ev, install_clock, intent
from .loader import load_iterclick, load_lib
from .preview_kit import (
    ALPHA,
    BETA,
    CERI,
    DESC,
    FEATURE_TEXT,
    RHEA,
    TASK_ACCEPT,
    TASK_TEXT,
    TOKEN,
    WEB,
    WREN,
    ctask,
    github_ok,
    imported,
    made,
    make,
)
from .runs import EARLIER_KEY, OWN_KEY

api = load_lib("clickup_api")
approvals = load_lib("approvals")
journal = load_lib("journal")
preview = load_lib("preview")
state = load_lib("state")
texts = load_lib("texts")

RUN_FILES = (
    "preview.md",
    "preview.json",
    "changes.json",
    "rollover.md",
    "handmade.md",
    "handmade.json",
)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)


def rows_by_key(data):
    return {json.dumps(r["item_key"]): r for r in data["rows"]}


def written(kit):
    return {n: kit.path(n).read_bytes() for n in RUN_FILES}


# ---------------------------------------------------------------- the create rows
def test_every_item_of_a_new_iteration_is_a_create_row_with_the_exact_body(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    done = kit.to_preview()
    assert done.line == (
        "ITERCLICK preview ok items=5 creates=5 unchanged=0 updates=0 changes=0 handmade=0 findings=0 "
        "no_push=false pending_reads=5"
    )
    data = kit.load("preview.json")
    assert (data["v"], data["run"], data["list_id"]) == (
        1,
        state.read_state(kit.run_dir)["run"],
        "9000103",
    )
    assert data["unchanged"] == []
    assert [r["action"] for r in data["rows"]] == [f"p-{n:02d}" for n in range(1, 6)]
    rows = rows_by_key(data)
    feature, task = rows[json.dumps(ALPHA)], rows[json.dumps(CERI)]
    assert (feature["kind"], feature["parent_key"], feature["requires"]) == (
        "feature",
        None,
        [],
    )
    assert (task["kind"], task["parent_key"], task["requires"]) == (
        "task",
        ALPHA,
        [feature["action"]],
    )
    assert task["issues"] == [f"{WEB}#1", f"{WEB}#2"]
    assert task["recovery_line"] == journal.recovery_line(
        "sample", OWN_KEY, "task", "alpha", "ceri"
    )
    assert set(task["body"]) == {
        "name",
        "markdown_description",
        "status",
        "priority",
        "tags",
        "due_date",
        "assignees",
        "custom_fields",
    }
    body = task["body"]
    assert (body["status"], body["priority"], body["tags"]) == (
        "to do",
        2,
        ["internal", "subtask"],
    )
    assert (body["due_date"], body["assignees"]) == (1_797_760_800_000, [9000201])
    department = kit.run.team["department"]
    assert body["custom_fields"] == [
        {"id": department["field_id"], "value": department["option_id"]}
    ]
    assert rows[json.dumps(ALPHA)]["body"]["assignees"] == []
    assert rows[json.dumps(ALPHA)]["body"]["tags"] == ["internal", "story"]


def test_body_name_and_description_equal_the_rendering_and_part_1_prints_the_same_bytes(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    kit.to_preview()
    desired, filled = kit.desired(), kit.read("texts.md")
    blocks = preview.read_blocks(filled, desired)
    base = state.SKILL_BASE / "templates" / "build"
    templates = {
        "feature": (base / "item-parent.md").read_text("utf-8"),
        "task": (base / "item-subtask.md").read_text("utf-8"),
    }
    shown = {
        "team_slug": "sample",
        "iteration_key": OWN_KEY,
        "iteration_title": "Iteration 4",
        "item_prefix": kit.run.team["item_prefix"],
        "status_open": "to do",
        "priority": 2,
        "tags": kit.run.team["tags"],
        "department": kit.run.team["department"]["name"],
        "end": "2027-01-15",
        "due_local_time": kit.run.team["due_local_time"],
        "time_zone": "UTC",
    }
    rows = rows_by_key(kit.load("preview.json"))
    page = kit.read("preview.md")
    part_1 = page.split("## Part 1")[1].split("## Part 2")[0]
    for item in desired["items"]:
        key = json.dumps(item["key"])
        want = texts.render(item, blocks[key], shown, templates[item["kind"]])
        assert rows[key]["body"]["name"] == want["name"] == item["name"]
        assert rows[key]["body"]["markdown_description"] == want["markdown_description"]
        assert want["text"].rstrip("\n") in part_1
        assert want["markdown_description"] in part_1
    # the worker's own sentences reached both the description and the page
    assert TASK_TEXT in rows[json.dumps(RHEA)]["body"]["markdown_description"]
    assert FEATURE_TEXT in rows[json.dumps(BETA)]["body"]["markdown_description"]
    assert TASK_ACCEPT in rows[json.dumps(WREN)]["body"]["markdown_description"]
    assert "Reassign is not offered in this version" in part_1


def test_preview_makes_no_clickup_request_and_the_step_records_its_files(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    kit.to_preview()
    assert kit.runner.fake.requests == []
    step = state.read_state(kit.run_dir)["steps"]["S4"]
    assert step["ended"] is True
    assert set(step["outputs"]) == set(RUN_FILES)
    assert {"desired.json", "texts.md", "rollover.json", "handmade.json"} <= set(
        step["inputs"]
    )
    # every input the step recorded is, byte for byte, the file as it is now (so a repeat finds the step current)
    for name, digest in step["inputs"].items():
        assert state.sha256(kit.path(name)) == digest, name
    assert kit.preview().code == 0
    after = state.read_state(kit.run_dir)["steps"]["S4"]
    assert (after["inputs"], after["outputs"]) == (step["inputs"], step["outputs"])


def test_a_texts_file_that_is_not_complete_stops_the_verb_and_writes_nothing(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    derived = kit.path("handmade.json").read_bytes()
    kit.fill(first="Status: incomplete")
    done = kit.preview()
    assert done.line.startswith("ITERCLICK preview stop code=E-CLK-STATE-INVALID")
    assert [n for n in RUN_FILES[:-1] if kit.path(n).exists()] == []
    assert kit.path("handmade.json").read_bytes() == derived  # derive's file, as it was
    assert state.read_state(kit.run_dir)["steps"]["S4"]["ended"] is False
    # a stub that was changed after S3 ended is no filled stub of this desired.json either
    kit.fill()
    kit.path("texts.md").write_text(
        kit.read("texts.md").replace("## ", "### ", 1), encoding="utf-8"
    )
    assert kit.preview().line.startswith(
        "ITERCLICK preview stop code=E-CLK-STATE-INVALID"
    )


# ---------------------------------------------------------------- a world with items already in ClickUp
def own_items(kit, specs, extra=(), github=None):
    """Journal items of the run's own iteration as a push (``skill``) or a receipt import (``imported``) left them, and
    write the read snapshot that shows them live. ``specs`` are dicts: ``key``, ``id`` and ``how``, and optionally
    ``issues``, ``person``, ``name`` (what the mapping holds), ``parent`` (a ClickUp id) and ``held`` (the text whose
    digest the mapping holds as the live description; the live text is always DESC)."""
    assert kit.derive().code == 0
    events, tasks = [], []
    for spec in specs:
        item = kit.item(spec["key"])
        name = spec.get("name") or item["name"]
        issues = item["issues"] if spec.get("issues") is None else spec["issues"]
        person = spec["person"] if "person" in spec else item["person_id"]
        held = spec.get("held", DESC)
        if spec["how"] == "skill":
            events += made(
                spec["key"],
                spec["id"],
                name,
                issues,
                person,
                spec.get("parent"),
                held,
            )
        else:
            events.append(
                imported(
                    spec["key"],
                    spec["id"],
                    name=name,
                    person_id=person,
                    parent_clickup_id=spec.get("parent"),
                    issues=issues,
                    live_name_sha256=journal._digest(name),
                    live_desc_sha256=journal._digest(held),
                )
            )
        tasks.append(ctask(spec["id"], name, parent=spec.get("parent")))
    kit.own_journal(events)
    kit.live(tasks + list(extra), github=github)
    return tasks


def all_five(how="skill", **change):
    """Every item of the small plan as an item made earlier (``change`` maps an item key as JSON to spec changes)."""
    keys = [(ALPHA, "task0301"), (CERI, "task0302"), (RHEA, "task0303")]
    keys += [(BETA, "task0304"), (WREN, "task0305")]
    parents = {"task": {"alpha": "task0301", "beta": "task0304"}}
    out = []
    for key, task_id in keys:
        spec = {"key": key, "id": task_id, "how": how}
        if key[0] == "task":
            spec["parent"] = parents["task"][key[1]]
        spec.update(change.get(json.dumps(key), {}))
        out.append(spec)
    return out


def ran(kit):
    """``derive``, ``fill`` and ``preview`` once more over the world as it is now."""
    return kit.to_preview()


# ---------------------------------------------------------------- unchanged, update and hand-edited items
def test_an_item_made_by_the_skill_and_verified_with_the_same_body_is_unchanged(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    own_items(kit, all_five())
    done = ran(kit)
    assert " creates=0 unchanged=5 updates=0 changes=0 " in done.line
    data = kit.load("preview.json")
    assert data["rows"] == []
    assert data["unchanged"] == [ALPHA, CERI, RHEA, BETA, WREN]
    assert kit.load("changes.json")["rows"] == []
    assert kit.codes() == {"push": None, "rollover": None, "handmade": None}
    page = kit.read("preview.md")
    assert "Already in ClickUp and unchanged" in page
    assert "Row p-" not in page
    # no item of the plan is a finding
    assert "No findings." in page


def test_an_imported_item_with_the_same_issue_set_and_person_is_unchanged_and_no_finding(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    # the imported name and text were written by a person: they are not compared
    own_items(
        kit,
        all_five("imported", **{json.dumps(CERI): {"name": "A hand-written name"}}),
    )
    done = ran(kit)
    assert (
        " creates=0 unchanged=5 updates=0 changes=0 handmade=0 findings=0 " in done.line
    )
    assert kit.load("changes.json")["rows"] == []
    assert "No findings." in kit.read("preview.md")


@pytest.mark.parametrize(
    "change, why",
    [
        ({"issues": [f"{WEB}#1"]}, "its issues changed (added sample-org/web#2)"),
        (
            {"issues": [f"{WEB}#1", f"{WEB}#2", f"{WEB}#77"]},
            "(removed sample-org/web#77)",
        ),
        ({"person": "wren"}, "its person changed from Wren to Ceri"),
    ],
)
def test_an_imported_item_with_another_issue_set_or_person_is_an_update_text_row(
    tmp_path, capsys, change, why
):
    kit = make(tmp_path, capsys)
    own_items(kit, all_five("imported", **{json.dumps(CERI): change}))
    done = ran(kit)
    assert " creates=0 unchanged=4 updates=1 changes=1 " in done.line
    (row,) = kit.load("changes.json")["rows"]
    item = kit.item(CERI)
    assert row["action"] == "r-01" and row["kind"] == "update-text"
    assert (row["task_id"], row["item_key"], row["iteration_key"]) == (
        "task0302",
        CERI,
        OWN_KEY,
    )
    assert row["comment"] is None and row["requires"] == []
    assert set(row["seen"]) == {
        "status",
        "assignee_ids",
        "name",
        "parent_clickup_id",
        "desc_sha256",
    }
    assert row["seen"]["parent_clickup_id"] == "task0301"
    assert row["seen"]["desc_sha256"] == journal._digest(DESC)
    body = rows_by_key(kit.load("preview.json"))
    assert body == {}  # nothing to create
    assert row["new"]["name"] == item["name"]
    assert TASK_TEXT in row["new"]["markdown_description"]
    assert why in kit.read("rollover.md")
    assert codes_of(kit)["rollover"] and codes_of(kit)["push"] is None


def codes_of(kit):
    return {k: (v or {}).get("code") for k, v in kit.codes().items()}


def test_an_issue_set_change_on_an_item_made_by_the_skill_is_an_update_text_row(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    own_items(
        kit, all_five(**{json.dumps(RHEA): {"issues": [f"{WEB}#3", f"{WEB}#50"]}})
    )
    ran(kit)
    (row,) = kit.load("changes.json")["rows"]
    assert (row["kind"], row["task_id"], row["item_key"]) == (
        "update-text",
        "task0303",
        RHEA,
    )
    assert "removed sample-org/web#50" in kit.read("rollover.md")


def test_a_name_that_differs_from_what_the_skill_made_is_an_update_for_a_skill_item_only(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    own_items(kit, all_five(**{json.dumps(WREN): {"name": "An older name"}}))
    ran(kit)
    (row,) = kit.load("changes.json")["rows"]
    assert row["item_key"] == WREN and "its name changed" in kit.read("rollover.md")


def test_a_description_edited_by_hand_is_a_finding_and_never_a_row(tmp_path, capsys):
    kit = make(tmp_path, capsys)
    own_items(
        kit,
        all_five(
            **{json.dumps(CERI): {"issues": [f"{WEB}#1"], "held": "the text as sent"}}
        ),
    )
    done = ran(kit)
    assert " updates=0 changes=0 " in done.line and " findings=1 " in done.line
    assert kit.load("changes.json")["rows"] == []
    assert codes_of(kit)["rollover"] is None
    page = kit.read("preview.md")
    part_4 = page.split("## Part 4")[1]
    assert "its text was edited by hand; the text is left as it is" in part_4
    assert "its issues changed" in part_4
    assert "task0302" not in kit.read("changes.json")
    # the same item with an untouched text is an update row: the live hash is what decides
    kit = make(tmp_path / "again", capsys)
    own_items(kit, all_five(**{json.dumps(CERI): {"issues": [f"{WEB}#1"]}}))
    ran(kit)
    assert len(kit.load("changes.json")["rows"]) == 1


def test_a_kind_of_write_that_is_switched_off_plans_no_row_of_that_kind(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys, writes={"create": False})
    done = kit.to_preview()
    assert " creates=0 " in done.line and " findings=5 " in done.line
    assert kit.load("preview.json")["rows"] == []
    assert codes_of(kit)["push"] is None
    assert "not planned, because its kind of write is switched off" in kit.read(
        "preview.md"
    )


# ---------------------------------------------------------------- the rollover: comments of the old items
PARENT_OLD = ["legacy", "task0200"]
OLD_A = ["legacy", "task0201"]
OLD_B = ["legacy", "task0202"]
HAND = "task0299"
LINK_CERI = '<link of ["task", "alpha", "ceri"]>'
LINK_RHEA = '<link of ["task", "alpha", "rhea"]>'
MARKER = "Sync record: sample-iteration-4"
CLOSED = {"status": "Closed", "type": "closed"}


def web(n):
    return f"{WEB}#{n}"


def previous_world(kit, a=(1, 900, 901, 902, 3), hand_made=None):
    """An earlier iteration of one parent and two person items, and the live state of their stories.

    900 is closed as completed, 901 as not planned, 903 as a duplicate, 902 is open and in no plan; 1 and 3 are open and
    on the new plan (Ceri's and Rhea's tasks). ``hand_made`` is a list of live tasks added to the listing."""
    state.iteration_key(
        kit.run.state_root,
        {
            "id": "iter-three",
            "title": "Iteration 3",
            "start": "2026-12-21",
            "end": "2027-01-01",
            "handoff": None,
            "run": None,
        },
        "sample",
    )
    kit.earlier_journal(
        [
            imported(
                PARENT_OLD,
                "task0200",
                name="Old parent",
                kind="legacy-parent",
                issues=[],
            ),
            imported(
                OLD_A,
                "task0201",
                name="Old person one",
                kind="legacy-task",
                person_id="ceri",
                parent_clickup_id="task0200",
                issues=[web(n) for n in a],
            ),
            imported(
                OLD_B,
                "task0202",
                name="Old person two",
                kind="legacy-task",
                person_id="ceri",
                parent_clickup_id="task0200",
                issues=[web(903)],
            ),
        ]
    )
    tasks = [
        ctask("task0200", "Old parent"),
        ctask("task0201", "Old person one", parent="task0200"),
        ctask("task0202", "Old person two", parent="task0200"),
    ] + list(hand_made or [])
    github = {
        web(900): github_ok(state_word="closed", reason="completed"),
        web(901): github_ok(state_word="closed", reason="not_planned"),
        web(902): github_ok(),
        web(903): github_ok(state_word="closed", reason="duplicate"),
    }
    stories = [
        {
            "ref": web(n),
            "number": n,
            "repo": WEB,
            "owner": "Ceri",
            "title": f"Old story {n}",
        }
        for n in (*a, 903)
    ]
    kit.path("inputs/previous-projection.json").write_text(
        json.dumps(
            {
                "v": 1,
                "handoff": None,
                "stories": stories,
                "bare_files": [],
                "warnings": [],
            }
        ),
        encoding="utf-8",
    )
    return tasks, github


def old_world(tmp_path, capsys, hand_made=None, **make_args):
    kit = make(tmp_path, capsys, previous_key=EARLIER_KEY, **make_args)
    tasks, github = previous_world(kit, hand_made=hand_made)
    kit.live(tasks, github=github)
    kit.to_preview()
    return kit


def by_task(kit):
    return {r["task_id"]: r for r in kit.load("changes.json")["rows"]}


def test_a_closing_comment_has_one_line_per_story_then_the_time_line_then_the_marker(
    tmp_path, capsys
):
    kit = old_world(tmp_path, capsys)
    rows = by_task(kit)
    assert list(rows) == [
        "task0201",
        "task0202",
        "task0200",
    ]  # items first, the parent last
    a = rows["task0201"]
    assert a["action"] == "r-01" and a["kind"] == "close"
    assert (a["item_key"], a["iteration_key"]) == (OLD_A, "sample-iteration-3")
    assert a["new"] == {"status": "Closed"}
    assert a["list"] == "9000103"
    assert (
        a["seen"]["name"] == "Old person one"
        and a["seen"]["parent_clickup_id"] == "task0200"
    )
    text = "\n".join(
        [
            f"sample-org/web #1: continues in Iteration 4 on {LINK_CERI}.",
            "sample-org/web #900: done (closed on GitHub).",
            "sample-org/web #901: cancelled (closed on GitHub as not planned).",
            "sample-org/web #902: still open on GitHub and not planned for Iteration 4.",
            f"sample-org/web #3: continues in Iteration 4 with Rhea on {LINK_RHEA}.",
            "Time logged on this task stays here.",
            f"{MARKER} close task0201",
        ]
    )
    assert a["comment"] == {
        "text": text,
        "sha256": preview.sha(text),
        "marker": f"{MARKER} close task0201",
    }
    # the new tasks are create rows of the push, so the comment waits for them
    data = rows_by_key(kit.load("preview.json"))
    assert a["requires"] == [
        data[json.dumps(CERI)]["action"],
        data[json.dumps(RHEA)]["action"],
    ]
    b = rows["task0202"]
    assert b["comment"]["text"] == "\n".join(
        [
            "sample-org/web #903: closed on GitHub as a duplicate.",
            "Time logged on this task stays here.",
            f"{MARKER} close task0202",
        ]
    )
    assert b["requires"] == []


def test_the_parent_comment_follows_its_two_wordings(tmp_path, capsys):
    kit = old_world(tmp_path, capsys)
    parent = by_task(kit)["task0200"]
    assert parent["kind"] == "close" and parent["item_key"] == PARENT_OLD
    assert parent["comment"]["text"] == "\n".join(
        [
            "Iteration 3 ended; its 2 tasks are closed; open work continues in Iteration 4 on "
            f"{LINK_CERI} and {LINK_RHEA}.",
            f"{MARKER} close task0200",
        ]
    )
    # it waits for the two new tasks its comment links, and for its subtasks to be closed first
    assert parent["requires"] == ["p-02", "p-03", "r-01", "r-02"]
    # when none of its work continues
    kit = make(tmp_path / "none", capsys, previous_key=EARLIER_KEY)
    tasks, github = previous_world(kit, a=(900, 901))
    kit.live(tasks, github=github)
    kit.to_preview()
    parent = by_task(kit)["task0200"]
    assert parent["comment"]["text"] == "\n".join(
        [
            "Iteration 3 ended; its 2 tasks are closed; none of its work continues in Iteration 4.",
            f"{MARKER} close task0200",
        ]
    )
    # the other two rows make no link at all, so they wait for no create
    assert by_task(kit)["task0201"]["requires"] == []


def test_a_comment_as_the_owner_reads_it_shows_the_task_each_link_names(
    tmp_path, capsys
):
    kit = old_world(tmp_path, capsys)
    text = kit.read("rollover.md")
    old = text.split("## Old items")[1].split("## Changes")[0]
    assert "LINK" not in old and "<link of" not in old
    assert "Ceri's new task for Alpha work (link added when the task exists)" in old
    assert "Then its status becomes Closed." in old
    # the machine file keeps the token, so its digest does not depend on a link that does not exist yet
    assert LINK_CERI in kit.read("changes.json").replace('\\"', '"')


def test_one_line_per_story_and_per_old_item_with_the_rule_that_fired(tmp_path, capsys):
    kit = old_world(tmp_path, capsys)
    page = kit.read("rollover.md")
    stories = page.split("## Stories")[1].split("## Old items")[0]
    assert (
        "- sample-org/web #900: done (rule 6: closed on GitHub as completed). Old item: Old person one (https://app.clickup.com/t/task0201). New task: none."
        in stories
    )
    assert (
        "- sample-org/web #1: rolled-over-unchanged (rule 9: open, in both plans, with the same person)."
        in stories
    )
    assert "New task: Ceri's task in Alpha work." in stories
    assert "- sample-org/web #2: newly-planned (rule 11" in stories
    assert "Old item: no old item" in stories
    assert stories.count("\n- ") == len(kit.load("rollover.json")["stories"])
    items = page.split("## Old items")[1].split("## Changes")[0]
    assert items.count("The comment it would get:") == 3
    assert "r-03 close: Old parent" in items


# ---------------------------------------------------------------- the three digests
def machine_and_owner(kind):
    machine, owners = approvals.BINDS[kind]
    return machine, owners


def digest_of(kit, kind, override=None):
    machine, owners = machine_and_owner(kind)
    paths = {n: kit.path(n) for n in owners}
    paths.update(override or {})
    return approvals.digest(
        kind, state.read_state(kit.run_dir)["run"], kit.path(machine), paths
    )


def rich_world(tmp_path, capsys, **make_args):
    """A run with all three parts: creates, a rollover and a hand-made task that links a settled story."""
    hand = ctask(
        HAND,
        "A hand-made task",
        parent="task0200",
        text=f"See https://github.com/{WEB}/issues/900 for it.",
        status=CLOSED,
    )
    return old_world(tmp_path, capsys, hand_made=[hand], **make_args)


def test_each_digest_is_stored_and_equals_the_digest_over_the_files_as_they_are(
    tmp_path, capsys
):
    kit = rich_world(tmp_path, capsys)
    stored = kit.codes()
    assert set(stored) == {"push", "rollover", "handmade"}
    for kind, entry in stored.items():
        assert entry["code"] == entry["digest"][:12]
        assert entry["digest"] == digest_of(kit, kind)
    assert len({e["digest"] for e in stored.values()}) == 3


def test_a_change_to_preview_md_outside_its_block_changes_every_non_empty_digest(
    tmp_path, capsys
):
    kit = rich_world(tmp_path, capsys)
    before = {k: digest_of(kit, k) for k in ("push", "rollover", "handmade")}
    page = kit.read("preview.md")
    changed = page.replace("## Part 3", "One more sentence.\n\n## Part 3", 1)
    other = kit.tmp_path / "preview-changed.md"
    other.write_text(changed, encoding="utf-8")
    for kind in before:
        assert digest_of(kit, kind, {"preview.md": other}) != before[kind], kind
    # a change inside its block changes none
    block = page.replace("not usable yet", "not usable yet, still", 1)
    other.write_text(block, encoding="utf-8")
    for kind in before:
        assert digest_of(kit, kind, {"preview.md": other}) == before[kind], kind


def test_a_change_to_handmade_md_alone_changes_only_the_hand_made_digest(
    tmp_path, capsys
):
    kit = rich_world(tmp_path, capsys)
    before = {k: digest_of(kit, k) for k in ("push", "rollover", "handmade")}
    other = kit.tmp_path / "handmade-changed.md"
    other.write_text(
        kit.read("handmade.md").replace("## Other tasks", "More.\n\n## Other tasks", 1),
        encoding="utf-8",
    )
    after = {
        k: digest_of(kit, k, {"handmade.md": other} if k == "handmade" else None)
        for k in before
    }
    assert after["push"] == before["push"] and after["rollover"] == before["rollover"]
    assert after["handmade"] != before["handmade"]


def test_a_ruling_that_changes_only_the_rollover_files_changes_the_rollover_digest_and_the_others_through_preview_md(
    tmp_path, capsys
):
    # 905 is closed on GitHub with no reason: its old item is left open until the approver decides it
    kit = make(tmp_path, capsys, previous_key=EARLIER_KEY)
    tasks, github = previous_world(kit, a=(900, 905))
    github[web(905)] = github_ok(state_word="closed", reason=None)
    kit.live(tasks, github=github)
    kit.to_preview()
    assert "task0201" not in by_task(kit)  # left
    before = {k: digest_of(kit, k) for k in ("push", "rollover", "handmade")}
    held = {n: kit.path(n).read_bytes() for n in RUN_FILES}
    old_page = kit.tmp_path / "preview-before.md"
    old_page.write_bytes(held["preview.md"])
    row = "\t".join(
        ["at", "run", "decided", web(905), "cancelled", "quoted", "chat", "", "ceri"]
    )
    (kit.run.iteration_dir / "rulings.tsv").write_text(
        "\t".join(state.RULINGS_HEADER) + "\n" + row + "\n", encoding="utf-8"
    )
    kit.to_preview()
    now = {n: kit.path(n).read_bytes() for n in RUN_FILES}
    # the ruling changed the rollover files and part 2 of preview.md, and nothing else
    assert now["changes.json"] != held["changes.json"]
    assert (
        now["rollover.md"] != held["rollover.md"]
        and now["preview.md"] != held["preview.md"]
    )
    assert now["preview.json"] == held["preview.json"]
    assert (
        now["handmade.json"] == held["handmade.json"]
        and now["handmade.md"] == held["handmade.md"]
    )
    assert "sample-org/web #905: cancelled (decided by Ceri)." in kit.read(
        "changes.json"
    )
    after = {k: digest_of(kit, k) for k in before}
    assert after["rollover"] != before["rollover"]
    # the push digest moved only because preview.md did: with the old page it is what it was
    assert after["push"] != before["push"]
    assert digest_of(kit, "push", {"preview.md": old_page}) == before["push"]
    assert digest_of(kit, "handmade", {"preview.md": old_page}) == before["handmade"]


# ---------------------------------------------------------------- the codes: only in the block, none for an empty part
def test_the_codes_appear_only_inside_the_approval_lines_block(tmp_path, capsys):
    kit = rich_world(tmp_path, capsys)
    codes = [e["code"] for e in kit.codes().values()]
    assert len(codes) == 3
    for name, wanted in (
        ("preview.md", codes),
        ("rollover.md", [kit.codes()["rollover"]["code"]]),
        ("handmade.md", [kit.codes()["handmade"]["code"]]),
    ):
        text = kit.read(name)
        approvals.check_codes_only_in_block(text, codes)
        block = text[text.index(approvals.BLOCK_BEGIN) :]
        assert block.rstrip().endswith(approvals.BLOCK_END)
        assert all(f"{c} (not usable yet)" in block for c in wanted)
        assert not any(c in approvals.strip_block(text) for c in codes)
        assert "nothing here can be approved and nothing is written to ClickUp" in block
    # the machine files hold no code field and no approval line
    for name in ("preview.json", "changes.json", "handmade.json"):
        approvals.check_machine(kit.load(name))
    # nothing that changes per generation is in a file: neither a generation word nor a build time
    for name in RUN_FILES:
        assert "generation" not in kit.read(name).lower()


def test_a_part_with_no_row_has_code_null_and_no_line(tmp_path, capsys):
    kit = make(tmp_path, capsys)
    kit.to_preview()  # only creates: no old item, no hand-made task
    assert codes_of(kit)["push"] and codes_of(kit)["rollover"] is None
    assert codes_of(kit)["handmade"] is None
    assert kit.codes()["rollover"] is None and kit.codes()["handmade"] is None
    page = kit.read("preview.md")
    block = page[page.index(approvals.BLOCK_BEGIN) :]
    assert f"push: {codes_of(kit)['push']} (not usable yet)" in block
    assert (
        "rollover: nothing to approve" in block
        and "hand-made: nothing to approve" in block
    )
    assert "rollover: nothing to approve" in kit.read("rollover.md")
    assert "hand-made: nothing to approve" in kit.read("handmade.md")
    # no part at all: every code is null
    kit = make(tmp_path / "none", capsys)
    own_items(kit, all_five())
    ran(kit)
    assert kit.codes() == {"push": None, "rollover": None, "handmade": None}


def test_a_rebuild_with_nothing_new_is_byte_identical(tmp_path, capsys):
    kit = rich_world(tmp_path, capsys)
    first = written(kit)
    codes = kit.codes()
    assert kit.preview().code == 0
    assert written(kit) == first
    assert kit.codes() == codes
    # also after the verbs before it ran again on the same inputs
    kit.to_preview()
    assert written(kit) == first and kit.codes() == codes


# ---------------------------------------------------------------- findings and the push line
def test_an_unmapped_match_is_a_finding_and_no_push_line_is_offered(tmp_path, capsys):
    line = journal.recovery_line("sample", OWN_KEY, "task", "alpha", "ceri")
    kit = make(tmp_path, capsys, tasks=[ctask("task0401", "A copy by hand", text=line)])
    done = kit.to_preview()
    assert " creates=5 " in done.line and " findings=1 " in done.line
    assert "no_push=true" in done.line
    assert kit.codes()["push"] is None
    assert (
        len(kit.load("preview.json")["rows"]) == 5
    )  # the owner can still read what would be sent
    page = kit.read("preview.md")
    assert "No push line is offered while a finding in part 4 is open" in page
    part_4 = page.split("## Part 4")[1]
    assert "A task looks like" in part_4 and "task0401" in part_4
    assert "receipt_imports" in part_4 and "adopt" in part_4
    assert "push: no code, because a finding in part 4 is open" in page


def test_a_lost_create_is_listed_once_with_its_search_and_creates_nothing(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    item = kit.item(CERI)
    kit.own_journal(
        [
            intent(
                CERI,
                "1:p-02",
                OWN_KEY,
                recovery_line=item["fixed"]["recovery_line"],
                name=item["name"],
                list="9000103",
            )
        ]
    )
    done = kit.to_preview()
    assert " creates=4 " in done.line and "no_push=false" in done.line
    assert " findings=1 " in done.line
    assert CERI not in [r["item_key"] for r in kit.load("preview.json")["rows"]]
    part_4 = kit.read("preview.md").split("## Part 4")[1]
    assert "a create was sent and no answer was seen" in part_4
    assert "found 0 tasks with its recovery line" in part_4
    assert "at 20" not in part_4  # the time of the search is not printed
    assert kit.runner.fake.requests == []


def test_a_planned_issue_already_closed_on_github_is_noted_above_that_task_only(
    tmp_path, capsys
):
    kit = make(
        tmp_path,
        capsys,
        github={web(2): github_ok(state_word="closed", reason="completed")},
    )
    kit.to_preview()
    page = kit.read("preview.md")
    part_1 = page.split("## Part 1")[1].split("## Part 2")[0]
    assert "1 planned issue is already closed on GitHub" in part_1
    note = "Already closed on GitHub: sample-org/web#2."
    assert part_1.count(note) == 1
    before = part_1.index(note)
    assert part_1[before:].index("### Ceri:") < 400  # right above the task's rendering
    assert part_1.index("### Ceri:") > before
    # the rendering and the body are those of an item with no such issue: the finding is not in the text
    body = rows_by_key(kit.load("preview.json"))[json.dumps(CERI)]["body"]
    assert "Already closed" not in body["markdown_description"]
    assert "Already closed" not in kit.read("changes.json")
    assert "refresh the planning run" in part_1


def test_part_1_says_reassign_is_not_offered_in_this_version(tmp_path, capsys):
    kit = make(tmp_path, capsys)
    kit.to_preview()
    assert "Reassign is not offered in this version" in kit.read("preview.md")


# ---------------------------------------------------------------- a task made twice
def test_a_task_made_twice_is_a_close_duplicate_row_with_its_own_comment(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    events = [
        e
        for key, task_id in ((ALPHA, "task0301"),)
        for e in made(key, task_id, kit.item(key)["name"], kit.item(key)["issues"])
    ]
    events.append(
        ev("duplicate", ALPHA, "ruling:1", duplicate_id="task0402", quoted="adopt it")
    )
    kit.own_journal(events)
    kit.live(
        [
            ctask("task0301", kit.item(ALPHA)["name"]),
            ctask("task0402", "Alpha twin"),
        ]
    )
    done = kit.to_preview()
    assert " creates=4 unchanged=1 updates=0 changes=1 " in done.line
    (row,) = kit.load("changes.json")["rows"]
    assert (row["action"], row["kind"], row["task_id"]) == (
        "r-01",
        "close-duplicate",
        "task0402",
    )
    assert (row["item_key"], row["iteration_key"], row["new"]) == (
        ALPHA,
        OWN_KEY,
        {"status": "Closed"},
    )
    assert row["comment"]["text"] == "\n".join(
        [
            'This task was made twice; the work is tracked on <link of ["feature", "alpha"]>.',
            "Time logged on this task stays here.",
            f"{MARKER} close task0402",
        ]
    )
    page = kit.read("rollover.md")
    twice = page.split("## Tasks made twice")[1]
    assert "the work is tracked on https://app.clickup.com/t/task0301." in twice
    assert "It is never deleted." in twice
    assert codes_of(kit)["rollover"]


def test_an_old_item_closed_by_hand_gets_the_comment_only_and_no_status_line(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys, previous_key=EARLIER_KEY)
    tasks, github = previous_world(kit)
    tasks[2] = ctask("task0202", "Old person two", parent="task0200", status=CLOSED)
    kit.live(tasks, github=github)
    kit.to_preview()
    rows = by_task(kit)
    b = rows["task0202"]
    assert (b["kind"], b["new"]) == ("comment", {})
    assert b["comment"]["marker"] == f"{MARKER} comment task0202"
    assert (
        "Then its status becomes"
        not in kit.read("rollover.md").split("r-02")[1].split("- r-03")[0]
    )
    # a parent whose subtasks all read closed (one by hand, one by this run) still closes last
    assert rows["task0200"]["kind"] == "close"


def test_two_tasks_with_one_recovery_line_are_a_finding_with_the_ruling_to_give(
    tmp_path, capsys
):
    line = journal.recovery_line("sample", OWN_KEY, "task", "alpha", "ceri")
    kit = make(
        tmp_path,
        capsys,
        tasks=[
            ctask("task0301", "Twin one", text=line, date_created="1798000000000"),
            ctask("task0302", "Twin two", text=line, date_created="1798000100000"),
        ],
    )
    assert kit.derive().code == 0
    item = kit.item(CERI)
    kit.own_journal(
        [
            intent(
                CERI,
                "1:p-02",
                OWN_KEY,
                recovery_line=item["fixed"]["recovery_line"],
                name=item["name"],
                list="9000103",
            )
        ]
    )
    done = kit.to_preview()
    assert "no_push=true" in done.line and " findings=1 " in done.line
    assert kit.codes()["push"] is None
    part_4 = kit.read("preview.md").split("## Part 4")[1]
    assert (
        "Two or more tasks carry the recovery line of Ceri: iteration 4, Alpha work (2 issues)"
        in part_4
    )
    assert "Twin one" in part_4 and "Twin two" in part_4
    assert f"`adopt {json.dumps(CERI)} <task id>`" in part_4


# ---------------------------------------------------------------- hand-made tasks
def test_hand_made_offers_carry_their_full_comment_and_the_text_is_never_copied(
    tmp_path, capsys
):
    linked = ctask(
        HAND,
        "A hand-made task",
        text=f"See https://github.com/{WEB}/issues/900 for it.",
        assignees=[],
    )
    plain_task = ctask("task0298", "Left alone", assignees=[])
    kit = old_world(tmp_path, capsys, hand_made=[linked, plain_task])
    data = kit.load("handmade.json")
    (row,) = [r for r in data["handmade"] if r["task_id"] == HAND]
    assert row["related"] == "link" and row["issues"] == [web(900)]
    assert [(o["id"], o["action"]) for o in row["offers"]] == [
        ("h-01", "close"),
        ("h-02", "comment"),
    ]
    close = row["offers"][0]["comment"]
    assert close["text"] == "\n".join(
        [
            "sample-org/web #900: done (closed on GitHub).",
            "Time logged on this task stays here.",
            f"{MARKER} close {HAND}",
        ]
    )
    assert close["sha256"] == preview.sha(close["text"])
    assert close["marker"] == f"{MARKER} close {HAND}"
    assert row["offers"][1]["comment"]["marker"] == f"{MARKER} comment {HAND}"
    assert [o["task_id"] for o in data["others"]] == ["task0298"]
    page = kit.read("handmade.md")
    assert "h-01 close: the comment it would post:" in page
    assert (
        "sample-org/web #900: done" in page
        and "Stories it links: sample-org/web #900: done." in page
    )
    others = page.split("## Other tasks in these lists, left alone")[1]
    assert "- Left alone (https://app.clickup.com/t/task0298)" in others
    assert page.startswith("# Hand-made tasks visible to Ceri")
    # a task with no linked story gets the one sentence of design 9, for each of the two actions
    kit = rich_world(tmp_path / "rich", capsys)
    (row,) = [r for r in kit.load("handmade.json")["handmade"] if r["task_id"] == HAND]
    assert row["offers"][0]["comment"]["text"].startswith(
        "sample-org/web #900: done (closed on GitHub)."
    )


def test_a_hand_made_task_with_no_story_gets_the_two_sentences_of_design_9(
    tmp_path, capsys
):
    placeholder = ctask(HAND, "A placeholder", parent="task0200", status=CLOSED)
    kit = old_world(tmp_path, capsys, hand_made=[placeholder])
    (row,) = kit.load("handmade.json")["handmade"]
    texts_ = [o["comment"]["text"].split("\n")[0] for o in row["offers"]]
    assert texts_ == [
        "This task is closed as part of the review of Iteration 3, approved by Ceri.",
        "This task was reviewed with Iteration 3; nothing was changed on it.",
    ]


def test_changes_json_holds_no_hand_made_task_id_and_no_description(tmp_path, capsys):
    # carried note N3 of task 10: the rows of the real review never name a hand-made task
    kit = rich_world(tmp_path, capsys)
    changes = kit.read("changes.json")
    assert HAND not in changes and DESC not in changes
    assert HAND in kit.read(
        "handmade.json"
    )  # it is in the hand-made file, by id and name only
    assert "A hand-made task" not in changes
    assert [r["task_id"] for r in kit.load("changes.json")["rows"]] == [
        "task0201",
        "task0202",
        "task0200",
    ]


def test_no_file_holds_the_token_or_a_description(tmp_path, capsys):
    kit = rich_world(tmp_path, capsys)
    seen = 0
    for folder in (kit.run_dir, kit.run.state_root):
        for path in folder.rglob("*"):
            if path.is_file():
                text = path.read_text(encoding="utf-8", errors="replace")
                assert TOKEN not in text and DESC not in text, path
                seen += 1
    assert seen > 10
    assert kit.runner.fake.requests == []  # and no request at all was made
    assert not any(r["method"] != "GET" for r in kit.runner.fake.requests)


def test_a_texts_file_with_the_token_in_a_worker_sentence_is_refused_before_it_is_written(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    kit.fill(
        {
            json.dumps(RHEA): (
                f"This work carries {TOKEN} by mistake. It should never be written.",
                "- Every listed story is finished",
            )
        }
    )
    done = kit.preview()
    assert done.code != 0 and TOKEN not in done.out
    assert not kit.path("preview.json").exists()
    for path in kit.run_dir.rglob("*"):
        if path.is_file() and path.name != "texts.md":
            assert TOKEN not in path.read_text(encoding="utf-8", errors="replace")


# ---------------------------------------------------------------- the pieces
def test_a_preview_before_derive_is_a_state_invalid_stop(tmp_path, capsys):
    kit = make(tmp_path, capsys)
    done = kit.preview()
    assert done.line.startswith("ITERCLICK preview stop code=E-CLK-STATE-INVALID")
    assert done.code == 4 and done.block["stop"] == "E-CLK-STATE-INVALID"
    assert not kit.path("preview.md").exists() and not kit.path("run.lock").exists()


def test_the_story_lines_follow_the_wording_of_design_8():
    names = {"ceri": "Ceri", "rhea": "Rhea"}

    def row(word, rule=0, **extra):
        base = {
            "ref": "own/repo#7",
            "word": word,
            "rule": rule,
            "link": '<link of ["task", "a", "b"]>',
            "plan_person": "rhea",
            "how": None,
            "destination": None,
        }
        return {**base, **extra}

    def line(r):
        return preview.story_line(r, "Iteration 9", names, "Ceri")

    assert line(row("done", 6)) == "own/repo #7: done (closed on GitHub)."
    assert line(row("cancelled", 7)) == (
        "own/repo #7: cancelled (closed on GitHub as not planned)."
    )
    assert line(row("cancelled", 2)) == "own/repo #7: cancelled (decided by Ceri)."
    assert line(row("rolled-over-unchanged", 9)) == (
        'own/repo #7: continues in Iteration 9 on <link of ["task", "a", "b"]>.'
    )
    assert line(row("rolled-over-reassigned", 10)) == (
        'own/repo #7: continues in Iteration 9 with Rhea on <link of ["task", "a", "b"]>.'
    )
    assert line(row("dropped", 12)) == (
        "own/repo #7: still open on GitHub and not planned for Iteration 9."
    )
    moved = row("handled-elsewhere", 4, how="moved", destination="other/repo#7")
    assert line(moved) == "own/repo #7: moved to other/repo#7."
    assert line(row("handled-elsewhere", 5, how="duplicate")) == (
        "own/repo #7: closed on GitHub as a duplicate."
    )
    for word in ("newly-planned", "unclear", "unknown"):
        assert line(row(word)) is None


def test_fill_refuses_a_template_whose_markers_are_not_the_ones_it_is_given():
    assert preview.fill("a {{ONE}} b", {"ONE": "{{TWO}}"}) == "a {{TWO}} b"
    with pytest.raises(texts.TextError):
        preview.fill("a {{ONE}} {{TWO}}", {"ONE": "x"})
    with pytest.raises(texts.TextError):
        preview.fill("a {{ONE}}", {"ONE": "x", "TWO": "y"})
    assert preview.fill("{{A}} {{CODE_LINES}}", {"A": "x"}, later=("CODE_LINES",)) == (
        "x {{CODE_LINES}}"
    )
    assert (
        preview.with_codes("x {{CODE_LINES}} {{CODE_LINES}}", "ok")
        == "x {{CODE_LINES}} ok"
    )


def test_the_five_templates_hold_exactly_the_markers_the_module_fills():
    base = state.SKILL_BASE / "templates" / "build"
    found = {
        n: set(preview._MARKER.findall((base / n).read_text("utf-8")))
        for n in (
            "preview.md",
            "rollover.md",
            "handmade.md",
            "close-comment.md",
            "parent-close-comment.md",
        )
    }
    assert found["preview.md"] == {
        "ITERATION",
        "RUN",
        "PREMISES",
        "CREATES",
        "ROLLOVER",
        "HANDMADE",
        "FINDINGS",
        "CODE_LINES",
    }
    assert found["rollover.md"] == {
        "ITERATION",
        "RUN",
        "STORIES",
        "OLD_ITEMS",
        "CHANGES",
        "DUPLICATES",
        "CODE_LINES",
    }
    assert found["handmade.md"] == {
        "WRITER",
        "RUN",
        "LISTS",
        "RELATED",
        "OTHERS",
        "CODE_LINES",
    }
    assert found["close-comment.md"] == {"STORY_LINES", "MARKER"}
    assert found["parent-close-comment.md"] == {
        "ITERATION",
        "TASKS_CLOSED",
        "CONTINUES",
        "MARKER",
    }
    for name in (
        found
    ):  # a class B file has no Status line, and each owner file has its one block
        text = (base / name).read_text("utf-8")
        assert not text.startswith("Status:")
        assert text.count(approvals.BLOCK_BEGIN) == text.count(approvals.BLOCK_END)
        assert text.count(approvals.BLOCK_BEGIN) == (
            1 if "CODE_LINES" in found[name] else 0
        )


def test_the_pending_reads_are_the_unverified_rows_of_the_data_file_and_shrink():
    iterclick = load_iterclick()
    rows = json.loads(
        (state.SKILL_BASE / "data" / "api-surface.json").read_text("utf-8")
    )["rows"]
    pending = iterclick.pending_reads(rows)
    assert [(p["verb"], p["row"]) for p in pending] == [
        ("intake", "get_list"),
        ("import", "get_task"),
        ("read", "get_task"),
        ("derive", "get_task"),
        ("status", "get_task"),
    ]
    assert {p["method"] for p in pending} == {"GET"}
    # a row recorded live is no longer pending, and a write row is never listed
    changed = [dict(r, status="verified") if r["id"] == "get_task" else r for r in rows]
    assert [p["row"] for p in iterclick.pending_reads(changed)] == ["get_list"]
    assert all(not r["write"] for r in rows if r["id"] in {p["row"] for p in pending})
