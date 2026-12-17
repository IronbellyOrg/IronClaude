"""The verb framework of ``scripts/iterclick.py`` (design sections 3, 6, 12.3 and 14) and the
result block and contract text of ``lib/state.py``.

No verb of the run is built by this increment's framework task, so every case registers a
stub handler in ``iterclick.VERBS`` and runs it through ``main`` (``verbs.VerbRunner``).
Each refusal sits beside a passing case. The fake ClickUp records every request; the runner
asserts after each call that it saw no ``POST``, ``PUT`` or ``DELETE``.
"""

import hashlib
import inspect
import json
import re
import shutil
from pathlib import Path

import pytest
import yaml

from tests.skills.test_coordinator_protocol import check_templates_stub_first

from .loader import SKILL, load_api
from .verbs import (
    ITERATION_ID,
    RUN_ID,
    VerbRunner,
    iterclick,
    listing,
    make_plan_run,
    make_run,
    state,
)

api = load_api()
TOKEN = "sentinel-made-up-token"
CODES = json.loads((SKILL / "data" / "error-codes.json").read_text(encoding="utf-8"))[
    "codes"
]
NINE = (
    "intake",
    "import",
    "resume",
    "read",
    "derive",
    "texts",
    "preview",
    "status",
    "finish",
)
FIRST = {"intake": "plan-run", "resume": "resume", "status": "status"}
ABSOLUTE_PLAN = "/made-up-planning-run"
TEMPLATES = SKILL / "templates"


@pytest.fixture
def runner(tmp_path, capsys):
    return VerbRunner(tmp_path, capsys)


@pytest.fixture
def token(monkeypatch):
    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)


def stub(monkeypatch, verb, handler):
    monkeypatch.setitem(iterclick.VERBS, verb, handler)


def raising(error):
    def handler(ctx):
        raise error

    return handler


def argv_for(verb, run_dir, plan_run, mode="--prepare"):
    return {
        "intake": ["intake", "--plan-run", str(plan_run), "--iteration", ITERATION_ID],
        "resume": ["resume", "--run-id", RUN_ID],
        "status": ["status", "--run-id", RUN_ID],
        "texts": ["texts", mode, "--run", str(run_dir)],
    }.get(verb, [verb, "--run", str(run_dir)])


def contract_of(plan):
    folder = plan / "clickup"
    assert [p.name for p in folder.iterdir()] == ["return-contract.yaml"]
    return yaml.safe_load((folder / "return-contract.yaml").read_text("utf-8"))


# --- the parser --------------------------------------------------------------------------------


def test_the_parser_knows_the_nine_verbs_and_probe_and_no_apply_or_ruling():
    verbs = set(iterclick.build_parser().verb_parsers)
    assert verbs == {*NINE, "probe"}
    assert not {"apply", "ruling"} & verbs


@pytest.mark.parametrize("word", ["apply", "ruling"])
def test_apply_and_ruling_are_refused_as_verbs(runner, tmp_path, word):
    before = listing(tmp_path)
    done = runner.run(word, "--run", str(tmp_path))
    assert done.code == 2 and done.out == "" and "usage:" in done.err
    assert listing(tmp_path) == before and runner.fake.requests == []


def test_main_keeps_the_c0_positional_order_and_adds_keyword_arguments():
    params = inspect.signature(iterclick.main).parameters
    names = list(params)
    assert names[:3] == ["argv", "transport", "runner"]
    keyword_only = {n for n, p in params.items() if p.kind is p.KEYWORD_ONLY}
    assert keyword_only == {"now", "sleep", "clock", "env", "home", "project_root"}


# --- one line per verb --------------------------------------------------------------------------


@pytest.mark.parametrize(
    "verb, mode",
    [(v, "--prepare") for v in NINE] + [("texts", "--check")],
    ids=[*NINE, "texts-check"],
)
def test_each_verb_prints_exactly_one_iterclick_line(
    runner, tmp_path, monkeypatch, verb, mode
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)

    def handler(ctx):
        if verb in FIRST:
            ctx.take_lock(run_dir, FIRST[verb])
        if verb in ("finish", "status"):
            ctx.values["outcome"] = "complete"
        return {"seen": verb}

    stub(monkeypatch, verb, handler)
    done = runner.run(*argv_for(verb, run_dir, plan, mode))
    assert done.code == 0 and done.err == ""
    assert done.lines == [f"ITERCLICK {verb} ok seen={verb}"]
    if verb in ("finish", "status"):
        assert done.block["outcome"] == "complete"
    else:
        assert done.out == done.line + "\n"  # no block after a verb that goes on


def test_the_fields_of_a_line_are_one_word_each(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    fields = {"agent": "text writer", "n": 3, "flag": True, "gone": None}
    stub(monkeypatch, "read", lambda ctx: dict(fields))
    done = runner.run("read", "--run", str(run_dir))
    assert done.line == "ITERCLICK read ok agent=text_writer n=3 flag=true gone=none"


def test_a_verb_with_no_handler_prints_one_closed_line_and_writes_nothing(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    monkeypatch.setattr(iterclick, "VERBS", {})
    before = listing(tmp_path)
    for argv in (
        ["read", "--run", str(run_dir)],
        argv_for("intake", run_dir, plan),
    ):
        done = runner.run(*argv)
        assert done.out == f"ITERCLICK {argv[0]} stop reason=unexpected\n"
        assert done.code == 1 and done.err == ""
    assert listing(tmp_path) == before and not (plan / "clickup").exists()


# --- usage stops -------------------------------------------------------------------------------

REMOVED = [
    "--import-receipt",
    "--default-repo",
    "--due",
    "--list",
    "--caller",
    "--output-dir",
    "--unattended",
]
VERB_LINES = {
    "intake": ["intake", "--plan-run", ABSOLUTE_PLAN, "--iteration", "i"],
    "resume": ["resume", "--run-id", "x"],
    "status": ["status", "--run-id", "x"],
    "read": ["read", "--run", "/made-up-run"],
    "finish": ["finish", "--run", "/made-up-run"],
}


def assert_usage_stop(runner, tmp_path, *argv):
    before = listing(tmp_path)
    done = runner.run(*argv)
    assert done.code == 2 and done.out == "", done.out
    assert "usage:" in done.err and "Traceback" not in done.err
    assert listing(tmp_path) == before and runner.fake.requests == []
    assert not Path(ABSOLUTE_PLAN).exists()


@pytest.mark.parametrize("verb", list(VERB_LINES))
@pytest.mark.parametrize("flag", REMOVED)
def test_a_removed_flag_gives_usage_and_no_block(
    runner, tmp_path, monkeypatch, verb, flag
):
    stub(monkeypatch, verb, lambda ctx: {})
    value = [] if flag == "--unattended" else ["x"]
    assert_usage_stop(runner, tmp_path, *VERB_LINES[verb], flag, *value)


def test_the_same_commands_without_a_removed_flag_pass_the_usage_check():
    for argv in VERB_LINES.values():
        parser = iterclick.build_parser()
        iterclick._check_usage(parser, parser.parse_args(argv))


BAD_MIXES = {
    "two start forms": [*VERB_LINES["intake"], "--resume", "icu-x"],
    "plan-run without iteration": ["intake", "--plan-run", ABSOLUTE_PLAN],
    "iteration without plan-run": ["intake", "--iteration", "i"],
    "previous without plan-run": ["read", "--run", "/r", "--previous", "none"],
    "refresh on intake": [*VERB_LINES["intake"], "--refresh"],
    "refresh on read": [*VERB_LINES["read"], "--refresh"],
    "take-over on intake": [*VERB_LINES["intake"], "--take-over"],
    "take-over on status": [*VERB_LINES["status"], "--take-over"],
    "a relative plan-run": ["intake", "--plan-run", "rel/dir", "--iteration", "i"],
    "a relative previous": [*VERB_LINES["intake"], "--previous", "rel/dir"],
    "take-over without the words": [*VERB_LINES["resume"], "--take-over"],
    "take-over missing the time": [
        *VERB_LINES["resume"],
        *["--take-over", "--source", "w", "--by", "robin", "--channel", "chat"],
    ],
    "words without take-over": [*VERB_LINES["resume"], "--source", "w"],
    "a ruling without the words": [
        *VERB_LINES["intake"],
        "--ruling",
        "iteration-key a b",
    ],
    "words without a ruling": [*VERB_LINES["intake"], "--by", "robin"],
    "a dashboard channel": [
        *VERB_LINES["resume"],
        *["--take-over", "--source", "w", "--by", "c", "--channel", "dashboard"],
        *["--at", "t"],
    ],
    "an empty iteration": ["intake", "--plan-run", ABSOLUTE_PLAN, "--iteration", " "],
    "retry with check": ["texts", "--check", "--run", "/r", "--retry"],
    "both texts modes": ["texts", "--prepare", "--check", "--run", "/r"],
    "no texts mode": ["texts", "--run", "/r"],
    "a run verb with no run": ["read"],
}


@pytest.mark.parametrize("name", list(BAD_MIXES))
def test_a_bad_flag_mix_gives_usage_and_writes_nothing(
    runner, tmp_path, monkeypatch, name
):
    for verb in NINE:
        stub(monkeypatch, verb, lambda ctx: {})
    assert_usage_stop(runner, tmp_path, *BAD_MIXES[name])


PASSING_MIXES = [
    VERB_LINES["intake"],
    [*VERB_LINES["intake"], "--previous", "none"],
    [*VERB_LINES["intake"], "--previous", "/abs/dir", "--config", "/abs/team.json"],
    [*VERB_LINES["intake"], "--ruling", "iteration-key a b"]
    + ["--source", "w", "--by", "robin", "--channel", "chat", "--at", "t"],
    [*VERB_LINES["intake"], "--ruling", "iteration-key a b"]
    + ["--source", "w", "--by", "robin", "--channel", "relay", "--relayed-by", "co"]
    + ["--at", "t"],
    [*VERB_LINES["resume"], "--refresh", "--config", "/abs/team.json"],
    [*VERB_LINES["resume"], "--take-over", "--source", "w", "--by", "robin"]
    + ["--channel", "chat", "--at", "t"],
    VERB_LINES["status"],
    ["texts", "--prepare", "--run", "/r", "--retry"],
    ["texts", "--check", "--run", "/r"],
]


@pytest.mark.parametrize("argv", PASSING_MIXES, ids=lambda a: " ".join(a)[:70])
def test_the_good_mixes_pass_the_usage_check(argv):
    parser = iterclick.build_parser()
    iterclick._check_usage(parser, parser.parse_args(argv))


# --- stops, waits and exit codes ---------------------------------------------------------------

STOPPING = [c for c in CODES if c["exit"] is not None and c["kind"] in ("stop", "wait")]


@pytest.mark.parametrize("entry", STOPPING, ids=lambda c: c["code"])
def test_a_stop_prints_its_code_the_exit_of_the_table_and_the_block_last(
    runner, tmp_path, monkeypatch, entry
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    code = entry["code"]
    stub(monkeypatch, "read", raising(iterclick._Stop(code)))
    done = runner.run("read", "--run", str(run_dir))
    word = "wait" if entry["kind"] == "wait" else "stop"
    assert done.code == entry["exit"]
    assert done.line == f"ITERCLICK read {word} code={code}"
    assert done.out.endswith(done.block_text) and done.out.startswith(done.line)
    skipped = code in ("E-CLK-NO-TOKEN", "E-CLK-CONFIG-MISSING")
    assert done.block["stop"] == code
    assert done.block["outcome"] == ("skipped" if skipped else "stopped")
    assert (run_dir / "result.md").read_text("utf-8") == done.block_text
    assert not (run_dir / "run.lock").exists()
    recorded = state.read_state(run_dir)["stop"]
    assert recorded == {"code": code, "step": "S1", "retry_after": None}
    last = (run_dir / "record.md").read_text("utf-8").splitlines()[-1]
    assert last.endswith(f" read {word} step=S1 code={code}")


def test_a_stop_after_a_good_verb_keeps_the_ended_step_in_the_block(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", lambda ctx: {})
    stub(monkeypatch, "derive", raising(iterclick._Stop("E-CLK-PLAN-SHAPE", key="x")))
    assert runner.run("read", "--run", str(run_dir)).code == 0
    done = runner.run("derive", "--run", str(run_dir))
    assert done.line == "ITERCLICK derive stop code=E-CLK-PLAN-SHAPE key=x"
    assert done.block["step"] == "S1" and done.block["run"] == RUN_ID
    assert state.read_state(run_dir)["steps"]["S2"]["ended"] is False


def test_an_ok_verb_clears_an_earlier_stop(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-READ", reason="network")))
    assert runner.run("read", "--run", str(run_dir)).code == 3
    assert state.read_state(run_dir)["stop"]["code"] == "E-CLK-READ"
    stub(monkeypatch, "read", lambda ctx: {})
    assert runner.run("read", "--run", str(run_dir)).code == 0
    assert state.read_state(run_dir)["stop"] is None


def test_a_run_folder_that_does_not_exist_is_run_not_found_with_a_block(
    runner, tmp_path, monkeypatch
):
    stub(monkeypatch, "read", lambda ctx: {})
    before = listing(tmp_path)
    done = runner.run("read", "--run", str(tmp_path / "no-such-run"))
    assert (
        done.code == 2 and done.line == "ITERCLICK read stop code=E-CLK-RUN-NOT-FOUND"
    )
    assert done.block["run"] is None and done.block["stop"] == "E-CLK-RUN-NOT-FOUND"
    assert listing(tmp_path) == before


def test_a_finishing_verb_sets_the_line_word_and_the_exit_code(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)

    def finish(ctx):
        ctx.values["outcome"] = "awaiting-approval"
        ctx.values["waits"] = ["preview approval"]
        ctx.line_status, ctx.exit_code = "wait", 5
        return {"outcome": "awaiting-approval"}

    stub(monkeypatch, "finish", finish)
    done = runner.run("finish", "--run", str(run_dir))
    assert done.code == 5
    assert done.line == "ITERCLICK finish wait outcome=awaiting-approval"
    assert done.block["waits"] == ["preview approval"]
    assert state.read_state(run_dir)["steps"]["S9"]["ended"] is True


def test_a_finishing_verb_without_an_outcome_is_an_unexpected_stop(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "finish", lambda ctx: {})
    done = runner.run("finish", "--run", str(run_dir))
    # the block follows the line now: an unexpected ending is a stop like any other
    assert done.code == 1 and done.line == "ITERCLICK finish stop reason=unexpected"
    assert done.block["outcome"] == "stopped" and done.block["stop"] is None
    assert not (run_dir / "run.lock").exists()


def broken(*args, **kwargs):
    raise OSError("disk trouble")


def test_a_failure_while_ending_still_prints_the_block_and_writes_the_contract(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    stub(monkeypatch, "read", lambda ctx: {})
    monkeypatch.setattr(state, "record", broken)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.err == "" and "Traceback" not in done.out
    assert done.line == "ITERCLICK read stop reason=unexpected"
    assert done.out.endswith(done.block_text) and done.block["outcome"] == "stopped"
    assert done.block["stop"] is None and done.block["run"] == RUN_ID
    contract = contract_of(plan)
    assert (contract["worker_status"], contract["reason"]) == ("failed", "unexpected")
    assert contract["iteration_clickup_return"] == done.block
    assert not (run_dir / "run.lock").exists()


def test_a_failure_while_ending_without_a_planning_folder_writes_no_contract(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path, plan_run=tmp_path / "no-such-plan")
    stub(monkeypatch, "read", lambda ctx: {})
    monkeypatch.setattr(state, "record", broken)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.err == "" and done.block["outcome"] == "stopped"
    assert not (tmp_path / "no-such-plan").exists()


def test_a_failure_while_ending_on_a_resume_writes_no_contract(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)

    def resume(ctx):
        ctx.take_lock(run_dir, "resume")

    stub(monkeypatch, "resume", resume)
    monkeypatch.setattr(state, "record", broken)
    done = runner.run(*argv_for("resume", run_dir, plan))
    assert done.code == 1 and done.block["outcome"] == "stopped"
    assert not (plan / "clickup").exists()


def test_a_lock_that_cannot_be_removed_does_not_change_the_result(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-AUTH")))
    monkeypatch.setattr(state, "release", broken)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 4 and done.line == "ITERCLICK read stop code=E-CLK-AUTH"
    assert done.err == "" and done.block["stop"] == "E-CLK-AUTH"


def test_a_release_that_fails_in_any_other_way_ends_as_one_unexpected_stop(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-AUTH")))

    def explode(*args, **kwargs):
        raise RuntimeError("boom")

    monkeypatch.setattr(state, "release", explode)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.err == "" and "Traceback" not in done.out
    assert done.line == "ITERCLICK read stop reason=unexpected"
    assert done.block["outcome"] == "stopped" and done.block["stop"] is None
    assert contract_of(plan)["reason"] == "unexpected"


def test_a_typed_error_that_cannot_become_its_stop_is_unexpected_not_a_traceback(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)
    # a retry time no calendar holds: turning it into a date raises inside the catch
    stub(monkeypatch, "read", raising(api.ClickUpError("rate_limited", 10**30)))
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.err == "" and "Traceback" not in done.out
    assert done.line == "ITERCLICK read stop reason=unexpected"
    assert done.block["outcome"] == "stopped"


# --- typed errors and unexpected ones ----------------------------------------------------------


def test_typed_errors_become_their_closed_stops(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    cases = [
        (
            state.StateError("E-CLK-STATE-INVALID", "text", iteration="demo"),
            4,
            "ITERCLICK read stop code=E-CLK-STATE-INVALID iteration=demo",
        ),
        (
            api.ClickUpError("auth"),
            4,
            "ITERCLICK read stop code=E-CLK-AUTH step=read",
        ),
        (
            api.ClickUpError("rate_limited", retry_at=1_797_000_060),
            3,
            "ITERCLICK read stop code=E-CLK-RATE-LIMITED step=read "
            "retry_after=2026-12-11T14:41:00Z",
        ),
        (
            api.ClickUpError("network"),
            3,
            "ITERCLICK read stop code=E-CLK-READ step=read reason=network",
        ),
    ]
    for error, exit_code, line in cases:
        stub(monkeypatch, "read", raising(error))
        done = runner.run("read", "--run", str(run_dir))
        assert (done.code, done.line) == (exit_code, line)
        assert not (run_dir / "run.lock").exists()
    recorded = state.read_state(run_dir)["stop"]
    assert recorded["code"] == "E-CLK-READ" and recorded["retry_after"] is None


def test_the_rate_limit_time_reaches_state_json(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", raising(api.ClickUpError("rate_limited", 1_797_000_060)))
    runner.run("read", "--run", str(run_dir))
    stop = state.read_state(run_dir)["stop"]
    assert stop["retry_after"] == "2026-12-11T14:41:00Z"


def test_a_write_the_client_refuses_is_unexpected_not_a_read_failure(
    runner, tmp_path, monkeypatch, token
):
    run_dir = make_run(tmp_path)

    def handler(ctx):
        ctx.client().request("POST", "/list/abc/task", {"name": "x"})

    stub(monkeypatch, "read", handler)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.line == "ITERCLICK read stop reason=unexpected"
    assert runner.fake.requests == []


def test_an_injected_exception_prints_unexpected_with_no_traceback_and_exit_1(
    runner, tmp_path, monkeypatch, token
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    stub(monkeypatch, "read", raising(RuntimeError("boom " + TOKEN)))
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 1 and done.line == "ITERCLICK read stop reason=unexpected"
    assert "Traceback" not in done.out + done.err and done.err == ""
    assert TOKEN not in done.out + (run_dir / "record.md").read_text("utf-8")
    assert done.block["outcome"] == "stopped" and done.block["stop"] is None
    assert not (run_dir / "run.lock").exists()
    recorded = state.read_state(run_dir)["stop"]
    assert recorded == {
        "code": None,
        "step": "S1",
        "retry_after": None,
        "reason": "unexpected",
    }
    assert "read stop step=S1 reason=unexpected" in (run_dir / "record.md").read_text()
    contract = contract_of(plan)
    assert contract["worker_status"] == "failed" and contract["reason"] == "unexpected"


def test_the_token_never_reaches_a_line_or_a_file(runner, tmp_path, monkeypatch, token):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", lambda ctx: {"note": TOKEN})
    done = runner.run("read", "--run", str(run_dir))
    assert done.line == "ITERCLICK read stop reason=unexpected"
    assert TOKEN not in done.out + done.err
    everything = "".join(
        p.read_text("utf-8") for p in run_dir.rglob("*") if p.is_file()
    )
    assert TOKEN not in everything


# --- the record and the hashes -----------------------------------------------------------------


def test_a_verb_appends_one_record_line_and_records_its_hashes(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path)
    source = run_dir / "inputs" / "plan-projection.json"
    source.write_text('{"v": 1}', encoding="utf-8")

    def handler(ctx):
        (ctx.run_dir / "live" / "clickup-1.json").write_text("[]", encoding="utf-8")
        ctx.inputs.append("inputs/plan-projection.json")
        ctx.outputs.append("live/clickup-1.json")
        return {}

    stub(monkeypatch, "read", handler)
    before = (run_dir / "record.md").read_text("utf-8").splitlines()
    runner.run("read", "--run", str(run_dir))
    after = (run_dir / "record.md").read_text("utf-8").splitlines()
    assert len(after) == len(before) + 1 and after[0] == "Status: incomplete"
    assert after[-1].endswith(" read ok step=S1")
    entry = state.read_state(run_dir)["steps"]["S1"]
    sha = hashlib.sha256
    assert entry["ended"] is True
    assert entry["inputs"] == {
        "inputs/plan-projection.json": sha(b'{"v": 1}').hexdigest()
    }
    assert entry["outputs"] == {"live/clickup-1.json": sha(b"[]").hexdigest()}
    assert not list(run_dir.rglob("*.tmp"))


# --- the run lock ------------------------------------------------------------------------------


def test_the_first_verb_takes_run_lock_and_the_next_one_keeps_it(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path, form="plan-run")
    lock = run_dir / "run.lock"
    seen = []

    def handler(ctx):
        seen.append(lock.exists())
        return {}

    stub(monkeypatch, "read", handler)
    stub(monkeypatch, "derive", handler)
    runner.run("read", "--run", str(run_dir))
    held = json.loads(lock.read_text("utf-8"))
    assert (
        held["verb"] == "read" and held["run"] == RUN_ID and held["form"] == "plan-run"
    )
    runner.run("derive", "--run", str(run_dir))
    assert seen == [True, True]
    assert json.loads(lock.read_text("utf-8")) == held  # the second verb took nothing


def test_a_verb_of_another_session_never_adopts_or_releases_a_held_run_lock(
    runner, tmp_path, monkeypatch
):
    run_dir = make_run(tmp_path, form="plan-run")
    lock = run_dir / "run.lock"
    ran = []

    def handler(ctx):
        ran.append(ctx.verb)
        return {}

    stub(monkeypatch, "read", handler)
    stub(monkeypatch, "derive", handler)
    stub(monkeypatch, "finish", handler)
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "session-a")
    runner.run("read", "--run", str(run_dir))
    held = json.loads(lock.read_text("utf-8"))
    assert held["session"] == "session-a"

    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", "session-b")
    for verb in ("derive", "finish"):  # finish would release a lock it holds
        done = runner.run(verb, "--run", str(run_dir))
        assert (
            done.code == 4
            and done.line == f"ITERCLICK {verb} stop code=E-CLK-RUN-LOCKED"
        )
        assert json.loads(lock.read_text("utf-8")) == held
    assert ran == ["read"]

    monkeypatch.setenv(
        "CLAUDE_CODE_SESSION_ID", "session-a"
    )  # its own next verb still works
    assert runner.run("derive", "--run", str(run_dir)).code == 0
    assert ran == ["read", "derive"] and json.loads(lock.read_text("utf-8")) == held


def test_a_take_over_hands_the_run_lock_to_the_session_that_took_it(tmp_path):
    run_dir = make_run(tmp_path, form="plan-run")
    state.lock(
        run_dir / "run.lock", {"run": RUN_ID, "verb": "read", "form": "plan-run"}
    )
    owner = state.take_over(run_dir, "the person said so", "session-b")
    assert owner["session"] == "session-b"
    assert (
        json.loads((run_dir / "run.lock").read_text("utf-8"))["session"] == "session-b"
    )


def test_finish_and_a_stop_release_the_lock_they_hold(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", lambda ctx: {})
    stub(monkeypatch, "derive", raising(iterclick._Stop("E-CLK-PLAN-SHAPE")))
    stub(monkeypatch, "finish", lambda ctx: ctx.values.update(outcome="complete"))
    runner.run("read", "--run", str(run_dir))
    assert (run_dir / "run.lock").exists()
    runner.run("derive", "--run", str(run_dir))
    assert not (run_dir / "run.lock").exists()
    runner.run("read", "--run", str(run_dir))
    assert (run_dir / "run.lock").exists()
    assert runner.run("finish", "--run", str(run_dir)).code == 0
    assert not (run_dir / "run.lock").exists()


def test_a_verb_that_cannot_take_the_lock_leaves_the_holders_lock_alone(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    other = state.lock(
        run_dir / "run.lock", {"run": RUN_ID, "verb": "resume", "form": "resume"}
    )

    def intake(ctx):
        ctx.take_lock(run_dir, "plan-run")

    stub(monkeypatch, "intake", intake)
    done = runner.run(*argv_for("intake", run_dir, plan))
    assert done.code == 4 and done.line == "ITERCLICK intake stop code=E-CLK-RUN-LOCKED"
    assert json.loads((run_dir / "run.lock").read_text("utf-8")) == other
    assert done.block["run"] is None  # the verb never held the run


def test_the_first_verb_of_a_start_makes_its_own_lock_and_a_stop_releases_it(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)

    def intake(ctx):
        ctx.take_lock(run_dir, "plan-run")
        assert (run_dir / "run.lock").exists()
        raise iterclick._Stop("E-CLK-AUTH")

    stub(monkeypatch, "intake", intake)
    done = runner.run(*argv_for("intake", run_dir, plan))
    assert done.code == 4 and not (run_dir / "run.lock").exists()
    assert done.block["run"] == RUN_ID
    assert (run_dir / "result.md").read_text("utf-8") == done.block_text


# --- the client --------------------------------------------------------------------------------


def test_the_client_of_a_handler_reads_with_the_injected_pieces_and_never_writes(
    runner, tmp_path, monkeypatch, token
):
    run_dir = make_run(tmp_path)

    def handler(ctx):
        client = ctx.client()
        assert client.get_user()
        with pytest.raises(api.ClickUpError) as refused:
            client.request("POST", "/list/abc/task", {"name": "x"})
        assert refused.value.reason == "not_allowed"
        assert ctx.utcnow().isoformat() == "2026-12-11T14:40:00+00:00"
        assert ctx.home == runner.home and ctx.project_root == runner.project_root
        return {}

    stub(monkeypatch, "read", handler)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 0, done.out
    assert runner.fake.paths() == ["/user"] and runner.fake.writes() == []
    assert runner.sleeps == []


def test_the_runner_fails_a_test_that_saw_a_write(runner, tmp_path, monkeypatch):
    run_dir = make_run(tmp_path)
    stub(monkeypatch, "read", lambda ctx: {})
    runner.fake.requests.append({"method": "POST", "path": "/list/abc/task"})
    with pytest.raises(AssertionError, match="ClickUp write"):
        runner.run("read", "--run", str(run_dir))


# --- the contract of a --plan-run start (design 12.3) ------------------------------------------


def worker_row(code):
    if code == "E-CLK-ITERATION-KEY":
        return "partial", None
    return "failed", {
        "E-CLK-NO-TOKEN": "no_token",
        "E-CLK-CONFIG-MISSING": "config_missing",
    }.get(code, code)


@pytest.mark.parametrize("entry", STOPPING, ids=lambda c: c["code"])
def test_a_stop_after_s0_writes_the_contract_row_of_its_code(
    runner, tmp_path, monkeypatch, entry
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    code = entry["code"]
    stub(monkeypatch, "derive", raising(iterclick._Stop(code)))
    done = runner.run("derive", "--run", str(run_dir))
    contract = contract_of(plan)
    status, reason = worker_row(code)
    assert (contract["worker_status"], contract["reason"]) == (status, reason)
    assert contract["worker_contract_version"] == "1" and contract["artifacts"] == []
    assert contract["blocked_question"] is None
    assert contract["command"] == (
        f"/sc:iteration-clickup --plan-run {plan} --iteration {ITERATION_ID}"
    )
    assert contract["iteration_clickup_return"] == done.block
    if code == "E-CLK-ITERATION-KEY":
        assert contract["report_path"] is None
        assert done.block["waits"] == ["iteration-key ruling"]
    else:
        assert contract["report_path"] == str(run_dir / "result.md")
        assert done.block["waits"] == []


def test_a_second_iteration_key_waits_with_a_partial_contract_and_no_run(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    root = tmp_path / "index-root"
    root.mkdir()
    same = {"title": "Iteration 4", "start": "2026-12-07", "end": "2026-12-20"}
    state.iteration_key(root, {"id": "a", **same}, "demo")

    def intake(ctx):
        state.iteration_key(root, {"id": "b", **same}, "demo")

    stub(monkeypatch, "intake", intake)
    done = runner.run("intake", "--plan-run", str(plan), "--iteration", "b")
    assert (
        done.code == 5 and done.line == "ITERCLICK intake wait code=E-CLK-ITERATION-KEY"
    )
    block = done.block
    assert block["outcome"] == "stopped" and block["waits"] == ["iteration-key ruling"]
    assert block["run"] is None and block["preview"] is None
    ruling = "iteration-key b demo-iteration-4"
    assert len(block["escalations"]) == 1 and ruling in block["escalations"][0]
    command = f"/sc:iteration-clickup --plan-run {plan} --iteration b"
    assert block["next"] == f'{command} with the line "{ruling}"'
    contract = contract_of(plan)
    assert contract["worker_status"] == "partial" and contract["reason"] is None
    assert contract["report_path"] is None and contract["command"] == command
    assert contract["iteration_clickup_return"] == block


def test_a_stop_before_any_run_folder_exists_writes_the_contract_without_a_report(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    stub(monkeypatch, "intake", raising(iterclick._Stop("E-CLK-NO-TOKEN")))
    done = runner.run("intake", "--plan-run", str(plan), "--iteration", "i")
    assert done.code == 2 and done.block["outcome"] == "skipped"
    contract = contract_of(plan)
    assert contract["worker_status"] == "failed" and contract["reason"] == "no_token"
    assert contract["report_path"] is None
    assert contract["iteration_clickup_return"]["run"] is None
    assert contract["iteration_clickup_return"]["waits"] == []


def test_a_start_whose_planning_folder_does_not_exist_writes_nothing(
    runner, tmp_path, monkeypatch
):
    stub(monkeypatch, "intake", raising(iterclick._Stop("E-CLK-AUTH")))
    before = listing(tmp_path)
    done = runner.run("intake", "--plan-run", ABSOLUTE_PLAN, "--iteration", "i")
    assert done.code == 4 and done.block["stop"] == "E-CLK-AUTH"
    assert listing(tmp_path) == before and not Path(ABSOLUTE_PLAN).exists()


def test_a_start_that_ends_well_before_finish_writes_no_contract(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)

    def intake(ctx):
        ctx.take_lock(run_dir, "plan-run")
        return {}

    stub(monkeypatch, "intake", intake)
    stub(monkeypatch, "read", lambda ctx: {})
    assert runner.run(*argv_for("intake", run_dir, plan)).code == 0
    assert runner.run("read", "--run", str(run_dir)).code == 0
    assert not (plan / "clickup").exists()


OUTCOMES = [
    ("complete", "succeeded", [], 0),
    ("awaiting-approval", "partial", ["preview approval"], 5),
    ("partial", "partial", [], 1),
]


@pytest.mark.parametrize("outcome, status, waits, exit_code", OUTCOMES)
def test_finish_writes_the_contract_row_of_its_outcome(
    runner, tmp_path, monkeypatch, outcome, status, waits, exit_code
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    (run_dir / "preview.md").write_text("preview", encoding="utf-8")

    def finish(ctx):
        ctx.values.update(outcome=outcome, waits=waits, counts={"create": 2})
        ctx.exit_code = exit_code
        return {}

    stub(monkeypatch, "finish", finish)
    done = runner.run("finish", "--run", str(run_dir))
    assert done.code == exit_code
    contract = contract_of(plan)
    assert (contract["worker_status"], contract["reason"]) == (status, None)
    assert contract["report_path"] == str(run_dir / "preview.md")
    block = contract["iteration_clickup_return"]
    assert block == done.block and block["outcome"] == outcome
    assert block["preview"] == str(run_dir / "preview.md") and block["waits"] == waits
    assert block["counts"]["create"] == 2 and block["counts"]["unknown"] == 0


def test_a_resume_never_writes_the_contract(runner, tmp_path, monkeypatch):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, form="plan-run", plan_run=plan)

    def resume(ctx):
        ctx.take_lock(run_dir, "resume")
        raise iterclick._Stop("E-CLK-PLAN-NOT-READY")

    stub(monkeypatch, "resume", resume)
    done = runner.run(*argv_for("resume", run_dir, plan))
    assert done.code == 4 and done.block["stop"] == "E-CLK-PLAN-NOT-READY"
    assert not (plan / "clickup").exists()


def test_the_later_verbs_of_a_resume_write_no_contract_either(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, form="plan-run", plan_run=plan)

    def resume(ctx):
        ctx.take_lock(run_dir, "resume")
        return {}

    stub(monkeypatch, "resume", resume)
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-READ")))
    stub(monkeypatch, "finish", lambda ctx: ctx.values.update(outcome="complete"))
    assert runner.run(*argv_for("resume", run_dir, plan)).code == 0
    assert runner.run("read", "--run", str(run_dir)).code == 3
    assert not (plan / "clickup").exists()
    resume_again = runner.run(*argv_for("resume", run_dir, plan))
    assert resume_again.code == 0
    assert runner.run("finish", "--run", str(run_dir)).code == 0
    assert not (plan / "clickup").exists()


def test_a_status_never_writes_the_contract(runner, tmp_path, monkeypatch):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, form="plan-run", plan_run=plan)

    def status(ctx):
        ctx.take_lock(run_dir, "status")
        ctx.values["outcome"] = "complete"
        return {}

    stub(monkeypatch, "status", status)
    assert runner.run(*argv_for("status", run_dir, plan)).code == 0
    assert not (plan / "clickup").exists() and not (run_dir / "run.lock").exists()


def test_the_next_command_of_a_resumable_stop_names_the_resume(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-READ")))
    done = runner.run("read", "--run", str(run_dir))
    assert done.block["next"] == f"/sc:iteration-clickup --resume {RUN_ID}"
    stub(monkeypatch, "read", raising(iterclick._Stop("E-CLK-AUTH")))
    fresh = runner.run("read", "--run", str(run_dir))
    assert fresh.block["next"] == (
        f"/sc:iteration-clickup --plan-run {plan} --iteration {ITERATION_ID}"
    )


# --- the result block and the contract text of lib/state.py ------------------------------------

FULL = {
    "run": RUN_ID,
    "step": "S4",
    "outcome": "awaiting-approval",
    "preview": "/made-up/runs/preview.md",
    "codes": {"push": "123456789012", "rollover": "9d484e60b603", "handmade": None},
    "counts": {"create": 3, "update": 1},
    "waits": ["preview approval", "push approval"],
    "escalations": [
        'Say which task to keep: it has a colon, "quotes" and a dash ' + chr(0x2014)
    ],
    "stop": None,
    "next": "/sc:iteration-clickup --resume icu-x (read /made-up/preview.md first)",
}
BLOCK_KEYS = {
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


def test_the_result_block_parses_and_keeps_every_value():
    text = state.result_block(FULL)
    data = yaml.safe_load(text)["iteration_clickup_return"]
    assert set(data) == BLOCK_KEYS
    assert data["codes"] == {
        "push": "123456789012",
        "rollover": "9d484e60b603",
        "handmade": None,
    }
    assert data["counts"] == {
        **dict.fromkeys(state.COUNT_KEYS, 0),
        "create": 3,
        "update": 1,
    }
    assert data["escalations"] == FULL["escalations"] and data["next"] == FULL["next"]
    assert data["run"] == RUN_ID and data["step"] == "S4" and data["stop"] is None
    assert chr(0x2014) not in text and chr(0x2013) not in text
    assert state.result_block(FULL) == text  # the same values, the same bytes


@pytest.mark.parametrize("outcome", state.OUTCOMES)
def test_the_minimal_block_has_every_key_for_every_outcome(outcome):
    data = yaml.safe_load(state.result_block({"outcome": outcome}))
    data = data["iteration_clickup_return"]
    assert set(data) == BLOCK_KEYS and data["outcome"] == outcome
    assert data["run"] is None and data["waits"] == [] and data["next"] is None
    assert data["codes"] == {"push": None, "rollover": None, "handmade": None}
    assert data["counts"] == dict.fromkeys(state.COUNT_KEYS, 0)


@pytest.mark.parametrize(
    "bad",
    [
        {"outcome": "done"},
        {"outcome": "complete", "step": "S10"},
        {"outcome": "stopped", "stop": "E-CLK-NOPE"},
        {"outcome": "complete", "waits": ["something"]},
        {"outcome": "complete", "counts": {"bogus": 1}},
        {"outcome": "complete", "counts": {"create": -1}},
        {"outcome": "complete", "counts": {"create": True}},
        {"outcome": "complete", "codes": {"push": "XYZ"}},
        {"outcome": "complete", "codes": {"nope": None}},
        {"outcome": "complete", "preview": "relative/preview.md"},
        {"outcome": "complete", "escalations": ["two\nlines"]},
        {"outcome": "complete", "next": ""},
        {},
    ],
)
def test_a_value_outside_the_closed_lists_is_refused(bad):
    assert yaml.safe_load(state.result_block({"outcome": "complete"}))
    with pytest.raises(ValueError):
        state.result_block(bad)


def test_a_template_whose_markers_are_not_the_ten_is_refused(tmp_path, monkeypatch):
    text = (TEMPLATES / "build" / "result.md").read_text("utf-8")
    for broken in (text.replace("{{STOP}}", ""), text + "extra: {{OTHER}}\n"):
        path = tmp_path / "result.md"
        path.write_text(broken, encoding="utf-8")
        monkeypatch.setattr(state, "RESULT_TEMPLATE", path)
        with pytest.raises(ValueError, match="markers"):
            state.result_block({"outcome": "complete"})


def test_the_result_template_has_only_name_markers_and_no_status_line():
    text = (TEMPLATES / "build" / "result.md").read_text("utf-8")
    assert sorted(re.findall(r"\{\{([A-Z_]+)\}\}", text)) == sorted(state.MARKERS)
    assert "{{" not in re.sub(r"\{\{[A-Z_]+\}\}", "", text)
    assert "}}" not in re.sub(r"\{\{[A-Z_]+\}\}", "", text)
    assert not any(line.startswith("Status:") for line in text.splitlines())
    assert chr(0x2014) not in text and chr(0x2013) not in text
    assert text.splitlines()[0] == "iteration_clickup_return:"


ROWS = [
    ("complete", None, "succeeded", None),
    ("awaiting-approval", None, "partial", None),
    ("partial", None, "partial", None),
    ("skipped", "E-CLK-NO-TOKEN", "failed", "no_token"),
    ("skipped", "E-CLK-CONFIG-MISSING", "failed", "config_missing"),
    ("stopped", "E-CLK-ITERATION-KEY", "partial", None),
    ("stopped", "E-CLK-AUTH", "failed", "E-CLK-AUTH"),
    ("stopped", None, "failed", "unexpected"),
]


@pytest.mark.parametrize("outcome, stop, status, reason", ROWS)
def test_the_contract_text_follows_the_outcome_table(outcome, stop, status, reason):
    values = {**FULL, "outcome": outcome, "stop": stop, "waits": []}
    values.update(command="/sc:iteration-clickup --plan-run /p --iteration i")
    values.update(report_path="/made-up/runs/result.md")
    data = yaml.safe_load(state.contract_text(values))
    assert list(data)[:7] == [
        "worker_contract_version",
        "worker_status",
        "command",
        "report_path",
        "artifacts",
        "blocked_question",
        "reason",
    ]
    assert (data["worker_status"], data["reason"]) == (status, reason)
    assert data["worker_contract_version"] == "1" and data["artifacts"] == []
    assert (
        data["blocked_question"] is None
        and data["report_path"] == values["report_path"]
    )
    assert data["iteration_clickup_return"]["outcome"] == outcome
    assert data["iteration_clickup_return"]["stop"] == stop


def test_the_contract_text_refuses_what_the_table_does_not_know():
    with pytest.raises(ValueError):
        state.contract_text({"outcome": "skipped", "stop": "E-CLK-AUTH"})
    with pytest.raises(ValueError):
        state.contract_text({"outcome": "complete", "report_path": "relative.md"})
    with pytest.raises(ValueError):
        state.contract_text({"outcome": "complete", "worker_status": "blocked"})
    assert state.contract_text({"outcome": "complete"})


# --- the two templates -------------------------------------------------------------------------


def test_the_record_template_passes_the_stub_first_check(tmp_path):
    fake_skill = tmp_path / "skill"
    (fake_skill / "templates").mkdir(parents=True)
    shutil.copy(TEMPLATES / "record.md", fake_skill / "templates" / "record.md")
    check_templates_stub_first(fake_skill)
    path = fake_skill / "templates" / "record.md"
    good = path.read_text("utf-8")
    for broken in (
        good.replace("Status: incomplete", "Status: done", 1),
        good.replace("<!-- fill -->", "", 1),
        good.rsplit("\n<!--", 1)[0] + "\n",
    ):
        path.write_text(broken, encoding="utf-8")
        with pytest.raises(AssertionError):
            check_templates_stub_first(fake_skill)
