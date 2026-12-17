"""The ``resume`` and ``status`` verbs of ``scripts/iterclick.py`` (design 3, 6 and 14, increment C-1).

Every case runs the verbs through ``main`` (``verbs.VerbRunner``) on a run folder that has really gone through S0 to S4:
the ``import``, ``read``, ``derive`` and ``preview`` verbs ran on the fake ClickUp, and S3 is recorded the way the text
verb records it (a filled ``texts.md`` and ``state.record``), because the worker that fills the text is outside these
tests. ``resume`` makes no request at all. ``status`` makes GET requests only and writes one new file under ``status/``
and nothing else. Neither writes the planning run's contract. Steps S5 to S8 are not built, so a run at S4 resumes to
``finish``. Every id, name and url is made up.
"""

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import pytest

from .fake_clickup import Response
from .journal_kit import install_clock
from .loader import load_lib
from .preview_kit import CERI, LISTING, TOKEN, Gh, ctask, made, make
from .runs import RUN_ID
from .verbs import NOW

api = load_lib("clickup_api")
state = load_lib("state")

SENTINEL = "worker_status: partial  # a contract an earlier start wrote\n"
STAMP = datetime.fromtimestamp(NOW, timezone.utc).strftime("%Y%m%d-%H%M%S")
EXTRA_USER = 9000299  # a ClickUp user another tool added; no team file holds it


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)


# ---------------------------------------------------------------- builders
def tree(root):
    """Every file under ``root`` with the SHA-256 of its bytes."""
    return {
        p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(Path(root).rglob("*"))
        if p.is_file()
    }


class World:
    """A run that went through S0 to S4, its team file, its fake ClickUp and the tasks the listing shows."""

    def __init__(self, kit, listed, team):
        self.kit, self.listed, self.team = kit, listed, team
        self.runner, self.run_dir = kit.runner, kit.run_dir
        self.fake, self.plan_run = kit.runner.fake, kit.run.plan_run
        self.state_root = kit.run.state_root

    def resume(self, *extra, config=True):
        argv = ["resume", "--run-id", RUN_ID, *extra]
        if config:
            argv += ["--config", str(self.team)]
        return self.runner.run(*argv)

    def status(self, *extra, config=True):
        argv = ["status", "--run-id", RUN_ID, *extra]
        if config:
            argv += ["--config", str(self.team)]
        return self.runner.run(*argv)

    def calls_since(self, before):
        return self.fake.requests[before:]

    def run_tree(self):
        return tree(self.run_dir)

    def steps(self):
        return state.read_state(self.run_dir)["steps"]

    def hold(self, name="run.lock", run=RUN_ID, verb="finish", form="plan-run"):
        """A lock another invocation holds (or left behind); returns its bytes."""
        path = self.run_dir / name if name == "run.lock" else self.state_root / name
        state.lock(path, {"run": run, "verb": verb, "form": form})
        return path.read_bytes()


def build(tmp_path, capsys):
    listed = []
    routes = {
        LISTING: lambda request: {"tasks": list(listed), "last_page": True},
        ("GET", "/task/{task_id}"): Response({"err": "Task not found"}, 404),
    }
    kit = make(tmp_path, capsys, routes=routes, gh=Gh(), snapshot=False)
    d, run = str(kit.run_dir), kit.runner.run
    assert run("import", "--run", d).code == 0
    assert run("read", "--run", d).code == 0
    assert kit.derive().code == 0
    ceri = kit.item(CERI)
    assert ceri["fields"]["assignees"] == [9000201]
    kit.own_journal(made(CERI, "task0302", ceri["name"], ceri["issues"], "ceri", None))
    listed.append(ctask("task0302", name=ceri["name"]))
    assert run("read", "--run", d).code == 0
    assert kit.derive().code == 0
    kit.fill()
    state.record(kit.run_dir, "texts", ["desired.json"], ["texts.md"], "ok", ended=True)
    assert kit.preview().code == 0
    (kit.run_dir / "run.lock").unlink()  # the invocation that built the run ended
    team = tmp_path / "team.json"
    team.write_bytes((kit.run_dir / "config.lock.json").read_bytes())
    contract = kit.run.plan_run / "clickup" / "return-contract.yaml"
    contract.parent.mkdir()
    contract.write_text(SENTINEL, encoding="utf-8")
    return World(kit, listed, team)


@pytest.fixture
def world(tmp_path, capsys):
    return build(tmp_path, capsys)


def contract_of(world):
    return (world.plan_run / "clickup" / "return-contract.yaml").read_text("utf-8")


# ---------------------------------------------------------------- resume: where it goes next
def test_a_run_with_nothing_stale_resumes_to_finish_and_makes_no_request(world):
    before = len(world.fake.requests)
    done = world.resume()
    assert done.code == 0, done.out
    assert done.line.startswith("ITERCLICK resume ok run=" + RUN_ID)
    assert " next=finish " in done.line and " stale=S9 " in done.line
    assert " refresh=false" in done.line and done.block is None
    assert world.calls_since(before) == []  # a resume makes no request at all
    held = state.held_lock(world.run_dir / "run.lock")
    assert (
        held["verb"] == "resume" and held["form"] == "resume"
    )  # kept for the next verbs


def test_steps_five_to_eight_are_not_built_so_a_finished_preview_goes_to_finish(world):
    steps = world.steps()
    assert [s for s in state.STEPS if s in steps] == ["S0", "S1", "S2", "S3", "S4"]
    assert all(steps[s]["ended"] for s in steps)
    assert state.stale(world.run_dir) == "S9"
    assert " next=finish " in world.resume().line


def test_a_changed_input_marks_its_step_and_every_later_one_stale(world):
    desired = world.run_dir / "desired.json"
    desired.write_text(desired.read_text("utf-8") + "\n", encoding="utf-8")
    assert state.stale(world.run_dir, every=True) == ["S3", "S4", "S9"]
    done = world.resume()
    assert done.code == 0, done.out
    assert " stale=S3,S4,S9 " in done.line
    steps = world.steps()
    assert [steps[s]["ended"] for s in ("S0", "S1", "S2")] == [True] * 3
    assert [steps[s]["ended"] for s in ("S3", "S4")] == [False] * 2
    assert (
        "S9" not in steps
    )  # a step that never ran gets no entry; stale() still counts it
    assert state.stale(world.run_dir, every=True) == ["S3", "S4", "S9"]


def test_a_stale_text_step_is_sent_to_texts_prepare_and_never_to_check(world):
    # after a preview, a check would see the new files of S4 as foreign changes (Task 20)
    desired = world.run_dir / "desired.json"
    desired.write_text(desired.read_text("utf-8") + "\n", encoding="utf-8")
    done = world.resume()
    assert " next=texts " in done.line and " mode=prepare " in done.line
    assert "check" not in done.line


@pytest.mark.parametrize(
    "name, first, verb",
    [
        ("inputs/previous-projection.json", "S1", "read"),
        ("live/clickup-2.json", "S2", "derive"),
        ("texts.md", "S4", "preview"),
    ],
)
def test_the_first_stale_step_names_the_verb_to_run(world, name, first, verb):
    path = world.run_dir / name
    path.write_text(path.read_text("utf-8") + "\n", encoding="utf-8")
    done = world.resume()
    assert done.code == 0, done.out
    assert f" next={verb} " in done.line
    assert state.stale(world.run_dir, every=True)[0] == first
    assert world.steps()[first]["ended"] is False


def test_a_run_whose_first_step_never_ended_goes_back_to_intake(tmp_path, capsys):
    kit = make(tmp_path, capsys, gh=Gh(), snapshot=False)
    team = tmp_path / "team.json"
    team.write_bytes((kit.run_dir / "config.lock.json").read_bytes())
    done = kit.runner.run("resume", "--run-id", RUN_ID, "--config", str(team))
    assert done.code == 0, done.out
    assert " next=intake " in done.line and " stale=S0,S1,S2,S3,S4,S9 " in done.line


def test_refresh_marks_s1_and_every_later_step_stale_and_the_next_read_writes_the_next_generation(
    world,
):
    gen = state.read_state(world.run_dir)["gen"]
    live = sorted(p.name for p in (world.run_dir / "live").iterdir())
    assert live == [
        "clickup-1.json",
        "clickup-2.json",
        "github-1.json",
        "github-2.json",
    ]
    done = world.resume("--refresh")
    assert done.code == 0, done.out
    assert " next=read " in done.line and " stale=S1,S2,S3,S4,S9 " in done.line
    assert " refresh=true" in done.line
    current = state.read_state(world.run_dir)
    assert current["gen"] == gen + 1
    assert current["steps"]["S0"]["ended"] is True
    assert [current["steps"][s]["ended"] for s in ("S1", "S2", "S3", "S4")] == [
        False
    ] * 4
    # the verbs of the same invocation find the lock the resume holds and write the next generation
    assert world.runner.run("read", "--run", str(world.run_dir)).code == 0
    assert (world.run_dir / "live" / "clickup-3.json").is_file()
    assert (world.run_dir / "live" / "github-3.json").is_file()
    assert (
        world.run_dir / "live" / "clickup-2.json"
    ).is_file()  # an earlier one is kept


def test_refresh_after_an_earlier_stale_step_keeps_the_earlier_start(world):
    path = world.run_dir / "inputs" / "previous-projection.json"
    path.write_text(path.read_text("utf-8") + "\n", encoding="utf-8")
    done = world.resume("--refresh")
    assert " next=read " in done.line and " stale=S1,S2,S3,S4,S9 " in done.line


# ---------------------------------------------------------------- resume: what stops it
def test_a_changed_planning_plan_hash_stops_with_plan_not_ready(world):
    (world.plan_run / "plan" / "map.json").write_text(
        (world.plan_run / "plan" / "map.json").read_text("utf-8") + "\n",
        encoding="utf-8",
    )
    steps = json.dumps(world.steps(), sort_keys=True)
    planning = tree(world.plan_run)
    before = len(world.fake.requests)
    done = world.resume()
    assert done.code == 4 and "code=E-CLK-PLAN-NOT-READY" in done.line
    assert "condition=plan_hash_changed" in done.line
    assert (
        done.block["outcome"] == "stopped"
        and done.block["stop"] == "E-CLK-PLAN-NOT-READY"
    )
    assert done.block["next"].startswith("/sc:iteration-clickup --plan-run ")
    assert json.dumps(world.steps(), sort_keys=True) == steps  # nothing was marked
    assert not (world.run_dir / "run.lock").exists()  # a stop releases the lock it took
    assert world.calls_since(before) == []
    assert (
        tree(world.plan_run) == planning
    )  # the contract file is not written, nor anything else


def test_an_unknown_run_id_is_run_not_found_and_nothing_is_written(world):
    root = tree(world.state_root)
    for run_id in ("icu-sample-iteration-4-20990101-0000", "../x", "icu-x"):
        done = world.runner.run(
            "resume", "--run-id", run_id, "--config", str(world.team)
        )
        assert done.code == 2 and "code=E-CLK-RUN-NOT-FOUND" in done.line, run_id
        assert done.block["run"] is None and done.block["stop"] == "E-CLK-RUN-NOT-FOUND"
    done = world.runner.run(
        "status", "--run-id", "icu-x-20990101-0000", "--config", str(world.team)
    )
    assert done.code == 2 and "code=E-CLK-RUN-NOT-FOUND" in done.line
    assert tree(world.state_root) == root


def test_another_team_file_than_the_one_the_run_started_with_is_refused(
    world, tmp_path
):
    other = tmp_path / "other.json"
    team = json.loads(world.team.read_text("utf-8"))
    team["people"]["wren"]["aliases"] = [*team["people"]["wren"]["aliases"], "Wren B"]
    other.write_text(json.dumps(team), encoding="utf-8")
    root = tree(world.state_root)
    for verb in ("resume", "status"):
        done = world.runner.run(verb, "--run-id", RUN_ID, "--config", str(other))
        assert done.code == 2 and "code=E-CLK-CONFIG-INVALID key=config" in done.line
    assert tree(world.state_root) == root


def test_take_over_without_the_quoted_words_is_a_usage_stop(world, capsys):
    root = tree(world.state_root)
    bad = [
        ["--take-over"],
        ["--take-over", "--source", "yes", "--by", "ceri", "--channel", "chat"],
        [
            "--take-over",
            "--source",
            "  ",
            "--by",
            "ceri",
            "--channel",
            "chat",
            "--at",
            "t",
        ],
        [
            "--take-over",
            "--source",
            "yes",
            "--by",
            "ceri",
            "--channel",
            "relay",
            "--at",
            "t",
        ],
        ["--source", "yes"],
    ]
    for extra in bad:
        done = world.resume(*extra)
        assert done.code == 2 and done.lines == [] and done.out == "", extra
        assert "usage" in done.err.lower(), extra
    assert tree(world.state_root) == root  # no lock, no record, nothing written


# ---------------------------------------------------------------- resume: the locks
def test_a_held_run_lock_without_take_over_is_run_locked_and_left_byte_for_byte(world):
    held = world.hold()
    before = tree(world.state_root)
    done = world.resume()
    assert done.code == 4 and "code=E-CLK-RUN-LOCKED" in done.line
    assert done.block["run"] == RUN_ID and done.block["outcome"] == "stopped"
    assert (
        world.run_dir / "run.lock"
    ).read_bytes() == held  # never removed, never changed
    assert (
        tree(world.state_root) == before
    )  # no record line, no state change, no result.md


def test_a_held_run_lock_is_left_alone_by_a_status_too(world):
    held = world.hold()
    before = tree(world.state_root)
    done = world.status()
    assert done.code == 4 and "code=E-CLK-RUN-LOCKED" in done.line
    assert (world.run_dir / "run.lock").read_bytes() == held
    assert tree(world.state_root) == before


def test_take_over_moves_both_locks_records_the_words_and_keeps_only_the_run_lock(
    world,
):
    world.hold()
    world.hold("writer.lock")
    done = world.resume(
        "--take-over",
        "--source",
        "yes, take it over, that session is gone",
        "--by",
        "ceri",
        "--channel",
        "chat",
        "--at",
        "a made-up time",
    )
    assert done.code == 0, done.out
    assert " take_over=true" in done.line and " next=finish " in done.line
    held = state.held_lock(world.run_dir / "run.lock")
    assert held["verb"] == "take-over" and held["form"] == "resume"
    assert not (world.state_root / "writer.lock").exists()
    record = (world.run_dir / "record.md").read_text("utf-8")
    assert "take-over moved=run.lock,writer.lock" in record
    assert "yes, take it over, that session is gone" in record
    assert 'by="ceri" channel="chat" at="a made-up time"' in record


def test_take_over_with_no_run_lock_takes_one_and_a_writer_lock_of_another_run_stays(
    world,
):
    held = world.hold("writer.lock", run="icu-other-20261201-0900", verb="derive")
    done = world.resume(
        "--take-over",
        "--source",
        "words",
        "--by",
        "ceri",
        "--channel",
        "relay",
        "--relayed-by",
        "the coordinator",
        "--at",
        "t",
    )
    assert done.code == 0, done.out
    assert state.held_lock(world.run_dir / "run.lock")["form"] == "resume"
    assert (world.state_root / "writer.lock").read_bytes() == held
    assert 'relayed_by="the coordinator"' in (world.run_dir / "record.md").read_text(
        "utf-8"
    )


def test_a_writer_lock_with_no_run_id_is_left_where_it_is(world):
    held = world.hold("writer.lock", run=None, verb="intake")
    world.hold()
    done = world.resume(
        "--take-over",
        "--source",
        "words",
        "--by",
        "ceri",
        "--channel",
        "chat",
        "--at",
        "t",
    )
    assert done.code == 0, done.out
    assert (world.state_root / "writer.lock").read_bytes() == held


# ---------------------------------------------------------------- a run that is blocked (Task 19)
@pytest.mark.parametrize("verb", ["resume", "status"])
def test_a_blocked_run_refuses_resume_and_status_with_the_same_code_and_cause(
    world, verb
):
    current = state.read_state(world.run_dir)
    current["blocked"] = {"code": "E-CLK-WORKER-STALLED", "cause": "install-changed"}
    state._write_state(world.run_dir, current)
    before = len(world.fake.requests)
    done = getattr(world, verb)()
    assert done.code == 4, done.out
    assert "code=E-CLK-WORKER-STALLED cause=install-changed" in done.line
    assert done.block["next"].startswith("/sc:iteration-clickup --plan-run ")
    assert "--resume" not in done.block["next"]
    assert not (world.run_dir / "run.lock").exists()
    assert world.calls_since(before) == []  # refused before any read
    assert list((world.run_dir / "status").iterdir()) == []


# ---------------------------------------------------------------- status
def test_status_writes_exactly_one_new_file_and_changes_no_other(world):
    before, before_state = world.run_tree(), tree(world.state_root)
    asked = len(world.fake.requests)
    done = world.status()
    assert done.code == 0, done.out
    after = world.run_tree()
    new = sorted(set(after) - set(before))
    assert new == [f"status/{STAMP}.md"]
    assert {
        k: v for k, v in after.items() if k in before
    } == before  # no other file changed
    assert [k for k in tree(world.state_root) if k not in before_state] == [
        f"{world.run_dir.relative_to(world.state_root).as_posix()}/{new[0]}"
    ]
    assert not (world.run_dir / "run.lock").exists()  # a status releases its lock
    assert re.fullmatch(r"\d{8}-\d{6}", STAMP)
    assert f" file=status/{STAMP}.md " in done.line + " "
    # GET requests only: the listing (and nothing a write)
    methods = {r["method"] for r in world.calls_since(asked)}
    assert methods == {"GET"}
    assert (world.fake.writes()) == []


def test_status_prints_the_result_block_and_writes_no_result_file(world):
    result = (world.run_dir / "result.md").exists()
    done = world.status()
    block = done.block
    assert set(block) == {
        "run",
        "step",
        "outcome",
        "preview",
        "codes",
        "counts",
        "waits",
        "escalations",
        "stop",
        "next",
    }
    assert block["run"] == RUN_ID and block["step"] == "S4" and block["stop"] is None
    assert block["outcome"] == "awaiting-approval"
    assert block["waits"] == ["preview approval"]
    assert block["escalations"] == [
        "Approvals are not built in this version, so this preview is a report only"
    ]
    assert (
        block["next"]
        == f"/sc:iteration-clickup --resume {RUN_ID} --config {world.team}"
    )
    assert block["counts"]["create"] >= 1
    assert (world.run_dir / "result.md").exists() == result


def test_status_text_is_plain_and_names_every_step(world):
    done = world.status()
    assert done.code == 0
    text = (world.run_dir / "status" / f"{STAMP}.md").read_text("utf-8")
    assert text.startswith(f"# Status of run {RUN_ID}")
    assert "{{" not in text
    assert chr(0x2014) not in text and chr(0x2013) not in text
    for step in state.STEPS:
        assert f"- {step} " in text
    assert (
        "- S0 intake: finished" in text
        and "- S5 approve: not built in this version" in text
    )
    assert "- S9 finish: not run yet" in text
    assert "## Assignees added since the preview\n\nNone." in text
    assert "The next verb is finish." in text


def test_two_status_files_in_one_second_never_overwrite_each_other(world):
    assert world.status().code == 0
    assert world.status().code == 0
    names = sorted(p.name for p in (world.run_dir / "status").iterdir())
    assert names == [f"{STAMP}-2.md", f"{STAMP}.md"]


def test_status_makes_no_github_read(world):
    calls = len(world.runner.gh.calls)
    assert world.status().code == 0
    assert len(world.runner.gh.calls) == calls


def test_status_with_no_preview_says_there_is_nothing_to_compare(tmp_path, capsys):
    kit = make(
        tmp_path,
        capsys,
        routes={LISTING: {"tasks": [], "last_page": True}},
        gh=Gh(),
        snapshot=False,
    )
    team = tmp_path / "team.json"
    team.write_bytes((kit.run_dir / "config.lock.json").read_bytes())
    done = kit.runner.run("status", "--run-id", RUN_ID, "--config", str(team))
    assert done.code == 0, done.out
    text = (kit.run_dir / "status" / f"{STAMP}.md").read_text("utf-8")
    assert "There is no preview yet, so there is nothing to compare with." in text
    assert "- S0 intake: not run yet" in text


# ---------------------------------------------------------------- status: live drift (N1)
def test_an_assignee_another_tool_added_after_the_preview_is_listed_and_never_removed(
    world,
):
    ceri = next(t for t in world.listed if t["id"] == "task0302")
    ceri["assignees"] = [{"id": 9000201}, {"id": EXTRA_USER}]
    # a hand-made task that is not mapped gets an assignee too: it is not this skill's to report
    world.listed.append(
        ctask("task0399", name="Made by hand", assignees=[{"id": EXTRA_USER}])
    )
    held = {
        name: (world.run_dir / name).read_bytes()
        for name in ("preview.json", "changes.json", "handmade.json", "desired.json")
    }
    done = world.status()
    assert done.code == 0, done.out
    assert " drift=1 " in done.line + " "
    text = (world.run_dir / "status" / f"{STAMP}.md").read_text("utf-8")
    drift = text.split("## Assignees added since the preview\n\n")[1].split("\n\n## ")[
        0
    ]
    assert drift.count("\n- ") == 0 and drift.startswith("- ")
    assert "task alpha ceri" in drift and f"assignee id {EXTRA_USER}" in drift
    assert "https://app.clickup.com/t/task0302" in drift
    assert "task0399" not in text
    assert "never plans to remove an assignee" in drift
    # no removal is planned: the machine files are as the preview left them, and nothing was sent
    for name, data in held.items():
        assert (world.run_dir / name).read_bytes() == data
    assert world.fake.writes() == []


def test_an_assignee_the_preview_saw_or_planned_is_not_drift(world):
    done = world.status()
    assert " drift=0 " in done.line + " "
    # the planned person is Ceri; a second id the snapshot of the preview already showed is not new either
    snapshot = world.run_dir / "live" / "clickup-2.json"
    data = json.loads(snapshot.read_text("utf-8"))
    for row in data["tasks"]:
        if row["id"] == "task0302":
            row["assignee_ids"] = [9000201, EXTRA_USER]
    snapshot.write_text(json.dumps(data), encoding="utf-8")
    next(t for t in world.listed if t["id"] == "task0302")["assignees"] = [
        {"id": 9000201},
        {"id": EXTRA_USER},
    ]
    assert " drift=0 " in world.status().line + " "


def test_a_mapped_task_that_cannot_be_read_is_listed_not_counted_as_drift(world):
    world.listed.clear()
    done = world.status()
    assert done.code == 0, done.out
    assert " drift=0 unreadable=1" in done.line
    text = (world.run_dir / "status" / f"{STAMP}.md").read_text("utf-8")
    assert "- task task0302 (missing)" in text


# ---------------------------------------------------------------- the planning run's contract
def test_a_resume_and_a_status_never_write_the_planning_runs_contract(world):
    planning = tree(world.plan_run)
    assert world.resume().code == 0
    (world.run_dir / "run.lock").unlink()
    assert world.status().code == 0
    assert world.status().code == 0
    world.hold(verb="resume", form="resume")
    assert world.resume().code == 4  # a stop of a resume writes none either
    assert tree(world.plan_run) == planning
    assert contract_of(world) == SENTINEL


def test_a_resume_that_stops_on_a_changed_plan_leaves_the_contract_as_it_was(world):
    path = world.plan_run / "plan" / "map.json"
    path.write_text(path.read_text("utf-8") + "\n", encoding="utf-8")
    assert world.resume().code == 4
    assert contract_of(world) == SENTINEL


def test_the_verbs_after_a_resume_write_no_contract_either(world):
    assert world.resume("--refresh").code == 0
    assert world.runner.run("read", "--run", str(world.run_dir)).code == 0
    assert contract_of(world) == SENTINEL


# ---------------------------------------------------------------- the whole folder (guards against a second writer)
def test_resume_changes_only_state_and_the_record_when_nothing_is_stale(world):
    before = world.run_tree()
    assert world.resume().code == 0
    after = world.run_tree()
    changed = {k for k in after if before.get(k) != after[k]}
    assert (
        {"record.md", "run.lock"} <= changed <= {"record.md", "run.lock", "state.json"}
    )


def test_resume_does_not_touch_the_rest_of_the_state_root(world):
    before = tree(world.state_root)
    assert world.resume().code == 0
    after = tree(world.state_root)
    run = world.run_dir.relative_to(world.state_root).as_posix()
    assert {k for k in after if before.get(k) != after[k]} <= {
        f"{run}/record.md",
        f"{run}/run.lock",
        f"{run}/state.json",
    }


def test_the_status_template_is_class_b_with_plain_markers_only():
    path = state.SKILL_BASE / "templates" / "build" / "status.md"
    text = path.read_text("utf-8")
    assert not text.startswith("Status:")  # a class B template has no Status line
    assert sorted(set(re.findall(r"\{\{([A-Z_]+)\}\}", text))) == [
        "AT",
        "DRIFT",
        "ITERATION",
        "LIVE",
        "NEXT",
        "RUN",
        "STEPS",
        "UNREADABLE",
    ]
    assert chr(0x2014) not in text and chr(0x2013) not in text
