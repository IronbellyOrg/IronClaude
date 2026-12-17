"""The token never leaves the environment, in any outcome of any C-1 verb (design 16 ``test_token_never_leaks.py``).

A made-up sentinel stands in for the ClickUp token: it is set through ``monkeypatch`` for one test (the one place
that reads the variable is ``lib/clickup_api.py``, which reads ``os.environ``, so there is no other way to hand it
the value) and is put where a leak could start: in the body of every ClickUp error the fake sends back, in the text of
every injected exception, and in the fields of every stop. After each outcome the whole temporary folder is read (the
run folder, the state root with its journal and mapping, the planning run with its contract, the prompts, the log of the
fake planning driver), and so are the printed output and the recorded argv of every child process: the sentinel is in
none of them. Three groups of cases:

1. the framework: every verb with an injected exception, with the sentinel in its result and in a stop field, and
   every code of ``data/error-codes.json`` that is a stop or a wait, raised with the sentinel in a field;
2. real verbs on the Iteration 4 shaped replay (``replay_kit.Replay``): the whole run on success, and each error
   code a C-1 verb can reach on its own, with the sentinel in the body the fake ClickUp sends back;
3. a team file that holds a ``pk_`` value is refused without echoing it, wherever the value sits.

Each scan has a paired negative: a copy of a verb that writes the sentinel to the record is found by the same scan.
"""

import json
from pathlib import Path

import pytest

from . import planrun
from .fake_clickup import Response
from .finish_kit import build
from .loader import SKILL, load_lib
from .replay_kit import DRIVER, DRIVER_PATH, LISTING, Replay
from .runs import OWN_KEY
from .verbs import RUN_ID, VerbRunner, iterclick, make_plan_run, make_run

api = load_lib("clickup_api")
state_lib = load_lib("state")

SENTINEL = "sentinel-never-leaks-7d41c9"
PK_VALUE = "pk_424242_ABCDEFGHIJKLMNOPQRSTUVWXYZ012345"
CODES = json.loads((SKILL / "data" / "error-codes.json").read_text(encoding="utf-8"))[
    "codes"
]
STOPPING = [c for c in CODES if c["exit"] is not None and c["kind"] in ("stop", "wait")]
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


@pytest.fixture(autouse=True)
def token(monkeypatch):
    monkeypatch.setenv(api.TOKEN_VARIABLE, SENTINEL)


# --- what is scanned -------------------------------------------------------------------------------


def where_it_is(value, root, dones=(), argv=(), skip=()):
    """Every place ``value`` shows up: a file under ``root`` (not one of ``skip``), a printed line, recorded argv."""
    found = []
    needle = value.encode("utf-8")
    for path in sorted(Path(root).rglob("*")):
        if path.is_file() and path not in skip and needle in path.read_bytes():
            found.append(f"file {path.relative_to(root).as_posix()}")
    for number, done in enumerate(dones):
        if value in done.out:
            found.append(f"stdout of call {number}")
        if value in done.err:
            found.append(f"stderr of call {number}")
    if value in repr(list(argv)):
        found.append("recorded argv")
    return found


class Tap:
    """Every ``Done`` a runner returned, in order."""

    def __init__(self, runner):
        self.seen = []
        inner = runner.run

        def run(*args, **kwargs):
            done = inner(*args, **kwargs)
            self.seen.append(done)
            return done

        runner.run = run

    def says(self, code):
        return any(code in done.line for done in self.seen if done.lines)


@pytest.fixture
def runner(tmp_path, capsys):
    return VerbRunner(tmp_path, capsys)


def argv_for(verb, run_dir, plan_run, mode="--prepare"):
    return {
        "intake": ["intake", "--plan-run", str(plan_run), "--iteration", "it-demo-1"],
        "resume": ["resume", "--run-id", RUN_ID],
        "status": ["status", "--run-id", RUN_ID],
        "texts": ["texts", mode, "--run", str(run_dir)],
    }.get(verb, [verb, "--run", str(run_dir)])


def stub(monkeypatch, verb, handler):
    monkeypatch.setitem(iterclick.VERBS, verb, handler)


def raising(error):
    def handler(ctx):
        raise error

    return handler


def run_stubbed(runner, tmp_path, monkeypatch, verb, handler, mode="--prepare"):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    stub(monkeypatch, verb, handler)
    done = runner.run(*argv_for(verb, run_dir, plan, mode))
    return done, where_it_is(SENTINEL, tmp_path, [done])


# --- 1. the framework: every verb, every kind of fault ----------------------------------------------

FAULTS = {
    "an exception that holds the token": lambda ctx: raising(
        RuntimeError(f"boom {SENTINEL}")
    )(ctx),
    "a result that holds the token": lambda ctx: {"note": SENTINEL},
    "a stop whose field holds the token": lambda ctx: raising(
        iterclick._Stop("E-CLK-READ", reason=SENTINEL)
    )(ctx),
}


@pytest.mark.parametrize("fault", FAULTS)
@pytest.mark.parametrize("verb", NINE)
def test_a_verb_that_would_print_the_token_ends_as_one_unexpected_stop(
    runner, tmp_path, monkeypatch, verb, fault
):
    done, hits = run_stubbed(runner, tmp_path, monkeypatch, verb, FAULTS[fault])
    assert hits == []
    assert done.code == 1 and done.err == ""
    assert done.line == f"ITERCLICK {verb} stop reason=unexpected"


def test_the_check_mode_of_texts_is_held_to_the_same_rule(
    runner, tmp_path, monkeypatch
):
    done, hits = run_stubbed(
        runner,
        tmp_path,
        monkeypatch,
        "texts",
        FAULTS["an exception that holds the token"],
        mode="--check",
    )
    assert hits == [] and done.line == "ITERCLICK texts stop reason=unexpected"


@pytest.mark.parametrize("entry", STOPPING, ids=lambda c: c["code"])
def test_every_stop_and_wait_of_the_table_refuses_a_field_that_holds_the_token(
    runner, tmp_path, monkeypatch, entry
):
    error = iterclick._Stop(entry["code"], key=SENTINEL)
    done, hits = run_stubbed(runner, tmp_path, monkeypatch, "read", raising(error))
    assert hits == []
    assert done.line == "ITERCLICK read stop reason=unexpected" and done.code == 1


@pytest.mark.parametrize("entry", STOPPING, ids=lambda c: c["code"])
def test_the_same_stop_without_the_token_prints_its_own_code(
    runner, tmp_path, monkeypatch, entry
):
    # the passing case beside the one above: the field is a plain word, so the stop is printed as it is
    error = iterclick._Stop(entry["code"], key="plain")
    done, hits = run_stubbed(runner, tmp_path, monkeypatch, "read", raising(error))
    assert hits == []
    assert f"code={entry['code']}" in done.line


@pytest.mark.parametrize(
    "reason", ["auth", "network", "bad_response", "unknown", "not_found", "page_cap"]
)
def test_a_typed_client_failure_carries_no_token(runner, tmp_path, monkeypatch, reason):
    error = api.ClickUpError(reason)
    done, hits = run_stubbed(runner, tmp_path, monkeypatch, "read", raising(error))
    assert hits == [] and done.code != 0 and SENTINEL not in str(error)


# --- 2. real verbs on the replay ---------------------------------------------------------------------


def world_of(tmp_path, capsys, monkeypatch, **kwargs):
    world = Replay(tmp_path, capsys, monkeypatch, **kwargs)
    monkeypatch.setenv(
        api.TOKEN_VARIABLE, SENTINEL
    )  # the kit sets its own sentinel first
    return world, Tap(world.runner)


def start(world, *extra):
    argv = [
        "intake",
        "--plan-run",
        str(world.plan_run),
        "--iteration",
        world.iteration_id,
        "--config",
        str(world.team_path),
    ]
    return world.runner.run(*argv, *extra)


def argv_of(world):
    return [call[0] for call in world.runner.gh.calls] + world.gh.calls


def leaks(world, tap, skip=()):
    return where_it_is(
        SENTINEL, world.tmp_path, tap.seen, argv=argv_of(world), skip=skip
    ) + (["recorded request"] if SENTINEL in json.dumps(world.fake.requests) else [])


@pytest.mark.parametrize("by_resume", [False, True], ids=["plan-run", "resume"])
def test_a_whole_run_on_success_leaves_the_token_nowhere(
    tmp_path, capsys, monkeypatch, by_resume
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    world.go()  # intake, read, derive, texts --prepare, texts --check, preview
    config = ["--config", str(world.team_path)]
    verbs = ["intake", "read", "derive", "texts", "texts", "preview"]
    if by_resume:
        (world.run_dir / "run.lock").unlink()  # the invocation that built the run ended
        done = world.runner.run("resume", "--run-id", world.run_dir.name, *config)
        assert done.code == 0
        verbs.append("resume")
    assert world.finish().line.startswith("ITERCLICK finish ")
    done = world.runner.run("status", "--run-id", world.run_dir.name, *config)
    assert done.line.startswith("ITERCLICK status ")
    verbs += ["finish", "status"]
    assert [d.lines[0].split()[1] for d in tap.seen if d.lines] == verbs
    assert leaks(world, tap) == []
    # the planning run's contract (a plan-run start writes one) and the fake driver's log are among the files scanned
    contract = world.plan_run / "clickup" / "return-contract.yaml"
    assert contract.is_file() == (not by_resume)
    calls = [json.loads(x) for x in (tmp_path / "driver.log").read_text().splitlines()]
    assert calls and [c["token_in_env"] for c in calls] == [False] * len(calls)


def test_the_import_verb_on_success_leaves_the_token_nowhere(
    tmp_path, capsys, monkeypatch
):
    world = build(tmp_path, capsys, monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, SENTINEL)
    tap = Tap(world.runner)
    assert world.verb("import").code == 0 and world.finish().line
    argv = [call[0] for call in world.driver.calls]
    assert where_it_is(SENTINEL, tmp_path, tap.seen, argv=argv) == []


def body(text="x"):
    return {"err": f"{text} {SENTINEL}", "ECODE": f"{SENTINEL}"}


def edit_team(world, change):
    team = json.loads(world.team_path.read_text(encoding="utf-8"))
    change(team)
    world.team_path.write_text(json.dumps(team), encoding="utf-8")


def plan_edit(path, change, approve=True):
    return lambda world: planrun.edit_json(world.plan_run, path, change, approve)


def route(key, answer):
    return lambda world: world.fake.routes.__setitem__(key, answer)


def drop_agent(world):
    for path in world.runner.project_root.rglob(f"{world.team['text_worker']}.md"):
        path.unlink()


def hold_writer_lock(world):
    state_lib.lock(
        world.state_root / "writer.lock", {"run": "icu-other-run", "verb": "derive"}
    )


def a_second_key(world):
    other = {"id": "other-id", "title": "Iteration 4", "start": "2026-11-02"}
    other["end"] = "2026-11-13"
    state_lib.iteration_key(world.state_root, other, "sample")


# a start that stops, by code: what is changed in the world first, and extra arguments of the start
STARTS = {
    "E-CLK-AUTH": (route(("GET", "/user"), Response(body(), 401)), ()),
    "E-CLK-RATE-LIMITED": (route(("GET", "/user"), Response(body(), 429)), ()),
    "E-CLK-READ": (route(("GET", "/team"), Response(body(), 500)), ()),
    "E-CLK-WRITER": (route(("GET", "/user"), {"user": {"id": 9000299}}), ()),
    "E-CLK-LIST": (route(("GET", "/list/{list_id}"), Response(body(), 404)), ()),
    "E-CLK-CONFIG-MISSING": (lambda world: world.team_path.unlink(), ()),
    "E-CLK-CONFIG-INVALID": (
        lambda world: edit_team(world, lambda t: t.update(priority=9)),
        (),
    ),
    "E-CLK-NEEDS-PLAN-SKILL": (drop_agent, ()),
    "E-CLK-PLAN-NOT-READY": (
        plan_edit("plan/map.json", lambda d: d.update(note="x"), approve=False),
        (),
    ),
    "E-CLK-PLAN-SHAPE": (
        plan_edit("plan/map.json", lambda d: d.update(schema="other/9")),
        (),
    ),
    "E-CLK-NO-DUE-DATE": (
        plan_edit("facts.json", lambda d: d["iteration"].pop("end")),
        (),
    ),
    "E-CLK-STATE-INVALID": (
        lambda world: edit_team(world, lambda t: t.update(state_root="/no/such/dir")),
        (),
    ),
    "E-CLK-PREVIOUS-MISSING": (lambda world: None, ("--previous", "/no/such/folder")),
    "E-CLK-RUN-LOCKED": (hold_writer_lock, ()),
    "E-CLK-ITERATION-KEY": (a_second_key, ()),
    "E-CLK-APPROVAL-REFUSED": (
        a_second_key,
        (
            *("--ruling", f"iteration-key it-sample-4 {OWN_KEY}"),
            *("--source", f"yes {SENTINEL}", "--by", "rhea", "--channel", "chat"),
            *("--at", "2026-12-11T10:00:00Z"),
        ),
    ),
}


@pytest.mark.parametrize("code", STARTS)
def test_a_start_that_stops_leaves_the_token_nowhere(
    tmp_path, capsys, monkeypatch, code
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    change, extra = STARTS[code]
    change(world)
    done = start(world, *extra)
    assert tap.says(f"code={code}"), done.out
    assert leaks(world, tap) == []


def bad_listing(answer):
    return lambda world: world.fake.routes.__setitem__(LISTING, answer)


def never_ends(request):
    return {"tasks": [], "last_page": False}


def worker_refuses(world):
    driver = world.runner.home / ".claude" / "skills" / DRIVER_PATH
    driver.write_text(
        DRIVER.replace('print("ok")', 'print("preflight-refused")'), encoding="utf-8"
    )


def lose_previous_projection(world):
    (world.run_dir / "inputs" / "previous-projection.json").unlink()


# a verb after a good start that stops: the verbs that must end well first, what is changed, and the verb that stops
LATER = {
    "E-CLK-READ": ((), bad_listing(Response(body(), 500)), ("read",)),
    "E-CLK-RATE-LIMITED": ((), bad_listing(Response(body(), 429)), ("read",)),
    "E-CLK-PAGE-CAP": ((), bad_listing(never_ends), ("read",)),
    "E-CLK-STATE-INVALID": ((), lose_previous_projection, ("read",)),
    "E-CLK-WORKER-STALLED": (
        ("read", "derive"),
        worker_refuses,
        ("texts", "--prepare"),
    ),
}


@pytest.mark.parametrize("code", LATER)
def test_a_later_verb_that_stops_leaves_the_token_nowhere(
    tmp_path, capsys, monkeypatch, code
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    assert world.intake().code == 0
    before, change, argv = LATER[code]
    for verb in before:
        assert world.verb(verb).code == 0
    change(world)
    done = world.verb(*argv)
    assert f"code={code}" in done.line, done.out
    assert leaks(world, tap) == []


def test_a_run_folder_that_is_not_there_is_run_not_found(tmp_path, capsys, monkeypatch):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    cases = [
        ("read", "--run", str(tmp_path / "no-such-run")),
        ("resume", "--run-id", "icu-nowhere-20990101-0000"),
        ("status", "--run-id", "icu-nowhere-20990101-0000"),
    ]
    for argv in cases:
        done = (
            world.runner.run(*argv, "--config", str(world.team_path))
            if (argv[0] != "read")
            else world.runner.run(*argv)
        )
        assert "code=E-CLK-RUN-NOT-FOUND" in done.line
    assert leaks(world, tap) == []


def test_a_resume_while_the_run_lock_is_held_is_run_locked(
    tmp_path, capsys, monkeypatch
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    assert world.intake().code == 0  # the start keeps run.lock for the next verb
    done = world.runner.run(
        "resume", "--run-id", world.run_dir.name, "--config", str(world.team_path)
    )
    assert "code=E-CLK-RUN-LOCKED" in done.line
    assert leaks(world, tap) == []


def test_a_planned_name_that_a_task_already_has_is_a_finding_and_leaks_nothing(
    tmp_path, capsys, monkeypatch
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    assert world.intake().code == 0 and world.verb("read").code == 0
    assert world.verb("derive").code == 0
    name = world.desired()["items"][0]["name"]
    task = {
        "id": "task0901",
        "name": name,
        "status": {"status": "to do", "type": "open"},
        "url": "https://app.clickup.com/t/task0901",
    }
    world.fake.routes[LISTING] = {"tasks": [task], "last_page": True}
    assert world.verb("read").code == 0
    assert " findings=1 no_push=true " in world.verb("derive").line
    assert "E-CLK-UNMAPPED-MATCH" in json.dumps(world.desired()["findings"])
    # the finding goes on into the text step and the preview
    assert world.verb("texts", "--prepare").code == 0
    world.fill_stub()
    assert world.verb("texts", "--check").code == 0
    assert world.verb("preview").code == 0
    assert leaks(world, tap) == []


# the codes that stop or wait that no start or later verb above reaches on its own, and why. Each of them is still
# raised with the sentinel in a field by the framework cases of group 1.
NOT_REACHED_BY_A_REAL_VERB = {
    "E-CLK-NO-TOKEN": "there is no token to leak when there is none (test_intake.py shows the stop)",
    "E-CLK-AMBIGUOUS": "needs an open create intent in the journal, which only the push of increment C-2 writes",
    "E-CLK-DUPLICATE-FOUND": "a finish whose listing shows two open tasks for one item (test_finish.py)",
    "E-CLK-IMPORT-UNMATCHED": "an import whose receipt task is gone (test_import_verb.py)",
    "E-CLK-TEXT-CHECK": "a stub the worker filled badly twice (test_texts_verbs.py)",
}


def test_every_code_is_reached_by_a_real_verb_or_named_with_its_reason():
    real = {
        *STARTS,
        *LATER,
        "E-CLK-RUN-NOT-FOUND",
        "E-CLK-RUN-LOCKED",
        "E-CLK-UNMAPPED-MATCH",  # a derive finding, carried into the preview
    }
    stops = {c["code"] for c in STOPPING}
    assert real <= stops
    assert not real & set(NOT_REACHED_BY_A_REAL_VERB)
    left = stops - real - set(NOT_REACHED_BY_A_REAL_VERB)
    # what is left is raised only by a verb of a later increment (writes, approvals, drift): none of them is a C-1 verb
    later = {
        "E-CLK-APPROVAL-STALE",
        "E-CLK-DELETE-REFUSED",
        "E-CLK-DRIFT",
        "E-CLK-NOT-APPROVED",
        "E-CLK-NOT-A-PERSON-SESSION",
        "E-CLK-WRITE-FAILED",
        "E-CLK-WRITE-UNKNOWN",
    }
    assert left <= later, sorted(left - later)


# --- 3. a team file with a pk_ value -----------------------------------------------------------------

PLACES = {
    "a value": lambda team: team.update(note=PK_VALUE),
    "a key": lambda team: team.update({PK_VALUE: "x"}),
    "inside a list": lambda team: team.update(tags_extra=["a", [PK_VALUE]]),
    "inside a person": lambda team: team["people"]["ceri"].update(login=PK_VALUE),
}


@pytest.mark.parametrize("place", PLACES)
def test_a_team_file_that_holds_a_pk_value_is_refused_without_echoing_it(
    tmp_path, capsys, monkeypatch, place
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    edit_team(world, PLACES[place])
    team_bytes = world.team_path.read_bytes()
    done = start(world)
    assert "code=E-CLK-CONFIG-INVALID" in done.line and done.code != 0
    assert PK_VALUE not in done.out + done.err and "pk_" not in done.out + done.err
    # the team file itself is the one place the value is allowed to be: the scan skips it
    assert where_it_is(PK_VALUE, tmp_path, tap.seen, skip=[world.team_path]) == []
    assert world.team_path.read_bytes() == team_bytes  # and it is left as it was
    assert world.fake.requests == []  # nothing was read from ClickUp with it either


def test_the_same_team_file_with_a_plain_alias_instead_is_accepted(
    tmp_path, capsys, monkeypatch
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    edit_team(
        world, lambda team: team["people"]["ceri"]["aliases"].append("Plain Alias")
    )
    assert start(world).code == 0
    assert leaks(world, tap) == []


# --- the scan has teeth: a copy of a verb that writes the token is found --------------------------------


def test_the_scan_finds_a_token_a_copy_of_a_verb_writes_to_the_record(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)

    def leaky(ctx):
        with (ctx.run_dir / "record.md").open("a", encoding="utf-8") as record:
            record.write(f"token {SENTINEL}\n")
        return {}

    stub(monkeypatch, "read", leaky)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 0
    assert where_it_is(SENTINEL, tmp_path, [done]) == [
        f"file {run_dir.relative_to(tmp_path).as_posix()}/record.md"
    ]


def test_the_whole_run_scan_finds_a_real_verb_whose_copy_writes_the_token_to_the_record(
    tmp_path, capsys, monkeypatch
):
    real = iterclick.VERBS["read"]

    def leaky_read(ctx):
        result = real(ctx)
        with (ctx.run_dir / "record.md").open("a", encoding="utf-8") as record:
            record.write(f"token {SENTINEL}\n")
        return result

    stub(monkeypatch, "read", leaky_read)
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    assert world.intake().code == 0 and world.verb("read").code == 0
    found = leaks(world, tap)
    assert found == [f"file {world.run_dir.relative_to(tmp_path).as_posix()}/record.md"]
    # the same run with the real verb is clean (the passing case beside it)
    monkeypatch.setitem(iterclick.VERBS, "read", real)
    (tmp_path / "clean").mkdir()
    clean, tap = world_of(tmp_path / "clean", capsys, monkeypatch)
    assert clean.intake().code == 0 and clean.verb("read").code == 0
    assert leaks(clean, tap) == []


def test_the_scan_finds_a_token_in_stdout_stderr_and_recorded_argv(tmp_path):
    class Done:
        out, err = f"a {SENTINEL}", f"b {SENTINEL}"

    assert where_it_is(SENTINEL, tmp_path, [Done()], argv=[["gh", SENTINEL]]) == [
        "stdout of call 0",
        "stderr of call 0",
        "recorded argv",
    ]
    assert where_it_is(SENTINEL, tmp_path, [], argv=[["gh", "plain"]]) == []
