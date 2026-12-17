"""The ``texts`` verbs of ``scripts/iterclick.py`` (design section 15, step S3).

Every case runs the verbs through ``main`` (``verbs.VerbRunner``) on a run folder that the ``derive`` verb really made
(a small made-up plan, a temporary state root, the fake ClickUp transport). The planning skill's ``worker`` verb is a fake
driver script that the test writes under a temporary home: it records its argv and its environment to a file and
answers ``ok`` or a cause, and the runner that stands in for ``subprocess.run`` runs it in this process, so no real
process starts. The test plays the text worker itself (it edits ``texts.md`` and writes a guard log). Whether the real
planning driver takes these arguments is UNVERIFIED (see ``lib/texts.py``). Every id, name and url is made up.
"""

import contextlib
import io
import json
import os
import runpy
import subprocess
import sys

import pytest
import yaml

from . import planrun
from .journal_kit import install_clock
from .loader import load_iterclick, load_lib
from .runs import WEB, make_import_run
from .verbs import VerbRunner

api = load_lib("clickup_api")
inputs = load_lib("inputs")
state = load_lib("state")
team_config = load_lib("config")
texts = load_lib("texts")
iterclick = load_iterclick()

TOKEN = "sentinel-made-up-token"
WORKSPACE, TARGET = "9000101", "9000103"
AGENT = "made-up-text-agent"
SPEC = {
    "people": [
        {"id": "ceri", "name": "Ceri", "role": "approver"},
        {"id": "rhea", "name": "Rhea", "role": "member"},
        {"id": "wren", "name": "Wren", "role": "member"},
    ],
    "features": [
        {"id": "alpha", "name": "Alpha work"},
        {"id": "beta", "name": "Beta work"},
    ],
    "tasks": [
        {
            "id": "alpha-ceri",
            "feature": "alpha",
            "person": "ceri",
            "stories": ["[BUG]: first story", "second story"],
        },
        {
            "id": "alpha-rhea",
            "feature": "alpha",
            "person": "rhea",
            "stories": ["third story"],
        },
        {
            "id": "beta-wren",
            "feature": "beta",
            "person": "wren",
            "stories": ["[Feature] fourth story"],
        },
    ],
}
RHEA = ["task", "alpha", "rhea"]
ITEMS = 5  # two feature items and three task items
FEATURE_TEXT = (
    "This feature groups one part of the planned work. "
    "It matters because the team needs one place to see it."
)
TASK_TEXT = "This work covers the stories listed below. It keeps the plan for the iteration moving."
TASK_ACCEPT = "- Every listed story is finished or has a note saying what is left"
BAD_TEXT = "This is an epic piece of work. It matters to the team."

# The planning skill's worker verb, as a fake: it records what it was called with and answers by mode.
DRIVER = f"""
# the request form of the worker verb: --step --caller-run --caller-base --caller-config --cleanup
import json, os, sys
argv = sys.argv[1:]
mode = "cleanup" if "--cleanup" in argv else "end" if "--end-check" in argv else "prepare"
files = [argv[i + 1] for i, a in enumerate(argv) if a in ("--prompt", "--stub", "--input")]
with open(os.environ["FAKE_DRIVER_LOG"], "a", encoding="utf-8") as fh:
    fh.write(json.dumps({{
        "mode": mode,
        "argv": argv,
        "token_in_env": {api.TOKEN_VARIABLE!r} in os.environ,
        "files_exist": all(os.path.exists(f) for f in files),
    }}) + "\\n")
answer = os.environ.get("FAKE_DRIVER_" + mode.upper(), "ok")
print(answer)
sys.exit(0 if answer == "ok" else 4)
"""


class DriverRunner:
    """Stands in for ``subprocess.run``: checks the command shape, then runs the fake driver in this process."""

    def __init__(self):
        self.calls = []

    def __call__(self, argv, **kwargs):
        self.calls.append((list(argv), kwargs))
        assert argv[:4] == ["uv", "run", "--no-project", "python"], argv
        saved_env, saved_argv = os.environ, sys.argv
        out, code = io.StringIO(), 0
        try:
            os.environ = dict(kwargs["env"])
            sys.argv = [argv[4], *argv[5:]]
            with contextlib.redirect_stdout(out):
                try:
                    runpy.run_path(argv[4], run_name="__main__")
                except SystemExit as stop:
                    code = stop.code or 0
        finally:
            os.environ, sys.argv = saved_env, saved_argv
        return subprocess.CompletedProcess(argv, code, out.getvalue(), "")


@pytest.fixture(autouse=True)
def clock(monkeypatch, tmp_path):
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)
    monkeypatch.setenv("FAKE_DRIVER_LOG", str(tmp_path / "driver.log"))
    for name in ("PREPARE", "END", "CLEANUP"):
        monkeypatch.delenv(f"FAKE_DRIVER_{name}", raising=False)


class Built:
    """One derived run: the verbs' runner, the made-up run folder, ``desired.json`` and the fake driver's log."""

    def __init__(self, runner, run, desired, tmp_path):
        self.runner = runner
        self.run = run
        self.run_dir = run.run_dir
        self.desired = desired
        self.log = tmp_path / "driver.log"
        self.plan_run = run.plan_run

    def prepare(self, *more):
        return self.runner.run("texts", "--prepare", "--run", str(self.run_dir), *more)

    def check(self):
        return self.runner.run("texts", "--check", "--run", str(self.run_dir))

    def calls(self):
        if not self.log.exists():
            return []
        return [json.loads(x) for x in self.log.read_text("utf-8").splitlines()]

    def modes(self):
        return [c["mode"] for c in self.calls()]

    def read(self, name):
        return (self.run_dir / name).read_text(encoding="utf-8")

    def blocks(self):
        return {json.dumps(i["key"]): i for i in self.desired["items"]}

    def worker(self, what_why=None, job=1, **override):
        """Play the text worker: fill each block of ``texts.md`` that still holds its markers (``override`` maps an item
        key as JSON to a pair)."""
        head, *parts = self.read("texts.md").split("\n## ")
        filled = []
        for part in parts:
            header = part.split("\n", 1)[0]
            item = self.blocks()[header]
            pair = override.get(header) or (
                (FEATURE_TEXT, "none")
                if item["kind"] == "feature"
                else (what_why or TASK_TEXT, TASK_ACCEPT)
            )
            part = part.replace(texts.MARK_WHAT_WHY, pair[0], 1)
            filled.append(part.replace(texts.MARK_ACCEPTANCE, pair[1], 1))
        text = "\n## ".join([head, *filled])
        (self.run_dir / "texts.md").write_text(text, encoding="utf-8")
        guard = self.run_dir / "guard"
        guard.mkdir(exist_ok=True)
        (guard / f"clickup-text-{job}.log").write_text(
            "allowed Edit of texts.md\n", encoding="utf-8"
        )

    def stub_state(self):
        return state.read_state(self.run_dir)["steps"].get("S3")


def build(tmp_path, capsys, spec=None, features=(), planning_scripts=True):
    """The run folder after ``derive``, with the fake planning driver installed under the runner's home."""
    plan_run = planrun.build_planning_run(tmp_path / "plan-run", spec or SPEC)
    for fid in features:
        path = plan_run / "handoff" / "features" / f"{fid}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"The text of feature {fid}.\n", encoding="utf-8")
    if features:
        planrun.write_approval(plan_run)  # the plan hash holds the handoff files
    plan = inputs.plan_projection(plan_run, planrun.ITERATION["id"])
    run = make_import_run(tmp_path, plan, plan_run)
    run.team["text_worker"] = AGENT
    run.team["planning_scripts"] = "fake-plan/scripts/driver.py"
    (run.run_dir / "config.lock.json").write_text(json.dumps(run.team), "utf-8")
    facts_path = run.run_dir / "facts.json"
    facts = json.loads(facts_path.read_text("utf-8"))
    facts["iteration"]["due_ms"] = 1_797_760_800_000
    facts_path.write_text(json.dumps(facts), "utf-8")
    empty = {"v": 1, "handoff": None, "stories": [], "bare_files": [], "warnings": []}
    (run.run_dir / "inputs" / "previous-projection.json").write_text(
        json.dumps(empty), "utf-8"
    )
    live = run.run_dir / "live"
    live.mkdir(exist_ok=True)
    head = {"v": 1, "generation": 1, "read_at": "at-a-time"}
    seen = {
        s["ref"]: {
            "read": "ok",
            "state": "open",
            "state_reason": None,
            "repository": WEB,
            "assignees": [],
        }
        for s in plan["stories"]
    }
    (live / "github-1.json").write_text(json.dumps({**head, "stories": seen}), "utf-8")
    (live / "clickup-1.json").write_text(
        json.dumps(
            {
                **head,
                "workspace_id": WORKSPACE,
                "scope": [TARGET],
                "max_pages": 20,
                "listed": 0,
                "tasks": [],
            }
        ),
        "utf-8",
    )
    runner = VerbRunner(tmp_path, capsys, gh=DriverRunner())
    if planning_scripts:
        driver = runner.home / ".claude" / "skills" / "fake-plan" / "scripts"
        driver.mkdir(parents=True)
        (driver / "driver.py").write_text(DRIVER, encoding="utf-8")
    done = runner.run("derive", "--run", str(run.run_dir))
    assert done.code == 0, done.out
    desired = json.loads((run.run_dir / "desired.json").read_text("utf-8"))
    return Built(runner, run, desired, tmp_path)


@pytest.fixture
def built(tmp_path, capsys):
    return build(tmp_path, capsys)


def exit_of(code):
    table = json.loads(
        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
    )
    return next(c["exit"] for c in table["codes"] if c["code"] == code)


def stalled(done, cause, verb="texts", **more):
    tail = "".join(f" {k}={v}" for k, v in more.items())
    assert done.line == (
        f"ITERCLICK {verb} stop code=E-CLK-WORKER-STALLED cause={cause}{tail}"
    )
    assert done.code == exit_of("E-CLK-WORKER-STALLED")
    assert done.block["outcome"] == "stopped"


def first_line(text):
    return text.split("\n", 1)[0]


# ------------------------------------------------------------------------------------ --prepare
def test_prepare_prints_the_agent_name_the_team_file_gives_and_writes_the_four_files(
    built,
):
    done = built.prepare()
    assert done.code == 0
    assert done.line == f"ITERCLICK texts ok agent={AGENT}"
    assert built.stub_state()["ended"] is False
    stub = texts.make_stub(built.desired)
    assert built.read("texts.md") == stub == built.read("texts-stub.md")
    assert first_line(stub) == "Status: incomplete"
    prompt = built.read("prompts/clickup-text.md")
    assert "@@" not in prompt and str(built.run_dir / "texts.md") in prompt
    assert f"The stub holds {ITEMS} items" in prompt
    assert (
        "Sample iteration 4: Alpha work" in prompt
    )  # the titles block names the items
    assert not (built.run_dir / "prompts" / "clickup-text-r2.md").exists()


def test_the_driver_script_holds_no_name_of_the_planning_agent_or_driver():
    default = team_config.DEFAULTS
    source = (state.SKILL_BASE / "scripts" / "iterclick.py").read_text("utf-8")
    assert default["text_worker"] not in source
    assert os.path.basename(default["planning_scripts"]) not in source
    assert default["planning_scripts"].split("/")[0] not in source


def test_prepare_calls_the_driver_once_for_the_first_worker_with_desired_json_only(
    built,
):
    assert built.prepare().code == 0
    (call,) = built.calls()
    assert call["mode"] == "prepare" and call["files_exist"] is True
    run, argv = str(built.run_dir), call["argv"]
    assert argv == [
        "worker",
        "--step",
        "S3",
        "--id",
        "clickup-text-1",
        "--prompt",
        os.path.join(run, "prompts", "clickup-text.md"),
        "--stub",
        os.path.join(run, "texts.md"),
        "--input",
        os.path.join(run, "desired.json"),
        "--root",
        str(built.runner.project_root),
        "--caller-run",
        run,
        "--caller-base",
        str(state.SKILL_BASE),
        "--caller-config",
        os.path.join(run, "config.lock.json"),
    ]
    record = json.loads(built.read("texts-prepared.json"))
    assert record["job"] == 1 and record["agent"] == AGENT
    assert record["omitted_features"] == ["alpha", "beta"]
    assert record["inputs"] == [os.path.join(run, "desired.json")]


def test_a_run_whose_planning_folder_has_feature_files_passes_only_those_that_exist(
    tmp_path, capsys
):
    built = build(tmp_path, capsys, features=("alpha", "stray-id"))
    assert built.prepare().code == 0
    argv = built.calls()[0]["argv"]
    passed = [argv[i + 1] for i, a in enumerate(argv) if a == "--input"]
    feature = os.path.join(str(built.plan_run), "handoff", "features", "alpha.md")
    assert passed == [os.path.join(str(built.run_dir), "desired.json"), feature]
    record = json.loads(built.read("texts-prepared.json"))
    assert record["omitted_features"] == ["beta"]
    assert feature in built.read("prompts/clickup-text.md")
    assert "stray-id" not in built.read("prompts/clickup-text.md")


def test_a_refusing_driver_stops_the_step_with_its_cause_and_leaves_no_half_written_stub(
    built, monkeypatch
):
    monkeypatch.setenv("FAKE_DRIVER_PREPARE", "preflight-refused")
    done = built.prepare()
    stalled(done, "preflight-refused")
    assert built.modes() == ["prepare"]  # nothing else was started
    stub = texts.make_stub(built.desired)
    assert built.read("texts.md") == stub == built.read("texts-stub.md")
    assert not (built.run_dir / "texts-prepared.json").exists()
    assert not [p for p in built.run_dir.rglob("*") if p.name.endswith(".tmp")]
    assert built.stub_state()["ended"] is False
    assert done.block["stop"] == "E-CLK-WORKER-STALLED"
    assert not (built.run_dir / "run.lock").exists()


@pytest.mark.parametrize(
    "answer, cause",
    [(None, "driver-missing"), ("", "driver-failed"), ("Not A Cause", "bad-answer")],
)
def test_a_driver_that_cannot_answer_gives_its_own_cause(
    built, monkeypatch, answer, cause
):
    if answer is None:
        script = built.runner.home / ".claude" / "skills" / "fake-plan" / "scripts"
        (script / "driver.py").unlink()
    else:
        monkeypatch.setenv("FAKE_DRIVER_PREPARE", answer)
    stalled(built.prepare(), cause)


def test_a_title_that_holds_a_prompt_marker_is_refused_before_anything_is_written(
    tmp_path, capsys
):
    for title in ("Mind the @@STUB@@ marker", "Fix a @@ b"):
        spec = json.loads(json.dumps(SPEC))
        spec["tasks"][1]["stories"] = [title]
        folder = tmp_path / title.split()[1]
        folder.mkdir()
        built = build(folder, capsys, spec=spec)
        done = built.prepare()
        stalled(done, "prompt-marker")
        assert done.err == ""  # no traceback
        assert built.calls() == []  # no driver call
        for name in ("texts.md", "texts-stub.md", "prompts/clickup-text.md"):
            assert not (built.run_dir / name).exists(), name
        assert not (built.run_dir / "texts-prepared.json").exists()


def test_the_prompt_names_each_rule_word_for_word_and_holds_the_titles_as_data(built):
    assert built.prepare().code == 0
    prompt = built.read("prompts/clickup-text.md")
    assert 'the word "epic"' in prompt
    assert "<<<DATA-BEGIN" in prompt and "third story" in prompt
    assert "This is the first job. No earlier block failed." in prompt


# ------------------------------------------------------------------------------------ --check
def test_check_on_a_correctly_filled_stub_flips_the_first_line_and_ends_the_step(built):
    assert built.prepare().code == 0
    built.worker()
    filled = built.read("texts.md")
    done = built.check()
    assert done.code == 0
    assert done.line == f"ITERCLICK texts ok result=pass items={ITEMS}"
    after = built.read("texts.md")
    assert first_line(after) == "Status: complete"
    assert after.split("\n", 1)[1] == filled.split("\n", 1)[1]
    assert first_line(built.read("texts-stub.md")) == "Status: incomplete"
    assert built.stub_state()["ended"] is True
    assert built.modes() == ["prepare", "end"]
    end = built.calls()[1]["argv"]
    assert end == [
        "worker",
        "--step",
        "S3",
        "--end-check",
        "--caller-run",
        str(built.run_dir),
    ]
    # a second check of the job that passed asks nothing again and changes nothing
    again = built.check()
    assert again.line == f"ITERCLICK texts ok result=pass items={ITEMS}"
    assert built.read("texts.md") == after and built.modes() == ["prepare", "end"]


def test_the_driver_never_sees_the_token_and_the_fake_clickup_records_no_request_at_all(
    built,
):
    assert built.prepare().code == 0
    built.worker()
    assert built.check().code == 0
    calls = built.calls()
    assert [c["token_in_env"] for c in calls] == [False, False]
    assert TOKEN not in built.log.read_text("utf-8")
    assert all(TOKEN not in " ".join(c["argv"]) for c in calls)
    assert os.environ[api.TOKEN_VARIABLE] == TOKEN
    for path in built.run_dir.rglob("*"):
        if path.is_file():
            assert TOKEN not in path.read_text("utf-8", errors="replace"), path
    assert built.runner.fake.requests == []


def test_a_stub_with_one_bad_block_is_given_back_once_and_then_stops_naming_item_and_rule(
    built,
):
    assert built.prepare().code == 0
    built.worker(**{json.dumps(RHEA): (BAD_TEXT, TASK_ACCEPT)})
    first = built.check()
    assert first.code == 0
    assert first.line == "ITERCLICK texts ok result=retry failing=1"
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.stub_state()["ended"] is False
    failed = json.loads(built.read("texts-failures.json"))
    assert [(f["key"], f["rule"]) for f in failed["failures"]] == [(RHEA, "jargon")]
    assert "piece of work" not in json.dumps(
        failed
    )  # the worker's text is never repeated
    # the replacement job
    second = built.prepare("--retry")
    assert second.line == f"ITERCLICK texts ok agent={AGENT}"
    assert built.stub_state()["ended"] is False
    assert "This is the first job" in built.read(
        "prompts/clickup-text.md"
    )  # the old prompt stays
    notes = built.read("prompts/clickup-text-r2.md")
    assert '["task", "alpha", "rhea"]: jargon' in notes and "@@" not in notes
    argv = built.calls()[-1]["argv"]
    assert argv[argv.index("--id") + 1] == "clickup-text-2"
    assert argv[argv.index("--prompt") + 1].endswith("prompts/clickup-text-r2.md")
    built.worker(job=2, **{json.dumps(RHEA): (BAD_TEXT, TASK_ACCEPT)})
    last = built.check()
    assert last.line == (
        "ITERCLICK texts stop code=E-CLK-TEXT-CHECK item=task/alpha/rhea rule=jargon failures=1"
    )
    assert last.code == exit_of("E-CLK-TEXT-CHECK")
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.stub_state()["ended"] is False
    assert last.block["outcome"] == "stopped"
    assert last.block["next"].startswith("/sc:iteration-clickup --resume ")


def test_retry_restores_the_markers_of_the_failing_blocks_only(built):
    assert built.prepare().code == 0
    built.worker(**{json.dumps(RHEA): (BAD_TEXT, TASK_ACCEPT)})
    assert built.check().line.endswith("result=retry failing=1")
    before = built.read("texts.md")
    assert built.prepare("--retry").code == 0
    after = built.read("texts.md")
    assert after.count(texts.MARK_WHAT_WHY) == 1
    assert after.count(texts.MARK_ACCEPTANCE) == 1
    assert BAD_TEXT in before and BAD_TEXT not in after
    assert after.count(TASK_TEXT) == before.count(TASK_TEXT) == 2  # the other two tasks
    assert after.count(FEATURE_TEXT) == 2
    # the one restored block is the failing one: put the same pair back and the file is as it was
    block = after.split("## ")[3]  # header, then alpha feature, alpha ceri, alpha rhea
    assert block.startswith(json.dumps(RHEA)) and texts.MARK_WHAT_WHY in block
    assert built.read("texts-stub.md") == texts.make_stub(built.desired)
    # a replacement is asked for once: a second one is refused
    again = built.prepare("--retry")
    assert again.line.startswith("ITERCLICK texts stop code=E-CLK-STATE-INVALID")


def test_a_line_break_inside_the_what_and_why_is_not_passed_as_one_block(built):
    assert built.prepare().code == 0
    split = (
        "One sentence stands here. A second sentence follows.\nA third line is added."
    )
    built.worker(**{json.dumps(RHEA): (split, "- the one line the worker meant")})
    done = built.check()
    assert done.line == "ITERCLICK texts ok result=retry failing=1"
    failed = json.loads(built.read("texts-failures.json"))
    assert [(f["key"], f["rule"]) for f in failed["failures"]] == [(RHEA, "form")]


def test_install_changed_stops_at_once_and_every_later_verb_of_the_run_refuses(
    built, monkeypatch
):
    assert built.prepare().code == 0
    built.worker()
    monkeypatch.setenv("FAKE_DRIVER_END", "install-changed")
    done = built.check()
    monkeypatch.delenv("FAKE_DRIVER_END")
    stalled(done, "install-changed")
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert state.read_state(built.run_dir)["blocked"] == {
        "code": "E-CLK-WORKER-STALLED",
        "cause": "install-changed",
    }
    # a new run is needed: the block's next is the start command, never --resume
    assert "--resume" not in done.block["next"]
    assert done.block["next"].startswith(
        f"/sc:iteration-clickup --plan-run {built.plan_run} --iteration {planrun.ITERATION['id']}"
    )
    calls = built.modes()
    for argv in (
        ("texts", "--check"),
        ("texts", "--prepare"),
        ("read",),
        ("derive",),
    ):
        again = built.runner.run(*argv, "--run", str(built.run_dir))
        stalled(again, "install-changed", verb=argv[0])
    assert built.modes() == calls  # none of them reached the driver
    assert built.runner.fake.requests == []


def test_guard_not_run_from_the_drivers_end_mode_is_replaced_once_then_stops(
    built, monkeypatch
):
    assert built.prepare().code == 0
    built.worker()
    monkeypatch.setenv("FAKE_DRIVER_END", "guard-not-run")
    first = built.check()
    assert first.line == "ITERCLICK texts ok result=retry failing=1 cause=guard-not-run"
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.prepare("--retry").code == 0
    # the writes of a worker that ran without the guard are not trusted: the whole stub is back
    assert built.read("texts.md") == built.read("texts-stub.md")
    built.worker(job=2)
    stalled(built.check(), "guard-not-run")
    assert built.stub_state()["ended"] is False
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.modes() == ["prepare", "end", "prepare", "end"]


def test_a_worker_with_no_output_is_replaced_once_then_stops_with_no_output(built):
    assert built.prepare().code == 0
    first = built.check()
    assert (
        first.line == f"ITERCLICK texts ok result=retry failing={ITEMS} cause=no-output"
    )
    assert built.prepare("--retry").code == 0
    assert built.read("texts.md") == built.read("texts-stub.md")
    stalled(built.check(), "no-output")
    assert built.stub_state()["ended"] is False


def test_a_half_filled_stub_is_no_output_and_keeps_the_blocks_that_were_filled(built):
    assert built.prepare().code == 0
    text = built.read("texts.md")
    text = text.replace(texts.MARK_WHAT_WHY, FEATURE_TEXT, 1)
    text = text.replace(texts.MARK_ACCEPTANCE, "none", 1)
    (built.run_dir / "texts.md").write_text(text, encoding="utf-8")
    first = built.check()
    assert (
        first.line
        == f"ITERCLICK texts ok result=retry failing={ITEMS - 1} cause=no-output"
    )
    assert built.prepare("--retry").code == 0
    assert FEATURE_TEXT in built.read("texts.md")


def tamper_desired(built):
    path = built.run_dir / "desired.json"
    path.write_text(path.read_text("utf-8") + " ", encoding="utf-8")
    return "desired.json"


def tamper_new_file(built):
    (built.run_dir / "inputs" / "another.json").write_text("{}", encoding="utf-8")
    return "inputs/another.json"


def tamper_index(built):
    path = built.run.state_root / "iterations.jsonl"
    path.write_text(path.read_text("utf-8") + "\n", encoding="utf-8")
    return "state:iterations.jsonl"


def tamper_journal(built):
    path = built.run.iteration_dir / "journal.jsonl"
    path.write_text("{}\n", encoding="utf-8")
    return f"state:{built.run.iteration_dir.name}/journal.jsonl"


def tamper_stub_copy(built):
    path = built.run_dir / "texts-stub.md"
    path.write_text(path.read_text("utf-8") + "\n", encoding="utf-8")
    return "texts-stub.md"


@pytest.mark.parametrize(
    "tamper",
    [tamper_desired, tamper_new_file, tamper_index, tamper_journal, tamper_stub_copy],
)
def test_a_file_the_worker_had_no_business_with_is_a_foreign_change_named_and_left_as_found(
    built, tamper
):
    assert built.prepare().code == 0
    built.worker()
    name = tamper(built)
    tampered = {
        p: p.read_bytes()
        for p in (built.run_dir / "desired.json", built.run_dir / "texts-stub.md")
    }
    done = built.check()
    stalled(done, "foreign-change", files=1)
    record = built.read("record.md")
    assert "foreign-change" in record and json.dumps(name) in record
    assert {p: p.read_bytes() for p in tampered} == tampered  # left as found
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.stub_state()["ended"] is False


@pytest.mark.parametrize("damage", ["delete", "truncate"])
@pytest.mark.parametrize(
    "name",
    [
        "desired.json",
        "inputs/plan-projection.json",
        "texts-stub.md",
        "config.lock.json",
    ],
)
def test_a_run_file_the_check_reads_that_is_deleted_or_cut_is_a_foreign_change_not_a_read_error(
    built, name, damage
):
    assert built.prepare().code == 0
    built.worker()
    path = built.run_dir / name
    if damage == "delete":
        path.unlink()
    else:
        path.write_text("", encoding="utf-8")
    done = built.check()
    stalled(done, "foreign-change", files=1)
    assert done.err == ""
    assert json.dumps(name) in built.read("record.md")
    assert first_line(built.read("texts.md")) == "Status: incomplete"
    assert built.stub_state()["ended"] is False
    # the end call was made, except when the copy of the team file that finds the driver is itself the changed file
    expected = ["prepare"] if name == "config.lock.json" else ["prepare", "end"]
    assert built.modes() == expected


def test_a_second_check_of_a_passed_job_after_a_change_is_not_a_pass(built):
    assert built.prepare().code == 0
    built.worker()
    assert built.check().code == 0
    (built.run_dir / "desired.json").unlink()
    stalled(built.check(), "foreign-change", files=1)


def test_the_stub_and_the_guard_folder_are_not_foreign(built):
    assert built.prepare().code == 0
    built.worker()
    (built.run_dir / "guard" / "another-worker.log").write_text("x\n", "utf-8")
    assert built.check().line == f"ITERCLICK texts ok result=pass items={ITEMS}"


# ------------------------------------------------------------------------------------ usage and state
def test_a_check_before_any_prepare_and_a_retry_before_any_check_are_refused(built):
    assert built.check().line.startswith(
        "ITERCLICK texts stop code=E-CLK-STATE-INVALID"
    )
    assert built.prepare().code == 0
    assert built.prepare("--retry").line.startswith(
        "ITERCLICK texts stop code=E-CLK-STATE-INVALID"
    )
    assert built.modes() == ["prepare"]


def test_a_new_prepare_after_a_stop_starts_the_first_job_again(built):
    assert built.prepare().code == 0
    built.worker(**{json.dumps(RHEA): (BAD_TEXT, TASK_ACCEPT)})
    assert built.check().line.endswith("result=retry failing=1")
    assert built.prepare("--retry").code == 0
    built.worker(job=2, **{json.dumps(RHEA): (BAD_TEXT, TASK_ACCEPT)})
    assert built.check().code == exit_of("E-CLK-TEXT-CHECK")
    again = built.prepare()
    assert again.line == f"ITERCLICK texts ok agent={AGENT}"
    argv = built.calls()[-1]["argv"]
    assert argv[argv.index("--id") + 1] == "clickup-text-1"
    assert built.read("texts.md") == built.read("texts-stub.md")
    assert built.prepare("--retry").line.startswith(
        "ITERCLICK texts stop code=E-CLK-STATE-INVALID"
    )


def test_the_step_records_desired_json_as_its_input_and_ends_only_with_a_pass(built):
    assert built.prepare().code == 0
    assert built.stub_state()["ended"] is False
    built.worker()
    assert built.check().code == 0
    entry = built.stub_state()
    assert entry["ended"] is True
    assert "desired.json" in entry["inputs"]
    assert {"texts.md", "texts-prepared.json"} <= set(entry["outputs"])


def test_no_verb_of_this_step_sends_any_request(built):
    assert built.prepare().code == 0
    built.worker()
    assert built.check().code == 0
    assert built.runner.fake.requests == []
    assert built.runner.fake.writes() == []


def test_the_result_block_of_a_stop_names_no_text_of_the_worker(built, monkeypatch):
    monkeypatch.setenv("FAKE_DRIVER_PREPARE", "preflight-refused")
    done = built.prepare()
    assert TOKEN not in done.out and "Sample iteration" not in yaml.safe_dump(
        done.block
    )
