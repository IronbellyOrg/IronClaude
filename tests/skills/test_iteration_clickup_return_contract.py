"""The return contract of ``/sc:iteration-clickup`` and the result block (design 12.3), pinned.

The planning skill's wave 13 reads ``<planning run dir>/clickup/return-contract.yaml``; a person reads the result block the
command prints last. This file pins both: the WC-4 worker fields and the keys of ``iteration_clickup_return`` are exactly
those of design 12.3; the outcome table gives each outcome its ``worker_status`` and reason; a ``--plan-run`` start writes
the contract on every outcome (a stop after S0 included) and a ``--resume`` never does; a ``--plan-run`` start sends no
write to ClickUp even when an earlier run of the iteration holds an approval file; and five golden result files match the
block the code renders.

The fakes, the made-up run folders and the isolated loader come from the ``iteration_clickup`` test package (this skill's
``lib`` package has the same name as the planning skill's, so it is only ever loaded through ``loader.py``). Every case runs
on a fake ClickUp transport and made-up ids, under the same guard as that folder: no real token and no network.
"""

import json
import os
import re
from pathlib import Path

import pytest
import yaml

from tests.skills.iteration_clickup import planrun
from tests.skills.iteration_clickup.fake_clickup import Response
from tests.skills.iteration_clickup.finish_kit import Runner, build
from tests.skills.iteration_clickup.guard import apply_guard, block_network
from tests.skills.iteration_clickup.idrules import string_problems
from tests.skills.iteration_clickup.journal_kit import install_clock
from tests.skills.iteration_clickup.loader import FIXTURES, SKILL, load_lib
from tests.skills.iteration_clickup.preview_kit import LISTING, TOKEN, ctask, make
from tests.skills.iteration_clickup.runs import OWN_KEY, RUN_ID, team_file
from tests.skills.iteration_clickup.verbs import VerbRunner

api = load_lib("clickup_api")
state = load_lib("state")

MODULE = Path(__file__).name
GOLDEN = FIXTURES / "result"
WORKER_KEYS = [
    "worker_contract_version",
    "worker_status",
    "command",
    "report_path",
    "artifacts",
    "blocked_question",
    "reason",
    "iteration_clickup_return",
]
BLOCK_KEYS = [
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
]
CODE_KEYS = ["push", "rollover", "handmade"]
COUNT_KEYS = [
    "create",
    "unchanged",
    "update",
    "close",
    "comment",
    "reassign",
    "leave",
    "handmade",
    "unknown",
]
WAITS = [
    "preview approval",
    "push approval",
    "rollover approval",
    "hand-made approval",
    "iteration-key ruling",
]
OUTCOMES = ["awaiting-approval", "complete", "partial", "skipped", "stopped"]
CONTRACT = "return-contract.yaml"


@pytest.fixture(autouse=True)
def guard(monkeypatch):
    apply_guard(monkeypatch, os.environ, MODULE)
    block_network(monkeypatch, MODULE)
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)


def contract_of(plan_run):
    folder = Path(plan_run) / "clickup"
    return yaml.safe_load((folder / CONTRACT).read_text("utf-8"))


def start_command(world):
    return f"/sc:iteration-clickup --plan-run {world.plan_run} --iteration {planrun.ITERATION['id']}"


# ---------------------------------------------------------------- the fields of design 12.3
def canonical(outcome="awaiting-approval", **change):
    values = {
        "run": RUN_ID,
        "step": "S9",
        "outcome": outcome,
        "preview": f"/state/{OWN_KEY}/runs/{RUN_ID}/preview.md",
        "codes": {"push": "a1b2c3d4e5f6"},
        "counts": {"create": 5},
        "waits": ["preview approval"],
        "escalations": ["one sentence"],
        "stop": None,
        "next": "/sc:iteration-clickup --resume x",
        "command": "/sc:iteration-clickup --plan-run /plans/p --iteration i",
        "report_path": "/state/preview.md",
    }
    values.update(change)
    return values


@pytest.mark.parametrize(
    "values",
    [
        canonical(),
        canonical("complete", waits=[], escalations=[], codes={}, next=None),
        canonical("partial"),
        canonical("stopped", stop="E-CLK-AUTH", waits=[], escalations=[]),
        canonical("skipped", stop="E-CLK-NO-TOKEN", run=None, step=None, preview=None),
    ],
    ids=OUTCOMES[::-1],
)
def test_the_worker_fields_and_the_return_keys_are_exactly_those_of_design_12_3(values):
    data = yaml.safe_load(state.contract_text(values))
    assert list(data) == WORKER_KEYS
    assert data["worker_contract_version"] == "1"
    assert data["artifacts"] == [] and data["blocked_question"] is None
    block = data["iteration_clickup_return"]
    assert list(block) == BLOCK_KEYS
    assert list(block["codes"]) == CODE_KEYS and list(block["counts"]) == COUNT_KEYS
    assert block["outcome"] in OUTCOMES and set(block["waits"]) <= set(WAITS)
    # the printed block is the same keys without the worker fields
    printed = yaml.safe_load(state.result_block(values))
    assert list(printed) == ["iteration_clickup_return"]
    assert printed["iteration_clickup_return"] == block


def test_the_result_template_names_the_ten_keys_of_the_block_in_order():
    text = (SKILL / "templates" / "build" / "result.md").read_text("utf-8")
    assert re.findall(r"(?m)^  ([a-z_]+): \{\{[A-Z]+\}\}$", text) == BLOCK_KEYS
    assert text.startswith("iteration_clickup_return:\n")


def test_the_contract_is_the_seven_worker_lines_and_then_the_block():
    values = canonical()
    text = state.contract_text(values)
    head, block = text.split("iteration_clickup_return:\n", 1)
    assert head == (
        'worker_contract_version: "1"\n'
        "worker_status: partial\n"
        'command: "/sc:iteration-clickup --plan-run /plans/p --iteration i"\n'
        'report_path: "/state/preview.md"\n'
        "artifacts: []\n"
        "blocked_question: null\n"
        "reason: null\n"
    )
    assert "iteration_clickup_return:\n" + block == state.result_block(values)


@pytest.mark.parametrize(
    "outcome, stop, status, reason",
    [
        ("complete", None, "succeeded", None),
        ("awaiting-approval", None, "partial", None),
        ("partial", None, "partial", None),
        ("skipped", "E-CLK-NO-TOKEN", "failed", "no_token"),
        ("skipped", "E-CLK-CONFIG-MISSING", "failed", "config_missing"),
        ("stopped", "E-CLK-ITERATION-KEY", "partial", None),
        ("stopped", "E-CLK-AUTH", "failed", "E-CLK-AUTH"),
        ("stopped", "E-CLK-PAGE-CAP", "failed", "E-CLK-PAGE-CAP"),
        ("stopped", None, "failed", "unexpected"),
    ],
)
def test_each_outcome_gives_its_worker_status_and_reason(outcome, stop, status, reason):
    values = canonical(outcome, stop=stop)
    assert state.worker_fields(values) == (status, reason)
    data = yaml.safe_load(state.contract_text(values))
    assert (data["worker_status"], data["reason"]) == (status, reason)


def test_blocked_is_never_written_and_a_skipped_run_needs_one_of_its_two_stops():
    with pytest.raises(ValueError):
        state.contract_text(canonical(worker_status="blocked"))
    with pytest.raises(ValueError):
        state.worker_fields(canonical("skipped", stop="E-CLK-AUTH"))


# ---------------------------------------------------------------- the five golden result files
LINK = "https://app.example.test/t/task000"
APPROVALS = "Approvals are not built in this version, so this preview is a report only"
DEMO_RUN = "icu-demo-iteration-run-a"
DEMO_PREVIEW = f"/state/demo-iteration/runs/{DEMO_RUN}/preview.md"
DEMO_RESUME = f"/sc:iteration-clickup --resume {DEMO_RUN} (read {DEMO_PREVIEW} first)"
DEMO_START = "/sc:iteration-clickup --plan-run /plans/demo-run --iteration it-demo-1"


def zeros(**some):
    return {key: some.get(key, 0) for key in COUNT_KEYS}


GOLDEN_BLOCKS = {
    "awaiting_approval.md": {
        "run": DEMO_RUN,
        "step": "S9",
        "outcome": "awaiting-approval",
        "preview": DEMO_PREVIEW,
        "codes": {"push": "a1b2c3d4e5f6", "rollover": None, "handmade": None},
        "counts": zeros(create=5, unchanged=2),
        "waits": ["preview approval"],
        "escalations": [APPROVALS],
        "stop": None,
        "next": DEMO_RESUME,
    },
    "complete.md": {
        "run": DEMO_RUN,
        "step": "S9",
        "outcome": "complete",
        "preview": DEMO_PREVIEW,
        "codes": dict.fromkeys(CODE_KEYS),
        "counts": zeros(unchanged=7),
        "waits": [],
        "escalations": [],
        "stop": None,
        "next": None,
    },
    "partial.md": {
        "run": DEMO_RUN,
        "step": "S9",
        "outcome": "partial",
        "preview": DEMO_PREVIEW,
        "codes": {"push": None, "rollover": "9d484e60b603", "handmade": None},
        "counts": zeros(unchanged=5, close=2, comment=1, unknown=1),
        "waits": ["preview approval"],
        "escalations": [
            APPROVALS,
            f"E-CLK-DUPLICATE-FOUND: task alpha ceri exists 2 times ({LINK}1 and {LINK}2). "
            "Close one of them with a comment; do not delete it, because it may hold logged time.",
        ],
        "stop": None,
        "next": DEMO_RESUME,
    },
    "stopped.md": {
        "run": DEMO_RUN,
        "step": "S0",
        "outcome": "stopped",
        "preview": None,
        "codes": dict.fromkeys(CODE_KEYS),
        "counts": zeros(),
        "waits": [],
        "escalations": [],
        "stop": "E-CLK-AUTH",
        "next": DEMO_START,
    },
    "skipped.md": {
        "run": None,
        "step": None,
        "outcome": "skipped",
        "preview": None,
        "codes": dict.fromkeys(CODE_KEYS),
        "counts": zeros(),
        "waits": [],
        "escalations": [],
        "stop": "E-CLK-NO-TOKEN",
        "next": DEMO_START,
    },
}


def test_there_is_one_golden_file_for_each_of_the_five_outcomes():
    assert sorted(p.name for p in GOLDEN.iterdir()) == sorted(GOLDEN_BLOCKS)
    assert sorted(b["outcome"] for b in GOLDEN_BLOCKS.values()) == OUTCOMES


@pytest.mark.parametrize("name", sorted(GOLDEN_BLOCKS))
def test_a_golden_result_file_matches_the_rendered_block_and_its_meaning(name):
    expected = GOLDEN_BLOCKS[name]
    text = (GOLDEN / name).read_text("utf-8")
    # byte for byte what the code renders for these values ...
    assert text == state.result_block(expected)
    # ... and, read as YAML, what the design says the values mean (so the golden is not just the code's own echo)
    assert yaml.safe_load(text) == {"iteration_clickup_return": expected}
    assert list(yaml.safe_load(text)["iteration_clickup_return"]) == BLOCK_KEYS
    # made-up ids only (the strict rule of the folder), no dash characters and no token
    assert string_problems(text, strict=True) == []
    assert chr(0x2014) not in text and chr(0x2013) not in text and TOKEN not in text


# ---------------------------------------------------------------- a --plan-run start writes the contract on every outcome
def run_finish(tmp_path, capsys, monkeypatch, case):
    """A run at the end of S4 whose ``finish`` ends as ``case`` says; returns ``(world, done)``."""
    world = build(tmp_path, capsys, monkeypatch, map_all=case != "awaiting-approval")
    if case == "partial":  # a task made twice
        item = world.kit.item(["task", "alpha", "ceri"])
        world.listed.append(ctask("task0599", name=item["name"], parent="task0501"))
    return world, world.finish()


@pytest.mark.parametrize(
    "case, status, code",
    [
        ("complete", "succeeded", 0),
        ("awaiting-approval", "partial", 5),
        ("partial", "partial", 1),
    ],
)
def test_finish_of_a_plan_run_start_writes_the_contract_of_its_outcome(
    tmp_path, capsys, monkeypatch, case, status, code
):
    world, done = run_finish(tmp_path, capsys, monkeypatch, case)
    assert done.code == code, done.out
    data = contract_of(world.plan_run)
    assert list(data) == WORKER_KEYS
    assert (data["worker_status"], data["reason"]) == (status, None)
    assert data["command"] == start_command(world)
    assert data["report_path"] == str(world.run_dir / "preview.md")
    # the contract holds the printed block, value for value
    assert data["iteration_clickup_return"] == done.block
    assert done.block["outcome"] == case
    assert TOKEN not in (world.plan_run / "clickup" / CONTRACT).read_text("utf-8")
    assert [p.name for p in (world.plan_run / "clickup").iterdir()] == [CONTRACT]


def test_a_stop_after_s0_writes_the_contract_with_the_stop_code_as_its_reason(
    tmp_path, capsys
):
    routes = {LISTING: Response({"err": "Token invalid"}, 401)}
    kit = make(tmp_path, capsys, routes=routes, gh=Runner(), snapshot=False)
    directory = str(kit.run_dir)
    assert kit.runner.run("import", "--run", directory).code == 0
    done = kit.runner.run("read", "--run", directory)
    assert " ".join(done.line.split()[:4]) == "ITERCLICK read stop code=E-CLK-AUTH"
    data = contract_of(kit.run.plan_run)
    assert (data["worker_status"], data["reason"]) == ("failed", "E-CLK-AUTH")
    block = data["iteration_clickup_return"]
    assert (block["outcome"], block["step"], block["stop"]) == (
        "stopped",
        "S0",
        "E-CLK-AUTH",
    )
    assert block == done.block
    # no preview yet: the report is the result file of the run
    assert data["report_path"] == str(kit.run_dir / "result.md")
    assert (kit.run_dir / "result.md").is_file()


def intake(tmp_path, capsys, *extra, config=True):
    plan_run = tmp_path / "plan-run"
    plan_run.mkdir()
    root = tmp_path / "state"
    root.mkdir()
    team = tmp_path / "team.json"
    if config:
        team.write_text(json.dumps(team_file(root)), encoding="utf-8")
    runner = VerbRunner(tmp_path, capsys)
    done = runner.run(
        "intake",
        "--plan-run",
        str(plan_run),
        "--iteration",
        planrun.ITERATION["id"],
        "--config",
        str(team),
        *extra,
    )
    return plan_run, done


def test_a_start_with_no_token_writes_a_skipped_contract(tmp_path, capsys, monkeypatch):
    monkeypatch.delenv(api.TOKEN_VARIABLE)
    plan_run, done = intake(tmp_path, capsys)
    assert (
        " ".join(done.line.split()[:4]) == "ITERCLICK intake stop code=E-CLK-NO-TOKEN"
    )
    data = contract_of(plan_run)
    assert (data["worker_status"], data["reason"]) == ("failed", "no_token")
    assert data["iteration_clickup_return"]["outcome"] == "skipped"
    assert (
        data["report_path"] is None and data["iteration_clickup_return"]["run"] is None
    )


def test_a_start_with_no_team_file_writes_a_skipped_contract(tmp_path, capsys):
    plan_run, done = intake(tmp_path, capsys, config=False)
    assert (
        " ".join(done.line.split()[:4])
        == "ITERCLICK intake stop code=E-CLK-CONFIG-MISSING"
    )
    data = contract_of(plan_run)
    assert (data["worker_status"], data["reason"]) == ("failed", "config_missing")
    assert data["iteration_clickup_return"]["outcome"] == "skipped"


# ---------------------------------------------------------------- a --resume never writes it
SENTINEL = "worker_status: partial  # a contract an earlier start wrote\n"


def test_a_resume_and_the_finish_after_it_never_write_the_contract(
    tmp_path, capsys, monkeypatch
):
    world = build(tmp_path, capsys, monkeypatch)
    world.contract.write_text(SENTINEL, encoding="utf-8")
    team = tmp_path / "team.json"
    team.write_bytes((world.run_dir / "config.lock.json").read_bytes())
    resumed = world.runner.run("resume", "--run-id", RUN_ID, "--config", str(team))
    assert resumed.code == 0, resumed.out
    done = (
        world.finish()
    )  # the verb of the resumed invocation: its lock has the form resume
    assert done.code == 5 and done.block["outcome"] == "awaiting-approval"
    assert world.contract.read_text("utf-8") == SENTINEL
    # a status never writes it either, and prints the same keys in its block
    status = world.runner.run("status", "--run-id", RUN_ID, "--config", str(team))
    assert list(status.block) == BLOCK_KEYS
    assert world.contract.read_text("utf-8") == SENTINEL


# ---------------------------------------------------------------- a --plan-run start sends no write
def write_approval(path, run_id, code):
    path.parent.mkdir(parents=True, exist_ok=True)
    line = f"approved ap-{run_id}-push-{code}"
    path.write_text(
        "at\tkind\tline\tdigest\tchannel\trelayed_by\tquoted\tby\tconfirmed_with\n"
        f"2027-01-04T10:20:03Z\tpush\t{line}\t{'ab' * 32}\tchat\t\t{line}\tceri\t\n",
        encoding="utf-8",
    )
    return path.read_bytes()


def test_a_plan_run_start_sends_no_write_even_when_an_earlier_run_holds_a_valid_approval(
    tmp_path, capsys, monkeypatch
):
    world = build(tmp_path, capsys, monkeypatch)
    code = state.read_state(world.run_dir)["codes"]["push"]["code"]
    earlier = f"icu-{OWN_KEY}-20261213-0900"
    files = [
        world.state_root / OWN_KEY / "runs" / earlier / "approvals.tsv",
        world.run_dir / "approvals.tsv",
    ]
    held = {p: write_approval(p, p.parent.name, code) for p in files}
    # every verb of a plan-run start after S0, once more, with the approvals in place
    world.settle()
    done = world.finish()
    assert done.code == 5 and done.block["outcome"] == "awaiting-approval"
    assert world.fake.writes() == []
    assert {r["method"] for r in world.fake.requests} == {"GET"}
    assert not [
        r for r in world.fake.requests if r["method"] in ("POST", "PUT", "DELETE")
    ]
    assert {
        p: p.read_bytes() for p in files
    } == held  # an approval file is never read for a write nor changed
    assert contract_of(world.plan_run)["worker_status"] == "partial"
