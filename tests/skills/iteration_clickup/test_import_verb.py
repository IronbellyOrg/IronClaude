"""The ``import`` verb of ``scripts/iterclick.py`` (design 6, S0 step 10, and design 7).

Every case runs the verb through ``main`` (``verbs.VerbRunner``) on a made-up run folder (``runs.py``), a temporary state
root and the fake ClickUp transport, which serves ``GET /task/{id}`` from the receipt fixtures. The runner asserts after
each call that the fake saw no ``POST``, ``PUT`` or ``DELETE``; the cases here also show what the verb read. Nothing
reaches a real ClickUp, a real home folder or a real state folder.
"""

import hashlib
import json
from pathlib import Path

import pytest

from . import planrun
from .fake_clickup import FakeClickUp, Response
from .journal_kit import install_clock
from .loader import load_lib
from .runs import (
    EARLIER_KEY,
    FOUR,
    OWN_KEY,
    RUN_ID,
    TEAM,
    THREE,
    WEB,
    entry_four,
    entry_three,
    make_import_run,
    task_route,
)
from .verbs import VerbRunner

inputs = load_lib("inputs")
journal = load_lib("journal")
state = load_lib("state")

TOKEN = "sentinel-made-up-token"
UNMATCHED = "E-CLK-IMPORT-UNMATCHED"
OK_FOUR = "ITERCLICK import ok imported=17 skipped=0 unmatched=0"


class Crash(Exception):
    """A made-up failure that stops the verb between two events."""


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


def receipts(*paths):
    return [inputs.read_receipt(p, WEB) for p in paths]


def setup(tmp_path, capsys, plan, plan_run, imports, paths=(FOUR,), overrides=None):
    """A run with these imports and a runner whose fake serves the receipts at ``paths``."""
    run = make_import_run(tmp_path, plan, plan_run, imports)
    fake = FakeClickUp(routes=task_route(receipts(*paths), overrides))
    return run, VerbRunner(tmp_path, capsys, fake=fake)


def go(runner, run):
    return runner.run("import", "--run", str(run.run_dir))


def journal_bytes(run, key=OWN_KEY):
    return (run.state_root / key / "journal.jsonl").read_bytes()


def events(run, key=OWN_KEY):
    return journal.events(run.state_root / key)


def mapping(run, key=OWN_KEY):
    return json.loads((run.state_root / key / "mapping.json").read_text("utf-8"))


def edited_receipt(tmp_path, source, change):
    data = json.loads(Path(source).read_text("utf-8"))
    change(data)
    path = tmp_path / "edited-receipt.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def writer_free(run):
    """After a verb that ends well: the writer lock is gone (the run lock stays until a verb that ends the invocation)."""
    assert not (run.state_root / "writer.lock").exists()


def no_lock_left(run):
    """After a stop or a wait: neither lock of this invocation is left."""
    writer_free(run)
    assert not (run.run_dir / "run.lock").exists()


def said(done):
    """The first four words of the line: ``ITERCLICK import <status> code=<code>``; the extra fields are not compared."""
    return " ".join(done.line.split()[:4])


# ---------------------------------------------------------------- the two receipts
def test_the_iteration_4_shaped_receipt_imports_as_the_runs_own_iteration(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    done = go(runner, run)
    assert (done.code, done.line) == (0, OK_FOUR)
    assert done.block_text == ""  # an import that goes well prints no block
    found = mapping(run)
    assert (found["origin"], found["iteration"]["key"]) == ("imported", OWN_KEY)
    assert (
        found["imported_from"]["sha256"]
        == hashlib.sha256(FOUR.read_bytes()).hexdigest()
    )
    kinds = sorted(i["kind"] for i in found["items"])
    assert kinds == ["feature"] * 5 + ["task"] * 12
    assert sum(len(i["issues"]) for i in found["items"]) == 129
    assert {tuple(i["item_key"]) for i in found["items"] if i["kind"] == "task"} == {
        ("task", t["feature"], t["person"]) for t in plan["tasks"]
    }
    # one GET for each listed task and nothing else; the iteration was already in the index
    wanted = [e["clickup_id"] for e in receipts(FOUR)[0]["entries"]]
    assert runner.fake.paths() == [f"/task/{i}" for i in wanted]
    assert {r["method"] for r in runner.fake.requests} == {"GET"}
    assert len(state.read_index(run.state_root)) == 1
    writer_free(run)


def test_the_iteration_3_shaped_receipt_imports_as_an_earlier_iteration_and_joins_the_index(
    tmp_path, capsys, plan, plan_run
):
    entry = entry_three()
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry], (THREE,))
    done = go(runner, run)
    assert (done.code, done.line) == (
        0,
        "ITERCLICK import ok imported=3 skipped=0 unmatched=0",
    )
    line = state.read_index(run.state_root)[-1]
    assert (line["ev"], line["iteration_id"], line["key"]) == (
        "imported",
        "iter-three",
        EARLIER_KEY,
    )
    assert line["receipt_sha256"] == hashlib.sha256(THREE.read_bytes()).hexdigest()
    assert (line["handoff"], line["title"]) == (entry["handoff"], "Iteration 3")
    found = mapping(run, EARLIER_KEY)
    assert found["iteration"]["id"] == "iter-three"
    items = {i["clickup_id"]: i for i in found["items"]}
    assert {i["kind"] for i in items.values()} == {"legacy-parent", "legacy-task"}
    assert (len(items["task0302"]["issues"]), len(items["task0303"]["issues"])) == (
        12,
        2,
    )
    # a bare 552 took the default repository, because the handoff has an unprefixed story file 552
    assert f"{WEB}#552" in items["task0302"]["issues"]
    assert set(items["task0302"]["repo_sources"].values()) == {"default-repo"}
    assert not (
        run.iteration_dir / "journal.jsonl"
    ).exists()  # the run's own iteration is untouched
    writer_free(run)


def test_both_receipts_import_in_one_run_in_the_order_of_the_team_file(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(
        tmp_path,
        capsys,
        plan,
        plan_run,
        [entry_three(), entry_four()],
        (THREE, FOUR),
    )
    done = go(runner, run)
    assert done.line == "ITERCLICK import ok imported=20 skipped=0 unmatched=0"
    assert [e["iteration_id"] for e in state.read_index(run.state_root)] == [
        "iter-four",
        "iter-three",
    ]
    assert len(mapping(run, EARLIER_KEY)["items"]) == 3
    assert len(mapping(run)["items"]) == 17


def test_the_run_records_its_step_and_the_files_it_read(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    go(runner, run)
    step = state.read_state(run.run_dir)["steps"]["S0"]
    assert step["ended"] is True
    assert set(step["inputs"]) == {
        "config.lock.json",
        "facts.json",
        "inputs/plan-projection.json",
    }
    assert "import ok step=S0" in (run.run_dir / "record.md").read_text("utf-8")


# ---------------------------------------------------------------- a repeat, a crash and the mapping
def test_running_the_verb_twice_imports_nothing_the_second_time(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(
        tmp_path, capsys, plan, plan_run, [entry_three(), entry_four()], (THREE, FOUR)
    )
    go(runner, run)
    journals = (journal_bytes(run), journal_bytes(run, EARLIER_KEY))
    index = run.index.read_bytes()
    reads = len(runner.fake.requests)
    done = go(runner, run)
    assert (done.code, done.line) == (
        0,
        "ITERCLICK import ok imported=0 skipped=20 unmatched=0",
    )
    assert (journal_bytes(run), journal_bytes(run, EARLIER_KEY)) == journals
    assert run.index.read_bytes() == index
    assert len(runner.fake.requests) == reads  # a recorded receipt is not read again
    writer_free(run)


def test_a_crash_between_two_imported_events_is_finished_by_the_next_run_without_repeating_one(
    tmp_path, capsys, plan, plan_run, monkeypatch
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    real, written = journal.append, []

    def flaky(folder, event):
        if len(written) == 5:
            raise Crash("the host went down")
        written.append(event["clickup_id"])
        return real(folder, event)

    with monkeypatch.context() as patch:
        patch.setattr(journal, "append", flaky)
        done = go(runner, run)
    assert (done.code, done.line) == (1, "ITERCLICK import stop reason=unexpected")
    half = journal_bytes(run)
    assert len(events(run)) == 5
    assert not (
        run.iteration_dir / "mapping.json"
    ).exists()  # the stop came before the rebuild
    no_lock_left(
        run
    )  # the writer lock and the run lock are both released after a failure

    done = go(runner, run)
    assert (done.code, done.line) == (
        0,
        "ITERCLICK import ok imported=12 skipped=5 unmatched=0",
    )
    assert journal_bytes(run).startswith(half)  # the first five lines were not touched
    ids = [e["clickup_id"] for e in events(run)]
    assert len(ids) == len(set(ids)) == 17 and ids[:5] == written
    assert len(mapping(run)["items"]) == 17
    writer_free(run)


def test_a_missing_or_stale_mapping_is_rebuilt_by_a_repeat_that_imports_nothing(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    go(runner, run)
    good, journal_before = (
        (run.iteration_dir / "mapping.json").read_bytes(),
        journal_bytes(run),
    )

    (run.iteration_dir / "mapping.json").unlink()
    assert (
        go(runner, run).line == "ITERCLICK import ok imported=0 skipped=17 unmatched=0"
    )
    assert (run.iteration_dir / "mapping.json").read_bytes() == good

    stale = json.loads(good)
    stale["items"] = stale["items"][:3]
    (run.iteration_dir / "mapping.json").write_text(json.dumps(stale), encoding="utf-8")
    assert (
        go(runner, run).line == "ITERCLICK import ok imported=0 skipped=17 unmatched=0"
    )
    assert (run.iteration_dir / "mapping.json").read_bytes() == good
    assert journal_bytes(run) == journal_before


def test_a_mapping_this_skill_cannot_read_stops_the_verb_and_is_left_as_it_was(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    go(runner, run)
    (run.iteration_dir / "mapping.json").write_text("{not json", encoding="utf-8")
    done = go(runner, run)
    assert said(done) == "ITERCLICK import stop code=E-CLK-STATE-INVALID"
    assert (run.iteration_dir / "mapping.json").read_text("utf-8") == "{not json"
    no_lock_left(run)


def test_an_import_counts_as_recorded_only_when_every_listed_id_has_an_imported_event(
    tmp_path, capsys, plan, plan_run, monkeypatch
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    real = journal.import_receipt

    def short(folder, receipt, *args, **kwargs):
        # records only three of the 17 ids and still answers as though it had finished
        return real(
            folder, dict(receipt, entries=receipt["entries"][:3]), *args, **kwargs
        ) | {
            "recorded": True,
            "imported": 17,
            "skipped": 0,
        }

    with monkeypatch.context() as patch:
        patch.setattr(journal, "import_receipt", short)
        done = go(runner, run)
    assert (done.code, said(done)) == (
        4,
        "ITERCLICK import stop code=E-CLK-STATE-INVALID",
    )
    assert len(events(run)) == 3 and len(mapping(run)["items"]) == 3
    assert "import ok" not in (run.run_dir / "record.md").read_text("utf-8")
    no_lock_left(run)
    assert (
        go(runner, run).line == "ITERCLICK import ok imported=14 skipped=3 unmatched=0"
    )


# ---------------------------------------------------------------- the locks
def test_a_held_writer_lock_gives_run_locked_and_is_never_removed(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    other = state.lock(
        run.state_root / "writer.lock", {"run": "icu-other-run", "verb": "derive"}
    )
    held = (run.state_root / "writer.lock").read_bytes()
    done = go(runner, run)
    assert (done.code, said(done)) == (
        exit_of("E-CLK-RUN-LOCKED"),
        "ITERCLICK import stop code=E-CLK-RUN-LOCKED",
    )
    assert (run.state_root / "writer.lock").read_bytes() == held
    assert json.loads(held)["started"] == other["started"]
    assert (
        runner.fake.requests == []
        and not run.iteration_dir.joinpath("journal.jsonl").exists()
    )
    assert not (
        run.run_dir / "run.lock"
    ).exists()  # the one this invocation took itself is released
    (run.state_root / "writer.lock").unlink()
    assert (
        go(runner, run).line == OK_FOUR
    )  # the same command goes through once the lock is gone
    writer_free(run)


def test_a_run_lock_that_an_earlier_verb_of_the_invocation_holds_stays_after_a_good_import(
    tmp_path, capsys, plan, plan_run, monkeypatch
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    # the earlier verb's lock names its session; here neither side has one (test_driver.py covers the session word)
    monkeypatch.delenv("CLAUDE_CODE_SESSION_ID", raising=False)
    held = state.lock(
        run.run_dir / "run.lock", {"run": RUN_ID, "verb": "intake", "form": "plan-run"}
    )
    assert go(runner, run).line == OK_FOUR
    assert json.loads((run.run_dir / "run.lock").read_text("utf-8")) == held
    assert not (run.state_root / "writer.lock").exists()


def test_the_writer_lock_is_released_after_a_stop_too(tmp_path, capsys, plan, plan_run):
    path = edited_receipt(tmp_path, FOUR, lambda d: d["created"][1].update(issues=[]))
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four(path)])
    assert go(runner, run).code == exit_of(UNMATCHED)
    no_lock_left(run)


# ---------------------------------------------------------------- the iteration key
@pytest.mark.parametrize(
    "why, other",
    [
        (
            "the same key",
            {
                "id": "iter-other",
                "title": "Iteration 3",
                "start": "2026-11-02",
                "end": "2026-11-13",
            },
        ),
        (
            "the same dates",
            {
                "id": "iter-other",
                "title": "Another name",
                "start": "2026-12-21",
                "end": "2027-01-01",
            },
        ),
    ],
)
def test_a_key_another_iteration_holds_waits_and_writes_nothing(
    tmp_path, capsys, plan, plan_run, why, other
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_three()], (THREE,))
    held = state.iteration_key(run.state_root, other, TEAM)
    index = run.index.read_bytes()
    done = go(runner, run)
    assert (done.code, said(done)) == (
        exit_of("E-CLK-ITERATION-KEY"),
        "ITERCLICK import wait code=E-CLK-ITERATION-KEY",
    )
    assert done.block["waits"] == ["iteration-key ruling"], why
    assert f"iteration-key iter-three {held}" in done.block["escalations"][0]
    assert run.index.read_bytes() == index
    assert runner.fake.requests == []
    assert not (run.state_root / EARLIER_KEY / "journal.jsonl").exists()
    no_lock_left(run)


# ---------------------------------------------------------------- what stops the verb
def test_a_receipt_that_cannot_be_read_stops_with_state_invalid_and_writes_nothing(
    tmp_path, capsys, plan, plan_run
):
    bad = tmp_path / "bad-receipt.json"
    bad.write_text("{not json", encoding="utf-8")
    # the good receipt comes first: nothing of it is imported either, because every receipt is read before the first write
    imports = [entry_three(), entry_four(bad)]
    run, runner = setup(tmp_path, capsys, plan, plan_run, imports, (THREE,))
    index = run.index.read_bytes()
    done = go(runner, run)
    assert (done.code, said(done)) == (
        4,
        "ITERCLICK import stop code=E-CLK-STATE-INVALID",
    )
    assert runner.fake.requests == [] and run.index.read_bytes() == index
    assert not (run.state_root / EARLIER_KEY).exists()
    no_lock_left(run)


def test_an_item_that_matches_nothing_of_the_runs_own_iteration_stops_and_writes_no_event(
    tmp_path, capsys, plan, plan_run
):
    path = edited_receipt(
        tmp_path,
        FOUR,
        lambda d: [e for e in d["created"] if e["type"] == "subtask"][2].update(
            issues=[f"{WEB}#999"]
        ),
    )
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four(path)])
    done = go(runner, run)
    assert (done.code, said(done)) == (4, f"ITERCLICK import stop code={UNMATCHED}")
    assert not (run.iteration_dir / "journal.jsonl").exists()
    assert not (run.iteration_dir / "mapping.json").exists()
    assert (
        len(runner.fake.paths("GET")) == 17
    )  # matching needs the live reads, which are reads only
    assert state.read_state(run.run_dir)["stop"]["code"] == UNMATCHED
    no_lock_left(run)


def test_a_person_who_left_fails_the_runs_own_iteration_but_not_an_earlier_one(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(
        tmp_path,
        capsys,
        plan,
        plan_run,
        [
            entry_four(
                edited_receipt(
                    tmp_path,
                    FOUR,
                    lambda d: d["created"][1].update(assignees=["Wes Harlan"]),
                )
            )
        ],
    )
    assert said(go(runner, run)) == f"ITERCLICK import stop code={UNMATCHED}"
    # the Iteration 3 shaped receipt names "Wes Harlan", who is in no team file: an earlier iteration takes a null person
    (tmp_path / "earlier").mkdir()
    run, runner = setup(
        tmp_path / "earlier", capsys, plan, plan_run, [entry_three()], (THREE,)
    )
    assert go(runner, run).code == 0
    left = next(e for e in events(run, EARLIER_KEY) if e["clickup_id"] == "task0302")
    assert left["entry"]["assignees"] == ["Wes Harlan"] and left["person_id"] is None


def test_a_task_the_token_cannot_find_is_journaled_missing_and_does_not_stop_the_import(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(
        tmp_path,
        capsys,
        plan,
        plan_run,
        [entry_three()],
        (THREE,),
        {"task0303": Response({"err": "Task not found"}, 404)},
    )
    assert (
        go(runner, run).line == "ITERCLICK import ok imported=3 skipped=0 unmatched=0"
    )
    followed = [
        (e["ev"], e["clickup_id"])
        for e in events(run, EARLIER_KEY)
        if e["ev"] == "missing"
    ]
    assert followed == [("missing", "task0303")]


def test_a_failed_read_stops_the_verb_before_the_first_event(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(
        tmp_path,
        capsys,
        plan,
        plan_run,
        [entry_three()],
        (THREE,),
        {"task0303": Response({}, 500)},
    )
    done = go(runner, run)
    assert (done.code, said(done)) == (3, "ITERCLICK import stop code=E-CLK-READ")
    assert "reason=http_500" in done.line
    assert not (run.state_root / EARLIER_KEY / "journal.jsonl").exists()
    no_lock_left(run)
    # the same command with a healthy transport finishes it, and the index holds the iteration once
    runner.fake.routes.update(task_route(receipts(THREE)))
    assert (
        go(runner, run).line == "ITERCLICK import ok imported=3 skipped=0 unmatched=0"
    )
    assert [e["iteration_id"] for e in state.read_index(run.state_root)].count(
        "iter-three"
    ) == 1


def test_without_a_token_the_verb_stops_with_auth_and_sends_nothing(
    tmp_path, capsys, plan, plan_run, monkeypatch
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    monkeypatch.delenv("CLICKUP_API_TOKEN")
    done = go(runner, run)
    assert (done.code, said(done)) == (4, "ITERCLICK import stop code=E-CLK-AUTH")
    assert runner.fake.requests == []
    assert not (run.iteration_dir / "journal.jsonl").exists()


def test_the_handoff_folder_is_read_only_for_a_receipt_with_bare_numbers(
    tmp_path, capsys, plan, plan_run
):
    gone = tmp_path / "no-such-handoff"
    full, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four(handoff=gone)])
    assert (
        go(runner, full).line == OK_FOUR
    )  # every reference is full: the folder is never opened
    (tmp_path / "bare").mkdir()
    bare, runner = setup(
        tmp_path / "bare", capsys, plan, plan_run, [entry_three(handoff=gone)], (THREE,)
    )
    done = go(runner, bare)
    assert (done.code, said(done)) == (
        exit_of("E-CLK-PREVIOUS-MISSING"),
        "ITERCLICK import stop code=E-CLK-PREVIOUS-MISSING",
    )
    assert not (bare.state_root / EARLIER_KEY).exists()
    assert (
        len(state.read_index(bare.state_root)) == 1
    )  # not even the index line was written


def test_a_run_folder_whose_config_names_another_state_root_is_refused(
    tmp_path, capsys, plan, plan_run
):
    run, runner = setup(tmp_path, capsys, plan, plan_run, [entry_four()])
    other = tmp_path / "elsewhere"
    other.mkdir()
    team = dict(run.team, state_root=str(other))
    (run.run_dir / "config.lock.json").write_text(json.dumps(team), encoding="utf-8")
    done = go(runner, run)
    assert said(done) == "ITERCLICK import stop code=E-CLK-STATE-INVALID"
    assert runner.fake.requests == [] and list(other.iterdir()) == []


# ---------------------------------------------------------------- what the verb is not
def test_the_verb_is_registered_and_passes_no_write_entry_to_the_client(
    tmp_path, capsys, plan, plan_run, monkeypatch
):
    from .verbs import iterclick

    assert "import" in iterclick.VERBS
    seen = []
    client_class = iterclick.clickup_api.Client
    real = client_class.allow

    def spy(self, writes):
        seen.append(set(writes))
        return real(self, writes)

    monkeypatch.setattr(client_class, "allow", spy)
    run, runner = setup(
        tmp_path, capsys, plan, plan_run, [entry_three(), entry_four()], (THREE, FOUR)
    )
    assert go(runner, run).code == 0
    assert seen == [] and runner.fake.writes() == []
