"""The ``finish`` verb of ``scripts/iterclick.py`` (design 6 S9, 7 "How receipt.json is rebuilt", 11.2 and 12.3).

Every case runs the verbs through ``main`` (``verbs.VerbRunner``) on a run folder that the ``import``, ``read``, ``derive``
and ``preview`` verbs really made (``finish_kit.build``): a small made-up plan, a temporary state root, the fake ClickUp
transport and a fake planning ``worker`` verb that records its argv. ``finish`` makes GET requests only: the runner asserts
after every call that the fake saw no ``POST``, ``PUT`` or ``DELETE``, and the duplicate cases also look at the methods
the fake recorded. Every id, name and url is made up.
"""

import hashlib
import json
import re

import pytest

from . import planrun
from .fake_clickup import TIMEOUT, FakeClickUp, Response, http
from .finish_kit import DRIVER, DRIVER_PATH, Runner, build
from .journal_kit import ev as journal_ev
from .journal_kit import install_clock, intent
from .loader import SKILL, load_iterclick, load_lib
from .preview_kit import CERI, DESC, LISTING, TOKEN, ctask, imported
from .runs import (
    EARLIER_KEY,
    FOUR,
    OWN_KEY,
    RUN_ID,
    WEB,
    entry_four,
    make_import_run,
    task_route,
)
from .verbs import VerbRunner, listing

api = load_lib("clickup_api")
inputs = load_lib("inputs")
journal = load_lib("journal")
state = load_lib("state")
iterclick = load_iterclick()

DUPLICATE = "E-CLK-DUPLICATE-FOUND"
LATER = "1798000000000"  # a made-up creation time (milliseconds)
CERI_TASK, ALPHA_TASK = (
    "task0503",
    "task0501",
)  # the ids finish_kit gives the mapped items


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)


@pytest.fixture
def world(tmp_path, capsys, monkeypatch):
    return build(tmp_path, capsys, monkeypatch)


@pytest.fixture
def done_world(tmp_path, capsys, monkeypatch):
    """Every wanted item is made and listed: there is nothing to create or to approve."""
    return build(tmp_path, capsys, monkeypatch, map_all=True)


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def receipt_of(world):
    return json.loads((world.run_dir / "receipt.json").read_text("utf-8"))


def first_line(world):
    return (world.run_dir / "record.md").read_text("utf-8").split("\n", 1)[0]


def methods(world):
    return {r["method"] for r in world.fake.requests}


# ---------------------------------------------------------------- the outcomes
def test_a_preview_with_something_to_approve_ends_awaiting_approval_and_says_it_is_a_report_only(
    world,
):
    done = world.finish()
    assert done.code == 5, done.out
    assert done.line.startswith("ITERCLICK finish wait outcome=awaiting-approval ")
    block = done.block
    assert block["outcome"] == "awaiting-approval" and block["step"] == "S9"
    assert block["waits"] == ["preview approval"] and block["stop"] is None
    assert (
        "Approvals are not built in this version, so this preview is a report only"
        in block["escalations"]
    )
    assert block["codes"]["push"] and block["counts"]["create"] == 5
    assert block["next"] == (
        f"/sc:iteration-clickup --resume {RUN_ID} (read {world.run_dir / 'preview.md'} first)"
    )
    assert first_line(world) == "Status: incomplete"
    assert methods(world) == {"GET"}


def test_a_run_with_nothing_to_create_or_approve_is_complete(done_world):
    done = done_world.finish()
    assert done.code == 0, done.out
    assert done.line.startswith("ITERCLICK finish ok outcome=complete created=5 ")
    block = done.block
    assert block["outcome"] == "complete" and block["waits"] == []
    assert block["escalations"] == [] and block["next"] is None
    assert block["counts"]["unchanged"] == 5 and block["counts"]["create"] == 0
    assert first_line(done_world) == "Status: complete"
    # the first line is the only change a finish makes to the record: the rest was appended by the verbs
    record = (done_world.run_dir / "record.md").read_text("utf-8")
    assert record.splitlines()[-1].split()[1:3] == ["finish", "ok"]
    assert f'receipt="{done_world.run_dir / "receipt.json"}"' in record


def test_a_run_that_did_not_reach_every_step_is_partial_and_says_which_steps_are_open(
    world,
):
    state.record(world.run_dir, "preview", [], [], "stop", ended=False)
    done = world.finish()
    assert done.code == 1, done.out
    assert done.line.startswith("ITERCLICK finish ok outcome=partial ")
    assert done.block["outcome"] == "partial"
    assert any("Steps S4 have not finished" in e for e in done.block["escalations"])
    assert first_line(world) == "Status: incomplete"


def test_status_line_goes_back_to_incomplete_when_a_later_finish_is_not_complete(
    done_world,
):
    assert done_world.finish().code == 0
    assert first_line(done_world) == "Status: complete"
    state.record(done_world.run_dir, "preview", [], [], "stop", ended=False)
    assert done_world.finish().code == 1
    assert first_line(done_world) == "Status: incomplete"


def own_events(world):
    """The own journal as plain events (without the keys ``write_journal`` fills in), for a test that rewrites it."""
    return [
        {k: v for k, v in e.items() if k not in ("v", "at")}
        for e in journal.events(world.run.iteration_dir)
    ]


def test_an_item_that_is_unknown_is_named_in_the_result_and_the_escalations_and_not_in_the_receipt(
    done_world,
):
    key = ["task", "alpha", "rhea"]
    events = [e for e in own_events(done_world) if e["item_key"] != key]
    events += [
        intent(key, "2:p-09", OWN_KEY),
        journal_ev("unknown", key, "2:p-09", reason="intent-without-result"),
    ]
    done_world.kit.own_journal(events)
    done = done_world.finish()
    assert done.code == 1, done.out
    block = done.block
    assert block["counts"]["unknown"] == 1
    assert any(
        "task alpha rhea" in e and "no answer" in e for e in block["escalations"]
    )
    assert len(receipt_of(done_world)["created"]) == 4
    result = (done_world.run_dir / "result.md").read_text("utf-8")
    assert "# unknown: task alpha rhea has no ClickUp id" in result


# ---------------------------------------------------------------- the duplicate scan (design 11.2, S9)
def mine(event):
    """An event of this run (the builders of ``journal_kit`` give every event another run id)."""
    return {**event, "run": RUN_ID}


def line_of(world, key):
    team = world.run.team["team_slug"]
    person = key[2] if len(key) > 2 else None
    return journal.recovery_line(team, OWN_KEY, key[0], key[1], person)


def add_twin(world, task_id="task0599", **extra):
    """A task a person made by hand with the exact name and parent of the mapped item of Ceri's task."""
    item = world.kit.item(CERI)
    world.listed.append(
        ctask(
            task_id, name=item["name"], parent=ALPHA_TASK, date_created=LATER, **extra
        )
    )


def test_an_item_found_twice_and_two_tasks_carrying_one_recovery_line_are_duplicates_and_nothing_is_deleted(
    done_world,
):
    add_twin(done_world)
    line = line_of(done_world, ["task", "gamma", "ceri"])
    for task_id in ("task0601", "task0602"):
        done_world.listed.append(
            ctask(task_id, name="Made twice", text=line, date_created=LATER)
        )
    before = len(done_world.fake.requests)
    done = done_world.finish()
    assert done.code == 1, done.out
    assert done.line.startswith(
        "ITERCLICK finish ok outcome=partial created=5 closed=0 changed=0 duplicates=2 "
    )
    block = done.block
    assert block["outcome"] == "partial" and block["stop"] is None
    found = [e for e in block["escalations"] if e.startswith(DUPLICATE)]
    assert len(found) == 2
    assert "task alpha ceri exists 2 times" in found[0]
    assert "task gamma ceri exists 2 times" in found[1]
    for sentence in found:
        assert "Close one of them with a comment" in sentence
        assert "do not delete it" in sentence
        assert "https://app.clickup.com/t/" in sentence
    # nothing was deleted or written: one listing and GET reads only
    calls = done_world.fake.requests[before:]
    assert {r["method"] for r in calls} == {"GET"}
    assert len([r for r in calls if r["path"].endswith("/task")]) == 1
    assert done_world.fake.writes() == []
    duplicates = receipt_of(done_world)["duplicates"]
    assert [d["item_key"] for d in duplicates] == [
        ["task", "alpha", "ceri"],
        ["task", "gamma", "ceri"],
    ]
    assert {d["iteration_key"] for d in duplicates} == {OWN_KEY}
    assert [t["clickup_id"] for t in duplicates[0]["tasks"]] == [CERI_TASK, "task0599"]
    assert [t["clickup_id"] for t in duplicates[1]["tasks"]] == ["task0601", "task0602"]
    assert duplicates[1]["tasks"][0] == {
        "clickup_id": "task0601",
        "url": "https://app.clickup.com/t/task0601",
        "created_at": "2026-12-23T04:26:40Z",
    }
    result = (done_world.run_dir / "result.md").read_text("utf-8")
    assert "# duplicate: task gamma ceri of iteration " in result
    assert first_line(done_world) == "Status: incomplete"
    assert len(done_world.driver_calls()) == 1  # the cleanup, and nothing else


def test_a_task_that_an_items_duplicates_already_names_is_not_reported_again(
    done_world,
):
    add_twin(done_world)
    events = own_events(done_world) + [
        journal_ev(
            "duplicate", CERI, "ruling:1", duplicate_id="task0599", quoted="keep one"
        )
    ]
    done_world.kit.own_journal(events)
    done = done_world.finish()
    assert done.code == 0, done.out
    assert done.block["outcome"] == "complete"
    assert receipt_of(done_world)["duplicates"] == []


@pytest.mark.parametrize("journaled", [False, True])
def test_two_tasks_with_one_recovery_line_are_reported_unless_the_second_is_in_the_items_duplicates(
    done_world, journaled
):
    line = line_of(done_world, CERI)
    for (
        row
    ) in done_world.listed:  # the mapped task carries the line, as the push wrote it
        if row["id"] == CERI_TASK:
            row["markdown_description"] += "\n" + line
    done_world.listed.append(ctask("task0599", name="Made twice", text=line))
    if journaled:
        done_world.kit.own_journal(
            own_events(done_world)
            + [journal_ev("duplicate", CERI, "ruling:1", duplicate_id="task0599")]
        )
    done = done_world.finish()
    assert done.code == (0 if journaled else 1), done.out
    assert len(receipt_of(done_world)["duplicates"]) == (0 if journaled else 1)


def test_a_duplicate_a_person_closed_is_not_reported_again(done_world):
    add_twin(done_world, status={"status": "Closed", "type": "closed"})
    done = done_world.finish()
    assert done.code == 0, done.out
    assert receipt_of(done_world)["duplicates"] == []


def test_a_task_of_another_iterations_item_with_the_same_name_is_not_a_twin(done_world):
    add_twin(done_world, "task0599")
    old = ["legacy", "task0599"]
    done_world.kit.earlier_journal([imported(old, "task0599")], key=EARLIER_KEY)
    done = done_world.finish()
    assert done.code == 0, done.out
    assert receipt_of(done_world)["duplicates"] == []


# ---------------------------------------------------------------- the cleanup form of the planning worker verb
def test_the_cleanup_form_runs_once_with_this_runs_folder_and_nothing_else_of_the_driver(
    done_world,
):
    assert done_world.driver_calls() == []
    assert done_world.finish().code == 0
    calls = done_world.driver_calls()
    assert len(calls) == 1
    assert calls[0]["mode"] == "cleanup" and calls[0]["token_in_env"] is False
    assert calls[0]["argv"] == [
        "worker",
        "--cleanup",
        "--caller-run",
        str(done_world.run_dir),
    ]
    assert len(done_world.driver.calls) == 1


def test_a_cleanup_that_fails_is_a_note_and_never_a_stop(done_world, monkeypatch):
    monkeypatch.setenv("FAKE_DRIVER_CLEANUP", "refused")
    done = done_world.finish()
    assert done.code == 0 and done.block["outcome"] == "complete", done.out
    result = (done_world.run_dir / "result.md").read_text("utf-8")
    assert (
        "# cleanup: the worker verb's cleanup form did not finish (cause refused)"
        in result
    )


def test_a_blocked_run_is_cleaned_up_and_then_refused_with_the_block_as_the_stop(
    done_world,
):
    current = state.read_state(done_world.run_dir)
    current["blocked"] = {"code": "E-CLK-WORKER-STALLED", "cause": "install-changed"}
    state._write_state(done_world.run_dir, current)
    done = done_world.finish()
    assert (
        done.line
        == "ITERCLICK finish stop code=E-CLK-WORKER-STALLED cause=install-changed"
    )
    assert done.code == exit_of("E-CLK-WORKER-STALLED")
    assert done.block["outcome"] == "stopped"
    assert done.block["next"].startswith("/sc:iteration-clickup --plan-run ")
    assert [c["mode"] for c in done_world.driver_calls()] == ["cleanup"]
    assert not (done_world.run_dir / "receipt.json").exists()
    assert not (done_world.run_dir / "run.lock").exists()


def test_a_stop_while_listing_still_runs_the_cleanup_once(done_world):
    done_world.fake.routes[LISTING] = Response({"err": "Token invalid"}, 401)
    done = done_world.finish()
    assert done.code == exit_of("E-CLK-AUTH")
    assert done.line == "ITERCLICK finish stop code=E-CLK-AUTH step=finish"
    assert done.block["outcome"] == "stopped" and done.block["stop"] == "E-CLK-AUTH"
    assert [c["mode"] for c in done_world.driver_calls()] == ["cleanup"]
    assert not (done_world.run_dir / "receipt.json").exists()
    assert state.read_state(done_world.run_dir)["steps"]["S9"]["ended"] is False


# ---------------------------------------------------------------- the listing
def test_finish_takes_one_listing_of_the_whole_scope_and_reads_nothing_else(done_world):
    before = len(done_world.fake.requests)
    assert done_world.finish().code == 0
    calls = done_world.fake.requests[before:]
    assert [(r["method"], r["path"].rsplit("/", 1)[-1]) for r in calls] == [
        ("GET", "task")
    ]
    assert calls[0]["params"]["include_closed"] == ["true"]
    assert calls[0]["params"]["subtasks"] == ["true"]
    assert calls[0]["params"]["page"] == ["0"]


def test_a_listing_stopped_by_the_page_cap_is_a_note_in_the_result_and_never_a_stop(
    done_world,
):
    # every page holds tasks and none has the last_page flag: the listing cannot end within max_pages
    done_world.fake.routes[LISTING] = lambda request: {"tasks": list(done_world.listed)}
    done = done_world.finish()
    assert done.code == 0, done.out
    assert done.line.endswith("scan=incomplete") and done.block["stop"] is None
    result = (done_world.run_dir / "result.md").read_text("utf-8")
    assert (
        "# scan incomplete: the listing stopped at the page cap (max_pages=20)"
        in result
    )
    assert "E-CLK-PAGE-CAP" not in done.out + result
    assert len(receipt_of(done_world)["created"]) == 5  # the receipt is still built


# ---------------------------------------------------------------- S9 stops on a rate limit and on a failed read
# Only the page cap is a note at S9. A rate limit the helper cannot absorb and a failed read are stops, as at every other
# step; these tests run the verb against a fake transport (no live call) and pin what the driver really does.
# far later than the runner's made-up now, so the helper does not wait and stops
FAR_RESET = {"X-RateLimit-Reset": "1900000000"}


def _stopped_at_s9(world, code, answer):
    world.fake.forced = [answer]
    done = world.finish()
    assert done.line.startswith(f"ITERCLICK finish stop code={code} step=finish"), (
        done.out
    )
    assert done.code == exit_of(code)
    assert done.block["outcome"] == "stopped" and done.block["stop"] == code
    assert "scan=incomplete" not in done.line  # not the page cap note
    assert not (world.run_dir / "receipt.json").exists()
    assert first_line(world) != "Status: complete"
    assert [c["mode"] for c in world.driver_calls()] == ["cleanup"]
    assert methods(world) == {"GET"}


def test_a_rate_limit_the_helper_cannot_absorb_stops_finish_and_is_not_a_scan_note(
    done_world,
):
    _stopped_at_s9(done_world, "E-CLK-RATE-LIMITED", http(429, **FAR_RESET))


def test_a_failed_read_stops_finish_and_is_not_a_scan_note(done_world):
    _stopped_at_s9(done_world, "E-CLK-READ", TIMEOUT)


@pytest.mark.parametrize("code", ["E-CLK-RATE-LIMITED", "E-CLK-READ"])
def test_the_data_gives_these_two_s9_codes_the_kind_stop_and_no_s9_note(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    entry = next(c for c in table["codes"] if c["code"] == code)
    assert entry["kind"] == "stop" and "note_in_s9" not in entry


def test_the_data_keeps_the_s9_note_on_the_page_cap_only():
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    assert [c["code"] for c in table["codes"] if "note_in_s9" in c] == [
        "E-CLK-PAGE-CAP"
    ]


# ---------------------------------------------------------------- the receipt
def test_the_receipt_holds_ids_links_names_and_issue_keys_and_no_text_and_no_token(
    done_world,
):
    assert done_world.finish().code == 0
    path = done_world.run_dir / "receipt.json"
    receipt = json.loads(path.read_text("utf-8"))
    assert list(receipt) == [
        "list_id",
        "source",
        "run",
        "due",
        "status",
        "created",
        "closed",
        "changed",
        "duplicates",
    ]
    facts = json.loads((done_world.run_dir / "facts.json").read_text("utf-8"))
    assert receipt["run"] == RUN_ID and receipt["status"] == "to do"
    assert receipt["due"] == facts["iteration"]["end"]
    assert receipt["source"] == {
        "plan_run": str(done_world.plan_run),
        "plan_hash": state.read_state(done_world.run_dir)["plan_hash"],
    }
    assert receipt["closed"] == [] and receipt["changed"] == []
    created = receipt["created"]
    assert [
        c["item_key"] for c in created
    ] == [  # features first, each followed by its tasks
        ["feature", "alpha"],
        ["task", "alpha", "ceri"],
        ["task", "alpha", "rhea"],
        ["feature", "beta"],
        ["task", "beta", "wren"],
    ]
    assert all(
        set(c)
        == {
            "clickup_id",
            "url",
            "name",
            "parent",
            "assignees",
            "issues",
            "type",
            "item_key",
            "assignee_ids",
        }
        for c in created
    )
    assert [c["type"] for c in created] == [
        "story",
        "subtask",
        "subtask",
        "story",
        "subtask",
    ]
    ceri = created[1]
    assert ceri["parent"] == ALPHA_TASK and ceri["assignees"] == ["Ceri"]
    assert ceri["issues"] == done_world.kit.item(CERI)["issues"]
    assert ceri["url"] == f"https://app.clickup.com/t/{CERI_TASK}"
    assert created[0]["parent"] is None and created[0]["assignees"] == []
    assert [c["issues"] for c in created if c["type"] == "story"] == [[], []]
    # no description text and no token anywhere in what this verb wrote, and no temporary file is left
    for file in done_world.run_dir.rglob("*"):
        if file.is_file():
            data = file.read_bytes()
            assert DESC.encode() not in data and TOKEN.encode() not in data, file
    assert list(done_world.run_dir.glob("*.tmp")) == []
    # a receipt this skill wrote imports as one: the reader of receipt_imports takes it
    read = inputs.read_receipt(path, WEB)
    assert [e["clickup_id"] for e in read["entries"]] == [
        c["clickup_id"] for c in created
    ]
    assert sum(len(e["issues"]) for e in read["entries"]) == sum(
        len(c["issues"]) for c in created
    )


def test_closed_and_changed_hold_what_this_run_verified_in_either_iteration(
    done_world,
):
    old, other = ["legacy", "task0901"], ["legacy", "task0902"]
    comment_sha, close_sha = "cd" * 32, "ef" * 32
    pair = {"list": "list0001", "name": "An old item", "attempt": 1}
    earlier = [
        mine(imported(old, "task0901", name="An old item")),
        mine(
            journal_ev(
                "intent", old, "1:r-01", op="comment", sent_sha256=comment_sha, **pair
            )
        ),
        mine(journal_ev("verified", old, "1:r-01")),
        mine(
            journal_ev(
                "intent", old, "1:r-05", op="close", sent_sha256=close_sha, **pair
            )
        ),
        mine(journal_ev("verified", old, "1:r-05")),
        # a close of another run does not belong to this receipt
        imported(other, "task0902", name="Another old item"),
        journal_ev(
            "intent", other, "1:r-02", op="close", sent_sha256=close_sha, **pair
        ),
        journal_ev("verified", other, "1:r-02"),
    ]
    done_world.kit.earlier_journal(earlier, key=EARLIER_KEY)
    done_world.kit.own_journal(
        own_events(done_world)
        + [
            mine(
                journal_ev(
                    "intent",
                    CERI,
                    "1:r-03",
                    op="update-text",
                    sent_sha256=close_sha,
                    **pair,
                )
            ),
            mine(journal_ev("verified", CERI, "1:r-03")),
            journal_ev("duplicate", CERI, "ruling:1", duplicate_id="task0599"),
            mine(
                journal_ev(
                    "intent",
                    CERI,
                    "1:r-04",
                    op="close",
                    duplicate_id="task0599",
                    sent_sha256=close_sha,
                    url="https://app.clickup.com/t/task0599",
                    **{**pair, "name": "Made twice"},
                )
            ),
            mine(journal_ev("verified", CERI, "1:r-04", duplicate_id="task0599")),
        ]
    )
    done = done_world.finish()
    assert done.code == 0, done.out
    assert " closed=2 changed=1 " in done.line
    receipt = receipt_of(done_world)
    at = "2027-01-04T09:30:12Z"
    assert receipt["closed"] == [
        {
            "clickup_id": "task0901",
            "url": "https://app.clickup.com/t/task0901",
            "name": "An old item",
            "iteration_key": EARLIER_KEY,
            "at": at,
            "comment_sha256": comment_sha,
        },
        {
            "clickup_id": "task0599",
            "url": "https://app.clickup.com/t/task0599",
            "name": "Made twice",
            "iteration_key": OWN_KEY,
            "at": at,
            "comment_sha256": None,
        },
    ]
    assert receipt["changed"] == [
        {
            "clickup_id": CERI_TASK,
            "url": f"https://app.clickup.com/t/{CERI_TASK}",
            "kind": "update-text",
            "at": at,
        }
    ]
    assert (
        len(receipt["created"]) == 5
    )  # the old items belong to the earlier iteration's receipt


def test_the_receipt_of_a_run_that_was_resumed_equals_the_receipt_of_an_uninterrupted_run(
    done_world, tmp_path, monkeypatch
):
    assert done_world.finish().code == 0
    path = done_world.run_dir / "receipt.json"
    reference = path.read_bytes()
    path.unlink()
    real = state._atomic_write

    def crash(target, text):
        if (
            target.name == "receipt.json"
        ):  # the host goes away with a half-written temporary file
            target.with_name("receipt.json.tmp").write_text(text[:30], encoding="utf-8")
            raise OSError("the host went away")
        return real(target, text)

    monkeypatch.setattr(state, "_atomic_write", crash)
    crashed = done_world.finish()
    assert (
        crashed.code == 1 and crashed.line == "ITERCLICK finish stop reason=unexpected"
    )
    monkeypatch.setattr(state, "_atomic_write", real)
    assert not path.exists() and path.with_name("receipt.json.tmp").exists()
    team = tmp_path / "team.json"
    team.write_bytes((done_world.run_dir / "config.lock.json").read_bytes())
    resumed = done_world.runner.run("resume", "--run-id", RUN_ID, "--config", str(team))
    assert resumed.code == 0 and " next=finish " in resumed.line, resumed.out
    assert done_world.finish().code == 0
    assert path.read_bytes() == reference
    assert list(done_world.run_dir.glob("*.tmp")) == []


def test_an_imported_iteration_4_shaped_receipt_gives_a_receipt_of_17_created_entries(
    tmp_path, capsys, monkeypatch
):
    monkeypatch.setenv("FAKE_DRIVER_LOG", str(tmp_path / "driver.log"))
    plan_run = planrun.build_iteration4_shaped(tmp_path / "plan-run")
    plan = inputs.plan_projection(plan_run, planrun.ITERATION["id"])
    run = make_import_run(tmp_path, plan, plan_run, [entry_four()])
    run.team["planning_scripts"] = DRIVER_PATH
    (run.run_dir / "config.lock.json").write_text(json.dumps(run.team), "utf-8")
    fake = FakeClickUp(
        routes={
            **task_route([inputs.read_receipt(FOUR, WEB)]),
            LISTING: {"tasks": [], "last_page": True},
        }
    )
    runner = VerbRunner(tmp_path, capsys, fake=fake, gh=Runner())
    folder = runner.home / ".claude" / "skills" / "fake-plan" / "scripts"
    folder.mkdir(parents=True)
    (folder / "driver.py").write_text(DRIVER, encoding="utf-8")
    directory = str(run.run_dir)
    assert runner.run("import", "--run", directory).code == 0
    done = runner.run("finish", "--run", directory)
    assert done.code == 1, done.out  # the other steps of the run were not made here
    receipt = json.loads((run.run_dir / "receipt.json").read_text("utf-8"))
    created = receipt["created"]
    assert len(created) == 17
    assert [c["type"] for c in created].count("story") == 5
    assert sum(len(c["issues"]) for c in created) == 129
    assert (
        created[0]["type"] == "story"
    )  # a feature, then its tasks, in the order the push makes them
    latest = None
    for entry in created:
        latest = entry["clickup_id"] if entry["type"] == "story" else latest
        assert entry["type"] == "story" or entry["parent"] == latest
    # the planning config's names, not the longer names the hand-made receipt holds
    assert {c["assignees"][0] for c in created if c["type"] == "subtask"} == {
        "Ceri",
        "Rhea",
        "Wren",
    }
    assert [
        e["clickup_id"]
        for e in inputs.read_receipt(run.run_dir / "receipt.json", WEB)["entries"]
    ] == [c["clickup_id"] for c in created]


def test_the_receipt_template_has_exactly_the_nine_markers_of_the_receipt():
    text = (SKILL / "templates" / "build" / "receipt.json").read_text("utf-8")
    assert sorted(re.findall(r"\{\{([A-Z_]+)\}\}", text)) == sorted(
        [
            "LIST_ID",
            "SOURCE",
            "RUN",
            "DUE",
            "STATUS",
            "CREATED",
            "CLOSED",
            "CHANGED",
            "DUPLICATES",
        ]
    )
    assert chr(0x2014) not in text and chr(0x2013) not in text


# ---------------------------------------------------------------- the locks and what finish writes
def test_finish_takes_the_run_lock_when_no_verb_of_the_invocation_holds_it_and_releases_it(
    done_world,
):
    assert not (done_world.run_dir / "run.lock").exists()
    assert done_world.finish().code == 0
    assert not (done_world.run_dir / "run.lock").exists()


def test_finish_releases_the_lock_an_earlier_verb_of_the_invocation_took(
    done_world, tmp_path
):
    team = tmp_path / "team.json"
    team.write_bytes((done_world.run_dir / "config.lock.json").read_bytes())
    resumed = done_world.runner.run("resume", "--run-id", RUN_ID, "--config", str(team))
    assert resumed.code == 0
    assert state.held_lock(done_world.run_dir / "run.lock")["form"] == "resume"
    assert done_world.finish().code == 0
    assert not (done_world.run_dir / "run.lock").exists()


def test_finish_never_removes_a_lock_it_did_not_take(done_world, monkeypatch):
    foreign = {
        "run": RUN_ID,
        "verb": "finish",
        "form": "resume",
        "host": "another-host",
        "started": "2027-01-01T00:00:00Z",
    }
    real = iterclick._duplicate_scan

    def scan(
        *args, **kwargs
    ):  # another invocation takes the lock over while this one runs
        found = real(*args, **kwargs)
        (done_world.run_dir / "run.lock").write_text(json.dumps(foreign), "utf-8")
        return found

    monkeypatch.setattr(iterclick, "_duplicate_scan", scan)
    assert done_world.finish().code == 0
    held = state.held_lock(done_world.run_dir / "run.lock")
    assert held is not None and held["host"] == "another-host"


def test_finish_changes_nothing_in_clickup_and_removes_nothing_in_the_run_folder(
    world,
):
    before = dict(listing(world.run_dir))
    assert world.finish().code == 5
    after = dict(listing(world.run_dir))
    assert set(before) <= set(after)
    assert set(after) - set(before) == {"receipt.json", "result.md"} - set(before)
    assert methods(world) == {"GET"} and world.fake.writes() == []


def test_the_step_end_records_the_receipt_as_an_output(done_world):
    assert done_world.finish().code == 0
    step = state.read_state(done_world.run_dir)["steps"]["S9"]
    path = done_world.run_dir / "receipt.json"
    assert step["ended"] is True
    assert step["outputs"] == {
        "receipt.json": hashlib.sha256(path.read_bytes()).hexdigest()
    }
    assert set(step["inputs"]) == {
        "config.lock.json",
        "facts.json",
        "inputs/plan-projection.json",
    }
    assert state.stale(done_world.run_dir) is None  # every step of the run is current
