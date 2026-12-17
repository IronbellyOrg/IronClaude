"""The ``derive`` verb of ``scripts/iterclick.py`` (design 6 step S2, design 7 "The reconcile" and "Before any create",
design 8 and design 9).

Every case runs the verb through ``main`` (``verbs.VerbRunner``) on a made-up run folder (``runs.py``) that holds a
read snapshot (``live/*-<n>.json``, written by the helper here in the layout the ``read`` verb writes, or by the ``read``
verb itself in the chained case), a temporary state root and the fake ClickUp transport. The runner asserts after each
call that the fake saw no ``POST``, ``PUT`` or ``DELETE``; the cases here also show that the only request ``derive``
ever makes is ``GET /task/{id}`` (the read-back of a task the reconcile adopts). Every id, name and url is made up.
"""

import hashlib
import json
from collections import Counter
from types import SimpleNamespace

import pytest

from . import planrun
from .fake_clickup import FakeClickUp, Response
from .journal_kit import ev, install_clock, intent, write_journal
from .loader import load_lib
from .runs import EARLIER_KEY, OWN_KEY, TEAM, THREE, WEB, entry_three, make_import_run
from .verbs import VerbRunner, iterclick

inputs = load_lib("inputs")
journal = load_lib("journal")
state = load_lib("state")
texts = load_lib("texts")

TOKEN = "sentinel-made-up-token"
DESC = "SENTINEL-DESCRIPTION-TEXT of a made-up task"
WORKSPACE = "9000101"  # the workspace and target list of fixtures/config/team-full.json
TARGET = "9000103"
DUE = 1_797_760_800_000
LISTING = ("GET", "/team/{workspace_id}/task")
FEATURE = ["feature", "coordinators"]
TASK = ["task", "coordinators", "rhea"]
FEATURE_NAME = "Sample iteration 4: Lanterns and harbors"
TASK_NAME = "Rhea: iteration 4, Lanterns and harbors (16 issues)"
LINE = journal.recovery_line(TEAM, OWN_KEY, "task", "coordinators", "rhea")
LIVE_REF = f"{WEB}#1"


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)


@pytest.fixture(scope="module")
def plan_run(tmp_path_factory):
    return planrun.build_iteration4_shaped(tmp_path_factory.mktemp("plan") / "run")


@pytest.fixture(scope="module")
def plan(plan_run):
    return inputs.plan_projection(plan_run, planrun.ITERATION["id"])


# ---------------------------------------------------------------- builders
def ctask(task_id, name=None, parent=None, line=None, text=None, **extra):
    """One task as ClickUp lists it; the description holds DESC, any ``text`` and the recovery ``line``."""
    body = "\n".join(p for p in (DESC, text, line) if p)
    out = {
        "id": task_id,
        "name": name or f"Name of {task_id}",
        "parent": parent,
        "url": f"https://app.clickup.com/t/{task_id}",
        "list": {"id": TARGET},
        "status": {"status": "to do", "type": "open"},
        "date_closed": None,
        "assignees": [{"id": 9000201}],
        "creator": {"id": 9000203},
        "tags": [],
        "markdown_description": body,
    }
    out.update(extra)
    return out


def snapshot_row(task, how="listed"):
    """The row the ``read`` verb writes for a task (the verb's own function)."""
    return iterclick._task_row(task, str(task["id"]), how)


def test_an_issue_that_only_a_previous_item_names_still_gets_its_github_read():
    plan = {"stories": [{"ref": f"{WEB}#2"}]}
    previous = {
        "stories": [{"ref": f"{WEB}#1"}],
        "items": [{"issues": [f"{WEB}#1", f"{WEB}#7"]}, "not an item"],
    }
    assert iterclick._story_refs(plan, previous) == [
        f"{WEB}#2",
        f"{WEB}#1",
        f"{WEB}#7",
    ]


def test_a_link_held_only_by_a_custom_field_survives_the_snapshot_and_reaches_the_handmade_rule():
    url = f"https://github.com/{WEB}/issues/12"
    row = snapshot_row(
        ctask(
            "task0100",
            markdown_description="no link here",
            custom_fields=[{"value": f"see {url}"}],
        )
    )
    assert row["issue_links"] == [f"{WEB}#12"]
    assert "see " not in json.dumps(row)  # the field text is never kept, only the link
    live = iterclick._live_task(row)
    rollover = load_lib("rollover")
    assert rollover._linked(live, [{"ref": f"{WEB}#12", "url": url}]) == [f"{WEB}#12"]


def github_ok(repo=WEB, state_word="open", reason=None):
    return {
        "read": "ok",
        "state": state_word,
        "state_reason": reason,
        "repository": repo,
        "assignees": [],
    }


def write_live(run, plan, tasks=(), extra=(), github=None, number=1, scope=None):
    """``live/github-<n>.json`` then ``live/clickup-<n>.json`` of the layout of the ``read`` verb."""
    live = run.run_dir / "live"
    live.mkdir(exist_ok=True)
    head = {"v": 1, "generation": number, "read_at": "at-a-time"}
    stories = {s["ref"]: github_ok() for s in plan["stories"]}
    stories.update(github or {})
    (live / f"github-{number}.json").write_text(
        json.dumps({**head, "stories": stories}), encoding="utf-8"
    )
    rows = [snapshot_row(t) for t in tasks] + list(extra)
    (live / f"clickup-{number}.json").write_text(
        json.dumps(
            {
                **head,
                "workspace_id": WORKSPACE,
                "scope": scope or [TARGET],
                "max_pages": 20,
                "listed": len(rows),
                "tasks": rows,
            }
        ),
        encoding="utf-8",
    )


def edit(path, change):
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(json.dumps(data), encoding="utf-8")


def setup(
    tmp_path,
    capsys,
    plan_run,
    plan,
    tasks=(),
    extra=(),
    routes=None,
    form="plan-run",
    writes=None,
    github=None,
    previous_key=None,
    previous=None,
    snapshot=True,
):
    """The run folder after ``intake`` and ``read``, and a runner whose fake ClickUp serves ``routes``."""
    run = make_import_run(tmp_path, plan, plan_run)
    if writes:
        run.team["writes"] = {**run.team["writes"], **writes}
        (run.run_dir / "config.lock.json").write_text(
            json.dumps(run.team), encoding="utf-8"
        )

    def facts(data):
        data["iteration"]["due_ms"] = DUE
        if previous_key:
            data["previous"] = {
                "from": "flag",
                "iteration_id": "iter-three",
                "key": previous_key,
            }

    edit(run.run_dir / "facts.json", facts)
    empty = {"v": 1, "handoff": None, "stories": [], "bare_files": [], "warnings": []}
    (run.run_dir / "inputs" / "previous-projection.json").write_text(
        json.dumps(previous or empty), encoding="utf-8"
    )
    if form != "plan-run":
        edit(run.run_dir / "state.json", lambda data: data.update(form=form))
    if snapshot:
        write_live(run, plan, tasks, extra, github)
    runner = VerbRunner(tmp_path, capsys, fake=FakeClickUp(routes=routes))
    return run, runner


def go(runner, run):
    return runner.run("derive", "--run", str(run.run_dir))


def load(run, name):
    return json.loads((run.run_dir / name).read_text(encoding="utf-8"))


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def own_journal(run, events):
    """The run's own iteration holds this journal and the mapping rebuilt from it."""
    write_journal(run.iteration_dir, events)
    journal.rebuild(run.iteration_dir)


def journal_text(run):
    path = run.iteration_dir / "journal.jsonl"
    return path.read_bytes() if path.exists() else b""


def open_create(key=TASK, line=LINE, name=TASK_NAME):
    """A create intent whose result was lost: the item is open for the reconcile."""
    return intent(key, "1:p-03", OWN_KEY, recovery_line=line, name=name, list=TARGET)


def imported(key, task_id, **extra):
    fields = {"name": "An imported name", "kind": key[0]}
    fields.update(extra)
    return ev(
        "imported",
        key,
        "import:aaaaaaaaaaaa",
        clickup_id=task_id,
        url=f"https://app.clickup.com/t/{task_id}",
        **fields,
    )


def by_key(items):
    """``{"task/coordinators/rhea": item}``."""
    return {"/".join(i["key"]): i for i in items}


# ---------------------------------------------------------------- the Iteration 4 shape
def test_the_iteration4_shaped_plan_gives_five_feature_items_and_twelve_task_items(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    done = go(runner, run)
    assert done.code == 0
    assert done.line == (
        "ITERCLICK derive ok features=5 tasks=12 issues=129 findings=0 no_push=false "
        "stories=129 old_items=0 handmade=0"
    )
    desired = load(run, "desired.json")
    items = desired["items"]
    assert [i["kind"] for i in items].count("feature") == 5
    tasks = [i for i in items if i["kind"] == "task"]
    assert len(tasks) == 12 and desired["total_issues"] == 129
    # 129 issues, every issue on exactly one task, and they are the plan's stories
    held = Counter(r for t in tasks for r in t["issues"])
    assert sorted(held) == sorted(s["ref"] for s in plan["stories"])
    assert set(held.values()) == {1}
    # a feature item is followed by its task items, in the plan's order
    assert [i["key"] for i in items[:4]] == [
        FEATURE,
        TASK,
        ["task", "coordinators", "ceri"],
        ["task", "coordinators", "wren"],
    ]
    # a feature item holds the issues of its tasks
    for feature in (i for i in items if i["kind"] == "feature"):
        mine = [t for t in tasks if t["feature_id"] == feature["feature_id"]]
        assert feature["issues"] == [r for t in mine for r in t["issues"]]
        assert sum(n for _, n in feature["person_counts"]) == len(feature["issues"])
    assert runner.fake.requests == []  # nothing open: nothing was read


def test_an_item_holds_its_fields_its_fixed_lines_and_no_mapping_yet(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    assert go(runner, run).code == 0
    desired = load(run, "desired.json")
    feature, task = desired["items"][0], desired["items"][1]
    assert feature["name"] == FEATURE_NAME and task["name"] == TASK_NAME
    assert (task["person_id"], task["person"], task["parent"]) == (
        "rhea",
        "Rhea",
        FEATURE_NAME,
    )
    assert task["parent_key"] == FEATURE and feature["parent_key"] is None
    assert task["fields"] == {
        "status": "to do",
        "priority": 2,
        "tags": ["internal", "subtask"],
        "department": run.team["department"],
        "due_ms": DUE,
        "assignees": [9000202],
    }
    assert feature["fields"]["assignees"] == []
    assert feature["fields"]["tags"] == ["internal", "story"]
    assert task["fixed"]["recovery_line"] == LINE
    assert task["fixed"]["issue_count"] == 16
    assert task["fixed"]["issue_lines"][0] == (
        "- web #1: lantern wick build story 0 - https://github.com/sample-org/web/issues/1"
    )
    assert feature["fixed"]["recovery_line"] == journal.recovery_line(
        TEAM, OWN_KEY, "feature", "coordinators", None
    )
    assert (
        feature["fixed"]["person_counts"] == "Ceri 18, Rhea 16, Wren 6"
    )  # the plan's people order
    assert (task["mapping"], task["write"], task["planned"]) == (None, "create", True)
    assert desired["iteration"]["key"] == OWN_KEY and desired["live_generation"] == 1
    assert desired["list_id"] == TARGET and desired["due_ms"] == DUE


def test_desired_json_is_what_the_text_step_reads(tmp_path, capsys, plan_run, plan):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    assert go(runner, run).code == 0
    desired = load(run, "desired.json")
    stub = texts.make_stub(desired)
    assert stub.count("\n## ") == 17
    people = {p["id"]: {"name": p["name"], "aliases": []} for p in plan["people"]}
    assert texts._desired_problems(desired, people) == []


def test_a_second_run_writes_the_same_three_files_and_appends_nothing(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(run, [imported(TASK, "task0202")])
    write_live(run, plan, [ctask("task0202", parent="task0201")])
    assert go(runner, run).code == 0
    names = ("desired.json", "rollover.json", "handmade.json")
    first = {n: (run.run_dir / n).read_bytes() for n in names}
    after_first = journal_text(run)
    assert go(runner, run).code == 0
    assert {n: (run.run_dir / n).read_bytes() for n in names} == first
    assert journal_text(run) == after_first


def test_the_step_records_its_inputs_and_outputs_and_ends(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    assert go(runner, run).code == 0
    step = state.read_state(run.run_dir)["steps"]["S2"]
    assert step["ended"] is True
    assert set(step["outputs"]) == {"desired.json", "rollover.json", "handmade.json"}
    assert (
        "live/github-1.json" in step["inputs"]
        and "live/clickup-1.json" in step["inputs"]
    )
    assert str(run.iteration_dir / "rulings.tsv") in step["inputs"]
    assert not (run.run_dir / "writer.lock").exists()
    assert not (run.state_root / "writer.lock").exists()


# ---------------------------------------------------------------- the shape checks
def story_on_two(data):
    data["tasks"][1]["stories"].append(data["tasks"][0]["stories"][0])


def story_on_none(data):
    data["tasks"][0]["stories"].pop()


def story_not_in_the_plan(data):
    data["tasks"][0]["stories"].append("sample-org/web#9999")


def one_person_twice_in_a_feature(data):
    data["tasks"].append(dict(data["tasks"][0], id="again", stories=[]))


def feature_with_no_story(data):
    data["features"].append({"id": "empty", "name": "Empty work"})


SHAPE_CASES = {
    "a story on two tasks": story_on_two,
    "a story on no task": story_on_none,
    "a task story the plan lacks": story_not_in_the_plan,
    "one person with two tasks in a feature": one_person_twice_in_a_feature,
    "a feature that holds no story": feature_with_no_story,
}


@pytest.mark.parametrize("why", sorted(SHAPE_CASES))
def test_a_plan_whose_shape_is_wrong_stops_with_plan_shape_and_writes_nothing(
    tmp_path, capsys, plan_run, plan, why
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, tasks=[ctask("task0301")])
    edit(run.run_dir / "inputs" / "plan-projection.json", SHAPE_CASES[why])
    before = sorted(p.name for p in run.run_dir.iterdir())
    done = go(runner, run)
    assert done.line.startswith("ITERCLICK derive stop code=E-CLK-PLAN-SHAPE")
    assert done.code == exit_of("E-CLK-PLAN-SHAPE")
    assert not (run.run_dir / "desired.json").exists()
    assert (
        sorted(p.name for p in run.run_dir.iterdir() if p.name != "result.md") == before
    )
    assert not (run.state_root / "writer.lock").exists()
    assert not (run.iteration_dir / "journal.jsonl").exists()


def test_a_person_with_a_task_and_no_team_entry_is_refused_by_name_of_the_key(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    del run.team["people"]["wren"]
    (run.run_dir / "config.lock.json").write_text(
        json.dumps(run.team), encoding="utf-8"
    )
    done = go(runner, run)
    assert (
        done.line == "ITERCLICK derive stop code=E-CLK-CONFIG-INVALID key=people.wren"
    )


# ---------------------------------------------------------------- the write kinds
def test_a_write_kind_switched_off_plans_no_item_of_that_kind(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, writes={"create": False})
    assert go(runner, run).code == 0
    desired = load(run, "desired.json")
    assert desired["writes"]["create"] is False
    assert {(i["write"], i["planned"]) for i in desired["items"]} == {("create", False)}
    assert len(desired["items"]) == 17  # what should exist is still all there


def test_update_switched_off_plans_no_mapped_item_but_still_plans_the_creates(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, writes={"update": False})
    own_journal(
        run,
        [imported(FEATURE, "task0201"), imported(TASK, "task0202")],
    )
    write_live(run, plan, [ctask("task0201"), ctask("task0202", parent="task0201")])
    assert go(runner, run).code == 0
    items = by_key(load(run, "desired.json")["items"])
    got = {
        k: (items[k]["write"], items[k]["planned"])
        for k in (
            "feature/coordinators",
            "task/coordinators/rhea",
            "task/coordinators/ceri",
        )
    }
    assert got == {
        "feature/coordinators": ("update", False),
        "task/coordinators/rhea": ("update", False),
        "task/coordinators/ceri": ("create", True),
    }


# ---------------------------------------------------------------- the mapping each key already has
def test_each_key_records_the_mapping_state_origin_and_clickup_id(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(run, [imported(FEATURE, "task0201"), imported(TASK, "task0202")])
    write_live(run, plan, [ctask("task0201"), ctask("task0202", parent="task0201")])
    assert go(runner, run).code == 0
    items = by_key(load(run, "desired.json")["items"])
    mapped = items["task/coordinators/rhea"]["mapping"]
    assert (mapped["state"], mapped["origin"], mapped["clickup_id"]) == (
        "verified",
        "imported",
        "task0202",
    )
    assert (mapped["read"], mapped["closed"], mapped["mapped_state"]) == (
        "listed",
        False,
        "verified",
    )
    assert items["task/coordinators/ceri"]["mapping"] is None


@pytest.mark.parametrize("answer", ["missing", "inaccessible"])
def test_a_mapped_task_that_reads_missing_or_inaccessible_carries_that_state(
    tmp_path, capsys, plan_run, plan, answer
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(run, [imported(TASK, "task0202")])
    write_live(run, plan, [], extra=[{"id": "task0202", "read": answer}])
    assert go(runner, run).code == 0
    entry = by_key(load(run, "desired.json")["items"])["task/coordinators/rhea"][
        "mapping"
    ]
    assert (entry["state"], entry["mapped_state"], entry["read"]) == (
        answer,
        "verified",
        answer,
    )
    assert entry["clickup_id"] == "task0202" and entry["closed"] is None


def test_an_item_the_skill_created_has_origin_skill(tmp_path, capsys, plan_run, plan):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(
        run,
        [
            open_create(),
            ev(
                "created",
                TASK,
                "1:p-03",
                clickup_id="task0202",
                url="https://app.clickup.com/t/task0202",
                found_by="response",
            ),
            ev(
                "verified",
                TASK,
                "1:p-03",
                live_name_sha256="ab" * 32,
                live_desc_sha256="cd" * 32,
            ),
        ],
    )
    write_live(run, plan, [ctask("task0202", TASK_NAME, line=LINE)])
    assert go(runner, run).code == 0
    entry = by_key(load(run, "desired.json")["items"])["task/coordinators/rhea"][
        "mapping"
    ]
    assert (entry["state"], entry["origin"]) == ("verified", "skill")


# ---------------------------------------------------------------- unmapped matches
@pytest.mark.parametrize("how", ["recovery-line", "name"])
def test_an_unmapped_match_is_a_finding_and_no_push_with_no_post(
    tmp_path, capsys, plan_run, plan, how
):
    if how == "recovery-line":
        task = ctask("task0301", "Some other name", line=LINE)
        key = TASK
    else:  # the exact planned name of a feature item, with no recovery line at all
        task = ctask("task0301", FEATURE_NAME)
        key = FEATURE
    run, runner = setup(tmp_path, capsys, plan_run, plan, tasks=[task])
    done = go(runner, run)
    assert done.code == 0
    assert " findings=1 no_push=true " in done.line
    desired = load(run, "desired.json")
    assert desired["no_push"] is True
    (finding,) = desired["findings"]
    assert (finding["code"], finding["found_by"], finding["item_key"]) == (
        "E-CLK-UNMAPPED-MATCH",
        how,
        key,
    )
    assert finding["task"]["clickup_id"] == "task0301"
    assert finding["task"]["url"] == "https://app.clickup.com/t/task0301"
    assert runner.fake.calls("POST") == [] and runner.fake.requests == []
    assert not (run.iteration_dir / "journal.jsonl").exists()


def test_a_task_a_record_names_is_not_an_unmapped_match(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(run, [imported(TASK, "task0301")])
    write_live(run, plan, [ctask("task0301", TASK_NAME, line=LINE)])
    assert go(runner, run).code == 0
    desired = load(run, "desired.json")
    assert desired["findings"] == [] and desired["no_push"] is False


def test_a_task_in_an_imported_receipt_only_is_not_an_unmapped_match(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    # a receipt the team file lists names the id: it counts as mapped before its import is even read
    run.write_team([entry_three()])
    named = inputs.read_receipt(THREE, WEB)["entries"][0]["clickup_id"]
    write_live(run, plan, [ctask(named, "Some other name", line=LINE)])
    assert go(runner, run).code == 0
    assert load(run, "desired.json")["findings"] == []
    # the same task is a match once the receipt is no longer listed
    run.write_team([])
    assert go(runner, run).code == 0
    assert [f["task"]["clickup_id"] for f in load(run, "desired.json")["findings"]] == [
        named
    ]


# ---------------------------------------------------------------- the reconcile
def two_with_the_line():
    return [
        ctask("task0301", TASK_NAME, line=LINE, date_created="1798000000000"),
        ctask("task0302", TASK_NAME, line=LINE, date_created="1798000100000"),
    ]


def test_two_tasks_with_one_recovery_line_are_a_finding_in_a_plan_run_start(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, tasks=two_with_the_line())
    own_journal(run, [open_create()])
    before = journal_text(run)
    done = go(runner, run)
    assert done.code == 0
    desired = load(run, "desired.json")
    (finding,) = desired[
        "findings"
    ]  # the two tasks are named here, not again as unmapped matches
    assert finding["code"] == "E-CLK-AMBIGUOUS" and finding["item_key"] == TASK
    assert [t["clickup_id"] for t in finding["tasks"]] == ["task0301", "task0302"]
    assert finding["ruling"] == f"adopt {json.dumps(TASK)} <task id>"
    assert desired["no_push"] is True
    assert desired["reconcile"][0]["outcome"] == "ambiguous"
    assert journal_text(run) == before  # no event
    assert runner.fake.requests == []


def test_two_tasks_with_one_recovery_line_are_a_wait_under_resume(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(
        tmp_path, capsys, plan_run, plan, tasks=two_with_the_line(), form="resume"
    )
    own_journal(run, [open_create()])
    before = journal_text(run)
    done = go(runner, run)
    assert done.line == "ITERCLICK derive wait code=E-CLK-AMBIGUOUS items=1"
    assert done.code == exit_of("E-CLK-AMBIGUOUS") == 5
    assert journal_text(run) == before
    assert not (run.run_dir / "desired.json").exists()
    block = done.block
    assert block["stop"] == "E-CLK-AMBIGUOUS"
    (said,) = block["escalations"]
    assert "task0301" in said and "task0302" in said and "adopt" in said
    assert block["next"].startswith("/sc:iteration-clickup --resume ")
    assert not (run.state_root / "writer.lock").exists()


def test_one_task_with_the_line_is_adopted_through_the_read_back(
    tmp_path, capsys, plan_run, plan
):
    task = ctask("task0301", TASK_NAME, line=LINE)
    run, runner = setup(
        tmp_path,
        capsys,
        plan_run,
        plan,
        tasks=[task],
        routes={("GET", "/task/{task_id}"): task},
    )
    own_journal(run, [open_create()])
    done = go(runner, run)
    assert done.code == 0
    events = journal.events(run.iteration_dir)[-2:]
    assert [e["ev"] for e in events] == ["created", "verified"]
    assert (
        events[0]["found_by"] == "recovery-line"
        and events[0]["clickup_id"] == "task0301"
    )
    assert runner.fake.paths() == ["/task/task0301"]
    assert {r["method"] for r in runner.fake.requests} == {"GET"}
    desired = load(run, "desired.json")
    entry = by_key(desired["items"])["task/coordinators/rhea"]
    assert (
        entry["mapping"]["state"] == "verified"
        and entry["mapping"]["origin"] == "skill"
    )
    assert entry["mapping"]["clickup_id"] == "task0301" and entry["write"] == "update"
    assert (
        desired["findings"] == [] and desired["no_push"] is False
    )  # now mapped: not an unmapped match
    assert desired["reconcile"][0]["outcome"] == "adopted"
    # the mapping was rebuilt under the lock, and a second run adds nothing
    assert journal._read_mapping(run.iteration_dir)["items"][0]["state"] == "verified"
    after = journal_text(run)
    assert go(runner, run).code == 0 and journal_text(run) == after
    assert runner.fake.paths() == ["/task/task0301"]


def test_a_lost_create_with_no_task_is_unknown_once_and_never_resent(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    own_journal(run, [open_create()])
    assert go(runner, run).code == 0
    last = journal.events(run.iteration_dir)[-1]
    assert (last["ev"], last["reason"]) == ("unknown", "intent-without-result")
    desired = load(run, "desired.json")
    assert desired["reconcile"][0]["outcome"] == "unknown"
    assert (
        by_key(desired["items"])["task/coordinators/rhea"]["mapping"]["state"]
        == "unknown"
    )
    assert desired["no_push"] is False
    after = journal_text(run)
    assert go(runner, run).code == 0 and journal_text(run) == after
    assert runner.fake.requests == []


def test_the_writer_lock_is_released_after_a_failed_read_back_and_the_mapping_shows_the_event(
    tmp_path, capsys, plan_run, plan
):
    task = ctask("task0301", TASK_NAME, line=LINE)
    run, runner = setup(
        tmp_path,
        capsys,
        plan_run,
        plan,
        tasks=[task],
        routes={("GET", "/task/{task_id}"): Response({}, 500)},
    )
    own_journal(run, [open_create()])
    done = go(runner, run)
    assert done.line.startswith("ITERCLICK derive stop code=E-CLK-READ")
    assert not (run.state_root / "writer.lock").exists()
    assert [e["ev"] for e in journal.events(run.iteration_dir)][-1] == "created"
    assert journal._read_mapping(run.iteration_dir)["items"][0]["state"] == "created"
    assert not (run.run_dir / "desired.json").exists()


def test_a_held_writer_lock_gives_run_locked_and_is_left_as_found(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan)
    path = run.state_root / "writer.lock"
    state.lock(path, {"run": "icu-someone-else-20261214-0000", "verb": "intake"})
    held = path.read_bytes()
    done = go(runner, run)
    assert done.line.startswith("ITERCLICK derive stop code=E-CLK-RUN-LOCKED")
    assert done.code == exit_of("E-CLK-RUN-LOCKED")
    assert path.read_bytes() == held
    assert not (run.run_dir / "desired.json").exists()


# ---------------------------------------------------------------- the rollover review
PARENT_OLD = ["legacy", "task0200"]
LEFT_OLD = ["legacy", "task0201"]
DONE_OLD = ["legacy", "task0202"]


def previous_story(number, owner="Ceri"):
    ref = f"{WEB}#{number}"
    return {
        "ref": ref,
        "number": number,
        "repo": WEB,
        "owner": owner,
        "title": f"Old story {number}",
    }


def previous_world(run, plan):
    """An earlier iteration whose mapping holds one parent and two person tasks, and its projection."""
    folder = run.state_root / EARLIER_KEY
    old = [
        imported(PARENT_OLD, "task0200", kind="legacy-parent", issues=[]),
        imported(
            LEFT_OLD,
            "task0201",
            kind="legacy-task",
            person_id="ceri",
            parent_clickup_id="task0200",
            issues=[f"{WEB}#1", f"{WEB}#900", f"{WEB}#901"],
        ),
        imported(
            DONE_OLD,
            "task0202",
            kind="legacy-task",
            person_id="ceri",
            parent_clickup_id="task0200",
            issues=[f"{WEB}#902"],
        ),
    ]
    write_journal(folder, old)
    journal.rebuild(folder)
    bare = {
        "ref": None,
        "number": 12,
        "repo": None,
        "owner": "Ceri",
        "title": "A bare one",
        "file": "12.md",
    }
    projection = {
        "v": 1,
        "handoff": None,
        "stories": [previous_story(n) for n in (1, 900, 901, 902)] + [bare],
        "bare_files": ["12.md"],
        "warnings": [],
    }
    github = {
        f"{WEB}#900": github_ok(state_word="closed", reason="completed"),
        f"{WEB}#901": {"read": "failed"},
        f"{WEB}#902": github_ok(state_word="closed", reason="completed"),
    }
    tasks = [
        ctask("task0200", "Old parent"),
        ctask("task0201", "Old person one", parent="task0200"),
        ctask("task0202", "Old person two", parent="task0200"),
    ]
    return projection, github, tasks


def test_rollover_json_has_one_row_per_story_of_the_union_and_one_per_old_item(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, previous_key=EARLIER_KEY)
    projection, github, tasks = previous_world(run, plan)
    (run.run_dir / "inputs" / "previous-projection.json").write_text(
        json.dumps(projection), encoding="utf-8"
    )
    write_live(run, plan, tasks, github=github)
    # the approver ruled "cancelled" on a story that GitHub shows closed as completed: it no longer applies
    header = "\t".join(state.RULINGS_HEADER)
    row = "\t".join(
        [
            "at",
            "run",
            "decided",
            f"{WEB}#900",
            "cancelled",
            "quoted",
            "chat",
            "",
            "ceri",
        ]
    )
    (run.iteration_dir / "rulings.tsv").write_text(
        header + "\n" + row + "\n", encoding="utf-8"
    )
    done = go(runner, run)
    assert done.code == 0
    assert "stories=133 old_items=3" in done.line
    rollover = load(run, "rollover.json")
    assert rollover["run"] == state.read_state(run.run_dir)["run"]
    rows = {r["key"]: r for r in rollover["stories"]}
    union = (
        {s["ref"] for s in plan["stories"]}
        | {f"{WEB}#{n}" for n in (900, 901, 902)}
        | {"bare:12.md"}
    )
    assert set(rows) == union and len(rollover["stories"]) == 133
    assert all(isinstance(r["rule"], int) and r["word"] for r in rows.values())
    one = rows[f"{WEB}#1"]
    assert (one["word"], one["rule"], one["old_item"]) == (
        "rolled-over-reassigned",
        10,
        "task0201",
    )
    assert (
        one["previous_person"]["person_id"] == "ceri" and one["plan_person"] == "rhea"
    )
    gone = rows[f"{WEB}#900"]
    assert (gone["word"], gone["rule"], gone["note"]) == (
        "done",
        6,
        "ruling no longer applies",
    )
    assert (rows[f"{WEB}#901"]["word"], rows[f"{WEB}#901"]["rule"]) == ("unknown", 3)
    assert (
        rows["bare:12.md"]["word"],
        rows["bare:12.md"]["rule"],
        rows["bare:12.md"]["ref"],
    ) == ("unknown", 3, None)
    assert (
        rows[f"{WEB}#2"]["word"] == "newly-planned" and rows[f"{WEB}#2"]["rule"] == 11
    )
    actions = {i["clickup_id"]: i["action"] for i in rollover["items"]}
    assert actions == {"task0201": "leave", "task0202": "close", "task0200": "leave"}
    assert [i["clickup_id"] for i in rollover["items"]][
        -1
    ] == "task0200"  # a parent is decided last
    assert all(i["reason"] for i in rollover["items"])
    assert runner.fake.requests == []


def test_a_story_with_no_github_entry_reads_as_a_failed_read(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(tmp_path, capsys, plan_run, plan, previous_key=EARLIER_KEY)
    projection, github, tasks = previous_world(run, plan)
    (run.run_dir / "inputs" / "previous-projection.json").write_text(
        json.dumps(projection), encoding="utf-8"
    )
    write_live(run, plan, tasks, github=github)
    edit(
        run.run_dir / "live" / "github-1.json", lambda d: d["stories"].pop(f"{WEB}#902")
    )
    assert go(runner, run).code == 0
    rows = {r["key"]: r for r in load(run, "rollover.json")["stories"]}
    assert (rows[f"{WEB}#902"]["word"], rows[f"{WEB}#902"]["rule"]) == ("unknown", 3)


# ---------------------------------------------------------------- the snapshot generations
def test_the_highest_generation_that_has_both_files_is_the_one_read(
    tmp_path, capsys, plan_run, plan
):
    run, runner = setup(
        tmp_path, capsys, plan_run, plan, tasks=[ctask("task0301", FEATURE_NAME)]
    )
    write_live(run, plan, [], number=2)
    (run.run_dir / "live" / "clickup-3.json").write_text(
        json.dumps({"v": 1, "generation": 3, "scope": [TARGET], "tasks": []}),
        encoding="utf-8",
    )  # a third generation whose GitHub file was never written is skipped
    assert go(runner, run).code == 0
    desired = load(run, "desired.json")
    assert desired["live_generation"] == 2 and desired["findings"] == []


def test_a_run_with_no_complete_read_is_state_invalid(tmp_path, capsys, plan_run, plan):
    run, runner = setup(tmp_path, capsys, plan_run, plan, snapshot=False)
    done = go(runner, run)
    assert done.line.startswith("ITERCLICK derive stop code=E-CLK-STATE-INVALID")
    assert not (run.run_dir / "desired.json").exists()


# ---------------------------------------------------------------- hand-made tasks, read to derive
def pages(*bodies):
    def answer(request):
        page = int(request["params"]["page"][0])
        return bodies[page] if page < len(bodies) else {"tasks": []}

    return {LISTING: answer}


class Gh:
    """The fake runner of the GitHub reader: every issue is open and in the plan's repository."""

    def __init__(self):
        self.calls = []

    def __call__(self, argv, **kwargs):
        self.calls.append(list(argv))
        body = {
            "state": "open",
            "state_reason": None,
            "repository_url": f"https://api.github.com/repos/{WEB}",
            "assignees": [],
        }
        return SimpleNamespace(returncode=0, stdout=json.dumps(body))


def test_read_then_derive_lists_hand_made_tasks_by_digest_and_writes_no_text_or_token(
    tmp_path, capsys, plan_run, plan
):
    related = ctask(
        "task0401",
        "A hand-made task",
        text=f"See https://github.com/{WEB}/issues/5 for it.",
        assignees=[],
    )
    other = ctask("task0402", "Left alone", assignees=[])
    routes = pages({"tasks": [related, other], "last_page": True})
    run, runner = setup(tmp_path, capsys, plan_run, plan, routes=routes, snapshot=False)
    runner.gh = Gh()
    assert runner.run("read", "--run", str(run.run_dir)).code == 0
    done = go(runner, run)
    assert done.code == 0 and "handmade=2" in done.line
    handmade = load(run, "handmade.json")
    assert handmade["run"] == state.read_state(run.run_dir)["run"]
    rows = {r["task_id"]: r for r in handmade["handmade"]}
    assert set(rows) == {"task0401", "task0402"}
    assert (rows["task0401"]["related"], rows["task0401"]["issues"]) == (
        "link",
        [f"{WEB}#5"],
    )
    assert [o["id"] for o in rows["task0401"]["offers"]] == ["h-01", "h-02"]
    assert [o["action"] for o in rows["task0401"]["offers"]] == ["close", "comment"]
    assert rows["task0402"]["related"] is None and "offers" not in rows["task0402"]
    assert [o["task_id"] for o in handmade["others"]] == ["task0402"]
    wanted = hashlib.sha256(related["markdown_description"].encode("utf-8")).hexdigest()
    assert (
        rows["task0401"]["desc_sha256"] == wanted
    )  # the digest of the real text, not of what derive built
    # only GET requests, and no file of the run or the state root holds a description or the token
    assert {r["method"] for r in runner.fake.requests} == {"GET"}
    for folder in (run.state_root, run.run_dir):
        for path in folder.rglob("*"):
            if path.is_file():
                data = path.read_text(encoding="utf-8", errors="replace")
                assert DESC not in data and TOKEN not in data, path
