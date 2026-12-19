"""The ``read`` verb of ``scripts/iterclick.py`` (design 6, step S1, and design 8, "When a task counts as closed").

Every case runs the verb through ``main`` (``verbs.VerbRunner``) on a made-up run folder (``runs.py``), a temporary state
root, the fake ClickUp transport (which serves the task listing page by page and ``GET /task/{id}``) and a fake runner
for the GitHub reader (``lib/gh_read.py`` takes an injected runner and sleep, so the real program never starts). The runner
asserts after each call that the fake saw no ``POST``, ``PUT`` or ``DELETE``; the cases here also show the verb sent
nothing but ``GET`` and never asked the client for a write entry. Every id, name and url is made up.
"""

import hashlib
import json
from types import SimpleNamespace

import pytest

from .fake_clickup import BAD_BODY, FakeClickUp, Response, http
from .journal_kit import ev, install_clock, intent, iteration_dir, write_journal
from .loader import load_lib
from .runs import EARLIER_KEY, make_import_run
from .verbs import NOW, VerbRunner, iterclick

journal = load_lib("journal")
state = load_lib("state")

TOKEN = "sentinel-made-up-token"
DESC = "SENTINEL-DESCRIPTION-TEXT of a made-up task"
WORKSPACE = "9000101"  # the workspace and target list of fixtures/config/team-full.json
TARGET = "9000103"
LISTING = ("GET", "/team/{workspace_id}/task")
WEB = "sample-org/web"
LINE = (
    'Sync reference: ["sample", "sample-iteration-4", "task", "coordinators", "ceri"]'
)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)


# ---------------------------------------------------------------- builders
def story(ref):
    owner_repo, number = ref.rsplit("#", 1)
    return {
        "ref": ref,
        "title": f"Story {number}",
        "url": f"https://github.com/{owner_repo}/issues/{number}",
    }


def make_run(tmp_path, plan_refs=(), previous_refs=(), max_pages=None):
    """The run folder ``intake`` would leave, plus the previous projection ``read`` also takes."""
    plan = {"plan_hash": "ab" * 32, "stories": [story(r) for r in plan_refs]}
    run = make_import_run(tmp_path, plan, tmp_path / "plan-run")
    previous = {
        "v": 1,
        "handoff": None,
        "stories": [
            story(r) if r else {"ref": None, "title": "Bare"} for r in previous_refs
        ],
        "bare_files": [],
        "warnings": [],
    }
    (run.run_dir / "inputs" / "previous-projection.json").write_text(
        json.dumps(previous), encoding="utf-8"
    )
    if max_pages is not None:
        run.team["max_pages"] = max_pages
        (run.run_dir / "config.lock.json").write_text(
            json.dumps(run.team), encoding="utf-8"
        )
    return run


def add_mapping(run, ids, list_id="list0001", key=EARLIER_KEY):
    """An earlier iteration whose journal and rebuilt mapping name these ClickUp ids in this list."""
    events = []
    for n, task_id in enumerate(ids, 1):
        item, action = ["task", "coordinators", f"person{n}"], f"1:p-{n:02d}"
        events.append(intent(item, action, key, list=list_id))
        events.append(
            ev(
                "created",
                item,
                action,
                clickup_id=task_id,
                url=f"https://app.clickup.com/t/{task_id}",
                found_by="response",
            )
        )
    folder = iteration_dir(run.state_root, key)
    write_journal(folder, events)
    journal.rebuild(folder)


def ctask(task_id, kind="open", **extra):
    out = {
        "id": task_id,
        "name": f"Name of {task_id}",
        "parent": None,
        "url": f"https://app.clickup.com/t/{task_id}",
        "list": {"id": TARGET},
        "status": {"status": "to do", "type": kind},
        "date_closed": None,
        "assignees": [{"id": 9000201}, {"id": 9000202}],
        "creator": {"id": 9000203},
        "tags": [{"name": "sample-tag"}],
        "markdown_description": DESC,
    }
    out.update(extra)
    return out


def pages(*bodies):
    """The listing route: page ``i`` answers ``bodies[i]``; a page past the end is an empty one."""

    def answer(request):
        page = int(request["params"]["page"][0])
        return bodies[page] if page < len(bodies) else {"tasks": []}

    return {LISTING: answer}


def by_id(answers):
    """The ``GET /task/{id}`` route: ``answers`` maps an id to a task dict or a ``Response``."""

    def answer(request):
        return answers[request["path"].rsplit("/", 1)[1]]

    return {("GET", "/task/{task_id}"): answer}


def gh_issue(state_word="closed", reason="completed", repo=WEB, number=1):
    return {
        "state": state_word,
        "state_reason": reason,
        "number": number,
        "html_url": f"https://github.com/{repo}/issues/{number}",
        "repository_url": f"https://api.github.com/repos/{repo}",
        "assignees": [{"login": "sample-login"}],
    }


class Gh:
    """The fake runner of the GitHub reader: serves ``answers`` by the path word of the argv and records every argv."""

    def __init__(self, answers=None):
        self.answers = answers or {}
        self.calls = []

    def __call__(self, argv, **kwargs):
        self.calls.append(list(argv))
        answer = self.answers.get(argv[2])
        if answer is None:
            return SimpleNamespace(returncode=1, stdout="")
        return SimpleNamespace(returncode=0, stdout=json.dumps(answer))

    def paths(self):
        return [argv[2] for argv in self.calls]


def setup(tmp_path, capsys, routes, gh=None, forced=None, **make):
    run = make_run(tmp_path, **make)
    fake = FakeClickUp(routes=routes, forced=forced)
    return run, VerbRunner(tmp_path, capsys, fake=fake, gh=gh)


def go(runner, run):
    return runner.run("read", "--run", str(run.run_dir))


def live(run, name):
    return json.loads((run.run_dir / "live" / name).read_text("utf-8"))


def rows(run, number=1):
    return {t["id"]: t for t in live(run, f"clickup-{number}.json")["tasks"]}


def live_files(run):
    return sorted(p.name for p in (run.run_dir / "live").iterdir())


def listing_calls(runner):
    return [
        r for r in runner.fake.calls("GET") if r["path"] == f"/team/{WORKSPACE}/task"
    ]


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def stopped(done, code):
    assert done.line.startswith(f"ITERCLICK read stop code={code}"), done.out
    assert done.code == exit_of(code)


# ---------------------------------------------------------------- where a listing ends
def test_a_listing_ended_by_last_page_is_complete(tmp_path, capsys):
    routes = pages(
        {"tasks": [ctask("task0101"), ctask("task0102")], "last_page": False},
        {"tasks": [ctask("task0103")], "last_page": True},
        {"tasks": [ctask("task0199")]},  # a third page is never asked for
    )
    run, runner = setup(tmp_path, capsys, routes)
    done = go(runner, run)
    assert done.code == 0
    assert done.line == (
        "ITERCLICK read ok generation=1 tasks=3 direct=0 missing=0 inaccessible=0 stories=0 github_failed=0"
    )
    assert sorted(rows(run)) == ["task0101", "task0102", "task0103"]
    assert [r["params"]["page"] for r in listing_calls(runner)] == [["0"], ["1"]]


def test_a_listing_with_no_flag_ended_by_an_empty_page_is_complete(tmp_path, capsys):
    routes = pages({"tasks": [ctask("task0101")]}, {"tasks": []})
    run, runner = setup(tmp_path, capsys, routes)
    done = go(runner, run)
    assert (done.code, done.line.split()[2]) == (0, "ok")
    assert list(rows(run)) == ["task0101"]
    assert len(listing_calls(runner)) == 2


def test_a_short_page_without_the_flag_is_not_the_end(tmp_path, capsys):
    routes = pages(
        {"tasks": [ctask("task0101")]},  # one task: a short page, and no last_page flag
        {"tasks": [ctask("task0102")]},
        {"tasks": []},
    )
    run, runner = setup(tmp_path, capsys, routes)
    done = go(runner, run)
    assert done.code == 0 and " tasks=2 " in done.line
    assert len(listing_calls(runner)) == 3


@pytest.mark.parametrize("flag", [{}, {"last_page": False}])
def test_a_listing_stopped_by_the_cap_gives_the_page_cap_stop_and_plans_nothing(
    tmp_path, capsys, flag
):
    full = {"tasks": [ctask("task0101")], **flag}
    other = {"tasks": [ctask("task0102")], **flag}
    run, runner = setup(tmp_path, capsys, pages(full, other, full), max_pages=2)
    done = go(runner, run)
    stopped(done, "E-CLK-PAGE-CAP")
    assert done.code == 3
    assert len(listing_calls(runner)) == 2  # the cap is the config's max_pages
    assert live_files(run) == []  # nothing for the later steps to plan from
    assert state.read_state(run.run_dir)["stop"]["code"] == "E-CLK-PAGE-CAP"
    assert not (run.run_dir / "run.lock").exists()


# ---------------------------------------------------------------- when a task counts as closed
@pytest.mark.parametrize(
    "task, closed",
    [
        (ctask("task0101", kind="done"), True),
        (ctask("task0102", kind="closed"), True),
        (ctask("task0103", kind="open", date_closed="1798000000000"), True),
        (ctask("task0104", kind="custom"), False),
        (ctask("task0105", status={"status": "closed", "type": "open"}), False),
    ],
)
def test_a_task_reads_closed_by_its_status_type_or_date_closed_whichever_listing_returned_it(
    tmp_path, capsys, task, closed
):
    # the client marks ``closed`` itself; a lying ``closed`` key of the answer is never believed either
    lie = {**task, "closed": not closed}
    routes = {**pages({"tasks": [lie], "last_page": True}), **by_id({})}
    run, runner = setup(tmp_path, capsys, routes)
    assert go(runner, run).code == 0
    row = rows(run)[task["id"]]
    assert (row["closed"], row["read"]) == (closed, "listed")

    # the same task read directly, because it is mapped and no listing showed it, reads the same way
    add_mapping(run, [task["id"]])
    routes = {**pages({"tasks": [], "last_page": True}), **by_id({task["id"]: lie})}
    runner.fake.routes.update(routes)
    assert go(runner, run).code == 0
    row = rows(run, 2)[task["id"]]
    assert (row["closed"], row["read"]) == (closed, "direct")


# ---------------------------------------------------------------- mapped ids the listing does not show
def test_a_mapped_id_the_listing_lacks_is_read_directly_and_recorded_as_found_missing_or_inaccessible(
    tmp_path, capsys
):
    routes = {
        **pages({"tasks": [ctask("task0201")], "last_page": True}),
        **by_id(
            {
                "task0202": ctask("task0202", kind="done"),
                "task0203": Response({"err": "not found"}, 404),
                "task0204": Response({"err": "no access"}, 403),
            }
        ),
    }
    run, runner = setup(tmp_path, capsys, routes)
    add_mapping(run, ["task0201", "task0202", "task0203", "task0204"])
    done = go(runner, run)
    assert done.code == 0
    assert done.line == (
        "ITERCLICK read ok generation=1 tasks=1 direct=1 missing=1 inaccessible=1 stories=0 github_failed=0"
    )
    found = rows(run)
    assert {i: found[i]["read"] for i in found} == {
        "task0201": "listed",
        "task0202": "direct",
        "task0203": "missing",
        "task0204": "inaccessible",
    }
    assert found["task0202"]["closed"] is True
    assert set(found["task0203"]) == {
        "id",
        "read",
    }  # no field of a task nobody could read
    # a task the listing showed is not read again; the refused read asked GET /user, which answered
    assert runner.fake.paths("GET").count("/task/task0201") == 0
    assert runner.fake.paths("GET").count("/user") == 1
    assert sorted(p for p in runner.fake.paths("GET") if p.startswith("/task/")) == [
        "/task/task0202",
        "/task/task0203",
        "/task/task0204",
    ]


def test_the_search_scope_is_the_target_list_then_every_list_a_mapping_names(
    tmp_path, capsys
):
    run, runner = setup(
        tmp_path, capsys, pages({"tasks": [ctask("task0101")], "last_page": True})
    )
    add_mapping(run, ["task0301"], list_id="list0001", key=EARLIER_KEY)
    add_mapping(run, ["task0302"], list_id="list0002", key="sample-iteration-2")
    add_mapping(run, ["task0303"], list_id="list0001", key="sample-iteration-1")
    runner.fake.routes.update(
        by_id({i: ctask(i) for i in ("task0301", "task0302", "task0303")})
    )
    assert go(runner, run).code == 0
    asked = listing_calls(runner)[0]["params"]["list_ids[]"]
    assert asked == [TARGET, "list0001", "list0002"]
    assert live(run, "clickup-1.json")["scope"] == asked
    assert listing_calls(runner)[0]["path"] == f"/team/{WORKSPACE}/task"
    assert listing_calls(runner)[0]["params"]["include_closed"] == ["true"]
    assert listing_calls(runner)[0]["params"]["subtasks"] == ["true"]


def test_with_no_mapping_the_scope_is_the_target_list_alone(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": [], "last_page": True}))
    assert go(runner, run).code == 0
    assert listing_calls(runner)[0]["params"]["list_ids[]"] == [TARGET]


# ---------------------------------------------------------------- the snapshot of one task
def test_a_task_snapshot_holds_the_fields_of_the_design_and_never_the_description(
    tmp_path, capsys
):
    text = f"{DESC}\nSee https://github.com/{WEB}/issues/12 and https://github.com/{WEB}/issues/123.\n{LINE}\nlast"
    task = ctask(
        "task0101",
        kind="done",
        parent="task0100",
        date_closed="1798000000000",
        markdown_description=text,
        tags=[{"name": "sample-tag"}, {"name": "second"}],
    )
    run, runner = setup(tmp_path, capsys, pages({"tasks": [task], "last_page": True}))
    assert go(runner, run).code == 0
    assert rows(run)["task0101"] == {
        "id": "task0101",
        "read": "listed",
        "name": "Name of task0101",
        "parent": "task0100",
        "list": TARGET,
        "status": "to do",
        "status_type": "done",
        "date_closed": "1798000000000",
        "closed": True,
        "assignee_ids": [9000201, 9000202],
        "tags": ["sample-tag", "second"],
        "url": "https://app.clickup.com/t/task0101",
        "description_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "issue_links": [f"{WEB}#12", f"{WEB}#123"],
        "recovery_line": LINE,
        "creator_id": 9000203,
    }
    head = live(run, "clickup-1.json")
    assert (head["v"], head["generation"], head["workspace_id"]) == (1, 1, WORKSPACE)
    assert head["listed"] == 1 and head["max_pages"] == 20


def test_a_task_listed_twice_counts_once(tmp_path, capsys):
    page = {"tasks": [ctask("task0101"), ctask("task0101")], "last_page": True}
    run, runner = setup(tmp_path, capsys, pages(page))
    assert " tasks=1 " in go(runner, run).line
    assert list(rows(run)) == ["task0101"]


# ---------------------------------------------------------------- the GitHub reads
def test_the_github_state_of_every_story_of_both_iterations_is_read_once_and_a_failed_read_goes_on(
    tmp_path, capsys
):
    gh = Gh(
        {
            "repos/sample-org/web/issues/1": gh_issue(),
            "repos/sample-org/tools/issues/7": gh_issue(
                "open", None, "sample-org/tools", number=7
            ),
        }
    )
    run, runner = setup(
        tmp_path,
        capsys,
        pages({"tasks": [], "last_page": True}),
        gh=gh,
        plan_refs=[f"{WEB}#1", f"{WEB}#2"],
        previous_refs=[
            f"{WEB}#2",
            "sample-org/tools#7",
            None,
        ],  # a bare story has no ref and no read
    )
    done = go(runner, run)
    assert done.code == 0
    assert done.line.endswith("stories=3 github_failed=1")
    # one read of web#1 and of tools#7, three tries of web#2 (1 and 2 seconds apart), never the real program
    assert sorted(gh.paths()) == sorted(
        ["repos/sample-org/web/issues/1"]
        + ["repos/sample-org/web/issues/2"] * 3
        + ["repos/sample-org/tools/issues/7"]
    )
    assert all(argv[0] == "gh" and len(argv) == 3 for argv in gh.calls)
    assert runner.sleeps == [1, 2]
    assert live(run, "github-1.json")["stories"] == {
        f"{WEB}#1": {
            "read": "ok",
            "state": "closed",
            "state_reason": "completed",
            "repository": WEB,
            "number": 1,
            "url": f"https://github.com/{WEB}/issues/1",
            "assignees": ["sample-login"],
        },
        f"{WEB}#2": {"read": "failed"},
        "sample-org/tools#7": {
            "read": "ok",
            "state": "open",
            "state_reason": None,
            "repository": "sample-org/tools",
            "number": 7,
            "url": "https://github.com/sample-org/tools/issues/7",
            "assignees": ["sample-login"],
        },
    }
    # the ClickUp file is complete although a GitHub read failed
    assert live_files(run) == ["clickup-1.json", "github-1.json"]


# ---------------------------------------------------------------- generations
def test_a_second_call_writes_generation_2_and_keeps_generation_1(tmp_path, capsys):
    first = pages({"tasks": [ctask("task0101")], "last_page": True})
    run, runner = setup(
        tmp_path,
        capsys,
        first,
        gh=Gh({"repos/sample-org/web/issues/1": gh_issue()}),
        plan_refs=[f"{WEB}#1"],
    )
    assert go(runner, run).line.startswith("ITERCLICK read ok generation=1 ")
    kept = {n: (run.run_dir / "live" / n).read_bytes() for n in live_files(run)}
    runner.fake.routes.update(
        pages({"tasks": [ctask("task0101"), ctask("task0102")], "last_page": True})
    )
    assert go(runner, run).line.startswith("ITERCLICK read ok generation=2 ")
    assert live_files(run) == [
        "clickup-1.json",
        "clickup-2.json",
        "github-1.json",
        "github-2.json",
    ]
    assert {n: (run.run_dir / "live" / n).read_bytes() for n in kept} == kept
    assert sorted(rows(run, 1)) == ["task0101"]
    assert sorted(rows(run, 2)) == ["task0101", "task0102"]
    assert live(run, "clickup-2.json")["generation"] == 2


def test_a_run_with_a_half_written_generation_continues_after_it(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": [], "last_page": True}))
    (run.run_dir / "live" / "github-1.json").write_text("{}", encoding="utf-8")
    assert go(runner, run).line.startswith("ITERCLICK read ok generation=2 ")


# ---------------------------------------------------------------- the stops
def test_a_401_on_the_listing_is_the_auth_stop(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": []}), forced=[http(401)])
    stopped(go(runner, run), "E-CLK-AUTH")
    assert live_files(run) == []


def test_a_403_on_the_listing_is_the_auth_stop(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": []}), forced=[http(403)])
    stopped(go(runner, run), "E-CLK-AUTH")


def test_a_refused_read_of_a_mapped_task_while_the_token_is_refused_is_the_auth_stop(
    tmp_path, capsys
):
    routes = {
        **pages({"tasks": [], "last_page": True}),
        **by_id({"task0201": Response({"err": "no"}, 401)}),
        ("GET", "/user"): Response({"err": "no"}, 401),
    }
    run, runner = setup(tmp_path, capsys, routes)
    add_mapping(run, ["task0201"])
    stopped(go(runner, run), "E-CLK-AUTH")
    assert live_files(run) == []


def test_a_rate_limit_the_helper_does_not_absorb_is_the_rate_limit_stop_with_retry_after(
    tmp_path, capsys
):
    wait = {"X-RateLimit-Reset": str(int(NOW) + 5)}
    run, runner = setup(
        tmp_path,
        capsys,
        pages({"tasks": []}),
        forced=[
            http(429, **wait),
            http(429, **wait),
        ],  # the helper waits once and retries once
    )
    done = go(runner, run)
    stopped(done, "E-CLK-RATE-LIMITED")
    assert "retry_after=" in done.line
    assert runner.sleeps == [6.0]
    stop = state.read_state(run.run_dir)["stop"]
    assert stop["code"] == "E-CLK-RATE-LIMITED"
    assert stop["step"] == "S1" and stop["retry_after"].endswith("Z")
    assert live_files(run) == []


@pytest.mark.parametrize(
    "forced",
    [[http(500)], [http(404)], [http(400)]],
)
def test_any_other_failed_listing_read_is_the_read_stop(tmp_path, capsys, forced):
    run, runner = setup(tmp_path, capsys, pages({"tasks": []}), forced=forced)
    done = go(runner, run)
    stopped(done, "E-CLK-READ")
    assert f"reason=http_{forced[0].status}" in done.line
    assert live_files(run) == []


def test_a_listing_answer_that_is_not_json_is_the_read_stop(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": []}), forced=[BAD_BODY])
    stopped(go(runner, run), "E-CLK-READ")


def test_a_failed_direct_read_that_is_neither_refused_nor_missing_is_the_read_stop(
    tmp_path, capsys
):
    routes = {
        **pages({"tasks": [], "last_page": True}),
        **by_id({"task0201": Response({"err": "boom"}, 500)}),
    }
    run, runner = setup(tmp_path, capsys, routes)
    add_mapping(run, ["task0201"])
    done = go(runner, run)
    stopped(done, "E-CLK-READ")
    assert "reason=http_500" in done.line
    assert live_files(run) == []


def test_a_run_folder_without_its_previous_projection_stops_and_writes_nothing(
    tmp_path, capsys
):
    run, runner = setup(tmp_path, capsys, pages({"tasks": []}))
    (run.run_dir / "inputs" / "previous-projection.json").unlink()
    stopped(go(runner, run), "E-CLK-STATE-INVALID")
    assert runner.fake.requests == [] and live_files(run) == []


# ---------------------------------------------------------------- the record, the token, no write
def test_the_step_is_recorded_with_its_inputs_and_outputs(tmp_path, capsys):
    run, runner = setup(tmp_path, capsys, pages({"tasks": [], "last_page": True}))
    assert go(runner, run).code == 0
    step = state.read_state(run.run_dir)["steps"]["S1"]
    assert step["ended"] is True
    assert sorted(step["inputs"]) == [
        "config.lock.json",
        "inputs/plan-projection.json",
        "inputs/previous-projection.json",
    ]
    assert sorted(step["outputs"]) == ["live/clickup-1.json", "live/github-1.json"]
    assert " read ok step=S1" in (run.run_dir / "record.md").read_text("utf-8")


def test_no_file_written_and_nothing_printed_holds_the_token_or_any_description_text(
    tmp_path, capsys
):
    gh = Gh({"repos/sample-org/web/issues/1": gh_issue()})
    routes = {
        **pages({"tasks": [ctask("task0101"), ctask("task0102")], "last_page": True}),
        **by_id({"task0201": ctask("task0201")}),
    }
    run, runner = setup(tmp_path, capsys, routes, gh=gh, plan_refs=[f"{WEB}#1"])
    add_mapping(run, ["task0201"])
    done = go(runner, run)
    assert done.code == 0
    written = [p for p in tmp_path.rglob("*") if p.is_file()]
    assert any(p.name == "clickup-1.json" for p in written)
    for path in written:
        data = path.read_bytes()
        assert TOKEN.encode() not in data, path
        assert b"SENTINEL-DESCRIPTION-TEXT" not in data, path
    assert TOKEN not in done.out + done.err
    assert "SENTINEL-DESCRIPTION-TEXT" not in done.out + done.err
    # the digest stands in for the text
    assert (
        rows(run)["task0101"]["description_sha256"]
        == hashlib.sha256(DESC.encode("utf-8")).hexdigest()
    )


def test_the_verb_sends_only_get_requests_and_passes_no_write_entry_to_the_client(
    tmp_path, capsys, monkeypatch
):
    def refuse(self, writes):
        raise AssertionError("the read verb passed a write entry to the client")

    monkeypatch.setattr(iterclick.clickup_api.Client, "allow", refuse)
    routes = {
        **pages({"tasks": [ctask("task0101")], "last_page": True}),
        **by_id({"task0201": Response({"err": "no"}, 404)}),
    }
    run, runner = setup(tmp_path, capsys, routes)
    add_mapping(run, ["task0201"])
    assert go(runner, run).code == 0
    assert {r["method"] for r in runner.fake.requests} == {"GET"}
    assert runner.fake.writes() == []


def test_the_driver_registers_the_read_verb():
    assert "read" in iterclick.VERBS
    assert state.STEP_OF["read"] == "S1"
