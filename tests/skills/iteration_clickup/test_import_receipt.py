"""The receipt and previous-handoff readers of ``lib/inputs.py`` and ``import_receipt`` of ``lib/journal.py`` (design 7 and 8).

Every case works in ``tmp_path``. ``read_task`` is a fake that answers from the receipt it is given; nothing sends a
request and nothing reads the real home folder, a real state folder or a real receipt. The receipts and handoff folders
under ``fixtures/receipts`` and ``fixtures/handoff`` have the layout of the hand-made Iteration 3 and 4 files, with made-up
ids, names and numbers.
"""

import hashlib
import json
import re
import shutil
from pathlib import Path

import pytest

from . import planrun
from .idrules import problems, string_problems
from .journal_kit import (
    EARLIER,
    KEY,
    RUN,
    install_clock,
    iteration_dir,
    journal,
    make_root,
    state,
)
from .loader import FIXTURES, load_lib

inputs = load_lib("inputs")

RECEIPTS = FIXTURES / "receipts"
HANDOFF = FIXTURES / "handoff"
THREE = RECEIPTS / "iteration3-shape.json"
FOUR = RECEIPTS / "iteration4-shape.json"
WEB = "sample-org/web"
UNMATCHED = "E-CLK-IMPORT-UNMATCHED"

# the planning config's names and the team file's aliases, with each person's made-up ClickUp user id
PEOPLE = {
    "ceri": {"names": ["Ceri", "Ceri Dunmore"], "clickup_user_id": 9000201},
    "rhea": {"names": ["Rhea", "Rhea Marsh"], "clickup_user_id": 9000202},
    "wren": {"names": ["Wren"], "clickup_user_id": 9000203},
    "omar": {"names": ["Omar", "Omar Tolliver", "omar-ib"], "clickup_user_id": 9000204},
}
LEFT_USER = 9000299  # a ClickUp user who is in no team file (the person who left, and any stranger)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)


@pytest.fixture(scope="module")
def plan(tmp_path_factory):
    """The projection of a made-up planning run with 5 features, 12 tasks and 129 stories."""
    run = planrun.build_iteration4_shaped(tmp_path_factory.mktemp("plan") / "run")
    return inputs.plan_projection(run, planrun.ITERATION["id"])


class Live:
    """The ``read_task`` callable: serves each receipt item as a live task and records every id asked."""

    def __init__(self, receipt, answers=None):
        self.entries = {e["clickup_id"]: e for e in receipt["entries"]}
        self.answers = answers or {}
        self.calls = []

    @staticmethod
    def user(name):
        want = " ".join(name.split()).casefold()
        for person in PEOPLE.values():
            if want in {n.casefold() for n in person["names"]}:
                return person["clickup_user_id"]
        return LEFT_USER

    def __call__(self, task_id):
        self.calls.append(task_id)
        answer = self.answers.get(task_id)
        if isinstance(answer, str):
            return answer
        entry = self.entries[task_id]
        task = {
            "id": task_id,
            "name": entry["name"],
            "markdown_description": f"The text of {task_id}.",
            "assignees": [{"id": self.user(n)} for n in entry["assignees"]],
            "parent": entry["parent"],
            "url": entry["url"],
            "due_date": "1798000000000",
        }
        return {**task, **(answer or {})}


def load(path, default_repo=None):
    return inputs.read_receipt(path, default_repo)


def edited(tmp_path, source, change, default_repo=None):
    """A copy of a receipt fixture changed by ``change(data)``, read through ``read_receipt``."""
    data = json.loads(Path(source).read_text(encoding="utf-8"))
    change(data)
    path = tmp_path / "edited-receipt.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return load(path, default_repo)


def importing(folder, receipt, live=None, plan=None, bare=(), people=PEOPLE):
    return journal.import_receipt(
        folder,
        receipt,
        RUN,
        people,
        live if live is not None else Live(receipt),
        plan=plan,
        bare_files=bare,
    )


def stored(folder):
    return (folder / "journal.jsonl").read_bytes()


def by_id(folder):
    return {i["clickup_id"]: i for i in journal.rebuild(folder)["items"]}


# ---------------------------------------------------------------- reading the two receipt shapes
def test_the_iteration_4_shaped_receipt_has_17_items_5_features_12_tasks_and_129_issues():
    receipt = load(FOUR)
    kinds = [e["type"] for e in receipt["entries"]]
    assert (len(kinds), kinds.count("story"), kinds.count("subtask")) == (17, 5, 12)
    features = [e for e in receipt["entries"] if e["type"] == "story"]
    assert all(e["parent"] is None and e["issues"] == [] for e in features)
    tasks = [e for e in receipt["entries"] if e["type"] == "subtask"]
    assert all(len(e["assignees"]) == 1 and e["parent"] for e in tasks)
    issues = [i for e in tasks for i in e["issues"]]
    assert len(issues) == 129 and not any(i["bare"] for i in issues)
    assert {i["repo_source"] for i in issues} == {"receipt"}
    assert receipt["sha256"] == hashlib.sha256(FOUR.read_bytes()).hexdigest()
    assert (receipt["list_id"], receipt["status"]) == ("list0001", "to do")
    assert receipt["entries"][0]["raw"] == json.loads(FOUR.read_text())["created"][0]


def test_the_iteration_3_shaped_receipt_has_one_parent_and_two_tasks_with_bare_numbers():
    receipt = load(THREE)
    parent, wes, omar = receipt["entries"]
    assert (parent["type"], parent["assignees"], parent["issues"]) == ("story", [], [])
    assert "issues" not in parent["raw"] and parent["parent"] is None
    assert [e["parent"] for e in (wes, omar)] == ["task0301", "task0301"]
    assert all(
        "parent_clickup_id" in e["raw"] and "parent" not in e["raw"]
        for e in (wes, omar)
    )
    assert (len(wes["issues"]), len(omar["issues"])) == (12, 2)
    assert all(
        i["bare"] and i["ref"] is None and i["repo_source"] is None
        for i in wes["issues"]
    )


def test_a_bare_number_takes_default_repo_provisionally_and_a_full_reference_never_does():
    bare = load(THREE, WEB)["entries"][1]["issues"]
    assert bare[-1] == {
        "number": 552,
        "repo": WEB,
        "ref": f"{WEB}#552",
        "bare": True,
        "repo_source": "default-repo",
    }
    full = load(FOUR, "other-org/other")["entries"][1]["issues"]
    assert {i["repo"] for i in full} == {WEB} and not any(i["bare"] for i in full)


@pytest.mark.parametrize(
    "why, change",
    [
        ("no list of created items", lambda d: d.pop("created")),
        ("a list that is a number", lambda d: d.update(created=7)),
        ("an item that is not an object", lambda d: d["created"].append("text")),
        ("an item with no id", lambda d: d["created"][0].pop("clickup_id")),
        ("an item of an unknown type", lambda d: d["created"][0].update(type="epic")),
        (
            "a parent that is the item itself",
            lambda d: d["created"][1].update(parent_clickup_id="task0302"),
        ),
        ("one id twice", lambda d: d["created"].append(dict(d["created"][1]))),
        (
            "assignees that are not names",
            lambda d: d["created"][1].update(assignees=[7]),
        ),
        (
            "an issue of an unknown form",
            lambda d: d["created"][1]["issues"].append("not an issue"),
        ),
        ("a boolean issue", lambda d: d["created"][1]["issues"].append(True)),
        ("issues that are not a list", lambda d: d["created"][1].update(issues="x")),
    ],
)
def test_a_receipt_of_a_shape_this_skill_does_not_know_is_refused(
    tmp_path, why, change
):
    with pytest.raises(inputs.InputError) as caught:
        edited(tmp_path, THREE, change)
    assert (caught.value.code, caught.value.exit_code) == ("E-CLK-STATE-INVALID", 4), (
        why
    )


def test_a_receipt_that_is_not_json_or_not_there_is_refused(tmp_path):
    (tmp_path / "bad.json").write_text("{not json", encoding="utf-8")
    for path in (tmp_path / "bad.json", tmp_path / "absent.json"):
        with pytest.raises(inputs.InputError) as caught:
            load(path)
        assert caught.value.code == "E-CLK-STATE-INVALID"
    with pytest.raises(ValueError):
        load(THREE, "no-slash")


# ---------------------------------------------------------------- the previous handoff
def test_the_adapter_returns_one_row_per_story_file_and_warns_about_the_ones_stories_json_omits():
    found = inputs.previous_projection(HANDOFF / "iteration-3")
    files = sorted(p.name for p in (HANDOFF / "iteration-3" / "stories").iterdir())
    assert len(files) == 21 and len(found["stories"]) == 21
    assert sorted(s["file"] for s in found["stories"]) == files
    omitted = {s["file"] for s in found["stories"] if not s["in_stories_json"]}
    assert omitted == {"611.md", "tools-552.md", "docs-26.md", "ops-3.md", "ops-5.md"}
    for name in omitted:
        assert any(
            f"stories.json omits the story file {name}" in w for w in found["warnings"]
        )
    assert all(s["warning"] for s in found["stories"] if not s["in_stories_json"])
    assert not any(s["warning"] for s in found["stories"] if s["in_stories_json"])
    assert found["bare_files"] == sorted(
        int(re.match(r"[0-9]+", f).group())
        for f in files
        if re.fullmatch(r"[0-9]+\.md", f)
    )
    assert 552 in found["bare_files"] and 611 in found["bare_files"]


def test_a_prefixed_file_takes_its_repository_from_its_own_lines_only_when_the_prefix_agrees():
    stories = {
        s["file"]: s
        for s in inputs.previous_projection(HANDOFF / "iteration-3")["stories"]
    }
    assert (stories["tools-552.md"]["ref"], stories["tools-552.md"]["repo_source"]) == (
        "sample-org/tools#552",
        "story-file",
    )
    assert stories["docs-26.md"]["ref"] == "sample-org/docs#26"
    assert stories["ops-3.md"]["ref"] == "sample-org/ops#3"
    other = stories["ops-5.md"]  # its header names another repository than its prefix
    assert (other["ref"], other["repo"]) == (None, None)
    assert "does not say which repository" in other["warning"]


def test_a_bare_story_has_no_repository_until_an_import_gave_it_one():
    stories = {
        s["file"]: s
        for s in inputs.previous_projection(HANDOFF / "iteration-3")["stories"]
    }
    bare = stories["552.md"]
    assert (bare["ref"], bare["repo"], bare["repo_source"]) == (None, None, None)
    assert bare["owner"] == "Wes" and bare["number"] == 552 and bare["story_id"]
    assert bare["clickup_id"] is None and bare["item_key"] is None


def test_a_row_with_a_file_key_names_its_file_and_a_row_without_one_is_joined_by_the_listing():
    found = inputs.previous_projection(HANDOFF / "iteration-4")
    rows = {s["file"]: s for s in found["stories"]}
    assert len(found["stories"]) == 7
    assert (
        rows["tools-552.md"]["ref"] == "sample-org/tools#552"
        and rows["tools-552.md"]["repo_source"] == "handoff"
    )
    assert rows["552.md"]["ref"] == f"{WEB}#552"
    assert rows["1.md"]["owner"] == "Rhea" and rows["1.md"]["in_stories_json"]
    assert (
        rows["docs-26.md"]["in_stories_json"] is False
        and rows["docs-26.md"]["ref"] == "sample-org/docs#26"
    )
    assert any("docs-26.md" in w for w in found["warnings"])


def test_no_file_name_is_built_from_a_guess(tmp_path, monkeypatch):
    folder = tmp_path / "handoff"
    shutil.copytree(HANDOFF / "iteration-3", folder)
    rows = json.loads((folder / "stories.json").read_text())
    rows.append(
        {
            "story_id": "E9-F9-S9",
            "issue": 998,
            "owner": "Ceri",
            "title": "no file for this one",
        }
    )
    rows.append(
        {
            "story_id": "E9-F9-S8",
            "issue": 999,
            "owner": "Ceri",
            "title": "a file that is gone",
            "file": "999-gone.md",
        }
    )
    (folder / "stories.json").write_text(json.dumps(rows))
    listing = {p.name for p in (folder / "stories").iterdir()}
    opened = []
    real = Path.read_text

    def spy(self, *args, **kwargs):
        opened.append(self)
        return real(self, *args, **kwargs)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "read_text", spy)
        found = inputs.previous_projection(folder)
    by_number = {s["number"]: s for s in found["stories"] if s["in_stories_json"]}
    assert (
        by_number[998]["file"] is None and "no story file" in by_number[998]["warning"]
    )
    assert (
        by_number[999]["file"] == "999-gone.md"
        and "not in the stories folder" in by_number[999]["warning"]
    )
    assert {p.name for p in opened if p.parent.name == "stories"} <= listing
    assert len(found["stories"]) == 23  # 21 files and the two rows without a file


@pytest.mark.parametrize(
    "why, content, code",
    [
        ("not JSON", "{no", "E-CLK-PLAN-SHAPE"),
        ("not a list", "{}", "E-CLK-PLAN-SHAPE"),
        ("a row with no number", '[{"title": "x"}]', "E-CLK-PLAN-SHAPE"),
        ("a bad repository", '[{"issue": 4, "repo": "bad"}]', "E-CLK-PLAN-SHAPE"),
        ("a file that is not a name", '[{"issue": 4, "file": 5}]', "E-CLK-PLAN-SHAPE"),
    ],
)
def test_a_handoff_whose_stories_json_has_another_shape_is_refused(
    tmp_path, why, content, code
):
    (tmp_path / "stories").mkdir()
    (tmp_path / "stories.json").write_text(content)
    with pytest.raises(inputs.InputError) as caught:
        inputs.previous_projection(tmp_path)
    assert caught.value.code == code, why


def test_a_missing_handoff_folder_is_previous_missing_and_a_missing_stories_json_is_a_shape_refusal(
    tmp_path,
):
    with pytest.raises(inputs.InputError) as caught:
        inputs.previous_projection(tmp_path / "absent")
    assert caught.value.code == "E-CLK-PREVIOUS-MISSING"
    (tmp_path / "empty").mkdir()
    with pytest.raises(inputs.InputError) as caught:
        inputs.previous_projection(tmp_path / "empty")
    assert caught.value.code == "E-CLK-PLAN-SHAPE"


# ---------------------------------------------------------------- the run's own iteration
def test_the_iteration_4_receipt_imports_as_the_runs_own_iteration_with_every_task_matched_by_issue_set(
    tmp_path, plan
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    live = Live(receipt)
    done = importing(folder, receipt, live, plan=plan)
    assert (done["imported"], done["skipped"], done["recorded"]) == (17, 0, True)
    assert done["action"] == "import:" + receipt["sha256"][:12]
    mapping = journal.rebuild(folder)
    assert (mapping["origin"], mapping["list"]["id"]) == ("imported", "list0001")
    assert mapping["imported_from"] == {"path": str(FOUR), "sha256": receipt["sha256"]}
    items = {i["clickup_id"]: i for i in mapping["items"]}
    kinds = sorted(i["kind"] for i in items.values())
    assert kinds == ["feature"] * 5 + ["task"] * 12
    planned = {t["id"]: t for t in plan["tasks"]}
    keys = {tuple(i["item_key"]) for i in items.values() if i["kind"] == "task"}
    assert keys == {("task", t["feature"], t["person"]) for t in planned.values()}
    for item in items.values():
        assert item["state"] == "verified" and item["last_action"] == done["action"]
        assert (item["sent_sha256"], item["recovery_line"]) == (None, None)
        assert re.fullmatch("[0-9a-f]{64}", item["live_name_sha256"])
        assert re.fullmatch("[0-9a-f]{64}", item["live_desc_sha256"])
        if item["kind"] == "task":
            task = planned[f"{item['item_key'][1]}-{item['item_key'][2]}"]
            assert (
                item["issues"] == task["stories"]
                and item["person_id"] == task["person"]
            )
            assert item["parent_key"] == ["feature", task["feature"]]
            assert items[item["parent_clickup_id"]]["item_key"] == [
                "feature",
                task["feature"],
            ]
            assert item["assignee_ids"] == [PEOPLE[task["person"]]["clickup_user_id"]]
            assert item["due_ms"] == 1798000000000
        else:
            assert (item["issues"], item["person_id"], item["parent_key"]) == (
                [],
                None,
                None,
            )
    assert sum(len(i["issues"]) for i in items.values()) == 129
    assert len(mapping["issue_index"]) == 129
    assert live.calls == [
        e["clickup_id"] for e in receipt["entries"]
    ]  # one read each, and nothing else


def test_names_are_never_compared_so_first_names_in_item_names_change_nothing(
    tmp_path, plan
):
    receipt = load(FOUR)
    assert any(
        "Rhea" in e["name"] for e in receipt["entries"]
    )  # the names hold first names on purpose

    def rename(data):
        for n, item in enumerate(data["created"]):
            item["name"] = f"Some other name {n}"

    renamed = edited(tmp_path, FOUR, rename)
    folder = iteration_dir(make_root(tmp_path))
    assert importing(folder, renamed, plan=plan)["imported"] == 17
    assert {
        i["item_key"][2] for i in by_id(folder).values() if i["kind"] == "task"
    } == {"ceri", "rhea", "wren"}


def test_the_imported_event_carries_the_receipts_hash_and_its_own_entry(tmp_path, plan):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    importing(folder, receipt, plan=plan)
    events = journal.events(folder)
    assert [e["ev"] for e in events] == ["imported"] * 17
    assert {e["receipt_sha256"] for e in events} == {receipt["sha256"]}
    assert {e["action"] for e in events} == {"import:" + receipt["sha256"][:12]}
    assert [e["entry"] for e in events] == [e["raw"] for e in receipt["entries"]]
    assert all(e["live"] == "ok" and e["receipt_path"] == str(FOUR) for e in events)
    assert not any("repo_sources" in e or "unresolved_issues" in e for e in events)


def mutate_task(index, change):
    """Change the ``index``-th subtask of the Iteration 4 receipt."""

    def apply(data):
        change([e for e in data["created"] if e["type"] == "subtask"][index], data)

    return apply


@pytest.mark.parametrize(
    "why, change",
    [
        (
            "an issue set that matches nothing",
            mutate_task(2, lambda e, d: e["issues"].__setitem__(0, f"{WEB}#999")),
        ),
        (
            "one issue more than the planned task",
            mutate_task(2, lambda e, d: e["issues"].append(f"{WEB}#999")),
        ),
        (
            "one issue fewer than the planned task",
            mutate_task(2, lambda e, d: e["issues"].pop()),
        ),
        ("no issue at all", mutate_task(2, lambda e, d: e.update(issues=[]))),
        (
            "the person of another planned task",
            mutate_task(0, lambda e, d: e.update(assignees=["Wren"])),
        ),
        (
            "a person who is in no team file",
            mutate_task(0, lambda e, d: e.update(assignees=["Zed Stranger"])),
        ),
        (
            "a second person who is in no team file",
            mutate_task(0, lambda e, d: e["assignees"].append("Zed Stranger")),
        ),
        (
            "a bare number with no repository",
            mutate_task(1, lambda e, d: e["issues"].__setitem__(1, 18)),
        ),
        (
            "a twin of a task",
            mutate_task(
                3,
                lambda e, d: d["created"].append(
                    dict(e, clickup_id="task0499", name="A twin")
                ),
            ),
        ),
        (
            "a task under a feature of another planned feature",
            mutate_task(
                0,
                lambda e, d: e.update(
                    parent=[x for x in d["created"] if x["type"] == "story"][1][
                        "clickup_id"
                    ]
                ),
            ),
        ),
        (
            "a feature with no task items",
            lambda d: d["created"].append(
                {
                    "clickup_id": "task0498",
                    "name": "A lone feature",
                    "type": "story",
                    "parent": None,
                    "assignees": [],
                    "issues": [],
                }
            ),
        ),
        (
            "a second feature item for one planned feature",
            mutate_task(
                0,
                lambda e, d: (
                    d["created"].append(
                        dict(
                            d["created"][0],
                            clickup_id="task0497",
                            name="Another feature item",
                        )
                    ),
                    e.update(parent="task0497"),
                ),
            ),
        ),
    ],
)
def test_an_item_that_matches_nothing_gives_import_unmatched_and_writes_nothing(
    tmp_path, plan, why, change
):
    receipt = edited(tmp_path, FOUR, change)
    folder = iteration_dir(make_root(tmp_path))
    with pytest.raises(state.StateError) as caught:
        importing(folder, receipt, plan=plan)
    assert (caught.value.code, caught.value.exit_code, caught.value.iteration) == (
        UNMATCHED,
        4,
        KEY,
    ), why
    assert caught.value.detail["problems"]
    assert (
        not (folder / "journal.jsonl").exists()
        and not (folder / "mapping.json").exists()
    )


def test_a_person_whose_live_task_is_not_assigned_to_them_fails_the_own_iteration(
    tmp_path, plan
):
    receipt = load(FOUR)
    other = {"assignees": [{"id": LEFT_USER}]}
    folder = iteration_dir(make_root(tmp_path))
    with pytest.raises(state.StateError) as caught:
        importing(folder, receipt, Live(receipt, {"task0402": other}), plan=plan)
    assert caught.value.code == UNMATCHED and not (folder / "journal.jsonl").exists()


def test_the_unmatched_message_names_the_items_that_match_nothing(tmp_path, plan):
    receipt = edited(tmp_path, FOUR, mutate_task(2, lambda e, d: e.update(issues=[])))
    victim = [e for e in receipt["entries"] if e["type"] == "subtask"][2]["clickup_id"]
    with pytest.raises(state.StateError) as caught:
        importing(iteration_dir(make_root(tmp_path)), receipt, plan=plan)
    assert victim in caught.value.message


# ---------------------------------------------------------------- an earlier iteration
def test_the_same_receipt_as_an_earlier_iteration_imports_as_legacy_items_keyed_by_id(
    tmp_path,
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    assert importing(folder, receipt)["imported"] == 17
    items = by_id(folder)
    assert len(items) == 17
    for entry in receipt["entries"]:
        item = items[entry["clickup_id"]]
        parent = entry["type"] == "story"
        assert item["item_key"] == ["legacy", entry["clickup_id"]]
        assert item["kind"] == ("legacy-parent" if parent else "legacy-task")
        assert item["parent_key"] == (None if parent else ["legacy", entry["parent"]])
        assert item["parent_clickup_id"] == entry["parent"]
        assert item["issues"] == [i["ref"] for i in entry["issues"]]
        assert item["state"] == "verified" and (
            item["sent_sha256"],
            item["recovery_line"],
        ) == (None, None)
    assert {i["person_id"] for i in items.values() if i["kind"] == "legacy-task"} == {
        "ceri",
        "rhea",
        "wren",
    }
    assert sum(len(i["issues"]) for i in items.values()) == 129


def test_an_earlier_iteration_needs_no_plan_so_an_unmatched_looking_receipt_still_imports(
    tmp_path,
):
    receipt = edited(
        tmp_path, FOUR, mutate_task(2, lambda e, d: e.update(issues=[f"{WEB}#998"]))
    )
    assert (
        importing(iteration_dir(make_root(tmp_path), EARLIER), receipt)["imported"]
        == 17
    )


def test_a_person_who_left_keeps_a_null_person_id_and_the_name_in_the_imported_event(
    tmp_path,
):
    receipt = load(THREE, WEB)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(
        folder,
        receipt,
        bare=inputs.previous_projection(HANDOFF / "iteration-3")["bare_files"],
    )
    items = by_id(folder)
    left, alias = items["task0302"], items["task0303"]
    assert left["person_id"] is None and left["assignee_ids"] == [LEFT_USER]
    assert alias["person_id"] == "omar"  # "Omar Tolliver" is an alias of the person
    event = next(e for e in journal.events(folder) if e["clickup_id"] == "task0302")
    assert event["entry"]["assignees"] == ["Wes Harlan"]


def test_a_person_who_left_fails_the_import_of_the_runs_own_iteration(tmp_path, plan):
    receipt = edited(
        tmp_path, FOUR, mutate_task(0, lambda e, d: e.update(assignees=["Wes Harlan"]))
    )
    with pytest.raises(state.StateError) as caught:
        importing(iteration_dir(make_root(tmp_path)), receipt, plan=plan)
    assert caught.value.code == UNMATCHED


def test_a_matched_name_whose_live_task_does_not_hold_that_user_gets_no_person_for_an_earlier_iteration(
    tmp_path,
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(
        folder, receipt, Live(receipt, {"task0402": {"assignees": [{"id": LEFT_USER}]}})
    )
    items = by_id(folder)
    assert (
        items["task0402"]["person_id"] is None
        and items["task0403"]["person_id"] == "ceri"
    )
    assert items["task0402"]["assignee_ids"] == [LEFT_USER]


# ---------------------------------------------------------------- bare issue numbers
def test_a_bare_number_becomes_default_repo_hash_number_and_never_another_repository(
    tmp_path,
):
    receipt = load(THREE, WEB)
    handoff = inputs.previous_projection(HANDOFF / "iteration-3")
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(folder, receipt, bare=handoff["bare_files"])
    items = by_id(folder)
    wes, omar, parent = items["task0302"], items["task0303"], items["task0301"]
    assert wes["issues"] == [
        f"{WEB}#{n}"
        for n in (301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 552)
    ]
    assert omar["issues"] == [f"{WEB}#321", f"{WEB}#322"]
    assert wes["repo_sources"] == {ref: "default-repo" for ref in wes["issues"]}
    assert "unresolved_issues" not in wes and parent["issues"] == []
    assert (parent["kind"], wes["kind"]) == ("legacy-parent", "legacy-task")
    assert not any("tools" in ref for i in items.values() for ref in i["issues"])
    # the previous handoff of that iteration now joins its two 552 files to two different repositories
    rows = {
        s["file"]: s
        for s in inputs.previous_projection(
            HANDOFF / "iteration-3", journal.rebuild(folder)
        )["stories"]
    }
    assert (
        rows["552.md"]["ref"] == f"{WEB}#552"
        and rows["552.md"]["repo_source"] == "default-repo"
    )
    assert (rows["552.md"]["clickup_id"], rows["552.md"]["item_key"]) == (
        "task0302",
        ["legacy", "task0302"],
    )
    assert (
        rows["tools-552.md"]["ref"] == "sample-org/tools#552"
        and rows["tools-552.md"]["clickup_id"] is None
    )
    assert rows["301.md"]["ref"] == f"{WEB}#301" and rows["301.md"]["owner"] == "Wes"
    assert (
        rows["701.md"]["ref"] is None
    )  # no item holds that number: nothing resolves it
    assert (
        rows["322.md"]["clickup_id"] == "task0303"
        and rows["322.md"]["person_id"] == "omar"
    )


def test_without_default_repo_a_bare_number_stays_unknown_and_is_in_no_repository(
    tmp_path,
):
    receipt = load(THREE)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(
        folder,
        receipt,
        bare=inputs.previous_projection(HANDOFF / "iteration-3")["bare_files"],
    )
    items = by_id(folder)
    assert items["task0302"]["issues"] == [] and items["task0303"]["issues"] == []
    assert items["task0302"]["unresolved_issues"] == [
        301,
        302,
        303,
        304,
        305,
        306,
        307,
        308,
        309,
        310,
        311,
        552,
    ]
    assert "repo_sources" not in items["task0302"]
    rows = inputs.previous_projection(HANDOFF / "iteration-3", journal.rebuild(folder))[
        "stories"
    ]
    bare = next(s for s in rows if s["file"] == "552.md")
    assert (bare["ref"], bare["clickup_id"]) == (None, None)


def test_default_repo_needs_an_unprefixed_story_file_of_that_number_in_the_handoff(
    tmp_path,
):
    receipt = load(THREE, WEB)
    handoff = inputs.previous_projection(HANDOFF / "iteration-3")
    without = [n for n in handoff["bare_files"] if n != 552]
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(folder, receipt, bare=without)
    wes = by_id(folder)["task0302"]
    assert f"{WEB}#552" not in wes["issues"] and len(wes["issues"]) == 11
    assert wes["unresolved_issues"] == [552] and f"{WEB}#552" not in wes["repo_sources"]


def test_a_bare_number_of_the_runs_own_iteration_with_no_repository_is_unmatched(
    tmp_path, plan
):
    receipt = edited(
        tmp_path, FOUR, mutate_task(1, lambda e, d: e["issues"].__setitem__(1, 18))
    )
    with pytest.raises(state.StateError) as caught:
        importing(iteration_dir(make_root(tmp_path)), receipt, plan=plan)
    assert caught.value.code == UNMATCHED


def test_a_bare_number_matches_a_planned_story_through_default_repo_and_its_bare_file(
    tmp_path, plan
):
    receipt = edited(
        tmp_path, FOUR, mutate_task(1, lambda e, d: e["issues"].__setitem__(1, 18)), WEB
    )
    folder = iteration_dir(make_root(tmp_path))
    with pytest.raises(
        state.StateError
    ):  # no unprefixed file of 18 in the handoff: still unknown
        importing(folder, receipt, plan=plan, bare=[1, 17])
    importing(folder, receipt, plan=plan, bare=[18])
    item = next(
        i
        for i in by_id(folder).values()
        if i["kind"] == "task"
        and i["item_key"][2] == "ceri"
        and i["item_key"][1] == "coordinators"
    )
    assert item["repo_sources"] == {f"{WEB}#18": "default-repo"}


# ---------------------------------------------------------------- repeating an import
def test_an_unchanged_receipt_is_not_imported_twice(tmp_path, plan):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    importing(folder, receipt, plan=plan)
    before, mapping = stored(folder), (folder / "mapping.json").read_bytes()
    live = Live(receipt)
    again = importing(folder, receipt, live, plan=plan)
    assert (again["imported"], again["skipped"], again["recorded"]) == (0, 17, True)
    assert live.calls == []  # nothing was read either
    assert (
        stored(folder) == before and (folder / "mapping.json").read_bytes() == mapping
    )


def test_a_receipt_with_new_content_is_a_new_import(tmp_path):
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    importing(folder, load(FOUR))
    renamed = edited(
        tmp_path, FOUR, lambda d: d["created"][0].update(name="A new name")
    )
    assert renamed["sha256"] != load(FOUR)["sha256"]
    assert importing(folder, renamed)["imported"] == 17
    assert len(journal.events(folder)) == 34


def test_a_half_imported_receipt_finishes_without_repeating_events(
    tmp_path, plan, monkeypatch
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    real, count = journal.append, {"n": 0}

    def crashing(target, event):
        count["n"] += 1
        if count["n"] == 8:
            raise RuntimeError("the host stopped")
        return real(target, event)

    monkeypatch.setattr(journal, "append", crashing)
    with pytest.raises(RuntimeError):
        importing(folder, receipt, plan=plan)
    monkeypatch.setattr(journal, "append", real)
    first = [e["clickup_id"] for e in journal.events(folder)]
    assert (
        len(first) == 7
    )  # not every listed id has its event yet, so the import is not recorded
    done = importing(folder, receipt, plan=plan)
    assert (done["imported"], done["skipped"], done["recorded"]) == (10, 7, True)
    ids = [e["clickup_id"] for e in journal.events(folder)]
    assert ids[:7] == first and sorted(ids) == sorted(
        {e["clickup_id"] for e in receipt["entries"]}
    )
    assert len(ids) == 17
    written = (folder / "mapping.json").read_bytes()
    journal.rebuild(folder)
    assert (folder / "mapping.json").read_bytes() == written


def test_a_crash_between_an_imported_event_and_its_missing_event_leaves_one_event_to_write(
    tmp_path, plan, monkeypatch
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    answers = {"task0403": "not_found"}
    real, count = journal.append, {"n": 0}

    def crashing(target, event):
        count["n"] += 1
        if count["n"] == 4:  # the missing event of the third item
            raise RuntimeError("the host stopped")
        return real(target, event)

    monkeypatch.setattr(journal, "append", crashing)
    with pytest.raises(RuntimeError):
        importing(folder, receipt, Live(receipt, answers), plan=plan)
    monkeypatch.setattr(journal, "append", real)
    assert [e["ev"] for e in journal.events(folder)] == ["imported"] * 3
    done = importing(folder, receipt, Live(receipt, answers), plan=plan)
    assert (done["imported"], done["missing"]) == (14, ["task0403"])
    kinds = [e["ev"] for e in journal.events(folder)]
    assert kinds.count("imported") == 17 and kinds.count("missing") == 1
    assert by_id(folder)["task0403"]["state"] == "missing"


# ---------------------------------------------------------------- a task that cannot be read
def test_a_task_read_as_not_found_or_refused_is_journaled_after_its_imported_event_and_the_import_goes_on(
    tmp_path, plan
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path))
    answers = {"task0402": "not_found", "task0405": "inaccessible"}
    done = importing(folder, receipt, Live(receipt, answers), plan=plan)
    assert (done["imported"], done["recorded"]) == (17, True)
    assert (done["missing"], done["inaccessible"]) == (["task0402"], ["task0405"])
    events = journal.events(folder)
    names = [(e["ev"], e["clickup_id"]) for e in events if e["clickup_id"] in answers]
    assert names == [
        ("imported", "task0402"),
        ("missing", "task0402"),
        ("imported", "task0405"),
        ("inaccessible", "task0405"),
    ]
    assert {e["answer"] for e in events if e["ev"] in ("missing", "inaccessible")} == {
        "not_found",
        "inaccessible",
    }
    items = by_id(folder)
    assert (items["task0402"]["state"], items["task0405"]["state"]) == (
        "missing",
        "inaccessible",
    )
    gone = items["task0402"]
    assert (
        gone["live_name_sha256"],
        gone["live_desc_sha256"],
        gone["assignee_ids"],
    ) == (None, None, [])
    assert (
        gone["person_id"] == "rhea" and gone["issues"]
    )  # the receipt's own entry still places it
    assert sum(1 for i in items.values() if i["state"] == "verified") == 15
    before = stored(folder)
    again = importing(
        folder, receipt, Live(receipt, answers), plan=plan
    )  # a repeat adds nothing, not even a missing line
    assert again["imported"] == 0 and stored(folder) == before


def test_an_answer_that_is_neither_a_task_nor_a_known_word_is_refused_before_anything_is_written(
    tmp_path,
):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    for answer in ("gone", 42, None):
        with pytest.raises(ValueError):
            importing(folder, receipt, lambda task_id, answer=answer: answer)
    assert not (folder / "journal.jsonl").exists()


def test_an_unreadable_journal_stops_the_import_for_that_iteration(tmp_path):
    receipt = load(FOUR)
    folder = iteration_dir(make_root(tmp_path), EARLIER)
    (folder / "journal.jsonl").write_bytes(b"{not json\n")
    with pytest.raises(state.StateError) as caught:
        importing(folder, receipt)
    assert (
        caught.value.code == "E-CLK-STATE-INVALID" and caught.value.iteration == EARLIER
    )


def test_the_import_changes_nothing_but_its_iteration_folder(tmp_path, plan):
    root = make_root(tmp_path)
    other = iteration_dir(root, "teamone-other")
    importing(iteration_dir(root), load(FOUR), plan=plan)
    assert list(other.iterdir()) == []
    assert sorted(p.name for p in root.iterdir()) == [
        "teamone-iteration-4",
        "teamone-other",
    ]
    assert sorted(p.name for p in (root / KEY).iterdir()) == [
        "journal.jsonl",
        "mapping.json",
    ]


# ---------------------------------------------------------------- the fixtures
def test_every_new_fixture_passes_the_id_scan_of_idrules():
    receipts = sorted(RECEIPTS.glob("*.json"))
    assert [p.name for p in receipts] == [
        "iteration3-shape.json",
        "iteration4-shape.json",
    ]
    for path in receipts:
        data = json.loads(path.read_text(encoding="utf-8"))
        assert problems(data, strict=False) == [], (
            path.name
        )  # a receipt holds a due date, so it is scanned non-strict
        assert problems({k: v for k, v in data.items() if k != "due"}) == [], (
            path.name
        )  # every other value is strict
        assert not re.search(r"\b(19|20)[0-9]{2}\b", data["_provenance"])
    for path in sorted(HANDOFF.rglob("*.json")):
        assert problems(json.loads(path.read_text(encoding="utf-8"))) == [], path
    texts = sorted(HANDOFF.rglob("*.md"))
    assert len(texts) == 28
    for path in texts:
        assert string_problems(path.read_text(encoding="utf-8")) == [], path


def test_the_fixture_receipts_keep_the_layout_of_the_hand_made_files():
    four = json.loads(FOUR.read_text(encoding="utf-8"))
    three = json.loads(THREE.read_text(encoding="utf-8"))
    assert (
        set(four) - {"_provenance"}
        == set(three) - {"_provenance"}
        == {"list_id", "source", "status", "due", "created"}
    )
    assert isinstance(four["source"], dict) and isinstance(three["source"], str)
    assert {tuple(sorted(e)) for e in four["created"] if e["type"] == "subtask"} == {
        ("assignees", "clickup_id", "issues", "name", "parent", "type", "url")
    }
    assert {tuple(sorted(e)) for e in three["created"] if e["type"] == "subtask"} == {
        (
            "assignees",
            "clickup_id",
            "issues",
            "name",
            "parent_clickup_id",
            "type",
            "url",
        )
    }
    assert {tuple(sorted(e)) for e in three["created"] if e["type"] == "story"} == {
        ("assignees", "clickup_id", "name", "type", "url")
    }
    assert all(isinstance(i, int) for e in three["created"][1:] for i in e["issues"])
