"""No verb of increment C-1 writes to ClickUp (design 16 and 18, C-1 acceptance 3).

Two halves, each with a paired negative:

- the recorder: every C-1 verb test runs its verbs through ``verbs.VerbRunner``, which asserts after each call that the
  fake ClickUp recorded no ``POST``, ``PUT`` or ``DELETE``. Here: the runner really fails on each of the three methods,
  the test files that run C-1 verbs all reach it (no test calls ``main`` outside it, but the two C-0 probe files),
  and a whole run of every C-1 verb on the Iteration 4 shaped replay recorded GET requests and nothing else;
- the source: no C-1 verb passes an entry to ``Client.allow(``, found by reading the syntax tree of the driver and of
  every ``lib`` module but the client itself. A temporary modified copy of the driver text that does is found.
"""

import ast
import re
from pathlib import Path

import pytest

from .finish_kit import build
from .loader import SCRIPTS, load_lib
from .replay_kit import Replay
from .verbs import VerbRunner, iterclick, make_plan_run, make_run

api = load_lib("clickup_api")
HERE = Path(__file__).resolve().parent
DRIVER = SCRIPTS / "iterclick.py"
CLIENT = SCRIPTS / "lib" / "clickup_api.py"
C1_VERB_TESTS = (
    "test_derive.py",
    "test_drift.py",
    "test_driver.py",
    "test_finish.py",
    "test_import_verb.py",
    "test_intake.py",
    "test_preview.py",
    "test_preview_iteration4.py",
    "test_read.py",
    "test_real_planning_run.py",
    "test_resume_status.py",
    "test_rollover_worked_example.py",
    "test_texts_verbs.py",
    "test_token_never_leaks.py",
)
REACHES_THE_RUNNER = re.compile(
    r"VerbRunner\(|from \.(?:preview_kit|replay_kit|finish_kit) import"
)
C0_PROBE_FILES = {"test_live_smoke.py", "test_probe_read.py"}


# --- the source half ---------------------------------------------------------------------------------


def allow_calls(source):
    """``[(line, name of the enclosing function)]`` of every call that reaches an ``allow``: ``x.allow(...)``,
    a bare ``allow(...)`` and ``getattr(x, "allow")``."""
    found = []

    def walk(node, owner):
        for child in ast.iter_child_nodes(node):
            inner = child.name if isinstance(child, ast.FunctionDef) else owner
            if isinstance(child, ast.Call) and _is_allow(child):
                found.append((child.lineno, owner))
            walk(child, inner)

    walk(ast.parse(source), "<module>")
    return found


def _is_allow(call):
    func = call.func
    if isinstance(func, ast.Attribute) and func.attr == "allow":
        return True
    if isinstance(func, ast.Name) and func.id == "allow":
        return True
    if isinstance(func, ast.Name) and func.id == "getattr":
        return any(
            isinstance(a, ast.Constant) and a.value == "allow" for a in call.args
        )
    return False


def c1_sources():
    """The driver and every ``lib`` module but the client itself, as ``{name: text}``."""
    files = [DRIVER, *sorted((SCRIPTS / "lib").glob("*.py"))]
    return {
        p.name: p.read_text(encoding="utf-8") for p in files if p.resolve() != CLIENT
    }


def test_no_c1_verb_passes_an_entry_to_allow():
    sources = c1_sources()
    assert "iterclick.py" in sources and "journal.py" in sources and len(sources) >= 8
    assert {name: allow_calls(text) for name, text in sources.items()} == {
        name: [] for name in sources
    }


def test_the_scan_looks_at_the_one_place_that_defines_allow():
    # the passing case beside the negatives: the client does hold `def allow`, and the scan sees what it calls
    text = CLIENT.read_text(encoding="utf-8")
    assert "def allow(self, writes):" in text
    assert allow_calls(text) == []  # defining it is not calling it


# a verb handler added to a temporary copy of the driver text: each reaches `allow` in another way
COPIES = {
    "a call on the client": '    ctx.client().allow([("POST", "/list/{list_id}/task")])\n',
    "a call through the class": (
        '    api.Client.allow(ctx.client(), [("PUT", "/task/{task_id}")])\n'
    ),
    "a call through getattr": (
        '    getattr(ctx.client(), "allow")([("POST", "/task/{task_id}/comment")])\n'
    ),
    "a bare call": '    allow([("POST", "/task/{task_id}/comment")])\n',
}


@pytest.mark.parametrize("how", COPIES)
def test_a_copy_of_the_driver_that_calls_allow_is_found(how):
    text = DRIVER.read_text(encoding="utf-8")
    assert allow_calls(text) == []  # the passing case: the real driver
    copy = text + f'\n\n@register("read")\ndef _copy_of_read(ctx):\n{COPIES[how]}'
    (found,) = allow_calls(copy)
    assert found[1] == "_copy_of_read"
    assert "allow" in copy.splitlines()[found[0] - 1]


def test_a_verb_handler_that_calls_allow_is_named_by_its_function():
    source = (
        "def handler(ctx):\n"
        "    client = ctx.client()\n"
        '    client.allow([("POST", "/x")])\n'
        "def other(ctx):\n"
        "    return 1\n"
    )
    assert allow_calls(source) == [(3, "handler")]


# --- the recorder half -------------------------------------------------------------------------------


@pytest.fixture(autouse=True)
def made_up_token(monkeypatch):
    monkeypatch.setenv(api.TOKEN_VARIABLE, "sentinel-made-up-token")


@pytest.fixture
def runner(tmp_path, capsys):
    return VerbRunner(tmp_path, capsys)


@pytest.mark.parametrize("method", ["POST", "PUT", "DELETE"])
def test_the_runner_fails_on_each_write_method_and_passes_without_one(
    runner, tmp_path, monkeypatch, method
):
    run_dir = make_run(tmp_path, plan_run=make_plan_run(tmp_path))
    monkeypatch.setitem(iterclick.VERBS, "read", lambda ctx: {})
    assert runner.run("read", "--run", str(run_dir)).code == 0  # the passing case
    runner.fake.requests.append({"method": "GET", "path": "/user"})
    assert runner.run("read", "--run", str(run_dir)).code == 0  # a read is fine
    runner.fake.requests.append({"method": method, "path": "/task/abc"})
    with pytest.raises(AssertionError, match="ClickUp write"):
        runner.run("read", "--run", str(run_dir))


def test_every_test_file_of_a_c1_verb_reaches_the_runner():
    for name in C1_VERB_TESTS:
        text = (HERE / name).read_text(encoding="utf-8")
        assert REACHES_THE_RUNNER.search(text), (
            f"{name} does not run its verbs through the runner"
        )
    for kit in ("preview_kit.py", "replay_kit.py"):
        assert "VerbRunner(" in (HERE / kit).read_text(encoding="utf-8"), kit


def test_no_test_calls_main_outside_the_runner_but_the_two_c0_probe_files():
    callers = {
        path.name
        for path in HERE.glob("*.py")
        if re.search(r"\biterclick\.main\(", path.read_text(encoding="utf-8"))
        and path.name != "verbs.py"
        and path.name != Path(__file__).name
    }
    assert callers == C0_PROBE_FILES


def test_the_runner_source_still_asserts_on_every_write_method():
    text = (HERE / "verbs.py").read_text(encoding="utf-8")
    assert (
        'assert transport.writes() == [], "a verb of this increment made a ClickUp write"'
        in text
    )
    fake = (HERE / "fake_clickup.py").read_text(encoding="utf-8")
    assert '("POST", "PUT", "DELETE")' in fake


def test_a_whole_run_of_every_c1_verb_made_get_requests_and_nothing_else(
    tmp_path, capsys, monkeypatch
):
    world = Replay(tmp_path, capsys, monkeypatch)
    world.go()  # intake, read, derive, texts, preview
    config = ["--config", str(world.team_path)]
    assert world.finish().line.startswith("ITERCLICK finish ")
    assert world.runner.run("status", "--run-id", world.run_dir.name, *config).code == 0
    (world.run_dir / "run.lock").unlink(missing_ok=True)
    assert world.runner.run("resume", "--run-id", world.run_dir.name, *config).code == 0
    methods = {request["method"] for request in world.fake.requests}
    assert methods == {"GET"} and world.fake.writes() == []
    # the reads are real ones: the user, the list, the roster and the listing of the search scope
    assert {request["path"] for request in world.fake.requests} >= {
        "/user",
        f"/list/{world.team['list_id']}",
        "/team",
        f"/team/{world.team['workspace_id']}/task",
    }


def test_the_import_verb_made_get_requests_and_nothing_else(
    tmp_path, capsys, monkeypatch
):
    world = build(tmp_path, capsys, monkeypatch)
    assert world.verb("import").code == 0
    requests = world.runner.fake.requests
    assert requests and {r["method"] for r in requests} == {"GET"}
    assert world.runner.fake.writes() == []
